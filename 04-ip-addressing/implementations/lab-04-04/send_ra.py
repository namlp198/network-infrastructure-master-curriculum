#!/usr/bin/env python3
"""Gửi Router Advertisement (cho sẵn; dùng khi không cài radvd). Chỉ chạy trong namespace lab, cần root.

    python3 send_ra.py <interface> <prefix/64> [--times 3] [--managed] [--other]
"""
import argparse
import ipaddress
import socket
import struct
import time


def build_ra(prefix: str, lifetime: int = 1800, managed=False, other=False) -> bytes:
    net = ipaddress.IPv6Network(prefix)
    flags = (0x80 if managed else 0) | (0x40 if other else 0)
    head = struct.pack("!BBHBBHII", 134, 0, 0, 64, flags, lifetime, 0, 0)   # checksum do kernel tính
    info = struct.pack("!BBBBIII", 3, 4, net.prefixlen, 0xC0, 86400, 14400, 0) + net.network_address.packed
    return head + info


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("interface")
    ap.add_argument("prefix")
    ap.add_argument("--times", type=int, default=3)
    ap.add_argument("--managed", action="store_true")
    ap.add_argument("--other", action="store_true")
    a = ap.parse_args()
    s = socket.socket(socket.AF_INET6, socket.SOCK_RAW, socket.IPPROTO_ICMPV6)
    s.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_MULTICAST_HOPS, 255)     # NDP yêu cầu Hop Limit 255
    dest = ("ff02::1", 0, 0, socket.if_nametoindex(a.interface))
    for _ in range(a.times):
        s.sendto(build_ra(a.prefix, managed=a.managed, other=a.other), dest)
        time.sleep(1)
    print("đã gửi", a.times, "RA")
