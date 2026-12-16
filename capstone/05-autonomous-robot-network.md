<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# Project 05 — Autonomous Robot Network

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
