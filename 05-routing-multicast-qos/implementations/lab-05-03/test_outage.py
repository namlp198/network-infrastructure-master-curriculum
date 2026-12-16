"""Đặc tả nghiệm thu LAB-05-03. Bạn viết outage.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_outage
read(text CSV của udpflow) -> list[(seq, send_time, rtt_ms|None)]
gaps(rows, pps) -> [{"start": send_time gói mất đầu, "lost": n, "seconds": n/pps}], chỉ chuỗi >= 2 gói
"""
import unittest

import outage as o


def csv(lost):
    return "seq,send_time,rtt_ms\n" + "".join(
        f"{i},{i / 100:.4f},{'' if i in lost else '0.500'}\n" for i in range(100))


class Outage(unittest.TestCase):
    def test_read(self):
        rows = o.read(csv({1}))
        self.assertEqual(rows[:2], [(0, 0.0, 0.5), (1, 0.01, None)])

    def test_gap(self):
        self.assertEqual(o.gaps(o.read(csv(set(range(20, 50)) | {70})), 100),
                         [{"start": 0.2, "lost": 30, "seconds": 0.3}])

    def test_gap_at_end_and_none(self):
        self.assertEqual(o.gaps(o.read(csv({98, 99})), 100)[0]["lost"], 2)
        self.assertEqual(o.gaps(o.read(csv(set())), 100), [])


if __name__ == "__main__":
    unittest.main()
