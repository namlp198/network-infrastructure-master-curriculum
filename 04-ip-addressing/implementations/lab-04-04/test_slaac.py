"""Đặc tả nghiệm thu LAB-04-04. Bạn viết slaac.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_slaac
eui64_address(prefix, mac) -> địa chỉ IPv6 rút gọn; prefix khác /64 -> ValueError
parse_ra(icmpv6) -> {"hop_limit", "managed", "other", "router_lifetime",
                     "prefixes": [{"prefix", "on_link", "autonomous", "valid", "preferred"}]}
  Không phải RA -> ValueError; option độ dài 0 -> ValueError
"""
import unittest

import send_ra
import slaac as s


class Slaac(unittest.TestCase):
    def test_eui64(self):
        self.assertEqual(s.eui64_address("fd00:1::/64", "02:00:00:aa:bb:cc"), "fd00:1::ff:feaa:bbcc")
        self.assertEqual(s.eui64_address("fe80::/64", "00:1b:21:3c:4d:5e"), "fe80::21b:21ff:fe3c:4d5e")
        with self.assertRaises(ValueError):
            s.eui64_address("fd00::/56", "02:00:00:00:00:01")

    def test_ra(self):
        r = s.parse_ra(send_ra.build_ra("fd00:40:1::/64", other=True))
        self.assertEqual((r["hop_limit"], r["managed"], r["other"], r["router_lifetime"]), (64, False, True, 1800))
        self.assertEqual(r["prefixes"], [{"prefix": "fd00:40:1::/64", "on_link": True, "autonomous": True,
                                          "valid": 86400, "preferred": 14400}])

    def test_bad(self):
        for bad in (b"\x80" + bytes(20), send_ra.build_ra("fd00::/64")[:16] + bytes(8)):
            with self.assertRaises(ValueError):
                s.parse_ra(bad)


if __name__ == "__main__":
    unittest.main()
