"""E5 feasibility probe: SLM answer step (Qwen3-0.6B int4, onnxruntime-genai, CPU) on E4 retrieval.
Status: NEGATIVE RESULT - see docs/e5-slm-answer-step-feasibility.md. Kept as the working harness.
Run after scripts/fetch_dwarkesh.py and one embed pass (needs data/embed_bge_small.npz and the HF model cache).
"""
import glob, json, sys, os, time, resource, gc
import numpy as np
sys.path.insert(0, 'src'); import retrieval as R
ch = R.load(sorted(glob.glob('data/*.json')))
z = np.load('data/embed_bge_small.npz'); D = z['D']
D /= np.linalg.norm(D, axis=1, keepdims=True) + 1e-9
from fastembed import TextEmbedding
em = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")
queries = ["schools designed around the average student", "negotiating salary and getting paid more"]
ctxs = {}
for q in queries:
    qv = np.array(list(em.query_embed([q])), dtype=np.float32)[0]; qv /= np.linalg.norm(qv)
    top = np.argsort(-(D @ qv))[:3]
    ctxs[q] = "\n\n".join(f"[{i+1}] ({ch[t]['slug']}, chapter: {ch[t]['chapter']}) {ch[t]['text'][:700]}" for i, t in enumerate(top))
del D, em, z; gc.collect()
import onnxruntime_genai as og
base = os.path.expanduser("~/.cache/huggingface/hub/models--onnx-community--Qwen3-0.6B-ONNX/snapshots/79346d370dfae34801d26993fda9ae2372900fd0/onnxruntime/cpu_and_mobile/cpu-int4-kld-block-128")
model = og.Model(base); tok = og.Tokenizer(model)
tmpl = open(os.path.join(base, 'chat_template.jinja')).read()
tmpl = tmpl.replace("{%- if enable_thinking is defined and enable_thinking is false %}", "{%- if true %}", 1)
for q in queries:
    prompt = ("Answer in 2-4 sentences using only the transcript excerpts below. "
              "Cite the excerpt numbers you use. If the excerpts don't answer it, say so.\n\n"
              f"Excerpts:\n{ctxs[q]}\n\nQuestion: {q}\nAnswer:")
    rendered = tok.apply_chat_template(json.dumps([{"role":"user","content":prompt}]), template_str=tmpl, add_generation_prompt=True)
    ids = tok.encode(rendered)
    params = og.GeneratorParams(model); params.set_search_options(max_length=len(ids)+200, temperature=0.2)
    t0=time.time(); g = og.Generator(model, params); g.append_tokens(ids); out=[]
    while not g.is_done():
        g.generate_next_token(); out.append(g.get_next_tokens()[0])
    print(f"== {q} | {len(out)} tok in {time.time()-t0:.1f}s")
    print(tok.decode(out).strip()[:700]); print(flush=True)
print("peak RSS", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024, "MB")
