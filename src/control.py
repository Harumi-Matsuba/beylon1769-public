"""Control: shuffle the values of the key table 1000 times and score the decrypt each time.
usage: python3 src/control.py data/key/f474_image24.tsv data/transcription/no38.txt [...]
Punctuation names, nulls and titles beginning 'M.' are left out of the score (value ''); for the
image 18 table, numbers above 828 (nulls and the last entries) too. Only the first form of a cell is used."""
import sys, random
from common import load_key, load_groups, number
from score import model, norm

def prepared(path):
    key = {}
    for k, v in load_key(path).items():
        if any(w in v.lower() for w in ('nul', 'point', 'punct', 'virg', 'annulant', 'duplicat')) or v.startswith('M.') \
                or (k >= 829 and 'image18' in path):
            v = ''
        key[k] = norm(v.split(',')[0].rstrip('?'))
    return key

if __name__ == '__main__':
    sc = model(); key = prepared(sys.argv[1])
    seq = [number(g) for p in sys.argv[2:] for g in load_groups(p)]
    real = sc(''.join(key.get(n, '') for n in seq))
    ks = list(key); vs = [key[k] for k in ks]; rnd = random.Random(1); ge = 0; best = -99
    for _ in range(1000):
        rnd.shuffle(vs); k2 = dict(zip(ks, vs)); s = sc(''.join(k2.get(n, '') for n in seq)); best = max(best, s); ge += s >= real
    print(f'real key: {real:.3f}  best shuffled: {best:.3f}  shuffled >= real: {ge}/1000')
