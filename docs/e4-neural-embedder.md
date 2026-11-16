# E4 (2026-11-15): neural embedding retriever vs BM25 vs hybrid

Same data and gold as E3: 660 chunks from five Dwarkesh transcripts, 12 hand-written
passage-validated queries. Small set; one query is 8 points of top-1, so read differences
as directional, not proof.

## Method
- Model: BAAI/bge-small-en-v1.5 via fastembed (ONNX Runtime, CPU). 33M params, 384 dims.
  One-time download ~33 MB (quantized ONNX). No GPU, no paid service, no torch install.
- `passage_embed` for chunks, `query_embed` for queries (adds the bge query prefix).
- Chunks embedded once in batches of 50 and cached under `data/` (gitignored).
  One unbatched 660-chunk call was OOM-killed in the 2 GB sandbox; batching fixed it.
- Hybrid: reciprocal rank fusion of BM25 + embeddings (k=60), same as E3.
- Cost: 660 chunks in ~86 s on 2 CPU cores (~130 ms/chunk). Query embed is milliseconds.

## Results (`python src/embed_eval.py`)
| method | chapter top-1 | chapter top-3 | right episode top-1 |
|---|---|---|---|
| BM25 (E3) | 8/12 | 9/12 | 12/12 |
| LSA (E3, not neural) | 7/12 | 11/12 | 11/12 |
| **bge-small embeddings** | **10/12** | **11/12** | **12/12** |
| hybrid RRF (BM25 + embed) | 9/12 | 11/12 | 12/12 |

Per-query detail: the embedder fixes two BM25 rank-1 misses ("schools designed around the
average student", "remembering what you read with flashcards") and keeps all BM25 hits.
Still missed by everything: "why do AI companies keep prices flat while models improve"
(known hard query from E3). "AIs hiding their misbehavior" is top-3 for embed/hybrid,
missed at top-3 by BM25.

## Takeaways
- A 33M-param local model beats the lexical baseline on this set, including at top-1,
  and runs fine on CPU with modest one-time cost. This is the retriever to build on.
- Hybrid does not beat the embedder alone here; keep both, revisit with a larger query set.
- Caveats: 12 self-authored queries, one corpus, no answer-generation step yet.

## Not done
- SLM answer/citation step on top of retrieved chunks.
- Larger, harder query set (paraphrases, cross-chapter questions).
- AI Explained and AIE ingestion (AIE identity still unresolved between two candidate channels; transcript routes blocked).
