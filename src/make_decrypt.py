"""Write data/decrypt/noNN.txt: each line of the transcription with the table value of every group
under it ('|' between groups; [n] = number not in the table). Comment lines (#) are copied.
usage: python3 src/make_decrypt.py"""
import os, re
from common import load_key, number

KEYS = {n: 'data/key/f474_image24.tsv' for n in ['38', '39', '40', '41']}
KEYS['42'] = 'data/key/f474_image18.tsv'
os.makedirs('data/decrypt', exist_ok=True)
for n, kp in KEYS.items():
    key = load_key(kp); out = [f'# no. {n}, looked up in {kp}. Under each line: the full table value of each group.']
    for line in open(f'data/transcription/no{n}.txt', encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('#') or not line.strip():
            out.append(line); continue
        t = re.sub(r'\[x [^\]]*\]', lambda m: m.group(0).replace(' ', '_'), line)
        vals = []
        for g in t.split():
            if g.startswith('[x_'):
                vals.append('(struck out)'); continue
            v = key.get(number(g), '')
            vals.append(v if v else f'[{g}]')
        out.append(line); out.append('   ' + ' | '.join(vals))
    open(f'data/decrypt/no{n}.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(n, len(out))
