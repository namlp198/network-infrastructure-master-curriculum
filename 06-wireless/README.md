<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M06 — Wireless Networking (Wi-Fi)

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [6.1](lessons/6.1-rf-fundamentals.md) | RF fundamentals | khung |
| [6.2](lessons/6.2-ieee-802-11.md) | IEEE 802.11 | khung |
| [6.3](lessons/6.3-wlan-architecture.md) | WLAN architecture | khung |
| [6.4](lessons/6.4-roaming.md) | Roaming | khung |
| [6.5](lessons/6.5-wlan-security.md) | WLAN security | khung |
| [6.6](lessons/6.6-qos-va-multicast-tren-wi-fi.md) | QoS và multicast trên Wi-Fi | khung |
| [6.7](lessons/6.7-cong-cu-do-wi-fi.md) | Công cụ đo Wi-Fi | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-06-01](labs/LAB-06-01.md) | Khảo sát vùng phủ Wi-Fi. | khung |
| [LAB-06-02](labs/LAB-06-02.md) | Đo RSSI, SNR và channel utilization. | khung |
| [LAB-06-03](labs/LAB-06-03.md) | So sánh hiệu năng 2.4 GHz và 5 GHz. | khung |
| [LAB-06-04](labs/LAB-06-04.md) | Kiểm tra roaming giữa ít nhất hai AP. | khung |
| [LAB-06-05](labs/LAB-06-05.md) | Bắt management frame bằng Wireshark. | khung |
| [LAB-06-06](labs/LAB-06-06.md) | Đo thời gian gián đoạn khi client roaming. | khung |
| [LAB-06-07](labs/LAB-06-07.md) | Dùng `iperf3` đo throughput và UDP loss trong lúc di chuyển. | khung |
| [LAB-06-08](labs/LAB-06-08.md) | Kiểm tra ảnh hưởng của channel overlap và độ rộng kênh. | khung |
| [LAB-06-09](labs/LAB-06-09.md) | Thiết kế WLAN outdoor có fiber backbone. | khung |
| [LAB-06-10](labs/LAB-06-10.md) | Gửi cùng một luồng multicast qua dây và qua Wi-Fi, so sánh tỉ lệ mất; bật multicast-to-unicast trên AP và đo lại. | khung |
| [LAB-06-11](labs/LAB-06-11.md) | Đánh dấu DSCP EF cho luồng UDP nhỏ, xác nhận AP gửi ở AC_VO (kiểm tra QoS Control field trong capture monitor mode). | khung |
| [LAB-06-12](labs/LAB-06-12.md) | Đo latency của luồng EF khi có luồng bulk TCP cùng AP, có và không có WMM mapping đúng. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Thiết kế WLAN có vùng phủ, dung lượng, roaming và bảo mật phù hợp với thiết bị cố định lẫn thiết bị di động.

### 6.1. RF fundamentals

- Frequency và wavelength.
- 2.4 GHz, 5 GHz và 6 GHz.
- Channel và channel width.
- RSSI.
- SNR.
- Noise floor.
- dBm và dBi.
- EIRP.
- Antenna gain.
- Omnidirectional và directional antenna.
- Polarization.
- Multipath và fading.
- Fresnel zone.
- Co-channel và adjacent-channel interference.
- Link budget cơ bản.

### 6.2. IEEE 802.11

- 802.11a/b/g/n/ac/ax/be.
- Wi-Fi 4/5/6/6E/7.
- CSMA/CA.
- OFDM và OFDMA.
- MIMO và MU-MIMO.
- Beamforming.
- Spatial streams.
- BSS, ESS và SSID.
- Beacon, probe, authentication và association.
- Airtime utilization.
- Hidden node và exposed node.

### 6.3. WLAN architecture

- Standalone AP.
- Controller-based WLAN.
- Centralized và distributed management.
- CAPWAP overview.
- Mesh Wi-Fi.
- Wireless bridge.
- Point-to-point và point-to-multipoint.
- Outdoor AP deployment.
- Backhaul design.
- Channel planning.
- Capacity planning.
- Site survey và heatmap.

### 6.4. Roaming

- Basic roaming process.
- 802.11k – Radio Resource Measurement (neighbor report).
- 802.11v – Wireless Network Management (trong đó có BSS Transition Management).
- 802.11r – Fast BSS Transition.
- Fast transition prerequisites.
- Sticky client.
- Roaming thresholds.
- RSSI hysteresis.
- Band steering.
- Load balancing.
- Client roaming behavior.
- Layer 2 và Layer 3 roaming considerations.
- Vendor-specific roaming features: cần kiểm chứng theo thiết bị.

### 6.5. WLAN security

- Open network risks.
- WPA2-Personal và WPA2-Enterprise.
- WPA3-Personal và Enterprise.
- 802.1X.
- EAP methods.
- RADIUS.
- Guest network isolation.
- Management frame protection.
- Rogue AP detection.

### 6.6. QoS và multicast trên Wi-Fi

- WMM / EDCA: 4 Access Category AC_VO, AC_VI, AC_BE, AC_BK; tham số AIFSN, CWmin/CWmax, TXOP.
- Ánh xạ DSCP → User Priority → AC (RFC 8325) và sai lệch mặc định giữa các hãng.
- Upstream QoS phụ thuộc client: AP không kiểm soát được client đánh dấu gì.
- Airtime fairness.
- Multicast/broadcast trên 802.11 truyền ở basic rate, không có ACK, không retransmit: dễ mất và tốn airtime.
- DTIM interval và ảnh hưởng tới thiết bị power-save.
- Multicast-to-unicast conversion, proxy ARP, broadcast/multicast filtering trên AP.
- Tác động của multicast discovery (mDNS, SSDP, DDS) lên WLAN nhiều client.

### 6.7. Công cụ đo Wi-Fi

- Wi-Fi adapter có chipset hỗ trợ **monitor mode** trên Linux (bắt buộc để bắt management frame và radiotap header).
- `iw dev`, `iw dev <if> link`, `iw dev <if> station dump`, `iw event -t` (ghi thời điểm roaming).
- `wpa_cli` (`status`, `bss_flush`, `roam`), log của `wpa_supplicant`.
- Wireshark radiotap: RSSI, data rate, retry flag.
- Phương pháp đo gián đoạn roaming: luồng UDP liên tục có sequence number và timestamp (ví dụ 100–1000 packet/s), khoảng trống lớn nhất giữa hai packet nhận được = thời gian gián đoạn; đối chiếu với `iw event` và log AP.

### Bài lab

1. Khảo sát vùng phủ Wi-Fi.
2. Đo RSSI, SNR và channel utilization.
3. So sánh hiệu năng 2.4 GHz và 5 GHz.
4. Kiểm tra roaming giữa ít nhất hai AP.
5. Bắt management frame bằng Wireshark.
6. Đo thời gian gián đoạn khi client roaming.
7. Dùng `iperf3` đo throughput và UDP loss trong lúc di chuyển.
8. Kiểm tra ảnh hưởng của channel overlap và độ rộng kênh.
9. Thiết kế WLAN outdoor có fiber backbone.
10. Gửi cùng một luồng multicast qua dây và qua Wi-Fi, so sánh tỉ lệ mất; bật multicast-to-unicast trên AP và đo lại.
11. Đánh dấu DSCP EF cho luồng UDP nhỏ, xác nhận AP gửi ở AC_VO (kiểm tra QoS Control field trong capture monitor mode).
12. Đo latency của luồng EF khi có luồng bulk TCP cùng AP, có và không có WMM mapping đúng.

### Tiêu chí hoàn thành

- Đo được roaming interruption bằng phương pháp sequence-number, không chỉ bằng ping.
- Giải thích được vì sao multicast trên Wi-Fi kém tin cậy hơn unicast.
- Thiết kế được channel plan.
- Phân biệt được vấn đề vùng phủ, nhiễu và thiếu airtime.
- Đo được roaming interruption và packet loss.
- Hiểu rằng 802.11k/v/r không bảo đảm mọi client roaming giống nhau.
- Biết kiểm tra khả năng tương thích giữa AP, controller và client.
