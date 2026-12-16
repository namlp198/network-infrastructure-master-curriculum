"""Đặc tả nghiệm thu LAB-04-03. Bạn viết dhcpmsg.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_dhcpmsg
parse(payload_udp) -> {"xid", "chaddr", "yiaddr", "giaddr", "type", "options"}
  type: "discover"|"offer"|"request"|"decline"|"ack"|"nak"|"release"|"inform"
  options: {"mask": str, "router": [str], "dns": [str], "lease": int, "server": str} (chỉ mục có mặt)
  Bỏ qua option lạ và byte đệm 0; dừng ở 255. Sai magic cookie hoặc quá ngắn -> ValueError
"""
import socket
import struct
import unittest

import dhcpmsg as d


def message(options, yiaddr="10.30.10.100", giaddr="0.0.0.0", cookie=b"\x63\x82\x53\x63"):
    head = struct.pack("!BBBBIHH4s4s4s4s", 2, 1, 6, 0, 0xABCD1234, 0, 0, bytes(4), socket.inet_aton(yiaddr),
                       bytes(4), socket.inet_aton(giaddr))
    return head + bytes.fromhex("020000000001") + bytes(10) + bytes(192) + cookie + options


def opt(code, data):
    return bytes([code, len(data)]) + data


OFFER = message(opt(53, b"\x02") + b"\x00" + opt(1, socket.inet_aton("255.255.255.0"))
                + opt(3, socket.inet_aton("10.30.10.1")) + opt(6, socket.inet_aton("10.30.99.2") * 2)
                + opt(51, struct.pack("!I", 3600)) + opt(54, socket.inet_aton("10.30.10.1"))
                + opt(224, b"x") + b"\xff")


class Dhcp(unittest.TestCase):
    def test_offer(self):
        r = d.parse(OFFER)
        self.assertEqual((r["xid"], r["type"], r["chaddr"], r["yiaddr"]),
                         (0xABCD1234, "offer", "02:00:00:00:00:01", "10.30.10.100"))
        self.assertEqual(r["options"], {"mask": "255.255.255.0", "router": ["10.30.10.1"],
                                        "dns": ["10.30.99.2", "10.30.99.2"], "lease": 3600, "server": "10.30.10.1"})

    def test_relay_address(self):
        self.assertEqual(d.parse(message(opt(53, b"\x01") + b"\xff", giaddr="10.30.20.1"))["giaddr"], "10.30.20.1")

    def test_bad(self):
        for bad in (b"short", message(b"\xff", cookie=b"\0\0\0\0")):
            with self.assertRaises(ValueError):
                d.parse(bad)


if __name__ == "__main__":
    unittest.main()
