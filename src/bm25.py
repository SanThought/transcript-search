"""BM25 baseline over Dwarkesh transcript chunks (stdlib only). Usage: python bm25.py 'query'"""
import re, math, sys, glob, collections
TS = re.compile(r'(\d{2}:\d{2}:\d{2})')
def load(paths, words=200):
    chunks = []
    for p in paths:
        lines = open(p, encoding='utf-8').read().split('\n')
        title = lines[0].split(' — dwarkesh')[0].lstrip('[1] ').strip()
        url = lines[1].strip(); ts = '00:00:00'; buf = []
        for l in lines[2:]:
            m = TS.search(l[-12:]) if len(l) < 80 else None
            if m: ts = m.group(1)
            buf += l.split()
            while len(buf) >= words:
                chunks.append((title, url, ts, ' '.join(buf[:words]))); buf = buf[words:]
    return chunks
tok = lambda s: re.findall(r"[a-z0-9']+", s.lower())
def build(chunks):
    docs = [collections.Counter(tok(c[3])) for c in chunks]
    df = collections.Counter(t for d in docs for t in d)
    return docs, df, sum(sum(d.values()) for d in docs) / len(docs)
def search(q, chunks, idx, k=3, k1=1.5, b=0.75):
    docs, df, avg = idx; N = len(docs); out = []
    for i, d in enumerate(docs):
        L = sum(d.values()); s = 0
        for t in tok(q):
            if t in d:
                s += math.log(1 + (N - df[t] + .5) / (df[t] + .5)) * d[t] * (k1 + 1) / (d[t] + k1 * (1 - b + b * L / avg))
        out.append((s, i))
    return [(s, chunks[i]) for s, i in sorted(out, reverse=True)[:k]]
if __name__ == '__main__':
    ch = load(sorted(glob.glob('ep*.txt'))); idx = build(ch)
    for s, c in search(' '.join(sys.argv[1:]), ch, idx): print(f'{s:.2f} {c[0][:50]} @{c[2]} {c[1]}')
