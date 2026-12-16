"""Đặc tả nghiệm thu LAB-02-01. Bạn viết ndp.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_ndp
solicited_node(ipv6) -> (địa chỉ multicast, MAC multicast)
describe(frame) -> dict hoặc None nếu frame không phải ARP/NS/NA:
  kind: "arp-request" | "arp-reply" | "arp-gratuitous" | "ns" | "na"
  src_mac, dst_mac
  sender: địa chỉ IP người gửi      target: địa chỉ được hỏi / được công bố
"""
import ipaddress
import sys
import unittest
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3] / "00-lab-tooling/implementations/common"))
import pktbuild as pb  # noqa: E402

import ndp  # noqa: E402

A, B = "02:00:00:00:00:0a", "02:00:00:00:00:0b"


def nd(type_, src, dst, target, dst_mac):
    rest = bytes(4) + ipaddress.IPv6Address(target).packed
    return pb.ether(dst_mac, A, 0x86DD, pb.ipv6(src, dst, 58, pb.icmpv6(src, dst, type_, rest), hop_limit=255))


class Ndp(unittest.TestCase):
    def test_solicited_node(self):
        self.assertEqual(ndp.solicited_node("fd00:10::12"), ("ff02::1:ff00:12", "33:33:ff:00:00:12"))
        self.assertEqual(ndp.solicited_node("fe80::a1b2:c3d4")[1], "33:33:ff:b2:c3:d4")

    def test_arp(self):
        req = pb.ether(pb.BROADCAST, A, 0x0806, pb.arp(1, A, "10.0.0.1", "00:00:00:00:00:00", "10.0.0.2"))
        d = ndp.describe(req)
        self.assertEqual((d["kind"], d["sender"], d["target"]), ("arp-request", "10.0.0.1", "10.0.0.2"))
        rep = pb.ether(A, B, 0x0806, pb.arp(2, B, "10.0.0.2", A, "10.0.0.1"))
        d = ndp.describe(rep)
        self.assertEqual((d["kind"], d["sender"], d["src_mac"]), ("arp-reply", "10.0.0.2", B))

    def test_gratuitous(self):
        g = pb.ether(pb.BROADCAST, A, 0x0806, pb.arp(1, A, "10.0.0.1", "00:00:00:00:00:00", "10.0.0.1"))
        self.assertEqual(ndp.describe(g)["kind"], "arp-gratuitous")

    def test_neighbor_solicitation_and_advertisement(self):
        group, mac = ndp.solicited_node("fd00::2")
        d = ndp.describe(nd(135, "fd00::1", group, "fd00::2", mac))
        self.assertEqual((d["kind"], d["sender"], d["target"], d["dst_mac"]), ("ns", "fd00::1", "fd00::2", mac))
        d = ndp.describe(nd(136, "fd00::2", "fd00::1", "fd00::2", B))
        self.assertEqual((d["kind"], d["target"]), ("na", "fd00::2"))

    def test_other_traffic(self):
        self.assertIsNone(ndp.describe(pb.ether(B, A, 0x0800, pb.ipv4("10.0.0.1", "10.0.0.2", 1, pb.icmp(8)))))
        self.assertIsNone(ndp.describe(b"\x00" * 10))


if __name__ == "__main__":
    unittest.main()
