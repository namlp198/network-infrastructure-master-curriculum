<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M02 — OSI & TCP/IP Protocol Architecture

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [2.1](lessons/2.1-osi-model.md) | OSI model | đã viết |
| [2.2](lessons/2.2-tcp-ip-model-va-qua-trinh-dong-goi.md) | TCP/IP model và quá trình đóng gói | đã viết |
| [2.3](lessons/2.3-ethernet-va-arp.md) | Ethernet và ARP | đã viết |
| [2.4](lessons/2.4-internet-protocol-ipv4-ipv6.md) | Internet Protocol (IPv4 & IPv6) | đã viết |
| [2.5](lessons/2.5-transport-layer-tcp-udp-quic.md) | Transport layer (TCP, UDP & QUIC) | đã viết |
| [2.6](lessons/2.6-application-protocols-tls-fundamentals.md) | Application protocols & TLS fundamentals | đã viết |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-02-01](labs/LAB-02-01.md) | Bắt và giải phẫu toàn bộ quá trình ARP (IPv4) và ICMPv6 Neighbor Solicitation/Advertisement (IPv6) khi hai host lần đầu giao tiếp. | đã viết |
| [LAB-02-02](labs/LAB-02-02.md) | Phân tích một phiên TCP hoàn chỉnh trong Wireshark: handshake, trao đổi MSS/Window Scale, biến thiên Seq/Ack và quá trình đóng kết nối. | đã viết |
| [LAB-02-03](labs/LAB-02-03.md) | Thực hiện truy vấn DNS bằng `dig` (+trace), bắt gói để đối chiếu Transaction ID, cờ phản hồi và TTL. | đã viết |
| [LAB-02-04](labs/LAB-02-04.md) | Viết cặp TCP client/server và UDP client/server ngắn bằng Python; bắt gói trên loopback/veth để quan sát trực tiếp hành vi phân mảnh luồng byte của TCP so với ranh giới bản tin của UDP. | đã viết |
| [LAB-02-05](labs/LAB-02-05.md) | Dùng `ping -M do` và `traceroute`/`tracepath` để kiểm chứng cơ chế giảm TTL/Hop Limit và thông điệp ICMP Time Exceeded / Fragmentation Needed. | đã viết |
| [LAB-02-06](labs/LAB-02-06.md) | Bắt một phiên truy cập HTTPS (TLS 1.3) và một phiên HTTP/3 (QUIC qua UDP/443) bằng Wireshark để so sánh số vòng bắt tay (RTT) trước khi dữ liệu ứng dụng được truyền. | đã viết |

## Đề cương (trích giáo trình)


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
