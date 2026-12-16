"""Đặc tả nghiệm thu LAB-02-05. Bạn viết pmtu.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_pmtu
mss(mtu, ipv6=False)      -> MSS công bố trong SYN
ping_size(mtu, ipv6=False)-> giá trị -s của ping để packet IP đúng bằng mtu
find_pmtu(probe, lo=1280, hi=9000) -> MTU lớn nhất mà probe(mtu) trả True (đơn điệu);
                             không qua được cả lo -> ValueError
reported_mtu(text)        -> int|None: MTU trong dòng lỗi của ping
                             ("Frag needed and DF set (mtu = 1400)", "Packet too big: mtu=1400",
                              "message too long, mtu=1500")
"""
import unittest

import pmtu as p


class Pmtu(unittest.TestCase):
    def test_sizes(self):
        self.assertEqual((p.mss(1500), p.mss(1500, ipv6=True)), (1460, 1440))
        self.assertEqual((p.ping_size(1500), p.ping_size(1500, ipv6=True)), (1472, 1452))

    def test_search(self):
        for real in (1280, 1400, 1500, 9000):
            calls = []
            got = p.find_pmtu(lambda m: calls.append(m) or m <= real)
            self.assertEqual(got, real)
            self.assertLessEqual(len(calls), 16)

    def test_unreachable(self):
        with self.assertRaises(ValueError):
            p.find_pmtu(lambda m: False)

    def test_reported(self):
        self.assertEqual(p.reported_mtu("From 10.20.1.1 icmp_seq=1 Frag needed and DF set (mtu = 1400)"), 1400)
        self.assertEqual(p.reported_mtu("From fd00:20:1::1 icmp_seq=1 Packet too big: mtu=1400"), 1400)
        self.assertEqual(p.reported_mtu("ping: local error: message too long, mtu=1500"), 1500)
        self.assertIsNone(p.reported_mtu("64 bytes from 10.0.0.1: time=1 ms"))


if __name__ == "__main__":
    unittest.main()
