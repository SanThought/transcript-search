# E2 (2026-11-14): full-length text, chapter-level citations, harder queries

Supersedes the E1 caveats on truncation and timestamps. E1 only covered the first 45 min because the fetch tool cuts pages at about 50k characters.

## Complete text
- The public Substack JSON of each episode page (`https://www.dwarkesh.com/api/v1/posts/<slug>`, field `body_html`) has the whole transcript (e.g. 143k characters for ryan-greenblatt). Read with one same-origin fetch per episode from a browser page on dwarkesh.com, a few seconds apart, 5 requests in total, public content only.
- Raw transcripts are Dwarkesh's content and are kept out of the repo. The paragraph list is stored locally as `full_<slug>.json` (list of "P|text" / "H|text").

## Citations
- Inside the transcript, chapter headings carry the chapter start time ("00:34:02 - title"). A chunk is cited by its nearest preceding chapter start. This is chapter-level, not exact-second.
- 4 of 5 episodes have chapter headings. eliezer-yudkowsky has no timestamps anywhere, so its chunks carry None and show as "timestamp unavailable". Nothing shows 00:00:00 unless the chapter really starts there.

## Retrieval
- 639 chunks of 200 words from 5 episodes, BM25 in stdlib (src/bm25v2.py), 12 hand-written queries (src/eval2.py). Queries are paraphrases that avoid chapter-title wording, and chapter headings are excluded from chunk text so titles do not leak.
- Score: the top result must be the right episode and the right chapter.
  - Top-1: 7/12. Top-3: 7/12.
  - The misses are mostly lexical: the query wording differs from the speakers' words. "prices flat while models improve" misses "flat token prices"; "farming shorter and sicker" misses "agriculture"; "schools designed around the average student" returned a Yudkowsky chunk (wrong episode).
  - Three misses still landed in the right episode and a neighbouring chapter.
- Caveats: 12 queries, one author, no confidence interval. Gold chapters were picked by title, not by reading each passage. Treat 7/12 as a rough baseline.

## Next, one bounded step
Try a small local embedding model on the same 12 queries and compare against this baseline, plus a simple hybrid (BM25 + embeddings). Only then add an SLM answer step with citations.
