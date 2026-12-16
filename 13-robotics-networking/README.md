<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M13 — Robotics & Autonomous Systems Networking [Robotics]

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [13.1](lessons/13.1-kien-truc-hai-mien-mang-tren-robot-onboard-vs-offb.md) | Kiến trúc hai miền mạng trên Robot (Onboard vs Offboard) | khung |
| [13.2](lessons/13.2-ros-2-middleware-dds-zenoh-duoi-goc-nhin-ky-su-man.md) | ROS 2 Middleware (DDS & Zenoh) dưới góc nhìn Kỹ sư Mạng | khung |
| [13.3](lessons/13.3-dong-bo-thoi-gian-cam-bien-tren-robot.md) | Đồng bộ thời gian cảm biến trên Robot | khung |
| [13.4](lessons/13.4-ket-noi-di-dong-ngoai-troi-multi-wan-failover-rtk.md) | Kết nối di động ngoài trời, Multi-WAN Failover & RTK/NTRIP | khung |
| [13.5](lessons/13.5-bao-mat-robot-truy-cap-bao-tri-tu-xa.md) | Bảo mật Robot & Truy cập bảo trì từ xa | khung |
| [13.6](lessons/13.6-thiet-ke-fail-safe-va-phuc-hoi-khi-su-co-mang.md) | Thiết kế Fail-Safe và phục hồi khi sự cố mạng | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-13-01](labs/LAB-13-01.md) | Thiết kế kiến trúc mạng **Onboard + Offboard** hoàn chỉnh cho một mẫu robot tự hành: lập bảng IP Onboard tiêu chuẩn hóa (tái sử dụng cho mọi robot), bảng IP Offboard/Overlay theo ID robot và tính bảng ngân sách băng thông cảm biến. | khung |
| [LAB-13-02](labs/LAB-13-02.md) | Chạy 2 node ROS 2 qua mạng dây, bắt gói trong Wireshark để giải phẫu bản tin **RTPS SPDP/SEDP**, tự tay tính cổng UDP theo `ROS_DOMAIN_ID` và viết bộ rule `nftables` chỉ mở đúng dải cổng đó. | khung |
| [LAB-13-03](labs/LAB-13-03.md) | Đưa giao tiếp ROS 2 lên Wi-Fi kết hợp `tc netem` bơm `2–5% packet loss`: đo và so sánh `ros2 topic hz` / `delay` giữa các tổ hợp QoS (`RELIABLE` vs `BEST_EFFORT`) trên chủ đề lệnh điều khiển tần số cao và chủ đề dữ liệu lớn **`PointCloud2`** (quan sát trực tiếp hiện tượng mất gói do IP fragmentation, sau đó tinh chỉnh `net.core.rmem_max` + nén/downsample để khắc phục). | khung |
| [LAB-13-04](labs/LAB-13-04.md) | Tắt hoàn toàn multicast; triển khai so sánh **Cyclone DDS Unicast / Fast DDS Discovery Server** với **`rmw_zenoh` qua Zenoh Router** xuyên qua hai subnet khác nhau và đo lượng băng thông nền (discovery overhead) tiết kiệm được. | khung |
| [LAB-13-05](labs/LAB-13-05.md) | Thiết lập kịch bản **Multi-WAN Failover (Wi-Fi + 4G/mạng dự phòng mô phỏng CGNAT) bọc dưới đường hầm WireGuard** nối về VPN Hub: rút kết nối Wi-Fi đột ngột và đo thời gian chuyển sang đường dự phòng trong khi phiên Zenoh/ROS 2 và SSH qua IP WireGuard vẫn được duy trì. | khung |
| [LAB-13-06](labs/LAB-13-06.md) | Đồng bộ thời gian **PTP (`ptp4l` + `phc2sys`)** giữa máy tính robot và cảm biến Ethernet (hoặc node mô phỏng cảm biến thứ hai); ghi đồ thị sai lệch đồng hồ và kiểm chứng độ khớp timestamp trong `header.stamp` của bản tin ROS 2. | khung |
| [LAB-13-07](labs/LAB-13-07.md) | Kết nối luồng hiệu chỉnh **NTRIP/RTCM** (tới caster thật hoặc caster giả lập), ghi nhận quá trình chuyển trạng thái `RTK Fixed → Float` theo tuổi dữ liệu khi ngắt kết nối có chủ đích và kiểm thử trọn vẹn bảng **Fail-Safe & Self-Recovery** của robot trong khu vực an toàn. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Thiết kế, tinh chỉnh, đo kiểm và đảm bảo an toàn vận hành cho hệ thống mạng của robot tự hành: từ mạng cảm biến tốc độ cao trên thân robot (onboard), truyền thông ROS 2 middleware qua không dây, đồng bộ thời gian cảm biến phục vụ SLAM, chuyển mạch mượt giữa Wi-Fi và 4G/5G ngoài trời (kèm dữ liệu định vị RTK) đến hành vi fail-safe khi mất liên lạc.

> [!IMPORTANT]
> Module này tổng hợp trực tiếp các nền tảng đã xây dựng từ `M03.5` (Multicast L2 & 802.1p), `M05.4–5.5` (Multicast & QoS), `M06` (Wi-Fi Roaming & WMM), `M07` (Linux Kernel tuning, `tc` & WireGuard) và `M11.3` (PTP).

### 13.1. Kiến trúc hai miền mạng trên Robot (Onboard vs Offboard)

- Tách biệt rạch ròi hai miền mạng với yêu cầu hoàn toàn trái ngược:
  - **Onboard Network (Mạng nội bộ trên thân robot):** nối máy tính trung tâm (ví dụ Jetson Orin / x86 IPC), cảm biến băng thông lớn (3D LiDAR, Depth/GigE Camera), bộ điều khiển nhúng (MCU/PLC an toàn) qua switch Ethernet công nghiệp đặt trên robot.
  - **Offboard Network (Mạng kết nối hạ tầng):** giao tiếp không dây (Wi-Fi / 4G / 5G) nối robot với Fleet Manager, trạm điều hành (Operator), máy chủ NTRIP/Cloud và kỹ sư bảo trì.
- Quyết định kiến trúc cốt lõi: **Robot đóng vai trò Router/Firewall cô lập hoàn toàn miền Onboard** (chỉ mở cổng/bridge những luồng cần thiết ra Offboard) thay vì bridge phẳng miền Onboard ra mạng Wi-Fi nhà xưởng — phân tích lợi ích sống còn về chống bão discovery, bảo mật MCU/cảm biến và khả năng dùng **cùng một bảng IP Onboard cố định giống hệt nhau để nhân bản hàng loạt cho 100 robot**.
- Lựa chọn phần cứng Onboard: switch công nghiệp chịu rung (đầu nối M12 D-coded/X-coded, nguồn DC dải rộng từ pin robot, PoE cấp cho camera/sensor), tính toán ngân sách băng thông thực của cảm biến (Point cloud LiDAR thô, luồng ảnh chưa nén → khi nào cổng `100 Mbit/s` bị nghẽn và bắt buộc lên `1 Gbit/s` hoặc `2.5G/10G`).
- Giao tiếp với MCU điều khiển truyền động: Ethernet UDP khung nhỏ có số thứ tự + CRC, **micro-ROS** (XRCE-DDS Agent chạy trên compute) hoặc CAN/EtherCAT; thiết kế cơ chế **Hardware/Software Watchdog** dừng động cơ êm ái nếu mất lệnh quá ngưỡng mili-giây quy định.
- Ràng buộc giao diện mạng (Interface Pinning): cấu hình tường minh để traffic nội bộ ROS 2 không bao giờ vô tình rò rỉ hoặc phát quảng bá discovery tràn ra card Wi-Fi/4G.

### 13.2. ROS 2 Middleware (DDS & Zenoh) dưới góc nhìn Kỹ sư Mạng

- Ngăn xếp truyền thông ROS 2: `rclcpp/rclpy` → `rmw` (ROS Middleware Interface) → **DDS/RTPS** (**Fast DDS**, **Cyclone DDS**) hoặc **Zenoh** (**`rmw_zenoh`** — middleware Tier 1 chính thức từ ROS 2 Kilted, thiết kế tối ưu cho mạng không dây, WAN và đội robot lớn).
- Cơ chế khám phá của DDS-RTPS ở mức gói tin: hai pha **SPDP** (Simple Participant Discovery Protocol — quảng bá sự hiện diện định kỳ qua multicast) và **SEDP** (Simple Endpoint Discovery Protocol — trao đổi toàn bộ thông tin Topic/Type/QoS giữa mọi cặp node qua unicast reliable → gây hiện tượng bùng nổ lưu lượng bình phương $O(N^2)$ khi nhiều robot/node chung một miền mạng!).
- Công thức ánh xạ cổng chuẩn của RTPS để viết Firewall Rule không cần mở toang toàn bộ UDP:
  - Địa chỉ multicast mặc định: `239.255.0.1`.
  - Cổng cơ sở với `PB = 7400`, `DG = 250`: `Discovery Multicast Port = 7400 + 250 × domain_id` (ví dụ `ROS_DOMAIN_ID=0` dùng UDP `7400`, user multicast `7401`, unicast `7410+`).
- Kiểm soát phạm vi khám phá hiện đại: sử dụng `ROS_DOMAIN_ID` kết hợp **`ROS_AUTOMATIC_DISCOVERY_RANGE`** (`SUBNET`, `LOCALHOST`, `OFF`) và **`ROS_STATIC_PEERS`** (thay thế hoàn toàn biến cũ `ROS_LOCALHOST_ONLY` đã bị deprecated từ ROS 2 Iron).
- Loại bỏ hoàn toàn sự phụ thuộc vào Multicast trên Wi-Fi / khác Subnet / qua VPN bằng 3 kiến trúc chuẩn:
  1. **Fast DDS Discovery Server** (mô hình Client-Server cho khâu khám phá).
  2. **Cyclone DDS Unicast Peer List** (tắt `AllowMulticast` trong cấu hình XML, ghim chặt `<NetworkInterface>`).
  3. **`rmw_zenoh` + Zenoh Router (`zenohd`)**: gom toàn bộ kết nối ngoài robot qua một phiên TCP/QUIC/TLS gọn nhẹ duy nhất, giảm lưu lượng discovery nền trên sóng Wi-Fi (mức giảm phụ thuộc hệ thống, phải tự đo).
- Ánh xạ **ROS 2 QoS Profile** sang hành vi thực trên mạng suy hao:
  - `RELIABLE` vs `BEST_EFFORT`: vì sao đặt `RELIABLE` với `KEEP_ALL` hoặc `depth` lớn cho dữ liệu cảm biến tần số cao qua Wi-Fi chập chờn lại gây bão phát lại (retransmission storm) và làm trễ treo toàn bộ hệ thống.
  - Sử dụng `DEADLINE`, `LIVELINESS` và `LIFESPAN` để phát hiện dữ liệu quá đát hoặc đứt đường điều khiển.
- Xử lý **Message kích thước lớn** (Image, `PointCloud2`, OccupancyGrid) qua UDP:
  - Nguy cơ **IP Fragmentation**: một message 300 KB bị cắt thành hơn 200 mảnh IP `1500 byte`; chỉ cần rớt **1 mảnh duy nhất** là Kernel hủy cả message. Với khoảng 208 mảnh và loss độc lập 0,5% mỗi mảnh, xác suất mất một message là `1 − 0,995^208 ≈ 65%` (mô hình đơn giản: chưa tính retry ở lớp MAC, phân mảnh ở lớp DDS và phát lại của `RELIABLE`).
  - Khắc phục: tăng bộ đệm nhận của Linux Kernel (`net.core.rmem_max`, `net.core.rmem_default`, `ipfrag_high_thresh`), cấu hình kích thước fragment/socket buffer trong XML của DDS, bật **Shared Memory / Loaned Messages (Zero-Copy)** cho giao tiếp nội bộ trên cùng máy compute, và tuân thủ nguyên tắc kiến trúc: **không bao giờ đẩy raw point cloud/raw camera qua Wi-Fi offboard** (phải downsample, nén H.264/H.265/WebRTC hoặc chỉ trích xuất bản đồ nhẹ/trạng thái gửi về trạm điều hành).
- Gắn nhãn ưu tiên **DSCP** theo từng kênh transport của DDS/Zenoh để liên thông với hàng đợi Linux `tc` và Wi-Fi WMM (`AC_VO`/`AC_VI`).
- Bộ công cụ chẩn đoán chuyên dụng: `ros2 doctor --report`, `ros2 topic hz / bw / delay`, `ros2 multicast send / receive` và trình giải mã **RTPS Dissector** có sẵn trong Wireshark.

### 13.3. Đồng bộ thời gian cảm biến trên Robot

- Tác động vật lý lên thuật toán SLAM & Sensor Fusion: khi robot đang quay với vận tốc góc $90^\circ/\text{s}$, chỉ cần đồng hồ giữa LiDAR và IMU/Odometry lệch nhau **10 ms** là đám mây điểm đã bị xoay sai gần **$1^\circ$** (tương đương sai số vị trí ~17 cm ở khoảng cách 10 m), gây nhòe bản đồ hoặc trượt định vị.
- Thiết kế cây đồng bộ thời gian trên Robot:
  - **Ngoài trời (có GNSS):** bộ thu GNSS cấp xung phần cứng **1PPS + NMEA** vào máy tính trung tâm (chrony/gpsd) → máy tính trung tâm chạy `ptp4l` đóng vai trò **PTP Grandmaster** phát thời gian chuẩn qua cổng Ethernet Onboard xuống LiDAR và Camera công nghiệp.
  - **Trong nhà (không có GNSS):** máy tính trung tâm đồng bộ với NTP/PTP server của nhà xưởng (hoặc tự làm local clock ổn định) và vẫn làm PTP Master cho toàn bộ cảm biến Onboard để giữ độ lệch tương đối giữa các cảm biến ở mức micro-giây.
- Đọc datasheet cảm biến để cấu hình đúng chuẩn đồng bộ (IEEE 1588v2 PTP, IEEE 802.1AS gPTP hay chân kích phần cứng PPS/Trigger) và kiểm tra trường `header.stamp` của bản tin ROS 2 (phân biệt thời điểm phần cứng cảm biến chụp dữ liệu với thời điểm driver Linux nhận gói tin).

### 13.4. Kết nối di động ngoài trời, Multi-WAN Failover & RTK/NTRIP

- Đặc tính kết nối ngoài trời: kết hợp vùng phủ **Outdoor Wi-Fi** (băng thông cao, trễ thấp, miễn phí cước dữ liệu trong khuôn viên) với **Cellular 4G/5G** (phủ rộng khắp nhưng chịu **CGNAT của nhà mạng** không thể kết nối trực tiếp từ ngoài vào, RTT biến thiên và tính cước theo dung lượng).
- **Kiến trúc Multi-WAN Seamless/Fast Failover qua WireGuard Overlay:**
  - Vì sao chỉ đổi default route thông thường giữa `wlan0` và `wwan0` (modem 4G/5G) sẽ làm đổi IP nguồn và đánh sập mọi phiên TCP/SSH/Zenoh/NTRIP?
  - Giải pháp chuẩn: robot chủ động nối đường hầm **WireGuard** (có IP định danh nội bộ cố định cho từng robot) về **Cloud/On-Prem VPN Hub** (xem `M09.5`); kết hợp giám sát chất lượng đường truyền (link health probe / policy routing) để khi `wlan0` suy hao dưới ngưỡng RSSI/loss, gói UDP của WireGuard chuyển sang đi qua `wwan0` — VPN Hub tự động cập nhật endpoint mới của peer (WireGuard built-in roaming) mà **không làm đứt địa chỉ IP overlay hay phiên kết nối bên trong**.
- Truyền vận dữ liệu hiệu chỉnh định vị chính xác **GNSS-RTK**:
  - Giao thức **NTRIP** (client kết nối tới NTRIP Caster và Mountpoint qua HTTP/TCP) nhận luồng bản tin **RTCM 3.x** (băng thông rất nhỏ, chỉ cỡ `5–20 kbps`, nhưng đòi hỏi tính liên tục đều đặn mỗi giây).
  - Hành vi suy giảm theo tuổi dữ liệu hiệu chỉnh (**Age of Differential / Correction**): khi đứt mạng quá 10–30 giây, bộ thu GNSS tụt trạng thái từ **`RTK Fixed` (cm)** → **`RTK Float` (dm)** → **`Single/Standalone` (m)**; thiết kế logic điều khiển robot giảm tốc hoặc chuyển sang dựa vào LiDAR/Wheel Odometry khi mất `RTK Fixed`.

### 13.5. Bảo mật Robot & Truy cập bảo trì từ xa

- Quản trị đội robot từ xa an toàn qua lớp overlay WireGuard: phân quyền bằng tường lửa tại VPN Hub và ngay trên `nftables` của robot để *Operator*, *Fleet Server* và *Kỹ sư bảo trì* chỉ chạm tới đúng cổng dịch vụ được cấp phép.
- Khóa chặt bề mặt tấn công trên robot: SSH chỉ nhận khóa/chứng chỉ, tắt mật khẩu; chặn hoàn toàn cổng DDS/RTPS và dịch vụ Onboard trên các interface thô `wlan0`/`wwan0` (chỉ cho phép lưu lượng đã xác thực đi qua `wg0` hoặc kênh Zenoh mTLS).
- Quy trình cập nhật phần mềm/OTA và thu thập dữ liệu trên đường truyền chập chờn: tải ngầm có resume, kiểm chứng chữ ký số/checksum, cơ chế A/B rollback tự động nếu khởi động lỗi; đệm log/telemetry cục bộ trên ổ đĩa (store-and-forward) khi robot đi vào vùng mất sóng.

### 13.6. Thiết kế Fail-Safe và phục hồi khi sự cố mạng

- Lập ma trận phân loại sự cố mạng cụ thể (không gộp chung một khái niệm mơ hồ "mất mạng"):
  1. Gián đoạn ngắn dưới ngưỡng roaming (`< 150–300 ms`).
  2. Mất hẳn sóng Wi-Fi (đang chuyển sang 4G hoặc vùng chết sóng).
  3. Mất kết nối tới Fleet Server / Operator trong khi robot vẫn tự hành cục bộ bình thường.
  4. Mất luồng hiệu chỉnh NTRIP/RTK.
  5. Mất giao tiếp với một cảm biến/MCU trên mạng **Onboard** (nghiêm trọng nhất, phải dừng an toàn ngay lập tức!).
- Tinh chỉnh bộ đếm **Heartbeat / Liveliness Timeout**: đủ ngắn để đảm bảo an toàn khi điều khiển từ xa (teleoperation), nhưng phải dài hơn thời gian roaming thực đo ở `M06` để robot không bị giật phanh khẩn cấp oan mỗi lần chuyển AP.
- **Nguyên tắc an toàn máy móc bắt buộc:** hệ thống dừng khẩn cấp (**E-Stop**) và mạch an toàn chống va chạm cục bộ (Safety LiDAR / Bumper / Safety PLC) phải hoạt động **độc lập hoàn toàn với mạng Wi-Fi/4G thông thường**; chỉ dùng giao thức an toàn không dây chuyên dụng (như PROFIsafe / CIP Safety) khi toàn bộ chuỗi thiết bị đạt chứng nhận an toàn tương ứng.
- Kiểm thử khả năng tự phục hồi (Self-Recovery): tự động nối lại VPN/Zenoh/DDS discovery và đồng bộ lại trạng thái nhiệm vụ với Fleet Server khi có sóng trở lại mà không cần con người chạy ra khởi động lại robot.

### Bài lab

1. Thiết kế kiến trúc mạng **Onboard + Offboard** hoàn chỉnh cho một mẫu robot tự hành: lập bảng IP Onboard tiêu chuẩn hóa (tái sử dụng cho mọi robot), bảng IP Offboard/Overlay theo ID robot và tính bảng ngân sách băng thông cảm biến.
2. Chạy 2 node ROS 2 qua mạng dây, bắt gói trong Wireshark để giải phẫu bản tin **RTPS SPDP/SEDP**, tự tay tính cổng UDP theo `ROS_DOMAIN_ID` và viết bộ rule `nftables` chỉ mở đúng dải cổng đó.
3. Đưa giao tiếp ROS 2 lên Wi-Fi kết hợp `tc netem` bơm `2–5% packet loss`: đo và so sánh `ros2 topic hz` / `delay` giữa các tổ hợp QoS (`RELIABLE` vs `BEST_EFFORT`) trên chủ đề lệnh điều khiển tần số cao và chủ đề dữ liệu lớn **`PointCloud2`** (quan sát trực tiếp hiện tượng mất gói do IP fragmentation, sau đó tinh chỉnh `net.core.rmem_max` + nén/downsample để khắc phục).
4. Tắt hoàn toàn multicast; triển khai so sánh **Cyclone DDS Unicast / Fast DDS Discovery Server** với **`rmw_zenoh` qua Zenoh Router** xuyên qua hai subnet khác nhau và đo lượng băng thông nền (discovery overhead) tiết kiệm được.
5. Thiết lập kịch bản **Multi-WAN Failover (Wi-Fi + 4G/mạng dự phòng mô phỏng CGNAT) bọc dưới đường hầm WireGuard** nối về VPN Hub: rút kết nối Wi-Fi đột ngột và đo thời gian chuyển sang đường dự phòng trong khi phiên Zenoh/ROS 2 và SSH qua IP WireGuard vẫn được duy trì.
6. Đồng bộ thời gian **PTP (`ptp4l` + `phc2sys`)** giữa máy tính robot và cảm biến Ethernet (hoặc node mô phỏng cảm biến thứ hai); ghi đồ thị sai lệch đồng hồ và kiểm chứng độ khớp timestamp trong `header.stamp` của bản tin ROS 2.
7. Kết nối luồng hiệu chỉnh **NTRIP/RTCM** (tới caster thật hoặc caster giả lập), ghi nhận quá trình chuyển trạng thái `RTK Fixed → Float` theo tuổi dữ liệu khi ngắt kết nối có chủ đích và kiểm thử trọn vẹn bảng **Fail-Safe & Self-Recovery** của robot trong khu vực an toàn.

### Tiêu chí hoàn thành

- Thiết kế được kiến trúc tách miền Onboard/Offboard sạch sẽ, bảo mật và có thể nhân bản hàng loạt cho đội nhiều robot.
- Tính chính xác cổng RTPS, đọc được bản tin DDS/Zenoh trong Wireshark và cấu hình thành công ROS 2 chạy ổn định không cần multicast qua Wi-Fi, đa subnet và WireGuard VPN.
- Chứng minh bằng số đo lý do không truyền raw point cloud qua Wi-Fi cùng hiệu quả của việc tuning UDP buffer và đánh dấu DSCP/WMM cho kênh điều khiển.
- Hoàn thiện ma trận Failure-Mode kèm số đo thực nghiệm về thời gian phát hiện lỗi, hành vi dừng/giảm cấp an toàn và thời gian tự phục hồi khi có mạng trở lại.
