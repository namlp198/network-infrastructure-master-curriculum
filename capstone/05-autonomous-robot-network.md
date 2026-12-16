<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# Project 05 — Autonomous Robot & Fleet Network Architecture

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
