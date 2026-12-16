"""Đặc tả nghiệm thu LAB-03-02 (dùng lại ở LAB-03-08). Bạn viết dot1q.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_dot1q
parse(frame) -> {"tags": [(tpid, pcp, dei, vid), ...] (ngoài trước), "ethertype": int}
    TPID nhận biết: 0x8100 và 0x88A8. Frame bị cắt -> ValueError
tag(frame, vid, pcp=0, dei=0) -> frame mới có thêm một tag 0x8100 ngoài cùng; vid ngoài 0..4094 -> ValueError
"""
import unittest

import dot1q as d

BASE = bytes.fromhex("ffffffffffff" "020000000001" "0800") + b"payload"


class Dot1q(unittest.TestCase):
    def test_untagged(self):
        self.assertEqual(d.parse(BASE), {"tags": [], "ethertype": 0x0800})

    def test_tag_roundtrip(self):
        f = d.tag(BASE, 100, pcp=5, dei=1)
        self.assertEqual(len(f), len(BASE) + 4)
        self.assertEqual(f[12:16], bytes.fromhex("8100b064"))
        self.assertEqual(d.parse(f), {"tags": [(0x8100, 5, 1, 100)], "ethertype": 0x0800})

    def test_double_tag(self):
        r = d.parse(d.tag(d.tag(BASE, 20), 10))
        self.assertEqual([t[3] for t in r["tags"]], [10, 20])

    def test_errors(self):
        with self.assertRaises(ValueError):
            d.tag(BASE, 4095)
        with self.assertRaises(ValueError):
            d.parse(d.tag(BASE, 1)[:15])


if __name__ == "__main__":
    unittest.main()
