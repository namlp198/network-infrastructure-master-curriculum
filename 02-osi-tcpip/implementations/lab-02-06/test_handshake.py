"""Đặc tả nghiệm thu LAB-02-06. Bạn viết handshake.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_handshake
Đầu vào là dòng in bởi:
  curl -w '%{time_connect} %{time_appconnect} %{time_starttransfer}\\n' ...   (giây)
rtts(line, rtt_ms) -> {"tcp": x, "tls": y, "request": z}: số RTT (làm tròn) của mỗi giai đoạn
expected_rtts(protocol, resumed=False, early_data=False) -> số RTT trước khi GỬI được yêu cầu:
  "tls1.2" (TCP+TLS): 3, nối lại 2 · "tls1.3": 2, nối lại 2, có early data 1
  "quic": 1, nối lại 1, có early data 0 · early data mà không nối lại -> ValueError
"""
import unittest

import handshake as h


class Handshake(unittest.TestCase):
    def test_rtts(self):
        self.assertEqual(h.rtts("0.101 0.205 0.309", 100), {"tcp": 1, "tls": 1, "request": 1})
        self.assertEqual(h.rtts("0.100 0.302 0.404", 100), {"tcp": 1, "tls": 2, "request": 1})

    def test_expected(self):
        self.assertEqual([h.expected_rtts("tls1.2"), h.expected_rtts("tls1.3"), h.expected_rtts("quic")], [3, 2, 1])
        self.assertEqual(h.expected_rtts("tls1.2", resumed=True), 2)
        self.assertEqual(h.expected_rtts("tls1.3", resumed=True, early_data=True), 1)
        self.assertEqual(h.expected_rtts("quic", resumed=True, early_data=True), 0)

    def test_early_data_needs_resumption(self):
        with self.assertRaises(ValueError):
            h.expected_rtts("quic", early_data=True)


if __name__ == "__main__":
    unittest.main()
