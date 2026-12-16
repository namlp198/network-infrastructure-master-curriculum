"""Đặc tả nghiệm thu LAB-01-04. Bạn viết udpstats.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_udpstats
load(text) -> (sent, [(seq, send_ns, recv_ns), ...])   theo thứ tự nhận
analyze(sent, records) -> dict:
  received        số seq khác nhau nhận được
  lost            sent - received
  lost_percent
  duplicates      số bản ghi lặp seq
  reordered       số gói (không lặp) đến sau một gói có seq lớn hơn
  jitter_ms       RFC 3550: D = (r_i - r_{i-1}) - (s_i - s_{i-1}); J += (|D| - J) / 16
  max_gap_ms      khoảng cách lớn nhất giữa hai lần nhận liên tiếp
Bỏ qua bản lặp khi tính jitter và gap.
"""
import unittest

import udpstats as u

MS = 1_000_000


class UdpStats(unittest.TestCase):
    def test_load(self):
        self.assertEqual(u.load("# sent=3\n0,10,20\n2,30,40\n"), (3, [(0, 10, 20), (2, 30, 40)]))

    def test_perfect_stream(self):
        r = u.analyze(3, [(i, i * 10 * MS, i * 10 * MS + 5 * MS) for i in range(3)])
        self.assertEqual((r["received"], r["lost"], r["duplicates"], r["reordered"]), (3, 0, 0, 0))
        self.assertEqual(r["jitter_ms"], 0)
        self.assertAlmostEqual(r["max_gap_ms"], 10)

    def test_loss_dup_reorder(self):
        recs = [(0, 0, 0), (2, 20 * MS, 20 * MS), (1, 10 * MS, 21 * MS), (1, 10 * MS, 22 * MS)]
        r = u.analyze(5, recs)
        self.assertEqual((r["received"], r["lost"], r["duplicates"], r["reordered"]), (3, 2, 1, 1))
        self.assertAlmostEqual(r["lost_percent"], 40.0)

    def test_jitter(self):
        r = u.analyze(2, [(0, 0, 100 * MS), (1, 10 * MS, 126 * MS)])   # D = 16 ms
        self.assertAlmostEqual(r["jitter_ms"], 1.0)

    def test_nothing_received(self):
        r = u.analyze(4, [])
        self.assertEqual((r["lost"], r["lost_percent"], r["jitter_ms"], r["max_gap_ms"]), (4, 100.0, 0, 0))


if __name__ == "__main__":
    unittest.main()
