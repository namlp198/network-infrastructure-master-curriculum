<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M08 — Network Security & Firewall

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [8.1](lessons/8.1-security-fundamentals.md) | Security fundamentals | khung |
| [8.2](lessons/8.2-firewall.md) | Firewall | khung |
| [8.3](lessons/8.3-network-security-systems.md) | Network security systems | khung |
| [8.4](lessons/8.4-security-architecture.md) | Security architecture | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-08-01](labs/LAB-08-01.md) | Dựng firewall bằng OPNsense hoặc pfSense. | khung |
| [LAB-08-02](labs/LAB-08-02.md) | Chia mạng thành LAN, guest, server và DMZ. | khung |
| [LAB-08-03](labs/LAB-08-03.md) | Thiết lập policy allow-list. | khung |
| [LAB-08-04](labs/LAB-08-04.md) | Dựng VPN remote access. | khung |
| [LAB-08-05](labs/LAB-08-05.md) | Cấu hình logging và kiểm tra log. | khung |
| [LAB-08-06](labs/LAB-08-06.md) | Dùng Nmap trong lab được phép để xác minh bề mặt dịch vụ. | khung |
| [LAB-08-07](labs/LAB-08-07.md) | Tạo tình huống rule sai và tìm nguyên nhân kết nối bị chặn. | khung |
| [LAB-08-08](labs/LAB-08-08.md) | Viết tài liệu firewall rule matrix. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Thiết kế mạng theo nguyên tắc phân vùng, least privilege và kiểm soát truy cập nhiều lớp.

### 8.1. Security fundamentals

- CIA triad.
- Threat, vulnerability và risk.
- Attack surface.
- Defense in depth.
- Least privilege.
- Authentication, authorization và accounting.
- Network segmentation.
- Security policy.

### 8.2. Firewall

- Stateless và stateful firewall.
- Layer 3/4 filtering.
- Application-aware firewall.
- ACL.
- NAT và firewall interaction.
- Ingress và egress filtering.
- Default deny.
- Connection tracking.
- Firewall zones.
- High availability firewall.
- Logging và rule auditing.
- IPv6 firewall: không chặn toàn bộ ICMPv6 (Neighbor Discovery, Packet Too Big là bắt buộc, xem RFC 4890); không có NAT không có nghĩa là thiếu bảo vệ.

### 8.3. Network security systems

- IDS và IPS.
- Network Detection and Response concepts.
- WAF.
- NAC.
- 802.1X.
- RADIUS.
- Certificate và PKI.
- TLS.
- DNS security concepts.
- DDoS mitigation overview.
- Secure management plane.

### 8.4. Security architecture

- DMZ.
- Internal, guest, server và management zones.
- Micro-segmentation.
- Zero Trust principles.
- Kiến trúc remote access: VPN gateway, ai được vào vùng nào, MFA, phân quyền theo nhóm.
- Bastion host.
- Secure administration.
- Backup và configuration management.

### Bài lab

1. Dựng firewall bằng OPNsense hoặc pfSense.
2. Chia mạng thành LAN, guest, server và DMZ.
3. Thiết lập policy allow-list.
4. Dựng VPN remote access.
5. Cấu hình logging và kiểm tra log.
6. Dùng Nmap trong lab được phép để xác minh bề mặt dịch vụ.
7. Tạo tình huống rule sai và tìm nguyên nhân kết nối bị chặn.
8. Viết tài liệu firewall rule matrix.

### Tiêu chí hoàn thành

- Thiết kế được phân vùng mạng.
- Viết được firewall policy rõ ràng, có lý do.
- Giải thích được stateful inspection và NAT.
- Kiểm tra được rule bằng log và packet capture.
- Không mở dịch vụ quản trị trực tiếp ra Internet nếu không có biện pháp bảo vệ phù hợp.
