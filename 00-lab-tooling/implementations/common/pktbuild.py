"""Dựng frame Ethernet và ghi/đọc tệp pcap cổ điển, chỉ dùng thư viện chuẩn.

Dùng làm dữ liệu thử cho lab M00: mọi checksum đều được tính đúng.
"""
import ipaddress
import struct

BROADCAST = "ff:ff:ff:ff:ff:ff"


def mac(s: str) -> bytes:
    return bytes.fromhex(s.replace(":", ""))


def checksum(data: bytes) -> int:
    if len(data) % 2:
        data += b"\x00"
    s = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while s >> 16:
        s = (s & 0xFFFF) + (s >> 16)
    return ~s & 0xFFFF


def ether(dst, src, ethertype, payload, vlan=None, pcp=0) -> bytes:
    head = mac(dst) + mac(src)
    if vlan is not None:
        head += struct.pack("!HH", 0x8100, (pcp << 13) | vlan)
    return head + struct.pack("!H", ethertype) + payload


def arp(op, sha, spa, tha, tpa) -> bytes:
    return (struct.pack("!HHBBH", 1, 0x0800, 6, 4, op) + mac(sha) + ipaddress.IPv4Address(spa).packed
            + mac(tha) + ipaddress.IPv4Address(tpa).packed)


def ipv4(src, dst, proto, payload, ttl=64) -> bytes:
    a, b = ipaddress.IPv4Address(src).packed, ipaddress.IPv4Address(dst).packed
    head = struct.pack("!BBHHHBBH", 0x45, 0, 20 + len(payload), 0, 0x4000, ttl, proto, 0) + a + b
    return head[:10] + struct.pack("!H", checksum(head)) + head[12:] + payload


def ipv6(src, dst, next_header, payload, hop_limit=64) -> bytes:
    return (struct.pack("!IHBB", 6 << 28, len(payload), next_header, hop_limit)
            + ipaddress.IPv6Address(src).packed + ipaddress.IPv6Address(dst).packed + payload)


def _l4_checksum(src, dst, proto, segment) -> int:
    a, b = ipaddress.ip_address(src), ipaddress.ip_address(dst)
    if a.version == 4:
        pseudo = a.packed + b.packed + struct.pack("!BBH", 0, proto, len(segment))
    else:
        pseudo = a.packed + b.packed + struct.pack("!I3xB", len(segment), proto)
    return checksum(pseudo + segment)


def icmp(type_, code=0, rest=b"\x00\x01\x00\x01", data=b"nilab") -> bytes:
    body = struct.pack("!BBH", type_, code, 0) + rest + data
    return body[:2] + struct.pack("!H", checksum(body)) + body[4:]


def icmpv6(src, dst, type_, rest=b"\x00\x01\x00\x01", code=0) -> bytes:
    body = struct.pack("!BBH", type_, code, 0) + rest
    return body[:2] + struct.pack("!H", _l4_checksum(src, dst, 58, body)) + body[4:]


def tcp(src, dst, sport, dport, seq, ack, flags, data=b"") -> bytes:
    """flags: chuỗi gồm S, A, F, R, P."""
    bits = sum({"F": 1, "S": 2, "R": 4, "P": 8, "A": 16}[f] for f in flags)
    seg = struct.pack("!HHIIBBHHH", sport, dport, seq, ack, 5 << 4, bits, 64240, 0, 0) + data
    return seg[:16] + struct.pack("!H", _l4_checksum(src, dst, 6, seg)) + seg[18:]


def udp(src, dst, sport, dport, data) -> bytes:
    seg = struct.pack("!HHHH", sport, dport, 8 + len(data), 0) + data
    return seg[:6] + struct.pack("!H", _l4_checksum(src, dst, 17, seg) or 0xFFFF) + seg[8:]


def write_pcap(path, frames, start=1_700_000_000.0, step=0.001, linktype=1):
    with open(path, "wb") as f:
        f.write(struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 262144, linktype))
        for i, frame in enumerate(frames):
            t = start + i * step
            sec = int(t)
            f.write(struct.pack("<IIII", sec, int(round((t - sec) * 1e6)) % 1_000_000, len(frame), len(frame)))
            f.write(frame)
