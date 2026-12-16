"""LAB-02-02 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: python3 tcpanalyze.py capture.pcap   (lọc sẵn một kết nối; cần l2parse của LAB-00-02)
"""
import ipaddress
import struct
import sys


def _segment(frame):
    if len(frame) < 34 or frame[12:14] != b"\x08\x00" or frame[23] != 6:
        return None
    ip = frame[14:]
    ihl, total = (ip[0] & 0xF) * 4, struct.unpack("!H", ip[2:4])[0]
    tcp = ip[ihl:total]  # cắt theo Total Length để bỏ phần đệm Ethernet
    sport, dport, seq = struct.unpack("!HHI", tcp[:8])
    off, flags, window = (tcp[12] >> 4) * 4, tcp[13], struct.unpack("!H", tcp[14:16])[0]
    opts, i, mss, ws = tcp[20:off], 0, None, None
    while i < len(opts) and opts[i] != 0:
        if opts[i] == 1:
            i += 1
            continue
        kind, length = opts[i], opts[i + 1]
        if length < 2:
            break
        if kind == 2:
            mss = struct.unpack("!H", opts[i + 2:i + 4])[0]
        elif kind == 3:
            ws = opts[i + 2]
        i += length
    addr = lambda b, p: f"{ipaddress.IPv4Address(b)}:{p}"
    return {"src": addr(ip[12:16], sport), "dst": addr(ip[16:20], dport), "seq": seq, "len": len(tcp) - off,
            "syn": bool(flags & 2), "ack": bool(flags & 16), "fin": bool(flags & 1), "rst": bool(flags & 4),
            "window": window, "mss": mss, "wscale": ws}


def _add(ranges, start, end):
    """Thêm [start, end) vào danh sách đoạn rời nhau; trả (đoạn mới, số byte mới)."""
    before = sum(e - s for s, e in ranges)
    merged = []
    for s, e in sorted(ranges + [(start, end)]):
        if merged and s <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    return merged, sum(e - s for s, e in merged) - before


def analyze(packets):
    segs = [(ts, s) for ts, f in packets if (s := _segment(f))]
    syn_ts, syn = next((ts, s) for ts, s in segs if s["syn"] and not s["ack"])
    client, server = syn["src"], syn["dst"]
    r = {"client": client, "server": server, "mss": {"client": None, "server": None},
         "wscale": {"client": None, "server": None}, "handshake_rtt_ms": None,
         "bytes": {"client": 0, "server": 0}, "retransmissions": 0, "zero_windows": 0, "close": "open"}
    seen, fins, rst = {"client": [], "server": []}, set(), False
    for ts, s in segs:
        side = "client" if s["src"] == client else "server"
        if s["syn"]:
            r["mss"][side], r["wscale"][side] = s["mss"], s["wscale"]
            if side == "server" and r["handshake_rtt_ms"] is None:
                r["handshake_rtt_ms"] = (ts - syn_ts) * 1000
        if s["len"]:
            seen[side], new = _add(seen[side], s["seq"], s["seq"] + s["len"])
            r["bytes"][side] += new
            r["retransmissions"] += new == 0
        rst |= s["rst"]
        r["zero_windows"] += s["window"] == 0 and not s["rst"]
        if s["fin"]:
            fins.add(side)
    r["close"] = "rst" if rst else "fin" if len(fins) == 2 else "open"
    return r


if __name__ == "__main__":
    from l2parse import read_pcap
    for k, v in analyze(read_pcap(sys.argv[1])).items():
        print(f"{k}: {v}")
