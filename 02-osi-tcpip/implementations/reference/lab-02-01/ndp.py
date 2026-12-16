"""LAB-02-01 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: python3 ndp.py capture.pcap   (cần l2parse.read_pcap của LAB-00-02 trong PYTHONPATH)
"""
import ipaddress
import struct
import sys


def solicited_node(addr: str) -> tuple:
    low = ipaddress.IPv6Address(addr).packed[-3:]
    group = ipaddress.IPv6Address(bytes.fromhex("ff0200000000000000000001ff") + low)
    return str(group), ":".join(f"{x:02x}" for x in b"\x33\x33\xff" + low)


def _mac(b):
    return ":".join(f"{x:02x}" for x in b)


def describe(frame: bytes):
    if len(frame) < 14:
        return None
    etype, body = struct.unpack("!H", frame[12:14])[0], frame[14:]
    out = {"dst_mac": _mac(frame[0:6]), "src_mac": _mac(frame[6:12])}
    if etype == 0x0806 and len(body) >= 28:
        op = struct.unpack("!H", body[6:8])[0]
        sender, target = (str(ipaddress.IPv4Address(body[i:i + 4])) for i in (14, 24))
        kind = "arp-gratuitous" if sender == target else {1: "arp-request", 2: "arp-reply"}.get(op)
    elif etype == 0x86DD and len(body) >= 64 and body[6] == 58 and body[40] in (135, 136):
        kind = "ns" if body[40] == 135 else "na"
        sender = str(ipaddress.IPv6Address(body[8:24]))
        target = str(ipaddress.IPv6Address(body[48:64]))
    else:
        return None
    return out | {"kind": kind, "sender": sender, "target": target}


if __name__ == "__main__":
    from l2parse import read_pcap
    for ts, frame in read_pcap(sys.argv[1]):
        if d := describe(frame):
            print(f"{ts:.6f} {d['kind']:14} {d['sender']} -> {d['target']}  {d['src_mac']} -> {d['dst_mac']}")
