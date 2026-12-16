#!/usr/bin/env python3
"""Kiểm tra hồ sơ lab.

    python tools/check_lab_record.py portfolio/M00-lab-tooling   # đủ 8 thành phần
    python tools/check_lab_record.py practice/M00-lab-01         # notes.md + bằng chứng
"""
import ipaddress
import re
import sys
from pathlib import Path

FILES = ["README.md", "ip-plan.md", "results.md", "troubleshooting.md", "lessons-learned.md"]
DIRS = ["configs", "captures"]
PLACEHOLDER = "<điền"


def addresses(text: str):
    """Trả (có IPv4, có IPv6) dựa trên các địa chỉ/prefix hợp lệ trong văn bản."""
    v4 = v6 = False
    for tok in re.findall(r"[0-9A-Fa-f:.]{3,}(?:/\d{1,3})?", text):
        try:
            ip = ipaddress.ip_interface(tok.strip(".") if "/" not in tok else tok)
        except ValueError:
            continue
        v4 |= ip.version == 4
        v6 |= ip.version == 6
    return v4, v6


def check_practice(folder: Path):
    """Practice lab: notes.md đã điền và ít nhất một tệp cấu hình/capture/output."""
    errors = []
    notes = folder / "notes.md"
    if not notes.is_file():
        errors.append("thiếu notes.md")
    elif PLACEHOLDER in notes.read_text(encoding="utf-8"):
        errors.append(f"notes.md: còn chỗ trống '{PLACEHOLDER}…>'")
    if not any(f.is_file() and f.name not in ("notes.md", ".gitkeep") for f in folder.rglob("*")):
        errors.append("chưa có tệp cấu hình, capture hoặc output đo nào")
    return errors


def check(folder: Path):
    """Trả danh sách lỗi; rỗng nghĩa là đạt."""
    if folder.parent.name == "practice":
        return check_practice(folder)
    errors = []
    for d in DIRS:
        if not (folder / d).is_dir():
            errors.append(f"thiếu thư mục {d}/")
    for f in FILES:
        p = folder / f
        if not p.is_file():
            errors.append(f"thiếu {f}")
        elif PLACEHOLDER in p.read_text(encoding="utf-8"):
            errors.append(f"{f}: còn chỗ trống '{PLACEHOLDER}…>'")

    topo = folder / "topology.md"
    if not (folder / "topology.png").is_file():
        if not topo.is_file():
            errors.append("thiếu topology.png hoặc topology.md (Mermaid)")
        else:
            text = topo.read_text(encoding="utf-8")
            if "```mermaid" not in text:
                errors.append("topology.md: không có khối mermaid")
            if PLACEHOLDER in text:
                errors.append(f"topology.md: còn chỗ trống '{PLACEHOLDER}…>'")

    plan = folder / "ip-plan.md"
    if plan.is_file():
        text = plan.read_text(encoding="utf-8")
        v4, v6 = addresses(text)
        if not v4:
            errors.append("ip-plan.md: không có địa chỉ IPv4")
        if not v6 and not re.search(r"Bỏ IPv6:\s*\S", text):
            errors.append("ip-plan.md: không có IPv6 và không ghi 'Bỏ IPv6: <lý do>'")
    return errors


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")  # console Windows mặc định không in được tiếng Việt
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    target = Path(sys.argv[1])
    if not target.is_dir():
        sys.exit(f"Không có thư mục {target}")
    problems = check(target)
    for e in problems:
        print(" -", e)
    print("ĐẠT" if not problems else f"CHƯA ĐẠT ({len(problems)} mục)")
    sys.exit(1 if problems else 0)
