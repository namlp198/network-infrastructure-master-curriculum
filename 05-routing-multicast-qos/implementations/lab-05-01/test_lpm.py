"""Đặc tả nghiệm thu LAB-05-01. Bạn viết lpm.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_lpm
route = {"prefix", "via" (None nếu connected), "dev" (chỉ route connected), "ad", "metric"}
fib(routes) -> {prefix: [route tốt nhất...]}  (AD thấp, rồi metric thấp; hòa = ECMP)
lookup(routes, dst) -> list[(next_hop, dev)] sắp xếp; next_hop = dst nếu connected.
  next-hop không nối trực tiếp thì tra đệ quy. Không có đường hoặc đệ quy quá 8 -> [].
  route "via": "blackhole" -> [].
"""
import unittest

import lpm


def r(prefix, via=None, dev=None, ad=1, metric=0):
    return {"prefix": prefix, "via": via, "dev": dev, "ad": ad, "metric": metric}


BASE = [r("10.0.12.0/30", dev="to2", ad=0), r("10.0.13.0/30", dev="to3", ad=0)]


class Lpm(unittest.TestCase):
    def test_longest_prefix_beats_ad(self):
        t = BASE + [r("10.0.0.0/8", "10.0.12.2", ad=1), r("10.9.0.0/24", "10.0.13.2", ad=110)]
        self.assertEqual(lpm.lookup(t, "10.9.0.5"), [("10.0.13.2", "to3")])

    def test_ad_metric_ecmp(self):
        t = BASE + [r("10.9.0.0/24", "10.0.12.2", ad=110, metric=20), r("10.9.0.0/24", "10.0.13.2", ad=110, metric=10)]
        self.assertEqual(lpm.lookup(t, "10.9.0.5"), [("10.0.13.2", "to3")])
        t.append(r("10.9.0.0/24", "10.0.12.2", ad=110, metric=10))
        self.assertEqual(len(lpm.lookup(t, "10.9.0.5")), 2)
        t.append(r("10.9.0.0/24", "10.0.12.2", ad=1, metric=999))
        self.assertEqual(lpm.lookup(t, "10.9.0.5"), [("10.0.12.2", "to2")])

    def test_recursive_and_connected(self):
        t = BASE + [r("10.9.0.0/24", "10.0.99.1"), r("10.0.99.0/24", "10.0.12.2")]
        self.assertEqual(lpm.lookup(t, "10.9.0.5"), [("10.0.12.2", "to2")])
        self.assertEqual(lpm.lookup(t, "10.0.13.2"), [("10.0.13.2", "to3")])

    def test_no_route_blackhole_loop(self):
        self.assertEqual(lpm.lookup(BASE, "8.8.8.8"), [])
        t = BASE + [r("0.0.0.0/0", "10.0.12.2"), r("10.9.0.0/16", "blackhole")]
        self.assertEqual(lpm.lookup(t, "10.9.1.1"), [])
        self.assertEqual(lpm.lookup([r("10.1.0.0/16", "10.1.0.1")], "10.1.2.3"), [])

    def test_ipv6(self):
        t = [r("fd00:13::/64", dev="to3", ad=0), r("::/0", "fd00:13::2")]
        self.assertEqual(lpm.lookup(t, "2001:db8::1"), [("fd00:13::2", "to3")])


if __name__ == "__main__":
    unittest.main()
