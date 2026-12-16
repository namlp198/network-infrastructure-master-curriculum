#!/usr/bin/env python3
"""Dựng repo từ CURRICULUM.md: tách module, sinh khung bài học/lab và đề bài capstone.

    python tools/build_repo.py .

README module và đề bài capstone được sinh lại mỗi lần chạy. Bài học và lab chỉ bị
ghi đè khi còn là khung (còn dòng đánh dấu SKELETON); tệp đã viết tay được giữ nguyên.
"""
import re
import sys
import unicodedata
from pathlib import Path

SKELETON = "**Trạng thái:** khung"

MODULES = {
    "M00": "00-lab-tooling",
    "M01": "01-network-fundamentals",
    "M02": "02-osi-tcpip",
    "M03": "03-switching-vlan",
    "M04": "04-ip-addressing",
    "M05": "05-routing-multicast-qos",
    "M06": "06-wireless",
    "M07": "07-services-linux",
    "M08": "08-security-firewall",
    "M09": "09-enterprise-wan-dc",
    "M10": "10-monitoring-troubleshooting",
    "M11": "11-industrial-iot",
    "M12": "12-automation-sdn",
    "M13": "13-robotics-networking",
}

CAPSTONES = {
    "01": "01-enterprise-lan",
    "02": "02-industrial-outdoor-wifi",
    "03": "03-secure-enterprise",
    "04": "04-industrial-network",
    "05": "05-autonomous-robot-network",
}


def slug(s: str) -> str:
    s = s.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s[:50].strip("-")


def block(lines, start_re, stop_re):
    """Các dòng từ dòng khớp start_re đến trước dòng khớp stop_re."""
    start = next((i for i, ln in enumerate(lines) if re.match(start_re, ln)), None)
    if start is None:
        return []
    end = next((i for i in range(start + 1, len(lines)) if re.match(stop_re, lines[i])), len(lines))
    out = lines[start:end]
    while out and out[-1].strip() in ("", "---"):
        out = out[:-1]
    return out


def parse_module(lines, mid):
    body = block(lines, rf"^## {mid}\. ", r"^(## M\d\d\. |# PHẦN )")
    title = re.sub(rf"^## {mid}\.\s*", "", body[0]).strip()
    lessons = []
    for ln in body:
        m = re.match(r"^### (\d+\.\d+)\.\s+(.*)$", ln)
        if m:
            scope = block(body, rf"^### {re.escape(m.group(1))}\. ", r"^### ")[1:]
            ltitle = re.sub(r"\s*\(Tuần [^)]*\)\s*$", "", m.group(2)).strip()
            lessons.append((m.group(1), ltitle, "\n".join(scope).strip()))
    labs = []
    for ln in block(body, r"^### Bài lab", r"^### ")[1:]:
        m = re.match(r"^(\d+)\.\s+(.*)$", ln)
        if m:
            labs.append(m.group(2).strip())
    done = "\n".join(block(body, r"^### Tiêu chí hoàn thành", r"^### ")[1:]).strip()
    return title, body, lessons, labs, done


def lesson_skeleton(mid, num, title, scope):
    return f"""# Bài {num} — {title}

> **Module:** {mid} · {SKELETON} (cần viết nội dung chi tiết)
> **Tham chiếu giáo trình:** [CURRICULUM.md](../../CURRICULUM.md), mục {num}

## Phạm vi (lấy từ giáo trình)

{scope}

_Các phần còn lại viết theo [mẫu bài học](../../templates/lesson-template.md)._
"""


def lab_skeleton(mid, lab_id, desc, done):
    return f"""# {lab_id} — {desc.rstrip('.')}

> **Module:** {mid} · {SKELETON} (cần viết chi tiết)
> **Tham chiếu giáo trình:** [CURRICULUM.md](../../CURRICULUM.md), {mid}

## Đề bài (lấy từ giáo trình)

{desc}

## Tiêu chí hoàn thành của module

{done}

_Các phần còn lại viết theo [mẫu lab](../../templates/lab-template.md). Hồ sơ nộp: practice lab theo CURRICULUM.md mục 4.3 (`python tools/new_lab_record.py LAB-XX-YY`)._
"""


def write(path: Path, content: str, keep_handwritten=False):
    if keep_handwritten and path.exists() and SKELETON not in path.read_text(encoding="utf-8"):
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8", newline="\n")
    return True


def handwritten(folder: Path, pattern: str):
    """Tệp đã viết tay cho một bài (giữ tên người viết đặt)."""
    for hit in sorted(folder.glob(pattern)) if folder.is_dir() else []:
        if SKELETON not in hit.read_text(encoding="utf-8"):
            return hit
    return None


def prune(folder: Path, keep: set):
    """Xóa khung không còn trong giáo trình; không bao giờ xóa tệp đã viết tay."""
    for f in folder.glob("*.md") if folder.is_dir() else []:
        if f not in keep and SKELETON in f.read_text(encoding="utf-8"):
            f.unlink()


def extract(lines, start_re, stop_re):
    return "\n".join(block(lines, start_re, stop_re)[1:]).strip()


def build_docs(root: Path, lines):
    """LEARNING-ROADMAP.md và references/README.md trích từ CURRICULUM.md."""
    note = "<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->\n\n"
    write(root / "LEARNING-ROADMAP.md", note + "\n\n".join([
        "# Lộ trình học",
        "## Lộ trình thời gian", extract(lines, r"^### Lộ trình thời gian", r"^### "),
        "## Mức năng lực mục tiêu", extract(lines, r"^### Mức năng lực", r"^---"),
        "## Lịch theo tuần", extract(lines, r"^## 10\. ", r"^## 11\. "),
        "## Checklist tiến độ", "Sao chép sang `reports/progress.md` rồi đánh dấu.",
        extract(lines, r"^## 11\. ", r"^(---|# PHẦN )"),
        "## Thang đánh giá", extract(lines, r"^## 5\. ", r"^## 6\. "),
        "## Cơ cấu điểm và điều kiện qua module", extract(lines, r"^## 6\. ", r"^(---|# PHẦN )"),
    ]))
    write(root / "references" / "README.md", note + "\n\n".join([
        "# Tài liệu tham khảo", "Link chưa được kiểm tra lại khi dựng repo.",
        "## Chứng chỉ", extract(lines, r"^## 7\. ", r"^## 8\. "),
        "## Tiêu chuẩn và RFC", extract(lines, r"^## 8\. ", r"^## 9\. "),
        "## Nguồn học", extract(lines, r"^## 9\. ", r"^(---|# PHẦN )"),
    ]))


def build(root: Path):
    lines = (root / "CURRICULUM.md").read_text(encoding="utf-8").split("\n")
    n_lessons = n_labs = 0
    for mid, folder in MODULES.items():
        title, body, lessons, labs, done = parse_module(lines, mid)
        mdir = root / folder
        num_mod = int(mid[1:])

        lesson_links, keep = [], set()
        for num, ltitle, scope in lessons:
            path = handwritten(mdir / "lessons", f"{num}-*.md") or mdir / "lessons" / f"{num}-{slug(ltitle)}.md"
            write(path, lesson_skeleton(mid, num, ltitle, scope), keep_handwritten=True)
            state = "khung" if SKELETON in path.read_text(encoding="utf-8") else "đã viết"
            lesson_links.append(f"| [{num}](lessons/{path.name}) | {ltitle} | {state} |")
            keep.add(path)
            n_lessons += 1

        lab_links = []
        for i, desc in enumerate(labs, 1):
            lab_id = f"LAB-{num_mod:02d}-{i:02d}"
            path = mdir / "labs" / f"{lab_id}.md"
            write(path, lab_skeleton(mid, lab_id, desc, done), keep_handwritten=True)
            state = "khung" if SKELETON in path.read_text(encoding="utf-8") else "đã viết"
            cell = desc.replace("|", "\\|")
            lab_links.append(f"| [{lab_id}](labs/{lab_id}.md) | {cell} | {state} |")
            keep.add(path)
            n_labs += 1

        prune(mdir / "lessons", keep)
        prune(mdir / "labs", keep)

        readme = [
            "<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->",
            "",
            f"# {mid} — {title}",
            "",
            "## Bài học",
            "",
            "| Bài | Chủ đề | Trạng thái |",
            "|---|---|---|",
            *lesson_links,
            "",
            "## Lab",
            "",
            "| Lab | Đề bài | Trạng thái |",
            "|---|---|---|",
            *lab_links,
            "",
            "## Đề cương (trích giáo trình)",
            "",
            *body[1:],
        ]
        write(mdir / "README.md", "\n".join(readme))

    for num, name in CAPSTONES.items():
        body = block(lines, rf"^## Project {num} ", r"^(## Project |# PHẦN )")
        head = [
            "<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->",
            "",
            "#" + body[0][2:],
        ]
        write(root / "capstone" / f"{name}.md", "\n".join(head + body[1:]))

    build_docs(root, lines)
    print(f"{len(MODULES)} module, {n_lessons} bài học, {n_labs} lab, {len(CAPSTONES)} capstone")


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")  # console Windows mặc định không in được tiếng Việt
    build(Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve())
