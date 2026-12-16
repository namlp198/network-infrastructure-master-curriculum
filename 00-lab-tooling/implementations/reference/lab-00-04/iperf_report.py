"""LAB-00-04 — lời giải tham khảo. Chỉ xem sau khi tự làm.

Dùng: python3 iperf_report.py ket-qua.json "điều kiện đo"
"""
import json
import sys


def summarize(data: dict) -> dict:
    if data.get("error"):
        raise ValueError(data["error"])
    start, end = data["start"]["test_start"], data["end"]
    udp = start["protocol"] == "UDP"
    # sum_received là số đo phía nhận; bản iperf3 cũ chỉ có "sum" cho UDP
    recv = end.get("sum_received") or end.get("sum")
    return {
        "protocol": start["protocol"],
        "direction": "server→client" if start.get("reverse") else "client→server",
        "streams": start["num_streams"],
        "mbps": round(recv["bits_per_second"] / 1e6, 1),
        "retransmits": None if udp else end.get("sum_sent", {}).get("retransmits"),
        "jitter_ms": recv.get("jitter_ms") if udp else None,
        "lost_percent": recv.get("lost_percent") if udp else None,
    }


def markdown_row(s: dict, conditions: str) -> str:
    keys = ["protocol", "direction", "streams", "mbps", "retransmits", "jitter_ms", "lost_percent"]
    cells = ["-" if s[k] is None else str(s[k]) for k in keys] + [conditions]
    return "| " + " | ".join(cells) + " |"


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        print(markdown_row(summarize(json.load(f)), sys.argv[2]))
