"""Evaluate BM25, LSA (dense, numpy) and RRF hybrid on queries.json. Run: python src/evaluate.py (after scripts/fetch_dwarkesh.py)."""
import glob, json, sys, os
sys.path.insert(0, os.path.dirname(__file__)); import retrieval as R
import numpy as np
ch = R.load(sorted(glob.glob('data/*.json'))); bm = R.BM25(ch); ls = R.LSA(ch)
Q = json.load(open('queries.json'))
def ok(c, q):
    if q['slug'] not in c['slug']: return False
    return not q['gold'] or bool(c['chapter'] and any(g.lower() in c['chapter'].lower() for g in q['gold']))
res = {m: [0, 0, 0] for m in ('bm25', 'lsa', 'hybrid')}  # top1, top3, episode-top1
for q in Q:
    b, l = bm.scores(q['q']), ls.scores(q['q']); sc = {'bm25': b, 'lsa': l, 'hybrid': R.rrf(b, l)}; line = []
    for m, s in sc.items():
        top = np.argsort(-s)[:3]; h = [ok(ch[i], q) for i in top]
        res[m][0] += h[0]; res[m][1] += any(h); res[m][2] += q['slug'] in ch[top[0]]['slug']; line.append(f"{m}:{'HIT' if h[0] else ('top3' if any(h) else 'miss')}")
    print(' '.join(line), '|', q['q'][:55])
n = len(Q); print(f"\nn={n}, {len(ch)} chunks")
for m, (a, b_, e) in res.items(): print(f"{m:7} chapter-top1 {a}/{n}  chapter-top3 {b_}/{n}  episode-top1 {e}/{n}")
