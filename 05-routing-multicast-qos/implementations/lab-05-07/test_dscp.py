"""Đặc tả nghiệm thu LAB-05-07. Bạn viết dscp.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_dscp
value(name) -> DSCP ("CS0".."CS7", "AFxy", "EF"; không phân biệt hoa thường; sai -> ValueError)
tos(name) -> byte ToS với ECN=0
read(ip_packet) -> (dscp, ecn) cho IPv4 hoặc IPv6
pcp(dscp) -> 3 bit cao của DSCP (ánh xạ mặc định đơn giản)
"""
import unittest

import dscp as d


class Dscp(unittest.TestCase):
    def test_values(self):
        self.assertEqual([d.value(n) for n in ("CS0", "CS1", "AF21", "af41", "EF", "CS6")], [0, 8, 18, 34, 46, 48])
        self.assertEqual((d.tos("EF"), d.tos("AF21")), (0xB8, 0x48))
        for bad in ("AF51", "AF14", "CS8", "XX"):
            with self.assertRaises(ValueError):
                d.value(bad)

    def test_read(self):
        self.assertEqual(d.read(bytes([0x45, 0xB9]) + bytes(18)), (46, 1))
        # IPv6: version 6, traffic class 0x48 nằm vắt qua hai byte đầu
        self.assertEqual(d.read(bytes([0x64, 0x80]) + bytes(38)), (18, 0))

    def test_pcp(self):
        self.assertEqual((d.pcp(46), d.pcp(18), d.pcp(0)), (5, 2, 0))


if __name__ == "__main__":
    unittest.main()
