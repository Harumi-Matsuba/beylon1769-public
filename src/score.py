"""French letter 4-gram score (mean log P(c4 | c1..c3)) from the texts in corpus/ (src/get_corpus.sh)."""
import glob, math, collections, unicodedata, re

def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); return re.sub(r'[^a-z]', '', s)

def model():
    txt = ''
    files = sorted(glob.glob('corpus/pg*.txt'))
    if not files:
        raise SystemExit('corpus/ is empty: run sh src/get_corpus.sh first')
    for p in files:
        t = open(p, encoding='utf-8', errors='replace').read()
        a = t.find('*** START'); b = t.find('*** END'); txt += norm(t[a:b])
    q = collections.Counter(txt[i:i+4] for i in range(len(txt) - 3))
    t3 = collections.Counter(txt[i:i+3] for i in range(len(txt) - 2))
    def sc(s):
        return sum(math.log((q[s[i:i+4]] + 0.01) / (t3[s[i:i+3]] + 0.26)) for i in range(len(s) - 3)) / max(1, len(s) - 3)
    return sc
