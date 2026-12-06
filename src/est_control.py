"""Control for the values guessed from context ({ } in docs/READING.md), nos. 38-41.
The guessed values are put in; then only those positions are filled with random values of the table
(1000 times) and the 4-gram score is compared, over the whole text and over 2 groups on each side.
Guessed positions: 818 -> in (everywhere); 878 -> in before 30 or 437 or after 513;
1167 -> M after 99, 14 or 1140 and before 13, 727, 1120 or 150.
usage: python3 src/est_control.py"""
import random
from common import load_groups, number, LETTERS_24
from score import model
from control import prepared

sc = model(); key = prepared('data/key/f474_image24.tsv')
seq = [number(g) for n in LETTERS_24 for g in load_groups(f'data/transcription/no{n}.txt')]
est = {}
for i, c in enumerate(seq):
    nx = seq[i+1] if i + 1 < len(seq) else 0; pv = seq[i-1] if i else 0
    if c == 818: est[i] = 'in'
    elif c == 878 and (nx in (30, 437) or pv == 513): est[i] = 'in'
    elif c == 1167 and pv in (99, 14, 1140) and nx in (13, 727, 1120, 150): est[i] = 'm'
real_vals = [est.get(i, key.get(c, '')) for i, c in enumerate(seq)]
pool = [v for v in key.values() if v]

def run(f, seed):
    real = f(real_vals); rnd = random.Random(seed); ge = 0
    for _ in range(1000):
        vals = list(real_vals)
        for i in est: vals[i] = rnd.choice(pool)
        ge += f(vals) >= real
    return ge

whole = lambda v: sc(''.join(v))
local = lambda v: sum(sc(''.join(v[max(0, i-2):i+3])) for i in est)
print(f'guessed positions: {len(est)}')
print(f'whole text: shuffled >= real {run(whole, 1)}/1000; around the guesses: {run(local, 2)}/1000')
