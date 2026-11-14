"""Chunking + retrieval for Dwarkesh transcripts. Deps: numpy only.
Citations are chapter-level: nearest preceding chapter heading with a timestamp; None if the episode has none."""
import re, math, json, glob, collections
import numpy as np
HT = re.compile(r'^\(?(\d{2}:\d{2}:\d{2})\)?\s*[-\u2013]\s*(.+)$')
tok = lambda s: re.findall(r"[a-z0-9']+", s.lower())

def load(paths, words=200):
    chunks = []
    for p in paths:
        slug = p.split('/')[-1][:-5]; els = json.load(open(p)); started = False
        ts = title = None; buf = []
        for e in els:
            tag, t = e.split('|', 1)
            if tag == 'H' and t == 'Transcript': started = True; continue
            if not started: continue
            m = HT.match(t) if tag == 'H' else None
            if m:
                if buf: chunks.append(dict(slug=slug, ts=ts, chapter=title, text=' '.join(buf))); buf = []
                ts, title = m.group(1), m.group(2)
            elif tag == 'P':
                buf += t.split()
                while len(buf) >= words:
                    chunks.append(dict(slug=slug, ts=ts, chapter=title, text=' '.join(buf[:words]))); buf = buf[words:]
        if buf: chunks.append(dict(slug=slug, ts=ts, chapter=title, text=' '.join(buf)))
    return chunks

class BM25:
    def __init__(s, chunks, k1=1.5, b=0.75):
        s.docs = [collections.Counter(tok(c['text'])) for c in chunks]
        s.df = collections.Counter(t for d in s.docs for t in d)
        s.len = np.array([sum(d.values()) for d in s.docs]); s.avg = s.len.mean(); s.k1, s.b = k1, b
    def scores(s, q):
        N = len(s.docs); out = np.zeros(N)
        for t in set(tok(q)):
            if t not in s.df: continue
            idf = math.log(1 + (N - s.df[t] + .5) / (s.df[t] + .5))
            for i, d in enumerate(s.docs):
                if t in d: out[i] += idf * d[t] * (s.k1 + 1) / (d[t] + s.k1 * (1 - s.b + s.b * s.len[i] / s.avg))
        return out

class LSA:
    """Small dense 'embedder' without a neural model: TF-IDF -> truncated SVD (numpy)."""
    def __init__(s, chunks, dim=128):
        s.vocab = {t: i for i, t in enumerate(sorted({t for c in chunks for t in set(tok(c['text']))}))}
        N = len(chunks); X = np.zeros((N, len(s.vocab)), dtype=np.float32)
        for i, c in enumerate(chunks):
            for t, n in collections.Counter(tok(c['text'])).items(): X[i, s.vocab[t]] = 1 + math.log(n)
        df = (X > 0).sum(0); s.idf = np.log((1 + N) / (1 + df)).astype(np.float32) + 1; X *= s.idf
        X /= np.linalg.norm(X, axis=1, keepdims=True) + 1e-9
        U, S, Vt = np.linalg.svd(X, full_matrices=False); s.V = Vt[:dim].T
        s.D = X @ s.V; s.D /= np.linalg.norm(s.D, axis=1, keepdims=True) + 1e-9
    def scores(s, q):
        v = np.zeros(len(s.vocab), dtype=np.float32)
        for t, n in collections.Counter(tok(q)).items():
            if t in s.vocab: v[s.vocab[t]] = (1 + math.log(n)) * s.idf[s.vocab[t]]
        v = v @ s.V; v /= np.linalg.norm(v) + 1e-9
        return s.D @ v

def rrf(*score_arrays, k=60):
    out = np.zeros(len(score_arrays[0]))
    for sc in score_arrays:
        rank = np.empty(len(sc), dtype=int); rank[np.argsort(-sc)] = np.arange(len(sc)); out += 1 / (k + rank + 1)
    return out
