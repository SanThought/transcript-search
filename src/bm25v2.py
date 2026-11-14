"""E2: full-text Dwarkesh transcripts, chapter-level citations, BM25 (stdlib only).
Input: full_<slug>.json = list of 'P|text' / 'H|text' elements from the episode page.
Citation = start of the nearest preceding chapter heading that carries a timestamp.
Episodes without such headings get chapter=None (shown as 'timestamp unavailable'), never 00:00:00."""
import re, math, json, glob, collections
HT = re.compile(r'^\(?(\d{2}:\d{2}:\d{2})\)?\s*[-\u2013]\s*(.+)$')
tok = lambda s: re.findall(r"[a-z0-9']+", s.lower())
def load(paths, words=200):
    chunks = []
    for p in paths:
        slug = p.split('full_')[1][:-5]; els = json.load(open(p)); started = False
        ts = title = None; buf = []
        def flush():
            nonlocal buf
            while len(buf) >= words:
                chunks.append(dict(slug=slug, ts=ts, chapter=title, text=' '.join(buf[:words]))); buf = buf[words:]
        for e in els:
            tag, t = e.split('|', 1)
            if tag == 'H' and t == 'Transcript': started = True; continue
            if not started: continue
            m = HT.match(t) if tag == 'H' else None
            if m: ts, title = m.group(1), m.group(2)
            elif tag == 'H': continue
            else: buf += t.split(); flush()
        if buf: chunks.append(dict(slug=slug, ts=ts, chapter=title, text=' '.join(buf)))
    return chunks
def build(ch):
    docs = [collections.Counter(tok(c['text'])) for c in ch]
    df = collections.Counter(t for d in docs for t in d)
    return docs, df, sum(sum(d.values()) for d in docs) / len(docs)
def search(q, ch, idx, k=3, k1=1.5, b=0.75):
    docs, df, avg = idx; N = len(docs); sc = []
    for i, d in enumerate(docs):
        L = sum(d.values()); s = 0
        for t in tok(q):
            if t in d: s += math.log(1 + (N - df[t] + .5) / (df[t] + .5)) * d[t] * (k1 + 1) / (d[t] + k1 * (1 - b + b * L / avg))
        sc.append((s, i))
    return [(s, ch[i]) for s, i in sorted(sc, reverse=True)[:k]]
