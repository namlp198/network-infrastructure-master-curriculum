#!/usr/bin/env python3
"""LAB-00-03 — chấm số đếm trong answers.json. Chạy: python3 check_answers.py answers.json"""
import json
import sys

from make_sample_pcap import build

QUESTIONS = {"arp": "arp", "icmp_or_icmpv6": "icmp", "tcp_port_80": "tcp80", "tcp_syn_without_ack": "syn",
             "udp_port_53": "udp53", "tcp_retransmissions": "retrans", "tcp_reset": "rst", "vlan_tagged": "vlan"}


def expected() -> dict:
    frames = build()
    return {q: sum(tag in tags for tags, _ in frames) for q, tag in QUESTIONS.items()}


def grade(answers: dict) -> list:
    """Trả danh sách câu sai (không tiết lộ đáp án)."""
    want = expected()
    wrong = [q for q in QUESTIONS if answers.get(q) != want[q]]
    filters = answers.get("display_filters", {})
    wrong += [f"display_filters.{q}: chưa ghi" for q in QUESTIONS if not str(filters.get(q, "")).strip()]
    return wrong


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        wrong = grade(json.load(f))
    for w in wrong:
        print(" - sai/thiếu:", w)
    print("ĐẠT" if not wrong else f"CHƯA ĐẠT ({len(wrong)} mục)")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
