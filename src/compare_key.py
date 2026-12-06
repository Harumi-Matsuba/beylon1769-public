"""Compare an independent reading of a key table with data/key/, value by value.
usage: python3 src/compare_key.py image24 second/key_codex/image24_col*.tsv
       python3 src/compare_key.py image18 second/key_codex/image18_row*.tsv
Values are compared as letters only (lower case, no accents, '?' and punctuation dropped; for 'a/b'
the first candidate). For image 18, where a number has several entries, any shared value counts.
Reported: all numbers, and the numbers used in the letters (38-41 for image 24, 42 for image 18).
Note: data/key/ is the corrected table, so the result is the agreement with the published key;
the values before correction are given in docs/METHOD.md."""
import sys, collections
from common import load_groups, number, norm

def load_multi(paths):
    d = collections.defaultdict(list)
    for p in paths:
        for line in open(p, encoding='utf-8'):
            if line.startswith('#'): continue
            q = line.rstrip('\n').split('\t')
            if q[0].strip().isdigit(): d[int(q[0])].append(q[1] if len(q) > 1 else '')
    return d

if __name__ == '__main__':
    which = sys.argv[1]
    mine = load_multi([f'data/key/f474_{which}.tsv']); other = load_multi(sys.argv[2:])
    letters = ['38', '39', '40', '41'] if which == 'image24' else ['42']
    used = {number(g) for n in letters for g in load_groups(f'data/transcription/no{n}.txt')}
    both = [k for k in sorted(other) if any(norm(v) for v in mine.get(k, []))]
    ok = [k for k in both if {norm(v) for v in mine[k]} & {norm(v) for v in other[k]}]
    bu = [k for k in both if k in used]; oku = [k for k in bu if k in ok]
    print(f'all: {len(ok)}/{len(both)} = {100*len(ok)/len(both):.1f}%   used in the letters: {len(oku)}/{len(bu)} = {100*len(oku)/len(bu):.1f}%')
    if True:
        for k in both:
            if k not in ok and k in used: print(f'{k}\tkey: {" / ".join(mine[k])}\tother: {" / ".join(other[k])}')
