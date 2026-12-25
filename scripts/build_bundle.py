#!/usr/bin/env python3
"""Gộp SKILL.md, references và templates thành một file cho AI không đọc được thư mục.

Chạy từ thư mục gốc repo: python3 scripts/build_bundle.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "tntt-skill-mot-file.md"

PARTS = [
    "SKILL.md",
    "references/00-nguon-va-thu-tu-uu-tien.md",
    "references/INDEX.md",
    "templates/bai-khoa.md",
    "templates/cau-hoi-kiem-tra.md",
    "examples/cau-lenh-mau.md",
]


def main() -> None:
    chunks = [
        "# Skill Thiếu Nhi Thánh Thể cho Huynh trưởng (bản một file)\n",
        "File này sinh tự động từ repo tntt-huynh-truong-skill. "
        "Đính kèm file này vào cuộc trò chuyện AI rồi đặt yêu cầu. "
        "Tuân thủ toàn bộ nguyên tắc trong file, đặc biệt không tự bịa quy định khi thiếu nguồn.\n",
    ]
    for rel in PARTS:
        path = ROOT / rel
        if not path.exists():
            print(f"Bỏ qua, chưa có: {rel}")
            continue
        chunks.append(f"\n---\n\n<!-- Nguồn: {rel} -->\n")
        chunks.append(path.read_text(encoding="utf-8").strip() + "\n")
    # Thêm các file chủ đề references đã nạp, theo thứ tự tên file
    known = {ROOT / p for p in PARTS}
    for path in sorted((ROOT / "references").glob("*.md")):
        if path in known:
            continue
        chunks.append(f"\n---\n\n<!-- Nguồn: references/{path.name} -->\n")
        chunks.append(path.read_text(encoding="utf-8").strip() + "\n")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(chunks), encoding="utf-8")
    print(f"Đã ghi {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
