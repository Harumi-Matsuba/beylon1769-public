"""Share of cipher groups that read as words, per letter, measured from docs/READING.md.
A group counts as not reading when its number stands inside [ ] (no sense found) or { } (value
guessed from context, not used). Lines starting with '- ' (notes) and '（nul' (nulls after the
end mark) are skipped. The number of groups comes from data/transcription/noNN.txt.
usage: python3 src/count_readable.py"""
import re
from common import load_groups

def count(reading='docs/READING.md'):
    secs = re.split(r'^## no\. (\d+)', open(reading, encoding='utf-8').read(), flags=re.M)
    res = {}
    for i in range(1, len(secs), 2):
        n, body = secs[i], secs[i + 1]
        total = len(load_groups(f'data/transcription/no{n}.txt'))
        body = '\n'.join(l for l in body.splitlines() if not l.startswith(('- ', '（nul', '(nul')))
        sq = sum(len(re.findall(r'\b\d{1,4}\b', m)) for m in re.findall(r'\[([^\]]*)\]', body))
        cu = sum(len(re.findall(r'\b\d{1,4}\b', m)) for m in re.findall(r'\{([^}]*)\}', body))
        res[n] = (total, sq, cu, (total - sq - cu) / total)
    return res

if __name__ == '__main__':
    for n, (t, sq, cu, r) in count().items():
        print(f'no. {n}: groups {t}, unread [ ] {sq}, guessed {{ }} {cu}, reading {100*r:.1f}%')
