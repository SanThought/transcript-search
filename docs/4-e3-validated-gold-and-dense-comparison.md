# E3 (2026-11-14): validated gold chapters, BM25 vs a small dense baseline vs hybrid

Still small and preliminary (12 queries, one author), but now checked against passages.

## Gold validation
I read the actual passages for each query (keyword probes over every chunk of the episode, then reading the snippet), not just the chapter titles.
- 8 queries held up as written.
- Query 2 (AIs lying/hiding misbehaviour): the passages are in two chapters, so both count.
- Query 5 (Neanderthal ancestry): discussed in three chapters, so all three count.
- Query 7 (remittances / money laundering): wire-transfer anecdote and the KYC/AML history sit in two chapters, so both count.
- Query 9 (flashcards): the spaced-repetition chapters also count.
- Query 4 ("farming made people shorter and sicker") was dropped: Reich does not discuss stature or health of early farmers. I replaced it with a query about gene variants after farming (diet, immune and metabolic traits), which matches a real passage.
- The Yudkowsky query has episode-level gold only (no chapter headings).
Gold sets and notes: `queries.json`.

## Retrieval methods (numpy only, no model download)
- BM25 (`src/retrieval.py`).
- LSA: TF-IDF followed by truncated SVD (128 dims) over the 660 chunks. A small dense baseline, **not a neural embedder**. No neural embedding model was available in this environment without installing packages, so it was not run.
- Hybrid: reciprocal rank fusion of the two.

## Results (`python src/evaluate.py`, 660 chunks, 12 queries)
| method | chapter top-1 | chapter top-3 | right episode top-1 |
|---|---|---|---|
| BM25 | 8/12 | 9/12 | 12/12 |
| LSA | 7/12 | 11/12 | 11/12 |
| hybrid (RRF) | 7/12 | 10/12 | 12/12 |

Read with care: with 12 queries, one question is 8 points of top-1. These numbers don't separate the methods. What they do suggest: BM25 is a fine first stage; the dense baseline finds the right chapter more often within the top 3 but ranks it first less often; neither handles "flat prices" (all three methods miss it) or "average student" at rank 1.

## Not done
- A neural embedder, an SLM answer step, a larger query set, and the other two sources (AI Explained, AIE).
