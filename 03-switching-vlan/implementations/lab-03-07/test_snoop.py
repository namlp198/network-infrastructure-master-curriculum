"""Đặc tả nghiệm thu LAB-03-07. Bạn viết snoop.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_snoop
group_mac(ipv4) -> MAC multicast
parse_igmp(packet IPv4) -> list [(loại, nhóm)]; loại: "query" | "report" | "leave"; không phải IGMP -> []
  v3 Report: mỗi group record; record CHANGE_TO_INCLUDE (3) hoặc MODE_IS_INCLUDE (1) không có nguồn = leave
Snooper(ports, timeout=260):
  receive(port, loại, nhóm, t)   query -> port thành mrouter (cũng hết hạn sau timeout)
  out_ports(nhóm, in_port, t) -> set cổng sẽ gửi ra
     224.0.0.0/24: mọi cổng khác in_port
     còn lại: cổng đã report (chưa hết hạn) + mrouter, trừ in_port; không biết gì -> tập rỗng
  Đơn giản hóa: leave có hiệu lực ngay (switch thật sẽ hỏi lại trước).
"""
import socket
import struct
import unittest

import snoop as s


def ip(payload, proto=2):
    head = struct.pack("!BBHHHBBH4s4s", 0x46, 0, 24 + len(payload), 0, 0, 1, proto, 0,
                       socket.inet_aton("10.0.0.1"), socket.inet_aton("224.0.0.22"))
    return head + b"\x94\x04\x00\x00" + payload          # có option Router Alert


def v2(type_, group):
    return ip(struct.pack("!BBH4s", type_, 0, 0, socket.inet_aton(group)))


def v3(*records):
    body = b"".join(struct.pack("!BBH4s", t, 0, 0, socket.inet_aton(g)) for t, g in records)
    return ip(struct.pack("!BBHHH", 0x22, 0, 0, 0, len(records)) + body)


class Snoop(unittest.TestCase):
    def test_group_mac_collision(self):
        self.assertEqual(s.group_mac("239.1.1.1"), "01:00:5e:01:01:01")
        self.assertEqual(s.group_mac("224.129.1.1"), s.group_mac("239.1.1.1"))

    def test_parse(self):
        self.assertEqual(s.parse_igmp(v2(0x11, "0.0.0.0")), [("query", "0.0.0.0")])
        self.assertEqual(s.parse_igmp(v2(0x16, "239.1.1.1")), [("report", "239.1.1.1")])
        self.assertEqual(s.parse_igmp(v2(0x17, "239.1.1.1")), [("leave", "239.1.1.1")])
        self.assertEqual(s.parse_igmp(v3((4, "239.1.1.1"), (3, "239.2.2.2"))),
                         [("report", "239.1.1.1"), ("leave", "239.2.2.2")])
        self.assertEqual(s.parse_igmp(ip(b"x" * 8, proto=17)), [])

    def test_forwarding(self):
        sw = s.Snooper([1, 2, 3, 4])
        self.assertEqual(sw.out_ports("239.1.1.1", 1, 0), set())
        sw.receive(2, "report", "239.1.1.1", 0)
        sw.receive(4, "query", "0.0.0.0", 0)
        self.assertEqual(sw.out_ports("239.1.1.1", 1, 1), {2, 4})
        self.assertEqual(sw.out_ports("224.0.0.251", 1, 1), {2, 3, 4})
        sw.receive(2, "leave", "239.1.1.1", 2)
        self.assertEqual(sw.out_ports("239.1.1.1", 1, 3), {4})

    def test_entries_expire_without_queries(self):
        sw = s.Snooper([1, 2], timeout=260)
        sw.receive(2, "report", "239.1.1.1", 0)
        self.assertEqual(sw.out_ports("239.1.1.1", 1, 259), {2})
        self.assertEqual(sw.out_ports("239.1.1.1", 1, 261), set())


if __name__ == "__main__":
    unittest.main()
