"""E4: neural embedding retriever (bge-small-en-v1.5 via fastembed/ONNX, CPU) vs BM25 vs hybrid.
Same 660 chunks and 12 validated queries as E3. Run: python src/embed_eval.py (after scripts/fetch_dwarkesh.py).
Embeddings are cached in data/ (gitignored); model downloads once to the fastembed cache (~33 MB quantized ONNX)."""
import glob, json, sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(__file__)); import retrieval as R

MODEL = "BAAI/bge-small-en-v1.5"
CACHE = "data/embed_bge_small.npz"

ch = R.load(sorted(glob.glob('data/*.json')))
Q = json.load(open('queries.json'))

from fastembed import TextEmbedding
t0 = time.time(); m = TextEmbedding(model_name=MODEL); t_model = time.time() - t0
if os.path.exists(CACHE):
    z = np.load(CACHE); D = z['D']; t_embed = z['t_embed'].item()
    print(f"loaded cached embeddings {D.shape}")
else:
    t0 = time.time(); texts = [c['text'] for c in ch]; vecs = []
    for i in range(0, len(texts), 50):  # small batches: one 660-chunk call was OOM-killed in a 2 GB sandbox
        vecs.extend(m.passage_embed(texts[i:i + 50]))
    D = np.array(vecs, dtype=np.float32)
    t_embed = time.time() - t0
    np.savez(CACHE, D=D, t_model=t_model, t_embed=t_embed)
D /= np.linalg.norm(D, axis=1, keepdims=True) + 1e-9

def ok(c, q):
    if q['slug'] not in c['slug']: return False
    return not q['gold'] or bool(c['chapter'] and any(g.lower() in c['chapter'].lower() for g in q['gold']))

bm = R.BM25(ch)
res = {m: [0, 0, 0] for m in ('bm25', 'embed', 'hybrid')}
for q in Q:
    t0 = time.time()
    qv = np.array(list(m.query_embed([q['q']])), dtype=np.float32)[0]
    qv /= np.linalg.norm(qv) + 1e-9
    b, e = bm.scores(q['q']), D @ qv
    sc = {'bm25': b, 'embed': e, 'hybrid': R.rrf(b, e)}; line = []
    for name, s in sc.items():
        top = np.argsort(-s)[:3]; h = [ok(ch[i], q) for i in top]
        res[name][0] += h[0]; res[name][1] += any(h); res[name][2] += q['slug'] in ch[top[0]]['slug']
        line.append(f"{name}:{'HIT' if h[0] else ('top3' if any(h) else 'miss')}")
    print(' '.join(line), '|', q['q'][:55])
n = len(Q)
print(f"\nn={n}, {len(ch)} chunks, model {MODEL} (384d, CPU)")
print(f"model load {t_model:.1f}s, embedded {len(ch)} chunks in {t_embed:.1f}s ({1000*t_embed/len(ch):.1f} ms/chunk)")
for name, (a, b_, e_) in res.items(): print(f"{name:7} chapter-top1 {a}/{n}  chapter-top3 {b_}/{n}  episode-top1 {e_}/{n}")
