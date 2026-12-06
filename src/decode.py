"""Look the transcribed groups up in a key table.
usage: python3 src/decode.py data/key/f474_image24.tsv data/transcription/no38.txt [--full]
Only the first form of each cell is printed unless --full; the reader chooses the ending.
Numbers missing from the table are printed as [n]."""
import sys
from common import load_key, load_groups, number

def decode(key, groups, full=False):
    out = []
    for g in groups:
        v = key.get(number(g), '')
        out.append(f'[{g}]' if not v else (v if full else v.split(',')[0]).replace(' ', '_'))
    return out

if __name__ == '__main__':
    key = load_key(sys.argv[1]); full = '--full' in sys.argv
    for p in [a for a in sys.argv[2:] if not a.startswith('--')]:
        print('==', p); print(' '.join(decode(key, load_groups(p), full))); print()
