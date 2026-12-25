#!/usr/bin/env python3
"""OCR một PDF quét ảnh tiếng Việt thành Markdown cùng tên.

Yêu cầu: pdftoppm (poppler) và tesseract với gói ngôn ngữ vie.
Ví dụ: python3 scripts/ocr_pdf.py sources/so-tay-cap-2/ST-2_....pdf
Trang PDF dạng hai trang sách cạnh nhau (ngang) được tách đôi tự động.
Kết quả là bản OCR chưa hiệu đính, mỗi trang có mốc <!-- Trang PDF n -->.
"""
import argparse
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image


def page_count(pdf: Path) -> int:
    out = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":")[1])
    raise RuntimeError(f"Không đọc được số trang của {pdf}")


def ocr_image(img: Path) -> str:
    env = dict(os.environ, OMP_THREAD_LIMIT="1")
    out = subprocess.check_output(
        ["tesseract", str(img), "stdout", "-l", "vie", "--psm", "6"],
        text=True, env=env, stderr=subprocess.DEVNULL,
    )
    return out.strip()


def ocr_page(pdf: Path, page: int, tmp: Path, dpi: int) -> tuple[int, str]:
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
            text = ocr_image(left) + "\n\n" + ocr_image(right)
        else:
            text = ocr_image(img)
    for f in imgs:
        f.unlink(missing_ok=True)
    return page, text


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("pdfs", nargs="+")
    ap.add_argument("--dpi", type=int, default=200)
    ap.add_argument("--workers", type=int, default=3)
    args = ap.parse_args()

    for name in args.pdfs:
        pdf = Path(name)
        total = page_count(pdf)
        print(f"{pdf.name}: {total} trang", flush=True)
        with tempfile.TemporaryDirectory(prefix="tntt-ocr-") as td:
            tmp = Path(td)
            with ThreadPoolExecutor(max_workers=args.workers) as ex:
                results = dict(ex.map(
                    lambda p: ocr_page(pdf, p, tmp, args.dpi),
                    range(1, total + 1),
                ))
        out = pdf.with_suffix(".md")
        lines = [
            f"# {pdf.stem}",
            "",
            "> Bản text OCR tự động bằng tesseract tiếng Việt từ PDF quét ảnh cùng tên, "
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
