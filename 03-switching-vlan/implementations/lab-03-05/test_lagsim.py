"""Đặc tả nghiệm thu LAB-03-05. Bạn viết lagsim.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_lagsim
Mô phỏng NGUYÊN LÝ băm của LACP (không phải công thức của một switch hay kernel cụ thể).
flow = (src_mac, dst_mac, src_ip, dst_ip, src_port, dst_port)
pick(flow, policy, links) -> chỉ số link 0..links-1; policy "layer2" | "layer2+3" | "layer3+4"
  chỉ dùng các trường của policy; cùng đầu vào luôn cho cùng kết quả giữa các lần chạy
  (đừng dùng hash() của Python cho chuỗi). policy lạ -> ValueError
spread(flows, policy, links) -> list số luồng trên mỗi link
"""
import subprocess
import sys
import unittest
from pathlib import Path

import lagsim as l

# 200 luồng giữa cùng một cặp máy, khác port nguồn
FLOWS = [("02:00:00:00:00:01", "02:00:00:00:00:02", "10.0.0.1", "10.0.0.2", 40000 + i, 5201) for i in range(200)]


class Lag(unittest.TestCase):
    def test_one_pair_one_link_at_layer2(self):
        for policy in ("layer2", "layer2+3"):
            self.assertEqual(sorted(l.spread(FLOWS, policy, 2)), [0, 200])

    def test_layer34_spreads(self):
        a, b = l.spread(FLOWS, "layer3+4", 2)
        self.assertEqual(a + b, 200)
        self.assertGreater(min(a, b), 50)

    def test_single_flow_never_splits(self):
        self.assertEqual(len({l.pick(FLOWS[0], "layer3+4", 4) for _ in range(100)}), 1)

    def test_stable_across_processes(self):
        code = f"import lagsim as l; print(l.spread({FLOWS[:20]!r}, 'layer3+4', 4))"
        here = Path(l.__file__).parent
        out = {subprocess.run([sys.executable, "-c", code], cwd=here, capture_output=True, text=True).stdout
               for _ in range(3)}
        self.assertEqual(len(out), 1)

    def test_unknown_policy(self):
        with self.assertRaises(ValueError):
            l.pick(FLOWS[0], "round-robin", 2)


if __name__ == "__main__":
    unittest.main()
