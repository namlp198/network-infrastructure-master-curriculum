# NETWORK INFRASTRUCTURE MASTER CURRICULUM
## Chương trình đào tạo Network Engineering & Infrastructure từ nền tảng đến chuyên sâu

- **Phiên bản:** 1.1
- **Định hướng:** Network Engineering, Enterprise Infrastructure, Industrial Networking và Robotics Networking
- **Thời lượng tham khảo:** 34 tuần học chính (M00–M13) + 4 tuần Capstone = 38 tuần
- **Phương pháp:** Theory → Deep Dive → Implementation → Troubleshooting → Engineering Project

### Thay đổi so với v1.0

| Nhóm | Thay đổi |
|---|---|
| Sửa lỗi | Thống nhất thời lượng giữa phần đầu, bảng giai đoạn và lịch tuần |
| Sửa lỗi | 802.11k là *Radio Resource Measurement* (không phải Radio Resource Management) |
| Sửa lỗi | Cập nhật quan hệ chuẩn: RSTP gộp vào 802.1D-2004; MSTP và bridging nằm trong 802.1Q; 802.1Qbv/Qbu/CB đã gộp vào 802.1Q-2018/2022; Qbu đi cùng IEEE 802.3br |
| Sửa lỗi | Chuyển PoE từ "Discovery và access control" sang Physical transmission |
| Thứ tự học | Thêm **M00 — Lab Setup & Core Tooling** (Wireshark, tcpdump, iperf3, iproute2) trước M01 |
| Thứ tự học | Lab DHCP của M04 chỉ dùng DHCP có sẵn trên router/firewall; DHCP server đầy đủ ở M07 |
| Thứ tự học | Tách phạm vi: M07 = cơ chế trên Linux (nftables, WireGuard); M08 = chính sách và kiến trúc bảo mật; M09 = VPN/WAN quy mô nhiều site |
| Thứ tự học | IPv6 được đưa vào song song với IPv4 ở routing, firewall, troubleshooting |
| Nội dung mới | **Multicast**: IGMP/MLD snooping (M03), multicast routing PIM/SSM (M05), multicast trên Wi-Fi (M06) |
| Nội dung mới | **QoS**: 802.1p/PCP (M03), DSCP/PHB/queuing/shaping (M05), WMM (M06), `tc` + fq_codel/cake (M07) |
| Nội dung mới | **M13 — Robotics & Autonomous Systems Networking**: ROS 2 RMW/DDS/Zenoh, onboard network, PTP cho sensor, cellular + RTK/NTRIP, remote access |
| Cấu trúc | Chia nội dung thành **Core / Elective / Robotics track** để giảm quá tải |
| Cấu trúc | Gắn mức năng lực mục tiêu (L0–L5) cho từng module |
| Cập nhật | M12: thay trọng tâm OpenDaylight/ONOS bằng NetBox/Nautobot, gNMI/OpenConfig, Batfish, Containerlab |
| Cập nhật | Bổ sung yêu cầu phần cứng cụ thể (monitor-mode Wi-Fi adapter, AP hỗ trợ k/v/r, NIC có hardware timestamping), RFC chính theo module, CWNA |

---

## 1. Mục tiêu chương trình

Chương trình được thiết kế để xây dựng năng lực hiểu, thiết kế, triển khai, vận hành, bảo mật và xử lý sự cố hạ tầng mạng. Trọng tâm không chỉ là ghi nhớ lệnh cấu hình thiết bị mà là hiểu nguyên lý giao thức, luồng dữ liệu, giới hạn kỹ thuật và cách kiểm chứng hệ thống bằng dữ liệu thực tế.

Sau chương trình, người học có thể:

1. Giải thích kiến trúc mạng máy tính và quá trình đóng gói/giải đóng gói dữ liệu.
2. Phân tích Ethernet, TCP/IP, DNS, DHCP, ARP, ICMP, TCP và UDP.
3. Thiết kế địa chỉ IP, subnet, VLAN và routing cho hệ thống nhiều phân đoạn.
4. Cấu hình và vận hành switch, router, access point và firewall.
5. Thiết kế mạng LAN, WLAN, WAN, VPN và hạ tầng doanh nghiệp.
6. Quản trị dịch vụ mạng trên Linux.
7. Thiết kế bảo mật, phân vùng mạng, kiểm soát truy cập và truy cập từ xa.
8. Giám sát hiệu năng, phân tích packet và xử lý sự cố có phương pháp.
9. Hiểu mạng công nghiệp, giao thức OT, đồng bộ thời gian và yêu cầu truyền thông thời gian thực.
10. Tự động hóa kiểm tra, cấu hình, backup và giám sát hạ tầng mạng.
11. Thiết kế mạng ổn định cho robot tự hành, hệ thống IoT và thiết bị di động.

## 2. Nguyên tắc học tập

Mỗi chủ đề cần được học theo năm lớp:

1. **Theory:** Khái niệm, thuật ngữ, mô hình và nguyên lý.
2. **Deep Dive:** Cơ chế hoạt động bên trong giao thức hoặc thiết bị.
3. **Implementation:** Cấu hình, lập trình và triển khai.
4. **Troubleshooting:** Tạo lỗi có chủ đích, thu thập bằng chứng và xác định nguyên nhân gốc.
5. **Engineering Project:** Áp dụng kiến thức vào một hệ thống có yêu cầu kỹ thuật cụ thể.

### Tiêu chí học

- Không chỉ học thuộc lệnh; phải giải thích được tác dụng và hệ quả của từng cấu hình.
- Mọi bài lab cần có sơ đồ topology, IP plan, cấu hình, kết quả kiểm thử và ghi chú lỗi.
- Khi kiểm tra mạng, phân biệt rõ link status, connectivity, throughput, latency, jitter và packet loss.
- Ưu tiên tiêu chuẩn mở, tài liệu nhà sản xuất và RFC.
- Thực hành trong lab cô lập; không quét hoặc kiểm thử hệ thống không có quyền.
- Mọi bài lab có IP plan đều cần cả IPv4 và IPv6 trừ khi ghi rõ lý do bỏ IPv6.
- Ví dụ trong tài liệu dùng dải địa chỉ dành cho tài liệu: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` (RFC 5737) và `2001:db8::/32` (RFC 3849); lab thật dùng dải private (RFC 1918) hoặc ULA `fd00::/8`.

### Phân loại nội dung

| Nhãn | Ý nghĩa |
|---|---|
| **[Core]** | Bắt buộc với mọi người học |
| **[Elective]** | Tự chọn, học sâu khi công việc cần (BGP nâng cao, VXLAN/EVPN, Kubernetes, SDN controller) |
| **[Robotics]** | Bắt buộc với robotics track, tự chọn với track enterprise |

Mục không gắn nhãn được hiểu là **[Core]**.

---

# PHẦN I — CURRICULUM STRUCTURE

## 3. Cấu trúc 5 cấp độ, 14 module

| Level | Tên cấp độ | Module | Năng lực đầu ra |
|---|---|---|---|
| 0 | Lab & Tooling | M00 | Dựng lab, dùng thành thạo công cụ đo và bắt packet |
| 1 | Network Foundation | M01–M03 | Hiểu nền tảng, Ethernet, switching, multicast L2 |
| 2 | Network Engineering | M04–M06 | Thiết kế IP, routing, multicast, QoS và Wi-Fi |
| 3 | Network Infrastructure | M07–M09 | Xây dựng dịch vụ, bảo mật, enterprise/WAN/DC |
| 4 | Advanced Network Engineering | M10–M13 | Troubleshooting, OT, automation và robotics networking |

### Lộ trình thời gian tham khảo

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

### Mức năng lực mục tiêu theo module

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

---

# PHẦN II — LEVEL 0 & LEVEL 1: LAB SETUP VÀ NETWORK FOUNDATION

## M00. Lab Setup & Core Tooling

### Mục tiêu

Dựng môi trường lab và dùng thành thạo các công cụ đo, bắt và đọc packet trước khi học giao thức. Mọi module sau đều dựa vào các công cụ này để thu thập bằng chứng.

### 0.1. Môi trường lab

- Cài đặt máy host Linux (Ubuntu LTS) và một hypervisor hoặc Containerlab.
- Network namespace làm "máy ảo siêu nhẹ" cho lab nhỏ.
- Quy ước thư mục lab theo mục 4.3 (README, ip-plan, configs, captures…).
- Git cho cấu hình và kết quả lab.
- Quy tắc lab cô lập: không nối lab vào mạng công ty hoặc Internet khi chưa có firewall.

### 0.2. Công cụ quan sát

- `iproute2`: `ip link`, `ip addr`, `ip route`, `ip neigh`, `ip -s link`.
- `ss -tuanp`.
- `ethtool` và `ethtool -S` (counters), `ethtool -T` (khả năng timestamping).
- Wireshark: capture filter (BPF) và display filter, coloring rules, Follow Stream, Statistics → Conversations/IO Graph, Expert Info.
- `tcpdump`: `-i`, `-nn`, `-e`, `-w/-r`, ring buffer (`-C`, `-W`), lọc theo host/port/proto/VLAN.
- Vị trí capture: trên endpoint, port mirror (SPAN), network tap; hiểu capture ở đâu thì thấy được gì.

### 0.3. Công cụ đo

- `ping`, `ping -M do -s` (kiểm tra MTU).
- `traceroute`, `tracepath`, `mtr`.
- `iperf3` TCP/UDP, `-R`, `-P`, `-b`, `--get-server-output`.
- `dig` / `drill` cho DNS.
- Ghi kết quả đo vào `results.md` kèm điều kiện đo (thời điểm, topology, tải nền).

### Bài lab

1. Dựng 3 network namespace nối qua Linux bridge, gán IPv4 + IPv6.
2. Ping giữa các namespace và capture bằng `tcpdump -e` để thấy cả MAC.
3. Mở file capture trong Wireshark, dùng display filter `icmp || icmpv6 || arp`.
4. Chạy `iperf3` TCP và UDP, lưu output JSON (`-J`).
5. Tạo repo Git cho chuỗi lab, commit lab đầu tiên đủ 8 file theo mục 4.3.

### Tiêu chí hoàn thành

- Bắt được packet đúng vị trí và lọc được theo yêu cầu.
- Phân biệt capture filter và display filter.
- Đo được throughput/RTT và ghi lại điều kiện đo.
- Có repo lab đúng cấu trúc.

---

## M01. Computer Networking Fundamentals

### Mục tiêu

Hiểu mạng máy tính là gì, các thành phần cấu thành, cách thiết bị kết nối và những đại lượng dùng để đánh giá chất lượng truyền thông.

### 1.1. Network concepts

- Computer network và communication system.
- LAN, WLAN, WAN, MAN, PAN.
- Intranet, Extranet, Internet.
- Client-server và peer-to-peer.
- Network node, host, endpoint.
- Network topology: star, bus, ring, mesh, tree, hybrid.
- Physical topology và logical topology.
- Unicast, broadcast, multicast, anycast.
- Connection-oriented và connectionless communication.

### 1.2. Network devices

- NIC / Network Interface Card.
- Repeater, hub, bridge, switch.
- Router, gateway, firewall.
- Wireless Access Point và wireless controller.
- Modem, media converter.
- Load balancer.
- Network tap và packet broker.

### 1.3. Physical transmission

- Copper Ethernet: twisted pair, UTP/STP.
- Cat5e, Cat6, Cat6A và giới hạn truyền dẫn.
- Fiber optic: single-mode và multi-mode.
- SFP, SFP+, SFP28, QSFP.
- Wavelength, connector, transceiver.
- Electrical signal và optical signal.
- EMI, grounding, shielding và cáp công nghiệp.
- PoE (802.3af), PoE+ (802.3at), PoE++ (802.3bt): power budget, class, tổn hao trên cáp.

### 1.4. Performance fundamentals

- Bandwidth và throughput.
- Goodput.
- Latency và round-trip time.
- Jitter.
- Packet loss.
- Availability và reliability.
- Full duplex và half duplex.
- Oversubscription.
- Bottleneck và congestion.

### Bài lab

1. Dựng LAN đơn giản giữa hai máy tính qua switch.
2. Kiểm tra tốc độ link và duplex.
3. Dùng `ping` kiểm tra kết nối.
4. Dùng `iperf3` đo TCP throughput và UDP jitter/loss.
5. Quan sát Ethernet frame bằng Wireshark.
6. So sánh kết quả giữa kết nối dây và Wi-Fi.

### Tiêu chí hoàn thành

- Phân biệt được bandwidth, throughput, latency, jitter và packet loss.
- Vẽ được topology vật lý và logic cho một LAN nhỏ.
- Giải thích được vai trò của switch, router, AP và firewall.
- Đọc được các thông số cơ bản của cáp và transceiver.

---

## M02. OSI & TCP/IP Protocol Architecture

### Mục tiêu

Hiểu mô hình phân lớp, chức năng của từng tầng và cách dữ liệu đi từ ứng dụng nguồn đến ứng dụng đích.

### 2.1. OSI model

| Layer | Tên | Trọng tâm |
|---|---|---|
| 7 | Application | Giao thức ứng dụng |
| 6 | Presentation | Biểu diễn, mã hóa dữ liệu |
| 5 | Session | Quản lý phiên |
| 4 | Transport | TCP, UDP, port |
| 3 | Network | IP, routing |
| 2 | Data Link | Ethernet, MAC, VLAN |
| 1 | Physical | Tín hiệu và môi trường truyền |

### 2.2. TCP/IP model

- Link layer.
- Internet layer.
- Transport layer.
- Application layer.
- Ánh xạ giữa TCP/IP và OSI.
- Encapsulation và decapsulation.
- PDU: frame, packet, segment, data.
- Header, payload và trailer.

### 2.3. Ethernet và ARP

- Ethernet frame format.
- Source MAC và destination MAC.
- EtherType.
- MAC address format.
- Unicast, multicast và broadcast MAC.
- ARP request/reply.
- ARP cache.
- Gratuitous ARP.
- ARP spoofing ở góc độ nhận diện và phòng vệ.

### 2.4. Internet Protocol

- IPv4 header.
- IPv6 header và address types.
- TTL và Hop Limit.
- Protocol field / Next Header.
- ICMP và ICMPv6.
- Fragmentation và Path MTU Discovery.
- MTU, MSS và jumbo frame.
- Private/public address.

### 2.5. Transport layer

- TCP segment structure.
- UDP datagram structure.
- Port và socket.
- TCP three-way handshake.
- TCP connection termination.
- Sequence number và acknowledgment.
- Flow control và receive window.
- Congestion control ở mức khái niệm.
- Retransmission, timeout và duplicate ACK.
- UDP use cases.
- TCP và UDP trade-offs.

### 2.6. Application protocols

- DNS.
- DHCP.
- HTTP và HTTPS.
- SSH.
- SMTP, IMAP và POP3 ở mức kiến trúc.
- NTP.
- SNMP.
- MQTT.
- TLS và certificate fundamentals.

### Bài lab

1. Bắt và phân tích ARP request/reply.
2. Phân tích TCP three-way handshake trong Wireshark.
3. Quan sát DNS query và response.
4. So sánh TCP và UDP bằng `iperf3`.
5. Quan sát ICMP và TTL bằng `ping`/`traceroute`.
6. Viết TCP client/server đơn giản bằng Python.
7. Dùng `tcpdump` lọc packet theo host, port và protocol.

### Tiêu chí hoàn thành

- Giải thích được encapsulation qua các tầng.
- Đọc được các trường quan trọng trong Ethernet, IP, TCP và UDP header.
- Phân tích được một phiên TCP bằng Wireshark.
- Giải thích được DNS resolution và vai trò của ARP.

---

## M03. Ethernet, Switching & VLAN

### Mục tiêu

Thiết kế và quản trị LAN có nhiều switch, nhiều VLAN và có dự phòng lớp 2.

### 3.1. Ethernet switching

- IEEE 802.3 overview.
- MAC address learning.
- MAC address table / CAM table.
- Frame forwarding và filtering.
- Unknown unicast flooding.
- Broadcast domain.
- Collision domain.
- Store-and-forward và cut-through switching.
- Auto-negotiation và speed/duplex mismatch.

### 3.2. VLAN

- VLAN concept.
- Access port.
- Trunk port.
- IEEE 802.1Q tag.
- Native VLAN.
- VLAN ID.
- Voice VLAN.
- Management VLAN.
- VLAN design và segmentation.
- Inter-VLAN routing.

### 3.3. Loop prevention và redundancy

- Switching loop.
- Broadcast storm.
- Spanning Tree Protocol (802.1D gốc).
- RSTP (802.1w, đã gộp vào 802.1D-2004) và MSTP (802.1s, nay nằm trong 802.1Q).
- Root bridge và path cost.
- Port roles và port states.
- BPDU Guard, Root Guard, Loop Guard.
- Link Aggregation.
- LACP – IEEE 802.1AX.
- Multi-chassis link aggregation ở mức kiến trúc.

### 3.4. Discovery và access control

- LLDP.
- CDP.
- Port security.
- DHCP snooping.
- Dynamic ARP Inspection.
- IP Source Guard.
- Storm control.
- RA Guard và DHCPv6 Guard cho IPv6.

### 3.5. Multicast và QoS ở Layer 2

- Multicast MAC: ánh xạ IPv4 `01:00:5e` và IPv6 `33:33`; vì sao 32 group IPv4 dùng chung một MAC.
- Switch mặc định flood multicast như broadcast.
- IGMP snooping (RFC 4541) và MLD snooping.
- IGMP querier: snooping không hoạt động ổn định nếu VLAN không có querier.
- Mrouter port.
- Hệ quả của multicast flood trên VLAN có AP Wi-Fi.
- 802.1p / PCP (3 bit trong 802.1Q tag) và trust boundary.
- Hàng đợi trên switch: số queue, ánh xạ PCP → queue.

### Bài lab

1. Tạo 3 VLAN trên switch managed hoặc môi trường mô phỏng.
2. Cấu hình access port và trunk port.
3. Kiểm tra VLAN tag bằng Wireshark.
4. Cấu hình inter-VLAN routing.
5. Tạo switching loop trong lab cô lập và quan sát STP.
6. Cấu hình LACP giữa hai switch nếu thiết bị hỗ trợ.
7. Kiểm tra LLDP neighbor.
8. Gửi multicast (ví dụ iperf2 `iperf -s -u -B 239.1.1.1` ở receiver, `iperf -c 239.1.1.1 -u -T 4` ở sender; iperf3 không hỗ trợ multicast) và quan sát flood trên mọi port khi tắt IGMP snooping.
9. Bật IGMP snooping + querier, kiểm tra multicast chỉ còn đến port có receiver.
10. Đánh dấu PCP trên Linux VLAN interface (`egress-qos-map`) và kiểm tra tag bằng Wireshark.

### Tiêu chí hoàn thành

- Thiết kế được VLAN plan hợp lý.
- Phân biệt access và trunk.
- Giải thích được STP ngăn loop như thế nào.
- Phân tích được MAC table và luồng frame qua switch.
- Giải thích được vì sao IGMP snooping cần querier.

---

# PHẦN III — LEVEL 2: NETWORK ENGINEERING

## M04. IP Addressing & Subnetting

### Mục tiêu

Thiết kế hệ thống địa chỉ IP có cấu trúc, không trùng lặp, dễ mở rộng và dễ vận hành.

### 4.1. Number systems

- Binary, decimal và hexadecimal.
- Bit, byte, octet.
- Chuyển đổi địa chỉ IPv4 giữa decimal và binary.
- Bitwise AND và subnet mask.

### 4.2. IPv4 addressing

- IPv4 address structure.
- Network ID và host ID.
- Subnet mask.
- Network address và broadcast address.
- Usable host range.
- Private address ranges.
- Public IP.
- Loopback và link-local.
- APIPA.
- CIDR notation.

### 4.3. Subnetting

- Fixed-length subnet mask.
- VLSM.
- Supernetting và route summarization.
- Subnet planning.
- Address allocation.
- Point-to-point subnet.
- Subnet dành cho infrastructure, server, client, IoT và guest.

### 4.4. IPv6

- IPv6 address format.
- Global unicast.
- Link-local.
- Unique local.
- Multicast và anycast.
- SLAAC.
- DHCPv6.
- Neighbor Discovery Protocol.
- Router Advertisement.
- IPv6 routing fundamentals.
- Dual stack và transition mechanisms.

### 4.5. NAT

- Static NAT.
- Dynamic NAT.
- PAT / NAT overload.
- Source NAT và destination NAT.
- Port forwarding.
- NAT limitations.
- NAT và end-to-end connectivity.

### Bài lab

1. Tính subnet bằng tay và kiểm tra bằng công cụ.
2. Thiết kế IP plan cho doanh nghiệp 500 thiết bị.
3. Thiết kế VLSM cho nhiều phòng ban.
4. Cấu hình DHCP scope theo từng VLAN bằng DHCP server tích hợp của router/firewall lab (DHCP server Linux và DHCP relay học ở M07).
5. Cấu hình NAT/PAT trên router hoặc firewall lab.
6. Dựng IPv6 dual-stack.
7. Kiểm tra IPv6 Neighbor Discovery.

### Tiêu chí hoàn thành

- Tính subnet chính xác.
- Thiết kế IP plan có quy tắc đặt tên và dự phòng mở rộng.
- Phân biệt được NAT, PAT và routing.
- Hiểu được cơ chế cơ bản của IPv6.

---

## M05. Routing, Multicast & QoS

### Mục tiêu

Hiểu cách router chuyển tiếp packet giữa các subnet, triển khai routing tĩnh, động, dự phòng; định tuyến multicast qua nhiều subnet và phân loại, ưu tiên traffic bằng QoS.

### 5.1. Routing fundamentals

- Router forwarding process.
- Routing table.
- Longest Prefix Match.
- Connected route.
- Static route.
- Default route.
- Administrative distance / route preference.
- Metric.
- Recursive next-hop lookup.
- Control plane và data plane.

### 5.2. Dynamic routing

- Routing protocol concepts.
- Distance vector và link state.
- RIP – mục tiêu tìm hiểu lịch sử và nguyên lý.
- OSPF.
- OSPF areas.
- Router ID.
- Neighbor adjacency.
- DR/BDR.
- Cost và SPF.
- Route redistribution.
- IS-IS overview.
- EIGRP overview, phụ thuộc nền tảng thiết bị.

### 5.3. BGP

**[Core]** — mức khái niệm, 1 lab eBGP đơn giản:

- Autonomous System.
- eBGP và iBGP.
- BGP peering.
- Prefix advertisement.
- Internet routing architecture.

**[Elective]** — học sâu khi làm WAN/DC:

- Path attributes và route selection đầy đủ.
- Route policy, prefix-list, route-map.
- BGP security concepts: prefix filtering, RPKI.
- BGP làm underlay cho data center (liên kết M09).

### 5.4. Redundancy và advanced routing

- First Hop Redundancy Protocol.
- VRRP.
- HSRP/GLBP theo nền tảng hỗ trợ.
- ECMP.
- Policy-Based Routing.
- Route tracking.
- Failover.
- GRE tunnel.
- IPsec tunnel concepts.
- IPv6 routing và OSPFv3.
- BFD (Bidirectional Forwarding Detection) để rút ngắn thời gian phát hiện lỗi.

### 5.5. IP Multicast

- Multicast address: IPv4 `224.0.0.0/4`, link-local `224.0.0.0/24`, administratively scoped `239.0.0.0/8`; IPv6 `ff00::/8` và scope field.
- TTL / Hop Limit và phạm vi lan truyền multicast.
- IGMPv2 (RFC 2236), IGMPv3 (RFC 3376), MLDv2 (RFC 3810).
- Any-Source Multicast (ASM) và Source-Specific Multicast (SSM, RFC 4607).
- PIM-SM (RFC 7761): RP, shared tree, shortest-path tree.
- RPF check và lỗi do routing bất đối xứng.
- Multicast qua NAT, firewall và VPN: vì sao thường không đi qua được.
- Lựa chọn thay thế khi không route được multicast: chuyển sang unicast, relay/proxy, discovery server.
- Liên hệ thực tế: mDNS, SSDP, DDS discovery, video streaming.

### 5.6. QoS Engineering

- Vì sao cần QoS: QoS không tạo thêm băng thông, chỉ quyết định ai chịu thiệt khi nghẽn.
- Mô hình IntServ và DiffServ.
- DSCP (RFC 2474) và các PHB: EF (RFC 3246), AF (RFC 2597), CS, Default/BE.
- Bảng service class tham chiếu RFC 4594.
- Classification và marking; trust boundary; re-marking tại biên.
- Queuing: FIFO, priority queue, weighted fair queuing, strict priority và nguy cơ starvation.
- Policing và shaping; token bucket.
- Congestion avoidance: tail drop, RED/WRED, ECN.
- Active Queue Management: CoDel, fq_codel (RFC 8290), CAKE; bufferbloat.
- QoS end-to-end: marking phải được giữ hoặc ánh xạ lại qua switch, router, Wi-Fi, VPN tunnel.
- Đo hiệu quả QoS: so sánh latency/jitter/loss của từng class dưới tải nghẽn có chủ đích.

### Bài lab

1. Cấu hình static và default route (IPv4 và IPv6).
2. Dựng topology 3 router và nhiều subnet (FRRouting trên Containerlab hoặc thiết bị thật).
3. Cấu hình OSPFv2 và OSPFv3 single-area.
4. Mở rộng OSPF multi-area.
5. Quan sát neighbor state và routing table.
6. Mô phỏng mất một đường truyền và đo thời gian hội tụ, có và không có BFD.
7. Dựng eBGP lab giữa hai AS riêng trong môi trường mô phỏng.
8. **[Elective]** Kiểm tra route filtering và route policy.
9. Dựng PIM-SM trên FRRouting (`pimd`) giữa 2 subnet; gửi multicast từ subnet A và nhận ở subnet B.
10. Phá RPF có chủ đích (route bất đối xứng) và chẩn đoán vì sao receiver không nhận được.
11. Đánh dấu DSCP trên Linux (`nftables` hoặc `iptables -j DSCP`), kiểm tra bằng Wireshark.
12. Tạo nghẽn trên link 10 Mbit/s (`tc` shaping), chạy đồng thời luồng "command" (UDP nhỏ, EF) và luồng bulk (TCP, BE); đo latency/jitter/loss trước và sau khi áp dụng priority queue.
13. So sánh bufferbloat giữa `pfifo` và `fq_codel` / `cake` bằng ping trong lúc tải nặng.

### Tiêu chí hoàn thành

- Đọc và giải thích routing table.
- Chẩn đoán được lỗi route, next-hop và subnet mask.
- Triển khai được OSPF cơ bản cho IPv4 và IPv6.
- Giải thích được mục đích của BGP và FHRP.
- Giải thích được RPF và vì sao multicast khó đi qua NAT/VPN.
- Thiết kế được bảng class QoS (traffic → DSCP → queue) và chứng minh hiệu quả bằng số đo.

---

## M06. Wireless Networking (Wi-Fi)

### Mục tiêu

Thiết kế WLAN có vùng phủ, dung lượng, roaming và bảo mật phù hợp với thiết bị cố định lẫn thiết bị di động.

### 6.1. RF fundamentals

- Frequency và wavelength.
- 2.4 GHz, 5 GHz và 6 GHz.
- Channel và channel width.
- RSSI.
- SNR.
- Noise floor.
- dBm và dBi.
- EIRP.
- Antenna gain.
- Omnidirectional và directional antenna.
- Polarization.
- Multipath và fading.
- Fresnel zone.
- Co-channel và adjacent-channel interference.
- Link budget cơ bản.

### 6.2. IEEE 802.11

- 802.11a/b/g/n/ac/ax/be.
- Wi-Fi 4/5/6/6E/7.
- CSMA/CA.
- OFDM và OFDMA.
- MIMO và MU-MIMO.
- Beamforming.
- Spatial streams.
- BSS, ESS và SSID.
- Beacon, probe, authentication và association.
- Airtime utilization.
- Hidden node và exposed node.

### 6.3. WLAN architecture

- Standalone AP.
- Controller-based WLAN.
- Centralized và distributed management.
- CAPWAP overview.
- Mesh Wi-Fi.
- Wireless bridge.
- Point-to-point và point-to-multipoint.
- Outdoor AP deployment.
- Backhaul design.
- Channel planning.
- Capacity planning.
- Site survey và heatmap.

### 6.4. Roaming

- Basic roaming process.
- 802.11k – Radio Resource Measurement (neighbor report).
- 802.11v – Wireless Network Management (trong đó có BSS Transition Management).
- 802.11r – Fast BSS Transition.
- Fast transition prerequisites.
- Sticky client.
- Roaming thresholds.
- RSSI hysteresis.
- Band steering.
- Load balancing.
- Client roaming behavior.
- Layer 2 và Layer 3 roaming considerations.
- Vendor-specific roaming features: cần kiểm chứng theo thiết bị.

### 6.5. WLAN security

- Open network risks.
- WPA2-Personal và WPA2-Enterprise.
- WPA3-Personal và Enterprise.
- 802.1X.
- EAP methods.
- RADIUS.
- Guest network isolation.
- Management frame protection.
- Rogue AP detection.

### 6.6. QoS và multicast trên Wi-Fi

- WMM / EDCA: 4 Access Category AC_VO, AC_VI, AC_BE, AC_BK; tham số AIFSN, CWmin/CWmax, TXOP.
- Ánh xạ DSCP → User Priority → AC (RFC 8325) và sai lệch mặc định giữa các hãng.
- Upstream QoS phụ thuộc client: AP không kiểm soát được client đánh dấu gì.
- Airtime fairness.
- Multicast/broadcast trên 802.11 truyền ở basic rate, không có ACK, không retransmit: dễ mất và tốn airtime.
- DTIM interval và ảnh hưởng tới thiết bị power-save.
- Multicast-to-unicast conversion, proxy ARP, broadcast/multicast filtering trên AP.
- Tác động của multicast discovery (mDNS, SSDP, DDS) lên WLAN nhiều client.

### 6.7. Công cụ đo Wi-Fi

- Wi-Fi adapter có chipset hỗ trợ **monitor mode** trên Linux (bắt buộc để bắt management frame và radiotap header).
- `iw dev`, `iw dev <if> link`, `iw dev <if> station dump`, `iw event -t` (ghi thời điểm roaming).
- `wpa_cli` (`status`, `bss_flush`, `roam`), log của `wpa_supplicant`.
- Wireshark radiotap: RSSI, data rate, retry flag.
- Phương pháp đo gián đoạn roaming: luồng UDP liên tục có sequence number và timestamp (ví dụ 100–1000 packet/s), khoảng trống lớn nhất giữa hai packet nhận được = thời gian gián đoạn; đối chiếu với `iw event` và log AP.

### Bài lab

1. Khảo sát vùng phủ Wi-Fi.
2. Đo RSSI, SNR và channel utilization.
3. So sánh hiệu năng 2.4 GHz và 5 GHz.
4. Kiểm tra roaming giữa ít nhất hai AP.
5. Bắt management frame bằng Wireshark.
6. Đo thời gian gián đoạn khi client roaming.
7. Dùng `iperf3` đo throughput và UDP loss trong lúc di chuyển.
8. Kiểm tra ảnh hưởng của channel overlap và độ rộng kênh.
9. Thiết kế WLAN outdoor có fiber backbone.
10. Gửi cùng một luồng multicast qua dây và qua Wi-Fi, so sánh tỉ lệ mất; bật multicast-to-unicast trên AP và đo lại.
11. Đánh dấu DSCP EF cho luồng UDP nhỏ, xác nhận AP gửi ở AC_VO (kiểm tra QoS Control field trong capture monitor mode).
12. Đo latency của luồng EF khi có luồng bulk TCP cùng AP, có và không có WMM mapping đúng.

### Tiêu chí hoàn thành

- Đo được roaming interruption bằng phương pháp sequence-number, không chỉ bằng ping.
- Giải thích được vì sao multicast trên Wi-Fi kém tin cậy hơn unicast.
- Thiết kế được channel plan.
- Phân biệt được vấn đề vùng phủ, nhiễu và thiếu airtime.
- Đo được roaming interruption và packet loss.
- Hiểu rằng 802.11k/v/r không bảo đảm mọi client roaming giống nhau.
- Biết kiểm tra khả năng tương thích giữa AP, controller và client.

---

# PHẦN IV — LEVEL 3: NETWORK INFRASTRUCTURE

## M07. Network Services & Linux Networking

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

---

## M08. Network Security & Firewall

### Mục tiêu

Thiết kế mạng theo nguyên tắc phân vùng, least privilege và kiểm soát truy cập nhiều lớp.

### 8.1. Security fundamentals

- CIA triad.
- Threat, vulnerability và risk.
- Attack surface.
- Defense in depth.
- Least privilege.
- Authentication, authorization và accounting.
- Network segmentation.
- Security policy.

### 8.2. Firewall

- Stateless và stateful firewall.
- Layer 3/4 filtering.
- Application-aware firewall.
- ACL.
- NAT và firewall interaction.
- Ingress và egress filtering.
- Default deny.
- Connection tracking.
- Firewall zones.
- High availability firewall.
- Logging và rule auditing.
- IPv6 firewall: không chặn toàn bộ ICMPv6 (Neighbor Discovery, Packet Too Big là bắt buộc, xem RFC 4890); không có NAT không có nghĩa là thiếu bảo vệ.

### 8.3. Network security systems

- IDS và IPS.
- Network Detection and Response concepts.
- WAF.
- NAC.
- 802.1X.
- RADIUS.
- Certificate và PKI.
- TLS.
- DNS security concepts.
- DDoS mitigation overview.
- Secure management plane.

### 8.4. Security architecture

- DMZ.
- Internal, guest, server và management zones.
- Micro-segmentation.
- Zero Trust principles.
- Kiến trúc remote access: VPN gateway, ai được vào vùng nào, MFA, phân quyền theo nhóm.
- Bastion host.
- Secure administration.
- Backup và configuration management.

### Bài lab

1. Dựng firewall bằng OPNsense hoặc pfSense.
2. Chia mạng thành LAN, guest, server và DMZ.
3. Thiết lập policy allow-list.
4. Dựng VPN remote access.
5. Cấu hình logging và kiểm tra log.
6. Dùng Nmap trong lab được phép để xác minh bề mặt dịch vụ.
7. Tạo tình huống rule sai và tìm nguyên nhân kết nối bị chặn.
8. Viết tài liệu firewall rule matrix.

### Tiêu chí hoàn thành

- Thiết kế được phân vùng mạng.
- Viết được firewall policy rõ ràng, có lý do.
- Giải thích được stateful inspection và NAT.
- Kiểm tra được rule bằng log và packet capture.
- Không mở dịch vụ quản trị trực tiếp ra Internet nếu không có biện pháp bảo vệ phù hợp.

---

## M09. Enterprise, WAN & Data Center

### Mục tiêu

Thiết kế hạ tầng có nhiều tầng, nhiều site, khả năng mở rộng và dự phòng.

### 9.1. Enterprise architecture

- Access, Distribution và Core.
- Three-tier architecture.
- Collapsed core.
- Campus network.
- Core/distribution redundancy.
- First-hop redundancy.
- Network segmentation.
- Enterprise WLAN.
- Management network.
- High availability.
- Capacity planning.

### 9.2. WAN

- Leased line.
- MPLS.
- Internet VPN.
- IPsec site-to-site.
- SD-WAN.
- Multi-WAN.
- Internet failover.
- WAN QoS.
- WAN routing.
- Provider handoff.
- SLA và service monitoring.

### 9.3. Data Center networking

> **[Core]:** spine-leaf, east-west/north-south, ECMP, lý do chuyển từ L2 sang L3 fabric. **[Elective]:** VXLAN, EVPN, BGP underlay chi tiết.

- Data center topology.
- Spine-leaf architecture.
- East-west và north-south traffic.
- Layer 2/Layer 3 fabric.
- VXLAN.
- EVPN.
- BGP underlay.
- Overlay network.
- ECMP.
- Data center redundancy.
- Load balancing.
- Network virtualization.

### 9.4. Virtual networking

> **[Core]:** Linux bridge, Open vSwitch, Docker networking. **[Elective]:** Kubernetes, CNI, network policy.

- Hypervisor virtual switch.
- VMware vSwitch concepts.
- Linux bridge.
- Open vSwitch.
- Docker bridge/host/overlay networking.
- Kubernetes networking.
- CNI concepts.
- Service networking.
- Network policy.
- Container network troubleshooting.

### Bài lab

1. Thiết kế mạng doanh nghiệp có nhiều VLAN.
2. Mô phỏng ba chi nhánh kết nối qua WAN.
3. Thiết lập hai đường Internet và failover.
4. Dựng lab spine-leaf cơ bản.
5. Thực hành Linux bridge và Open vSwitch.
6. Kiểm tra Docker network và port mapping.
7. Triển khai Kubernetes network lab nếu đủ tài nguyên.

### Tiêu chí hoàn thành

- Thiết kế được enterprise topology có dự phòng.
- Phân tích được trade-off giữa L2 extension và L3 routing.
- Hiểu mục tiêu của spine-leaf, VXLAN và EVPN.
- Chẩn đoán được lỗi kết nối trong môi trường ảo hóa/container.

---

# PHẦN V — LEVEL 4: ADVANCED NETWORK ENGINEERING

## M10. Network Monitoring & Troubleshooting

### Mục tiêu

Xây dựng phương pháp chẩn đoán có thể lặp lại, dựa trên bằng chứng và đo lường được.

### 10.1. Troubleshooting methodology

- Xác định phạm vi ảnh hưởng.
- Thu thập triệu chứng và thời điểm.
- Kiểm tra physical/link layer.
- Kiểm tra addressing và neighbor.
- Kiểm tra routing.
- Kiểm tra transport/application.
- Kiểm tra DNS và dịch vụ phụ thuộc.
- So sánh trạng thái trước/sau thay đổi.
- Root cause analysis.
- Change log và incident report.

### 10.2. Performance troubleshooting

- Latency và RTT.
- Jitter.
- Packet loss.
- TCP retransmission.
- Congestion.
- Bufferbloat.
- MTU mismatch.
- Duplex mismatch.
- DNS delay.
- Routing asymmetry.
- Wireless interference.
- Roaming interruption.
- CPU/memory bottleneck trên network device.
- QoS sai: marking bị xóa ở một hop, sai ánh xạ DSCP → queue/AC.
- Multicast: thiếu IGMP querier, RPF fail, TTL quá nhỏ, multicast bị chặn bởi firewall/AP.
- IPv6: RA sai/RA giả, ICMPv6 bị chặn gây PMTUD hỏng, dual-stack chọn sai đường (Happy Eyeballs).
- UDP buffer overflow trên host (drops trong `netstat -su` / `nstat`).

### 10.3. Monitoring systems

- SNMP polling và traps.
- Syslog.
- NetFlow.
- IPFIX.
- sFlow.
- Streaming telemetry.
- Prometheus.
- Grafana.
- Zabbix.
- Alerting và escalation.
- Network inventory.
- Configuration backup.
- Availability và SLA/SLO.

### 10.4. Core tools

| Công cụ | Mục đích |
|---|---|
| Wireshark | Phân tích packet |
| tcpdump | Capture packet trên CLI |
| Nmap | Network discovery và service audit trong phạm vi được phép |
| iPerf3 | Đo throughput, jitter và UDP loss |
| ping | Kiểm tra reachability và RTT |
| traceroute / tracepath | Phân tích đường đi |
| mtr | Theo dõi loss/latency theo hop |
| `iproute2` | Phân tích interface, route, neighbor |
| `ethtool` | Kiểm tra Ethernet link |
| `ss` | Kiểm tra socket |
| Zabbix | Monitoring hạ tầng |
| Prometheus | Thu thập metrics |
| Grafana | Dashboard |
| NetFlow/sFlow tools | Phân tích traffic flow |

### Bài lab

1. Xây dựng dashboard giám sát router, switch và server.
2. Thiết lập cảnh báo interface down.
3. Đo baseline latency, loss và throughput.
4. Tạo lỗi DNS, MTU, route, firewall, IGMP querier và DSCP re-marking trong lab (người khác tạo lỗi, người học tìm nguyên nhân).
5. Dùng packet capture xác định nguyên nhân.
6. Phân tích TCP retransmission.
7. Tạo báo cáo sự cố có timeline, bằng chứng và root cause.

### Tiêu chí hoàn thành

- Có quy trình troubleshooting nhất quán.
- Không kết luận chỉ từ một phép ping.
- Biết kết hợp packet capture, route table, interface counters và logs.
- Thiết lập được monitoring có cảnh báo hữu ích, hạn chế false positive.

---

## M11. Industrial Networking & IoT

### Mục tiêu

Hiểu đặc thù mạng OT, mạng công nghiệp và các yêu cầu độ tin cậy, thời gian thực, an toàn vận hành.

### 11.1. Industrial Ethernet

- Industrial Ethernet architecture.
- Managed industrial switch.
- Ruggedized Ethernet.
- Industrial fiber.
- Ring topology.
- Media Redundancy Protocol (MRP).
- Parallel Redundancy Protocol (PRP).
- High-availability Seamless Redundancy (HSR).
- Redundancy trade-offs.
- Environmental requirements.
- EMI, grounding và shielding.
- Industrial network segmentation.

### 11.2. Industrial protocols

- Modbus TCP.
- EtherNet/IP.
- PROFINET.
- EtherCAT.
- OPC UA.
- MQTT.
- CAN và CANopen.
- DDS.
- Protocol gateway.
- Data acquisition và telemetry.
- Phân biệt giao thức điều khiển thời gian thực và giao thức telemetry.

### 11.3. Time-sensitive networking

- PTP – IEEE 1588.
- IEEE 802.1AS.
- Time synchronization.
- Clock accuracy và clock domains.
- IEEE 802.1Qbv – time-aware scheduling (nay đã gộp vào IEEE 802.1Q-2018/2022).
- IEEE 802.1Qbu – frame preemption (đã gộp vào 802.1Q; phải đi cùng IEEE 802.3br ở lớp MAC).
- IEEE 802.1CB – frame replication and elimination.
- PTP trên Linux: `linuxptp` (`ptp4l`, `phc2sys`, `pmc`), hardware timestamping và kiểm tra bằng `ethtool -T`.
- Boundary clock và transparent clock trên switch; vì sao switch không hỗ trợ PTP làm giảm độ chính xác.
- Đồng bộ sensor: PTP, gPTP, PPS + NMEA từ GNSS.
- TSN profile và interoperability.
- Giới hạn thực tế của Ethernet thông thường đối với điều khiển thời gian thực.

### 11.4. Industrial wireless

- Industrial Wi-Fi.
- Outdoor WLAN.
- Wireless mesh.
- Private LTE/5G.
- WirelessHART.
- ISA100.11a.
- Coverage và capacity planning.
- Mobility và roaming.
- Coexistence và interference.
- Wireless reliability engineering.

### 11.5. OT security

- IT/OT convergence.
- Purdue model overview.
- Industrial DMZ.
- OT firewall.
- Asset inventory.
- Secure remote access.
- IEC 62443 concepts.
- Segmentation và conduits.
- Safety và availability considerations.
- Patch/change management trong môi trường OT.

### Bài lab

1. Dựng mạng mô phỏng PLC–SCADA–HMI.
2. Kết nối Modbus TCP client/server.
3. Dùng MQTT broker cho telemetry.
4. Tạo phân vùng IT/OT và firewall policy.
5. Kiểm tra đồng bộ thời gian NTP/PTP trong phạm vi lab: chạy `ptp4l` giữa hai máy có NIC hỗ trợ hardware timestamping, ghi lại offset/path delay; so sánh với software timestamping và với NTP (`chronyc tracking`).
6. Đo latency và packet loss dưới tải.
7. Thiết kế ring redundancy trên thiết bị hoặc mô phỏng hỗ trợ.
8. Viết tài liệu phân vùng và luồng dữ liệu OT.

### Tiêu chí hoàn thành

- Phân biệt được IT network và OT network.
- Hiểu yêu cầu availability và determinism.
- Thiết kế được phân vùng mạng công nghiệp.
- Chọn giao thức dựa trên yêu cầu thực tế, không chỉ dựa vào tốc độ danh nghĩa.

---

## M12. Network Automation & Software-Defined Networking

### Mục tiêu

Tự động hóa các tác vụ vận hành và hiểu kiến trúc mạng điều khiển bằng phần mềm.

### 12.1. Python for network engineering

- Python fundamentals cần cho automation.
- SSH automation.
- Paramiko.
- Netmiko.
- NAPALM.
- Text parsing và structured data.
- YAML và JSON.
- REST API.
- Error handling.
- Logging.
- Concurrent device checks.
- Secrets management.

### 12.2. Configuration automation

- Ansible fundamentals.
- Inventory.
- Playbook.
- Templates.
- Variables.
- Idempotency.
- Configuration backup.
- Configuration diff.
- Compliance checks.
- Git version control.
- Change review và rollback.

### 12.3. Network programmability

- NETCONF.
- RESTCONF.
- YANG.
- gNMI concepts.
- Streaming telemetry.
- OpenConfig overview.
- Device API.
- gNMI client (ví dụ `gnmic`) để subscribe telemetry.
- Intent-based networking concepts.

### 12.4. Source of truth và kiểm chứng cấu hình

- Source of truth: NetBox hoặc Nautobot (thiết bị, interface, IP, VLAN, cáp).
- Sinh cấu hình từ source of truth + template (Jinja2).
- Network-as-code với Containerlab: topology trong Git, dựng lại lab bằng một lệnh.
- Kiểm chứng trước khi đẩy cấu hình: Batfish (phân tích reachability, ACL, routing offline).
- CI cho cấu hình mạng: lint → render → Batfish → deploy lab → test.

### 12.5. SDN

- Traditional networking vs SDN.
- Control plane và data plane separation.
- SDN controller.
- Southbound và northbound API.
- OpenFlow concepts (mức lịch sử và nguyên lý).
- Open vSwitch + OpenFlow rule thủ công để hiểu flow table.
- **[Elective]** OpenDaylight / ONOS — ít gặp trong môi trường doanh nghiệp vừa và nhỏ hiện nay.
- SDN trong thực tế: SD-WAN, controller-based WLAN, DC fabric controller, cloud VPC.
- Overlay networking.
- SDN use cases và limitations.

### Bài lab

1. Viết Python kiểm tra reachability của danh sách thiết bị.
2. Tự động lấy interface status và routing table.
3. Backup cấu hình thiết bị qua SSH/API.
4. Dùng Ansible triển khai cấu hình trên nhiều node lab.
5. Sinh báo cáo inventory từ YAML/JSON.
6. Thu thập telemetry và hiển thị trên Grafana.
7. Nhập topology lab vào NetBox, sinh cấu hình FRRouting từ NetBox + Jinja2.
8. Chạy Batfish kiểm tra một thay đổi ACL trước khi áp dụng.
9. Viết flow rule OpenFlow thủ công trên Open vSwitch.
10. **[Elective]** Thử nghiệm một SDN controller trong lab nếu có tài nguyên.

### Tiêu chí hoàn thành

- Viết được script kiểm tra và thu thập dữ liệu mạng.
- Tự động hóa được backup và kiểm tra cấu hình.
- Hiểu idempotency và quản lý thay đổi.
- Dựng lại được toàn bộ lab từ Git.
- Giải thích được kiến trúc SDN và vai trò controller.

---

## M13. Robotics & Autonomous Systems Networking [Robotics]

### Mục tiêu

Thiết kế, đo lường và xử lý sự cố mạng cho robot tự hành: mạng nội bộ trên robot, kết nối không dây với hạ tầng, ROS 2 middleware qua mạng, đồng bộ thời gian sensor, kết nối di động ngoài trời và truy cập bảo trì từ xa. Module này dùng kiến thức của M03 (multicast L2), M05 (multicast, QoS), M06 (Wi-Fi, roaming), M07 (Linux, `tc`, WireGuard) và M11 (PTP).

### 13.1. Kiến trúc mạng robot

- Hai miền mạng tách biệt:
  - **Onboard network:** compute (ví dụ Jetson), LiDAR, camera Ethernet, MCU điều khiển, switch nhỏ trên robot.
  - **Offboard network:** Wi-Fi/cellular nối robot với server, operator, fleet manager.
- Robot làm router/NAT giữa onboard và offboard, hay đưa onboard ra mạng hạ tầng: trade-off về discovery, bảo mật, địa chỉ.
- IP plan onboard cố định, lặp lại giống nhau trên mọi robot; IP offboard theo từng robot.
- Switch onboard: unmanaged hay managed, nguồn cấp, rung động, connector công nghiệp (M12/M8), PoE cho sensor.
- Băng thông sensor: ước lượng point cloud LiDAR, camera, IMU; cổng 100 Mbit/s hay 1 Gbit/s.
- MCU qua Ethernet: UDP thô, micro-ROS (agent trên compute), hoặc giao thức tự định nghĩa; watchdog và timeout.
- Interface selection: đảm bảo ROS 2/DDS chỉ dùng đúng interface (không vô tình phát discovery ra Wi-Fi).

### 13.2. ROS 2 middleware qua mạng

- Kiến trúc RMW: ROS 2 → rmw → DDS (Fast DDS, Cyclone DDS) hoặc Zenoh (rmw_zenoh, Tier 1 từ ROS 2 Kilted).
- DDS/RTPS: participant, writer/reader, SPDP và SEDP discovery.
- Port mapping RTPS: discovery multicast `239.255.0.1`, port cơ sở `7400 + 250 × domain_id`; tính được port cho từng domain để viết firewall rule.
- `ROS_DOMAIN_ID`; `ROS_AUTOMATIC_DISCOVERY_RANGE` và `ROS_STATIC_PEERS` (thay cho `ROS_LOCALHOST_ONLY` đã deprecated từ Iron).
- Fast DDS Discovery Server; Cyclone DDS peer list và tắt multicast; Zenoh router.
- QoS ROS 2: reliability, durability, history/depth, deadline, liveliness, lifespan; ánh xạ sang hành vi trên mạng (reliable trên Wi-Fi xấu gây gì).
- Message lớn qua UDP:
  - IP fragmentation: một fragment mất = cả message mất.
  - DDS fragmentation và giới hạn message size.
  - Socket buffer: `net.core.rmem_max`, cấu hình buffer trong XML của DDS vendor.
  - Shared memory / zero-copy cho traffic trong cùng máy.
- Không gửi point cloud thô qua Wi-Fi: downsample, nén, chỉ gửi dữ liệu cần cho operator.
- ROS 2 qua nhiều subnet và qua VPN: multicast không đi qua → dùng unicast peer, discovery server hoặc Zenoh router.
- Đánh dấu DSCP cho traffic DDS (theo từng transport/participant nếu vendor hỗ trợ).
- Công cụ: `ros2 doctor --report`, `ros2 topic hz/bw/delay`, `ros2 multicast send/receive`, Wireshark dissector RTPS.

### 13.3. Đồng bộ thời gian trên robot

- Vì sao SLAM/fusion cần timestamp đúng: lệch vài ms giữa LiDAR và IMU gây méo map khi robot quay.
- Nguồn thời gian: GNSS (PPS + NMEA), PTP grandmaster, NTP/chrony.
- PTP trên onboard network: compute làm grandmaster hoặc nhận thời gian từ GNSS; LiDAR là slave.
- Kiểm tra sensor có hỗ trợ PTP/gPTP/PPS không và cấu hình theo datasheet (ví dụ LiDAR Livox Mid-360 có đồng bộ thời gian qua mạng — cần kiểm chứng theo tài liệu hãng và firmware).
- `ethtool -T` trên NIC của compute; nếu NIC không có hardware timestamping thì chấp nhận độ chính xác thấp hơn hoặc dùng PPS.
- Đồng bộ thời gian giữa robot và server: chrony; ROS time vs system time.

### 13.4. Kết nối ngoài trời và RTK

- Wi-Fi outdoor (M06) và cellular 4G/5G: so sánh vùng phủ, latency, chi phí, kiểm soát.
- Modem/router cellular trên robot; CGNAT của nhà mạng → không thể kết nối vào robot trực tiếp.
- Multi-link: Wi-Fi ưu tiên, cellular dự phòng; route metric, policy routing, giám sát link.
- RTK correction: NTRIP client (caster, mountpoint), message RTCM 3.x, tần suất, băng thông nhỏ nhưng nhạy với gián đoạn.
- Ảnh hưởng khi mất correction: age of correction, RTK fix → float → single; robot phải phản ứng thế nào.
- Private LTE/5G (liên kết M11) ở mức khái niệm.

### 13.5. Truy cập từ xa và bảo mật robot

- WireGuard từ robot ra VPN hub (robot chủ động kết nối ra, vượt CGNAT), `PersistentKeepalive`.
- Phân quyền: operator, kỹ sư bảo trì, fleet server truy cập được gì.
- SSH bằng key, không mở dịch vụ quản trị ra Internet.
- Firewall trên robot: chỉ cho DDS/Zenoh trên interface cần thiết.
- Cập nhật phần mềm qua mạng chập chờn: tải trước, kiểm tra checksum, rollback.
- Log và telemetry: buffer cục bộ khi mất mạng, gửi lại khi có kết nối.

### 13.6. Fail-safe và hành vi khi mất mạng

- Phân loại sự cố: mất Wi-Fi, mất uplink, mất server, mất operator, mất RTK correction, mất một sensor onboard.
- Mỗi loại sự cố → hành vi robot (tiếp tục nhiệm vụ, dừng tại chỗ, quay về điểm an toàn).
- Heartbeat và liveliness: timeout phát hiện mất kết nối; tránh dừng nhầm do roaming ngắn.
- E-stop và safety-rated control độc lập với mạng không dây (xem mục 12.4).
- Recovery: tự kết nối lại, DDS rediscovery, khôi phục trạng thái nhiệm vụ.

### Bài lab

1. Vẽ topology onboard + offboard cho robot của bạn; lập IP plan onboard cố định và bảng băng thông sensor.
2. Chạy hai node ROS 2 trên hai máy qua dây; capture và nhận diện SPDP/SEDP trong Wireshark; tính port theo `ROS_DOMAIN_ID`.
3. Lặp lại lab 2 qua Wi-Fi; dùng `tc netem` thêm loss 1–5% và đo `ros2 topic hz/delay` với QoS reliable và best-effort.
4. Gửi topic `PointCloud2` qua Wi-Fi; quan sát IP fragmentation, mất message; tune `rmem_max` và buffer của DDS rồi đo lại.
5. Tắt multicast, cấu hình Discovery Server (Fast DDS) hoặc peer list (Cyclone DDS); thử rmw_zenoh với Zenoh router; so sánh thời gian discovery và lượng traffic discovery.
6. Cho ROS 2 chạy qua WireGuard giữa robot và máy operator ở subnet khác.
7. Đánh dấu DSCP cho traffic command, kiểm tra trên AP (liên kết M06 lab 11).
8. Đồng bộ PTP giữa compute và một sensor hoặc máy thứ hai; ghi offset theo thời gian; kiểm tra timestamp trong header message ROS 2.
9. Kết nối NTRIP caster qua cellular hoặc Wi-Fi, ghi lại tuổi correction và trạng thái RTK; ngắt mạng có chủ đích và ghi lại diễn biến fix → float.
10. Thử nghiệm fail-safe: ngắt Wi-Fi trong lúc robot chạy (trong vùng kiểm soát, tốc độ thấp), ghi lại thời gian phát hiện, hành vi và thời gian phục hồi.

### Tiêu chí hoàn thành

- Thiết kế được onboard network có IP plan, băng thông và đồng bộ thời gian.
- Giải thích được DDS discovery ở mức packet và tính được port.
- Cho ROS 2 chạy ổn định qua Wi-Fi, qua nhiều subnet và qua VPN, có số đo chứng minh.
- Giải thích được vì sao point cloud thô không nên gửi qua Wi-Fi và có phương án thay thế.
- Có bảng failure-mode với hành vi và số đo thời gian phát hiện/phục hồi.

---

# PHẦN VI — LAB ENVIRONMENT

## 4. Kiến trúc phòng lab đề xuất

Không cần mua toàn bộ thiết bị ngay từ đầu. Có thể bắt đầu bằng mô phỏng và bổ sung phần cứng theo nhu cầu.

### 4.1. Software lab

| Nhóm | Công cụ | Mục đích |
|---|---|---|
| Network simulation | GNS3 | Mô phỏng topology |
| Network emulation | EVE-NG | Lab nhiều thiết bị mạng |
| Container networking | Containerlab | Dựng topology bằng container |
| Packet analysis | Wireshark | Phân tích giao thức |
| CLI capture | tcpdump | Capture packet |
| Testing | iperf3, ping, mtr | Đo hiệu năng |
| Firewall | OPNsense / pfSense | Firewall lab |
| Server | Ubuntu Server | Dịch vụ mạng |
| Virtualization | Proxmox VE | Hạ tầng ảo hóa |
| Routing stack | FRRouting | OSPF, BGP, PIM, BFD trên Linux/Containerlab |
| Monitoring | Zabbix, Prometheus, Grafana | Giám sát |
| Automation | Python, Ansible | Tự động hóa |
| Source of truth | NetBox / Nautobot | Inventory, IPAM, sinh cấu hình |
| Config validation | Batfish | Kiểm chứng cấu hình offline |
| Time sync | linuxptp, chrony | PTP và NTP |
| Network impairment | `tc netem` | Giả lập delay, jitter, loss |
| Robotics | ROS 2 (LTS), Fast DDS, Cyclone DDS, rmw_zenoh | Lab M13 |

**Lưu ý:** Một số image hệ điều hành mạng thương mại yêu cầu license hoặc quyền sử dụng riêng. Chỉ sử dụng image hợp pháp.

### 4.2. Hardware lab tối thiểu

- 1 router có khả năng cấu hình route (có thể dùng mini PC chạy FRRouting hoặc router chạy OpenWrt/RouterOS).
- 1–2 managed switch hỗ trợ VLAN, trunk, **IGMP snooping + querier** và **QoS theo PCP/DSCP**.
- 1 firewall appliance hoặc máy tính chạy OPNsense.
- 2 access point hỗ trợ **802.11k/v/r** và WMM tùy chỉnh (ví dụ AP chạy OpenWrt, hoặc dòng AP doanh nghiệp có controller). Cần 2 AP để lab roaming.
- 1 **Wi-Fi USB adapter có chipset hỗ trợ monitor mode** trên Linux để bắt management frame.
- 2–3 máy tính hoặc mini PC làm endpoint/server; ít nhất 2 máy có **NIC hỗ trợ hardware timestamping** (kiểm tra bằng `ethtool -T`, ví dụ dòng Intel i210/i225/i226) cho lab PTP.
- Cáp Ethernet và một số module SFP phù hợp.
- Có thể bổ sung switch công nghiệp (có PTP transparent/boundary clock) và AP outdoor ở giai đoạn OT/WLAN.
- **[Robotics]** Robot hoặc bộ compute + sensor thật (ví dụ Jetson + LiDAR Ethernet), modem 4G/5G, tài khoản NTRIP caster.

### 4.3. Hồ sơ bắt buộc cho mỗi lab

Mỗi bài lab cần lưu:

1. `README.md`: mục tiêu, yêu cầu và cách chạy.
2. `topology.png` hoặc sơ đồ Mermaid.
3. `ip-plan.md`: subnet, gateway, VLAN và địa chỉ thiết bị.
4. `configs/`: cấu hình thiết bị.
5. `captures/`: packet capture nếu có.
6. `results.md`: kết quả đo và kiểm thử.
7. `troubleshooting.md`: lỗi đã gặp, bằng chứng và cách xử lý.
8. `lessons-learned.md`: điều rút ra sau lab.

---

# PHẦN VII — CAPSTONE PROJECTS

## Project 01 — Enterprise LAN

### Bài toán

Thiết kế mạng cho doanh nghiệp có nhiều phòng ban, server nội bộ, Wi-Fi nhân viên và mạng khách.

### Yêu cầu

- VLAN theo nhóm chức năng.
- Inter-VLAN routing.
- DHCP và DNS.
- Firewall policy.
- Guest isolation.
- Management network.
- Monitoring cơ bản.
- Tài liệu topology và IP plan.

### Deliverables

- Network architecture diagram.
- VLAN/IP plan.
- Firewall rule matrix.
- Cấu hình thiết bị.
- Test report.
- Troubleshooting report.

## Project 02 — Industrial Outdoor Wi-Fi

### Bài toán

Thiết kế Wi-Fi ngoài trời cho một khu vực có nhiều AP, fiber backbone và thiết bị di động cần duy trì kết nối khi di chuyển.

### Yêu cầu

- Site survey.
- AP placement.
- Channel plan.
- Fiber uplink topology.
- SSID và security design.
- Roaming configuration.
- Coverage và capacity assessment.
- RSSI/SNR measurement.
- Roaming interruption measurement.
- Throughput, latency, jitter và packet-loss test.
- Monitoring AP và uplink.

### Deliverables

- Site map và AP layout.
- RF/channel plan.
- WLAN configuration.
- Roaming test report.
- Performance baseline.
- Failure/recovery test report.

## Project 03 — Secure Enterprise Network

### Bài toán

Thiết kế mạng có nhiều vùng bảo mật, truy cập từ xa và hệ thống giám sát.

### Yêu cầu

- Internal, server, guest và DMZ zones.
- Firewall default-deny policy.
- VPN.
- Secure management.
- Logging.
- Network monitoring.
- Configuration backup.
- Access review.

### Deliverables

- Security architecture.
- Zone/flow matrix.
- Firewall rules.
- VPN design.
- Security test report.
- Operational runbook.

## Project 04 — Industrial Network

### Bài toán

Thiết kế mạng cho dây chuyền có PLC, HMI, SCADA, robot, edge computer và server.

### Yêu cầu

- IT/OT segmentation.
- Industrial switch topology.
- Industrial protocol selection.
- Industrial DMZ.
- Time synchronization.
- Redundancy strategy.
- OT remote access.
- Monitoring và incident response.

### Deliverables

- OT network architecture.
- Asset inventory.
- Communication matrix.
- Firewall/segmentation policy.
- Availability test.
- OT operations guide.

## Project 05 — Autonomous Robot Network

### Bài toán

Thiết kế hạ tầng mạng cho một hoặc nhiều robot tự hành hoạt động trong khu vực indoor/outdoor.

### Các luồng dữ liệu cần phân tích

- Robot command và telemetry.
- Robot status và diagnostics.
- Video streaming.
- LiDAR/camera data nếu truyền qua mạng.
- ROS 2 DDS discovery và data traffic.
- GNSS/RTK correction data (NTRIP/RTCM).
- Onboard sensor traffic (LiDAR, camera, MCU) trên mạng nội bộ robot.
- Time synchronization traffic (PTP, NTP).
- Remote maintenance.
- Fleet management.

### Yêu cầu thiết kế

1. Phân tách traffic theo chức năng và mức độ ưu tiên.
2. Xác định luồng nào cần latency thấp, luồng nào cần throughput cao.
3. Thiết kế Wi-Fi coverage cho toàn bộ khu vực hoạt động.
4. Thiết kế roaming và đo thời gian gián đoạn.
5. Đánh giá tác động của multicast/broadcast và DDS discovery.
6. Kiểm tra NAT, firewall và multicast routing nếu có.
7. Xây dựng monitoring cho AP, switch, uplink và robot.
8. Thiết kế phương án mất Wi-Fi, mất uplink hoặc mất server.
9. Đánh giá network fail-safe behavior ở cấp hệ thống robot.
10. Tách rõ chức năng an toàn máy móc khỏi phụ thuộc mạng không dây; không dùng Wi-Fi thông thường làm kênh safety-critical nếu chưa có kiến trúc và chứng nhận phù hợp.

### ROS 2 / DDS networking topics

Nội dung chi tiết học ở **M13**. Project 05 yêu cầu áp dụng:

- Chọn RMW (Fast DDS, Cyclone DDS hoặc rmw_zenoh) và giải thích lý do.
- Cấu hình discovery (multicast, discovery server, peer list hoặc Zenoh router) phù hợp với topology.
- Network interface selection onboard/offboard.
- QoS ROS 2 theo từng luồng dữ liệu.
- Firewall rule tính theo port RTPS/Zenoh.
- DSCP marking cho traffic command/telemetry.
- Đồng bộ thời gian sensor (PTP/PPS) và robot–server (chrony).
- Packet capture và traffic profiling chứng minh thiết kế.

### Deliverables

- Robot network architecture (onboard + offboard).
- Traffic flow matrix kèm cột DSCP / WMM AC / ROS 2 QoS.
- Time synchronization design.
- IP/VLAN plan.
- WLAN design.
- ROS 2/DDS network configuration.
- Latency/packet-loss/roaming test report.
- Failure-mode analysis.
- Monitoring dashboard.
- Deployment và troubleshooting runbook.

---

# PHẦN VIII — ĐÁNH GIÁ NĂNG LỰC

## 5. Thang đánh giá

| Mức | Mô tả |
|---|---|
| L0 — Awareness | Nhận biết thuật ngữ và vai trò |
| L1 — Foundation | Giải thích được nguyên lý |
| L2 — Practitioner | Tự triển khai lab theo hướng dẫn |
| L3 — Independent Engineer | Tự thiết kế, triển khai và xử lý lỗi |
| L4 — Advanced Engineer | Tối ưu, đánh giá trade-off và thiết kế hệ thống phức tạp |
| L5 — Architect | Xây dựng kiến trúc, tiêu chuẩn và chiến lược vận hành |

## 6. Cơ cấu điểm gợi ý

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

---

# PHẦN IX — TÀI LIỆU VÀ CHUẨN THAM KHẢO

## 7. Nền tảng chứng chỉ

Các chứng chỉ dưới đây có thể dùng làm khung tham chiếu, không bắt buộc phải thi tất cả:

- CompTIA Network+ — kiến thức nền tảng.
- Cisco CCNA — switching, routing và network fundamentals.
- Cisco CCNP Enterprise — enterprise networking nâng cao.
- CompTIA Security+ — nền tảng an ninh mạng.
- CWNA (CWNP) — Wi-Fi vendor-neutral; rất nên có với robotics track.
- Chứng chỉ chuyên ngành của nhà cung cấp thiết bị — tùy hệ thống thực tế.

## 8. Tiêu chuẩn và tài liệu kỹ thuật

### 8.1. IEEE

- IEEE 802.3 — Ethernet (gồm 802.3af/at/bt PoE, 802.3br interspersing express traffic).
- IEEE 802.1Q — VLAN, bridging, MSTP, và các tính năng TSN đã gộp vào (Qbv, Qbu…).
- IEEE 802.1D-2004 — Bridging, bao gồm RSTP (802.1w gốc). Tham khảo lịch sử; chuẩn hiện hành cho bridging là 802.1Q.
- IEEE 802.1AX — Link Aggregation (LACP, trước đây là 802.3ad).
- IEEE 802.1X — Port-based network access control.
- IEEE 802.11 — Wireless LAN (k, v, r đã gộp vào bản 802.11 hợp nhất).
- IEEE 802.1AS — Timing and synchronization (gPTP).
- IEEE 802.1CB — Frame replication and elimination.
- IEEE 1588 — Precision Time Protocol.
- IEC 62443 — Industrial automation and control systems security.
- IEC 62439-2 (MRP), IEC 62439-3 (PRP/HSR).

### 8.2. RFC chính theo module

| Module | RFC |
|---|---|
| M02 | 791 (IPv4), 8200 (IPv6), 9293 (TCP), 768 (UDP), 826 (ARP), 792 / 4443 (ICMP/ICMPv6), 8201 (PMTUD IPv6), 1034/1035 (DNS) |
| M03 | 4541 (IGMP/MLD snooping) |
| M04 | 1918 (private), 4632 (CIDR), 4291 (IPv6 addressing), 4861 (ND), 4862 (SLAAC), 8415 (DHCPv6), 5737 / 3849 (địa chỉ cho tài liệu) |
| M05 | 2328 (OSPFv2), 5340 (OSPFv3), 4271 (BGP-4), 5880 (BFD), 9568 (VRRPv3), 2236 / 3376 (IGMP), 3810 (MLDv2), 7761 (PIM-SM), 4607 (SSM), 2474 (DSCP), 3246 (EF), 2597 (AF), 4594 (service classes), 8290 (fq_codel) |
| M06 | 8325 (ánh xạ DSCP ↔ 802.11 UP) |
| M07 | 2131 (DHCP), 5905 (NTPv4) |
| M08 | 4890 (lọc ICMPv6 trên firewall) |

Tra cứu tại RFC Editor; luôn kiểm tra trạng thái "Obsoleted by / Updated by" trước khi trích dẫn.

## 9. Nguồn học chính thống

- Cisco Networking Academy: https://skillsforall.com/
- Cisco CCNA: https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html
- Wireshark Documentation: https://www.wireshark.org/docs/
- RFC Editor: https://www.rfc-editor.org/
- Linux Kernel Networking: https://docs.kernel.org/networking/
- FRRouting Documentation: https://docs.frrouting.org/
- Ansible Documentation: https://docs.ansible.com/
- Prometheus Documentation: https://prometheus.io/docs/
- Grafana Documentation: https://grafana.com/docs/
- Zabbix Documentation: https://www.zabbix.com/documentation/
- Containerlab: https://containerlab.dev/
- GNS3: https://www.gns3.com/
- EVE-NG: https://www.eve-ng.net/
- ISA/IEC 62443: https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards
- NetBox: https://netboxlabs.com/docs/netbox/
- Batfish: https://batfish.org/
- linuxptp: https://linuxptp.nwtime.org/
- CWNP (CWNA): https://www.cwnp.com/
- ROS 2 Documentation: https://docs.ros.org/
- Fast DDS: https://fast-dds.docs.eprosima.com/
- Cyclone DDS: https://cyclonedds.io/docs/
- rmw_zenoh: https://github.com/ros2/rmw_zenoh

---

# PHẦN X — KẾ HOẠCH HỌC TẬP VÀ THEO DÕI

## 10. Lịch học tham khảo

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

## 11. Checklist tiến độ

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

---

# PHẦN XI — ĐỊNH HƯỚNG CHUYÊN NGÀNH: ROBOTICS & AUTONOMOUS SYSTEMS NETWORKING

## 12. Vì sao cần chuyên ngành riêng?

Mạng cho robot di động có các yêu cầu khác với mạng văn phòng thông thường. Robot có thể di chuyển liên tục qua nhiều vùng phủ, đồng thời truyền telemetry, video, dữ liệu cảm biến và nhận lệnh điều khiển. Một mạng có throughput cao chưa chắc có roaming ổn định hoặc latency thấp.

Phần này mô tả định hướng và nguyên tắc của robotics track. Nội dung giảng dạy chi tiết nằm ở **M13**; các nền tảng cần có trước là M03.5 (multicast L2, 802.1p), M05.5–5.6 (multicast, QoS), M06 (Wi-Fi, roaming, WMM), M07 (`tc`, WireGuard) và M11.3 (PTP).

| Năng lực | Học ở |
|---|---|
| Wireless mobility, multi-AP roaming, RF outdoor | M06 |
| Fiber backbone, uplink redundancy | M01, M09 |
| QoS và traffic prioritization | M03.5, M05.6, M06.6, M13.2 |
| ROS 2 DDS networking | M13.2 |
| Multicast, discovery, cross-subnet | M05.5, M06.6, M13.2 |
| RTK correction transport | M13.4 |
| Video streaming over WLAN | M06, M13.2 |
| End-to-end latency, fault detection, recovery | M10, M13.6 |

Các năng lực cần phát triển:

1. Wireless mobility engineering.
2. Multi-AP roaming design.
3. RF planning cho khu vực outdoor.
4. Fiber backbone và uplink redundancy.
5. QoS và traffic prioritization.
6. ROS 2 DDS networking.
7. Multicast, discovery và cross-subnet communication.
8. RTK correction data transport.
9. Video streaming over WLAN.
10. Multi-robot communication.
11. End-to-end latency measurement.
12. Network fault detection và recovery.

### 12.1. Traffic classification

| Luồng dữ liệu | Đặc tính cần đánh giá |
|---|---|
| Command/control | Latency, jitter, reliability |
| Telemetry | Tính liên tục, dung lượng thấp/vừa |
| Video | Throughput, jitter, packet loss |
| LiDAR/camera data | Throughput lớn, burst traffic |
| RTK correction | Tính liên tục, độ trễ và độ tin cậy |
| Diagnostics/logs | Có thể ưu tiên thấp hơn traffic điều khiển |

Không mặc định mọi traffic điều khiển đều cần cùng một QoS hoặc cùng một cơ chế truyền. Cần xác định yêu cầu của ứng dụng và hành vi an toàn khi mất kết nối.

### 12.2. Robot network architecture mẫu

Các phân vùng có thể cân nhắc:

- Robot management.
- Robot data/telemetry.
- Video/sensor streaming.
- Infrastructure management.
- Guest/service access.

Việc tách VLAN chỉ có ý nghĩa khi đi kèm routing, firewall policy, QoS và quản lý multicast phù hợp.

### 12.3. Đo lường bắt buộc

- RSSI và SNR theo tuyến di chuyển.
- AP association và roaming event.
- Roaming interruption time.
- End-to-end command latency.
- UDP packet loss và jitter.
- TCP retransmission.
- Video bitrate và frame drop.
- DDS discovery time.
- Robot recovery time sau khi mất mạng.
- Hiệu năng khi nhiều robot cùng hoạt động.

### 12.4. Nguyên tắc thiết kế an toàn

- Không phụ thuộc hoàn toàn vào Wi-Fi cho chức năng emergency stop hoặc safety-rated control.
- Robot phải có hành vi fail-safe khi mất liên lạc.
- Phân biệt mất Internet, mất server, mất AP và mất kết nối robot–operator.
- Có local autonomy và cơ chế dừng an toàn độc lập với mạng.
- Kiểm thử failover và recovery trong điều kiện có kiểm soát.

---

# 13. Kết luận

Network Infrastructure Master Curriculum hướng đến năng lực Network Engineer có khả năng làm chủ cả nền tảng giao thức lẫn kiến trúc hệ thống thực tế.

Thứ tự học khuyến nghị:

1. Dựng lab và thành thạo công cụ đo, bắt packet.
2. Nắm chắc Ethernet, TCP/IP và packet analysis.
3. Làm chủ IP addressing (IPv4 + IPv6), VLAN và routing.
4. Hiểu multicast và QoS end-to-end.
5. Đi sâu Wi-Fi nếu làm hệ thống thiết bị di động.
6. Học Linux networking, firewall và VPN.
7. Nắm enterprise, WAN và virtual networking.
8. Rèn troubleshooting bằng dữ liệu thực.
9. Học industrial networking, PTP và OT security.
10. Tự động hóa vận hành.
11. Với robotics track: hoàn thành M13 trên robot hoặc phần cứng thật.
12. Hoàn thành capstone gắn với hệ thống thực tế.

**Nguyên tắc cuối cùng:** Một Network Engineer giỏi không chỉ làm cho thiết bị kết nối được với nhau. Họ phải thiết kế được hệ thống có thể đo lường, dự đoán, mở rộng, bảo vệ và phục hồi khi xảy ra lỗi.
