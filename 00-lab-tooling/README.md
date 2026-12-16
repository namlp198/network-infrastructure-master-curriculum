<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M00 — Lab Setup & Core Tooling

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [0.1](lessons/0.1-moi-truong-lab.md) | Môi trường lab và quản lý cấu hình | đã viết |
| [0.2](lessons/0.2-ip-khoi-dong.md) | Starter IP Literacy (Kiến thức IP khởi động cho M00–M03) | đã viết |
| [0.3](lessons/0.3-cong-cu-quan-sat.md) | Công cụ quan sát và bắt gói tin | đã viết |
| [0.4](lessons/0.4-cong-cu-do.md) | Công cụ đo kiểm chủ động | đã viết |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-00-01](labs/LAB-00-01.md) | Dựng 3 network namespace nối vào 1 Linux bridge; gán IPv4 `/24` và IPv6 ULA `/64` theo IP plan mẫu. | đã viết |
| [LAB-00-02](labs/LAB-00-02.md) | Kiểm tra bảng neighbor (`ip neigh`) trước và sau khi `ping`, đồng thời bắt gói bằng `tcpdump -nn -e` để quan sát địa chỉ MAC nguồn/đích. | đã viết |
| [LAB-00-03](labs/LAB-00-03.md) | Mở file `.pcap` trong Wireshark, thực hành lọc `icmp \|\| icmpv6 \|\| arp` và tắt/bật thử TSO/GRO (`ethtool -K`) để thấy sự khác biệt kích thước gói khi capture trên host. | đã viết |
| [LAB-00-04](labs/LAB-00-04.md) | Chạy `iperf3` chế độ TCP và UDP giữa hai namespace, xuất kết quả JSON (`-J`) và đọc thông số throughput, jitter, datagram loss. | đã viết |
| [LAB-00-05](labs/LAB-00-05.md) | Khởi tạo Git repo cho toàn khóa học; hoàn thiện **Module Portfolio Lab M00** đủ 8 thành phần chuẩn theo Mục 4.3. | đã viết |

## Đề cương (trích giáo trình)


### Mục tiêu

Dựng môi trường lab chuẩn hóa, nắm khái niệm IP tối thiểu để vận hành thiết bị lab và sử dụng thành thạo công cụ quan sát, đo đạc, bắt packet trước khi học sâu về giao thức.

### 0.1. Môi trường lab và quản lý cấu hình

- Cài đặt máy host Linux (Ubuntu LTS) cùng hypervisor (KVM/Proxmox) hoặc Containerlab.
- Sử dụng Linux network namespace làm node siêu nhẹ cho các bài thực hành giao thức cơ bản.
- Tổ chức cấu trúc repo Git quản lý lab và quy chế hồ sơ 2 cấp độ theo Mục 4.3.
- Quy tắc an toàn lab: cô lập hoàn toàn mạng lab khỏi mạng sản xuất/công ty; chỉ mở đường ra Internet qua NAT/firewall kiểm soát được.

### 0.2. Starter IP Literacy (Kiến thức IP khởi động cho M00–M03)

> [!TIP]
> Ở `M00–M03`, học viên sử dụng các bảng IP mẫu được cấp sẵn để tập trung vào công cụ và cơ chế tầng 1–2. Lý thuyết hệ nhị phân, tính toán VLSM và quy hoạch địa chỉ chuyên sâu sẽ học trọn vẹn tại `M04`.

- Nhận diện địa chỉ IPv4 kèm độ dài tiền tố (ví dụ `192.168.10.10/24`) và IPv6 (ví dụ `fd00:10::10/64`).
- Quy tắc thực hành nhanh: hai thiết bị cùng prefix `/24` (IPv4) hoặc `/64` (IPv6) nói chuyện trực tiếp ở Layer 2; khác prefix phải đi qua **default gateway** (router).
- Địa chỉ loopback (`127.0.0.1`, `::1`) và link-local IPv6 (`fe80::/10` — tự sinh trên mọi interface, luôn cần chỉ định interface khi ping dạng `ping fe80::1%eth0`).

### 0.3. Công cụ quan sát và bắt gói tin

- Bộ công cụ `iproute2`: `ip link`, `ip addr`, `ip route`, `ip neigh`, `ip -s link` (đọc bộ đếm lỗi/drop).
- Kiểm tra socket: `ss -tuanp`.
- Kiểm tra tầng vật lý/driver: `ethtool`, `ethtool -S` (NIC counters), `ethtool -T` (kiểm tra năng lực timestamping).
- Wireshark: phân biệt capture filter (BPF) và display filter, coloring rules, Follow Stream, Statistics → Conversations / IO Graph, Expert Info.
- `tcpdump`: `-i`, `-nn`, `-e` (hiện Ethernet header & VLAN tag), `-w/-r`, ring buffer (`-C`, `-W`), lọc theo host/port/proto/VLAN.
- Vị trí đặt điểm bắt gói (vantage point): bắt trực tiếp trên endpoint (chú ý ảnh hưởng của NIC offloading như TSO/GRO làm frame nhìn lớn hơn MTU), qua SPAN/port mirror và qua network tap.

### 0.4. Công cụ đo kiểm chủ động

- `ping` (IPv4/IPv6) và kiểm tra MTU thực tế bằng cờ Don't Fragment (`ping -M do -s 1472`).
- `traceroute`, `tracepath`, `mtr`.
- `iperf3`: đo TCP và UDP (`-u`), chiều ngược (`-R`), đa luồng (`-P`), giới hạn băng thông (`-b`), lấy kết quả phía server (`--get-server-output`), xuất JSON (`-J`).
- `dig` / `drill` cơ bản để kiểm tra phân giải tên miền.
- Nguyên tắc ghi nhật ký đo: luôn ghi kèm thời điểm, sơ đồ kết nối, MTU, loại môi trường truyền và tải nền.

### Bài lab

1. Dựng 3 network namespace nối vào 1 Linux bridge; gán IPv4 `/24` và IPv6 ULA `/64` theo IP plan mẫu.
2. Kiểm tra bảng neighbor (`ip neigh`) trước và sau khi `ping`, đồng thời bắt gói bằng `tcpdump -nn -e` để quan sát địa chỉ MAC nguồn/đích.
3. Mở file `.pcap` trong Wireshark, thực hành lọc `icmp || icmpv6 || arp` và tắt/bật thử TSO/GRO (`ethtool -K`) để thấy sự khác biệt kích thước gói khi capture trên host.
4. Chạy `iperf3` chế độ TCP và UDP giữa hai namespace, xuất kết quả JSON (`-J`) và đọc thông số throughput, jitter, datagram loss.
5. Khởi tạo Git repo cho toàn khóa học; hoàn thiện **Module Portfolio Lab M00** đủ 8 thành phần chuẩn theo Mục 4.3.

### Tiêu chí hoàn thành

- Bắt được packet đúng vị trí, giải thích được vì sao thấy (hoặc không thấy) traffic tại điểm bắt đó.
- Phân biệt chính xác cú pháp và mục đích của capture filter (BPF) với display filter.
- Đo được throughput/RTT/loss bằng `iperf3` & `ping` và trình bày kèm điều kiện đo.
- Có Git repo tổ chức đúng chuẩn để sử dụng xuyên suốt các module tiếp theo.
