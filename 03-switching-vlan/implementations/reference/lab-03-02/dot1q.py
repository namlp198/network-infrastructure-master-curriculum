"""LAB-03-02 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: python3 dot1q.py capture.pcap   (cần l2parse.read_pcap của LAB-00-02)
"""
import struct
import sys


def parse(frame: bytes) -> dict:
    pos, tags = 12, []
    while True:
        if len(frame) < pos + 2:
            raise ValueError("frame bị cắt")
        etype = struct.unpack_from("!H", frame, pos)[0]
        if etype not in (0x8100, 0x88A8):
            return {"tags": tags, "ethertype": etype}
        if len(frame) < pos + 4:
            raise ValueError("tag bị cắt")
        tci = struct.unpack_from("!H", frame, pos + 2)[0]
        tags.append((etype, tci >> 13, (tci >> 12) & 1, tci & 0x0FFF))
        pos += 4


def tag(frame: bytes, vid: int, pcp: int = 0, dei: int = 0) -> bytes:
    if not 0 <= vid <= 4094:
        raise ValueError("VID ngoài 0..4094")
    return frame[:12] + struct.pack("!HH", 0x8100, (pcp << 13) | (dei << 12) | vid) + frame[12:]


if __name__ == "__main__":
    from l2parse import read_pcap
    for ts, frame in read_pcap(sys.argv[1]):
        r = parse(frame)
        if r["tags"]:
            print(f"{ts:.6f} " + " ".join(f"vid={v} pcp={p} dei={e}" for _, p, e, v in r["tags"]))
