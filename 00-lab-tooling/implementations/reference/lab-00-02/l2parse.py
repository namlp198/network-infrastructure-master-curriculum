"""LAB-00-02 — lời giải tham khảo. Chỉ xem sau khi tự làm."""
import ipaddress
import struct

_IP_PROTO = {1: "icmp", 6: "tcp", 17: "udp", 58: "icmpv6"}


def read_pcap(path):
    """Sinh (timestamp, frame) từ tệp pcap cổ điển, linktype Ethernet, độ phân giải micro giây."""
    with open(path, "rb") as f:
        head = f.read(24)
        if len(head) < 24:
            raise ValueError("tệp quá ngắn")
        for end in "<>":
            if struct.unpack(end + "I", head[:4])[0] == 0xA1B2C3D4:
                break
        else:
            raise ValueError("không phải pcap cổ điển (pcapng? dùng tcpdump -w hoặc editcap -F pcap)")
        linktype = struct.unpack(end + "I", head[20:24])[0]
        if linktype != 1:
            raise ValueError(f"linktype {linktype} không phải Ethernet (đừng capture trên '-i any')")
        while True:
            rec = f.read(16)
            if len(rec) < 16:
                return
            sec, usec, caplen, _ = struct.unpack(end + "IIII", rec)
            data = f.read(caplen)
            if len(data) < caplen:
                return
            yield sec + usec / 1e6, data


def _mac(b):
    return ":".join(f"{x:02x}" for x in b)


def parse_frame(data: bytes) -> dict:
    if len(data) < 14:
        raise ValueError("frame ngắn hơn header Ethernet")
    r = {"dst_mac": _mac(data[0:6]), "src_mac": _mac(data[6:12]), "vlan": None, "pcp": None,
         "proto": "other", "src": None, "dst": None}
    etype, off = struct.unpack("!H", data[12:14])[0], 14
    if etype == 0x8100:
        if len(data) < 18:
            raise ValueError("tag VLAN bị cắt")
        tci, etype = struct.unpack("!HH", data[14:18])
        r["pcp"], r["vlan"], off = tci >> 13, tci & 0x0FFF, 18
    r["ethertype"] = etype
    body = data[off:]
    if etype == 0x0806 and len(body) >= 28:
        r["proto"] = "arp"
        r["src"], r["dst"] = str(ipaddress.IPv4Address(body[14:18])), str(ipaddress.IPv4Address(body[24:28]))
    elif etype == 0x0800 and len(body) >= 20:
        r["proto"] = _IP_PROTO.get(body[9], "other")
        r["src"], r["dst"] = str(ipaddress.IPv4Address(body[12:16])), str(ipaddress.IPv4Address(body[16:20]))
    elif etype == 0x86DD and len(body) >= 40:
        nxt, pos = body[6], 40
        # đi qua Hop-by-Hop (0), Routing (43), Destination Options (60); ví dụ MLD nằm sau Hop-by-Hop
        while nxt in (0, 43, 60) and len(body) >= pos + 8:
            nxt, pos = body[pos], pos + (body[pos + 1] + 1) * 8
        r["proto"] = _IP_PROTO.get(nxt, "other")
        r["src"], r["dst"] = str(ipaddress.IPv6Address(body[8:24])), str(ipaddress.IPv6Address(body[24:40]))
    return r


def matches_icmp_or_arp(pkt: dict) -> bool:
    """Tương đương display filter `icmp || icmpv6 || arp`."""
    return pkt["proto"] in ("icmp", "icmpv6", "arp")
