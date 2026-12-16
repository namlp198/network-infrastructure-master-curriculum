"""Đặc tả nghiệm thu LAB-01-03. Bạn viết goodput.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_goodput
payload(mtu=1500, ipv6=False, udp=False, timestamps=True) -> byte dữ liệu ứng dụng mỗi frame
    header: IPv4 20, IPv6 40, TCP 20 (+12 nếu timestamps), UDP 8
efficiency(..., vlan=False, emulated=False) -> goodput / tốc độ link
    emulated=False: Ethernet thật, mỗi frame tốn mtu + 38 byte (+4 nếu VLAN)
    emulated=True : netem rate chỉ tính mtu + 14 byte (+4 nếu VLAN)
goodput_mbps(link_mbps, **kw) -> float
"""
import unittest

import goodput as g


class Goodput(unittest.TestCase):
    def test_payload(self):
        self.assertEqual(g.payload(), 1448)
        self.assertEqual(g.payload(timestamps=False), 1460)
        self.assertEqual(g.payload(ipv6=True), 1428)
        self.assertEqual(g.payload(udp=True), 1472)

    def test_ethernet(self):
        self.assertAlmostEqual(g.goodput_mbps(1000), 1000 * 1448 / 1538)
        self.assertAlmostEqual(g.goodput_mbps(1000, vlan=True), 1000 * 1448 / 1542)

    def test_emulated(self):
        self.assertAlmostEqual(g.efficiency(emulated=True), 1448 / 1514)

    def test_jumbo_is_better(self):
        self.assertGreater(g.efficiency(mtu=9000), g.efficiency())


if __name__ == "__main__":
    unittest.main()
