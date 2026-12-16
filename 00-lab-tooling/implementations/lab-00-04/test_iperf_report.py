"""Đặc tả nghiệm thu LAB-00-04. Bạn viết iperf_report.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_iperf_report
Dữ liệu thử là JSON rút gọn theo cấu trúc của `iperf3 -J` (chỉ các trường cần dùng).
"""
import unittest

import iperf_report as r

TCP = {"start": {"test_start": {"protocol": "TCP", "reverse": 0, "num_streams": 1, "duration": 10}},
       "end": {"sum_sent": {"bits_per_second": 950e6, "retransmits": 12},
               "sum_received": {"bits_per_second": 941.5e6}}}
UDP = {"start": {"test_start": {"protocol": "UDP", "reverse": 1, "num_streams": 1, "duration": 10}},
       "end": {"sum": {"bits_per_second": 10e6, "jitter_ms": 0.0421, "lost_packets": 5,
                       "packets": 1000, "lost_percent": 0.5}}}


class Summarize(unittest.TestCase):
    def test_tcp_uses_receiver_rate(self):
        s = r.summarize(TCP)
        self.assertEqual((s["protocol"], s["direction"], s["streams"]), ("TCP", "client→server", 1))
        self.assertAlmostEqual(s["mbps"], 941.5)
        self.assertEqual(s["retransmits"], 12)
        self.assertIsNone(s["jitter_ms"])

    def test_udp_reverse(self):
        s = r.summarize(UDP)
        self.assertEqual(s["direction"], "server→client")
        self.assertAlmostEqual(s["mbps"], 10.0)
        self.assertEqual((s["jitter_ms"], s["lost_percent"], s["retransmits"]), (0.0421, 0.5, None))

    def test_udp_prefers_receiver_sum_when_present(self):
        data = {"start": UDP["start"], "end": dict(UDP["end"], sum_received={
            "bits_per_second": 9e6, "jitter_ms": 0.1, "lost_percent": 10.0})}
        s = r.summarize(data)
        self.assertEqual((s["mbps"], s["lost_percent"]), (9.0, 10.0))

    def test_error_output(self):
        with self.assertRaisesRegex(ValueError, "unable to connect"):
            r.summarize({"error": "unable to connect to server"})

    def test_markdown_row(self):
        row = r.markdown_row(r.summarize(TCP), "veth, tải nền không")
        cells = [c.strip() for c in row.strip("|").split("|")]
        self.assertEqual(cells, ["TCP", "client→server", "1", "941.5", "12", "-", "-", "veth, tải nền không"])


if __name__ == "__main__":
    unittest.main()
