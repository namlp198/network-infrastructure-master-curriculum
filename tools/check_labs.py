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
