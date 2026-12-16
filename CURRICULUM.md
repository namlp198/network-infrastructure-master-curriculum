# NETWORK INFRASTRUCTURE MASTER CURRICULUM
## Chương trình đào tạo Network Engineering & Infrastructure từ nền tảng đến chuyên sâu

- **Phiên bản:** 1.2
- **Định hướng:** Network Engineering, Enterprise & Cloud/Hybrid Infrastructure, Industrial Networking và Robotics Networking
- **Thời lượng tham khảo:** 36 tuần học chính (M00–M13) + 4 tuần Capstone = **40 tuần** (10–12 giờ/tuần)
- **Phương pháp:** Theory → Deep Dive → Implementation → Troubleshooting → Engineering Project

### Thay đổi trong v1.2 (so với v1.1)

| Nhóm | Thay đổi chính |
|---|---|
| **Thời lượng & Pacing** | Điều chỉnh từ 38 lên **40 tuần**: tách **M05.5 (IP Multicast)** và **M05.6 (QoS Engineering)** thành 2 tuần độc lập (Tuần 12 & 13); tăng **M09** từ 2 lên 3 tuần (Tuần 23–25) để tích hợp Cloud & Hybrid Networking. |
| **Thứ tự tiên quyết** | Bổ sung **0.2 — Starter IP Literacy** trong `M00` và quy ước dùng IP plan mẫu cho sẵn ở `M00–M03`, xóa độ lệch kiến thức khi làm lab namespace và Inter-VLAN trước khi học `M04`. |
| **Quy chế hồ sơ Lab** | Cải tổ Mục 4.3 thành **2 cấp độ hồ sơ**: *Practice Labs* (ghi chú gọn + pcap/config) và *Module Portfolio Lab* (1 bộ đủ 8 file chuẩn cho mỗi module) nhằm tránh quá tải hành chính. |
| **Nội dung mới** | **M09.5 — Cloud & Hybrid Networking**: VPC/VNet, routing, Security Group vs NACL, Site-to-Site VPN/WireGuard Hub trên Cloud để vượt CGNAT. |
| **Nội dung mới** | **Internal PKI & mTLS thực chiến** ở `M08` (dựng Internal CA với `step-ca`/OpenSSL, cấp và thu hồi chứng chỉ cho VPN/802.1X/MQTT/Zenoh) và cập nhật **QUIC / HTTP/3** ở `M02` & `M08`. |
| **Robotics nâng cao** | Kết nối bài toán **Seamless/Fast Multi-WAN Failover (Wi-Fi ↔ 4G/5G CGNAT)** qua **WireGuard roaming overlay** ở `M13.4–13.5` và bài lab thực nghiệm giữ phiên ROS 2/telemetry khi đổi mạng. |
| **Cấu trúc & Biên tập** | Quy định rõ cơ chế **chọn 1 trong 5 dự án Capstone** theo track ở Phần VII; cô đọng Phần XI thành **Robotics Reference Blueprint & Field Checklist** (xóa trùng lặp với `M13`); cập nhật RFC 8446/9000/5280 và link Cisco NetAcad (`netacad.com`). |

<details>
<summary>Lịch sử thay đổi v1.1 (so với v1.0)</summary>

- **Sửa lỗi chuẩn kỹ thuật:** Thống nhất lịch tuần; đính chính `802.11k` (*Radio Resource Measurement*); cập nhật RSTP (`802.1D-2004`), MSTP & TSN Qbv/Qbu/CB (`802.1Q-2018/2022` + `802.3br`); chuyển PoE sang Physical transmission.
- **Cấu trúc & Thứ tự học:** Thêm `M00` (Lab & Tooling); tách DHCP cơ bản (`M04`) và DHCP Linux (`M07`); tách cơ chế Linux (`M07`), chính sách bảo mật (`M08`) và WAN đa site (`M09`); tích hợp IPv6 song song IPv4; chia nhãn `[Core]`, `[Elective]`, `[Robotics]` và mức năng lực `L0–L5`.
- **Nội dung bổ sung ở v1.1:** Chuỗi Multicast & QoS xuyên suốt `M03 → M05 → M06 → M07`; module chuyên sâu `M13 — Robotics & Autonomous Systems Networking`; hiện đại hóa `M12` với NetBox/Nautobot, gNMI/OpenConfig, Batfish, Containerlab; bổ sung yêu cầu phần cứng (monitor-mode Wi-Fi, NIC hardware timestamping) và danh mục RFC.

</details>

---

## 1. Mục tiêu chương trình

Chương trình được thiết kế để xây dựng năng lực hiểu, thiết kế, triển khai, vận hành, bảo mật và xử lý sự cố hạ tầng mạng hiện đại. Trọng tâm không nằm ở việc học thuộc câu lệnh của một hãng thiết bị mà là hiểu nguyên lý giao thức, luồng dữ liệu, giới hạn vật lý/hệ thống và kiểm chứng mọi giả thuyết bằng dữ liệu đo đạc thực tế.

Sau chương trình, người học có thể:

1. Giải thích kiến trúc mạng máy tính và quá trình đóng gói/giải đóng gói dữ liệu ở mức bit/header.
2. Phân tích sâu Ethernet, TCP/IP (IPv4 & IPv6), ARP/NDP, ICMP/ICMPv6, TCP, UDP/QUIC, DNS và DHCP.
3. Thiết kế hệ thống địa chỉ IP, VLSM, VLAN và định tuyến cho hạ tầng nhiều phân đoạn.
4. Cấu hình và vận hành switch, router, access point và firewall theo chuẩn mở và thiết bị thực tế.
5. Thiết kế mạng LAN, WLAN, WAN, VPN, hạ tầng doanh nghiệp và kết nối lai lên Cloud (Hybrid VPC).
6. Quản trị dịch vụ mạng nền tảng và data plane/traffic control trên Linux.
7. Thiết kế kiến trúc bảo mật phân vùng, Internal PKI/mTLS, kiểm soát truy cập và truy cập từ xa an toàn.
8. Giám sát hiệu năng, phân tích packet capture và xử lý sự cố theo quy trình có thể lặp lại.
9. Hiểu mạng công nghiệp (OT), giao thức điều khiển/telemetry và đồng bộ thời gian chính xác (PTP/TSN).
10. Tự động hóa kiểm tra, sinh cấu hình từ Source of Truth, kiểm chứng offline và giám sát hạ tầng mạng.
11. Thiết kế mạng tin cậy, có cơ chế chuyển mạch dự phòng và fail-safe cho robot tự hành và hệ thống di động.

## 2. Nguyên tắc học tập

Mỗi chủ đề đều được tiếp cận qua 5 lớp:

1. **Theory:** Khái niệm, thuật ngữ, mô hình và bài toán mà giao thức giải quyết.
2. **Deep Dive:** Cơ chế bên trong giao thức, máy trạng thái, cấu trúc header và hành vi của thiết bị.
3. **Implementation:** Cấu hình, lập trình và triển khai trên lab mô phỏng hoặc phần cứng thật.
4. **Troubleshooting:** Chủ động tạo lỗi (fault injection), thu thập bằng chứng và truy vết nguyên nhân gốc.
5. **Engineering Project:** Tích hợp nhiều thành phần vào một bài toán có ràng buộc kỹ thuật và đo kiểm đầu ra.

### Tiêu chí thực hành bắt buộc

- Không học thuộc lệnh một cách máy móc; phải giải thích được tác dụng, điều kiện biên và hệ quả của từng cấu hình.
- Phân biệt rạch ròi các đại lượng khi kiểm thử: *link status*, *reachability*, *throughput/goodput*, *latency/RTT*, *jitter* và *packet loss*.
- Ưu tiên tiêu chuẩn mở, tài liệu kỹ thuật gốc của nhà sản xuất và RFC hiện hành.
- Thực hành trong môi trường lab cô lập; tuyệt đối không quét, phát multicast/RA hoặc thử nghiệm lỗi trên mạng sản xuất hay hệ thống không có quyền.
- Mọi bài lab có quy hoạch IP đều phải triển khai **Dual-Stack (IPv4 + IPv6)**, trừ khi đề bài ghi rõ lý do chỉ dùng IPv4 (ví dụ thiết bị OT legacy).
- Quy ước dải địa chỉ: ví dụ minh họa dùng dải tài liệu `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` (RFC 5737) và `2001:db8::/32` (RFC 3849); khi dựng lab thực tế dùng dải private RFC 1918 và IPv6 ULA `fd00::/8`.

### Phân loại nội dung

| Nhãn | Ý nghĩa |
|---|---|
| **[Core]** | Bắt buộc với mọi người học ở tất cả các định hướng |
| **[Elective]** | Tự chọn chuyên sâu theo nhu cầu công việc (BGP nâng cao, VXLAN/EVPN, Cloud Transit/BGP, Kubernetes CNI, SDN Controller) |
| **[Robotics]** | Bắt buộc với người theo **Robotics Track**, tự chọn với **Enterprise Track** |

> [!NOTE]
> Mọi mục không gắn nhãn riêng được mặc định hiểu là **[Core]**.

---

# PHẦN I — CURRICULUM STRUCTURE

## 3. Cấu trúc 5 cấp độ, 14 module

```mermaid
flowchart LR
    M00["Level 0: M00 Lab & Tooling"] --> L1["Level 1: Foundation (M01-M03)"]
    L1 --> L2["Level 2: Engineering (M04-M06)"]
    L2 --> L3["Level 3: Infrastructure (M07-M09)"]
    L3 --> L4["Level 4: Advanced Core (M10-M12)"]
    L4 --> ENT["Enterprise Track: Electives (Tuần 34-36)"]
    L4 --> ROB["Robotics Track: M13 Robotics (Tuần 34-36)"]
    ENT --> CAP["Capstone Project (Tuần 37-40)"]
    ROB --> CAP
```

| Level | Tên cấp độ | Module | Năng lực đầu ra cốt lõi |
|---|---|---|---|
| **0** | Lab & Tooling | M00 | Dựng lab cô lập, nắm IP cơ bản để vận hành lab, thành thạo công cụ đo và bắt packet |
| **1** | Network Foundation | M01–M03 | Hiểu tầng vật lý, kiến trúc OSI/TCP-IP, Ethernet switching, VLAN, STP, multicast L2 |
| **2** | Network Engineering | M04–M06 | Thiết kế IPv4/IPv6, routing tĩnh/động, IP multicast, QoS end-to-end và WLAN/roaming |
| **3** | Network Infrastructure | M07–M09 | Xây dựng dịch vụ Linux, firewall/PKI/bảo mật phân vùng, Enterprise/WAN/Cloud VPC/DC |
| **4** | Advanced Engineering | M10–M13 | Observability & troubleshooting, mạng công nghiệp/PTP, automation và mạng cho robot tự hành |

### Lộ trình thời gian tham khảo (40 tuần)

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

### Mức năng lực mục tiêu theo module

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

---

# PHẦN II — LEVEL 0 & LEVEL 1: LAB SETUP VÀ NETWORK FOUNDATION

## M00. Lab Setup & Core Tooling

### Mục tiêu

Dựng môi trường lab chuẩn hóa, nắm khái niệm IP tối thiểu để vận hành thiết bị lab và sử dụng thành thạo công cụ quan sát, đo đạc, bắt packet trước khi học sâu về giao thức.

### 0.1. Môi trường lab và quản lý cấu hình

- Cài đặt máy host Linux (Ubuntu LTS) cùng hypervisor (KVM/Proxmox) hoặc Containerlab.
- Sử dụng Linux network namespace làm node siêu nhẹ cho các bài thực hành giao thức cơ bản.
- Tổ chức cấu trúc repo Git quản lý lab và quy chế hồ sơ 2 cấp độ theo Mục 4.3.
- Quy tắc an toàn lab: cô lập hoàn toàn mạng lab khỏi mạng sản xuất/công ty; chỉ mở đường ra Internet qua NAT/firewall kiểm soát được.

### 0.2. Starter IP Literacy (Kiến thức IP khởi động cho M00–M03)

> [!TIP]
> Ở `M00–M03`, học viên sử dụng các bảng IP mẫu được cấp sẵn để tập trung vào công cụ và cơ chế tầng 1–2. Lý thuyết hệ nhị phân, tính toán VLSM và quy hoạch địa chỉ chuyên sâu sẽ học trọn vẹn tại `M04`.

- Nhận diện địa chỉ IPv4 kèm độ dài tiền tố (ví dụ `192.168.10.10/24`) và IPv6 (ví dụ `fd00:10::10/64`).
- Quy tắc thực hành nhanh: hai thiết bị cùng prefix `/24` (IPv4) hoặc `/64` (IPv6) nói chuyện trực tiếp ở Layer 2; khác prefix phải đi qua **default gateway** (router).
- Địa chỉ loopback (`127.0.0.1`, `::1`) và link-local IPv6 (`fe80::/10` — tự sinh trên mọi interface, luôn cần chỉ định interface khi ping dạng `ping fe80::1%eth0`).

### 0.3. Công cụ quan sát và bắt gói tin

- Bộ công cụ `iproute2`: `ip link`, `ip addr`, `ip route`, `ip neigh`, `ip -s link` (đọc bộ đếm lỗi/drop).
- Kiểm tra socket: `ss -tuanp`.
- Kiểm tra tầng vật lý/driver: `ethtool`, `ethtool -S` (NIC counters), `ethtool -T` (kiểm tra năng lực timestamping).
- Wireshark: phân biệt capture filter (BPF) và display filter, coloring rules, Follow Stream, Statistics → Conversations / IO Graph, Expert Info.
- `tcpdump`: `-i`, `-nn`, `-e` (hiện Ethernet header & VLAN tag), `-w/-r`, ring buffer (`-C`, `-W`), lọc theo host/port/proto/VLAN.
- Vị trí đặt điểm bắt gói (vantage point): bắt trực tiếp trên endpoint (chú ý ảnh hưởng của NIC offloading như TSO/GRO làm frame nhìn lớn hơn MTU), qua SPAN/port mirror và qua network tap.

### 0.4. Công cụ đo kiểm chủ động

- `ping` (IPv4/IPv6) và kiểm tra MTU thực tế bằng cờ Don't Fragment (`ping -M do -s 1472`).
- `traceroute`, `tracepath`, `mtr`.
- `iperf3`: đo TCP và UDP (`-u`), chiều ngược (`-R`), đa luồng (`-P`), giới hạn băng thông (`-b`), lấy kết quả phía server (`--get-server-output`), xuất JSON (`-J`).
- `dig` / `drill` cơ bản để kiểm tra phân giải tên miền.
- Nguyên tắc ghi nhật ký đo: luôn ghi kèm thời điểm, sơ đồ kết nối, MTU, loại môi trường truyền và tải nền.

### Bài lab

1. Dựng 3 network namespace nối vào 1 Linux bridge; gán IPv4 `/24` và IPv6 ULA `/64` theo IP plan mẫu.
2. Kiểm tra bảng neighbor (`ip neigh`) trước và sau khi `ping`, đồng thời bắt gói bằng `tcpdump -nn -e` để quan sát địa chỉ MAC nguồn/đích.
3. Mở file `.pcap` trong Wireshark, thực hành lọc `icmp || icmpv6 || arp` và tắt/bật thử TSO/GRO (`ethtool -K`) để thấy sự khác biệt kích thước gói khi capture trên host.
4. Chạy `iperf3` chế độ TCP và UDP giữa hai namespace, xuất kết quả JSON (`-J`) và đọc thông số throughput, jitter, datagram loss.
5. Khởi tạo Git repo cho toàn khóa học; hoàn thiện **Module Portfolio Lab M00** đủ 8 thành phần chuẩn theo Mục 4.3.

### Tiêu chí hoàn thành

- Bắt được packet đúng vị trí, giải thích được vì sao thấy (hoặc không thấy) traffic tại điểm bắt đó.
- Phân biệt chính xác cú pháp và mục đích của capture filter (BPF) với display filter.
- Đo được throughput/RTT/loss bằng `iperf3` & `ping` và trình bày kèm điều kiện đo.
- Có Git repo tổ chức đúng chuẩn để sử dụng xuyên suốt các module tiếp theo.

---

## M01. Computer Networking Fundamentals

### Mục tiêu

Hiểu bản chất hệ thống truyền thông mạng, vai trò của từng thiết bị hạ tầng, đặc tính vật lý của cáp/quang/PoE và các đại lượng cốt lõi đánh giá chất lượng mạng.

### 1.1. Network concepts

- Computer network và communication system.
- Phân loại theo phạm vi: LAN, WLAN, WAN, MAN, PAN.
- Intranet, Extranet và Internet.
- Mô hình giao tiếp: Client-Server và Peer-to-Peer.
- Network node, host, endpoint.
- Hình thái kết nối (Topology): star, bus, ring, mesh, tree, hybrid; sự khác biệt giữa **physical topology** và **logical topology**.
- Kiểu truyền tin: unicast, broadcast, multicast, anycast.
- Giao tiếp hướng kết nối (connection-oriented) và không kết nối (connectionless).

### 1.2. Network devices

- NIC / Network Interface Card.
- Repeater, hub (lịch sử), bridge và Layer 2/Layer 3 switch.
- Router, default gateway, firewall.
- Wireless Access Point (AP) và Wireless LAN Controller (WLC).
- Modem, media converter.
- Load balancer / Reverse proxy ở góc độ hạ tầng.
- Network tap và packet broker.

### 1.3. Physical transmission

- Cáp đồng xoắn đôi (Twisted pair): UTP vs STP/FTP; chuẩn Cat5e, Cat6, Cat6A và giới hạn khoảng cách/tần số.
- Cáp quang (Fiber optic): Single-mode (OS2) và Multi-mode (OM3/OM4); suy hao và phản xạ.
- Hệ sinh thái module quang: SFP (1G), SFP+ (10G), SFP28 (25G), QSFP+/QSFP28 (40G/100G), DAC/AOC.
- Bước sóng (850 nm, 1310 nm, 1550 nm), đầu nối (LC, SC, MPO), phân biệt BiDi và sợi đôi.
- Nhiễu điện từ (EMI), nối đất (grounding), bọc chống nhiễu (shielding) và chuẩn đầu nối công nghiệp (M12).
- Cấp nguồn qua Ethernet: PoE (`802.3af`), PoE+ (`802.3at`), PoE++ (`802.3bt`) — thương lượng class (LLDP-MED / điện trở), tính tổng power budget của switch và sụt áp trên cáp dài.

### 1.4. Performance fundamentals

- Bandwidth (dung lượng danh nghĩa), Throughput (thông lượng thực) và Goodput (dữ liệu ứng dụng hữu ích).
- Thành phần của độ trễ (Latency): serialization, propagation, queuing và processing delay; Round-Trip Time (RTT).
- Jitter (biến thiên độ trễ) và tác động lên thoại/video/điều khiển thời gian thực.
- Packet loss và hệ quả khác nhau lên TCP và UDP.
- Availability, reliability, MTBF/MTTR.
- Full duplex vs Half duplex; hiện tượng late collision khi lệch duplex.
- Tỉ lệ oversubscription (uplink/access) và điểm nghẽn (bottleneck, congestion).

### Bài lab

1. Kết nối LAN vật lý (hoặc lab ảo hóa nối card thật) giữa hai máy qua switch; kiểm tra link speed, duplex và auto-negotiation bằng `ethtool`.
2. Dùng `ping` với các kích thước gói khác nhau để quan sát sự thay đổi RTT theo serialization delay.
3. Dùng `iperf3` đo TCP throughput tối đa, tính tỉ lệ goodput so với tốc độ link vật lý (trừ overhead Ethernet/IP/TCP).
4. Đo UDP jitter và loss ở các mức băng thông dưới ngưỡng và vượt ngưỡng link.
5. Bắt và đối chiếu cấu trúc Ethernet frame trên dây với kết quả đo khi chuyển một đầu sang kết nối Wi-Fi.

### Tiêu chí hoàn thành

- Phân biệt chính xác bandwidth, throughput, goodput, latency, jitter và packet loss bằng số liệu thực đo.
- Vẽ được sơ đồ vật lý tách biệt rõ với sơ đồ logic cho một mạng LAN nhỏ.
- Giải thích đúng ranh giới chức năng giữa switch, router, AP và firewall.
- Đọc hiểu datasheet cơ bản của cáp, module SFP và tính được ngân sách nguồn PoE cho một tủ rack nhỏ.

---

## M02. OSI & TCP/IP Protocol Architecture

### Mục tiêu

Làm chủ kiến trúc phân tầng, nắm vững quá trình đóng gói dữ liệu và đọc hiểu từng trường quan trọng trong header của các giao thức cốt lõi từ Layer 2 đến Layer 7.

### 2.1. OSI model

| Layer | Tên tầng | Trọng tâm chức năng |
|---|---|---|
| 7 | Application | Giao thức phục vụ trực tiếp tiến trình ứng dụng |
| 6 | Presentation | Định dạng, tuần tự hóa (serialization), nén, mã hóa |
| 5 | Session | Thiết lập, duy trì và đồng bộ phiên hội thoại |
| 4 | Transport | Phân đoạn, định danh tiến trình (port), kiểm soát luồng/tin cậy |
| 3 | Network | Định địa chỉ logic và tìm đường xuyên mạng (routing) |
| 2 | Data Link | Truyền frame trên cùng môi trường liên kết, MAC, VLAN, phát hiện lỗi FCS |
| 1 | Physical | Truyền chuỗi bit qua tín hiệu điện, quang hoặc sóng vô tuyến |

### 2.2. TCP/IP model và quá trình đóng gói

- Bốn tầng thực tế: Link, Internet, Transport, Application và ánh xạ sang mô hình tham chiếu OSI.
- Quá trình Encapsulation và Decapsulation khi gói tin đi qua host, switch và router (trường nào giữ nguyên, trường nào thay đổi ở mỗi hop).
- Đơn vị dữ liệu giao thức (PDU): Data/Message → Segment/Datagram → Packet → Frame.
- Vai trò của Header, Payload và Trailer (Ethernet FCS).

### 2.3. Ethernet và ARP

- Cấu trúc Ethernet II frame vs IEEE 802.3; Preamble, SFD, Destination/Source MAC, EtherType, Payload, FCS và Interframe Gap.
- Cấu trúc địa chỉ MAC 48-bit: OUI, bit I/G (Unicast vs Multicast) và bit U/L (Global vs Locally Administered).
- Phân biệt Unicast, Multicast và Broadcast MAC (`ff:ff:ff:ff:ff:ff`).
- Cơ chế ARP request/reply, thời gian sống của ARP cache, Gratuitous ARP (phát hiện trùng IP và cập nhật bảng MAC/ARP khi failover).
- Nhận diện dấu hiệu ARP spoofing/poisoning trên bản capture và hướng phòng vệ ở tầng switch.

### 2.4. Internet Protocol (IPv4 & IPv6)

- Cấu trúc IPv4 header (IHL, DSCP/ECN, Total Length, Identification/Flags/Fragment Offset, TTL, Protocol, Header Checksum, Source/Dest IP).
- Cấu trúc IPv6 header cố định 40 byte (Traffic Class, Flow Label, Payload Length, Next Header, Hop Limit) — vì sao IPv6 bỏ checksum ở tầng IP và không cho router phân mảnh giữa đường.
- ICMP (Echo, Destination Unreachable, Time Exceeded) và vai trò sống còn của **ICMPv6** (Packet Too Big, Neighbor Solicitation/Advertisement, Router Solicitation/Advertisement).
- Cơ chế phân mảnh IP (Fragmentation), Path MTU Discovery (PMTUD), mối liên hệ giữa **MTU (1500)**, **TCP MSS (1460 IPv4 / 1440 IPv6)** và Jumbo Frame (9000).

### 2.5. Transport layer (TCP, UDP & QUIC)

- Cấu trúc TCP header và UDP header; khái niệm 5-tuple, ephemeral port và trạng thái socket.
- Vòng đời kết nối TCP: Three-way handshake (`SYN`, `SYN-ACK`, `ACK`), truyền dữ liệu và đóng kết nối (`FIN` 4 bước vs `RST` tức thời; ý nghĩa trạng thái `TIME_WAIT`).
- Sequence number, Acknowledgment number, SACK (Selective ACK).
- Flow control (Receive Window & Window Scaling) vs Congestion control ở mức nguyên lý (CUBIC vs BBR).
- Cơ chế phát hiện mất gói: Retransmission Timeout (RTO) và Fast Retransmit khi gặp Duplicate ACK.
- Đặc tính của UDP: không bắt tay, không head-of-line blocking, phù hợp cho real-time media, DNS, telemetry, DDS.
- Tổng quan **QUIC (RFC 9000)** nền tảng của HTTP/3: chạy trên UDP/443, tích hợp sẵn TLS 1.3, đa luồng không nghẽn chéo (stream multiplexing without HOL blocking) và khả năng giữ kết nối khi đổi IP (connection migration).

### 2.6. Application protocols & TLS fundamentals

- DNS: phân cấp vùng, truy vấn đệ quy vs lặp, bản ghi cơ bản và cơ chế caching theo TTL.
- DHCP (quy trình DORA: Discover, Offer, Request, Acknowledge).
- Tiến hóa của HTTP/1.1 → HTTP/2 → HTTP/3 (QUIC) và HTTPS.
- SSH (xác thực khóa công khai, port forwarding).
- Kiến trúc tổng quan SMTP/IMAP, NTP, SNMP và MQTT (publish/subscribe).
- Nền tảng TLS 1.3 và chứng chỉ X.509: chuỗi tin cậy (Root CA → Intermediate CA → Leaf cert), SAN và bắt tay TLS.

### Bài lab

1. Bắt và giải phẫu toàn bộ quá trình ARP (IPv4) và ICMPv6 Neighbor Solicitation/Advertisement (IPv6) khi hai host lần đầu giao tiếp.
2. Phân tích một phiên TCP hoàn chỉnh trong Wireshark: handshake, trao đổi MSS/Window Scale, biến thiên Seq/Ack và quá trình đóng kết nối.
3. Thực hiện truy vấn DNS bằng `dig` (+trace), bắt gói để đối chiếu Transaction ID, cờ phản hồi và TTL.
4. Viết cặp TCP client/server và UDP client/server ngắn bằng Python; bắt gói trên loopback/veth để quan sát trực tiếp hành vi phân mảnh luồng byte của TCP so với ranh giới bản tin của UDP.
5. Dùng `ping -M do` và `traceroute`/`tracepath` để kiểm chứng cơ chế giảm TTL/Hop Limit và thông điệp ICMP Time Exceeded / Fragmentation Needed.
6. Bắt một phiên truy cập HTTPS (TLS 1.3) và một phiên HTTP/3 (QUIC qua UDP/443) bằng Wireshark để so sánh số vòng bắt tay (RTT) trước khi dữ liệu ứng dụng được truyền.

### Tiêu chí hoàn thành

- Trình bày chính xác quá trình biến đổi header qua từng tầng từ ứng dụng nguồn qua router đến ứng dụng đích.
- Đọc và giải thích được các trường cốt lõi của Ethernet, IPv4/IPv6, TCP và UDP trực tiếp trên Wireshark mà không cần đoán mò.
- Chẩn đoán được hiện tượng TCP retransmission, zero-window hoặc lỗi MTU/MSS từ file `.pcap`.
- Giải thích được vai trò của ARP/NDP, DNS và sự khác biệt kiến trúc giữa TCP, UDP truyền thống và QUIC.

---

## M03. Ethernet, Switching & VLAN

### Mục tiêu

Thiết kế, cấu hình và bảo vệ mạng LAN nhiều switch, phân tách miền quảng bá bằng VLAN, chống vòng lặp lớp 2 và kiểm soát hiệu quả lưu lượng multicast cùng mức ưu tiên QoS tại tầng truy cập.

### 3.1. Ethernet switching

- Tổng quan chuẩn họ IEEE 802.3.
- Cơ chế tự học địa chỉ MAC (Source MAC learning) và lão hóa bảng MAC/CAM (aging timer).
- Quy tắc chuyển mạch: Forwarding, Filtering, và Flooding (broadcast, multicast chưa lọc, và **unknown unicast flooding** khi bảng MAC đầy hoặc hết hạn).
- Phân biệt Collision Domain và Broadcast Domain.
- Phương thức chuyển mạch: Store-and-Forward vs Cut-Through.
- Auto-negotiation (FLP) và hậu quả kinh điển khi một đầu ép cứng full-duplex còn đầu kia để auto (duplex mismatch).

### 3.2. VLAN & Trunking

- Khái niệm Virtual LAN và lợi ích phân tách logic trên cùng hạ tầng vật lý.
- Phân biệt Access port (untagged) và Trunk port (tagged).
- Cấu trúc thẻ **IEEE 802.1Q** (4 byte: TPID `0x8100`, PCP 3-bit, DEI 1-bit, VID 12-bit) và việc tính lại FCS.
- Native VLAN và nguyên tắc bảo mật đối với Native VLAN trên đường trunk.
- Quy hoạch VLAN theo chức năng: Data, Voice VLAN, Management VLAN, IoT/OT, Guest.
- Nguyên lý Inter-VLAN routing: Router-on-a-Stick (sub-interface) vs Layer 3 Switch (SVI) — ở bài lab này sử dụng IP/Gateway mẫu cho sẵn.

### 3.3. Loop prevention và Link Aggregation

- Nguyên nhân gây Switching Loop và hiện tượng sập mạng nhanh do Broadcast Storm + MAC table instability (thrashing).
- Tiến hóa của Spanning Tree: STP gốc (`802.1D`), **RSTP** (gốc `802.1w`, đã gộp vào `802.1D-2004`) và **MSTP** (gốc `802.1s`, nay nằm trong `802.1Q`).
- Bầu chọn Root Bridge (Bridge Priority + MAC), tính Root Path Cost, xác định Port Roles (Root, Designated, Alternate, Backup) và Port States (Discarding, Learning, Forwarding).
- Các tính năng bảo vệ biên STP: Edge Port / PortFast, **BPDU Guard**, **Root Guard**, **Loop Guard**.
- Gộp băng thông và dự phòng liên kết: Link Aggregation và giao thức **LACP (IEEE 802.1AX)**; thuật toán băm phân tải (load-balancing hash theo L2/L3/L4).
- Kiến trúc Multi-Chassis Link Aggregation (MLAG / vPC) ở góc độ thiết kế loại bỏ cổng bị khóa bởi STP.

### 3.4. Discovery và bảo mật tầng truy cập (First-Hop Security)

- Giao thức khám phá láng giềng: **LLDP (IEEE 802.1AB)** và Cisco CDP (rủi ro lộ thông tin nếu bật ra cổng người dùng).
- Port Security (giới hạn số lượng MAC, xử lý vi phạm) và Storm Control.
- Chuỗi bảo vệ chống giả mạo IPv4: **DHCP Snooping** (tạo bảng binding) → **Dynamic ARP Inspection (DAI)** → **IP Source Guard**.
- Bảo vệ tầng truy cập IPv6: **RA Guard** (chống máy trạm phát Router Advertisement giả) và **DHCPv6 Guard**.

### 3.5. Multicast và QoS ở Layer 2

- Ánh xạ địa chỉ Multicast IP sang MAC: IPv4 `01:00:5e:xx:xx:xx` (chỉ lấy 23 bit cuối của IP 28-bit → hiện tượng trùng 32 nhóm IPv4 vào chung 1 địa chỉ MAC) và IPv6 `33:33:xx:xx:xx:xx`.
- Hành vi mặc định của switch: flood toàn bộ frame multicast ra mọi cổng cùng VLAN chẳng khác gì broadcast.
- **IGMP Snooping (RFC 4541)** và **MLD Snooping**: nghe lén bản tin Report/Leave để chỉ mở cổng có người nhận.
- Vai trò bắt buộc của **IGMP Querier** và cổng **mrouter**: vì sao trên một VLAN thuần Layer 2 (không có router multicast), IGMP snooping sẽ ngừng chuyển tiếp sau vài phút nếu không bật IGMP Snooping Querier trên switch.
- Tác hại nghiêm trọng khi để multicast flood tràn sang cổng nối Access Point Wi-Fi.
- QoS Layer 2: trường **802.1p / PCP** (3 bit = 8 mức ưu tiên `0..7`), khái niệm **Trust Boundary** tại cổng switch, số lượng hàng đợi phần cứng trên cổng egress và ánh xạ PCP → Queue.

### Bài lab

1. Thiết lập 3 VLAN trên switch managed (hoặc OVS/Linux bridge VLAN filtering + Containerlab), cấu hình access port và trunk port.
2. Bắt gói trên đường trunk bằng Wireshark (`vlan.id == ...`) để xác minh thẻ 802.1Q và trường PCP.
3. Dựng Inter-VLAN routing cơ bản (Router-on-a-Stick hoặc SVI) với IP plan mẫu để kiểm chứng kết nối liên VLAN.
4. Cắm vòng lặp vật lý/ảo giữa các switch trong lab cô lập; quan sát RSTP khóa cổng Alternate, thay đổi Root Bridge có chủ đích và đo thời gian hội tụ khi rút một cáp.
5. Cấu hình LACP (active-active) gộp 2 cổng trunk giữa hai switch và xác minh trạng thái neighbor qua LLDP.
6. Phát luồng UDP multicast bằng `iperf2` (`iperf -s -u -B 239.1.1.1` ở receiver, `iperf -c 239.1.1.1 -u -T 4 -b 5M` ở sender — lưu ý `iperf3` không hỗ trợ multicast); chứng minh hiện tượng flood trên cổng không đăng ký khi tắt IGMP snooping.
7. Bật IGMP snooping **kèm IGMP querier**, xác nhận lưu lượng multicast chỉ còn đi ra đúng cổng có receiver.
8. Gắn nhãn PCP trên Linux VLAN sub-interface (`ip link set ... type vlan egress-qos-map`) và xác nhận giá trị PCP trong frame bắt được.

### Tiêu chí hoàn thành

- Thiết kế được sơ đồ VLAN và trunking chuẩn tắc, không để hở lỗ hổng Native VLAN.
- Giải thích rành mạch cách RSTP bầu chọn Root Bridge, chống loop và vai trò của BPDU Guard / Root Guard.
- Đọc bảng MAC, bảng IGMP snooping và truy vết chính xác đường đi của một frame qua hệ thống nhiều switch.
- Giải thích và chứng minh được trên lab vì sao IGMP snooping bắt buộc phải có Querier trong VLAN.

---

# PHẦN III — LEVEL 2: NETWORK ENGINEERING

## M04. IP Addressing & Subnetting

### Mục tiêu

Nắm vững toán học nhị phân/thập lục phân của địa chỉ mạng và thiết kế quy hoạch địa chỉ Dual-Stack (IPv4 + IPv6) phân cấp, dễ gom tuyến (summarization), không xung đột và sẵn sàng mở rộng.

### 4.1. Number systems & Bitwise logic

- Hệ nhị phân (binary), thập phân (decimal), thập lục phân (hexadecimal) và chuyển đổi nhanh không phụ thuộc máy tính.
- Bit, nibble, byte/octet và ranh giới bit trong prefix mạng.
- Phép toán Bitwise AND/OR để xác định Network ID, Broadcast Address và kiểm tra hai IP có thuộc cùng subnet hay không.

### 4.2. IPv4 addressing

- Cấu trúc địa chỉ IPv4 32-bit, Subnet Mask và ký hiệu CIDR (`/0` đến `/32`).
- Network address, Directed broadcast address và dải host khả dụng.
- Các trường hợp đặc biệt: `/31` cho liên kết điểm-điểm (RFC 3021 — không tốn IP broadcast/network) và `/32` cho Loopback / Host route.
- Dải Private (RFC 1918), Shared Address Space CGNAT (`100.64.0.0/10` — RFC 6598, rất hay gặp trên mạng 4G/5G và ISP gia đình), Link-local/APIPA (`169.254.0.0/16`), Loopback (`127.0.0.0/8`) và dải Documentation (RFC 5737).

### 4.3. Subnetting & IP Planning

- Chia mạng con kích thước cố định (FLSM) và kích thước biến thiên (**VLSM**).
- Supernetting và **Route Summarization / Aggregation**: nguyên tắc cấp phát khối IP liên tục theo vị trí/vùng để bảng định tuyến gọn nhẹ.
- Phương pháp lập IP Plan thực tế: phân bổ không gian dự phòng (growth headroom), quy ước địa chỉ nhất quán cho gateway, switch/AP management, server, client, IoT/OT, P2P link và guest.

### 4.4. IPv6 Architecture

- Biểu diễn địa chỉ IPv6 128-bit và quy tắc rút gọn chuẩn (RFC 5952).
- Phân loại địa chỉ: Global Unicast (`2000::/3`), Unique Local — ULA (`fc00::/7`, thực tế dùng `fd00::/8` kèm Global ID ngẫu nhiên 40-bit), Link-Local (`fe80::/10`), Multicast (`ff00::/8`, đặc biệt solicited-node multicast) và Anycast.
- Quy hoạch prefix IPv6 chuẩn: vì sao subnet LAN tiêu chuẩn luôn là `/64`; phân bổ khối `/48` cho site và `/56` cho chi nhánh nhỏ.
- **Neighbor Discovery Protocol (NDP — RFC 4861)**: Router Solicitation (RS), Router Advertisement (RA — các cờ `A`, `M`, `O`), Neighbor Solicitation/Advertisement và Duplicate Address Detection (DAD).
- Cấp phát địa chỉ tự động: **SLAAC (RFC 4862)**, Privacy Extensions, Stable Privacy Addresses (RFC 7217) vs **Stateful/Stateless DHCPv6 (RFC 8415)** và RDNSS.
- Kiến trúc Dual-Stack, thuật toán Happy Eyeballs (RFC 8305) và tổng quan cơ chế chuyển đổi (NAT64/DNS64).

### 4.5. Network Address Translation (NAT)

- Phân loại: Static NAT (1:1), Dynamic NAT, **PAT / NAT Overload (NAPT)**.
- Phân biệt theo chiều tác động: Source NAT (SNAT/Masquerade) và Destination NAT (DNAT / Port Forwarding); Hairpin NAT.
- Bảng trạng thái dịch địa chỉ, timeout của phiên UDP vs TCP trên bộ NAT.
- Hạn chế kiến trúc của NAT: phá vỡ mô hình kết nối đầu-cuối (end-to-end), cản trở kết nối chủ động từ ngoài vào (đặc biệt dưới CGNAT hai lớp), rắc rối với giao thức nhúng IP vào payload hoặc multicast.

### Bài lab

1. Tính tay VLSM và route summary cho 5 bài toán chia mạng khác nhau, sau đó đối chiếu bằng công cụ CLI (`ipcalc` / Python `ipaddress`).
2. Thiết kế bảng quy hoạch IP Dual-Stack (IPv4 + IPv6 ULA/GUA) hoàn chỉnh cho doanh nghiệp 500 thiết bị gồm 6 vùng chức năng và 2 chi nhánh, đảm bảo mỗi chi nhánh gom được thành 1 prefix tổng hợp duy nhất.
3. Cấu hình cấp phát IPv4 theo từng VLAN bằng DHCP tích hợp sẵn trên router/firewall lab (triển khai DHCP server độc lập và DHCP Relay trên Linux sẽ học sâu ở `M07`).
4. Triển khai mạng Dual-Stack với IPv6 RA/SLAAC; bắt gói ICMPv6 để quan sát trọn vẹn quá trình DAD và nhận prefix từ bản tin RA.
5. Cấu hình SNAT (ra Internet giả lập) và DNAT (port forwarding vào web server nội bộ), kiểm tra bảng state/conntrack trên router/firewall.

### Tiêu chí hoàn thành

- Tính subnet, VLSM và gộp prefix (summarization) nhanh, không sai sót biên địa chỉ.
- Lập được tài liệu IP Plan chuyên nghiệp có cấu trúc phân cấp, quy ước đặt số rõ ràng và dư địa mở rộng tối thiểu 30–50%.
- Hiểu rõ sự khác nhau giữa IPv4 ARP/DHCP và IPv6 NDP/SLAAC/DHCPv6.
- Giải thích được cơ chế bảng trạng thái PAT/SNAT/DNAT và nhận diện được tình huống thiết bị nằm sau CGNAT.

---

## M05. Routing, Multicast & QoS

### Mục tiêu

Hiểu sâu cơ chế chuyển tiếp gói tin ở tầng 3, triển khai định tuyến tĩnh/động với khả năng hội tụ nhanh cho cả IPv4 và IPv6, định tuyến lưu lượng multicast xuyên subnet và thiết kế QoS kiểm soát độ trễ khi nghẽn mạng.

> [!IMPORTANT]
> Trong `v1.2`, module này được phân bổ **5 tuần trọn vẹn** (Tuần 9–13), trong đó **IP Multicast** (Tuần 12) và **QoS Engineering** (Tuần 13) mỗi mảng có 1 tuần độc lập để học viên đủ thời gian dựng lab và đo kiểm.

### 5.1. Routing fundamentals (Tuần 9)

- Tách biệt **Control Plane** (xây dựng RIB / Routing Table) và **Data Plane / Forwarding Plane** (tra cứu FIB + bảng adjacency để đóng gói lại frame L2 và giảm TTL/Hop Limit).
- Quy tắc bất biến khi tra cứu chuyển tiếp: **Longest Prefix Match (LPM)** luôn thắng Administrative Distance và Metric.
- Connected route, Static route, Default route (`0.0.0.0/0` và `::/0`), Floating static route và Null/Blackhole route (chống routing loop khi gom tuyến).
- Administrative Distance / Route Preference, Metric và tra cứu next-hop đệ quy (recursive lookup).
- Dự phòng gateway đầu tiên (FHRP): **VRRPv3 (RFC 9568 — hỗ trợ cả IPv4 và IPv6)**, khái niệm HSRP/GLBP, cơ chế preempt và theo dõi đường uplink (object/interface tracking).

### 5.2. Dynamic routing — IGP (Tuần 10)

- Phân loại giao thức định tuyến: Distance Vector (RIP — chỉ xét góc độ lịch sử) vs Link-State (**OSPF**, **IS-IS**) và tổng quan EIGRP.
- Kiến trúc **OSPFv2 (IPv4)** và **OSPFv3 (IPv6)**: LSDB, thuật toán Dijkstra (SPF), Router ID và phân cấp vùng (Area 0 backbone, multi-area).
- Máy trạng thái láng giềng OSPF (`Down` → `Init` → `2-Way` → `ExStart` → `Exchange` → `Loading` → `Full`) và các điều kiện bắt buộc để lên adjacency (timers, MTU, area, network type, authentication).
- Vai trò của DR/BDR trên mạng broadcast vs cấu hình `point-to-point` trên liên kết nối trực tiếp giữa hai router để tăng tốc hội tụ.
- Cách tính OSPF Cost (reference bandwidth cần chỉnh lại cho link 10G/100G), Passive Interface và rủi ro loop/suboptimal routing khi thực hiện Route Redistribution.
- **BFD (Bidirectional Forwarding Detection — RFC 5880)**: rút ngắn thời gian phát hiện đứt đường logic từ hàng chục giây xuống dưới 300 ms cho OSPF/BGP/Static/VRRP.

### 5.3. BGP, ECMP & Tunneling (Tuần 11)

**[Core]** — Kiến trúc nền tảng và 1 bài lab eBGP thực hành:

- Khái niệm Autonomous System (ASN 2-byte/4-byte), sự khác biệt giữa IGP và EGP.
- Phân biệt eBGP và iBGP; thiết lập phiên BGP peering qua TCP/179, quảng bá prefix và kiến trúc định tuyến của Internet.
- Cân bằng tải đa đường chi phí bằng nhau (**ECMP**), Policy-Based Routing (PBR) và nguyên lý đóng gói đường hầm (GRE tunnel, IPsec tunnel overview cùng tác động giảm MTU).

**[Elective]** — Chuyên sâu cho WAN & Data Center:

- Quy trình chọn đường đầy đủ của BGP (Weight/Local_Pref, AS_PATH, MED, eBGP > iBGP, IGP cost…).
- Kiểm soát chính sách định tuyến bằng Prefix-List, AS-Path Filter, Community và Route-Map.
- Bảo mật định tuyến Internet: chống rò rỉ tuyến (route leak), prefix filtering và xác thực nguồn gốc bằng **RPKI**.
- Thiết kế eBGP làm underlay cho Data Center Spine-Leaf (liên kết sang `M09.3`).

### 5.4. IP Multicast Routing (Tuần 12)

- Quy hoạch không gian địa chỉ Multicast: IPv4 `224.0.0.0/4` (link-local `224.0.0.0/24` không được router chuyển tiếp, administratively scoped `239.0.0.0/8`); IPv6 `ff00::/8` và ý nghĩa của trường Scope.
- Vai trò của TTL / Hop Limit trong việc khoanh vùng bán kính lan truyền gói multicast.
- Giao thức đăng ký nhóm tại mạng con: **IGMPv2 (RFC 2236)**, **IGMPv3 (RFC 3376)** và **MLDv2 (RFC 3810)**.
- Hai mô hình dịch vụ: **Any-Source Multicast (ASM)** và **Source-Specific Multicast (SSM — RFC 4607, đơn giản hơn vì không cần RP)**.
- Định tuyến multicast với **PIM-SM (RFC 7761)**: vai trò Rendezvous Point (RP), cây chia sẻ `(*,G)` (RPT) và quá trình chuyển sang cây đường đi ngắn nhất `(S,G)` (SPT switchover).
- Cơ chế chống lặp sống còn **RPF (Reverse Path Forwarding) Check**: router tra bảng unicast về nguồn phát `S`; vì sao định tuyến bất đối xứng (asymmetric routing) làm gói multicast bị drop âm thầm.
- Rào cản thực tế: vì sao multicast mặc định không đi qua được NAT, stateful firewall chưa mở rule, Wi-Fi công cộng hoặc hầu hết VPN L3; các giải pháp kiến trúc thay thế (chuyển sang unicast, GRE/VXLAN bọc dưới IPsec/WireGuard, multicast proxy/relay, hoặc dùng Discovery Server / Zenoh Router).
- Liên hệ ứng dụng thực tế: mDNS (`224.0.0.251` — link-local), SSDP, IPTV/camera streaming và ROS 2 DDS RTPS discovery (`239.255.0.1`).

### 5.5. QoS Engineering (Tuần 13)

- Định luật cốt lõi: *QoS không sinh thêm băng thông; QoS chỉ quản trị độ trễ, jitter và quyết định gói nào được đi trước hoặc bị hủy khi xảy ra nghẽn.*
- Mô hình IntServ vs **DiffServ**; cấu trúc trường **DSCP 6-bit (RFC 2474)** và ECN 2-bit trong IPv4 ToS / IPv6 Traffic Class.
- Các Per-Hop Behaviors (PHB) chuẩn: **EF (RFC 3246)** cho luồng thời gian thực độ trễ cực thấp, **AFxy (RFC 2597)** với phân mức ưu tiên hủy gói, Class Selector (CS) và Best Effort (DF/CS0); tham chiếu khung phân lớp dịch vụ **RFC 4594**.
- Phân loại (Classification), Đánh dấu (Marking), **Trust Boundary** và Re-marking tại biên mạng.
- Cơ chế lập lịch hàng đợi (Queuing/Scheduling): FIFO, Weighted Fair Queuing (WFQ/DRR), **Low-Latency / Strict Priority Queue (LLQ)** và nguy cơ bỏ đói băng thông (starvation) nếu không giới hạn trần cho hàng đợi ưu tiên.
- Thuật toán Token Bucket: phân biệt rõ **Policing** (cắt/hủy hoặc hạ bậc ngay gói vượt ngưỡng → gây burst drop) và **Shaping** (đệm vào hàng đợi làm mượt tốc độ phát ra → tăng nhẹ trễ nhưng hạn chế mất gói).
- Tránh tắc nghẽn và chống **Bufferbloat**: Tail drop, RED/WRED, ECN và các bộ quản lý hàng đợi chủ động hiện đại (**AQM**: CoDel, **`fq_codel` — RFC 8290**, **`CAKE`**).
- Tính toàn vẹn QoS đầu-cuối (End-to-End): bảo toàn hoặc sao chép nhãn DSCP ra header ngoài của đường hầm VPN (ToS copying) và ánh xạ DSCP ↔ 802.1p PCP ↔ Wi-Fi WMM.

### Bài lab

1. Cấu hình định tuyến tĩnh Dual-Stack (IPv4 + IPv6) và dự phòng gateway bằng VRRPv3 trên lab 3 router (FRRouting trên Containerlab).
2. Triển khai OSPFv2 và OSPFv3 (single-area rồi mở rộng sang multi-area); chuyển link nối router sang `point-to-point` để loại bỏ bầu chọn DR/BDR không cần thiết.
3. Đo thời gian gián đoạn lưu lượng UDP 100 pkt/s khi đánh sập một đường truyền OSPF: so sánh trước và sau khi bật **BFD**.
4. Dựng phiên eBGP Dual-Stack giữa hai AS độc lập, quảng bá prefix tổng hợp; **[Elective]** viết route-map và prefix-list lọc tuyến đầu vào/đầu ra.
5. Cấu hình **PIM-SM** trên FRRouting (`pimd`) xuyên qua 2 router; phát luồng UDP multicast từ Subnet A sang Subnet B và kiểm tra bảng `(S,G)` / `(*,G)` cùng trạng thái RPF.
6. Cố tình tạo tuyến unicast bất đối xứng để làm hỏng RPF check; chẩn đoán lỗi bằng bộ đếm RPF failure và sửa lại kiến trúc định tuyến.
7. Đánh dấu DSCP (`EF` cho luồng điều khiển UDP gói nhỏ, `AF21` cho telemetry, `CS0` cho tải nền) bằng `nftables` và xác minh trong Wireshark.
8. Bóp băng thông liên kết xuống `10 Mbit/s` bằng `tc`, bơm tải nghẽn TCP đa luồng đồng thời với luồng điều khiển UDP: đo và lập biểu đồ so sánh RTT/jitter/loss giữa `pfifo`, hàng đợi phân lớp ưu tiên (`htb` + prio) và **`fq_codel` / `cake`**.

### Tiêu chí hoàn thành

- Đọc bảng định tuyến, giải thích chính xác đường đi theo LPM và chẩn đoán nhanh lỗi thiếu tuyến chiều về (return route).
- Triển khai thành thạo OSPFv2/OSPFv3 kèm BFD và giải thích được vai trò của VRRP cùng eBGP.
- Chứng minh bằng thực nghiệm cơ chế RPF trong PIM-SM và giải thích vì sao multicast cần giải pháp riêng khi qua NAT/VPN.
- Thiết kế được ma trận QoS (Traffic Class → DSCP → Queue/Policer) và chứng minh bằng số đo thực tế việc triệt tiêu bufferbloat cho luồng nhạy trễ dưới tải nghẽn 100%.

---

## M06. Wireless Networking (Wi-Fi)

### Mục tiêu

Hiểu bản chất môi trường vô tuyến dùng chung (shared half-duplex medium), thiết kế WLAN đảm bảo vùng phủ, dung lượng airtime, chuyển vùng mượt (fast roaming), bảo mật và kiểm soát QoS/multicast cho thiết bị di động.

### 6.1. RF fundamentals

- Tần số, bước sóng và đặc tính suy hao không gian tự do (FSPL) giữa các băng tần **2.4 GHz, 5 GHz và 6 GHz** (khả năng xuyên vật cản, vùng phủ, số kênh không chồng lấn và kênh DFS).
- Độ rộng kênh (`20 / 40 / 80 / 160 / 320 MHz`): đánh đổi giữa tốc độ đỉnh một client với nhiễu nền tăng thêm (+3 dB noise floor mỗi lần nhân đôi độ rộng kênh) và sự khan hiếm kênh tái sử dụng.
- Các đại lượng đo lường: **RSSI**, **Noise Floor**, **SNR**, toán học tương đối của **dBm, dBi, dB** (quy tắc 3 dB và 10 dB), công suất phát xạ đẳng hướng tương đương (**EIRP**) và giới hạn pháp quy từng quốc gia.
- Đặc tính ăng-ten: Omnidirectional vs Directional (Patch/Sector/Yagi), phân cực (Polarization), góc mở búp sóng, Multipath, Fading và vùng Fresnel cho cầu nối điểm-điểm ngoài trời.
- Phân biệt Co-Channel Interference / Contention (CCI — xếp hàng chờ CSMA/CA) và Adjacent-Channel Interference (ACI — đè nhiễu vật lý làm hỏng frame, cực kỳ tai hại).
- Tính toán Link Budget hai chiều (chú ý bất đối xứng công suất: AP phát rất khỏe nhưng card Wi-Fi trên điện thoại/robot công suất nhỏ không đáp trả lại được).

### 6.2. Chuẩn IEEE 802.11 và cơ chế MAC/PHY

- Tiến hóa các thế hệ: `802.11a/b/g/n` (Wi-Fi 4), `802.11ac` (Wi-Fi 5), `802.11ax` (Wi-Fi 6 / 6E), `802.11be` (Wi-Fi 7 — MLO).
- Cơ chế truy nhập **CSMA/CA** (NAV, DIFS/SIFS, Contention Window, bắt buộc có `802.11 ACK` cho mọi frame unicast và cơ chế retry ở tốc độ MCS thấp hơn).
- Điều chế OFDM vs OFDMA (Resource Units), MIMO, MU-MIMO, Transmit Beamforming và Spatial Streams; đọc bảng MCS Index.
- Cấu trúc dịch vụ: BSSID, BSS, ESS, SSID; trình tự kết nối (Beacon / Probe Request-Response → Open System Auth → Association → 4-Way Handshake / 802.1X).
- Khái niệm cốt lõi **Airtime Utilization**: vì sao một thiết bị ở xa dùng tốc độ thấp (1–6 Mbps) làm kéo tụt thông lượng của toàn bộ AP; bài toán Hidden Node và Exposed Node.

### 6.3. Kiến trúc và quy hoạch WLAN

- Mô hình vận hành: Standalone AP, Controller-based (WLC / CAPWAP local vs central switching), Cloud-managed AP.
- Wireless Point-to-Point / Point-to-Multipoint bridge và lý do hạn chế dùng Multi-hop Wireless Mesh cho tải thời gian thực (mỗi hop không dây cùng radio làm giảm mạnh airtime và tăng jitter).
- Thiết kế WLAN ngoài trời (Outdoor): chống sét lan truyền, cấp nguồn PoE/quang, định hướng ăng-ten và chồng phủ biên (cell overlap 15–20% ở ngưỡng `-67 dBm` cho roaming).
- Quy hoạch kênh (Channel planning: chỉ dùng `1, 6, 11` độ rộng `20 MHz` ở 2.4 GHz; ưu tiên `20/40 MHz` ở 5 GHz cho môi trường mật độ cao/robot), quy hoạch công suất phát và khảo sát hiện trường (Active/Passive Site Survey & Heatmap).

### 6.4. Roaming Engineering

- Quy tắc vàng của 802.11: **Quyết định thời điểm và đích roaming luôn thuộc về Client (driver + `wpa_supplicant`), không phải AP.**
- Bộ ba chuẩn hỗ trợ chuyển vùng (nay đã hợp nhất vào chuẩn IEEE 802.11):
  - **802.11k (Radio Resource Measurement):** AP cấp danh sách Neighbor Report giúp client chỉ quét vài kênh lân cận thay vì quét mù toàn bộ phổ tần (giảm thời gian off-channel scan từ hàng trăm ms xuống vài chục ms).
  - **802.11v (Wireless Network Management — BSS Transition Management):** AP gợi ý client chuyển sang BSSID tốt hơn khi tín hiệu yếu hoặc quá tải.
  - **802.11r (Fast BSS Transition — FT):** rút ngắn bắt tay khóa bảo mật khi đổi AP trong cùng Mobility Domain (cực kỳ quan trọng khi dùng WPA2/WPA3-Enterprise 802.1X).
- Hiện tượng **Sticky Client**: nguyên nhân (AP phát quá mạnh, ngưỡng roam của driver quá thấp) và cách tinh chỉnh (hạ TX power của AP, tắt các basic data rate thấp như 1/2/5.5/6/9 Mbps, cấu hình ngưỡng `wpa_supplicant` / BTM).
- Sự khác biệt giữa Layer 2 Roaming (giữ nguyên VLAN/subnet) và Layer 3 Roaming (đổi subnet, cần tunneling hoặc overlay để không rớt phiên).
- Lưu ý tương thích: một số card IoT/embedded cũ bị lỗi không kết nối được khi bật `802.11r` hoặc WPA3 transition mode — luôn phải kiểm thử theo thiết bị thực.

### 6.5. WLAN Security

- Rủi ro trên mạng Open và cơ chế OWE (Opportunistic Wireless Encryption).
- WPA2-Personal (PSK / AES-CCMP) vs **WPA3-Personal (SAE — chống brute-force offline)**.
- **WPA2/WPA3-Enterprise**: kiến trúc IEEE 802.1X (Supplicant — Authenticator — RADIUS Server) và so sánh phương thức EAP (EAP-TLS dùng chứng chỉ hai chiều vs PEAP-MSCHAPv2).
- **Management Frame Protection (802.11w / PMF)**: bắt buộc ở WPA3 để chống tấn công giả mạo gói Deauthentication/Disassociation.
- Cô lập mạng khách (Client Isolation / L2 firewall trên AP) và nhận diện Rogue AP / Evil Twin.

### 6.6. QoS (WMM) và Multicast trên Wi-Fi

- **WMM / EDCA**: 4 nhóm truy nhập ưu tiên trên không trung (`AC_VO` Voice, `AC_VI` Video, `AC_BE` Best Effort, `AC_BK` Background) được phân biệt bằng thời gian chờ `AIFSN`, cửa sổ tranh chấp `CWmin/CWmax` và `TXOP`.
- Ánh xạ chuẩn giữa **DSCP ↔ 802.11 User Priority (UP) ↔ WMM AC theo RFC 8325** (và sự lệch chuẩn mặc định giữa các hãng AP/hệ điều hành cần kiểm tra lại).
- Bất đối xứng QoS không dây: AP kiểm soát được hàng đợi chiều xuống (Downlink), nhưng chiều lên (Uplink) hoàn toàn phụ thuộc vào việc ứng dụng/OS trên client có đánh dấu DSCP/SO_PRIORITY đúng hay không.
- Airtime Fairness.
- **Tử huyệt của Multicast/Broadcast trên 802.11:** được AP phát ở tốc độ **Basic/Lowest Mandatory Rate**, **không có cơ chế 802.11 ACK và không retransmit** → vừa chiếm dụng airtime khổng lồ, vừa có tỉ lệ rớt gói cao gấp nhiều lần unicast, đồng thời chịu thêm độ trễ xếp hàng theo chu kỳ **DTIM** nếu có client bật Power Save.
- Giải pháp kỹ thuật trên AP: **Multicast-to-Unicast conversion (DMS/IGMP snooping trên bridge AP)**, Proxy ARP (AP trả lời ARP thay client không cần phát ra sóng), lọc mDNS/SSDP thừa và tắt Power Save trên card Wi-Fi của robot (`iw dev <if> set power_save off`).

### 6.7. Công cụ đo kiểm Wi-Fi chuyên sâu

- Card Wi-Fi USB trên Linux có chipset hỗ trợ **Monitor Mode** để bắt nguyên vẹn 802.11 Management/Control frame cùng **Radiotap Header** (đọc RSSI, data rate/MCS, kênh, cờ Retry và trường QoS Control TID/UP).
- Nhóm lệnh Linux wireless: `iw dev`, `iw dev <if> link`, `iw dev <if> station dump`, `iw dev <if> survey dump` (đọc channel busy time / noise) và **`iw event -t`** (ghi dấu thời gian chính xác từng sự kiện scan/auth/assoc/disconnect).
- Điều khiển và chẩn đoán roaming bằng `wpa_cli` (`status`, `scan_results`, `roam <bssid>`) và log chi tiết của `wpa_supplicant`.
- **Phương pháp chuẩn đo thời gian gián đoạn Roaming:** phát luồng UDP liên tục gắn số thứ tự (sequence number) và timestamp ở tần số `100–500 packet/s` (chu kỳ 2–10 ms); khoảng hở thời gian lớn nhất (max inter-arrival gap) cộng số gói mất liên tiếp tại thời điểm đổi BSSID chính là thời gian đứt kết nối thực tế (chính xác hơn rất nhiều so với `ping` chu kỳ 1 giây).

### Bài lab

1. Khảo sát phổ kênh tại khu vực lab, đo RSSI, Noise, SNR và Channel Utilization (`iw survey dump`), lập sơ đồ vùng phủ.
2. So sánh thực nghiệm throughput, RTT và tỉ lệ retry giữa băng tần 2.4 GHz và 5 GHz ở gần AP và qua một vách tường.
3. Dùng adapter ở chế độ **Monitor Mode** bắt trọn quá trình Probe → Auth → Assoc → 4-Way Handshake trong Wireshark; lọc riêng các frame có cờ `wlan.fc.retry == 1` để tính tỉ lệ phát lại.
4. Dựng 2 AP cùng SSID khác kênh; viết script UDP sequence-number (100–200 pkt/s) đo thời gian gián đoạn roaming và đối chiếu mốc thời gian với `iw event -t`, so sánh trước và sau khi bật **802.11k/v/r** cũng như khi tắt Power Save.
5. Phát cùng một luồng multicast UDP 5 Mbps qua cáp Ethernet và qua Wi-Fi: đo tỉ lệ mất gói và airtime bị chiếm; sau đó bật **Multicast-to-Unicast** trên AP và đo lại sự cải thiện.
6. Đánh dấu DSCP `EF` cho luồng UDP điều khiển ở cả chiều xuống lẫn chiều lên; dùng capture Monitor Mode kiểm tra trường `QoS Control (UP = 6, AC_VO)` và đo độ trễ p99 của luồng `EF` khi một máy khác đang kéo tải TCP tối đa trên cùng AP.
7. Kiểm tra ảnh hưởng của channel overlap và độ rộng kênh (`20/40/80 MHz`): đo throughput, tỉ lệ retry và channel busy time ở từng cấu hình.

### Tiêu chí hoàn thành

- Thiết kế được quy hoạch kênh, độ rộng kênh và mức công suất hợp lý cho hệ thống nhiều AP.
- Chẩn đoán phân biệt được 3 căn bệnh khác nhau của Wi-Fi: *thiếu vùng phủ (RSSI/SNR thấp)*, *nhiễu ACI/non-Wi-Fi* và *nghẽn airtime (CCI/multicast/client tốc độ thấp)*.
- Đo chính xác thời gian gián đoạn roaming tới độ phân giải mili-giây bằng phương pháp UDP sequence-number và đọc được log `wpa_supplicant`/`iw event`.
- Giải thích và xử lý được bài toán suy giảm hiệu năng multicast trên 802.11 cũng như kiểm chứng ánh xạ WMM theo RFC 8325.

---

# PHẦN IV — LEVEL 3: NETWORK INFRASTRUCTURE

## M07. Network Services & Linux Networking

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

---

## M08. Network Security, PKI & Firewall

### Mục tiêu

Thiết kế hạ tầng mạng phòng thủ chiều sâu theo nguyên tắc phân vùng (segmentation), đặc quyền tối thiểu (least privilege), quản trị chứng chỉ số nội bộ (Internal PKI/mTLS) và kiểm soát truy cập chặt chẽ ở mọi mặt phẳng.

### 8.1. Security fundamentals

- Bộ ba CIA Triad (Confidentiality, Integrity, Availability — và sự đảo chiều ưu tiên Availability/Safety trong mạng OT/Robotics).
- Phân biệt Threat, Vulnerability, Risk và giảm thiểu bề mặt tấn công (Attack Surface Reduction).
- Nguyên tắc **Defense in Depth**, **Least Privilege** và khung **AAA** (Authentication, Authorization, Accounting).
- Tách biệt và bảo vệ 3 mặt phẳng của thiết bị mạng: **Management Plane**, **Control Plane** (CoPP) và **Data Plane**.

### 8.2. Firewall Engineering

- Phân biệt Stateless ACL, Stateful Inspection Firewall (dựa trên bảng trạng thái kết nối) và Application-Aware / Next-Gen Firewall.
- Kiến trúc bảo mật dựa trên vùng (**Zone-Based Firewall**), nguyên tắc **Default Deny** cho cả chiều vào (Ingress) và kiểm soát chiều ra (**Egress Filtering** — ngăn mã độc C2 hoặc rò rỉ dữ liệu).
- Thứ tự xử lý giữa NAT (DNAT/SNAT) và Firewall Policy để không viết sai địa chỉ nguồn/đích trong rule.
- Đặc thù **Firewall cho IPv6**: tuyệt đối không chặn mù toàn bộ `ICMPv6` — phải tuân thủ **RFC 4890** (cho phép Packet Too Big để PMTUD hoạt động, cùng Neighbor/Router Discovery trên link nội bộ); hiểu rõ rằng *"bỏ NAT trong IPv6 không làm giảm bảo mật, chính Stateful Firewall mới là thứ chặn kết nối chủ động từ Internet vào"*.
- Lưu ý đối với giao thức hiện đại trên tường lửa: kiểm soát **QUIC (UDP/443)**, DNS-over-HTTPS (DoH/DoT) và tinh chỉnh UDP state timeout.
- Thiết kế Firewall High Availability (Active/Standby với đồng bộ bảng trạng thái `pfsync`/conntrackd + CARP/VRRP), quy chuẩn ghi log và rà soát rule định kỳ (rule auditing).

### 8.3. Internal PKI, mTLS & Hệ thống bảo mật mạng

- **Thực hành PKI & X.509 nội bộ:** kiến trúc Offline Root CA + Online Intermediate Issuing CA; CSR, SAN (DNS & IP), thời hạn chứng chỉ ngắn, thu hồi chứng chỉ (CRL/OCSP) và tự động hóa gia hạn bằng giao thức **ACME nội bộ** (ví dụ `step-ca`).
- **Mutual TLS (mTLS):** xác thực hai chiều bằng chứng chỉ cho giao tiếp máy-với-máy (API, MQTT broker, Zenoh router, telemetry agent).
- Kiểm soát truy cập mạng (**NAC**): triển khai **IEEE 802.1X** (trên cả cổng switch có dây và Wi-Fi WPA3-Enterprise) kết nối **FreeRADIUS** với EAP-TLS và phân VLAN động (Dynamic VLAN Assignment).
- Tổng quan IDS/IPS (Suricata/Zeek), NDR, WAF, bảo mật DNS (DNSSEC, RPZ/DNS sinkhole) và nguyên lý giảm thiểu DDoS.

### 8.4. Kiến trúc phân vùng & Truy cập từ xa

- Thiết kế phân vùng kinh điển và hiện đại: Internal Users, Servers, **DMZ** (dịch vụ phơi ra ngoài), Guest, IoT/Cameras và **Out-of-Band / Dedicated Management Zone**.
- Tư duy **Zero Trust Network Architecture (ZTNA)** và Micro-segmentation: không mặc nhiên tin cậy một thiết bị chỉ vì nó đã nằm trong mạng LAN hoặc đã nối vào VPN.
- Kiến trúc Remote Access chuẩn: xác thực đa nhân tố (MFA) hoặc chứng chỉ thiết bị, cấp quyền truy cập theo vai trò (RBAC) tới đúng subnet/port cần thiết thay vì mở toang toàn bộ LAN cho mọi tài khoản VPN.
- Bastion / Jump Host, SSH Certificate / Ed25519 key, vô hiệu hóa mật khẩu/Telnet/HTTP quản trị, lưu trữ log bất biến và sao lưu cấu hình mã hóa.

### Bài lab

1. Triển khai cặp tường lửa **OPNsense** (hoặc pfSense) chia mạng thành 6 vùng: `WAN`, `LAN`, `Servers`, `DMZ`, `Guest` và `Management` theo mô hình Default-Deny (Dual-Stack IPv4 + IPv6 tuân thủ RFC 4890).
2. Xây dựng **Zone/Flow Rule Matrix** đầy đủ (Nguồn, Đích, Giao thức/Port, Lý do nghiệp vụ, Mức ghi log) trước khi nhập cấu hình lên firewall.
3. Dựng một **Internal CA** (bằng `step-ca` hoặc OpenSSL 2 tầng Root + Intermediate); cấp chứng chỉ X.509 có SAN chuẩn cho giao diện quản trị HTTPS của firewall/server và cấu hình một dịch vụ nội bộ (Nginx hoặc Mosquitto MQTT) bắt buộc xác thực **mTLS**.
4. Triển khai Remote Access VPN (WireGuard hoặc OpenVPN/IKEv2) với chính sách phân tách: nhóm *Operator* chỉ vào được cổng ứng dụng ở `Servers`, nhóm *NetAdmin* mới vào được vùng `Management`.
5. Quét kiểm chứng bề mặt dịch vụ giữa các vùng bằng `nmap` (chỉ thực hiện trong lab cô lập) và đối chiếu trực tiếp với firewall log để chứng minh không có cổng mở ngoài ma trận thiết kế.
6. Thực hành gỡ rối: nhận một cấu hình firewall bị gài lỗi thứ tự rule / sai chiều NAT / chặn nhầm ICMPv6 Packet Too Big và xác định nguyên nhân gốc.

### Tiêu chí hoàn thành

- Thiết kế được kiến trúc phân vùng rõ ràng kèm tài liệu Firewall Rule Matrix có lý giải kỹ thuật cho từng dòng mở cổng.
- Cấu hình đúng tường lửa Dual-Stack (không làm gãy IPv6 NDP/PMTUD) và hiểu tường tận mối quan hệ giữa Stateful Conntrack và NAT.
- Tự dựng được Internal CA, phát hành và kiểm chứng kết nối TLS/mTLS không còn cảnh báo chứng chỉ tự ký tùy tiện.
- Chứng minh bằng kết quả quét kiểm thử và log rằng mặt phẳng quản trị hoàn toàn được cô lập khỏi Internet cũng như mạng người dùng thông thường.

---

## M09. Enterprise, WAN, Cloud & Data Center

### Mục tiêu

Thiết kế hạ tầng mạng quy mô lớn có kiến trúc phân tầng, kết nối đa chi nhánh (WAN/SD-WAN), tích hợp liền mạch với mạng đám mây (Cloud & Hybrid VPC) và làm chủ nền tảng mạng trung tâm dữ liệu cùng môi trường container/ảo hóa.

### 9.1. Enterprise Campus Architecture

- Mô hình phân cấp 3 tầng (**Access — Distribution — Core**) vs **Collapsed Core** cho doanh nghiệp vừa.
- Thiết kế dự phòng không điểm lỗi đơn (No Single Point of Failure): redundant links, FHRP/MLAG, nguồn kép và định tuyến hội tụ nhanh (Routed Access vs L2 Distribution).
- Tích hợp Enterprise WLAN, mạng Out-of-Band Management (console server, quản trị tách rời data plane) và lập kế hoạch dung lượng (Capacity Planning & Oversubscription ratio).

### 9.2. WAN & SD-WAN Architecture

- So sánh các phương thức kết nối diện rộng: Leased Line/Metro Ethernet, MPLS L3VPN, Internet IPsec/WireGuard VPN và Cellular 4G/5G backup.
- Thiết kế **Multi-WAN** tại biên doanh nghiệp: Active/Backup failover vs Active/Active load sharing, giám sát sức khỏe đường truyền (SLA probing theo latency/jitter/packet loss chứ không chỉ theo trạng thái cổng vật lý).
- Kiến trúc **SD-WAN**: tách control/orchestration khỏi thiết bị biên, tự động dựng overlay tunnels và chọn đường theo ứng dụng (Application-aware routing) + WAN QoS tại điểm nghẽn uplink.
- Tiếp nhận đường truyền từ nhà mạng (Provider Handoff, BGP peering vs Static + IP SLA/BFD) và giám sát cam kết SLA.

### 9.3. Data Center Networking

> [!NOTE]
> **[Core]:** Kiến trúc Spine-Leaf, luồng lưu lượng East-West vs North-South, ECMP và lý do chuyển dịch từ mạng L2 STP truyền thống sang L3 Clos Fabric. **[Elective]:** Cấu hình sâu BGP Underlay + VXLAN/EVPN Overlay.

- Sự thay đổi mẫu hình lưu lượng trong DC hiện đại: **East-West traffic** (giữa các server/microservice) chiếm đa số so với **North-South traffic**.
- Kiến trúc **Spine-Leaf (Clos Topology)**: độ trễ đồng đều và dự đoán được (luôn qua đúng 1 Spine giữa 2 Leaf bất kỳ), mở rộng ngang dễ dàng bằng **ECMP** mà không bị STP khóa mất nửa băng thông.
- Khái niệm Underlay Network (IP/BGP L3 routing) và Overlay Network (**VXLAN** đóng gói frame L2 trong UDP/4789 kèm **BGP EVPN** làm control plane phân phối MAC/IP thay cho flood-and-learn).
- Tích hợp Load Balancer (L4 Anycast/ECMP vs L7 Reverse Proxy) và dự phòng máy chủ đa cổng (multi-homing tới cặp Leaf).

### 9.4. Virtual & Container Networking

> [!NOTE]
> **[Core]:** Hypervisor vSwitch, Linux Bridge, Open vSwitch và Docker Networking. **[Elective]:** Kiến trúc mạng Kubernetes, CNI và NetworkPolicy.

- Mạng trong tầng ảo hóa máy chủ: Hypervisor vSwitch (Proxmox Linux Bridge/OVS, khái niệm VMware vSwitch/port group), trunking VLAN trực tiếp vào hypervisor và SR-IOV ở góc độ hiệu năng.
- **Open vSwitch (OVS)** và các chế độ mạng của **Docker / Podman** (`bridge` kèm `nftables`/`iptables` DNAT, `host`, `macvlan`/`ipvlan`, `overlay`).
- **[Elective] Kubernetes Networking**: mô hình mạng phẳng của K8s (mọi Pod có IP riêng giao tiếp không qua NAT), cơ chế CNI (Cilium eBPF / Calico), phân biệt `ClusterIP` / `NodePort` / `LoadBalancer` / `Ingress` / `Gateway API` và cô lập vi mô bằng `NetworkPolicy`.

### 9.5. Cloud & Hybrid Networking

> [!NOTE]
> **[Core]:** Kiến trúc VPC/VNet, routing, Security Group vs NACL và nối Hybrid VPN từ On-Prem / Robot về Cloud Hub. **[Elective]:** Transit Gateway / Cloud Router + BGP động và Private Interconnect.

- Thành phần cốt lõi của mạng trên Cloud (AWS VPC / GCP VPC / Azure VNet): khác biệt bản chất với LAN vật lý (không có broadcast/multicast L2 thuần trên VPC, ARP được giả lập bởi SDN của nhà cung cấp cloud).
- Quy hoạch CIDR cho Cloud không trùng lặp với On-Premises; Public Subnet vs Private Subnet, Route Table, **Internet Gateway (IGW)** và **NAT Gateway / Cloud NAT** (chi phí và giới hạn cổng SNAT).
- Hai lớp tường lửa gốc trên Cloud: so sánh **Security Group** (Stateful, gắn ở mức card mạng instance/workload) và **Network ACL** (Stateless, gắn ở mức subnet).
- **Hybrid Connectivity:** dựng Site-to-Site IPsec VPN hoặc đặt **WireGuard VPN Hub** trên một Cloud VM có IP tĩnh để kết nối các chi nhánh và đội robot/thiết bị IoT nằm sau CGNAT về trung tâm; xử lý MTU (`1380–1420`), MSS Clamping và chuyển tiếp DNS hai chiều (Hybrid Split-DNS).
- **[Elective]** Kết nối quy mô lớn: BGP động qua IPsec VPN (AWS Transit Gateway / GCP Cloud Router), kết nối kênh riêng (Direct Connect / Dedicated Interconnect) và truy cập dịch vụ nội bộ qua Private Endpoint / PrivateLink.

### Bài lab

1. Mô phỏng mạng doanh nghiệp gồm Trụ sở chính (Collapsed Core + 4 VLAN) và 2 Chi nhánh nối qua WAN (Containerlab + FRRouting + OPNsense).
2. Thiết lập **Multi-WAN Failover** tại Trụ sở chính với 2 đường uplink Internet giả lập; cấu hình health-check tự động chuyển lưu lượng khi đường chính bị suy hao mất gói 20% (không chỉ khi rớt link vật lý).
3. Dựng một **Cloud VPC** thực tế (trên tầng miễn phí của AWS/GCP hoặc mô phỏng tương đương) gồm Public Subnet (chứa WireGuard/IPsec Hub) và Private Subnet (chứa App/Telemetry Server), cấu hình Security Group chặt chẽ và nối đường hầm Hybrid VPN từ lab On-Prem lên Cloud kèm DNS phân giải chéo.
4. Dựng mô hình **2-Spine, 4-Leaf L3 Fabric** trên Containerlab chạy eBGP ECMP; kiểm chứng băng thông phân tải qua cả 2 Spine và thời gian phục hồi khi tắt 1 Spine. **[Elective]** Cấu hình thêm VXLAN + BGP EVPN nối thông L2 giữa hai Leaf.
5. Triển khai dịch vụ container qua Docker custom bridge và `macvlan`/`ipvlan`, truy vết chính xác chuỗi biến đổi gói tin từ card vật lý qua `veth`, Linux bridge và rule `nftables` DNAT vào bên trong network namespace của container.

### Tiêu chí hoàn thành

- Thiết kế được kiến trúc mạng doanh nghiệp đa chi nhánh có dự phòng đường truyền và tránh được điểm lỗi đơn.
- Giải thích rõ ràng lý do các trung tâm dữ liệu hiện đại chọn L3 Spine-Leaf + ECMP thay cho L2 Spanning Tree mở rộng.
- Quy hoạch và kết nối thành công một Cloud VPC với mạng lab nội bộ qua VPN mà không bị xung đột IP, lỗi MTU hay lộ cổng dịch vụ private ra Internet.
- Truy vết và xử lý được lỗi kết nối mạng xuyên qua các lớp ảo hóa VM, Linux bridge/OVS và container namespace.

---

# PHẦN V — LEVEL 4: ADVANCED NETWORK ENGINEERING

## M10. Network Monitoring & Troubleshooting

### Mục tiêu

Chuẩn hóa phương pháp chẩn đoán sự cố dựa trên giả thuyết — bằng chứng — phép đo và xây dựng hệ thống quan sát (Observability) chủ động cho toàn bộ hạ tầng mạng.

### 10.1. Phương pháp luận Troubleshooting có hệ thống

- Khoanh vùng phạm vi ảnh hưởng (blast radius): một máy, một VLAN, một AP, một site hay toàn hệ thống; một giao thức hay mọi giao thức.
- Thu thập triệu chứng định lượng, mốc thời gian bắt đầu lỗi và **đối chiếu với lịch sử thay đổi gần nhất (Change Log)**.
- Chiến lược tiếp cận: Bottom-Up (L1 → L7), Top-Down, hoặc **Divide-and-Conquer** (bắt đầu từ L3/traceroute/capture ở điểm giữa rồi chẻ đôi miền nghi vấn).
- Kiểm chứng tuần tự không nhảy cóc: Physical/Link counters → Addressing & ARP/NDP → Routing chiều đi *và chiều về* → Firewall/NAT state → Transport (MTU/MSS/Window/Buffer) → DNS & Application/TLS.
- Viết báo cáo **Root Cause Analysis (RCA) / Post-mortem** không đổ lỗi cá nhân: timeline sự kiện, bằng chứng kỹ thuật, nguyên nhân gốc và biện pháp ngăn tái diễn.

### 10.2. Danh mục bệnh lý hiệu năng thực tế (Performance Pathology)

- Độ trễ cao, biến thiên jitter lớn, rớt gói rải rác (microbursts) và hiện tượng **Bufferbloat** trên cổng uplink nghẽn.
- Giải phẫu TCP kém hiệu năng: phân biệt mất gói thật trên đường truyền với nhận nhầm do NIC offloading, cửa sổ nhận bị nghẽn (`TCP ZeroWindow` — lỗi ở ứng dụng đọc chậm chứ không phải lỗi mạng) và bắt tay chậm do DNS timeout.
- Lỗi **Path MTU Blackhole** (gói nhỏ đi qua, gói lớn rớt im lặng) và lỗi **Duplex Mismatch** (một chiều chạy bình thường, một chiều cực chậm kèm CRC/late collision tăng liên tục).
- Định tuyến bất đối xứng (**Asymmetric Routing**) làm vỡ trạng thái của Stateful Firewall hoặc làm hỏng RPF check của Multicast.
- Nhóm lỗi đặc thù cần rà soát có danh mục:
  - **Wi-Fi:** nhiễu kênh, sticky client, gián đoạn roaming, DTIM/power-save làm trễ phản hồi.
  - **QoS:** nhãn DSCP bị xóa trắng (`CS0`) tại một switch/tunnel giữa đường (mất trust boundary) hoặc ánh xạ sai sang WMM AC.
  - **Multicast:** thiếu IGMP querier trên VLAN, TTL = 1 không qua được router, RPF fail, bị chặn trên bridge của AP.
  - **IPv6:** Router Advertisement giả/sai prefix, chặn nhầm ICMPv6 làm hỏng NDP/PMTUD, lỗi ưu tiên Dual-Stack (Happy Eyeballs che giấu việc một trong hai giao thức IPv4/IPv6 đã chết).
  - **Host Kernel Drop:** tràn bộ đệm nhận UDP (`RcvbufErrors` tăng vọt trong `nstat -az` / `netstat -su`) khi nhận burst dữ liệu lớn như video hoặc LiDAR point cloud.

### 10.3. Hệ thống Observability & Telemetry

- Giám sát trạng thái và chỉ số thiết bị: **SNMPv3** polling/traps vs **Streaming Telemetry** hiện đại (push theo sự kiện).
- Thu thập và tương quan nhật ký tập trung: **Syslog** (chuẩn hóa NTP trên mọi thiết bị là điều kiện tiên quyết để ghép timeline log!).
- Phân tích lưu lượng ở mức luồng (Flow Visibility): **NetFlow / IPFIX** và **sFlow** — trả lời nhanh câu hỏi *"Ai đang chiếm hết băng thông đường WAN lúc 14:05?"*.
- Kiến trúc stack giám sát mở: **Prometheus** (exporters: `node_exporter`, `snmp_exporter`, `blackbox_exporter`), **Grafana** (dashboard trực quan hóa) và **Zabbix**.
- Thiết kế cảnh báo (Alerting) chất lượng cao: phân biệt triệu chứng khẩn cấp cần đánh thức kỹ sư (ví dụ mất dự phòng HA, mất toàn bộ uplink, packet loss vượt ngưỡng SLO) với cảnh báo thông tin để chống bão cảnh báo (alert fatigue).

### 10.4. Bản đồ công cụ chẩn đoán cốt lõi

| Công cụ | Vai trò chẩn đoán chính |
|---|---|
| `Wireshark` / `tshark` | Giải phẫu chi tiết giao thức, phân tích chuỗi thời gian TCP/RTPS/802.11 |
| `tcpdump` | Bắt gói trực tiếp trên router, firewall, server Linux qua SSH |
| `iperf3` (`iperf2` cho multicast) | Kiểm tra chịu tải chủ động: throughput, UDP jitter & loss |
| `ping` / `mtr` / `tracepath` | Kiểm tra reachability, biến thiên RTT/loss theo từng hop và dò Path MTU |
| `iproute2` / `ss` / `nstat` | Kiểm tra bảng định tuyến, neighbor, trạng thái socket và bộ đếm drop của Kernel |
| `ethtool` | Đọc trạng thái lớp vật lý, lỗi CRC/frame, offloading và hardware timestamping |
| `dig` / `drill` | Chẩn đoán phân giải DNS từng bước (`+trace`, DNSSEC, thời gian phản hồi) |
| `nmap` | Kiểm toán cổng dịch vụ mở và xác minh chính sách firewall trong phạm vi được phép |
| `Prometheus` + `Grafana` / `Zabbix` | Giám sát liên tục, lưu baseline lịch sử và phát cảnh báo tự động |
| `NetFlow / sFlow collectors` | Thống kê top talkers, giao thức và phân tích bất thường lưu lượng |

### Bài lab

1. Dựng stack giám sát **Prometheus (`node_exporter` + `snmp_exporter` + `blackbox_exporter`) + Grafana** theo dõi toàn bộ router, switch và server trong lab; đo và lưu **Baseline hiệu năng** khi mạng khỏe mạnh.
2. Cấu hình cảnh báo có điều kiện (ví dụ link backup rơi, tỉ lệ drop gói > 1% trong 3 phút, thời gian phản hồi DNS > 200 ms) và kiểm thử quy trình kích hoạt/khôi phục cảnh báo.
3. **Phòng thi "Break & Fix" mù (6 kịch bản lỗi phức hợp):** nạp một topology đã bị gài sẵn 6 lỗi ẩn (gồm: MTU blackhole trên tunnel, định tuyến bất đối xứng làm drop firewall state, thiếu IGMP querier, xóa nhầm nhãn DSCP tại hop giữa, chặn ICMPv6 và tràn UDP receive buffer trên host).
4. Thu thập bằng chứng (`.pcap`, counters, bảng route) cho từng kịch bản, khôi phục dịch vụ mà không dùng cách "cấu hình lại từ đầu" và viết 1 báo cáo **Incident RCA** hoàn chỉnh.

### Tiêu chí hoàn thành

- Áp dụng quy trình khoanh vùng lỗi bài bản; tuyệt đối không đưa ra kết luận chỉ dựa vào một lệnh `ping` đơn lẻ.
- Kết hợp nhuần nhuyễn 4 nguồn bằng chứng: *Packet Capture*, *Routing/State Table*, *Interface/Kernel Counters* và *Time-synced Logs*.
- Xây dựng được dashboard giám sát phản ánh đúng sức khỏe hạ tầng kèm ngưỡng cảnh báo sát thực tế, ít báo giả.

---

## M11. Industrial Networking & IoT

### Mục tiêu

Nắm vững sự khác biệt cốt lõi giữa mạng văn phòng (IT) và mạng điều khiển công nghiệp (OT), thiết kế hạ tầng có tính tất định (determinism), dự phòng không gián đoạn, đồng bộ thời gian chính xác tới micro-giây và bảo mật an toàn vận hành.

### 11.1. Industrial Ethernet & Zero-Loss Redundancy

- Đặc thù môi trường nhà máy/ngoài trời: dải nhiệt rộng (`-40°C` đến `75°C`), tản nhiệt không quạt, nguồn DC kép trên thanh DIN-rail, rung xóc cơ khí (đầu nối khóa ren M12), chống nhiễu điện từ trường mạnh từ biến tần/động cơ.
- Vì sao RSTP tiêu chuẩn đôi khi chưa đủ nhanh cho dây chuyền điều khiển chuyển động chu kỳ vài ms.
- Các chuẩn dự phòng mạng công nghiệp (họ **IEC 62439**):
  - **MRP (Media Redundancy Protocol — IEC 62439-2):** kiến trúc vòng Ring với 1 Ring Manager (MRM), hội tụ xác định dưới `10–200 ms`.
  - **PRP (Parallel Redundancy Protocol) & HSR (High-availability Seamless Redundancy — IEC 62439-3):** nhân đôi frame gửi đồng thời qua hai mạng độc lập / hai chiều vòng, đạt **0 ms recovery time (zero-time failover)** và đánh đổi về chi phí phần cứng/băng thông.

### 11.2. Giao thức công nghiệp & IoT

- Phân biệt hai nhóm bản chất hoàn toàn khác nhau: **Giao thức điều khiển thời gian thực (Cyclic Real-Time I/O)** và **Giao thức thu thập dữ liệu / SCADA (Telemetry & Messaging)**.
- Tổng quan cơ chế truyền trên mạng của các giao thức phổ biến:
  - **Modbus TCP** (TCP/502 — đơn giản, phổ biến, không có bảo mật gốc).
  - **EtherNet/IP** (CIP trên TCP & UDP multicast/unicast I/O) và **PROFINET** (phân tầng NRT, RT đi thẳng ở Ethernet Layer 2 bỏ qua IP để giảm trễ, và IRT đồng bộ phần cứng).
  - **EtherCAT** (xử lý frame "on-the-fly" khi đi xuyên qua từng slave với jitter dưới micro-giây — đòi hỏi phân đoạn vật lý riêng).
  - **CAN / CANopen** (bus điều khiển cơ cấu chấp hành trên xe/robot) và bộ chuyển đổi Protocol Gateway.
  - **OPC UA** (client-server & pub/sub, mô hình dữ liệu giàu ngữ nghĩa, tích hợp sẵn mã hóa/xác thực), **MQTT** (TCP/TLS nhẹ qua broker cho IoT telemetry) và **DDS** (peer-to-peer data-centric thời gian thực — nền tảng của ROS 2 ở `M13`).

### 11.3. Đồng bộ thời gian chính xác (PTP) & Time-Sensitive Networking (TSN)

- Giới hạn của NTP (độ chính xác cỡ mili-giây trên LAN) và vai trò của **PTP — IEEE 1588v2** cùng hồ sơ **gPTP — IEEE 802.1AS** đạt độ chính xác **sub-microsecond**.
- Cơ chế trao đổi thông điệp đo trễ đường truyền của PTP (`Sync`, `Follow_Up`, `Delay_Req`/`Pdelay_Req`, `Delay_Resp`), bầu chọn Best Master Clock Algorithm (BMCA) và khái niệm Clock Domain.
- Vì sao **Hardware Timestamping ngay tại PHY/MAC của NIC** và các switch hỗ trợ **Boundary Clock (BC)** hoặc **Transparent Clock (TC)** là bắt buộc để khử biến thiên trễ xếp hàng (queuing jitter); mức suy giảm độ chính xác khi đi qua switch thường không hỗ trợ PTP.
- Triển khai thực tế với **`linuxptp`**: `ptp4l` (đồng bộ đồng hồ phần cứng trên card mạng — PHC), `phc2sys` (đồng bộ PHC với đồng hồ hệ thống Linux `CLOCK_REALTIME`) và `pmc` (truy vấn trạng thái PTP).
- Kết hợp nguồn thời gian gốc từ vệ tinh GNSS: xung **1PPS (Pulse Per Second)** + bản tin **NMEA/TOD** cấp vào Grandmaster.
- Các cơ chế cốt lõi của **IEEE TSN** (nay đã hợp nhất vào chuẩn **IEEE 802.1Q-2018/2022**):
  - **802.1Qbv (Time-Aware Shaper):** lập lịch đóng/mở cổng hàng đợi theo khe thời gian đồng bộ PTP để dành đường thông thoáng tuyệt đối cho frame điều khiển.
  - **802.1Qbu + IEEE 802.3br (Frame Preemption):** cho phép frame khẩn cấp (express frame) cắt ngang một frame dữ liệu lớn đang truyền dở ở lớp MAC rồi ghép tiếp.
  - **802.1CB (Frame Replication and Elimination for Reliability — FRER):** nhân bản và khử trùng lặp frame tương tự PRP ngay trên mạng TSN.

### 11.4. Kết nối không dây trong công nghiệp

- Các chuẩn mạng cảm biến công nghiệp công suất thấp: **WirelessHART** và **ISA100.11a** (TSCH channel hopping trên 2.4 GHz chống nhiễu đa đường).
- So sánh **Industrial Wi-Fi** với **Private LTE / Private 5G** trong nhà máy, cảng biển và mỏ khai thác: phổ tần cấp phép không bị nhiễu chéo, lập lịch tất định bởi trạm gốc (eNB/gNB) và chuyển giao (handover) do mạng điều khiển ở tốc độ di chuyển cao.

### 11.5. Bảo mật mạng OT (IEC 62443 & Purdue Model)

- Sự hội tụ IT/OT và mô hình phân tầng tham chiếu **Purdue Model** (Level 0–3 phía OT, **Industrial DMZ / Level 3.5** làm vùng đệm bắt buộc, Level 4–5 phía Enterprise IT — tuyệt đối không nối thẳng mạng văn phòng/Internet xuống mạng PLC).
- Khung tiêu chuẩn **ISA/IEC 62443**: khái niệm **Zones** (vùng thiết bị có cùng mức yêu cầu an ninh) và **Conduits** (ống dẫn truyền thông được kiểm soát chặt giữa hai Zone), cùng các cấp độ Security Level (`SL 1–4`).
- Đặc thù vận hành an ninh OT: kiểm kê tài sản thụ động (không dùng `nmap` quét mạnh tay làm treo PLC cũ!), truy cập bảo trì nhà thầu qua Jump Host ghi hình phiên trong IDMZ, và quản lý bản vá theo cửa sổ dừng máy an toàn.

### Bài lab

1. Thiết kế kiến trúc phân vùng theo mô hình Purdue (Enterprise IT — IDMZ — SCADA/Historian — Cell/PLC Zone) trên lab firewall và viết bộ luật Conduit chỉ cho phép luồng dữ liệu qua broker/historian ở IDMZ.
2. Dựng mô phỏng giao tiếp PLC–SCADA bằng **Modbus TCP** (Python `pymodbus`) và luồng telemetry qua **MQTT Broker có bật TLS**; bắt gói để so sánh mức độ phơi bày dữ liệu rõ (cleartext) của Modbus TCP với MQTT/TLS.
3. Thực nghiệm đồng bộ thời gian **PTP (`linuxptp`)** giữa hai máy có NIC hỗ trợ hardware timestamping (`ethtool -T`): chạy `ptp4l` + `phc2sys`, bơm tải nghẽn nền và ghi lại đồ thị sai lệch (offset from master) so sánh giữa *Hardware Timestamping*, *Software Timestamping* và *NTP (`chronyc tracking`)*.
4. Thiết kế ring redundancy (MRP hoặc RSTP) trên thiết bị hoặc mô phỏng hỗ trợ; cắt một liên kết và đo thời gian khôi phục bằng luồng UDP có sequence number.

### Tiêu chí hoàn thành

- Giải thích sâu sắc sự khác nhau về ưu tiên thiết kế giữa IT và OT (Determinism, Safety, Availability vs Throughput).
- Vẽ được kiến trúc phân vùng IT/OT có vùng đệm IDMZ đúng chuẩn Purdue / IEC 62443.
- Cấu hình và đọc được thông số đồng bộ của `ptp4l`/`phc2sys`, giải thích được vai trò của Hardware Timestamping và Transparent/Boundary Clock.

---

## M12. Network Automation & NetDevOps

### Mục tiêu

Chuyển dịch từ vận hành cấu hình thủ công từng thiết bị sang mô hình **Network-as-Code**: lấy dữ liệu chuẩn từ Source of Truth, sinh cấu hình tự động, kiểm chứng offline trước khi đẩy xuống mạng và thu thập telemetry bằng giao diện lập trình hiện đại.

### 12.1. Python cho kỹ sư mạng

- Nền tảng Python thực dụng cho hạ tầng: cấu trúc dữ liệu, xử lý ngoại lệ, logging, quản lý môi trường ảo (`venv`/`uv`) và xử lý đồng thời nhiều thiết bị (concurrency).
- Tự động hóa qua CLI/SSH cho thiết bị truyền thống: **Netmiko** / Scrapli, chuẩn hóa đầu ra văn bản phi cấu trúc thành dữ liệu có cấu trúc (TextFSM / TTP) và thư viện đa hãng **NAPALM**.
- Giao tiếp với REST API (`requests` / `httpx`), xử lý dữ liệu định dạng **JSON / YAML** và quản lý thông tin xác thực an toàn (biến môi trường / secret vault — tuyệt đối không hardcode mật khẩu trong Git).

### 12.2. Quản trị cấu hình tự động với Ansible

- Kiến trúc không cần agent của **Ansible** đối với thiết bị mạng; tổ chức Inventory, Group/Host Variables và Playbook.
- Sinh cấu hình chuẩn hóa không sai lệch bằng template **Jinja2**.
- Tính chất **Idempotency** (chạy lại nhiều lần không gây thay đổi thừa), sao lưu cấu hình tự động, so sánh bản thay đổi (`diff`), kiểm tra tuân thủ (compliance audit — ví dụ phát hiện thiết bị nào cấu hình sai NTP/Syslog/ACL) và quy trình rollback.

### 12.3. Model-Driven Programmability & Telemetry

- Vượt qua giới hạn của việc cạo chữ CLI (screen-scraping): mô hình hóa dữ liệu cấu hình và trạng thái bằng **YANG (RFC 7950)** cùng bộ mô hình chuẩn đa hãng **OpenConfig**.
- Các giao thức lập trình thiết bị dựa trên YANG:
  - **NETCONF** (XML qua SSH, hỗ trợ candidate datastore và commit/rollback nguyên tử).
  - **RESTCONF** (JSON/XML qua HTTPS theo phong cách REST).
  - **gNMI (gRPC Network Management Interface)**: giao thức hiệu năng cao qua HTTP/2 + Protobuf cho cả cấu hình lẫn **Streaming Telemetry** thời gian thực; sử dụng công cụ `gnmic` để đăng ký luồng chỉ số đẩy về Prometheus.

### 12.4. Source of Truth, Containerlab & Kiểm chứng CI/CD

- **Source of Truth (SoT) với NetBox hoặc Nautobot:** nơi định nghĩa duy nhất và chính xác danh mục thiết bị, đấu nối cáp, VLAN, IPAM (IPv4/IPv6 prefixes) và ASN — *"Cấu hình thiết bị phải được sinh ra từ SoT, không phải sửa tay trên thiết bị rồi cập nhật lại file Excel"*.
- **Network-as-Code với Containerlab:** định nghĩa toàn bộ topology mạng bằng một file YAML lưu trong Git, dựng lại hoặc hủy lab chỉ bằng một lệnh.
- **Kiểm chứng cấu hình trước khi triển khai với Batfish:** phân tích toán học offline trên file cấu hình để đảm bảo một thay đổi ACL hoặc BGP policy không vô tình cắt đứt kết nối quan trọng trước khi đẩy lên thiết bị thật.
- Xây dựng đường ống **CI/CD cho hạ tầng mạng**: `Git Commit/PR` → `YAML/Jinja2 Lint` → `Render Config từ NetBox` → `Batfish Offline Validation` → `Deploy lên Containerlab & Chạy Pytest kiểm thử kết nối`.

### 12.5. Kiến trúc SDN trong thực tế

- Bản chất của Software-Defined Networking: tách biệt mặt phẳng điều khiển tập trung khỏi mặt phẳng chuyển tiếp và điều phối toàn mạng qua Northbound / Southbound API.
- Nguyên lý bảng dòng chảy **OpenFlow** (thực hành viết flow rule trực tiếp trên **Open vSwitch** để hiểu cơ chế match-action ở data plane); **[Elective]** tìm hiểu các bộ điều khiển truyền thống (OpenDaylight / ONOS).
- Hình thái ứng dụng thành công nhất của SDN trong công nghiệp hiện đại: **Cloud VPC SDN**, **SD-WAN Fabrics**, **Data Center EVPN/Fabric Controllers** và **Controller-based WLAN**.

### Bài lab

1. Viết công cụ Python kết nối đồng thời tới toàn bộ router/switch trong lab Containerlab, thu thập trạng thái cổng, bảng láng giềng OSPF/BGP và xuất báo cáo kiểm toán định dạng JSON/Markdown.
2. Khai báo danh mục thiết bị, cổng, VLAN và quy hoạch IP vào **NetBox**; viết Ansible Playbook + Jinja2 template kéo dữ liệu qua API NetBox để tự động sinh và đẩy cấu hình FRRouting idempotent.
3. Đưa một thay đổi rule tường lửa/ACL vào **Batfish** để kiểm tra tự động câu hỏi *"Sau thay đổi này, vùng Guest có bất kỳ đường nào chạm được vào vùng Management hay không?"* trước khi áp dụng.
4. Dùng `gnmic` (hoặc streaming telemetry trên lab hỗ trợ) đẩy chỉ số giao diện thời gian thực vào Prometheus/Grafana và so sánh độ mịn thời gian với SNMP polling chu kỳ 60 giây.
5. Thao tác trực tiếp bảng flow của **Open vSwitch** (`ovs-ofctl`) để lập trình hành vi chuyển tiếp và chặn lọc gói theo L2/L3/L4 không dùng quy tắc MAC learning thông thường.

### Tiêu chí hoàn thành

- Viết được script Python và Ansible Playbook sạch, có xử lý lỗi, không chứa thông tin nhạy cảm và đảm bảo tính idempotent.
- Tái tạo được trọn vẹn một lab nhiều router từ Git + Source of Truth mà không cần gõ tay bất kỳ lệnh cấu hình lẻ nào trên từng node.
- Giải thích được giá trị của YANG/gNMI và quy trình kiểm chứng cấu hình tự động (CI + Batfish) trong việc ngăn ngừa sự cố do lỗi con người.

---

## M13. Robotics & Autonomous Systems Networking [Robotics]

### Mục tiêu

Thiết kế, tinh chỉnh, đo kiểm và đảm bảo an toàn vận hành cho hệ thống mạng của robot tự hành: từ mạng cảm biến tốc độ cao trên thân robot (onboard), truyền thông ROS 2 middleware qua không dây, đồng bộ thời gian cảm biến phục vụ SLAM, chuyển mạch mượt giữa Wi-Fi và 4G/5G ngoài trời (kèm dữ liệu định vị RTK) đến hành vi fail-safe khi mất liên lạc.

> [!IMPORTANT]
> Module này tổng hợp trực tiếp các nền tảng đã xây dựng từ `M03.5` (Multicast L2 & 802.1p), `M05.4–5.5` (Multicast & QoS), `M06` (Wi-Fi Roaming & WMM), `M07` (Linux Kernel tuning, `tc` & WireGuard) và `M11.3` (PTP).

### 13.1. Kiến trúc hai miền mạng trên Robot (Onboard vs Offboard)

- Tách biệt rạch ròi hai miền mạng với yêu cầu hoàn toàn trái ngược:
  - **Onboard Network (Mạng nội bộ trên thân robot):** nối máy tính trung tâm (ví dụ Jetson Orin / x86 IPC), cảm biến băng thông lớn (3D LiDAR, Depth/GigE Camera), bộ điều khiển nhúng (MCU/PLC an toàn) qua switch Ethernet công nghiệp đặt trên robot.
  - **Offboard Network (Mạng kết nối hạ tầng):** giao tiếp không dây (Wi-Fi / 4G / 5G) nối robot với Fleet Manager, trạm điều hành (Operator), máy chủ NTRIP/Cloud và kỹ sư bảo trì.
- Quyết định kiến trúc cốt lõi: **Robot đóng vai trò Router/Firewall cô lập hoàn toàn miền Onboard** (chỉ mở cổng/bridge những luồng cần thiết ra Offboard) thay vì bridge phẳng miền Onboard ra mạng Wi-Fi nhà xưởng — phân tích lợi ích sống còn về chống bão discovery, bảo mật MCU/cảm biến và khả năng dùng **cùng một bảng IP Onboard cố định giống hệt nhau để nhân bản hàng loạt cho 100 robot**.
- Lựa chọn phần cứng Onboard: switch công nghiệp chịu rung (đầu nối M12 D-coded/X-coded, nguồn DC dải rộng từ pin robot, PoE cấp cho camera/sensor), tính toán ngân sách băng thông thực của cảm biến (Point cloud LiDAR thô, luồng ảnh chưa nén → khi nào cổng `100 Mbit/s` bị nghẽn và bắt buộc lên `1 Gbit/s` hoặc `2.5G/10G`).
- Giao tiếp với MCU điều khiển truyền động: Ethernet UDP khung nhỏ có số thứ tự + CRC, **micro-ROS** (XRCE-DDS Agent chạy trên compute) hoặc CAN/EtherCAT; thiết kế cơ chế **Hardware/Software Watchdog** dừng động cơ êm ái nếu mất lệnh quá ngưỡng mili-giây quy định.
- Ràng buộc giao diện mạng (Interface Pinning): cấu hình tường minh để traffic nội bộ ROS 2 không bao giờ vô tình rò rỉ hoặc phát quảng bá discovery tràn ra card Wi-Fi/4G.

### 13.2. ROS 2 Middleware (DDS & Zenoh) dưới góc nhìn Kỹ sư Mạng

- Ngăn xếp truyền thông ROS 2: `rclcpp/rclpy` → `rmw` (ROS Middleware Interface) → **DDS/RTPS** (**Fast DDS**, **Cyclone DDS**) hoặc **Zenoh** (**`rmw_zenoh`** — middleware Tier 1 chính thức từ ROS 2 Kilted, thiết kế tối ưu cho mạng không dây, WAN và đội robot lớn).
- Cơ chế khám phá của DDS-RTPS ở mức gói tin: hai pha **SPDP** (Simple Participant Discovery Protocol — quảng bá sự hiện diện định kỳ qua multicast) và **SEDP** (Simple Endpoint Discovery Protocol — trao đổi toàn bộ thông tin Topic/Type/QoS giữa mọi cặp node qua unicast reliable → gây hiện tượng bùng nổ lưu lượng bình phương $O(N^2)$ khi nhiều robot/node chung một miền mạng!).
- Công thức ánh xạ cổng chuẩn của RTPS để viết Firewall Rule không cần mở toang toàn bộ UDP:
  - Địa chỉ multicast mặc định: `239.255.0.1`.
  - Cổng cơ sở với `PB = 7400`, `DG = 250`: `Discovery Multicast Port = 7400 + 250 × domain_id` (ví dụ `ROS_DOMAIN_ID=0` dùng UDP `7400`, user multicast `7401`, unicast `7410+`).
- Kiểm soát phạm vi khám phá hiện đại: sử dụng `ROS_DOMAIN_ID` kết hợp **`ROS_AUTOMATIC_DISCOVERY_RANGE`** (`SUBNET`, `LOCALHOST`, `OFF`) và **`ROS_STATIC_PEERS`** (thay thế hoàn toàn biến cũ `ROS_LOCALHOST_ONLY` đã bị deprecated từ ROS 2 Iron).
- Loại bỏ hoàn toàn sự phụ thuộc vào Multicast trên Wi-Fi / khác Subnet / qua VPN bằng 3 kiến trúc chuẩn:
  1. **Fast DDS Discovery Server** (mô hình Client-Server cho khâu khám phá).
  2. **Cyclone DDS Unicast Peer List** (tắt `AllowMulticast` trong cấu hình XML, ghim chặt `<NetworkInterface>`).
  3. **`rmw_zenoh` + Zenoh Router (`zenohd`)**: gom toàn bộ kết nối ngoài robot qua một phiên TCP/QUIC/TLS gọn nhẹ duy nhất, giảm lưu lượng discovery nền trên sóng Wi-Fi (mức giảm phụ thuộc hệ thống, phải tự đo).
- Ánh xạ **ROS 2 QoS Profile** sang hành vi thực trên mạng suy hao:
  - `RELIABLE` vs `BEST_EFFORT`: vì sao đặt `RELIABLE` với `KEEP_ALL` hoặc `depth` lớn cho dữ liệu cảm biến tần số cao qua Wi-Fi chập chờn lại gây bão phát lại (retransmission storm) và làm trễ treo toàn bộ hệ thống.
  - Sử dụng `DEADLINE`, `LIVELINESS` và `LIFESPAN` để phát hiện dữ liệu quá đát hoặc đứt đường điều khiển.
- Xử lý **Message kích thước lớn** (Image, `PointCloud2`, OccupancyGrid) qua UDP:
  - Nguy cơ **IP Fragmentation**: một message 300 KB bị cắt thành hơn 200 mảnh IP `1500 byte`; chỉ cần rớt **1 mảnh duy nhất** là Kernel hủy cả message. Với khoảng 208 mảnh và loss độc lập 0,5% mỗi mảnh, xác suất mất một message là `1 − 0,995^208 ≈ 65%` (mô hình đơn giản: chưa tính retry ở lớp MAC, phân mảnh ở lớp DDS và phát lại của `RELIABLE`).
  - Khắc phục: tăng bộ đệm nhận của Linux Kernel (`net.core.rmem_max`, `net.core.rmem_default`, `ipfrag_high_thresh`), cấu hình kích thước fragment/socket buffer trong XML của DDS, bật **Shared Memory / Loaned Messages (Zero-Copy)** cho giao tiếp nội bộ trên cùng máy compute, và tuân thủ nguyên tắc kiến trúc: **không bao giờ đẩy raw point cloud/raw camera qua Wi-Fi offboard** (phải downsample, nén H.264/H.265/WebRTC hoặc chỉ trích xuất bản đồ nhẹ/trạng thái gửi về trạm điều hành).
- Gắn nhãn ưu tiên **DSCP** theo từng kênh transport của DDS/Zenoh để liên thông với hàng đợi Linux `tc` và Wi-Fi WMM (`AC_VO`/`AC_VI`).
- Bộ công cụ chẩn đoán chuyên dụng: `ros2 doctor --report`, `ros2 topic hz / bw / delay`, `ros2 multicast send / receive` và trình giải mã **RTPS Dissector** có sẵn trong Wireshark.

### 13.3. Đồng bộ thời gian cảm biến trên Robot

- Tác động vật lý lên thuật toán SLAM & Sensor Fusion: khi robot đang quay với vận tốc góc $90^\circ/\text{s}$, chỉ cần đồng hồ giữa LiDAR và IMU/Odometry lệch nhau **10 ms** là đám mây điểm đã bị xoay sai gần **$1^\circ$** (tương đương sai số vị trí ~17 cm ở khoảng cách 10 m), gây nhòe bản đồ hoặc trượt định vị.
- Thiết kế cây đồng bộ thời gian trên Robot:
  - **Ngoài trời (có GNSS):** bộ thu GNSS cấp xung phần cứng **1PPS + NMEA** vào máy tính trung tâm (chrony/gpsd) → máy tính trung tâm chạy `ptp4l` đóng vai trò **PTP Grandmaster** phát thời gian chuẩn qua cổng Ethernet Onboard xuống LiDAR và Camera công nghiệp.
  - **Trong nhà (không có GNSS):** máy tính trung tâm đồng bộ với NTP/PTP server của nhà xưởng (hoặc tự làm local clock ổn định) và vẫn làm PTP Master cho toàn bộ cảm biến Onboard để giữ độ lệch tương đối giữa các cảm biến ở mức micro-giây.
- Đọc datasheet cảm biến để cấu hình đúng chuẩn đồng bộ (IEEE 1588v2 PTP, IEEE 802.1AS gPTP hay chân kích phần cứng PPS/Trigger) và kiểm tra trường `header.stamp` của bản tin ROS 2 (phân biệt thời điểm phần cứng cảm biến chụp dữ liệu với thời điểm driver Linux nhận gói tin).

### 13.4. Kết nối di động ngoài trời, Multi-WAN Failover & RTK/NTRIP

- Đặc tính kết nối ngoài trời: kết hợp vùng phủ **Outdoor Wi-Fi** (băng thông cao, trễ thấp, miễn phí cước dữ liệu trong khuôn viên) với **Cellular 4G/5G** (phủ rộng khắp nhưng chịu **CGNAT của nhà mạng** không thể kết nối trực tiếp từ ngoài vào, RTT biến thiên và tính cước theo dung lượng).
- **Kiến trúc Multi-WAN Seamless/Fast Failover qua WireGuard Overlay:**
  - Vì sao chỉ đổi default route thông thường giữa `wlan0` và `wwan0` (modem 4G/5G) sẽ làm đổi IP nguồn và đánh sập mọi phiên TCP/SSH/Zenoh/NTRIP?
  - Giải pháp chuẩn: robot chủ động nối đường hầm **WireGuard** (có IP định danh nội bộ cố định cho từng robot) về **Cloud/On-Prem VPN Hub** (xem `M09.5`); kết hợp giám sát chất lượng đường truyền (link health probe / policy routing) để khi `wlan0` suy hao dưới ngưỡng RSSI/loss, gói UDP của WireGuard chuyển sang đi qua `wwan0` — VPN Hub tự động cập nhật endpoint mới của peer (WireGuard built-in roaming) mà **không làm đứt địa chỉ IP overlay hay phiên kết nối bên trong**.
- Truyền vận dữ liệu hiệu chỉnh định vị chính xác **GNSS-RTK**:
  - Giao thức **NTRIP** (client kết nối tới NTRIP Caster và Mountpoint qua HTTP/TCP) nhận luồng bản tin **RTCM 3.x** (băng thông rất nhỏ, chỉ cỡ `5–20 kbps`, nhưng đòi hỏi tính liên tục đều đặn mỗi giây).
  - Hành vi suy giảm theo tuổi dữ liệu hiệu chỉnh (**Age of Differential / Correction**): khi đứt mạng quá 10–30 giây, bộ thu GNSS tụt trạng thái từ **`RTK Fixed` (cm)** → **`RTK Float` (dm)** → **`Single/Standalone` (m)**; thiết kế logic điều khiển robot giảm tốc hoặc chuyển sang dựa vào LiDAR/Wheel Odometry khi mất `RTK Fixed`.

### 13.5. Bảo mật Robot & Truy cập bảo trì từ xa

- Quản trị đội robot từ xa an toàn qua lớp overlay WireGuard: phân quyền bằng tường lửa tại VPN Hub và ngay trên `nftables` của robot để *Operator*, *Fleet Server* và *Kỹ sư bảo trì* chỉ chạm tới đúng cổng dịch vụ được cấp phép.
- Khóa chặt bề mặt tấn công trên robot: SSH chỉ nhận khóa/chứng chỉ, tắt mật khẩu; chặn hoàn toàn cổng DDS/RTPS và dịch vụ Onboard trên các interface thô `wlan0`/`wwan0` (chỉ cho phép lưu lượng đã xác thực đi qua `wg0` hoặc kênh Zenoh mTLS).
- Quy trình cập nhật phần mềm/OTA và thu thập dữ liệu trên đường truyền chập chờn: tải ngầm có resume, kiểm chứng chữ ký số/checksum, cơ chế A/B rollback tự động nếu khởi động lỗi; đệm log/telemetry cục bộ trên ổ đĩa (store-and-forward) khi robot đi vào vùng mất sóng.

### 13.6. Thiết kế Fail-Safe và phục hồi khi sự cố mạng

- Lập ma trận phân loại sự cố mạng cụ thể (không gộp chung một khái niệm mơ hồ "mất mạng"):
  1. Gián đoạn ngắn dưới ngưỡng roaming (`< 150–300 ms`).
  2. Mất hẳn sóng Wi-Fi (đang chuyển sang 4G hoặc vùng chết sóng).
  3. Mất kết nối tới Fleet Server / Operator trong khi robot vẫn tự hành cục bộ bình thường.
  4. Mất luồng hiệu chỉnh NTRIP/RTK.
  5. Mất giao tiếp với một cảm biến/MCU trên mạng **Onboard** (nghiêm trọng nhất, phải dừng an toàn ngay lập tức!).
- Tinh chỉnh bộ đếm **Heartbeat / Liveliness Timeout**: đủ ngắn để đảm bảo an toàn khi điều khiển từ xa (teleoperation), nhưng phải dài hơn thời gian roaming thực đo ở `M06` để robot không bị giật phanh khẩn cấp oan mỗi lần chuyển AP.
- **Nguyên tắc an toàn máy móc bắt buộc:** hệ thống dừng khẩn cấp (**E-Stop**) và mạch an toàn chống va chạm cục bộ (Safety LiDAR / Bumper / Safety PLC) phải hoạt động **độc lập hoàn toàn với mạng Wi-Fi/4G thông thường**; chỉ dùng giao thức an toàn không dây chuyên dụng (như PROFIsafe / CIP Safety) khi toàn bộ chuỗi thiết bị đạt chứng nhận an toàn tương ứng.
- Kiểm thử khả năng tự phục hồi (Self-Recovery): tự động nối lại VPN/Zenoh/DDS discovery và đồng bộ lại trạng thái nhiệm vụ với Fleet Server khi có sóng trở lại mà không cần con người chạy ra khởi động lại robot.

### Bài lab

1. Thiết kế kiến trúc mạng **Onboard + Offboard** hoàn chỉnh cho một mẫu robot tự hành: lập bảng IP Onboard tiêu chuẩn hóa (tái sử dụng cho mọi robot), bảng IP Offboard/Overlay theo ID robot và tính bảng ngân sách băng thông cảm biến.
2. Chạy 2 node ROS 2 qua mạng dây, bắt gói trong Wireshark để giải phẫu bản tin **RTPS SPDP/SEDP**, tự tay tính cổng UDP theo `ROS_DOMAIN_ID` và viết bộ rule `nftables` chỉ mở đúng dải cổng đó.
3. Đưa giao tiếp ROS 2 lên Wi-Fi kết hợp `tc netem` bơm `2–5% packet loss`: đo và so sánh `ros2 topic hz` / `delay` giữa các tổ hợp QoS (`RELIABLE` vs `BEST_EFFORT`) trên chủ đề lệnh điều khiển tần số cao và chủ đề dữ liệu lớn **`PointCloud2`** (quan sát trực tiếp hiện tượng mất gói do IP fragmentation, sau đó tinh chỉnh `net.core.rmem_max` + nén/downsample để khắc phục).
4. Tắt hoàn toàn multicast; triển khai so sánh **Cyclone DDS Unicast / Fast DDS Discovery Server** với **`rmw_zenoh` qua Zenoh Router** xuyên qua hai subnet khác nhau và đo lượng băng thông nền (discovery overhead) tiết kiệm được.
5. Thiết lập kịch bản **Multi-WAN Failover (Wi-Fi + 4G/mạng dự phòng mô phỏng CGNAT) bọc dưới đường hầm WireGuard** nối về VPN Hub: rút kết nối Wi-Fi đột ngột và đo thời gian chuyển sang đường dự phòng trong khi phiên Zenoh/ROS 2 và SSH qua IP WireGuard vẫn được duy trì.
6. Đồng bộ thời gian **PTP (`ptp4l` + `phc2sys`)** giữa máy tính robot và cảm biến Ethernet (hoặc node mô phỏng cảm biến thứ hai); ghi đồ thị sai lệch đồng hồ và kiểm chứng độ khớp timestamp trong `header.stamp` của bản tin ROS 2.
7. Kết nối luồng hiệu chỉnh **NTRIP/RTCM** (tới caster thật hoặc caster giả lập), ghi nhận quá trình chuyển trạng thái `RTK Fixed → Float` theo tuổi dữ liệu khi ngắt kết nối có chủ đích và kiểm thử trọn vẹn bảng **Fail-Safe & Self-Recovery** của robot trong khu vực an toàn.

### Tiêu chí hoàn thành

- Thiết kế được kiến trúc tách miền Onboard/Offboard sạch sẽ, bảo mật và có thể nhân bản hàng loạt cho đội nhiều robot.
- Tính chính xác cổng RTPS, đọc được bản tin DDS/Zenoh trong Wireshark và cấu hình thành công ROS 2 chạy ổn định không cần multicast qua Wi-Fi, đa subnet và WireGuard VPN.
- Chứng minh bằng số đo lý do không truyền raw point cloud qua Wi-Fi cùng hiệu quả của việc tuning UDP buffer và đánh dấu DSCP/WMM cho kênh điều khiển.
- Hoàn thiện ma trận Failure-Mode kèm số đo thực nghiệm về thời gian phát hiện lỗi, hành vi dừng/giảm cấp an toàn và thời gian tự phục hồi khi có mạng trở lại.

---

# PHẦN VI — LAB ENVIRONMENT & PORTFOLIO STANDARDS

## 4. Kiến trúc phòng lab đề xuất

Người học không cần đầu tư toàn bộ phần cứng ngay từ tuần đầu tiên. Lộ trình tối ưu là dựng **100% lab phần mềm/container ở M00–M05**, sau đó bổ sung dần cặp AP, switch managed và NIC có hardware timestamping khi bước vào `M06`, `M11` và `M13`.

### 4.1. Ngăn xếp phần mềm Lab (Software Stack)

| Nhóm chức năng | Công cụ khuyến nghị | Vai trò trong chương trình |
|---|---|---|
| Container Networking | **Containerlab** | Dựng nhanh topology đa router/host bằng file YAML lưu trong Git (`M00–M12`) |
| Emulation / Virtualization | **Proxmox VE / KVM** (hoặc GNS3 / EVE-NG) | Chạy VM tường lửa OPNsense, máy chủ dịch vụ và thiết bị mạng ảo hóa |
| Open Routing Stack | **FRRouting (FRR)** | Triển khai OSPFv2/v3, eBGP/iBGP, VRRPv3, PIM-SM, BFD và EVPN |
| Firewall Platform | **OPNsense** / pfSense + Linux **`nftables`** | Thực hành Zone-based firewall, HA, VPN và NAT Dual-Stack |
| Packet & Flow Analysis | **Wireshark / tshark**, `tcpdump` | Giải phẫu gói tin Ethernet, TCP/QUIC, 802.11 Radiotap, PTP và RTPS |
| Active Measurement | **`iperf3`**, **`iperf2`** (multicast), `mtr`, `ping` | Đo thông lượng, RTT, jitter, Path MTU và multicast flood/loss |
| Traffic Control & Impairment | Linux **`tc`** (`htb`, `fq_codel`, `cake`, `netem`) | Quản trị hàng đợi QoS và giả lập đường truyền suy hao/trễ |
| PKI & Core Services | **`step-ca`** / OpenSSL, Kea/dnsmasq, Unbound, `chrony` | Dựng Internal CA/mTLS, DHCP (+ Relay), Split-DNS và NTP |
| Observability | **Prometheus**, **Grafana**, `snmp_exporter` / Zabbix | Giám sát metrics, cảnh báo và hiển thị streaming telemetry (`gnmic`) |
| NetDevOps & Validation | **Python**, **Ansible**, **NetBox**, **Batfish** | Source of Truth, sinh cấu hình tự động và kiểm chứng cấu hình offline |
| Precision Timing | **`linuxptp`** (`ptp4l`, `phc2sys`, `pmc`) | Thực hành đồng bộ thời gian phần cứng IEEE 1588 PTP (`M11`, `M13`) |
| Robotics Middleware | **ROS 2 (LTS/Kilted+)**, Fast DDS, Cyclone DDS, **`rmw_zenoh`** | Thực hành truyền thông robot, discovery server và Zenoh router (`M13`) |

> [!WARNING]
> Một số bản dựng hệ điều hành thiết bị mạng thương mại (Cisco, Arista, Juniper…) yêu cầu tài khoản hoặc giấy phép hợp lệ để tải xuống. Chương trình được thiết kế để có thể hoàn thành trọn vẹn 100% mục tiêu kỹ thuật chỉ với phần mềm nguồn mở hợp pháp (Linux, Containerlab, FRRouting, Open vSwitch, OPNsense).

### 4.2. Cấu hình phần cứng Lab tối thiểu (khi thực hành vật lý)

- **1 Mini PC hoặc Máy chủ Lab** (khuyến nghị CPU ≥ 6 nhân, RAM 32 GB, SSD NVMe) chạy Linux/Proxmox để gánh nhẹ nhàng Containerlab, NetBox, Batfish và các VM OPNsense.
- **1–2 Managed Switch** hỗ trợ chuẩn 802.1Q VLAN, LACP, port mirroring (SPAN), **IGMP Snooping kèm IGMP Querier** và ánh xạ hàng đợi **QoS theo 802.1p PCP / DSCP**.
- **2 Access Point** hỗ trợ cấu hình mở cho **802.11k/v/r**, WMM và Multicast-to-Unicast (ví dụ cặp AP chạy **OpenWrt** hoặc dòng AP doanh nghiệp có controller) — bắt buộc có tối thiểu 2 AP để đo kiểm roaming thực tế.
- **1 USB Wi-Fi Adapter hỗ trợ Monitor Mode trên Linux** (ví dụ các chipset MediaTek `mt76x2u` / `mt7921u`) để bắt 802.11 management frame và đọc thông tin Radiotap/WMM QoS Control.
- **Ít nhất 2 cổng/máy có NIC hỗ trợ Hardware Timestamping** (kiểm tra bằng `ethtool -T`, ví dụ dòng Intel `i210`, `i225`, `i226`) phục vụ bài đo PTP ở `M11` và `M13`.
- **[Robotics Track]** Bộ máy tính biên + cảm biến Ethernet thật (ví dụ Jetson/Mini PC + 3D LiDAR Ethernet như Livox/Ouster/Velodyne), 1 router/modem 4G/5G và bộ thu GNSS-RTK kèm tài khoản NTRIP Caster (hoặc trạm base nội bộ).

### 4.3. Quy chuẩn hồ sơ Lab 2 cấp độ (Hai tầng lưu trữ Git)

Để đảm bảo vừa rèn luyện kỷ luật tài liệu kỹ thuật vừa không gây quá tải hành chính trong quá trình học, hồ sơ thực hành được chia thành **2 cấp độ**:

#### Cấp độ 1 — Topic Practice Labs (Các bài thực hành thành phần trong tuần)
Chỉ yêu cầu lưu gọn trong thư mục `practice/Mxx-lab-yy/`:
- File cấu hình / script hoặc topology Containerlab (`.clab.yml`) để tái tạo lại được.
- Bản chụp gói tin `.pcap` nhỏ (đã lọc đúng luồng cần chứng minh) hoặc output JSON/log đo đạc.
- Ghi chú nhanh `notes.md` (10–20 dòng): lệnh kiểm chứng chính và kết luận rút ra.

#### Cấp độ 2 — Module Portfolio Lab (1 bài tổng hợp cuối mỗi Module = 14 bộ hồ sơ chuẩn)
Mỗi khi kết thúc một module (`M00` đến `M13`), người học đóng gói **1 bài lab tổng hợp đại diện** trong thư mục `portfolio/Mxx-<slug>/` với đầy đủ **8 thành phần chuẩn kỹ thuật**:

1. `README.md`: bài toán, mục tiêu kiểm chứng, điều kiện tiên quyết và hướng dẫn dựng lại lab bằng 1–2 lệnh.
2. `topology.md` (sơ đồ Mermaid) hoặc `topology.png`: thể hiện rõ cả đấu nối vật lý/cổng lẫn phân vùng logic.
3. `ip-plan.md`: bảng quy hoạch Dual-Stack (IPv4 + IPv6), VLAN, Gateway và dải cấp phát.
4. `configs/`: toàn bộ cấu hình thiết bị, playbook hoặc file `.clab.yml`.
5. `captures/`: các file `.pcap` bằng chứng kèm ghi chú số thứ tự frame tiêu biểu.
6. `results.md`: bảng số liệu đo trước/sau kèm điều kiện đo (throughput, RTT, jitter, loss, thời gian hội tụ/roaming).
7. `troubleshooting.md`: nhật ký ít nhất 1 lỗi thực tế (hoặc lỗi tự tiêm vào), bằng chứng thu thập được và quá trình truy ra nguyên nhân gốc.
8. `lessons-learned.md`: các giới hạn kỹ thuật, trade-off phát hiện được và lưu ý khi đưa vào vận hành thật.

---

# PHẦN VII — CAPSTONE PROJECTS (TUẦN 37–40)

### Quy chế thực hiện Capstone

Trong 4 tuần cuối khóa (Tuần 37–40), mỗi người học **chọn và hoàn thành trọn vẹn 1 Dự án Tốt nghiệp (Capstone Project)** phù hợp với định hướng chuyên môn của mình:

| Định hướng (Track) | Dự án khuyến nghị chọn (chọn 1) | Yêu cầu tích hợp tối thiểu |
|---|---|---|
| **Enterprise & Cloud Track** | **Project 01** (Campus & Hybrid Cloud) *hoặc* **Project 03** (Zero-Trust & Security Architecture) | Dual-Stack, tự động hóa cấu hình một phần qua Git/Ansible/NetBox (`M12`) và có dashboard giám sát (`M10`). |
| **Industrial / Wireless Track** | **Project 02** (Industrial Outdoor Wi-Fi) *hoặc* **Project 04** (OT/Purdue Industrial Network) | Có số đo thực nghiệm lớp vật lý/thời gian thực (Roaming sequence-number hoặc PTP/Failover) và chính sách phân vùng bảo mật. |
| **Robotics Track** | **Project 05** (Autonomous Robot Network — *Bắt buộc cho Robotics Track*) | Kết hợp cả hai miền Onboard + Offboard, ROS 2 DDS/Zenoh, QoS/WMM, PTP, Multi-link WireGuard và kiểm thử Fail-Safe. |

---

## Project 01 — Enterprise Campus & Hybrid Cloud Network

### Bài toán
Thiết kế và triển khai hạ tầng mạng Dual-Stack có dự phòng cho một doanh nghiệp gồm trụ sở chính nhiều phòng ban, Wi-Fi nội bộ/khách, cụm máy chủ tại chỗ và một VPC mở rộng trên Cloud.

### Yêu cầu kỹ thuật
- Phân tách VLAN theo chức năng (Users, Voice/Video, Servers, Guest, Out-of-Band Management).
- Định tuyến nội bộ dự phòng (OSPFv2/v3 + BFD + VRRPv3) và Multi-WAN failover ra Internet.
- Dịch vụ hạ tầng trên Linux: DHCP (+ Relay), Split-Horizon DNS, NTP (`chrony`).
- Kết nối Hybrid VPN (WireGuard/IPsec) lên một Cloud VPC có phân tách Public/Private Subnet và MSS Clamping chuẩn.
- Chính sách tường lửa phân vùng, cô lập mạng khách và giám sát tập trung bằng Prometheus/Grafana.
- Sinh cấu hình router/switch cốt lõi tự động từ Inventory/NetBox bằng Ansible + Jinja2.

### Deliverables
- Sơ đồ kiến trúc vật lý & logic (On-Prem + Cloud VPC) và tài liệu quy hoạch VLAN/IP Dual-Stack.
- Ma trận luật tường lửa (Firewall Rule Matrix) và bộ mã nguồn cấu hình/Ansible trong Git.
- Báo cáo đo kiểm hiệu năng baseline, thời gian failover WAN/Gateway và báo cáo xử lý sự cố.

---

## Project 02 — Industrial Outdoor Mobility Wi-Fi

### Bài toán
Thiết kế, triển khai và đo kiểm mạng Wi-Fi ngoài trời (hoặc khuôn viên kho bãi rộng) có trục cáp quang backbone và nhiều AP phục vụ các phương tiện/thiết bị đầu cuối di chuyển liên tục.

### Yêu cầu kỹ thuật
- Khảo sát hiện trường (Site survey), tính toán vùng phủ chồng lấn (`-67 dBm`), bố trí vị trí AP và quy hoạch kênh/công suất phát không nhiễu ACI.
- Thiết kế trục uplink dự phòng (LACP / RSTP hoặc định tuyến L3 tới điểm gom).
- Cấu hình bảo mật (WPA2/WPA3-Enterprise hoặc WPA3-SAE + PMF), tách SSID/VLAN quản trị và bật `802.11k/v/r`.
- Tinh chỉnh WMM QoS (RFC 8325) và kiểm soát multicast/broadcast trên không trung.
- Đo thực nghiệm dọc theo tuyến di chuyển: RSSI/SNR, airtime utilization, **thời gian gián đoạn roaming bằng luồng UDP sequence-number** và thông lượng/độ trễ dưới tải nền.

### Deliverables
- Bản đồ bố trí AP, sơ đồ đấu nối quang/PoE budget và bảng quy hoạch RF/kênh.
- Toàn bộ cấu hình AP/Controller/Switch và file `.pcap` bắt gói Monitor Mode chứng minh quá trình Fast Roaming & WMM marking.
- Báo cáo đo kiểm Roaming Interruption, hiệu năng theo tuyến di chuyển và kịch bản chịu lỗi khi mất 1 AP.

---

## Project 03 — Zero-Trust & Secure Enterprise Architecture

### Bài toán
Xây dựng hạ tầng mạng đa vùng bảo mật cao cấp với hệ thống chứng chỉ số nội bộ (Internal PKI), xác thực truy cập cổng 802.1X, truy cập từ xa phân quyền theo vai trò và giám sát an ninh liên tục.

### Yêu cầu kỹ thuật
- Phân vùng chặt chẽ: Internal, Core Servers, DMZ, IoT/Untrusted, Guest và Management Zone trên cụm tường lửa HA (Active/Standby) theo nguyên tắc Default-Deny cả Ingress lẫn Egress.
- Triển khai **Internal CA 2 tầng** (`step-ca`/OpenSSL), áp dụng HTTPS chuẩn và **mTLS** cho dịch vụ nội bộ, cùng **802.1X EAP-TLS (FreeRADIUS)** gán VLAN động tại tầng truy cập.
- Thiết kế Remote Access VPN phân quyền chi tiết theo nhóm vai trò kèm Jump Host quản trị.
- Thu thập Syslog, Flow telemetry và tích hợp IDS/IPS (Suricata) kèm kiểm chứng offline quy tắc lọc bằng Batfish hoặc kiểm toán bề mặt bằng Nmap.

### Deliverables
- Hồ sơ kiến trúc bảo mật, thiết kế PKI lifecycle và Zone/Conduit Flow Matrix.
- Cấu hình Firewall HA, RADIUS, Internal CA và kịch bản kiểm chứng tuân thủ.
- Báo cáo kiểm thử xâm nhập/kiểm toán bề mặt hợp lệ trong lab và Sổ tay vận hành ứng cứu sự cố (Operational & Incident Runbook).

---

## Project 04 — Deterministic & Secure Industrial (OT) Network

### Bài toán
Thiết kế mạng điều khiển công nghiệp cho dây chuyền gồm PLC, HMI, SCADA/Historian, thiết bị biên (Edge IPC) và kết nối báo cáo an toàn lên mạng IT doanh nghiệp.

### Yêu cầu kỹ thuật
- Phân tầng kiến trúc nghiêm ngặt theo **Purdue Model & IEC 62443** có vùng đệm **Industrial DMZ (Level 3.5)** cắt đứt mọi kết nối trực tiếp giữa IT và vùng PLC.
- Thiết kế mạng vòng dự phòng công nghiệp (MRP/RSTP tối ưu hoặc PRP mô phỏng) và đánh giá thời gian khôi phục liên kết dưới tải chu kỳ ngắn.
- Triển khai giao thức điều khiển/thu thập (Modbus TCP / OPC UA / MQTT over mTLS qua broker đặt tại IDMZ).
- Triển khai đồng bộ thời gian chính xác **IEEE 1588 PTP (`linuxptp`)** và đo sai lệch thời gian dưới tải nghẽn.
- Xây dựng cổng truy cập bảo trì từ xa an toàn cho kỹ sư/nhà thầu đi qua IDMZ Jump Host có giám sát phiên.

### Deliverables
- Sơ đồ kiến trúc mạng OT theo Purdue Model, danh mục tài sản (Asset Inventory) và ma trận giao tiếp Zones & Conduits.
- Cấu hình phân vùng tường lửa OT, cấu hình PTP và kết quả đo jitter/failover time.
- Hướng dẫn vận hành, bảo trì và quy trình thay đổi an toàn cho môi trường nhà máy.

---

## Project 05 — Autonomous Robot & Fleet Network Architecture

### Bài toán
Thiết kế, triển khai và nghiệm thu toàn diện hạ tầng mạng (cả trên thân robot lẫn hạ tầng kết nối) cho một hoặc một đội robot tự hành hoạt động xuyên qua khu vực trong nhà và ngoài trời.

### Các luồng dữ liệu bắt buộc phân tích & định lượng
1. Lệnh điều khiển / teleoperation và phản hồi trạng thái thời gian thực.
2. Lưu lượng khám phá và truyền dữ liệu của **ROS 2 (DDS hoặc Zenoh)**.
3. Luồng cảm biến tốc độ cao trên mạng **Onboard** (3D LiDAR, Camera, IMU, MCU điều khiển động cơ).
4. Luồng video giám sát nén gửi về trạm điều hành (Offboard).
5. Luồng hiệu chỉnh định vị vệ tinh **GNSS-RTK (NTRIP / RTCM 3.x)**.
6. Giao thức đồng bộ thời gian (**PTP** cho cảm biến Onboard, **chrony/NTP** giữa robot và hệ thống).
7. Kênh quản trị đội xe (Fleet Management), thu thập log/telemetry đệm cục bộ và SSH bảo trì từ xa.

### Yêu cầu thiết kế & Kiểm thử
1. Tách biệt hoàn toàn miền **Onboard** (IP chuẩn hóa cố định, firewall cô lập) và miền **Offboard / WireGuard Overlay**.
2. Lựa chọn và biện luận kỹ thuật cho lớp RMW (**Fast DDS Discovery Server**, **Cyclone DDS Unicast** hoặc **`rmw_zenoh` + Zenoh Router**), cấu hình ghim đúng interface và loại bỏ bão multicast trên Wi-Fi.
3. Thiết kế bảng ánh xạ ưu tiên xuyên suốt 3 lớp: **ROS 2 QoS Profile ↔ IP DSCP ↔ Linux `tc` / Wi-Fi WMM Access Category**, kèm tinh chỉnh Kernel UDP buffer và kiểm soát không cho phép raw point cloud đi ra sóng không dây.
4. Thiết kế và đo thời gian gián đoạn **Wi-Fi Roaming** giữa nhiều AP cũng như thời gian chuyển mạch **Multi-WAN Failover (Wi-Fi ↔ 4G/5G CGNAT) qua WireGuard Hub**.
5. Triển khai đồng bộ thời gian cảm biến (PTP/PPS) và chứng minh độ khớp `header.stamp` phục vụ SLAM.
6. Kiểm thử thực tế toàn bộ kịch bản **Fail-Safe & Self-Recovery** (rớt AP, mất Internet/NTRIP, mất Fleet Server, đứt cáp cảm biến Onboard) và chứng minh mạch dừng khẩn cấp (E-Stop/Safety) độc lập với mạng Wi-Fi.

### Deliverables
- Tài liệu kiến trúc mạng Robot (Onboard + Offboard + Cloud/VPN Hub) cùng bảng quy hoạch IP/VLAN.
- **Traffic Classification & End-to-End QoS Matrix** (ghi rõ Bandwidth, Max Latency, ROS 2 QoS, Port, DSCP, WMM AC và hành vi khi mất luồng).
- Bộ cấu hình thực tế: `nftables`, `tc`, WireGuard, `linuxptp`, `wpa_supplicant` và file cấu hình XML/JSON5 của DDS/Zenoh.
- Báo cáo đo kiểm định lượng (Roaming gap, Multi-WAN failover time, PTP offset, DDS/Zenoh discovery overhead, CPU/Bandwidth profile kèm file `.pcap`).
- Bảng phân tích **Failure-Mode & Effects Analysis (FMEA)** đã kiểm chứng thực nghiệm, Dashboard giám sát đội robot và Runbook vận hành hiện trường.

---

# PHẦN VIII — ĐÁNH GIÁ NĂNG LỰC

## 5. Thang đo năng lực kỹ thuật (L0–L5)

| Cấp độ | Định danh | Biểu hiện năng lực có thể kiểm chứng |
|---|---|---|
| **L0** | Awareness | Nhận biết đúng thuật ngữ, mục đích công nghệ và vị trí của nó trong kiến trúc tổng thể |
| **L1** | Foundation | Giải thích đúng nguyên lý hoạt động bên trong giao thức và đọc hiểu sơ đồ/cấu hình có sẵn |
| **L2** | Practitioner | Tự dựng được lab, cấu hình đúng theo tài liệu chuẩn và thu thập được dữ liệu đo kiểm cơ bản |
| **L3** | Independent Engineer | Tự thiết kế cho bài toán mới, triển khai không cần cầm tay chỉ việc và tự chẩn đoán/xử lý lỗi bằng bằng chứng |
| **L4** | Advanced Engineer | Tối ưu hiệu năng ở điều kiện biên, phân tích sâu các đánh đổi (trade-offs) và thiết kế hệ thống chịu lỗi phức tạp |
| **L5** | Principal / Architect | Định hình kiến trúc tổng thể đa miền, xây dựng tiêu chuẩn kỹ thuật và chiến lược vận hành dài hạn cho tổ chức |

## 6. Cơ cấu điểm đánh giá gợi ý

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

---

# PHẦN IX — TÀI LIỆU VÀ TIÊU CHUẨN THAM KHẢO

## 7. Khung chứng chỉ tham chiếu (không bắt buộc thi)

Các chứng chỉ quốc tế dưới đây hữu ích để đối chiếu phạm vi kiến thức theo từng chặng (năng lực thực chiến qua Portfolio Lab và Capstone vẫn là thước đo chính):

- **CompTIA Network+ / Cisco CCNA:** đối chiếu giai đoạn Foundation & Engineering cơ bản (`M01–M05`).
- **Cisco CCNP Enterprise (ENCOR / ENARSI):** đối chiếu phần Routing nâng cao, Multicast, QoS và Enterprise/SD-WAN (`M05`, `M09`, `M10`).
- **CWNA (Certified Wireless Network Administrator — CWNP):** chứng chỉ Wi-Fi trung lập hãng xuất sắc; **đặc biệt khuyến nghị** cho kỹ sư theo **Robotics Track** (`M06`).
- **CompTIA Security+ / ISA-IEC 62443 Cybersecurity Fundamentals:** đối chiếu nền tảng bảo mật IT và bảo mật công nghiệp OT (`M08`, `M11.5`).
- **Linux Foundation LFCS / AWS hoặc GCP Networking Specialty:** tham chiếu mở rộng cho mảng Linux Networking (`M07`) và Cloud/Hybrid VPC (`M09.5`).

## 8. Danh mục Tiêu chuẩn & RFC cốt lõi

### 8.1. Chuẩn IEEE & IEC

- **IEEE 802.3:** Họ chuẩn Ethernet có dây (gồm `802.3af/at/bt` PoE và `802.3br` Interspersing Express Traffic cho TSN preemption).
- **IEEE 802.1Q (2018/2022):** Chuẩn hợp nhất hiện hành cho VLAN, Bridging, MSTP, `802.1p` PCP và các cơ chế TSN đã gộp vào (`802.1Qbv` Time-Aware Shaper, `802.1Qbu` Frame Preemption…).
- **IEEE 802.1D-2004:** Chuẩn bridging lịch sử đã gộp RSTP (`802.1w` gốc); mọi phát triển mới hiện nay đều nằm trong `802.1Q`.
- **IEEE 802.1AX:** Link Aggregation / LACP (tách ra từ `802.3ad` cũ) và **IEEE 802.1AB** (LLDP).
- **IEEE 802.1X:** Port-Based Network Access Control.
- **IEEE 802.11:** Họ chuẩn Wireless LAN (các bản sửa đổi `k`, `v`, `r`, `w` đã được gộp vào bản chuẩn hợp nhất `802.11-2020` trở đi; tiếp nối bởi `802.11ax` và `802.11be`).
- **IEEE 1588 (PTP)**, **IEEE 802.1AS (gPTP)** và **IEEE 802.1CB (FRER)**.
- **IEC 62439-2 (MRP)**, **IEC 62439-3 (PRP & HSR)** và bộ tiêu chuẩn an ninh mạng công nghiệp **ISA/IEC 62443**.

### 8.2. RFC trọng tâm theo từng Module

| Module | Các RFC chính nên đọc trực tiếp phần cơ chế |
|---|---|
| **M02** | `791` (IPv4), `8200` (IPv6), **`9293` (TCP hợp nhất mới)**, `768` (UDP), **`9000` (QUIC)**, `826` (ARP), `792` / `4443` (ICMP / ICMPv6), `8201` (PMTUD IPv6), `1034` / `1035` (DNS) |
| **M03** | `4541` (Khuyến nghị triển khai cho IGMP và MLD Snooping switches) |
| **M04** | `1918` (Private IPv4), `6598` (CGNAT `100.64/10`), `3021` (`/31` P2P), `4632` (CIDR), `4291` & `5952` (IPv6 Addressing & Text Rep), `4861` (NDP), `4862` (SLAAC), `8415` (DHCPv6), `8305` (Happy Eyeballs v2), `5737` / `3849` (Documentation Prefixes) |
| **M05** | `2328` (OSPFv2), `5340` (OSPFv3), `4271` (BGP-4), `5880` (BFD), **`9568` (VRRPv3)**, `2236` / `3376` (IGMPv2/v3), `3810` (MLDv2), `7761` (PIM-SM), `4607` (SSM), `2474` (DSCP), `3246` (EF), `2597` (AF), `4594` (QoS Service Classes), **`8290` (`fq_codel`)** |
| **M06** | **`8325` (Ánh xạ chuẩn DSCP ↔ IEEE 802.11 User Priority / WMM)** |
| **M07** | `2131` (DHCPv4), `5905` (NTPv4) |
| **M08** | **`4890` (Khuyến nghị lọc ICMPv6 trên Firewall)**, `5280` (X.509 PKI Certificate & CRL), `8446` (TLS 1.3), `8555` (ACME) |
| **M09** | `7348` (VXLAN), `7432` (BGP MPLS-Based Ethernet VPN / EVPN), `7938` (Sử dụng BGP trong Data Center quy mô lớn) |
| **M12** | `6241` (NETCONF), `7950` (YANG 1.1), `8040` (RESTCONF) |

> [!TIP]
> Khi tra cứu trên RFC Editor, luôn kiểm tra dòng trạng thái siêu dữ liệu ở góc trên cùng (**Obsoleted by** / **Updated by**) để không đọc nhầm bản đặc tả đã lỗi thời.

## 9. Nguồn tài liệu chính thống

- RFC Editor: https://www.rfc-editor.org/
- Wireshark User's Guide & Sample Captures: https://www.wireshark.org/docs/
- Linux Kernel Networking Documentation: https://docs.kernel.org/networking/
- `nftables` Official Wiki: https://wiki.nftables.org/
- WireGuard Technical Whitepaper & Quickstart: https://www.wireguard.com/
- FRRouting User Guide: https://docs.frrouting.org/
- Containerlab Documentation: https://containerlab.dev/
- OPNsense Documentation: https://docs.opnsense.org/
- Cisco Networking Academy (NetAcad): https://www.netacad.com/
- CWNP (Wireless LAN Standards & Whitepapers): https://www.cwnp.com/
- NetBox Documentation: https://netboxlabs.com/docs/netbox/
- Ansible Network Automation Guide: https://docs.ansible.com/
- Batfish Network Validation: https://batfish.org/
- OpenConfig & `gnmic`: https://openconfig.net/ và https://gnmic.openconfig.net/
- Prometheus & Grafana Docs: https://prometheus.io/docs/ và https://grafana.com/docs/
- `linuxptp` Project: https://linuxptp.nwtime.org/
- ISA/IEC 62443 Overview: https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards
- ROS 2 Official Documentation (Networking & DDS/Zenoh Guides): https://docs.ros.org/
- eProsima Fast DDS Docs: https://fast-dds.docs.eprosima.com/
- Eclipse Cyclone DDS Docs: https://cyclonedds.io/docs/
- ROS 2 `rmw_zenoh`: https://github.com/ros2/rmw_zenoh

---

# PHẦN X — KẾ HOẠCH HỌC TẬP 40 TUẦN & CHECKLIST TIẾN ĐỘ

## 10. Lịch học chi tiết theo từng tuần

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

## 11. Checklist theo dõi tiến độ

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

---

# PHẦN XI — PHỤ LỤC THAM CHIẾU NHANH: ROBOTICS NETWORK BLUEPRINT & FIELD CHECKLIST

*(Phụ lục này tóm lược kiến trúc tham chiếu và bảng kiểm hiện trường để kỹ sư Robotics sử dụng nhanh khi khảo sát, thiết kế và nghiệm thu hệ thống thực tế; toàn bộ lý thuyết và bài lab chi tiết nằm ở `M13`.)*

## 12. Bản đồ phụ thuộc kiến thức cho Robotics Track

| Bài toán thực tế trên Robot | Nền tảng gốc bắt buộc phải nắm trước `M13` |
|---|---|
| Ngăn bão DDS discovery làm sập mạng LAN/Wi-Fi | `M03.5` (IGMP snooping/querier), `M05.4` (PIM/TTL), `M06.6` (Multicast basic rate), `M13.2` (Zenoh/Discovery Server) |
| Giữ độ trễ lệnh điều khiển ổn định khi video đang truyền nặng | `M03.5` (802.1p), `M05.5` (DSCP & `fq_codel`/`cake`), `M06.6` (RFC 8325 WMM `AC_VO`), `M07.2` (`tc`) |
| Robot di chuyển qua nhiều khoang nhà xưởng không khựng lại | `M06.3–6.4` (Cell overlap `-67 dBm`, `802.11k/v/r`, tắt Power Save) & `M06.7` (Đo UDP sequence-number) |
| Chuyển mạch không đứt phiên từ sân Wi-Fi ra đường 4G/5G CGNAT | `M04.5` (CGNAT), `M07.2–7.3` (Policy routing, WireGuard roaming, MSS Clamping), `M09.5` (Cloud VPN Hub) |
| Bản đồ 3D LiDAR-IMU không bị méo khi robot xoay nhanh | `M07.1` (`chrony`), `M11.3` (`linuxptp`, hardware timestamping `ethtool -T`), `M13.3` (PPS + PTP Grandmaster) |

### 12.1. Bảng tham chiếu phân lớp lưu lượng chuẩn (Reference QoS & Transport Blueprint)

| Nhóm luồng dữ liệu | Giao thức gợi ý | Hướng truyền | Gợi ý DSCP → WMM AC | ROS 2 QoS gợi ý | Lưu ý thiết kế cốt lõi |
|---|---|---|---|---|---|
| **Command / Teleop & Heartbeat** | Zenoh / DDS UDP nhỏ | Hai chiều | `EF (46)` → `AC_VO` | `BEST_EFFORT` hoặc `RELIABLE` (`depth=1..5`), gắn `DEADLINE` & `LIVELINESS` | Gói nhỏ dưới MTU; tuyệt đối không để chung hàng đợi với video/logs |
| **RTK Correction (NTRIP/RTCM)** | NTRIP (TCP) / Zenoh | Hạ tầng → Robot | `CS4 / AF41` → `AC_VI` | N/A (hoặc `RELIABLE` `depth=1` nếu bọc qua ROS) | Băng thông chỉ ~15 kbps nhưng nhạy đứt quãng; theo dõi chặt Age of Correction |
| **Robot Pose & Core Telemetry** | Zenoh / DDS / MQTT-mTLS | Robot → Hạ tầng | `AF21` → `AC_BE` (hoặc `AC_VI`) | `BEST_EFFORT` (`VOLATILE`, `depth=1`) cho tần số cao; `RELIABLE` cho sự kiện trạng thái | Luôn lấy mẫu mới nhất, không xếp hàng phát lại trạng thái vị trí đã cũ |
| **Operator Video Stream** | WebRTC / RTSP (H.264/265) | Robot → Hạ tầng | `AF41 / CS4` → `AC_VI` | N/A (nên tách khỏi DDS, dùng pipeline nén chuyên dụng) | Bật adaptive bitrate theo băng thông khả dụng; không gửi ảnh raw qua Wi-Fi |
| **Onboard Raw LiDAR / Camera** | UDP / GigE / DDS SHM | Chỉ **Onboard** | Nội bộ switch Onboard (`1G+`) | `BEST_EFFORT` + Zero-Copy / Shared Memory trên cùng IPC | **Chặn bằng `nftables` không cho đi ra `wlan0`/`wwan0`/`wg0`** |
| **Diagnostics, Bag Upload & OTA** | HTTPS / rsync / S3 qua `wg0` | Hai chiều | `CS1 (Scavenger)` → `AC_BK` | N/A | Giới hạn trần tốc độ phát lên (`tc` shaping) để không gây bufferbloat cho robot |

### 12.2. Checklist 10 điểm nghiệm thu hiện trường trước khi cho Robot chạy thật

1. [ ] **Cô lập Onboard:** Bảng IP Onboard đã tách hoàn toàn khỏi mạng khách hàng; rút cáp/tắt Wi-Fi không làm ảnh hưởng bất kỳ giao tiếp nào giữa Compute — LiDAR — MCU.
2. [ ] **Khóa Multicast không dây:** Đã xác nhận bằng `tcpdump -i wlan0` không có bão multicast SPDP/mDNS hay raw sensor topic rò rỉ ra sóng Wi-Fi.
3. [ ] **Tắt Wi-Fi Power Save & Kiểm tra Antenna:** `iw dev <if> get power_save` trả về `off`; dây pigtail ăng-ten ngoài vặn chặt, không bị che chắn bởi khung kim loại của robot.
4. [ ] **Nghiệm thu Roaming theo tuyến chạy:** Đã đẩy robot đi hết toàn bộ lộ trình biên; RSSI luôn `≥ -67 dBm`, SNR `≥ 25 dB` và max roaming gap đo bằng UDP sequence-number nằm dưới ngưỡng timeout điều khiển.
5. [ ] **Nghiệm thu MTU/MSS trên VPN:** `ping -M do` và tải file lớn/stream qua `wg0` trên cả Wi-Fi lẫn 4G/5G hoạt động mượt, không treo phiên TCP.
6. [ ] **Kiểm tra bộ đệm Kernel:** `nstat -az | grep -iE 'RcvbufErrors|ReasmFails'` giữ nguyên bằng `0` khi toàn bộ cảm biến Onboard chạy tối đa tần số.
7. [ ] **Nghiệm thu đồng bộ thời gian:** `pmc` / `ptp4l` trên máy tính robot báo `MASTER` (Grandmaster), từng cảm biến báo `SLAVE` và khóa ổn định (kiểm ở phía cảm biến bằng `pmc` hoặc công cụ của hãng; offset trong ngưỡng yêu cầu); `chronyc tracking` đồng bộ chuẩn.
8. [ ] **Kiểm chứng E-Stop độc lập:** Ngắt hoàn toàn Wi-Fi + rút SIM 4G, nút E-Stop vật lý và cảm biến an toàn cục bộ vẫn dừng robot tức thì theo đúng thiết kế an toàn.
9. [ ] **Nghiệm thu Fail-Safe phần mềm:** Tắt AP hoặc chặn cổng VPN Hub khi robot đang di chuyển ở tốc độ thử nghiệm an toàn → robot chuyển trạng thái giảm tốc/dừng an toàn đúng kịch bản FMEA, không lao tự do theo vận tốc cuối cùng (`cmd_vel` latch bug!).
10. [ ] **Nghiệm thu Self-Recovery:** Bật lại AP/VPN Hub → robot tự động nối lại đường hầm, khôi phục phiên truyền thông và báo cáo trạng thái về Fleet Server trong thời gian cam kết mà không cần can thiệp tay.

---

# 13. Kết luận

**Network Infrastructure Master Curriculum v1.2** hướng đến hình mẫu một Kỹ sư Hạ tầng Mạng toàn diện: nắm vững giao thức đến từng bit trong bản chụp gói tin, làm chủ nền tảng Linux và bảo mật hiện đại, kết nối thông suốt từ tủ rack On-Premises lên Cloud VPC, tự động hóa vận hành bằng mã nguồn và đủ chiều sâu để giải quyết các bài toán khắt khe nhất của mạng công nghiệp lẫn robot tự hành.

**Nguyên tắc cốt lõi xuyên suốt khóa học:** Một Network Engineer giỏi không dừng lại ở câu nói *"ping thông rồi"*. Họ thiết kế nên những hệ thống **có thể đo lường định lượng, dự đoán được hành vi dưới tải nghẽn, mở rộng có trật tự, phòng thủ chặt chẽ và tự phục hồi an toàn khi lỗi chắc chắn xảy ra**.
