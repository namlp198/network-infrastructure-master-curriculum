<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M07 — Network Services & Linux Networking

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [7.1](lessons/7.1-core-network-services.md) | Core network services | khung |
| [7.2](lessons/7.2-linux-networking-stack-traffic-control.md) | Linux Networking Stack & Traffic Control | khung |
| [7.3](lessons/7.3-co-che-vpn-tren-linux.md) | Cơ chế VPN trên Linux | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-07-01](labs/LAB-07-01.md) | Dựng máy chủ Linux cung cấp DHCPv4/v6 (qua DHCP Relay cho 2 VLAN) và Split-Horizon DNS (Unbound/CoreDNS) cùng NTP (`chrony`). | khung |
| [LAB-07-02](labs/LAB-07-02.md) | Biến một Linux box thành Router + Stateful Firewall dùng bảng `inet` của **`nftables`**, định tuyến và NAT cho mạng LAN Dual-Stack. | khung |
| [LAB-07-03](labs/LAB-07-03.md) | Cấu hình Policy Routing (`ip rule` + 2 bảng route) trên máy Linux có 2 cổng uplink để hướng lưu lượng theo nguồn hoặc nhãn đánh dấu (`fwmark`). | khung |
| [LAB-07-04](labs/LAB-07-04.md) | Thiết lập đường hầm **WireGuard site-to-site** giữa hai mạng LAN riêng biệt, trong đó một đầu đứng sau bộ NAT không có IP public tĩnh. | khung |
| [LAB-07-05](labs/LAB-07-05.md) | Cố tình đặt MTU đường hầm sai hoặc chặn ICMP Fragmentation Needed / Packet Too Big để tái hiện lỗi **TCP treo sau bắt tay**; chẩn đoán bằng `tcpdump` và khắc phục triệt để bằng `MTU = 1420` kết hợp rule `tcp flags syn tcp option maxseg size set rt mtu` trong `nftables`. | khung |
| [LAB-07-06](labs/LAB-07-06.md) | Dùng `tc netem` giả lập đường truyền không dây suy hao (`delay 35ms 15ms distribution normal loss 2%`), đo sự sụt giảm của TCP CUBIC vs BBR và lưu lượng UDP thời gian thực. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Triển khai vững chắc các dịch vụ hạ tầng cốt lõi và làm chủ ngăn xếp mạng của Linux Kernel để biến Linux thành router, firewall, bộ điều tiết băng thông/giả lập mạng và VPN gateway hiệu năng cao.

### 7.1. Core network services

- **DHCPv4 / DHCPv6 Server** trên Linux (Kea DHCP hoặc dnsmasq) và cấu hình **DHCP Relay Agent** (`dhcrelay`/router helper) chuyển tiếp qua nhiều VLAN.
- Kiến trúc **DNS**: phân biệt Recursive Resolver (Unbound), Authoritative DNS (BIND9 / CoreDNS), Forwarder, Caching và **Split-Horizon DNS** (trả IP nội bộ cho máy trong LAN, IP public cho ngoài Internet).
- Các loại bản ghi DNS thiết yếu: `A`, `AAAA`, `CNAME`, `NS`, `SOA`, `PTR` (reverse DNS — rất cần khi đọc `traceroute`/log), `MX`, `TXT`, `SRV`.
- Đồng bộ thời gian hệ thống với **NTP (RFC 5905)** sử dụng `chrony`: stratum, clock drift/slew vs step.
- Dịch vụ vận hành và tích hợp: Syslog tập trung (`rsyslog`/Journald), SNMPv3, SSH hardening, Reverse Proxy (Nginx/Caddy/HAProxy) và khái niệm nền tảng về thư mục định danh (LDAP/Active Directory) cùng chia sẻ tệp mạng (NFS/SMB).

### 7.2. Linux Networking Stack & Traffic Control

- Đặt tên interface nhất quán (Predictable Network Interface Names), quản lý cấu hình bền vững qua `Netplan` / `systemd-networkd` / `NetworkManager (nmcli)`.
- Quản trị tầng liên kết và ảo hóa trong Kernel: **Linux Bridge** (kèm `vlan_filtering 1`), VLAN sub-interface (`802.1Q`), Bonding/LACP (`mode 802.3ad`), `veth` pair, **Network Namespaces** và thiết bị ảo `TUN` (L3) vs `TAP` (L2).
- Định tuyến trên Linux: bật IPv4/IPv6 forwarding (`sysctl`), **Policy-Based Routing** đa bảng định tuyến (`ip rule` + `ip route show table <id>`) và hành vi của `rp_filter` (Strict vs Loose mode khi có đường đi bất đối xứng).
- Cơ chế lọc gói trong Kernel với **`nftables`** (thay thế hoàn toàn `iptables` legacy): cấu trúc Table (`inet` gộp chung IPv4/IPv6), Chain, Netfilter Hooks (`prerouting`, `input`, `forward`, `output`, `postrouting`), Connection Tracking (`ct state`), Named Sets/Maps và NAT/Masquerade.
- **Linux Traffic Control (`tc`)**: kiến trúc `qdisc` (classless vs classful), `class` và `filter`; bóp băng thông phân cấp bằng `htb`, chống bufferbloat bằng `fq_codel` / `cake` và dùng **`tc netem`** giả lập độ trễ, jitter, mất gói, đảo thứ tự gói (công cụ bắt buộc để kiểm thử ứng dụng Wi-Fi/WAN/Robot ngay trên bàn làm việc).
- Tinh chỉnh hiệu năng Kernel (Tuning): bộ đệm socket (`net.core.rmem_max`, `wmem_max`, `rmem_default`), backlog, kiểm tra gói rơi ở mức NIC/ring buffer/kernel (`ip -s link`, `ethtool -S`, `nstat` / `/proc/net/snmp`).
- Lập trình socket thực tế: tùy chọn socket cho Multicast (`IP_ADD_MEMBERSHIP`, `IP_MULTICAST_IF`, `IP_MULTICAST_TTL`) và gắn nhãn ưu tiên (`IP_TOS` / `IPV6_TCLASS`, `SO_BINDTODEVICE`).

> [!NOTE]
> **Phân định phạm vi:** `M07` tập trung làm chủ **cơ chế kỹ thuật trên Linux** (`nftables` hooks/conntrack, một đường hầm WireGuard/IPsec). Thiết kế **chính sách phân vùng bảo mật, PKI và kiến trúc truy cập từ xa** học ở `M08`; kiến trúc **WAN đa chi nhánh và kết nối Cloud** học ở `M09`.

### 7.3. Cơ chế VPN trên Linux

- Nguyên lý đóng gói đường hầm mã hóa L3, bảng định tuyến bên trong vs bên ngoài đường hầm (underlay vs overlay).
- **WireGuard**: cặp khóa đường cong bất đối xứng, khái niệm **Cryptokey Routing (`AllowedIPs`)** vừa làm bảng định tuyến vừa làm ACL nguồn, và tham số `PersistentKeepalive` để duy trì lỗ mở NAT/CGNAT.
- Tổng quan IPsec (IKEv2 + ESP) trên Linux với `strongSwan` ở mức triển khai 1 đường hầm chuẩn để giao tiếp với firewall/cloud của đối tác.
- Split-tunnel vs Full-tunnel.
- **Bài toán kinh điển MTU & TCP MSS trên VPN:** tính toán overhead của WireGuard (60 byte trên IPv4, 80 byte trên IPv6 → MTU chuẩn `1420`) và cấu hình **TCP MSS Clamping** trên `nftables` để ngăn hiện tượng ping thông nhưng phiên HTTPS/SSH bị treo cứng khi PMTUD bị chặn.

### Bài lab

1. Dựng máy chủ Linux cung cấp DHCPv4/v6 (qua DHCP Relay cho 2 VLAN) và Split-Horizon DNS (Unbound/CoreDNS) cùng NTP (`chrony`).
2. Biến một Linux box thành Router + Stateful Firewall dùng bảng `inet` của **`nftables`**, định tuyến và NAT cho mạng LAN Dual-Stack.
3. Cấu hình Policy Routing (`ip rule` + 2 bảng route) trên máy Linux có 2 cổng uplink để hướng lưu lượng theo nguồn hoặc nhãn đánh dấu (`fwmark`).
4. Thiết lập đường hầm **WireGuard site-to-site** giữa hai mạng LAN riêng biệt, trong đó một đầu đứng sau bộ NAT không có IP public tĩnh.
5. Cố tình đặt MTU đường hầm sai hoặc chặn ICMP Fragmentation Needed / Packet Too Big để tái hiện lỗi **TCP treo sau bắt tay**; chẩn đoán bằng `tcpdump` và khắc phục triệt để bằng `MTU = 1420` kết hợp rule `tcp flags syn tcp option maxseg size set rt mtu` trong `nftables`.
6. Dùng `tc netem` giả lập đường truyền không dây suy hao (`delay 35ms 15ms distribution normal loss 2%`), đo sự sụt giảm của TCP CUBIC vs BBR và lưu lượng UDP thời gian thực.

### Tiêu chí hoàn thành

- Vận hành thành thạo hệ thống DNS, DHCP (+ Relay) và NTP trên Linux, biết cách khoanh vùng nhanh khi máy trạm không nhận IP hoặc không phân giải được tên.
- Viết được bộ rule `nftables` Dual-Stack sạch sẽ (dùng `inet` family, `ct state` và `set`) và hiểu luồng gói tin đi qua các Netfilter hook.
- Sử dụng thành thạo `tc` để shaping băng thông, bật AQM và giả lập điều kiện mạng xấu bằng `netem`.
- Dựng được VPN WireGuard vượt NAT và xử lý dứt điểm bài toán MTU/MSS Clamping dựa trên bằng chứng packet capture.
