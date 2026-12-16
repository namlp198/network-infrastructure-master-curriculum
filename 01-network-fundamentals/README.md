<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M01 — Computer Networking Fundamentals

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [1.1](lessons/1.1-network-concepts.md) | Network concepts | khung |
| [1.2](lessons/1.2-network-devices.md) | Network devices | khung |
| [1.3](lessons/1.3-physical-transmission.md) | Physical transmission | khung |
| [1.4](lessons/1.4-performance-fundamentals.md) | Performance fundamentals | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-01-01](labs/LAB-01-01.md) | Dựng LAN đơn giản giữa hai máy tính qua switch. | khung |
| [LAB-01-02](labs/LAB-01-02.md) | Kiểm tra tốc độ link và duplex. | khung |
| [LAB-01-03](labs/LAB-01-03.md) | Dùng `ping` kiểm tra kết nối. | khung |
| [LAB-01-04](labs/LAB-01-04.md) | Dùng `iperf3` đo TCP throughput và UDP jitter/loss. | khung |
| [LAB-01-05](labs/LAB-01-05.md) | Quan sát Ethernet frame bằng Wireshark. | khung |
| [LAB-01-06](labs/LAB-01-06.md) | So sánh kết quả giữa kết nối dây và Wi-Fi. | khung |

## Đề cương (trích giáo trình)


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
