"""LAB-05-03 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: python3 outage.py rtt.csv [pps]
"""
import sys


def read(text: str) -> list:
    rows = (line.split(",") for line in text.strip().splitlines()[1:])
    return [(int(s), float(t), float(r) if r else None) for s, t, r in rows]


def gaps(rows: list, pps: float) -> list:
    out, run = [], []
    for row in rows + [(None, None, 0.0)]:
        if row[2] is None:
            run.append(row)
            continue
        if len(run) >= 2:
            out.append({"start": run[0][1], "lost": len(run), "seconds": len(run) / pps})
        run = []
    return out


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print(gaps(read(f.read()), float(sys.argv[2]) if len(sys.argv) > 2 else 100))
