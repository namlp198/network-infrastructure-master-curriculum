"""Đặc tả nghiệm thu LAB-03-04. Bạn viết stp.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_stp
spanning_tree(bridges, links) -> (tên root, {(bridge, cổng): "root"|"designated"|"alternate"|"backup"})
  bridges: {tên: (priority, "mac")}
  links:   [(bridge_a, cổng_a, bridge_b, cổng_b, cost)]  — point-to-point; cổng là số nguyên
Mạng liên thông. Hòa cost: xét Bridge ID người gửi, rồi số cổng người gửi, rồi số cổng của mình.
"""
import unittest

import stp

BR = {"sw1": (32768, "02:00:00:00:00:01"), "sw2": (32768, "02:00:00:00:00:02"), "sw3": (32768, "02:00:00:00:00:03")}
TRI = [("sw1", 1, "sw2", 1, 4), ("sw2", 2, "sw3", 1, 4), ("sw3", 2, "sw1", 2, 4)]


class Stp(unittest.TestCase):
    def test_triangle(self):
        root, roles = stp.spanning_tree(BR, TRI)
        self.assertEqual(root, "sw1")
        self.assertEqual((roles["sw1", 1], roles["sw1", 2]), ("designated", "designated"))
        self.assertEqual((roles["sw2", 1], roles["sw2", 2]), ("root", "designated"))
        self.assertEqual((roles["sw3", 2], roles["sw3", 1]), ("root", "alternate"))

    def test_priority_changes_root(self):
        br = dict(BR, sw3=(4096, "02:00:00:00:00:03"))
        root, roles = stp.spanning_tree(br, TRI)
        self.assertEqual(root, "sw3")
        self.assertEqual(roles["sw2", 1], "alternate")

    def test_cost_beats_hop_count(self):
        links = [("sw1", 1, "sw2", 1, 4), ("sw2", 2, "sw3", 1, 4), ("sw3", 2, "sw1", 2, 100)]
        _, roles = stp.spanning_tree(BR, links)
        self.assertEqual((roles["sw3", 1], roles["sw3", 2]), ("root", "alternate"))

    def test_parallel_links_use_sender_port(self):
        links = [("sw1", 2, "sw2", 1, 4), ("sw1", 1, "sw2", 2, 4)]
        _, roles = stp.spanning_tree({k: BR[k] for k in ("sw1", "sw2")}, links)
        self.assertEqual((roles["sw2", 2], roles["sw2", 1]), ("root", "alternate"))

    def test_self_loop_is_backup(self):
        _, roles = stp.spanning_tree({"sw1": BR["sw1"]}, [("sw1", 1, "sw1", 2, 4)])
        self.assertEqual((roles["sw1", 1], roles["sw1", 2]), ("designated", "backup"))


if __name__ == "__main__":
    unittest.main()
