"""Fetch full public transcripts from dwarkesh.com (Substack JSON) into data/<slug>.json.
Output: list of "P|text" / "H|text" strings (paragraphs / headings), in page order.
Polite: one request per slug, 3s apart. Data stays local (data/ is not committed)."""
import json, sys, time, urllib.request
from html.parser import HTMLParser
SLUGS = ["andy-matuschak", "david-reich", "eliezer-yudkowsky", "patrick-mckenzie", "ryan-greenblatt"]
class P(HTMLParser):
    def __init__(s): super().__init__(); s.out = []; s.tag = None; s.buf = []
    def handle_starttag(s, t, a):
        if t in ("p", "h1", "h2", "h3", "h4"): s.tag, s.buf = t, []
    def handle_data(s, d):
        if s.tag: s.buf.append(d)
    def handle_endtag(s, t):
        if t == s.tag:
            txt = " ".join("".join(s.buf).split())
            if len(txt) > 2: s.out.append(("H" if t != "p" else "P") + "|" + txt)
            s.tag = None
def fetch(slug):
    req = urllib.request.Request(f"https://www.dwarkesh.com/api/v1/posts/{slug}", headers={"User-Agent": "Mozilla/5.0"})
    body = json.load(urllib.request.urlopen(req, timeout=30))["body_html"]
    p = P(); p.feed(body); return p.out
if __name__ == "__main__":
    for s in (sys.argv[1:] or SLUGS):
        els = fetch(s); json.dump(els, open(f"data/{s}.json", "w"))
        print(s, len(els), "elements", sum(len(e) for e in els), "chars"); time.sleep(3)
