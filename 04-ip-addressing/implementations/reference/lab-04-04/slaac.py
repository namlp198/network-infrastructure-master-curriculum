"""LAB-04-04 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import ipaddress
import struct


def eui64_address(prefix: str, mac: str) -> str:
    net = ipaddress.IPv6Network(prefix)
    if net.prefixlen != 64:
        raise ValueError("SLAAC cần /64")
    b = bytes.fromhex(mac.replace(":", ""))
    iid = bytes([b[0] ^ 0x02]) + b[1:3] + b"\xff\xfe" + b[3:]
    return str(net.network_address + int.from_bytes(iid, "big"))


def parse_ra(data: bytes) -> dict:
    if len(data) < 16 or data[0] != 134:
        raise ValueError("không phải Router Advertisement")
    hop, flags, lifetime = struct.unpack("!BBH", data[4:8])
    out = {"hop_limit": hop, "managed": bool(flags & 0x80), "other": bool(flags & 0x40),
           "router_lifetime": lifetime, "prefixes": []}
    pos = 16
    while pos + 2 <= len(data):
        kind, size = data[pos], data[pos + 1] * 8
        if size == 0:
            raise ValueError("option độ dài 0")
        if kind == 3 and size == 32:
            plen, pf, valid, preferred = struct.unpack("!BBII", data[pos + 2:pos + 12])
            addr = ipaddress.IPv6Address(data[pos + 16:pos + 32])
            out["prefixes"].append({"prefix": f"{addr}/{plen}", "on_link": bool(pf & 0x80),
                                    "autonomous": bool(pf & 0x40), "valid": valid, "preferred": preferred})
        pos += size
    return out
