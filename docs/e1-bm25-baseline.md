## 2026-11-14 - E1: Dwarkesh official transcripts + BM25 baseline (no neural models yet)
- Data: 5 episode pages via web_fetch from dwarkesh.com (andy-matuschak, david-reich, eliezer-yudkowsky, patrick-mckenzie, ryan-greenblatt).
- Finding 1 (limit): web_fetch truncates each page at about 50,000 characters (~45 min of a 2h episode). All 5 pages ended mid-sentence. The pilot covers only the first part of each episode. Full text needs another fetch route (browser read, or the Substack page in parts). Not solved yet.
- Finding 2: timestamp formats differ per episode (inline "Name 00:45:52" lines, "00:00:00 - heading" lines, or none at all for 2 of 5). Many chunks got 00:00:00 because my parser only reads short lines that end in a timestamp. Timestamp citation is NOT reliable yet. Needs a per-format parser.
- Chunking: 200 words, no overlap, 216 chunks. Retrieval: pure-stdlib BM25 (bm25.py).
- Test: 10 hand-written queries, 2 per episode, scoring whether the top result is from the right episode.
  - Top-1 right episode: 10/10. Top-3 contains it: 10/10 (all three results come from it for most queries; 2 queries had a wrong episode in the lower ranks).
  - Caveat: the queries are topic-distinct across episodes, so this only shows episode-level retrieval works. It says nothing about locating the exact passage. Needs harder, same-topic queries and a passage-level gold set.
- Next: fix timestamp parsing; get full-length text; compare against a small local embedder (e.g. bge-small) and a hybrid; only then add an SLM answer step with citations.
