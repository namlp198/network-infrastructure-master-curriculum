<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# Lộ trình học

## Lộ trình thời gian

| Giai đoạn | Module | Thời lượng | Tuần |
|---|---|---:|---|
| Lab & Tooling | M00 | 1 tuần | 1 |
| Foundation | M01–M03 + Ôn tập & Portfolio L1 | 5 tuần | 2–6 |
| Engineering | M04–M06 + Ôn tập & Portfolio L2 | 11 tuần | 7–17 |
| Infrastructure | M07–M09 + Ôn tập & Portfolio L3 | 9 tuần | 18–26 |
| Advanced Core | M10–M12 | 7 tuần | 27–33 |
| Track Specialization | M13 (Robotics) *hoặc* Deep-Dive Electives (Enterprise) | 3 tuần | 34–36 |
| Capstone | Dự án tốt nghiệp theo Track (chọn 1 trong 5) | 4 tuần | 37–40 |
| **Tổng cộng** | | **40 tuần** | **1–40** |

Thời lượng trên giả định cường độ học đều đặn **10–12 giờ/tuần**. Người theo **Enterprise Track** không bắt buộc học `M13` và sử dụng trọn 3 tuần (Tuần 34–36) để đào sâu các khối `[Elective]` (BGP policy/RPKI, VXLAN/EVPN, Cloud BGP/Transit, Kubernetes CNI).

## Mức năng lực mục tiêu

| Module | Enterprise Track | Robotics Track |
|---|---|---|
| M00 Lab & Tooling | L2 | L2 |
| M01 Fundamentals | L2 | L2 |
| M02 OSI & TCP/IP | L3 | L3 |
| M03 Switching & VLAN | L3 | L3 |
| M04 IP & Subnetting | L3 | L3 |
| M05 Routing, Multicast & QoS | L3 | L3 |
| M06 Wireless Networking (Wi-Fi) | L2–L3 | **L3–L4** |
| M07 Services & Linux Networking | L3 | **L3–L4** |
| M08 Security, PKI & Firewall | L3 | L2–L3 |
| M09 Enterprise, WAN, Cloud & DC | **L3–L4** | L2 |
| M10 Monitoring & Troubleshooting | L3 | L3 |
| M11 Industrial Networking & IoT | L1–L2 | L3 |
| M12 Automation & NetDevOps | L3 | L2 |
| M13 Robotics Networking | L1 (Tự chọn) | **L3–L4** |

## Lịch theo tuần

| Tuần | Module & Chủ đề trọng tâm | Đầu ra thực hành trong tuần |
|---:|---|---|
| **1** | **M00** — Lab setup, Starter IP Literacy, `iproute2`, Wireshark, `tcpdump`, `iperf3` | Git repo + **Portfolio M00** (namespace bridge Dual-Stack) |
| **2** | **M01** — Network fundamentals, cáp đồng/quang/PoE, các đại lượng hiệu năng | **Portfolio M01** (đo throughput/goodput/jitter dây vs Wi-Fi) |
| **3** | **M02** — OSI/TCP-IP, giải phẫu ARP/NDP, IPv4/IPv6, TCP/UDP/QUIC, DNS & TLS | **Portfolio M02** (giải phẫu `.pcap` full-stack & Python socket) |
| **4** | **M03 (P1)** — Ethernet switching, bảng MAC, VLAN, 802.1Q trunking & Inter-VLAN | Practice lab VLAN filtering, trunk capture & Inter-VLAN |
| **5** | **M03 (P2)** — RSTP/MSTP, LACP, First-Hop Security, IGMP snooping + querier, 802.1p | **Portfolio M03** (RSTP failover + multicast `iperf2` snooping) |
| **6** | **Ôn tập Level 1** — Tích hợp LAN nhiều switch + kiểm tra chẩn đoán L1/L2 | Bài kiểm tra tổng hợp Level 1 & rà soát Git repo |
| **7** | **M04 (P1)** — Hệ nhị phân/hex, IPv4 CIDR, FLSM/VLSM & Route Summarization | Practice lab tính VLSM & thiết kế cây IP 500 thiết bị |
| **8** | **M04 (P2)** — Kiến trúc IPv6, NDP/RA/SLAAC/DHCPv6, Dual-Stack & NAT/PAT/CGNAT | **Portfolio M04** (quy hoạch IP Dual-Stack + lab RA/NAT) |
| **9** | **M05 (P1)** — Nguyên lý chuyển tiếp L3, LPM, Static route Dual-Stack & VRRPv3 | Practice lab Static routing IPv4/IPv6 + VRRPv3 tracking |
| **10** | **M05 (P2)** — OSPFv2 & OSPFv3 (single/multi-area), network types & tăng tốc hội tụ với **BFD** | Practice lab đo thời gian hội tụ OSPF có và không có BFD |
| **11** | **M05 (P3)** — Tổng quan BGP (lab eBGP), ECMP, PBR & GRE/IPsec tunneling | Practice lab eBGP peering Dual-Stack giữa 2 AS |
| **12** | **M05 (P4)** — **IP Multicast chuyên sâu**: IGMPv2/v3, MLDv2, PIM-SM, SSM & bẫy RPF check | Practice lab PIM-SM xuyên router & chẩn đoán gãy RPF |
| **13** | **M05 (P5)** — **QoS Engineering**: DiffServ/DSCP, Queuing, Policing/Shaping & AQM (`fq_codel`/`cake`) | **Portfolio M05** (tổng hợp OSPF/PIM + đo triệt tiêu bufferbloat) |
| **14** | **M06 (P1)** — Vật lý vô tuyến RF, 2.4/5/6 GHz, link budget, 802.11 CSMA/CA & airtime | Practice lab khảo sát phổ kênh & bắt gói Monitor Mode |
| **15** | **M06 (P2)** — Kiến trúc WLAN, quy hoạch kênh/cell overlap & **Roaming `802.11k/v/r`** | Practice lab đo gián đoạn roaming bằng UDP sequence-number |
| **16** | **M06 (P3)** — Bảo mật WPA3/802.1X/PMF, **WMM QoS (RFC 8325)** & Multicast trên Wi-Fi | **Portfolio M06** (roaming + multicast-to-unicast + WMM EF) |
| **17** | **Ôn tập Level 2** — Tích hợp Routing + QoS + Multi-AP WLAN | Bài kiểm tra tổng hợp Level 2 & thiết kế mini-WLAN |
| **18** | **M07 (P1)** — Dịch vụ mạng trên Linux: DHCP (+ Relay), Split-Horizon DNS & NTP (`chrony`) | Practice lab cụm dịch vụ hạ tầng trên Ubuntu Server |
| **19** | **M07 (P2)** — Linux networking stack: bridge, bonding, policy routing, `tc` (`htb`/`netem`) & tuning | Practice lab policy routing + giả lập đường suy hao `tc netem` |
| **20** | **M07 (P3)** — Cơ chế `nftables` (family `inet`, conntrack, sets) & **WireGuard + MTU/MSS Clamping** | **Portfolio M07** (Linux Gateway + WireGuard sửa lỗi treo MSS) |
| **21** | **M08 (P1)** — Kiến trúc phân vùng Zone-based Firewall, Default-Deny, Egress & IPv6 RFC 4890 | Practice lab OPNsense 5 vùng + Firewall Rule Matrix |
| **22** | **M08 (P2)** — **Internal PKI (`step-ca` / mTLS)**, 802.1X/RADIUS, Remote Access RBAC & IDS/IPS | **Portfolio M08** (Firewall Dual-Stack + Internal CA/mTLS + audit) |
| **23** | **M09 (P1)** — Kiến trúc Enterprise Campus, dự phòng HA & Multi-WAN / SD-WAN failover | Practice lab HQ + 2 Branch với Multi-WAN SLA failover |
| **24** | **M09 (P2)** — **Cloud & Hybrid Networking**: VPC, SG vs NACL, NAT GW & Cloud WireGuard/IPsec Hub | Practice lab nối Hybrid VPN từ On-Prem lên Cloud VPC |
| **25** | **M09 (P3)** — Data Center **Spine-Leaf L3 ECMP** (+ VXLAN/EVPN overview) & Virtual/Container net | **Portfolio M09** (Hybrid Cloud/WAN hoặc Spine-Leaf + Container) |
| **26** | **Ôn tập Level 3** — Rà soát toàn diện kiến trúc hạ tầng & bảo mật doanh nghiệp | Bài kiểm tra tổng hợp Level 3 |
| **27** | **M10 (P1)** — Phương pháp luận Troubleshooting & dựng stack Prometheus + Grafana + Syslog/Flow | Practice lab dashboard observability & đo baseline hệ thống |
| **28** | **M10 (P2)** — Giải phẫu bệnh lý hiệu năng: TCP ZeroWindow/Retrans, MTU blackhole, RPF, UDP drop | Practice lab phân tích sâu chuỗi `.pcap` bệnh lý thực tế |
| **29** | **M10 (P3)** — Thực chiến phòng lab "Break & Fix" đa lỗi phức hợp & viết báo cáo Incident RCA | **Portfolio M10** (hồ sơ gỡ rối 6 lỗi ẩn + báo cáo RCA) |
| **30** | **M11 (P1)** — Industrial Ethernet (MRP/PRP/HSR) & giao thức OT (Modbus, PROFINET, EtherCAT, OPC UA, MQTT) | Practice lab Modbus TCP + MQTT/TLS qua phân vùng |
| **31** | **M11 (P2)** — Đồng bộ thời gian **PTP (`linuxptp`) / TSN**, Industrial Wireless & bảo mật **IEC 62443** | **Portfolio M11** (kiến trúc Purdue/IDMZ + đo PTP hardware ts) |
| **32** | **M12 (P1)** — Python cho kỹ sư mạng (Netmiko/NAPALM/API) & tự động hóa cấu hình với **Ansible + Jinja2** | Practice lab script kiểm toán đồng thời + Ansible backup/deploy |
| **33** | **M12 (P2)** — YANG/gNMI telemetry, **NetBox Source of Truth**, Containerlab & kiểm chứng **Batfish** | **Portfolio M12** (pipeline NetBox → Jinja2 → Batfish → Clab) |
| **34** | **M13 (P1)** *[Robotics]* — Kiến trúc Onboard/Offboard, ROS 2 DDS (SPDP/SEDP, RTPS ports) & **`rmw_zenoh`** *(Enterprise: Elective BGP/EVPN)* | Practice lab cô lập Onboard + giải phẫu RTPS & Zenoh router |
| **35** | **M13 (P2)** *[Robotics]* — Message lớn (`PointCloud2`), tuning UDP buffer, QoS end-to-end & **PTP cho sensor** *(Enterprise: Elective Cloud BGP/Transit)* | Practice lab khử lỗi IP fragmentation + DSCP→WMM + PTP SLAM |
| **36** | **M13 (P3)** *[Robotics]* — **Multi-WAN (Wi-Fi ↔ 4G CGNAT) qua WireGuard**, RTK/NTRIP & kiểm thử **Fail-Safe** *(Enterprise: Elective Kubernetes CNI)* | **Portfolio M13** (Multi-WAN failover + RTK aging + bảng FMEA) |
| **37–40** | **CAPSTONE** — Chọn 1 trong 5 dự án theo Track: Thiết kế → Triển khai → Đo kiểm chịu lỗi → Tài liệu hóa | **Đồ án Capstone hoàn chỉnh** kèm số đo nghiệm thu & Runbook |

## Checklist tiến độ

Sao chép sang `reports/progress.md` rồi đánh dấu.

Chỉ đánh dấu hoàn thành khi đã tự tay triển khai chạy thông và commit đủ **Module Portfolio Lab** tương ứng vào Git.

- [ ] **Level 0:** `M00` — Lab Setup, Starter IP Literacy & Core Tooling *(Portfolio M00)*
- [ ] **Level 1:** `M01` — Computer Networking Fundamentals *(Portfolio M01)*
- [ ] **Level 1:** `M02` — OSI & TCP/IP Protocol Architecture *(Portfolio M02)*
- [ ] **Level 1:** `M03` — Ethernet, Switching, VLAN, Multicast L2 & 802.1p *(Portfolio M03)*
- [ ] **Level 2:** `M04` — IPv4/IPv6 Addressing, Subnetting & NAT *(Portfolio M04)*
- [ ] **Level 2:** `M05` — Routing, IP Multicast & QoS Engineering *(Portfolio M05)*
- [ ] **Level 2:** `M06` — Wireless Networking, Roaming & WMM *(Portfolio M06)*
- [ ] **Level 3:** `M07` — Network Services, Linux Traffic Control & WireGuard *(Portfolio M07)*
- [ ] **Level 3:** `M08` — Network Security, Internal PKI/mTLS & Firewall *(Portfolio M08)*
- [ ] **Level 3:** `M09` — Enterprise, WAN, Cloud VPC & Data Center *(Portfolio M09)*
- [ ] **Level 4:** `M10` — Network Monitoring, Observability & Troubleshooting *(Portfolio M10)*
- [ ] **Level 4:** `M11` — Industrial Networking, PTP/TSN & OT Security *(Portfolio M11)*
- [ ] **Level 4:** `M12` — Network Automation, Source of Truth & Validation *(Portfolio M12)*
- [ ] **Level 4 (Track):** `M13` — Robotics & Autonomous Systems Networking *(Portfolio M13)* **hoặc** Chuyên đề `[Elective]` Enterprise
- [ ] **Tốt nghiệp:** Hoàn thành & nghiệm thu **1 Capstone Project** (Tuần 37–40)

## Thang đánh giá

| Cấp độ | Định danh | Biểu hiện năng lực có thể kiểm chứng |
|---|---|---|
| **L0** | Awareness | Nhận biết đúng thuật ngữ, mục đích công nghệ và vị trí của nó trong kiến trúc tổng thể |
| **L1** | Foundation | Giải thích đúng nguyên lý hoạt động bên trong giao thức và đọc hiểu sơ đồ/cấu hình có sẵn |
| **L2** | Practitioner | Tự dựng được lab, cấu hình đúng theo tài liệu chuẩn và thu thập được dữ liệu đo kiểm cơ bản |
| **L3** | Independent Engineer | Tự thiết kế cho bài toán mới, triển khai không cần cầm tay chỉ việc và tự chẩn đoán/xử lý lỗi bằng bằng chứng |
| **L4** | Advanced Engineer | Tối ưu hiệu năng ở điều kiện biên, phân tích sâu các đánh đổi (trade-offs) và thiết kế hệ thống chịu lỗi phức tạp |
| **L5** | Principal / Architect | Định hình kiến trúc tổng thể đa miền, xây dựng tiêu chuẩn kỹ thuật và chiến lược vận hành dài hạn cho tổ chức |

## Cơ cấu điểm và điều kiện qua module

| Hạng mục đánh giá | Tỷ trọng | Trọng tâm chấm điểm |
|---|---:|---|
| Kiểm tra nguyên lý & Đọc phân tích Header/Cấu hình | 15% | Hiểu bản chất cơ chế, không hỏi mẹo học vẹt cú pháp lệnh |
| Chuỗi Module Portfolio Labs (14 bộ hồ sơ chuẩn) | 30% | Tái tạo được kết quả, cấu hình sạch, Dual-Stack và số đo trung thực |
| Thi thực hành Troubleshooting ("Break & Fix" trên lab sống) | 25% | Phương pháp khoanh vùng, tốc độ tìm đúng root cause dựa trên `.pcap`/counters |
| Thiết kế kiến trúc & Quy hoạch (IP/VLAN/QoS/Rule Matrix) | 10% | Khả năng mở rộng, tính nhất quán và chặt chẽ về bảo mật |
| Dự án tốt nghiệp (Capstone Project) | 20% | Hệ thống chạy ổn định dưới bài test chịu lỗi, đo kiểm định lượng và runbook hoàn chỉnh |

### Điều kiện đạt của từng Module

- Đạt tối thiểu **70%** bài kiểm tra nguyên lý giao thức.
- Hoàn thành các bài thực hành cốt lõi trong tuần và nộp đủ **1 bộ Module Portfolio Lab** đúng chuẩn 8 thành phần (Mục 4.3).
- Trình bày và bảo vệ trực tiếp được ít nhất **1 ca xử lý lỗi** (triệu chứng → giả thuyết → bằng chứng packet/counter → nguyên nhân gốc → cách sửa).
- Không vi phạm lỗi nghiêm trọng về an toàn vận hành hoặc bảo mật cơ bản (ví dụ: mở cổng quản trị không mã hóa ra WAN, chặn toàn bộ ICMPv6 làm hỏng PMTUD, nối thẳng mạng OT/MCU ra mạng không tin cậy, hoặc phụ thuộc E-Stop vào Wi-Fi thường).
