"""Đặc tả nghiệm thu LAB-01-02. Bạn viết pingfit.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_pingfit
parse_ping(text) -> {số byte ICMP: [rtt_ms, ...]} từ output ping của Linux
fit(samples)     -> (slope_ms_per_byte, intercept_ms): bình phương tối thiểu trên RTT NHỎ NHẤT mỗi kích thước
rate_mbps(slope, serializations=1) -> tốc độ link; serializations là số lần serialize mỗi chiều
"""
import unittest

import pingfit as p


def line(size, rtt):
    return f"{size} bytes from 10.10.1.2: icmp_seq=1 ttl=64 time={rtt} ms\n"


# RTT = 0.1 + 0.0016 * size  (10 Mbit/s, một lần serialize mỗi chiều), kèm nhiễu chỉ làm tăng RTT
TEXT = "PING 10.10.1.2 ...\n" + line(108, 0.2728) + line(108, 5.0) + line(708, 1.2328) + line(1408, "2.3528") + \
       "3 packets transmitted, 3 received\n"


class PingFit(unittest.TestCase):
    def test_parse(self):
        s = p.parse_ping(TEXT)
        self.assertEqual(sorted(s), [108, 708, 1408])
        self.assertEqual(s[108], [0.2728, 5.0])

    def test_fit_uses_minimum(self):
        slope, intercept = p.fit(p.parse_ping(TEXT))
        self.assertAlmostEqual(slope, 0.0016, places=6)
        self.assertAlmostEqual(intercept, 0.1, places=3)

    def test_rate(self):
        self.assertAlmostEqual(p.rate_mbps(0.0016), 10.0)
        self.assertAlmostEqual(p.rate_mbps(0.0016, serializations=2), 20.0)

    def test_needs_two_sizes(self):
        with self.assertRaises(ValueError):
            p.fit({108: [0.3]})


if __name__ == "__main__":
    unittest.main()
