"""Đặc tả nghiệm thu LAB-05-08. Bạn viết flowstats.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_flowstats
summary(rtts) -> {"loss_pct","p50","p99","max","jitter"}; rtts = list rtt_ms, None = mất
  percentile kiểu nearest-rank; jitter = trung bình |chênh| giữa hai mẫu nhận liên tiếp;
  không nhận gói nào -> p50/p99/max/jitter = None
queue_delay_ms(packets, size_bytes, rate_bps) -> thời gian xả hết hàng đợi
"""
import unittest

import flowstats as f


class Stats(unittest.TestCase):
    def test_summary(self):
        s = f.summary([10.0, None, 14.0, 12.0])
        self.assertEqual((s["loss_pct"], s["p50"], s["p99"], s["max"], s["jitter"]), (25.0, 12.0, 14.0, 14.0, 3.0))

    def test_percentile(self):
        s = f.summary([float(i) for i in range(1, 101)])
        self.assertEqual((s["p50"], s["p99"]), (50.0, 99.0))

    def test_all_lost(self):
        self.assertEqual(f.summary([None, None])["p50"], None)

    def test_queue_delay(self):
        self.assertAlmostEqual(f.queue_delay_ms(1000, 1500, 10_000_000), 1200.0)


if __name__ == "__main__":
    unittest.main()
