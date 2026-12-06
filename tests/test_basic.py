import os, sys, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src')); os.chdir(ROOT)
from common import load_key, load_groups, number, norm
from decode import decode
from count_readable import count
from compare_body import agreement, load as load_body


class Test(unittest.TestCase):
    def test_group_counts(self):
        n = {k: len(load_groups(f'data/transcription/no{k}.txt')) for k in ['38', '39', '40', '41', '42']}
        self.assertEqual(n, {'38': 1071, '39': 475, '40': 332, '41': 915, '42': 201})

    def test_decode_opening_of_40(self):
        key = load_key('data/key/f474_image24.tsv')
        out = decode(key, load_groups('data/transcription/no40.txt'))
        self.assertEqual(out[2:5], ['La_Haye', 'le', 'neuf'])

    def test_key_values_checked_on_the_image(self):
        key = load_key('data/key/f474_image24.tsv')
        for n, v in [(99, 'pour'), (939, 'point'), (1078, 'oient'), (445, 'don')]:
            self.assertEqual(key[n].split(',')[0], v)

    def test_readable_share(self):
        r = {k: round(100 * v[3], 1) for k, v in count().items()}
        self.assertEqual(r, {'38': 96.5, '39': 95.6, '40': 97.3, '41': 93.8, '42': 98.0})

    def test_second_readings(self):
        got = {}
        for k in ['38', '39', '40', '41']:
            m, t, _ = agreement(load_body(f'second/body_codex/no{k}.txt'), load_body(f'second/body_sonnet/no{k}.txt'))
            got[k] = round(100 * m / t, 1)
        self.assertEqual(got, {'38': 94.6, '39': 93.6, '40': 95.5, '41': 95.9})

    def test_norm(self):
        self.assertEqual(norm('Ki/hi?'), 'ki'); self.assertEqual(norm('Déclar, e'), 'declare')


if __name__ == '__main__':
    unittest.main()
