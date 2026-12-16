"""Đặc tả nghiệm thu LAB-02-03. Bạn viết dnsmsg.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_dnsmsg
build_query(name, qtype=1, txid=0, rd=True) -> bytes
parse(msg) -> {"id", "qr", "aa", "tc", "rd", "ra", "rcode",
               "questions": [(name, qtype)], "answers": [(name, type, ttl, data)]}
  data: chuỗi địa chỉ cho A (1) và AAAA (28); tên cho CNAME (5) và NS (2); bytes cho loại khác.
  Tên không có dấu chấm cuối. Phải giải được con trỏ nén; con trỏ lặp vô hạn -> ValueError.
"""
import struct
import unittest

import dnsmsg as d


def name(n):
    return b"".join(bytes([len(p)]) + p.encode() for p in n.split(".")) + b"\0"


def rr(owner, type_, ttl, rdata):
    return owner + struct.pack("!HHIH", type_, 1, ttl, len(rdata)) + rdata


# hỏi www.example.test; trả CNAME -> host.example.test rồi A; con trỏ nén trỏ về offset 12 và 16
Q = name("www.example.test") + struct.pack("!HH", 1, 1)
CNAME_RDATA = b"\x04host\xc0\x10"
ANSWERS = rr(b"\xc0\x0c", 5, 300, CNAME_RDATA) + rr(name("host.example.test"), 1, 60, bytes([192, 0, 2, 7]))
RESPONSE = struct.pack("!HHHHHH", 0x1234, 0x8580, 1, 2, 0, 0) + Q + ANSWERS


class Dns(unittest.TestCase):
    def test_query(self):
        q = d.build_query("www.example.test", txid=0x1234)
        self.assertEqual(q, struct.pack("!HHHHHH", 0x1234, 0x0100, 1, 0, 0, 0) + Q)

    def test_response(self):
        r = d.parse(RESPONSE)
        self.assertEqual((r["id"], r["qr"], r["aa"], r["tc"], r["rd"], r["ra"], r["rcode"]),
                         (0x1234, True, True, False, True, True, 0))
        self.assertEqual(r["questions"], [("www.example.test", 1)])
        self.assertEqual(r["answers"], [("www.example.test", 5, 300, "host.example.test"),
                                        ("host.example.test", 1, 60, "192.0.2.7")])

    def test_aaaa_and_nxdomain(self):
        msg = struct.pack("!HHHHHH", 1, 0x8183, 1, 1, 0, 0) + Q + rr(b"\xc0\x0c", 28, 5, bytes(15) + b"\x01")
        r = d.parse(msg)
        self.assertEqual((r["rcode"], r["answers"][0][3]), (3, "::1"))

    def test_pointer_loop(self):
        msg = struct.pack("!HHHHHH", 1, 0x8180, 1, 0, 0, 0) + b"\xc0\x0c" + struct.pack("!HH", 1, 1)
        with self.assertRaises(ValueError):
            d.parse(msg)


if __name__ == "__main__":
    unittest.main()
