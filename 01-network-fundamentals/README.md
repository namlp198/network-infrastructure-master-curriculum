<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M01 — Computer Networking Fundamentals

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [1.1](lessons/1.1-network-concepts.md) | Network concepts | đã viết |
| [1.2](lessons/1.2-network-devices.md) | Network devices | đã viết |
| [1.3](lessons/1.3-physical-transmission.md) | Physical transmission | đã viết |
| [1.4](lessons/1.4-performance-fundamentals.md) | Performance fundamentals | đã viết |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-01-01](labs/LAB-01-01.md) | Kết nối LAN vật lý (hoặc lab ảo hóa nối card thật) giữa hai máy qua switch; kiểm tra link speed, duplex và auto-negotiation bằng `ethtool`. | đã viết |
| [LAB-01-02](labs/LAB-01-02.md) | Dùng `ping` với các kích thước gói khác nhau để quan sát sự thay đổi RTT theo serialization delay. | đã viết |
| [LAB-01-03](labs/LAB-01-03.md) | Dùng `iperf3` đo TCP throughput tối đa, tính tỉ lệ goodput so với tốc độ link vật lý (trừ overhead Ethernet/IP/TCP). | đã viết |
| [LAB-01-04](labs/LAB-01-04.md) | Đo UDP jitter và loss ở các mức băng thông dưới ngưỡng và vượt ngưỡng link. | đã viết |
| [LAB-01-05](labs/LAB-01-05.md) | Bắt và đối chiếu cấu trúc Ethernet frame trên dây với kết quả đo khi chuyển một đầu sang kết nối Wi-Fi. | đã viết |

## Đề cương (trích giáo trình)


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
