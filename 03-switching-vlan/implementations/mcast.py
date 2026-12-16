#!/usr/bin/env python3
"""Gửi/nhận UDP multicast (cho sẵn, dùng khi không có iperf2).

    python3 mcast.py recv 239.1.1.1 5001 <IP của interface> <số giây>
    python3 mcast.py send 239.1.1.1 5001 <IP của interface> <số giây>     # 50 gói/s, TTL 4
"""
import socket
import sys
import time

if __name__ == "__main__":
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    mode, group, port, iface, seconds = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], float(sys.argv[5])
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    end = time.monotonic() + seconds
    if mode == "send":
        s.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_IF, socket.inet_aton(iface))
        s.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 4)
        n = 0
        while time.monotonic() < end:
            s.sendto(bytes(1000), (group, port))
            n += 1
            time.sleep(0.02)
        print(f"sent {n}")
    else:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((group, port))
        s.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP,
                     socket.inet_aton(group) + socket.inet_aton(iface))
        s.settimeout(0.5)
        n = 0
        while time.monotonic() < end:
            try:
                s.recv(2000)
                n += 1
            except TimeoutError:
                pass
        print(f"received {n}")
