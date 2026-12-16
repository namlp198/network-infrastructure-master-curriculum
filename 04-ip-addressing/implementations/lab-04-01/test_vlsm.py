"""Đặc tả nghiệm thu LAB-04-01. Bạn viết vlsm.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_vlsm
allocate(base, needs) -> {tên: "a.b.c.d/p"}; needs = [(tên, số host)]
    cấp từ nhu cầu lớn đến nhỏ (bằng nhau giữ thứ tự), prefix nhỏ nhất đủ chứa (tối đa /30),
    liên tiếp từ đầu khối; không đủ chỗ -> ValueError
summary(prefixes) -> prefix NHỎ NHẤT duy nhất phủ mọi prefix
extra_addresses(prefixes) -> số địa chỉ summary phủ thừa (các prefix không chồng nhau)
"""
import unittest

import vlsm as v


class Vlsm(unittest.TestCase):
    def test_allocate(self):
        got = v.allocate("192.168.10.0/24", [("d", 2), ("a", 100), ("c", 25), ("b", 50)])
        self.assertEqual(got, {"a": "192.168.10.0/25", "b": "192.168.10.128/26",
                               "c": "192.168.10.192/27", "d": "192.168.10.224/30"})

    def test_exact_fit_needs_bigger_block(self):
        self.assertEqual(v.allocate("10.0.0.0/22", [("x", 255)])["x"], "10.0.0.0/23")

    def test_no_space(self):
        with self.assertRaises(ValueError):
            v.allocate("192.168.0.0/24", [("a", 200), ("b", 100)])

    def test_summary(self):
        self.assertEqual(v.summary([f"10.2.{i}.0/24" for i in range(4)]), "10.2.0.0/22")
        self.assertEqual(v.extra_addresses([f"10.2.{i}.0/24" for i in range(4)]), 0)
        # 1..4 vắt qua biên: phải lên tận /21
        self.assertEqual(v.summary([f"10.2.{i}.0/24" for i in range(1, 5)]), "10.2.0.0/21")
        self.assertEqual(v.extra_addresses([f"10.2.{i}.0/24" for i in range(1, 5)]), 1024)

    def test_summary_ipv6(self):
        self.assertEqual(v.summary(["fd00:1:2:10::/64", "fd00:1:2:1f::/64"]), "fd00:1:2:10::/60")


if __name__ == "__main__":
    unittest.main()
