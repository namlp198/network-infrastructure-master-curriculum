<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M08 — Network Security, PKI & Firewall

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [8.1](lessons/8.1-security-fundamentals.md) | Security fundamentals | khung |
| [8.2](lessons/8.2-firewall-engineering.md) | Firewall Engineering | khung |
| [8.3](lessons/8.3-internal-pki-mtls-he-thong-bao-mat-mang.md) | Internal PKI, mTLS & Hệ thống bảo mật mạng | khung |
| [8.4](lessons/8.4-kien-truc-phan-vung-truy-cap-tu-xa.md) | Kiến trúc phân vùng & Truy cập từ xa | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-08-01](labs/LAB-08-01.md) | Triển khai cặp tường lửa **OPNsense** (hoặc pfSense) chia mạng thành 6 vùng: `WAN`, `LAN`, `Servers`, `DMZ`, `Guest` và `Management` theo mô hình Default-Deny (Dual-Stack IPv4 + IPv6 tuân thủ RFC 4890). | khung |
| [LAB-08-02](labs/LAB-08-02.md) | Xây dựng **Zone/Flow Rule Matrix** đầy đủ (Nguồn, Đích, Giao thức/Port, Lý do nghiệp vụ, Mức ghi log) trước khi nhập cấu hình lên firewall. | khung |
| [LAB-08-03](labs/LAB-08-03.md) | Dựng một **Internal CA** (bằng `step-ca` hoặc OpenSSL 2 tầng Root + Intermediate); cấp chứng chỉ X.509 có SAN chuẩn cho giao diện quản trị HTTPS của firewall/server và cấu hình một dịch vụ nội bộ (Nginx hoặc Mosquitto MQTT) bắt buộc xác thực **mTLS**. | khung |
| [LAB-08-04](labs/LAB-08-04.md) | Triển khai Remote Access VPN (WireGuard hoặc OpenVPN/IKEv2) với chính sách phân tách: nhóm *Operator* chỉ vào được cổng ứng dụng ở `Servers`, nhóm *NetAdmin* mới vào được vùng `Management`. | khung |
| [LAB-08-05](labs/LAB-08-05.md) | Quét kiểm chứng bề mặt dịch vụ giữa các vùng bằng `nmap` (chỉ thực hiện trong lab cô lập) và đối chiếu trực tiếp với firewall log để chứng minh không có cổng mở ngoài ma trận thiết kế. | khung |
| [LAB-08-06](labs/LAB-08-06.md) | Thực hành gỡ rối: nhận một cấu hình firewall bị gài lỗi thứ tự rule / sai chiều NAT / chặn nhầm ICMPv6 Packet Too Big và xác định nguyên nhân gốc. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Thiết kế hạ tầng mạng phòng thủ chiều sâu theo nguyên tắc phân vùng (segmentation), đặc quyền tối thiểu (least privilege), quản trị chứng chỉ số nội bộ (Internal PKI/mTLS) và kiểm soát truy cập chặt chẽ ở mọi mặt phẳng.

### 8.1. Security fundamentals

- Bộ ba CIA Triad (Confidentiality, Integrity, Availability — và sự đảo chiều ưu tiên Availability/Safety trong mạng OT/Robotics).
- Phân biệt Threat, Vulnerability, Risk và giảm thiểu bề mặt tấn công (Attack Surface Reduction).
- Nguyên tắc **Defense in Depth**, **Least Privilege** và khung **AAA** (Authentication, Authorization, Accounting).
- Tách biệt và bảo vệ 3 mặt phẳng của thiết bị mạng: **Management Plane**, **Control Plane** (CoPP) và **Data Plane**.

### 8.2. Firewall Engineering

- Phân biệt Stateless ACL, Stateful Inspection Firewall (dựa trên bảng trạng thái kết nối) và Application-Aware / Next-Gen Firewall.
- Kiến trúc bảo mật dựa trên vùng (**Zone-Based Firewall**), nguyên tắc **Default Deny** cho cả chiều vào (Ingress) và kiểm soát chiều ra (**Egress Filtering** — ngăn mã độc C2 hoặc rò rỉ dữ liệu).
- Thứ tự xử lý giữa NAT (DNAT/SNAT) và Firewall Policy để không viết sai địa chỉ nguồn/đích trong rule.
- Đặc thù **Firewall cho IPv6**: tuyệt đối không chặn mù toàn bộ `ICMPv6` — phải tuân thủ **RFC 4890** (cho phép Packet Too Big để PMTUD hoạt động, cùng Neighbor/Router Discovery trên link nội bộ); hiểu rõ rằng *"bỏ NAT trong IPv6 không làm giảm bảo mật, chính Stateful Firewall mới là thứ chặn kết nối chủ động từ Internet vào"*.
- Lưu ý đối với giao thức hiện đại trên tường lửa: kiểm soát **QUIC (UDP/443)**, DNS-over-HTTPS (DoH/DoT) và tinh chỉnh UDP state timeout.
- Thiết kế Firewall High Availability (Active/Standby với đồng bộ bảng trạng thái `pfsync`/conntrackd + CARP/VRRP), quy chuẩn ghi log và rà soát rule định kỳ (rule auditing).

### 8.3. Internal PKI, mTLS & Hệ thống bảo mật mạng

- **Thực hành PKI & X.509 nội bộ:** kiến trúc Offline Root CA + Online Intermediate Issuing CA; CSR, SAN (DNS & IP), thời hạn chứng chỉ ngắn, thu hồi chứng chỉ (CRL/OCSP) và tự động hóa gia hạn bằng giao thức **ACME nội bộ** (ví dụ `step-ca`).
- **Mutual TLS (mTLS):** xác thực hai chiều bằng chứng chỉ cho giao tiếp máy-với-máy (API, MQTT broker, Zenoh router, telemetry agent).
- Kiểm soát truy cập mạng (**NAC**): triển khai **IEEE 802.1X** (trên cả cổng switch có dây và Wi-Fi WPA3-Enterprise) kết nối **FreeRADIUS** với EAP-TLS và phân VLAN động (Dynamic VLAN Assignment).
- Tổng quan IDS/IPS (Suricata/Zeek), NDR, WAF, bảo mật DNS (DNSSEC, RPZ/DNS sinkhole) và nguyên lý giảm thiểu DDoS.

### 8.4. Kiến trúc phân vùng & Truy cập từ xa

- Thiết kế phân vùng kinh điển và hiện đại: Internal Users, Servers, **DMZ** (dịch vụ phơi ra ngoài), Guest, IoT/Cameras và **Out-of-Band / Dedicated Management Zone**.
- Tư duy **Zero Trust Network Architecture (ZTNA)** và Micro-segmentation: không mặc nhiên tin cậy một thiết bị chỉ vì nó đã nằm trong mạng LAN hoặc đã nối vào VPN.
- Kiến trúc Remote Access chuẩn: xác thực đa nhân tố (MFA) hoặc chứng chỉ thiết bị, cấp quyền truy cập theo vai trò (RBAC) tới đúng subnet/port cần thiết thay vì mở toang toàn bộ LAN cho mọi tài khoản VPN.
- Bastion / Jump Host, SSH Certificate / Ed25519 key, vô hiệu hóa mật khẩu/Telnet/HTTP quản trị, lưu trữ log bất biến và sao lưu cấu hình mã hóa.

### Bài lab

1. Triển khai cặp tường lửa **OPNsense** (hoặc pfSense) chia mạng thành 6 vùng: `WAN`, `LAN`, `Servers`, `DMZ`, `Guest` và `Management` theo mô hình Default-Deny (Dual-Stack IPv4 + IPv6 tuân thủ RFC 4890).
2. Xây dựng **Zone/Flow Rule Matrix** đầy đủ (Nguồn, Đích, Giao thức/Port, Lý do nghiệp vụ, Mức ghi log) trước khi nhập cấu hình lên firewall.
3. Dựng một **Internal CA** (bằng `step-ca` hoặc OpenSSL 2 tầng Root + Intermediate); cấp chứng chỉ X.509 có SAN chuẩn cho giao diện quản trị HTTPS của firewall/server và cấu hình một dịch vụ nội bộ (Nginx hoặc Mosquitto MQTT) bắt buộc xác thực **mTLS**.
4. Triển khai Remote Access VPN (WireGuard hoặc OpenVPN/IKEv2) với chính sách phân tách: nhóm *Operator* chỉ vào được cổng ứng dụng ở `Servers`, nhóm *NetAdmin* mới vào được vùng `Management`.
5. Quét kiểm chứng bề mặt dịch vụ giữa các vùng bằng `nmap` (chỉ thực hiện trong lab cô lập) và đối chiếu trực tiếp với firewall log để chứng minh không có cổng mở ngoài ma trận thiết kế.
6. Thực hành gỡ rối: nhận một cấu hình firewall bị gài lỗi thứ tự rule / sai chiều NAT / chặn nhầm ICMPv6 Packet Too Big và xác định nguyên nhân gốc.

### Tiêu chí hoàn thành

- Thiết kế được kiến trúc phân vùng rõ ràng kèm tài liệu Firewall Rule Matrix có lý giải kỹ thuật cho từng dòng mở cổng.
- Cấu hình đúng tường lửa Dual-Stack (không làm gãy IPv6 NDP/PMTUD) và hiểu tường tận mối quan hệ giữa Stateful Conntrack và NAT.
- Tự dựng được Internal CA, phát hành và kiểm chứng kết nối TLS/mTLS không còn cảnh báo chứng chỉ tự ký tùy tiện.
- Chứng minh bằng kết quả quét kiểm thử và log rằng mặt phẳng quản trị hoàn toàn được cô lập khỏi Internet cũng như mạng người dùng thông thường.
