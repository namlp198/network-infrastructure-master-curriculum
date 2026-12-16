<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M10 — Network Monitoring & Troubleshooting

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [10.1](lessons/10.1-phuong-phap-luan-troubleshooting-co-he-thong.md) | Phương pháp luận Troubleshooting có hệ thống | khung |
| [10.2](lessons/10.2-danh-muc-benh-ly-hieu-nang-thuc-te-performance-pat.md) | Danh mục bệnh lý hiệu năng thực tế (Performance Pathology) | khung |
| [10.3](lessons/10.3-he-thong-observability-telemetry.md) | Hệ thống Observability & Telemetry | khung |
| [10.4](lessons/10.4-ban-do-cong-cu-chan-doan-cot-loi.md) | Bản đồ công cụ chẩn đoán cốt lõi | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-10-01](labs/LAB-10-01.md) | Dựng stack giám sát **Prometheus (`node_exporter` + `snmp_exporter` + `blackbox_exporter`) + Grafana** theo dõi toàn bộ router, switch và server trong lab; đo và lưu **Baseline hiệu năng** khi mạng khỏe mạnh. | khung |
| [LAB-10-02](labs/LAB-10-02.md) | Cấu hình cảnh báo có điều kiện (ví dụ link backup rơi, tỉ lệ drop gói > 1% trong 3 phút, thời gian phản hồi DNS > 200 ms) và kiểm thử quy trình kích hoạt/khôi phục cảnh báo. | khung |
| [LAB-10-03](labs/LAB-10-03.md) | **Phòng thi "Break & Fix" mù (6 kịch bản lỗi phức hợp):** nạp một topology đã bị gài sẵn 6 lỗi ẩn (gồm: MTU blackhole trên tunnel, định tuyến bất đối xứng làm drop firewall state, thiếu IGMP querier, xóa nhầm nhãn DSCP tại hop giữa, chặn ICMPv6 và tràn UDP receive buffer trên host). | khung |
| [LAB-10-04](labs/LAB-10-04.md) | Thu thập bằng chứng (`.pcap`, counters, bảng route) cho từng kịch bản, khôi phục dịch vụ mà không dùng cách "cấu hình lại từ đầu" và viết 1 báo cáo **Incident RCA** hoàn chỉnh. | khung |

## Đề cương (trích giáo trình)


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
