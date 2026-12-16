"""LAB-01-04 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: python3 udpstats.py ket-qua.csv [...]
"""
import sys


def load(text: str) -> tuple:
    head, *rows = text.strip().splitlines()
    return int(head.split("=")[1]), [tuple(map(int, r.split(","))) for r in rows]


def analyze(sent: int, records: list) -> dict:
    seen, unique, reordered, highest = set(), [], 0, -1
    for seq, s, r in records:
        if seq in seen:
            continue
        seen.add(seq)
        unique.append((s, r))
        if seq < highest:
            reordered += 1
        highest = max(highest, seq)
    jitter, gap = 0.0, 0
    for (s0, r0), (s1, r1) in zip(unique, unique[1:]):
        jitter += (abs((r1 - r0) - (s1 - s0)) - jitter) / 16
        gap = max(gap, r1 - r0)
    lost = sent - len(seen)
    return {
        "received": len(seen), "lost": lost, "lost_percent": 100 * lost / sent if sent else 0.0,
        "duplicates": len(records) - len(seen), "reordered": reordered,
        "jitter_ms": jitter / 1e6, "max_gap_ms": gap / 1e6,
    }


if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path, encoding="utf-8") as f:
            r = analyze(*load(f.read()))
        print(path, " ".join(f"{k}={v:.3f}" if isinstance(v, float) else f"{k}={v}" for k, v in r.items()))
