"""game.js의 셈을 파이썬으로 따로 세어 견주고, 페이지에 쓴 말을 확인한다: python test/test_seats.py (Node.js가 있어야 한다)"""
import json, pathlib, subprocess, unittest
from fractions import Fraction as F
H = pathlib.Path(__file__).parent.parent
JS = "const g=require('./game.js');const o={};for(const u of[30,99,999])for(let p=2;p<13;p++)o[p+'|'+u]=g.seats(p,u);console.log(JSON.stringify(o))"


def digits(n):
    c = 0
    while n: n, d = divmod(n, 10); c += d in (3, 6, 9)
    return c


def seats(p, u):
    return [[sum(digits(n) > 0 for n in range(s, u + 1, p)), len(range(s, u + 1, p)), sum(digits(n) for n in range(s, u + 1, p))] for s in range(1, p + 1)]


class T(unittest.TestCase):
    def test_same(self):
        o = json.loads(subprocess.run(['node', '-e', JS], cwd=H, capture_output=True, text=True, check=True).stdout)
        self.assertEqual(len(o), 33)
        for k, v in o.items(): self.assertEqual(v, seats(*map(int, k.split('|'))), k)
    def test_ten(self):
        r = [a == b for a, b, _ in seats(10, 99)]; self.assertEqual([i + 1 for i, x in enumerate(r) if x], [3, 6, 9])
    def test_even(self):
        s = {p: max(F(a, b) for a, b, _ in seats(p, 99)) - min(F(a, b) for a, b, _ in seats(p, 99)) for p in range(2, 13)}
        m = min(s.values()); self.assertEqual([p for p in s if s[p] == m], [3, 9]); self.assertEqual(max(s, key=s.get), 10)


if __name__ == '__main__':
    unittest.main()
