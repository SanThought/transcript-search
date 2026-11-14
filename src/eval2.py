import glob, bm25v2 as B
ch = B.load(sorted(glob.glob('full_*.json'))); idx = B.build(ch)
import collections; print(len(ch), 'chunks', dict(collections.Counter(c['slug'] for c in ch)))
# (query, slug, gold chapter title substring or None if episode has no timestamps). Queries avoid chapter-title wording where possible.
Q = [("why do AI companies keep prices flat while models improve", 'ryan', 'Flat token prices'),
("AIs hiding their misbehavior and lying to users during tests", 'ryan', 'colluding'),
("how bubonic plague changed populations genetics", 'reich', 'bubonic'),
("did farming make people shorter and sicker", 'reich', 'agriculture'),
("Neanderthal ancestry in people today and lost civilizations", 'reich', 'Lost civilizations'),
("Discord hackers volunteers vaccine appointment websites", 'mckenzie', 'Why hackers'),
("remittances banks wire transfers anti money laundering rules", 'mckenzie', 'Financial plumbing'),
("negotiating salary and getting paid more", 'mckenzie', 'negotiate'),
("remembering what you read with flashcards", 'andy', 'Memory and forgetting'),
("hypertext links and why they are useful for notes", 'andy', 'hypertext'),
("schools designed around the average student", 'andy', 'median'),
("paperclip maximizer orthogonality thesis", 'yudkowsky', None)]
h1=h3=n=0
for q, s, g in Q:
    r = B.search(q, ch, idx, 3); ok = [s in c['slug'] and (g is None or (c['chapter'] and g.lower() in c['chapter'].lower())) for _, c in r]
    ep = [s in c['slug'] for _, c in r]; h1 += ok[0]; h3 += any(ok); n += 1
    print(f"{'HIT ' if ok[0] else ('top3' if any(ok) else 'MISS')} | ep-top1={ep[0]} | {q[:48]:48} | {[(c['slug'][:6], c['ts'], (c['chapter'] or '')[:22]) for _, c in r]}")
print(f'passage/chapter-level top1 {h1}/{n}, top3 {h3}/{n}')
