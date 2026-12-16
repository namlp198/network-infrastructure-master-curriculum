<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M11 — Industrial Networking & IoT

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [11.1](lessons/11.1-industrial-ethernet.md) | Industrial Ethernet | khung |
| [11.2](lessons/11.2-industrial-protocols.md) | Industrial protocols | khung |
| [11.3](lessons/11.3-time-sensitive-networking.md) | Time-sensitive networking | khung |
| [11.4](lessons/11.4-industrial-wireless.md) | Industrial wireless | khung |
| [11.5](lessons/11.5-ot-security.md) | OT security | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-11-01](labs/LAB-11-01.md) | Dựng mạng mô phỏng PLC–SCADA–HMI. | khung |
| [LAB-11-02](labs/LAB-11-02.md) | Kết nối Modbus TCP client/server. | khung |
| [LAB-11-03](labs/LAB-11-03.md) | Dùng MQTT broker cho telemetry. | khung |
| [LAB-11-04](labs/LAB-11-04.md) | Tạo phân vùng IT/OT và firewall policy. | khung |
| [LAB-11-05](labs/LAB-11-05.md) | Kiểm tra đồng bộ thời gian NTP/PTP trong phạm vi lab: chạy `ptp4l` giữa hai máy có NIC hỗ trợ hardware timestamping, ghi lại offset/path delay; so sánh với software timestamping và với NTP (`chronyc tracking`). | khung |
| [LAB-11-06](labs/LAB-11-06.md) | Đo latency và packet loss dưới tải. | khung |
| [LAB-11-07](labs/LAB-11-07.md) | Thiết kế ring redundancy trên thiết bị hoặc mô phỏng hỗ trợ. | khung |
| [LAB-11-08](labs/LAB-11-08.md) | Viết tài liệu phân vùng và luồng dữ liệu OT. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Hiểu đặc thù mạng OT, mạng công nghiệp và các yêu cầu độ tin cậy, thời gian thực, an toàn vận hành.

### 11.1. Industrial Ethernet

- Industrial Ethernet architecture.
- Managed industrial switch.
- Ruggedized Ethernet.
- Industrial fiber.
- Ring topology.
- Media Redundancy Protocol (MRP).
- Parallel Redundancy Protocol (PRP).
- High-availability Seamless Redundancy (HSR).
- Redundancy trade-offs.
- Environmental requirements.
- EMI, grounding và shielding.
- Industrial network segmentation.

### 11.2. Industrial protocols

- Modbus TCP.
- EtherNet/IP.
- PROFINET.
- EtherCAT.
- OPC UA.
- MQTT.
- CAN và CANopen.
- DDS.
- Protocol gateway.
- Data acquisition và telemetry.
- Phân biệt giao thức điều khiển thời gian thực và giao thức telemetry.

### 11.3. Time-sensitive networking

- PTP – IEEE 1588.
- IEEE 802.1AS.
- Time synchronization.
- Clock accuracy và clock domains.
- IEEE 802.1Qbv – time-aware scheduling (nay đã gộp vào IEEE 802.1Q-2018/2022).
- IEEE 802.1Qbu – frame preemption (đã gộp vào 802.1Q; phải đi cùng IEEE 802.3br ở lớp MAC).
- IEEE 802.1CB – frame replication and elimination.
- PTP trên Linux: `linuxptp` (`ptp4l`, `phc2sys`, `pmc`), hardware timestamping và kiểm tra bằng `ethtool -T`.
- Boundary clock và transparent clock trên switch; vì sao switch không hỗ trợ PTP làm giảm độ chính xác.
- Đồng bộ sensor: PTP, gPTP, PPS + NMEA từ GNSS.
- TSN profile và interoperability.
- Giới hạn thực tế của Ethernet thông thường đối với điều khiển thời gian thực.

### 11.4. Industrial wireless

- Industrial Wi-Fi.
- Outdoor WLAN.
- Wireless mesh.
- Private LTE/5G.
- WirelessHART.
- ISA100.11a.
- Coverage và capacity planning.
- Mobility và roaming.
- Coexistence và interference.
- Wireless reliability engineering.

### 11.5. OT security

- IT/OT convergence.
- Purdue model overview.
- Industrial DMZ.
- OT firewall.
- Asset inventory.
- Secure remote access.
- IEC 62443 concepts.
- Segmentation và conduits.
- Safety và availability considerations.
- Patch/change management trong môi trường OT.

### Bài lab

1. Dựng mạng mô phỏng PLC–SCADA–HMI.
2. Kết nối Modbus TCP client/server.
3. Dùng MQTT broker cho telemetry.
4. Tạo phân vùng IT/OT và firewall policy.
5. Kiểm tra đồng bộ thời gian NTP/PTP trong phạm vi lab: chạy `ptp4l` giữa hai máy có NIC hỗ trợ hardware timestamping, ghi lại offset/path delay; so sánh với software timestamping và với NTP (`chronyc tracking`).
6. Đo latency và packet loss dưới tải.
7. Thiết kế ring redundancy trên thiết bị hoặc mô phỏng hỗ trợ.
8. Viết tài liệu phân vùng và luồng dữ liệu OT.

### Tiêu chí hoàn thành

- Phân biệt được IT network và OT network.
- Hiểu yêu cầu availability và determinism.
- Thiết kế được phân vùng mạng công nghiệp.
- Chọn giao thức dựa trên yêu cầu thực tế, không chỉ dựa vào tốc độ danh nghĩa.
