"""LAB-05-08 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: python3 flowstats.py rtt.csv [...]
"""
import math
import sys


def summary(rtts: list) -> dict:
    got = [r for r in rtts if r is not None]
    out = {"loss_pct": 100 * (len(rtts) - len(got)) / len(rtts), "p50": None, "p99": None, "max": None, "jitter": None}
    if got:
        ordered = sorted(got)
        rank = lambda q: ordered[max(0, math.ceil(q * len(ordered) / 100) - 1)]
        diffs = [abs(b - a) for a, b in zip(got, got[1:])]
        out.update(p50=rank(50), p99=rank(99), max=ordered[-1], jitter=sum(diffs) / len(diffs) if diffs else 0.0)
    return out


def queue_delay_ms(packets: int, size_bytes: int, rate_bps: float) -> float:
    return packets * size_bytes * 8 / rate_bps * 1000


if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path, encoding="utf-8") as f:
            rows = f.read().split()[1:]
        print(path, summary([float(v) if (v := r.split(",")[2]) else None for r in rows]))
