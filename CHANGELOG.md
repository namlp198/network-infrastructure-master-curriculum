# Nhật ký thay đổi

## 1.2.5 — 2026-12-16
- M05 viết đầy đủ: 5 bài học, 8 lab, `topo_routers.sh`, `frr_ns.sh`, `qos.sh`, `udpflow.py`, test và lời giải tham khảo.
- `bootstrap.sh` cài thêm `frr`, `keepalived`.

## 1.2.4 — 2026-12-16
- M04 viết đầy đủ: 5 bài học, 5 lab, `send_ra.py`, test và lời giải tham khảo.
- `bootstrap.sh` cài thêm `nftables`, `conntrack`, `dnsmasq-base`, `radvd`, `ipcalc`.

## 1.2.3 — 2026-12-16
- M03 viết đầy đủ: 5 bài học, 8 lab, `topo_switch.sh`, `topo_loop.sh`, `mcast.py`, test và lời giải tham khảo.

## 1.2.2 — 2026-12-16
- M02 viết đầy đủ: 6 bài học, 6 lab, `topo3.sh`, `make_certs.sh`, test và lời giải tham khảo.

## 1.2.1 — 2026-12-16
- M01 viết đầy đủ: 4 bài học, 5 lab, mã nền (`topo2.sh`, `udp_probe.py`), test và lời giải tham khảo.

## 1.2 — 2026-12-16
Nâng CURRICULUM.md từ v1.1 lên v1.2: 40 tuần; bài 0.2 "IP khởi động"; hồ sơ lab hai cấp; PKI/mTLS, Cloud/Hybrid, QUIC, Multi-WAN cho robot; capstone chọn 1 trong 5.

Khác với bản v1.2 gốc:
- Mục 12.2 ý 7: máy tính robot là PTP `MASTER`, cảm biến mới là `SLAVE`.
- M13.2: xác suất mất message khi phân mảnh ghi là khoảng 65% (mô hình đơn giản) thay cho "100%"; bỏ con số "giảm trên 90%" lưu lượng discovery vì không có nguồn.
- M08 lab 1: 6 vùng (bản gốc ghi 5 nhưng liệt kê 6).
- Lịch tuần 11: sửa một chữ tiếng Nga.
- Giữ lại hai lab của v1.1: chồng kênh/độ rộng kênh (M06 lab 7) và ring redundancy (M11 lab 4).

Repo: đánh lại số bài M00; thêm bài 0.2; LAB-00-03 thêm thí nghiệm offload; `practice/` và `portfolio/` thay cho `lab-records/`; khung M01–M13 sinh lại (81 lab).

## 1.1.1 — 2026-12-16
- Dựng cấu trúc repo từ CURRICULUM.md v1.1: 14 module (README, khung bài học và lab), 5 đề capstone, template, lộ trình, tài liệu tham khảo.
- Công cụ: `build_repo.py`, `check_labs.py`, `new_lab_record.py`, `check_lab_record.py`; script môi trường WSL2/Ubuntu.
- M00 viết đầy đủ: 3 bài học và 5 lab, mã nền Python, test và lời giải tham khảo.
