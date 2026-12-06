"""Compare two transcriptions of the same letter group by group (longest matching blocks).
usage: python3 src/compare_body.py second/body_codex/no38.txt second/body_sonnet/no38.txt [-v]
agreement = matched groups / the longer of the two."""
import sys, difflib

def load(p):
    return [x for l in open(p, encoding='utf-8') if not l.startswith('#') for x in l.split()]

def agreement(a, b):
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    m = sum(x.size for x in sm.get_matching_blocks()); return m, max(len(a), len(b)), sm

if __name__ == '__main__':
    a, b = load(sys.argv[1]), load(sys.argv[2]); m, n, sm = agreement(a, b)
    print(f'A {len(a)} groups / B {len(b)} groups / matched {m} = {100*m/n:.1f}%')
    if '-v' in sys.argv:
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != 'equal':
                print(f'{op:7s} A[{i1}] {" ".join(a[i1:i2]) or "-"} | B[{j1}] {" ".join(b[j1:j2]) or "-"}')
