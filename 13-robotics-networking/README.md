<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M13 — Robotics & Autonomous Systems Networking [Robotics]

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [13.1](lessons/13.1-kien-truc-mang-robot.md) | Kiến trúc mạng robot | khung |
| [13.2](lessons/13.2-ros-2-middleware-qua-mang.md) | ROS 2 middleware qua mạng | khung |
| [13.3](lessons/13.3-dong-bo-thoi-gian-tren-robot.md) | Đồng bộ thời gian trên robot | khung |
| [13.4](lessons/13.4-ket-noi-ngoai-troi-va-rtk.md) | Kết nối ngoài trời và RTK | khung |
| [13.5](lessons/13.5-truy-cap-tu-xa-va-bao-mat-robot.md) | Truy cập từ xa và bảo mật robot | khung |
| [13.6](lessons/13.6-fail-safe-va-hanh-vi-khi-mat-mang.md) | Fail-safe và hành vi khi mất mạng | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-13-01](labs/LAB-13-01.md) | Vẽ topology onboard + offboard cho robot của bạn; lập IP plan onboard cố định và bảng băng thông sensor. | khung |
| [LAB-13-02](labs/LAB-13-02.md) | Chạy hai node ROS 2 trên hai máy qua dây; capture và nhận diện SPDP/SEDP trong Wireshark; tính port theo `ROS_DOMAIN_ID`. | khung |
| [LAB-13-03](labs/LAB-13-03.md) | Lặp lại lab 2 qua Wi-Fi; dùng `tc netem` thêm loss 1–5% và đo `ros2 topic hz/delay` với QoS reliable và best-effort. | khung |
| [LAB-13-04](labs/LAB-13-04.md) | Gửi topic `PointCloud2` qua Wi-Fi; quan sát IP fragmentation, mất message; tune `rmem_max` và buffer của DDS rồi đo lại. | khung |
| [LAB-13-05](labs/LAB-13-05.md) | Tắt multicast, cấu hình Discovery Server (Fast DDS) hoặc peer list (Cyclone DDS); thử rmw_zenoh với Zenoh router; so sánh thời gian discovery và lượng traffic discovery. | khung |
| [LAB-13-06](labs/LAB-13-06.md) | Cho ROS 2 chạy qua WireGuard giữa robot và máy operator ở subnet khác. | khung |
| [LAB-13-07](labs/LAB-13-07.md) | Đánh dấu DSCP cho traffic command, kiểm tra trên AP (liên kết M06 lab 11). | khung |
| [LAB-13-08](labs/LAB-13-08.md) | Đồng bộ PTP giữa compute và một sensor hoặc máy thứ hai; ghi offset theo thời gian; kiểm tra timestamp trong header message ROS 2. | khung |
| [LAB-13-09](labs/LAB-13-09.md) | Kết nối NTRIP caster qua cellular hoặc Wi-Fi, ghi lại tuổi correction và trạng thái RTK; ngắt mạng có chủ đích và ghi lại diễn biến fix → float. | khung |
| [LAB-13-10](labs/LAB-13-10.md) | Thử nghiệm fail-safe: ngắt Wi-Fi trong lúc robot chạy (trong vùng kiểm soát, tốc độ thấp), ghi lại thời gian phát hiện, hành vi và thời gian phục hồi. | khung |

## Đề cương (trích giáo trình)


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
