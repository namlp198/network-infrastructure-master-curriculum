"""Đặc tả nghiệm thu LAB-00-02. Bạn viết l2parse.py trong cùng thư mục.

Chạy: PYTHONPATH=../common python3 -m unittest -v test_l2parse
"""
import struct
import tempfile
import unittest
from pathlib import Path

import pktbuild as p
import l2parse as l2

A, B = "02:00:00:00:00:0a", "02:00:00:00:00:0b"
V4A, V4B = "10.10.0.11", "10.10.0.12"
V6A, V6B = "fd00:10::11", "fd00:10::12"


class Parse(unittest.TestCase):
    def test_arp_request(self):
        f = p.ether(p.BROADCAST, A, 0x0806, p.arp(1, A, V4A, "00:00:00:00:00:00", V4B))
        r = l2.parse_frame(f)
        self.assertEqual((r["dst_mac"], r["src_mac"], r["ethertype"], r["vlan"]), (p.BROADCAST, A, 0x0806, None))
        self.assertEqual((r["proto"], r["src"], r["dst"]), ("arp", V4A, V4B))

    def test_icmp_and_icmpv6(self):
        f4 = p.ether(B, A, 0x0800, p.ipv4(V4A, V4B, 1, p.icmp(8)))
        f6 = p.ether(B, A, 0x86DD, p.ipv6(V6A, V6B, 58, p.icmpv6(V6A, V6B, 128)))
        self.assertEqual((l2.parse_frame(f4)["proto"], l2.parse_frame(f4)["src"]), ("icmp", V4A))
        self.assertEqual((l2.parse_frame(f6)["proto"], l2.parse_frame(f6)["dst"]), ("icmpv6", V6B))

    def test_icmpv6_behind_hop_by_hop_header(self):
        # MLD: IPv6 → Hop-by-Hop (next header 0) → ICMPv6 type 143
        hbh = bytes([58, 0, 5, 2, 0, 0, 1, 0])       # next=ICMPv6, Router Alert + PadN
        f = p.ether("33:33:00:00:00:16", A, 0x86DD,
                    p.ipv6(V6A, "ff02::16", 0, hbh + p.icmpv6(V6A, "ff02::16", 143), hop_limit=1))
        self.assertEqual(l2.parse_frame(f)["proto"], "icmpv6")

    def test_vlan_tag(self):
        f = p.ether(B, A, 0x0800, p.ipv4(V4A, V4B, 17, p.udp(V4A, V4B, 5000, 53, b"q")), vlan=30, pcp=5)
        r = l2.parse_frame(f)
        self.assertEqual((r["vlan"], r["pcp"], r["ethertype"], r["proto"]), (30, 5, 0x0800, "udp"))

    def test_tcp_and_unknown(self):
        f = p.ether(B, A, 0x0800, p.ipv4(V4A, V4B, 6, p.tcp(V4A, V4B, 40000, 80, 1, 0, "S")))
        self.assertEqual(l2.parse_frame(f)["proto"], "tcp")
        self.assertEqual(l2.parse_frame(p.ether(B, A, 0x88CC, b"\x00" * 46))["proto"], "other")

    def test_truncated_frame_raises_value_error(self):
        with self.assertRaises(ValueError):
            l2.parse_frame(b"\x00" * 10)

    def test_display_filter(self):
        f = p.ether(B, A, 0x0800, p.ipv4(V4A, V4B, 6, p.tcp(V4A, V4B, 1, 2, 0, 0, "S")))
        self.assertFalse(l2.matches_icmp_or_arp(l2.parse_frame(f)))
        self.assertTrue(l2.matches_icmp_or_arp(l2.parse_frame(p.ether(B, A, 0x0800, p.ipv4(V4A, V4B, 1, p.icmp(0))))))


class Pcap(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.path = Path(d.name) / "t.pcap"

    def test_roundtrip(self):
        frames = [p.ether(B, A, 0x88CC, bytes([i]) * 46) for i in range(3)]
        p.write_pcap(self.path, frames, start=100.0, step=0.5)
        got = list(l2.read_pcap(self.path))
        self.assertEqual([f for _, f in got], frames)
        self.assertAlmostEqual(got[2][0] - got[0][0], 1.0, places=5)

    def test_big_endian_header(self):
        self.path.write_bytes(struct.pack(">IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
                              + struct.pack(">IIII", 5, 250000, 4, 4) + b"abcd")
        self.assertEqual(list(l2.read_pcap(self.path)), [(5.25, b"abcd")])

    def test_reject_non_ethernet_and_pcapng(self):
        p.write_pcap(self.path, [b"x" * 20], linktype=113)     # Linux cooked (-i any)
        with self.assertRaises(ValueError):
            list(l2.read_pcap(self.path))
        self.path.write_bytes(b"\x0a\x0d\x0d\x0a" + b"\x00" * 30)  # pcapng
        with self.assertRaises(ValueError):
            list(l2.read_pcap(self.path))


if __name__ == "__main__":
    unittest.main()
