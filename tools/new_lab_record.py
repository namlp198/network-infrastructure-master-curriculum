#!/usr/bin/env python3
"""Tạo hồ sơ lab 8 mục (CURRICULUM.md mục 4.3) từ templates/lab-record.

    python tools/new_lab_record.py LAB-00-01
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def create(lab_id: str, root: Path = ROOT) -> Path:
    if not re.fullmatch(r"LAB-\d\d-\d\d", lab_id):
        raise ValueError("Mã lab phải dạng LAB-XX-YY")
    dest = root / "lab-records" / lab_id
    if dest.exists():
        raise FileExistsError(f"{dest} đã tồn tại, không ghi đè")
    shutil.copytree(ROOT / "templates" / "lab-record", dest)
    return dest


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        print("Đã tạo", create(sys.argv[1]))
    except (ValueError, FileExistsError) as e:
        sys.exit(str(e))
