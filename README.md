# transcript-search

Search podcast and video transcripts with retrieval, then (later) small local models. Experiments are logged in docs/, failures included.

## Status
- Dwarkesh Podcast: full-text ingestion works (official site, public transcripts).
- E4: neural embedding retriever (bge-small-en-v1.5, local CPU) beats the BM25 baseline
  on the validated 12-query set: chapter top-1 10/12 vs 8/12. See docs/e4-neural-embedder.md.
- AI Explained: YouTube only; caption fetch is blocked from the sandbox (see docs/experiments.md).
- AIE: unresolved. Two channels match "the AI Engineering channel"; waiting on the owner to pick. See docs/sources.md.

## Run
    pip install numpy
    python scripts/fetch_dwarkesh.py     # writes data/<slug>.json (local only, not committed)
    python src/evaluate.py               # BM25 vs LSA vs hybrid on queries.json
    pip install fastembed                # optional, E4
    python src/embed_eval.py             # neural embedder vs BM25 on the same gold

Citations are chapter-level (nearest preceding chapter heading with a timestamp). When an episode has no chapter headings, the citation is shown as unavailable instead of a made-up time.

## Layout
- scripts/fetch_dwarkesh.py - ingestion (stdlib).
- src/retrieval.py, src/evaluate.py - chunking, BM25, LSA, hybrid, evaluation (numpy).
- src/embed_eval.py - E4: fastembed/ONNX neural embedder evaluation (CPU, cached under data/).
- queries.json - hand-written queries with validated gold chapters.
- docs/ - experiment log. E0 failed caption fetch, E1 first baseline, E2 full text (preliminary), E3 validated gold and comparison, E4 neural embedder.
- src/bm25.py, src/bm25v2.py, src/eval2.py - earlier experiment code, superseded by src/retrieval.py and src/evaluate.py; kept for the record.
