# E2 (2026-11-14): full-length text, chapter-level citations, first BM25 test - PRELIMINARY

Status: preliminary and partly superseded by E3 (e3-validated-gold-and-dense-comparison.md). Kept for the record, with two corrections listed at the bottom.

## Complete text
- E1 only covered the first ~45 min of each episode because the fetch tool cuts pages at about 50k characters.
- The public Substack JSON of each episode page (https://www.dwarkesh.com/api/v1/posts/<slug>, field body_html) has the whole transcript (e.g. 143k characters for ryan-greenblatt). scripts/fetch_dwarkesh.py reads it, one request per episode, 3 s apart.
- Raw transcripts are Dwarkesh's content and are not in this repo; rebuild them with the script.

## Citations
- Transcript headings carry the chapter start ("00:34:02 - title"). A chunk is cited by its nearest preceding chapter start. Chapter-level, not exact-second.
- 4 of 5 episodes have chapter headings. eliezer-yudkowsky has no chapter headings, so its chunks carry chapter = None and show as "chapter unavailable". Nothing shows 00:00:00 unless the chapter really starts there.

## Retrieval (BM25, stdlib, 639 chunks of 200 words, 12 queries)
- Top-1: 7/12. Top-3: 7/12 (right episode and the chapter that the gold title named).
- Of the 5 misses, 4 returned the right episode (wrong chapter) and 1 returned the wrong episode (a Yudkowsky chunk for "schools designed around the average student").
- The gold chapters were picked from chapter titles, not from reading the passages. E3 validates them.

## Corrections made after review
1. The first version of this file said three misses were in the right episode. The right count is four (see above).
2. It said the Yudkowsky episode "has no timestamps anywhere". It has no chapter headings, but its speaker lines carry inline times like "2:13:00". Chapter-level citation stays None for that episode; inline times are a possible finer-grained citation for later.
