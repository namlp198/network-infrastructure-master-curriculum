# Lộ trình học 38 tuần

| Giai đoạn | Module | Thời lượng | Tuần |
|---|---|---:|---|
| Lab & Tooling | M00 | 1 tuần | 1 |
| Foundation | M01–M03 + ôn tập | 5 tuần | 2–6 |
| Engineering | M04–M06 + ôn tập | 10 tuần | 7–16 |
| Infrastructure | M07–M09 + ôn tập | 8 tuần | 17–24 |
| Advanced | M10–M12 | 7 tuần | 25–31 |
| Robotics | M13 | 3 tuần | 32–34 |
| Capstone | Dự án tổng hợp | 4 tuần | 35–38 |
| **Tổng** | | **38 tuần** | |

Thời lượng trên giả định học đều đặn khoảng 10–12 giờ mỗi tuần cho phần **[Core]** và **[Robotics]**. Các mục **[Elective]** không nằm trong lịch chính; học thêm khi cần hoặc kéo dài lịch tương ứng. Người theo track enterprise có thể bỏ M13 và dùng 3 tuần đó cho Elective.

## Mức năng lực mục tiêu

| Module | Enterprise track | Robotics track |
|---|---|---|
| M00 Lab & Tooling | L2 | L2 |
| M01 Fundamentals | L2 | L2 |
| M02 OSI/TCP-IP | L3 | L3 |
| M03 Switching & VLAN | L3 | L3 |
| M04 IP & Subnetting | L3 | L3 |
| M05 Routing, Multicast & QoS | L3 | L3 |
| M06 Wi-Fi | L2 | **L3–L4** |
| M07 Services & Linux | L3 | **L3–L4** |
| M08 Security | L3 | L2–L3 |
| M09 Enterprise/WAN/DC | L3 | L2 |
| M10 Troubleshooting | L3 | L3 |
| M11 Industrial & IoT | L1–L2 | L3 |
| M12 Automation | L2–L3 | L2 |
| M13 Robotics Networking | L1 | **L3–L4** |

## Lịch theo tuần

| Tuần | Nội dung |
|---:|---|
| 1 | M00 — Lab setup, Wireshark, tcpdump, iperf3, iproute2 |
| 2 | M01 — Network fundamentals |
| 3 | M02 — OSI, TCP/IP và packet analysis |
| 4 | M03 — Ethernet và switching |
| 5 | M03 — VLAN, STP, LACP, IGMP snooping, 802.1p |
| 6 | Ôn tập Level 1 và mini project LAN |
| 7 | M04 — IPv4, IPv6 addressing và subnetting |
| 8 | M04 — VLSM, IPv6 SLAAC/ND và NAT |
| 9 | M05 — Static routing (IPv4/IPv6), FHRP |
| 10 | M05 — OSPFv2/OSPFv3, BFD |
| 11 | M05 — BGP overview, ECMP, tunnel |
| 12 | M05 — IP multicast và QoS |
| 13 | M06 — RF và Wi-Fi fundamentals |
| 14 | M06 — WLAN architecture và roaming |
| 15 | M06 — WLAN security, WMM, multicast trên Wi-Fi |
| 16 | Ôn tập Level 2 và WLAN mini project |
| 17 | M07 — DHCP, DNS, NTP |
| 18 | M07 — Linux networking, `tc`, netem |
| 19 | M07 — nftables (cơ chế) và WireGuard |
| 20 | M08 — Firewall policy và segmentation |
| 21 | M08 — Remote access, IDS/IPS, NAC, secure management |
| 22 | M09 — Enterprise architecture và WAN |
| 23 | M09 — Data Center core và virtual networking |
| 24 | Ôn tập Level 3 và enterprise project |
| 25 | M10 — Troubleshooting methodology |
| 26 | M10 — Monitoring và packet analysis |
| 27 | M10 — Performance engineering |
| 28 | M11 — Industrial Ethernet và protocols |
| 29 | M11 — PTP/TSN, industrial wireless, OT security |
| 30 | M12 — Python network automation |
| 31 | M12 — Ansible, API, source of truth, Batfish |
| 32 | M13 — Kiến trúc mạng robot, ROS 2 middleware qua mạng |
| 33 | M13 — Message lớn, discovery, QoS end-to-end, đồng bộ thời gian |
| 34 | M13 — Cellular, RTK/NTRIP, remote access, fail-safe |
| 35–38 | Capstone project, kiểm thử và tài liệu hóa |

Track enterprise: tuần 32–34 dùng cho các mục **[Elective]** (BGP nâng cao, VXLAN/EVPN, Kubernetes networking).

## Checklist tiến độ

Sao chép sang `reports/progress.md` và đánh dấu khi có bằng chứng thực hành.

Đánh dấu từng mục khi đã học và có bằng chứng thực hành.

### Level 0 — Lab & Tooling

- [ ] M00 — Lab Setup & Core Tooling

### Level 1 — Foundation

- [ ] M01 — Computer Networking Fundamentals
- [ ] M02 — OSI & TCP/IP Protocol Architecture
- [ ] M03 — Ethernet, Switching & VLAN
- [ ] Hoàn thành mini project LAN

### Level 2 — Engineering

- [ ] M04 — IP Addressing & Subnetting
- [ ] M05 — Routing, Multicast & QoS
- [ ] M06 — Wireless Networking
- [ ] Hoàn thành mini project WLAN

### Level 3 — Infrastructure

- [ ] M07 — Network Services & Linux Networking
- [ ] M08 — Network Security & Firewall
- [ ] M09 — Enterprise, WAN & Data Center
- [ ] Hoàn thành enterprise network project

### Level 4 — Advanced

- [ ] M10 — Network Monitoring & Troubleshooting
- [ ] M11 — Industrial Networking & IoT
- [ ] M12 — Network Automation & SDN
- [ ] M13 — Robotics & Autonomous Systems Networking (robotics track)
- [ ] Hoàn thành capstone

## Thang đánh giá

| Mức | Mô tả |
|---|---|
| L0 — Awareness | Nhận biết thuật ngữ và vai trò |
| L1 — Foundation | Giải thích được nguyên lý |
| L2 — Practitioner | Tự triển khai lab theo hướng dẫn |
| L3 — Independent Engineer | Tự thiết kế, triển khai và xử lý lỗi |
| L4 — Advanced Engineer | Tối ưu, đánh giá trade-off và thiết kế hệ thống phức tạp |
| L5 — Architect | Xây dựng kiến trúc, tiêu chuẩn và chiến lược vận hành |

## Cơ cấu điểm và điều kiện qua module

| Thành phần | Tỷ trọng |
|---|---:|
| Kiến thức nền tảng và kiểm tra lý thuyết | 20% |
| Bài lab cấu hình | 25% |
| Packet analysis và troubleshooting | 20% |
| Thiết kế kiến trúc | 15% |
| Engineering project | 20% |

### Điều kiện hoàn thành một module

- Đạt tối thiểu 70% bài kiểm tra kiến thức.
- Hoàn thành các lab bắt buộc.
- Nộp đầy đủ topology, cấu hình và kết quả kiểm thử.
- Có thể giải thích ít nhất một lỗi thực tế và cách xác định nguyên nhân.
- Không có lỗi nghiêm trọng về an toàn hoặc bảo mật trong bài lab.
