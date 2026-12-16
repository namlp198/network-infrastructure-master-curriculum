"""Đặc tả nghiệm thu LAB-05-02. Bạn viết spf.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_spf
spf(links, root) -> {node: (cost, [next hop đầu tiên từ root, đã sắp xếp])}
links = [(a, b, cost_a_ra, cost_b_ra)]; không gồm root; node không tới được thì không có.
"""
import unittest

import spf as s

TRI = [("r1", "r2", 10, 10), ("r1", "r3", 10, 10), ("r2", "r3", 10, 10)]


class Spf(unittest.TestCase):
    def test_triangle(self):
        self.assertEqual(s.spf(TRI, "r1"), {"r2": (10, ["r2"]), "r3": (10, ["r3"])})

    def test_failover(self):
        self.assertEqual(s.spf([TRI[0], TRI[2]], "r1")["r3"], (20, ["r2"]))

    def test_ecmp(self):
        links = [("a", "b", 1, 1), ("a", "c", 1, 1), ("b", "d", 1, 1), ("c", "d", 1, 1), ("d", "e", 1, 1)]
        got = s.spf(links, "a")
        self.assertEqual(got["d"], (2, ["b", "c"]))
        self.assertEqual(got["e"], (3, ["b", "c"]))

    def test_cost_is_per_direction(self):
        links = [("a", "b", 100, 1), ("a", "c", 1, 1), ("c", "b", 1, 1)]
        self.assertEqual(s.spf(links, "a")["b"], (2, ["c"]))
        self.assertEqual(s.spf(links, "b")["a"], (1, ["a"]))

    def test_unreachable(self):
        self.assertNotIn("z", s.spf(TRI + [("y", "z", 1, 1)], "r1"))


if __name__ == "__main__":
    unittest.main()
