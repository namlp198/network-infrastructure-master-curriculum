"""Đặc tả nghiệm thu LAB-05-06. Bạn viết rpf.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_rpf
routes = [(prefix, interface)]
check(routes, source, in_if) -> True nếu in_if là interface của prefix dài nhất khớp source
forward(routes, oifs, source, group, in_if) -> list interface đi ra (đã sắp xếp)
  oifs = {group: {interface có người nhận}}. Trượt RPF -> []; group 224.0.0.0/24 -> [];
  không gửi ngược ra in_if.
"""
import unittest

import rpf

ROUTES = [("0.0.0.0/0", "wan"), ("10.51.1.0/24", "to1"), ("10.51.0.0/16", "to2")]
OIFS = {"239.1.1.1": {"lan", "to1", "to2"}}


class Rpf(unittest.TestCase):
    def test_check_uses_longest_prefix_of_source(self):
        self.assertTrue(rpf.check(ROUTES, "10.51.1.10", "to1"))
        self.assertFalse(rpf.check(ROUTES, "10.51.1.10", "to2"))
        self.assertTrue(rpf.check(ROUTES, "8.8.8.8", "wan"))
        self.assertFalse(rpf.check(ROUTES[1:], "8.8.8.8", "wan"))

    def test_forward(self):
        self.assertEqual(rpf.forward(ROUTES, OIFS, "10.51.1.10", "239.1.1.1", "to1"), ["lan", "to2"])
        self.assertEqual(rpf.forward(ROUTES, OIFS, "10.51.1.10", "239.1.1.1", "to2"), [])
        self.assertEqual(rpf.forward(ROUTES, OIFS, "10.51.1.10", "239.2.2.2", "to1"), [])

    def test_link_local_group_never_routed(self):
        self.assertEqual(rpf.forward(ROUTES, {"224.0.0.251": {"lan"}}, "10.51.1.10", "224.0.0.251", "to1"), [])


if __name__ == "__main__":
    unittest.main()
