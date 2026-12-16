"""Đặc tả nghiệm thu LAB-04-05. Bạn viết napt.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_napt
Napt(public_ip, first_port=61000, udp_timeout=30, tcp_timeout=3600)
  forward(proto, public_port, private_ip, private_port)            port forwarding tĩnh
  outbound(proto, src, sport, dst, dport, t) -> (public_ip, public_port)
  inbound(proto, src, sport, public_port, t) -> (private_ip, private_port) | None
Ánh xạ động chỉ nhận trả lời từ đúng (dst, dport) đã gọi (kiểu chặt, như Linux conntrack).
Giữ nguyên port nguồn nếu còn trống, không thì lấy từ first_port. Mỗi gói làm mới thời hạn.
"""
import unittest

import napt


class Napt(unittest.TestCase):
    def setUp(self):
        self.n = napt.Napt("203.0.113.1")

    def test_keep_port_then_allocate(self):
        a = self.n.outbound("udp", "10.0.0.5", 5000, "198.51.100.7", 53, 0)
        b = self.n.outbound("udp", "10.0.0.6", 5000, "198.51.100.7", 53, 0)
        self.assertEqual((a, b), (("203.0.113.1", 5000), ("203.0.113.1", 61000)))
        self.assertEqual(self.n.inbound("udp", "198.51.100.7", 53, 61000, 1), ("10.0.0.6", 5000))
        self.assertEqual(self.n.outbound("udp", "10.0.0.5", 5000, "198.51.100.7", 53, 1), a)

    def test_only_peer_may_reply(self):
        self.n.outbound("udp", "10.0.0.5", 5000, "198.51.100.7", 53, 0)
        self.assertIsNone(self.n.inbound("udp", "198.51.100.8", 53, 5000, 1))
        self.assertIsNone(self.n.inbound("tcp", "198.51.100.7", 53, 5000, 1))

    def test_timeout_and_refresh(self):
        self.n.outbound("udp", "10.0.0.5", 5000, "198.51.100.7", 53, 0)
        self.assertIsNotNone(self.n.inbound("udp", "198.51.100.7", 53, 5000, 29))
        self.assertIsNotNone(self.n.inbound("udp", "198.51.100.7", 53, 5000, 58))
        self.assertIsNone(self.n.inbound("udp", "198.51.100.7", 53, 5000, 89))

    def test_tcp_lives_longer(self):
        self.n.outbound("tcp", "10.0.0.5", 5000, "198.51.100.7", 80, 0)
        self.assertIsNotNone(self.n.inbound("tcp", "198.51.100.7", 80, 5000, 600))

    def test_port_forward(self):
        self.assertIsNone(self.n.inbound("tcp", "198.51.100.9", 1234, 8080, 0))
        self.n.forward("tcp", 8080, "10.0.0.5", 80)
        self.assertEqual(self.n.inbound("tcp", "198.51.100.9", 1234, 8080, 10**6), ("10.0.0.5", 80))


if __name__ == "__main__":
    unittest.main()
