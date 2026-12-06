"""Shared loaders. Run every script from the repository root."""
import re, unicodedata

LETTERS_24 = ['38', '39', '40', '41']  # key: F 474 image 24


def load_key(path):
    """number -> value (the whole cell, alternative endings included)."""
    key = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        p = line.rstrip('\n').split('\t')
        if p[0].strip().isdigit():
            key[int(p[0])] = p[1] if len(p) > 1 else ''
    return key


def load_groups(path):
    """Cipher groups of a transcription, in order. Struck-out groups [x ...] are dropped,
    interlinear insertions {...} are kept in place."""
    t = open(path, encoding='utf-8').read()
    t = re.sub(r'\[x [^\]]*\]', '', t).replace('{', '').replace('}', '')
    return [x for l in t.splitlines() if not l.startswith('#') for x in l.split()]


def number(group):
    return int(re.sub(r'\D', '', group) or 0)


def norm(s):
    """Letters only, lower case, no accents; '?' dropped; for 'a/b' the first candidate."""
    s = s.split('/')[0].replace('?', '').strip()
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z]', '', s)
