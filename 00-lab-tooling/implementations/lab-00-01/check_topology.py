#!/usr/bin/env python3
"""LAB-00-01 — kiểm tra topology do topo.sh của bạn dựng. Chạy: sudo python3 check_topology.py

Kỳ vọng: namespace nilab-sw có bridge br0; nilab-h1..h3 có eth0 với
10.10.0.1N/24 và fd00:10::1N/64; mọi cặp host ping được bằng cả IPv4 và IPv6.
"""
import json
import subprocess
import sys

HOSTS = {f"nilab-h{n}": (f"10.10.0.1{n}/24", f"fd00:10::1{n}/64") for n in (1, 2, 3)}
SWITCH = "nilab-sw"


def check_host(name: str, links: list) -> list:
    """links: output đã parse của `ip -j -n <ns> addr show`."""
    eth = next((l for l in links if l.get("ifname") == "eth0"), None)
    if eth is None:
        return [f"{name}: không có eth0"]
    errors = []
    if "UP" not in eth.get("flags", []):
        errors.append(f"{name}: eth0 chưa UP")
    have = {f"{a['local']}/{a['prefixlen']}" for a in eth.get("addr_info", [])}
    errors += [f"{name}: thiếu địa chỉ {w}" for w in HOSTS[name] if w not in have]
    return errors


def check_switch(links: list) -> list:
    """links: output đã parse của `ip -j -d -n nilab-sw link show`."""
    br = next((l for l in links if l.get("ifname") == "br0"), None)
    if br is None or br.get("linkinfo", {}).get("info_kind") != "bridge":
        return [f"{SWITCH}: br0 không tồn tại hoặc không phải bridge"]
    errors = [] if "UP" in br.get("flags", []) else [f"{SWITCH}: br0 chưa UP"]
    ports = [l for l in links if l.get("master") == "br0"]
    if len(ports) != 3:
        errors.append(f"{SWITCH}: br0 phải có 3 port, đang có {len(ports)}")
    errors += [f"{SWITCH}: port {p['ifname']} chưa UP" for p in ports if "UP" not in p.get("flags", [])]
    return errors


def run(*args) -> subprocess.CompletedProcess:
    return subprocess.run(args, capture_output=True, text=True)


def main() -> int:
    errors = []
    r = run("ip", "-j", "-d", "-n", SWITCH, "link", "show")
    errors += check_switch(json.loads(r.stdout)) if r.returncode == 0 else [f"không đọc được {SWITCH}: {r.stderr.strip()}"]
    for name in HOSTS:
        r = run("ip", "-j", "-n", name, "addr", "show")
        errors += check_host(name, json.loads(r.stdout)) if r.returncode == 0 else [f"không đọc được {name}: {r.stderr.strip()}"]
    if not errors:
        for src in HOSTS:
            for dst, addrs in HOSTS.items():
                if src == dst:
                    continue
                for a in addrs:
                    ip = a.split("/")[0]
                    if run("ip", "netns", "exec", src, "ping", "-c", "1", "-W", "2", ip).returncode:
                        errors.append(f"{src} không ping được {ip}")
    for e in errors:
        print(" -", e)
    print("ĐẠT" if not errors else f"CHƯA ĐẠT ({len(errors)} lỗi)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
