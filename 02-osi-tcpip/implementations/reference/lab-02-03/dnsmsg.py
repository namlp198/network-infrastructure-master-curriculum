"""LAB-02-03 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: python3 dnsmsg.py <tên> <IP resolver> [qtype]
"""
import ipaddress
import os
import socket
import struct
import sys


def build_query(name: str, qtype: int = 1, txid: int = 0, rd: bool = True) -> bytes:
    labels = b"".join(bytes([len(p)]) + p.encode("ascii") for p in name.rstrip(".").split("."))
    return struct.pack("!HHHHHH", txid, 0x0100 if rd else 0, 1, 0, 0, 0) + labels + b"\0" + struct.pack("!HH", qtype, 1)


def _name(msg: bytes, pos: int) -> tuple:
    labels, end, jumps = [], None, 0
    while True:
        n = msg[pos]
        if n & 0xC0 == 0xC0:
            end = end or pos + 2
            pos = ((n & 0x3F) << 8) | msg[pos + 1]
            jumps += 1
            if jumps > 20:
                raise ValueError("con trỏ nén lặp")
            continue
        pos += 1
        if n == 0:
            return ".".join(labels), end or pos
        labels.append(msg[pos:pos + n].decode("ascii", "replace"))
        pos += n


def parse(msg: bytes) -> dict:
    txid, flags, qd, an, _, _ = struct.unpack("!HHHHHH", msg[:12])
    out = {"id": txid, "qr": bool(flags & 0x8000), "aa": bool(flags & 0x0400), "tc": bool(flags & 0x0200),
           "rd": bool(flags & 0x0100), "ra": bool(flags & 0x0080), "rcode": flags & 0xF,
           "questions": [], "answers": []}
    pos = 12
    for _ in range(qd):
        n, pos = _name(msg, pos)
        out["questions"].append((n, struct.unpack("!H", msg[pos:pos + 2])[0]))
        pos += 4
    for _ in range(an):
        owner, pos = _name(msg, pos)
        type_, _cls, ttl, length = struct.unpack("!HHIH", msg[pos:pos + 10])
        pos += 10
        raw = msg[pos:pos + length]
        if type_ in (1, 28):
            data = str(ipaddress.ip_address(raw))
        elif type_ in (2, 5):
            data = _name(msg, pos)[0]
        else:
            data = raw
        out["answers"].append((owner, type_, ttl, data))
        pos += length
    return out


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    txid = int.from_bytes(os.urandom(2), "big")
    family = socket.AF_INET6 if ":" in sys.argv[2] else socket.AF_INET
    with socket.socket(family, socket.SOCK_DGRAM) as s:
        s.settimeout(3)
        s.connect((sys.argv[2], 53))
        s.send(build_query(sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 1, txid))
        reply = parse(s.recv(4096))
    if reply["id"] != txid:
        sys.exit("ID không khớp")
    print(reply)
