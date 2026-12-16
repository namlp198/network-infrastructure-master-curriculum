#!/usr/bin/env python3
"""Tạo hồ sơ lab theo CURRICULUM.md mục 4.3.

    python tools/new_lab_record.py LAB-00-01   # practice/M00-lab-01/
    python tools/new_lab_record.py M00         # portfolio/M00-lab-tooling/ (8 thành phần)
"""
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_repo import MODULES  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def create(ident: str, root: Path = ROOT) -> Path:
    practice = re.fullmatch(r"LAB-(\d\d)-(\d\d)", ident)
    if practice:
        dest = root / "practice" / f"M{practice[1]}-lab-{practice[2]}"
        template = "practice-record"
    elif ident in MODULES:
        dest = root / "portfolio" / f"{ident}-{MODULES[ident].split('-', 1)[1]}"
        template = "lab-record"
    else:
        raise ValueError("Cần mã lab dạng LAB-XX-YY hoặc mã module M00–M13")
    if dest.exists():
        raise FileExistsError(f"{dest} đã tồn tại, không ghi đè")
    shutil.copytree(ROOT / "templates" / template, dest)
    return dest


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")  # console Windows mặc định không in được tiếng Việt
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        print("Đã tạo", create(sys.argv[1]))
    except (ValueError, FileExistsError) as e:
        sys.exit(str(e))
