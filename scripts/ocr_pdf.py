#!/usr/bin/env python3
"""OCR một PDF quét ảnh tiếng Việt thành Markdown cùng tên.

Yêu cầu: pdftoppm (poppler), tesseract với gói ngôn ngữ vie, Pillow.
Ví dụ: python3 scripts/ocr_pdf.py sources/so-tay-cap-2/ST-2_....pdf
Trang PDF dạng hai trang sách cạnh nhau (ngang) được tách đôi tự động.
Kết quả là bản OCR chưa hiệu đính, mỗi trang có mốc <!-- Trang PDF n -->.

Cấu hình mặc định chọn từ thử nghiệm 26/12/2026 trên 15 trang mẫu của
5 Sổ tay (mỗi cuốn trang đầu/mục lục, thân bài, cuối): 300 dpi,
psm 3, ngôn ngữ vie, ảnh xám gốc không nhị phân hóa. So với cấu hình cũ
200 dpi psm 6, tỉ lệ từ khớp từ điển tiếng Việt của repo tăng từ
94,54% lên 95,02%; vie+eng làm giảm dấu tiếng Việt, nhị phân hóa thích
ứng sinh nhiều token ký tự lạ nên không dùng.

Hậu xử lý an toàn, chỉ sửa lỗi hệ thống chắc chắn, không sửa nội dung
mơ hồ: chuẩn hóa Unicode NFC, bỏ ký tự điều khiển và ký tự thay thế,
gộp khoảng trắng thừa, bỏ khoảng trắng trước dấu câu, bỏ dòng chỉ gồm
ký tự lạ không có chữ hay số.
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image


def page_count(pdf: Path) -> int:
    out = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":")[1])
    raise RuntimeError(f"Không đọc được số trang của {pdf}")


def postprocess(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    text = "".join(c for c in text if c in "\n\t" or unicodedata.category(c)[0] != "C")
    text = text.replace("�", "")
    lines = []
    for line in text.splitlines():
        line = re.sub(r"[ \t]+", " ", line).strip()
        line = re.sub(r" +([,.;:!?%)\]])", r"\1", line)
        line = re.sub(r"([(\[]) +", r"\1", line)
        if line and not re.search(r"[0-9A-Za-zÀ-ỹ]", line) and len(line) > 2:
            continue  # dòng chỉ gồm ký tự lạ từ khung trang, nhạc, hoa văn
        lines.append(line)
    return "\n".join(lines).strip()


def ocr_image(img: Path, psm: int, lang: str) -> str:
    env = dict(os.environ, OMP_THREAD_LIMIT="1")
    out = subprocess.check_output(
        ["tesseract", str(img), "stdout", "-l", lang, "--psm", str(psm)],
        text=True, env=env, stderr=subprocess.DEVNULL,
    )
    return postprocess(out)


def ocr_page(pdf: Path, page: int, tmp: Path, dpi: int, psm: int, lang: str) -> tuple[int, str]:
    prefix = tmp / f"p{page:04d}"
    subprocess.check_call(
        ["pdftoppm", "-png", "-gray", "-r", str(dpi),
         "-f", str(page), "-l", str(page), str(pdf), str(prefix)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    imgs = sorted(tmp.glob(f"p{page:04d}*.png"))
    if not imgs:
        return page, ""
    img = imgs[0]
    with Image.open(img) as im:
        w, h = im.size
        if w > h * 1.15:  # hai trang sách cạnh nhau, tách trái/phải
            left = tmp / f"p{page:04d}-L.png"
            right = tmp / f"p{page:04d}-R.png"
            im.crop((0, 0, w // 2, h)).save(left)
            im.crop((w // 2, 0, w, h)).save(right)
            text = ocr_image(left, psm, lang) + "\n\n" + ocr_image(right, psm, lang)
        else:
            text = ocr_image(img, psm, lang)
    for f in imgs:
        f.unlink(missing_ok=True)
    return page, text


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("pdfs", nargs="+")
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--psm", type=int, default=3)
    ap.add_argument("--lang", default="vie")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--out-dir", default=None,
                    help="Thư mục ghi Markdown thay vì cạnh PDF, để đối chiếu bản mới")
    args = ap.parse_args()

    for name in args.pdfs:
        pdf = Path(name)
        total = page_count(pdf)
        print(f"{pdf.name}: {total} trang", flush=True)
        with tempfile.TemporaryDirectory(prefix="tntt-ocr-") as td:
            tmp = Path(td)
            with ThreadPoolExecutor(max_workers=args.workers) as ex:
                results = dict(ex.map(
                    lambda p: ocr_page(pdf, p, tmp, args.dpi, args.psm, args.lang),
                    range(1, total + 1),
                ))
        out = pdf.with_suffix(".md")
        if args.out_dir:
            out = Path(args.out_dir) / out.name
            out.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            f"# {pdf.stem}",
            "",
            "> Bản text OCR tự động bằng tesseract tiếng Việt từ PDF quét ảnh cùng tên, "
            f"cấu hình {args.dpi} dpi, psm {args.psm}, ngôn ngữ {args.lang}, "
            "chưa hiệu đính toàn văn. Khi trích quy định quan trọng, đối chiếu lại PDF gốc. "
            "Mốc trang dưới đây là trang PDF.",
            "",
        ]
        for page in range(1, total + 1):
            lines += [f"<!-- Trang PDF {page} -->", "", results.get(page, ""), ""]
        out.write_text("\n".join(lines), encoding="utf-8")
        words = sum(len(t.split()) for t in results.values())
        empty = [p for p, t in results.items() if len(t.split()) < 5]
        print(f"  -> {out} ({out.stat().st_size} bytes, khoảng {words} từ, "
              f"trang gần như trống: {empty})", flush=True)


if __name__ == "__main__":
    sys.exit(main())
