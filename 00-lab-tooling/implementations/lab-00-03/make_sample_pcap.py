#!/usr/bin/env python3
"""LAB-00-03 — sinh sample.pcap (xác định, không cần root): python3 make_sample_pcap.py

Đừng đọc mã này trước khi trả lời câu hỏi: nó chính là đáp án.
"""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import pktbuild as p  # noqa: E402

C, G, S = "02:00:00:00:00:0a", "02:00:00:00:00:01", "02:00:00:00:00:14"
C4, S4, C6, S6 = "10.10.0.11", "10.10.0.20", "fd00:10::11", "fd00:10::20"


def build():
    """Trả danh sách (tập nhãn, frame)."""
    out = []

    def add(frame, *tags):
        out.append((set(tags), frame))

    def v4(src_mac, dst_mac, a, b, proto, seg, **kw):
        return p.ether(dst_mac, src_mac, 0x0800, p.ipv4(a, b, proto, seg), **kw)

    zero = "00:00:00:00:00:00"
    add(p.ether(p.BROADCAST, C, 0x0806, p.arp(1, C, C4, zero, S4)), "arp")
    add(p.ether(C, S, 0x0806, p.arp(2, S, S4, C, C4)), "arp")
    for seq in (1, 2, 3):
        rest = struct.pack("!HH", 7, seq)
        add(v4(C, S, C4, S4, 1, p.icmp(8, rest=rest)), "icmp")
        add(v4(S, C, S4, C4, 1, p.icmp(0, rest=rest)), "icmp")
    for type_, a, b, sm, dm in ((135, C6, S6, C, S), (136, S6, C6, S, C), (128, C6, S6, C, S), (129, S6, C6, S, C)):
        add(p.ether(dm, sm, 0x86DD, p.ipv6(a, b, 58, p.icmpv6(a, b, type_), hop_limit=255 if type_ > 130 else 64)), "icmp")
    add(v4(C, S, C4, S4, 17, p.udp(C4, S4, 40001, 53, b"\x12\x34query")), "udp53")
    add(v4(S, C, S4, C4, 17, p.udp(S4, C4, 53, 40001, b"\x12\x34reply")), "udp53")

    def tcp(from_client, seq, ack, flags, data=b"", sport=50000, dport=80):
        a, b, sm, dm = (C4, S4, C, S) if from_client else (S4, C4, S, C)
        sp, dp = (sport, dport) if from_client else (dport, sport)
        return v4(sm, dm, a, b, 6, p.tcp(a, b, sp, dp, seq, ack, flags, data))

    add(tcp(True, 100, 0, "S"), "tcp80", "syn")
    add(tcp(False, 900, 101, "SA"), "tcp80")
    add(tcp(True, 101, 901, "A"), "tcp80")
    req = b"GET / HTTP/1.1\r\nHost: lab\r\n\r\n"
    add(tcp(True, 101, 901, "PA", req), "tcp80")
    add(tcp(True, 101, 901, "PA", req), "tcp80", "retrans")
    add(tcp(False, 901, 101 + len(req), "A"), "tcp80")
    # một kết nối bị từ chối: SYN rồi RST
    add(tcp(True, 500, 0, "S", sport=50001, dport=23), "syn")
    add(tcp(False, 0, 501, "RA", sport=50001, dport=23), "rst")
    add(v4(C, G, C4, "192.0.2.10", 17, p.udp(C4, "192.0.2.10", 40002, 5004, b"v" * 32), vlan=30, pcp=5), "vlan")
    return out


if __name__ == "__main__":
    dest = Path(sys.argv[1] if len(sys.argv) > 1 else "sample.pcap")
    p.write_pcap(dest, [f for _, f in build()])
    print("Đã ghi", dest)
