<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M10 — Network Monitoring & Troubleshooting

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [10.1](lessons/10.1-troubleshooting-methodology.md) | Troubleshooting methodology | khung |
| [10.2](lessons/10.2-performance-troubleshooting.md) | Performance troubleshooting | khung |
| [10.3](lessons/10.3-monitoring-systems.md) | Monitoring systems | khung |
| [10.4](lessons/10.4-core-tools.md) | Core tools | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-10-01](labs/LAB-10-01.md) | Xây dựng dashboard giám sát router, switch và server. | khung |
| [LAB-10-02](labs/LAB-10-02.md) | Thiết lập cảnh báo interface down. | khung |
| [LAB-10-03](labs/LAB-10-03.md) | Đo baseline latency, loss và throughput. | khung |
| [LAB-10-04](labs/LAB-10-04.md) | Tạo lỗi DNS, MTU, route, firewall, IGMP querier và DSCP re-marking trong lab (người khác tạo lỗi, người học tìm nguyên nhân). | khung |
| [LAB-10-05](labs/LAB-10-05.md) | Dùng packet capture xác định nguyên nhân. | khung |
| [LAB-10-06](labs/LAB-10-06.md) | Phân tích TCP retransmission. | khung |
| [LAB-10-07](labs/LAB-10-07.md) | Tạo báo cáo sự cố có timeline, bằng chứng và root cause. | khung |

## Đề cương (trích giáo trình)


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
