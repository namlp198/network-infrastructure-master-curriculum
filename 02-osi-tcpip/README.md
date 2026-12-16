<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M02 — OSI & TCP/IP Protocol Architecture

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [2.1](lessons/2.1-osi-model.md) | OSI model | khung |
| [2.2](lessons/2.2-tcp-ip-model.md) | TCP/IP model | khung |
| [2.3](lessons/2.3-ethernet-va-arp.md) | Ethernet và ARP | khung |
| [2.4](lessons/2.4-internet-protocol.md) | Internet Protocol | khung |
| [2.5](lessons/2.5-transport-layer.md) | Transport layer | khung |
| [2.6](lessons/2.6-application-protocols.md) | Application protocols | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-02-01](labs/LAB-02-01.md) | Bắt và phân tích ARP request/reply. | khung |
| [LAB-02-02](labs/LAB-02-02.md) | Phân tích TCP three-way handshake trong Wireshark. | khung |
| [LAB-02-03](labs/LAB-02-03.md) | Quan sát DNS query và response. | khung |
| [LAB-02-04](labs/LAB-02-04.md) | So sánh TCP và UDP bằng `iperf3`. | khung |
| [LAB-02-05](labs/LAB-02-05.md) | Quan sát ICMP và TTL bằng `ping`/`traceroute`. | khung |
| [LAB-02-06](labs/LAB-02-06.md) | Viết TCP client/server đơn giản bằng Python. | khung |
| [LAB-02-07](labs/LAB-02-07.md) | Dùng `tcpdump` lọc packet theo host, port và protocol. | khung |

## Đề cương (trích giáo trình)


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
