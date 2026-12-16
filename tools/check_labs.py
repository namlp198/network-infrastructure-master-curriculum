#!/usr/bin/env python3
"""Chạy mọi test của công cụ và lab (dùng lời giải tham khảo). Không cần root, chạy được trên Windows/Linux.

    python tools/check_labs.py
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
M0 = ROOT / "00-lab-tooling" / "implementations"
M1 = ROOT / "01-network-fundamentals" / "implementations"
M2 = ROOT / "02-osi-tcpip" / "implementations"
M3 = ROOT / "03-switching-vlan" / "implementations"
M4 = ROOT / "04-ip-addressing" / "implementations"
M5 = ROOT / "05-routing-multicast-qos" / "implementations"

# (mô tả, tệp test, các thư mục thêm vào PYTHONPATH)
CASES = [
    ("Công cụ hồ sơ lab", ROOT / "tools/tests/test_lab_record.py", []),
    ("LAB-00-01 (bộ kiểm topology)", M0 / "lab-00-01/test_check_topology.py", []),
    ("LAB-00-02 (lời giải tham khảo)", M0 / "lab-00-02/test_l2parse.py", [M0 / "reference/lab-00-02", M0 / "common"]),
    ("LAB-00-03 (bộ chấm đáp án)", M0 / "lab-00-03/test_check_answers.py", [M0 / "common"]),
    ("LAB-00-04 (lời giải tham khảo)", M0 / "lab-00-04/test_iperf_report.py", [M0 / "reference/lab-00-04"]),
    ("LAB-01-01 (lời giải tham khảo)", M1 / "lab-01-01/test_linkinfo.py", [M1 / "reference/lab-01-01"]),
    ("LAB-01-02 (lời giải tham khảo)", M1 / "lab-01-02/test_pingfit.py", [M1 / "reference/lab-01-02"]),
    ("LAB-01-03 (lời giải tham khảo)", M1 / "lab-01-03/test_goodput.py", [M1 / "reference/lab-01-03"]),
    ("LAB-01-04 (lời giải tham khảo)", M1 / "lab-01-04/test_udpstats.py", [M1 / "reference/lab-01-04"]),
    ("LAB-02-01 (lời giải tham khảo)", M2 / "lab-02-01/test_ndp.py", [M2 / "reference/lab-02-01"]),
    ("LAB-02-02 (lời giải tham khảo)", M2 / "lab-02-02/test_tcpanalyze.py", [M2 / "reference/lab-02-02"]),
    ("LAB-02-03 (lời giải tham khảo)", M2 / "lab-02-03/test_dnsmsg.py", [M2 / "reference/lab-02-03"]),
    ("LAB-02-04 (lời giải tham khảo)", M2 / "lab-02-04/test_framing.py", [M2 / "reference/lab-02-04"]),
    ("LAB-02-05 (lời giải tham khảo)", M2 / "lab-02-05/test_pmtu.py", [M2 / "reference/lab-02-05"]),
    ("LAB-02-06 (lời giải tham khảo)", M2 / "lab-02-06/test_handshake.py", [M2 / "reference/lab-02-06"]),
    ("LAB-03-01 (lời giải tham khảo)", M3 / "lab-03-01/test_vlancheck.py", [M3 / "reference/lab-03-01"]),
    ("LAB-03-02 (lời giải tham khảo)", M3 / "lab-03-02/test_dot1q.py", [M3 / "reference/lab-03-02"]),
    ("LAB-03-04 (lời giải tham khảo)", M3 / "lab-03-04/test_stp.py", [M3 / "reference/lab-03-04"]),
    ("LAB-03-05 (lời giải tham khảo)", M3 / "lab-03-05/test_lagsim.py", [M3 / "reference/lab-03-05"]),
    ("LAB-03-07 (lời giải tham khảo)", M3 / "lab-03-07/test_snoop.py", [M3 / "reference/lab-03-07"]),
    ("LAB-04-01 (lời giải tham khảo)", M4 / "lab-04-01/test_vlsm.py", [M4 / "reference/lab-04-01"]),
    ("LAB-04-02 (lời giải tham khảo)", M4 / "lab-04-02/test_plancheck.py", [M4 / "reference/lab-04-02"]),
    ("LAB-04-03 (lời giải tham khảo)", M4 / "lab-04-03/test_dhcpmsg.py", [M4 / "reference/lab-04-03"]),
    ("LAB-04-04 (lời giải tham khảo)", M4 / "lab-04-04/test_slaac.py", [M4 / "reference/lab-04-04"]),
    ("LAB-04-05 (lời giải tham khảo)", M4 / "lab-04-05/test_napt.py", [M4 / "reference/lab-04-05"]),
    ("LAB-05-01 (lời giải tham khảo)", M5 / "lab-05-01/test_lpm.py", [M5 / "reference/lab-05-01"]),
    ("LAB-05-02 (lời giải tham khảo)", M5 / "lab-05-02/test_spf.py", [M5 / "reference/lab-05-02"]),
    ("LAB-05-03 (lời giải tham khảo)", M5 / "lab-05-03/test_outage.py", [M5 / "reference/lab-05-03"]),
    ("LAB-05-04 (lời giải tham khảo)", M5 / "lab-05-04/test_bgpsel.py", [M5 / "reference/lab-05-04"]),
    ("LAB-05-06 (lời giải tham khảo)", M5 / "lab-05-06/test_rpf.py", [M5 / "reference/lab-05-06"]),
    ("LAB-05-07 (lời giải tham khảo)", M5 / "lab-05-07/test_dscp.py", [M5 / "reference/lab-05-07"]),
    ("LAB-05-08 (lời giải tham khảo)", M5 / "lab-05-08/test_flowstats.py", [M5 / "reference/lab-05-08"]),
]


def main() -> int:
    failed = 0
    for name, test, extra in CASES:
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
        env["PYTHONPATH"] = os.pathsep.join(str(p) for p in extra)
        # thư mục test được append cuối sys.path để PYTHONPATH (lời giải tham khảo) được ưu tiên
        code = ("import runpy,sys; sys.path.append(sys.argv[1]); "
                "t=sys.argv[2]; sys.argv=[t]; runpy.run_path(t, run_name='__main__')")
        r = subprocess.run([sys.executable, "-c", code, str(test.parent), str(test)],
                           env=env, capture_output=True, encoding="utf-8", errors="replace")
        ran = next((ln for ln in r.stderr.splitlines() if ln.startswith("Ran ")), "")
        print(f"{'OK  ' if r.returncode == 0 else 'LỖI '}{name}  {ran}")
        if r.returncode:
            failed += 1
            print(r.stderr)
    print("Mọi kiểm tra đạt." if not failed else f"{failed} mục lỗi")
    return 1 if failed else 0


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    sys.exit(main())
