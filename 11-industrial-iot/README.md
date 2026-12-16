<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M11 — Industrial Networking & IoT

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [11.1](lessons/11.1-industrial-ethernet-zero-loss-redundancy.md) | Industrial Ethernet & Zero-Loss Redundancy | khung |
| [11.2](lessons/11.2-giao-thuc-cong-nghiep-iot.md) | Giao thức công nghiệp & IoT | khung |
| [11.3](lessons/11.3-dong-bo-thoi-gian-chinh-xac-ptp-time-sensitive-net.md) | Đồng bộ thời gian chính xác (PTP) & Time-Sensitive Networking (TSN) | khung |
| [11.4](lessons/11.4-ket-noi-khong-day-trong-cong-nghiep.md) | Kết nối không dây trong công nghiệp | khung |
| [11.5](lessons/11.5-bao-mat-mang-ot-iec-62443-purdue-model.md) | Bảo mật mạng OT (IEC 62443 & Purdue Model) | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-11-01](labs/LAB-11-01.md) | Thiết kế kiến trúc phân vùng theo mô hình Purdue (Enterprise IT — IDMZ — SCADA/Historian — Cell/PLC Zone) trên lab firewall và viết bộ luật Conduit chỉ cho phép luồng dữ liệu qua broker/historian ở IDMZ. | khung |
| [LAB-11-02](labs/LAB-11-02.md) | Dựng mô phỏng giao tiếp PLC–SCADA bằng **Modbus TCP** (Python `pymodbus`) và luồng telemetry qua **MQTT Broker có bật TLS**; bắt gói để so sánh mức độ phơi bày dữ liệu rõ (cleartext) của Modbus TCP với MQTT/TLS. | khung |
| [LAB-11-03](labs/LAB-11-03.md) | Thực nghiệm đồng bộ thời gian **PTP (`linuxptp`)** giữa hai máy có NIC hỗ trợ hardware timestamping (`ethtool -T`): chạy `ptp4l` + `phc2sys`, bơm tải nghẽn nền và ghi lại đồ thị sai lệch (offset from master) so sánh giữa *Hardware Timestamping*, *Software Timestamping* và *NTP (`chronyc tracking`)*. | khung |
| [LAB-11-04](labs/LAB-11-04.md) | Thiết kế ring redundancy (MRP hoặc RSTP) trên thiết bị hoặc mô phỏng hỗ trợ; cắt một liên kết và đo thời gian khôi phục bằng luồng UDP có sequence number. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Nắm vững sự khác biệt cốt lõi giữa mạng văn phòng (IT) và mạng điều khiển công nghiệp (OT), thiết kế hạ tầng có tính tất định (determinism), dự phòng không gián đoạn, đồng bộ thời gian chính xác tới micro-giây và bảo mật an toàn vận hành.

### 11.1. Industrial Ethernet & Zero-Loss Redundancy

- Đặc thù môi trường nhà máy/ngoài trời: dải nhiệt rộng (`-40°C` đến `75°C`), tản nhiệt không quạt, nguồn DC kép trên thanh DIN-rail, rung xóc cơ khí (đầu nối khóa ren M12), chống nhiễu điện từ trường mạnh từ biến tần/động cơ.
- Vì sao RSTP tiêu chuẩn đôi khi chưa đủ nhanh cho dây chuyền điều khiển chuyển động chu kỳ vài ms.
- Các chuẩn dự phòng mạng công nghiệp (họ **IEC 62439**):
  - **MRP (Media Redundancy Protocol — IEC 62439-2):** kiến trúc vòng Ring với 1 Ring Manager (MRM), hội tụ xác định dưới `10–200 ms`.
  - **PRP (Parallel Redundancy Protocol) & HSR (High-availability Seamless Redundancy — IEC 62439-3):** nhân đôi frame gửi đồng thời qua hai mạng độc lập / hai chiều vòng, đạt **0 ms recovery time (zero-time failover)** và đánh đổi về chi phí phần cứng/băng thông.

### 11.2. Giao thức công nghiệp & IoT

- Phân biệt hai nhóm bản chất hoàn toàn khác nhau: **Giao thức điều khiển thời gian thực (Cyclic Real-Time I/O)** và **Giao thức thu thập dữ liệu / SCADA (Telemetry & Messaging)**.
- Tổng quan cơ chế truyền trên mạng của các giao thức phổ biến:
  - **Modbus TCP** (TCP/502 — đơn giản, phổ biến, không có bảo mật gốc).
  - **EtherNet/IP** (CIP trên TCP & UDP multicast/unicast I/O) và **PROFINET** (phân tầng NRT, RT đi thẳng ở Ethernet Layer 2 bỏ qua IP để giảm trễ, và IRT đồng bộ phần cứng).
  - **EtherCAT** (xử lý frame "on-the-fly" khi đi xuyên qua từng slave với jitter dưới micro-giây — đòi hỏi phân đoạn vật lý riêng).
  - **CAN / CANopen** (bus điều khiển cơ cấu chấp hành trên xe/robot) và bộ chuyển đổi Protocol Gateway.
  - **OPC UA** (client-server & pub/sub, mô hình dữ liệu giàu ngữ nghĩa, tích hợp sẵn mã hóa/xác thực), **MQTT** (TCP/TLS nhẹ qua broker cho IoT telemetry) và **DDS** (peer-to-peer data-centric thời gian thực — nền tảng của ROS 2 ở `M13`).

### 11.3. Đồng bộ thời gian chính xác (PTP) & Time-Sensitive Networking (TSN)

- Giới hạn của NTP (độ chính xác cỡ mili-giây trên LAN) và vai trò của **PTP — IEEE 1588v2** cùng hồ sơ **gPTP — IEEE 802.1AS** đạt độ chính xác **sub-microsecond**.
- Cơ chế trao đổi thông điệp đo trễ đường truyền của PTP (`Sync`, `Follow_Up`, `Delay_Req`/`Pdelay_Req`, `Delay_Resp`), bầu chọn Best Master Clock Algorithm (BMCA) và khái niệm Clock Domain.
- Vì sao **Hardware Timestamping ngay tại PHY/MAC của NIC** và các switch hỗ trợ **Boundary Clock (BC)** hoặc **Transparent Clock (TC)** là bắt buộc để khử biến thiên trễ xếp hàng (queuing jitter); mức suy giảm độ chính xác khi đi qua switch thường không hỗ trợ PTP.
- Triển khai thực tế với **`linuxptp`**: `ptp4l` (đồng bộ đồng hồ phần cứng trên card mạng — PHC), `phc2sys` (đồng bộ PHC với đồng hồ hệ thống Linux `CLOCK_REALTIME`) và `pmc` (truy vấn trạng thái PTP).
- Kết hợp nguồn thời gian gốc từ vệ tinh GNSS: xung **1PPS (Pulse Per Second)** + bản tin **NMEA/TOD** cấp vào Grandmaster.
- Các cơ chế cốt lõi của **IEEE TSN** (nay đã hợp nhất vào chuẩn **IEEE 802.1Q-2018/2022**):
  - **802.1Qbv (Time-Aware Shaper):** lập lịch đóng/mở cổng hàng đợi theo khe thời gian đồng bộ PTP để dành đường thông thoáng tuyệt đối cho frame điều khiển.
  - **802.1Qbu + IEEE 802.3br (Frame Preemption):** cho phép frame khẩn cấp (express frame) cắt ngang một frame dữ liệu lớn đang truyền dở ở lớp MAC rồi ghép tiếp.
  - **802.1CB (Frame Replication and Elimination for Reliability — FRER):** nhân bản và khử trùng lặp frame tương tự PRP ngay trên mạng TSN.

### 11.4. Kết nối không dây trong công nghiệp

- Các chuẩn mạng cảm biến công nghiệp công suất thấp: **WirelessHART** và **ISA100.11a** (TSCH channel hopping trên 2.4 GHz chống nhiễu đa đường).
- So sánh **Industrial Wi-Fi** với **Private LTE / Private 5G** trong nhà máy, cảng biển và mỏ khai thác: phổ tần cấp phép không bị nhiễu chéo, lập lịch tất định bởi trạm gốc (eNB/gNB) và chuyển giao (handover) do mạng điều khiển ở tốc độ di chuyển cao.

### 11.5. Bảo mật mạng OT (IEC 62443 & Purdue Model)

- Sự hội tụ IT/OT và mô hình phân tầng tham chiếu **Purdue Model** (Level 0–3 phía OT, **Industrial DMZ / Level 3.5** làm vùng đệm bắt buộc, Level 4–5 phía Enterprise IT — tuyệt đối không nối thẳng mạng văn phòng/Internet xuống mạng PLC).
- Khung tiêu chuẩn **ISA/IEC 62443**: khái niệm **Zones** (vùng thiết bị có cùng mức yêu cầu an ninh) và **Conduits** (ống dẫn truyền thông được kiểm soát chặt giữa hai Zone), cùng các cấp độ Security Level (`SL 1–4`).
- Đặc thù vận hành an ninh OT: kiểm kê tài sản thụ động (không dùng `nmap` quét mạnh tay làm treo PLC cũ!), truy cập bảo trì nhà thầu qua Jump Host ghi hình phiên trong IDMZ, và quản lý bản vá theo cửa sổ dừng máy an toàn.

### Bài lab

1. Thiết kế kiến trúc phân vùng theo mô hình Purdue (Enterprise IT — IDMZ — SCADA/Historian — Cell/PLC Zone) trên lab firewall và viết bộ luật Conduit chỉ cho phép luồng dữ liệu qua broker/historian ở IDMZ.
2. Dựng mô phỏng giao tiếp PLC–SCADA bằng **Modbus TCP** (Python `pymodbus`) và luồng telemetry qua **MQTT Broker có bật TLS**; bắt gói để so sánh mức độ phơi bày dữ liệu rõ (cleartext) của Modbus TCP với MQTT/TLS.
3. Thực nghiệm đồng bộ thời gian **PTP (`linuxptp`)** giữa hai máy có NIC hỗ trợ hardware timestamping (`ethtool -T`): chạy `ptp4l` + `phc2sys`, bơm tải nghẽn nền và ghi lại đồ thị sai lệch (offset from master) so sánh giữa *Hardware Timestamping*, *Software Timestamping* và *NTP (`chronyc tracking`)*.
4. Thiết kế ring redundancy (MRP hoặc RSTP) trên thiết bị hoặc mô phỏng hỗ trợ; cắt một liên kết và đo thời gian khôi phục bằng luồng UDP có sequence number.

### Tiêu chí hoàn thành

- Giải thích sâu sắc sự khác nhau về ưu tiên thiết kế giữa IT và OT (Determinism, Safety, Availability vs Throughput).
- Vẽ được kiến trúc phân vùng IT/OT có vùng đệm IDMZ đúng chuẩn Purdue / IEC 62443.
- Cấu hình và đọc được thông số đồng bộ của `ptp4l`/`phc2sys`, giải thích được vai trò của Hardware Timestamping và Transparent/Boundary Clock.
