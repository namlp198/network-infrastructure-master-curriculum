<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M05 — Routing, Multicast & QoS

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [5.1](lessons/5.1-routing-fundamentals.md) | Routing fundamentals | khung |
| [5.2](lessons/5.2-dynamic-routing.md) | Dynamic routing | khung |
| [5.3](lessons/5.3-bgp.md) | BGP | khung |
| [5.4](lessons/5.4-redundancy-va-advanced-routing.md) | Redundancy và advanced routing | khung |
| [5.5](lessons/5.5-ip-multicast.md) | IP Multicast | khung |
| [5.6](lessons/5.6-qos-engineering.md) | QoS Engineering | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-05-01](labs/LAB-05-01.md) | Cấu hình static và default route (IPv4 và IPv6). | khung |
| [LAB-05-02](labs/LAB-05-02.md) | Dựng topology 3 router và nhiều subnet (FRRouting trên Containerlab hoặc thiết bị thật). | khung |
| [LAB-05-03](labs/LAB-05-03.md) | Cấu hình OSPFv2 và OSPFv3 single-area. | khung |
| [LAB-05-04](labs/LAB-05-04.md) | Mở rộng OSPF multi-area. | khung |
| [LAB-05-05](labs/LAB-05-05.md) | Quan sát neighbor state và routing table. | khung |
| [LAB-05-06](labs/LAB-05-06.md) | Mô phỏng mất một đường truyền và đo thời gian hội tụ, có và không có BFD. | khung |
| [LAB-05-07](labs/LAB-05-07.md) | Dựng eBGP lab giữa hai AS riêng trong môi trường mô phỏng. | khung |
| [LAB-05-08](labs/LAB-05-08.md) | **[Elective]** Kiểm tra route filtering và route policy. | khung |
| [LAB-05-09](labs/LAB-05-09.md) | Dựng PIM-SM trên FRRouting (`pimd`) giữa 2 subnet; gửi multicast từ subnet A và nhận ở subnet B. | khung |
| [LAB-05-10](labs/LAB-05-10.md) | Phá RPF có chủ đích (route bất đối xứng) và chẩn đoán vì sao receiver không nhận được. | khung |
| [LAB-05-11](labs/LAB-05-11.md) | Đánh dấu DSCP trên Linux (`nftables` hoặc `iptables -j DSCP`), kiểm tra bằng Wireshark. | khung |
| [LAB-05-12](labs/LAB-05-12.md) | Tạo nghẽn trên link 10 Mbit/s (`tc` shaping), chạy đồng thời luồng "command" (UDP nhỏ, EF) và luồng bulk (TCP, BE); đo latency/jitter/loss trước và sau khi áp dụng priority queue. | khung |
| [LAB-05-13](labs/LAB-05-13.md) | So sánh bufferbloat giữa `pfifo` và `fq_codel` / `cake` bằng ping trong lúc tải nặng. | khung |

## Đề cương (trích giáo trình)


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
