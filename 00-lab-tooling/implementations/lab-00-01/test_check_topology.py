"""Kiểm thử bộ kiểm topology bằng dữ liệu `ip -j` giả (không cần root)."""
import unittest

import check_topology as c


def host(n, up=True, v6=True):
    info = [{"local": f"10.10.0.1{n}", "prefixlen": 24}]
    if v6:
        info.append({"local": f"fd00:10::1{n}", "prefixlen": 64})
    return [{"ifname": "lo"}, {"ifname": "eth0", "flags": ["UP"] if up else [], "addr_info": info}]


SW = [{"ifname": "br0", "flags": ["UP"], "linkinfo": {"info_kind": "bridge"}}] + [
    {"ifname": f"p{n}", "flags": ["UP"], "master": "br0"} for n in (1, 2, 3)]


class Checks(unittest.TestCase):
    def test_good(self):
        self.assertEqual(c.check_host("nilab-h1", host(1)), [])
        self.assertEqual(c.check_switch(SW), [])

    def test_missing_ipv6_and_down(self):
        self.assertEqual(len(c.check_host("nilab-h2", host(2, up=False, v6=False))), 2)

    def test_missing_port(self):
        self.assertEqual(len(c.check_switch(SW[:-1])), 1)

    def test_not_a_bridge(self):
        self.assertTrue(c.check_switch([{"ifname": "br0", "flags": ["UP"]}]))


if __name__ == "__main__":
    unittest.main()
