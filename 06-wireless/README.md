<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M06 — Wireless Networking (Wi-Fi)

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [6.1](lessons/6.1-rf-fundamentals.md) | RF fundamentals | khung |
| [6.2](lessons/6.2-chuan-ieee-802-11-va-co-che-mac-phy.md) | Chuẩn IEEE 802.11 và cơ chế MAC/PHY | khung |
| [6.3](lessons/6.3-kien-truc-va-quy-hoach-wlan.md) | Kiến trúc và quy hoạch WLAN | khung |
| [6.4](lessons/6.4-roaming-engineering.md) | Roaming Engineering | khung |
| [6.5](lessons/6.5-wlan-security.md) | WLAN Security | khung |
| [6.6](lessons/6.6-qos-wmm-va-multicast-tren-wi-fi.md) | QoS (WMM) và Multicast trên Wi-Fi | khung |
| [6.7](lessons/6.7-cong-cu-do-kiem-wi-fi-chuyen-sau.md) | Công cụ đo kiểm Wi-Fi chuyên sâu | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-06-01](labs/LAB-06-01.md) | Khảo sát phổ kênh tại khu vực lab, đo RSSI, Noise, SNR và Channel Utilization (`iw survey dump`), lập sơ đồ vùng phủ. | khung |
| [LAB-06-02](labs/LAB-06-02.md) | So sánh thực nghiệm throughput, RTT và tỉ lệ retry giữa băng tần 2.4 GHz và 5 GHz ở gần AP và qua một vách tường. | khung |
| [LAB-06-03](labs/LAB-06-03.md) | Dùng adapter ở chế độ **Monitor Mode** bắt trọn quá trình Probe → Auth → Assoc → 4-Way Handshake trong Wireshark; lọc riêng các frame có cờ `wlan.fc.retry == 1` để tính tỉ lệ phát lại. | khung |
| [LAB-06-04](labs/LAB-06-04.md) | Dựng 2 AP cùng SSID khác kênh; viết script UDP sequence-number (100–200 pkt/s) đo thời gian gián đoạn roaming và đối chiếu mốc thời gian với `iw event -t`, so sánh trước và sau khi bật **802.11k/v/r** cũng như khi tắt Power Save. | khung |
| [LAB-06-05](labs/LAB-06-05.md) | Phát cùng một luồng multicast UDP 5 Mbps qua cáp Ethernet và qua Wi-Fi: đo tỉ lệ mất gói và airtime bị chiếm; sau đó bật **Multicast-to-Unicast** trên AP và đo lại sự cải thiện. | khung |
| [LAB-06-06](labs/LAB-06-06.md) | Đánh dấu DSCP `EF` cho luồng UDP điều khiển ở cả chiều xuống lẫn chiều lên; dùng capture Monitor Mode kiểm tra trường `QoS Control (UP = 6, AC_VO)` và đo độ trễ p99 của luồng `EF` khi một máy khác đang kéo tải TCP tối đa trên cùng AP. | khung |
| [LAB-06-07](labs/LAB-06-07.md) | Kiểm tra ảnh hưởng của channel overlap và độ rộng kênh (`20/40/80 MHz`): đo throughput, tỉ lệ retry và channel busy time ở từng cấu hình. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Hiểu bản chất môi trường vô tuyến dùng chung (shared half-duplex medium), thiết kế WLAN đảm bảo vùng phủ, dung lượng airtime, chuyển vùng mượt (fast roaming), bảo mật và kiểm soát QoS/multicast cho thiết bị di động.

### 6.1. RF fundamentals

- Tần số, bước sóng và đặc tính suy hao không gian tự do (FSPL) giữa các băng tần **2.4 GHz, 5 GHz và 6 GHz** (khả năng xuyên vật cản, vùng phủ, số kênh không chồng lấn và kênh DFS).
- Độ rộng kênh (`20 / 40 / 80 / 160 / 320 MHz`): đánh đổi giữa tốc độ đỉnh một client với nhiễu nền tăng thêm (+3 dB noise floor mỗi lần nhân đôi độ rộng kênh) và sự khan hiếm kênh tái sử dụng.
- Các đại lượng đo lường: **RSSI**, **Noise Floor**, **SNR**, toán học tương đối của **dBm, dBi, dB** (quy tắc 3 dB và 10 dB), công suất phát xạ đẳng hướng tương đương (**EIRP**) và giới hạn pháp quy từng quốc gia.
- Đặc tính ăng-ten: Omnidirectional vs Directional (Patch/Sector/Yagi), phân cực (Polarization), góc mở búp sóng, Multipath, Fading và vùng Fresnel cho cầu nối điểm-điểm ngoài trời.
- Phân biệt Co-Channel Interference / Contention (CCI — xếp hàng chờ CSMA/CA) và Adjacent-Channel Interference (ACI — đè nhiễu vật lý làm hỏng frame, cực kỳ tai hại).
- Tính toán Link Budget hai chiều (chú ý bất đối xứng công suất: AP phát rất khỏe nhưng card Wi-Fi trên điện thoại/robot công suất nhỏ không đáp trả lại được).

### 6.2. Chuẩn IEEE 802.11 và cơ chế MAC/PHY

- Tiến hóa các thế hệ: `802.11a/b/g/n` (Wi-Fi 4), `802.11ac` (Wi-Fi 5), `802.11ax` (Wi-Fi 6 / 6E), `802.11be` (Wi-Fi 7 — MLO).
- Cơ chế truy nhập **CSMA/CA** (NAV, DIFS/SIFS, Contention Window, bắt buộc có `802.11 ACK` cho mọi frame unicast và cơ chế retry ở tốc độ MCS thấp hơn).
- Điều chế OFDM vs OFDMA (Resource Units), MIMO, MU-MIMO, Transmit Beamforming và Spatial Streams; đọc bảng MCS Index.
- Cấu trúc dịch vụ: BSSID, BSS, ESS, SSID; trình tự kết nối (Beacon / Probe Request-Response → Open System Auth → Association → 4-Way Handshake / 802.1X).
- Khái niệm cốt lõi **Airtime Utilization**: vì sao một thiết bị ở xa dùng tốc độ thấp (1–6 Mbps) làm kéo tụt thông lượng của toàn bộ AP; bài toán Hidden Node và Exposed Node.

### 6.3. Kiến trúc và quy hoạch WLAN

- Mô hình vận hành: Standalone AP, Controller-based (WLC / CAPWAP local vs central switching), Cloud-managed AP.
- Wireless Point-to-Point / Point-to-Multipoint bridge và lý do hạn chế dùng Multi-hop Wireless Mesh cho tải thời gian thực (mỗi hop không dây cùng radio làm giảm mạnh airtime và tăng jitter).
- Thiết kế WLAN ngoài trời (Outdoor): chống sét lan truyền, cấp nguồn PoE/quang, định hướng ăng-ten và chồng phủ biên (cell overlap 15–20% ở ngưỡng `-67 dBm` cho roaming).
- Quy hoạch kênh (Channel planning: chỉ dùng `1, 6, 11` độ rộng `20 MHz` ở 2.4 GHz; ưu tiên `20/40 MHz` ở 5 GHz cho môi trường mật độ cao/robot), quy hoạch công suất phát và khảo sát hiện trường (Active/Passive Site Survey & Heatmap).

### 6.4. Roaming Engineering

- Quy tắc vàng của 802.11: **Quyết định thời điểm và đích roaming luôn thuộc về Client (driver + `wpa_supplicant`), không phải AP.**
- Bộ ba chuẩn hỗ trợ chuyển vùng (nay đã hợp nhất vào chuẩn IEEE 802.11):
  - **802.11k (Radio Resource Measurement):** AP cấp danh sách Neighbor Report giúp client chỉ quét vài kênh lân cận thay vì quét mù toàn bộ phổ tần (giảm thời gian off-channel scan từ hàng trăm ms xuống vài chục ms).
  - **802.11v (Wireless Network Management — BSS Transition Management):** AP gợi ý client chuyển sang BSSID tốt hơn khi tín hiệu yếu hoặc quá tải.
  - **802.11r (Fast BSS Transition — FT):** rút ngắn bắt tay khóa bảo mật khi đổi AP trong cùng Mobility Domain (cực kỳ quan trọng khi dùng WPA2/WPA3-Enterprise 802.1X).
- Hiện tượng **Sticky Client**: nguyên nhân (AP phát quá mạnh, ngưỡng roam của driver quá thấp) và cách tinh chỉnh (hạ TX power của AP, tắt các basic data rate thấp như 1/2/5.5/6/9 Mbps, cấu hình ngưỡng `wpa_supplicant` / BTM).
- Sự khác biệt giữa Layer 2 Roaming (giữ nguyên VLAN/subnet) và Layer 3 Roaming (đổi subnet, cần tunneling hoặc overlay để không rớt phiên).
- Lưu ý tương thích: một số card IoT/embedded cũ bị lỗi không kết nối được khi bật `802.11r` hoặc WPA3 transition mode — luôn phải kiểm thử theo thiết bị thực.

### 6.5. WLAN Security

- Rủi ro trên mạng Open và cơ chế OWE (Opportunistic Wireless Encryption).
- WPA2-Personal (PSK / AES-CCMP) vs **WPA3-Personal (SAE — chống brute-force offline)**.
- **WPA2/WPA3-Enterprise**: kiến trúc IEEE 802.1X (Supplicant — Authenticator — RADIUS Server) và so sánh phương thức EAP (EAP-TLS dùng chứng chỉ hai chiều vs PEAP-MSCHAPv2).
- **Management Frame Protection (802.11w / PMF)**: bắt buộc ở WPA3 để chống tấn công giả mạo gói Deauthentication/Disassociation.
- Cô lập mạng khách (Client Isolation / L2 firewall trên AP) và nhận diện Rogue AP / Evil Twin.

### 6.6. QoS (WMM) và Multicast trên Wi-Fi

- **WMM / EDCA**: 4 nhóm truy nhập ưu tiên trên không trung (`AC_VO` Voice, `AC_VI` Video, `AC_BE` Best Effort, `AC_BK` Background) được phân biệt bằng thời gian chờ `AIFSN`, cửa sổ tranh chấp `CWmin/CWmax` và `TXOP`.
- Ánh xạ chuẩn giữa **DSCP ↔ 802.11 User Priority (UP) ↔ WMM AC theo RFC 8325** (và sự lệch chuẩn mặc định giữa các hãng AP/hệ điều hành cần kiểm tra lại).
- Bất đối xứng QoS không dây: AP kiểm soát được hàng đợi chiều xuống (Downlink), nhưng chiều lên (Uplink) hoàn toàn phụ thuộc vào việc ứng dụng/OS trên client có đánh dấu DSCP/SO_PRIORITY đúng hay không.
- Airtime Fairness.
- **Tử huyệt của Multicast/Broadcast trên 802.11:** được AP phát ở tốc độ **Basic/Lowest Mandatory Rate**, **không có cơ chế 802.11 ACK và không retransmit** → vừa chiếm dụng airtime khổng lồ, vừa có tỉ lệ rớt gói cao gấp nhiều lần unicast, đồng thời chịu thêm độ trễ xếp hàng theo chu kỳ **DTIM** nếu có client bật Power Save.
- Giải pháp kỹ thuật trên AP: **Multicast-to-Unicast conversion (DMS/IGMP snooping trên bridge AP)**, Proxy ARP (AP trả lời ARP thay client không cần phát ra sóng), lọc mDNS/SSDP thừa và tắt Power Save trên card Wi-Fi của robot (`iw dev <if> set power_save off`).

### 6.7. Công cụ đo kiểm Wi-Fi chuyên sâu

- Card Wi-Fi USB trên Linux có chipset hỗ trợ **Monitor Mode** để bắt nguyên vẹn 802.11 Management/Control frame cùng **Radiotap Header** (đọc RSSI, data rate/MCS, kênh, cờ Retry và trường QoS Control TID/UP).
- Nhóm lệnh Linux wireless: `iw dev`, `iw dev <if> link`, `iw dev <if> station dump`, `iw dev <if> survey dump` (đọc channel busy time / noise) và **`iw event -t`** (ghi dấu thời gian chính xác từng sự kiện scan/auth/assoc/disconnect).
- Điều khiển và chẩn đoán roaming bằng `wpa_cli` (`status`, `scan_results`, `roam <bssid>`) và log chi tiết của `wpa_supplicant`.
- **Phương pháp chuẩn đo thời gian gián đoạn Roaming:** phát luồng UDP liên tục gắn số thứ tự (sequence number) và timestamp ở tần số `100–500 packet/s` (chu kỳ 2–10 ms); khoảng hở thời gian lớn nhất (max inter-arrival gap) cộng số gói mất liên tiếp tại thời điểm đổi BSSID chính là thời gian đứt kết nối thực tế (chính xác hơn rất nhiều so với `ping` chu kỳ 1 giây).

### Bài lab

1. Khảo sát phổ kênh tại khu vực lab, đo RSSI, Noise, SNR và Channel Utilization (`iw survey dump`), lập sơ đồ vùng phủ.
2. So sánh thực nghiệm throughput, RTT và tỉ lệ retry giữa băng tần 2.4 GHz và 5 GHz ở gần AP và qua một vách tường.
3. Dùng adapter ở chế độ **Monitor Mode** bắt trọn quá trình Probe → Auth → Assoc → 4-Way Handshake trong Wireshark; lọc riêng các frame có cờ `wlan.fc.retry == 1` để tính tỉ lệ phát lại.
4. Dựng 2 AP cùng SSID khác kênh; viết script UDP sequence-number (100–200 pkt/s) đo thời gian gián đoạn roaming và đối chiếu mốc thời gian với `iw event -t`, so sánh trước và sau khi bật **802.11k/v/r** cũng như khi tắt Power Save.
5. Phát cùng một luồng multicast UDP 5 Mbps qua cáp Ethernet và qua Wi-Fi: đo tỉ lệ mất gói và airtime bị chiếm; sau đó bật **Multicast-to-Unicast** trên AP và đo lại sự cải thiện.
6. Đánh dấu DSCP `EF` cho luồng UDP điều khiển ở cả chiều xuống lẫn chiều lên; dùng capture Monitor Mode kiểm tra trường `QoS Control (UP = 6, AC_VO)` và đo độ trễ p99 của luồng `EF` khi một máy khác đang kéo tải TCP tối đa trên cùng AP.
7. Kiểm tra ảnh hưởng của channel overlap và độ rộng kênh (`20/40/80 MHz`): đo throughput, tỉ lệ retry và channel busy time ở từng cấu hình.

### Tiêu chí hoàn thành

- Thiết kế được quy hoạch kênh, độ rộng kênh và mức công suất hợp lý cho hệ thống nhiều AP.
- Chẩn đoán phân biệt được 3 căn bệnh khác nhau của Wi-Fi: *thiếu vùng phủ (RSSI/SNR thấp)*, *nhiễu ACI/non-Wi-Fi* và *nghẽn airtime (CCI/multicast/client tốc độ thấp)*.
- Đo chính xác thời gian gián đoạn roaming tới độ phân giải mili-giây bằng phương pháp UDP sequence-number và đọc được log `wpa_supplicant`/`iw event`.
- Giải thích và xử lý được bài toán suy giảm hiệu năng multicast trên 802.11 cũng như kiểm chứng ánh xạ WMM theo RFC 8325.
