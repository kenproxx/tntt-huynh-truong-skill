# Nhật ký thay đổi

## 0.3.0 — 26/12/2026

- Nạp Kỹ Năng Sinh Hoạt 9 PDF, Chương Trình Thăng Tiến 12 Sách Giáo Khoa và 12 Sách Giáo Án, trọn bộ 307 bài hát Giáo Lý MP3 theo 12 cấp.
- Thêm references 11 Chương Trình Thăng Tiến, 12 Kỹ Năng Sinh Hoạt, 13 mục lục tải từng file gốc qua Google Drive, 14 bài hát theo bài giáo lý.
- Cắt mọi PDF trên 95 MB theo khoảng trang thành các phần dưới 95 MB trong `dist-pdf-cat/`, giữ bản gốc nguyên cuốn.
- Thử cấu hình OCR trên trang mẫu 5 Sổ tay và cập nhật `scripts/ocr_pdf.py` lên 300 dpi, psm 3, vie kèm hậu xử lý an toàn; quét lại cả 5 Sổ tay, thay bản chính ST-1 và ST-2 bằng bản mới tốt hơn, giữ bản chính cũ của ST-3, ST-TRU và ST-TU.
- OCR đủ 33/33 PDF đợt 2 (3.782 trang, khoảng 1.048.465 từ), mục lục 13 có 349 link tải file lẻ trên Drive, mục lục 14 ghép bài hát theo bài giáo lý với ca chưa chắc được đánh dấu.

## 0.2.0 — 26/12/2026

- Nạp tài liệu lõi từ Google Drive của người sáng lập: Nội quy, Quy chế 2019, Sổ tay Tuyên úy 2019, Trợ úy 2007, Huynh trưởng cấp I, II, III, Nghi thức 2025, tài liệu sa mạc.
- OCR tiếng Việt 6 cuốn Sổ tay và Nghi thức thành Markdown cạnh PDF gốc.
- Chưng cất references 10 chủ đề kèm nguồn, điều và trang; ghi mâu thuẫn giữa các phiên bản ở references/10.
- Chốt giấy phép CC BY-SA 4.0 cho phần tự viết và public repo trên GitHub. PDF gốc dung lượng lớn chưa đưa vào Git, bản text Markdown đầy đủ nằm trong repo.

## 0.1.0 — bản khung

- Dựng cấu trúc repo dùng chung cho mọi AI gồm `SKILL.md` chuẩn, `AGENTS.md`, bản một file trong `dist/`, mẫu đầu ra, câu lệnh mẫu và bộ kiểm thử.
- Chưa nạp tài liệu gốc, chưa chốt giấy phép, chưa public.
