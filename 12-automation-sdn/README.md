<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M12 — Network Automation & Software-Defined Networking

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [12.1](lessons/12.1-python-for-network-engineering.md) | Python for network engineering | khung |
| [12.2](lessons/12.2-configuration-automation.md) | Configuration automation | khung |
| [12.3](lessons/12.3-network-programmability.md) | Network programmability | khung |
| [12.4](lessons/12.4-source-of-truth-va-kiem-chung-cau-hinh.md) | Source of truth và kiểm chứng cấu hình | khung |
| [12.5](lessons/12.5-sdn.md) | SDN | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-12-01](labs/LAB-12-01.md) | Viết Python kiểm tra reachability của danh sách thiết bị. | khung |
| [LAB-12-02](labs/LAB-12-02.md) | Tự động lấy interface status và routing table. | khung |
| [LAB-12-03](labs/LAB-12-03.md) | Backup cấu hình thiết bị qua SSH/API. | khung |
| [LAB-12-04](labs/LAB-12-04.md) | Dùng Ansible triển khai cấu hình trên nhiều node lab. | khung |
| [LAB-12-05](labs/LAB-12-05.md) | Sinh báo cáo inventory từ YAML/JSON. | khung |
| [LAB-12-06](labs/LAB-12-06.md) | Thu thập telemetry và hiển thị trên Grafana. | khung |
| [LAB-12-07](labs/LAB-12-07.md) | Nhập topology lab vào NetBox, sinh cấu hình FRRouting từ NetBox + Jinja2. | khung |
| [LAB-12-08](labs/LAB-12-08.md) | Chạy Batfish kiểm tra một thay đổi ACL trước khi áp dụng. | khung |
| [LAB-12-09](labs/LAB-12-09.md) | Viết flow rule OpenFlow thủ công trên Open vSwitch. | khung |
| [LAB-12-10](labs/LAB-12-10.md) | **[Elective]** Thử nghiệm một SDN controller trong lab nếu có tài nguyên. | khung |

## Đề cương (trích giáo trình)


### Mục tiêu

Tự động hóa các tác vụ vận hành và hiểu kiến trúc mạng điều khiển bằng phần mềm.

### 12.1. Python for network engineering

- Python fundamentals cần cho automation.
- SSH automation.
- Paramiko.
- Netmiko.
- NAPALM.
- Text parsing và structured data.
- YAML và JSON.
- REST API.
- Error handling.
- Logging.
- Concurrent device checks.
- Secrets management.

### 12.2. Configuration automation

- Ansible fundamentals.
- Inventory.
- Playbook.
- Templates.
- Variables.
- Idempotency.
- Configuration backup.
- Configuration diff.
- Compliance checks.
- Git version control.
- Change review và rollback.

### 12.3. Network programmability

- NETCONF.
- RESTCONF.
- YANG.
- gNMI concepts.
- Streaming telemetry.
- OpenConfig overview.
- Device API.
- gNMI client (ví dụ `gnmic`) để subscribe telemetry.
- Intent-based networking concepts.

### 12.4. Source of truth và kiểm chứng cấu hình

- Source of truth: NetBox hoặc Nautobot (thiết bị, interface, IP, VLAN, cáp).
- Sinh cấu hình từ source of truth + template (Jinja2).
- Network-as-code với Containerlab: topology trong Git, dựng lại lab bằng một lệnh.
- Kiểm chứng trước khi đẩy cấu hình: Batfish (phân tích reachability, ACL, routing offline).
- CI cho cấu hình mạng: lint → render → Batfish → deploy lab → test.

### 12.5. SDN

- Traditional networking vs SDN.
- Control plane và data plane separation.
- SDN controller.
- Southbound và northbound API.
- OpenFlow concepts (mức lịch sử và nguyên lý).
- Open vSwitch + OpenFlow rule thủ công để hiểu flow table.
- **[Elective]** OpenDaylight / ONOS — ít gặp trong môi trường doanh nghiệp vừa và nhỏ hiện nay.
- SDN trong thực tế: SD-WAN, controller-based WLAN, DC fabric controller, cloud VPC.
- Overlay networking.
- SDN use cases và limitations.

### Bài lab

1. Viết Python kiểm tra reachability của danh sách thiết bị.
2. Tự động lấy interface status và routing table.
3. Backup cấu hình thiết bị qua SSH/API.
4. Dùng Ansible triển khai cấu hình trên nhiều node lab.
5. Sinh báo cáo inventory từ YAML/JSON.
6. Thu thập telemetry và hiển thị trên Grafana.
7. Nhập topology lab vào NetBox, sinh cấu hình FRRouting từ NetBox + Jinja2.
8. Chạy Batfish kiểm tra một thay đổi ACL trước khi áp dụng.
9. Viết flow rule OpenFlow thủ công trên Open vSwitch.
10. **[Elective]** Thử nghiệm một SDN controller trong lab nếu có tài nguyên.

### Tiêu chí hoàn thành

- Viết được script kiểm tra và thu thập dữ liệu mạng.
- Tự động hóa được backup và kiểm tra cấu hình.
- Hiểu idempotency và quản lý thay đổi.
- Dựng lại được toàn bộ lab từ Git.
- Giải thích được kiến trúc SDN và vai trò controller.
