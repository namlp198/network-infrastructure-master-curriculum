<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M07 — Network Services & Linux Networking

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [7.1](lessons/7.1-core-network-services.md) | Core network services | khung |
| [7.2](lessons/7.2-linux-networking.md) | Linux networking | khung |
| [7.3](lessons/7.3-vpn-tren-linux.md) | VPN trên Linux | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-07-01](labs/LAB-07-01.md) | Dựng DHCP và DNS trên Linux. | khung |
| [LAB-07-02](labs/LAB-07-02.md) | Cấu hình Linux làm gateway. | khung |
| [LAB-07-03](labs/LAB-07-03.md) | Tạo VLAN interface trên Linux. | khung |
| [LAB-07-04](labs/LAB-07-04.md) | Tạo Linux bridge và network namespace. | khung |
| [LAB-07-05](labs/LAB-07-05.md) | Cấu hình `nftables`. | khung |
| [LAB-07-06](labs/LAB-07-06.md) | Dựng WireGuard site-to-site. | khung |
| [LAB-07-07](labs/LAB-07-07.md) | Kiểm tra route và packet qua tunnel. | khung |
| [LAB-07-08](labs/LAB-07-08.md) | Viết script thu thập trạng thái interface và route. | khung |
| [LAB-07-09](labs/LAB-07-09.md) | Dùng `tc netem` giả lập link Wi-Fi xấu (delay 30 ms ± 20 ms, loss 2%) và quan sát ảnh hưởng tới TCP throughput và UDP. | khung |
| [LAB-07-10](labs/LAB-07-10.md) | Đo MTU hiệu dụng qua WireGuard và sửa lỗi MSS khi TCP bị treo. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Triển khai các dịch vụ nền tảng và sử dụng Linux làm server, router, gateway hoặc network appliance.

### 7.1. Core network services

- DHCP và DHCP relay.
- DNS recursive resolver.
- Authoritative DNS.
- Forwarder và caching.
- DNS records: A, AAAA, CNAME, MX, NS, PTR, TXT, SRV.
- Split-horizon DNS.
- NTP và time synchronization.
- SNMP.
- Syslog.
- SSH.
- HTTP/HTTPS.
- Proxy và reverse proxy.
- LDAP và Active Directory concepts.
- SMB và NFS.

### 7.2. Linux networking

- Network interface naming.
- `ip link`, `ip addr`, `ip route`.
- `ip neigh`.
- `ss` và socket inspection.
- `ethtool`.
- `nmcli` và Netplan.
- Linux bridge.
- VLAN sub-interface.
- Bonding / teaming.
- Policy routing.
- Network namespaces.
- veth pair.
- TUN/TAP.
- Linux routing và IP forwarding.
- `nftables` và `iptables`.
- `tc` traffic control: qdisc, class, filter; `htb` shaping; `fq_codel`, `cake`; `netem` để giả lập delay, jitter, loss (rất cần cho lab Wi-Fi/robot).
- Kernel network tuning: `net.core.rmem_max`, `wmem_max`, socket buffer, `ip -s link` drops.
- `tcpdump`.
- Socket programming, multicast socket (`IP_ADD_MEMBERSHIP`, `IP_MULTICAST_IF`, `IP_MULTICAST_TTL`).

> **Phạm vi:** M07 học *cơ chế* của firewall trên Linux (nftables: table, chain, hook, conntrack, set). Thiết kế *chính sách* và phân vùng bảo mật học ở M08.

### 7.3. VPN trên Linux

> **Phạm vi:** M07 học cơ chế và triển khai một tunnel. Kiến trúc remote access và chính sách học ở M08; VPN nhiều site, SD-WAN học ở M09.

- VPN concepts.
- WireGuard: key pair, peer, AllowedIPs (cryptokey routing), PersistentKeepalive khi đứng sau NAT.
- IPsec trên Linux (strongSwan) ở mức triển khai một tunnel.
- Routing qua tunnel; MTU/MSS của tunnel.
- Split tunnel và full tunnel.
- Key management.
- Certificate fundamentals.

### Bài lab

1. Dựng DHCP và DNS trên Linux.
2. Cấu hình Linux làm gateway.
3. Tạo VLAN interface trên Linux.
4. Tạo Linux bridge và network namespace.
5. Cấu hình `nftables`.
6. Dựng WireGuard site-to-site.
7. Kiểm tra route và packet qua tunnel.
8. Viết script thu thập trạng thái interface và route.
9. Dùng `tc netem` giả lập link Wi-Fi xấu (delay 30 ms ± 20 ms, loss 2%) và quan sát ảnh hưởng tới TCP throughput và UDP.
10. Đo MTU hiệu dụng qua WireGuard và sửa lỗi MSS khi TCP bị treo.

### Tiêu chí hoàn thành

- Dùng được `tc` để shaping và giả lập điều kiện mạng xấu.
- Quản trị được interface, address, route và firewall trên Linux.
- Phân tích được lỗi DNS/DHCP.
- Hiểu cách Linux forwarding packet.
- Dựng được VPN và kiểm chứng routing qua VPN.
