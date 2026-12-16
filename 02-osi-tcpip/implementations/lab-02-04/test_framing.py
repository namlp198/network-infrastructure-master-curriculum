"""Đặc tả nghiệm thu LAB-02-04. Bạn viết framing.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_framing
TCP là luồng byte, nên tự đặt ranh giới: 4 byte độ dài (big-endian) rồi nội dung.
encode(payload) -> bytes
Decoder(max_size=1_000_000).feed(chunk) -> list các payload hoàn chỉnh (theo thứ tự)
  độ dài khai báo > max_size -> ValueError
"""
import unittest

import framing as f


class Framing(unittest.TestCase):
    def test_encode(self):
        self.assertEqual(f.encode(b"ab"), b"\x00\x00\x00\x02ab")

    def test_coalesced(self):
        self.assertEqual(f.Decoder().feed(f.encode(b"a") + f.encode(b"") + f.encode(b"bc")), [b"a", b"", b"bc"])

    def test_one_byte_at_a_time(self):
        d, got = f.Decoder(), []
        for byte in f.encode(b"hello") + f.encode(b"x"):
            got += d.feed(bytes([byte]))
        self.assertEqual(got, [b"hello", b"x"])

    def test_limit(self):
        with self.assertRaises(ValueError):
            f.Decoder(max_size=10).feed(b"\xff\xff\xff\xff")


if __name__ == "__main__":
    unittest.main()
