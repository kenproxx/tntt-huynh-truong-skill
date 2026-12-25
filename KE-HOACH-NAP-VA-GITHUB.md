# Kế hoạch nạp tài liệu và chiến lược GitHub

## Đã nạp đợt lõi 25/12/2026

Nội quy 2019, Quy chế Huấn luyện 2019, Sổ tay Tuyên úy và các cấp lãnh đạo 2019, Sổ tay Trợ úy 2007, Sổ tay Huấn luyện Huynh trưởng cấp 1 lần 7, cấp II lần 6, cấp III 2008, Nghi thức 2025 và tài liệu hướng dẫn tổ chức sa mạc. Chi tiết số trang và dung lượng ở PHIEU-NAP-TAI-LIEU.md. Toàn bộ PDF đều là bản quét ảnh, không có lớp text.

## Chưa nạp và lý do

- Chương Trình Thăng Tiến: 12 Sách Giáo Khoa 1.264,2 MB và 12 Sách Giáo Án 1.248,0 MB. Chưa tải trong đợt lõi vì tổng 2,5 GB, nhiều file trên 100 MB, cần quyết định cách phát hành trước.
- Trọn bộ bài hát Giáo Lý: 307 file MP3 trong 12 thư mục, khoảng 1.123,4 MB. Chưa tải vì là audio, AI không đọc trực tiếp như text, cần catalog và metadata trước, file gốc phát hành riêng.
- Kỹ Năng Sinh Hoạt: 9 PDF khoảng 399,1 MB, có file trên 100 MB. Nạp ở đợt sau theo từng chủ đề sinh hoạt.

Danh sách đầy đủ tại CATALOG-DRIVE.md.

## Chiến lược GitHub cho file lớn

GitHub chặn file thường trên 100 MB trong repo. Các file lõi vượt ngưỡng gồm Sổ tay cấp II 132,7 MB và Sổ tay cấp III 232,2 MB, cùng nhiều file giáo khoa, giáo án và kỹ năng sinh hoạt.

Phương án đề xuất, theo thứ tự ưu tiên:

1. **Bản text Markdown trong repo** là bản AI đọc chính. OCR hoặc chép nguyên văn từng tài liệu, chia theo chương hoặc bài nếu quá dài. Đây là phần bắt buộc, dung lượng nhỏ.
2. **Bản gốc PDF nén lại** bằng cách giảm độ phân giải quét xuống mức đọc rõ, mục tiêu dưới 100 MB mỗi file, để đẩy thẳng vào repo. Phải kiểm tra trang chữ nhỏ và hình minh họa sau khi nén, giữ bản gốc chất lượng cao ở Drive.
3. **GitHub Releases** đính kèm bản gốc dung lượng lớn cho người cần in hoặc lưu trữ. Releases không nằm trong lịch sử Git nên repo nhẹ, người dùng tải riêng.
4. **Git LFS** chỉ dùng nếu thật sự cần versioning file gốc trong repo, vì LFS có hạn mức băng thông và dung lượng, người clone phải cài thêm.

Không đưa MP3 vào repo Git. Catalog bài hát nằm trong repo, file audio phát hành qua Releases hoặc giữ ở Drive và dẫn link.

## OCR

Máy hiện tại không có tesseract. Lệnh cài đặt qua apt cần phê duyệt và đã hết thời gian chờ phê duyệt ngày 25/12/2026, chưa cài được. Đợt này Nội quy và Quy chế được chép nguyên văn từ ảnh trang để có bản text dùng ngay, đánh dấu rõ là bản chép cần đối chiếu. Khi có OCR tiếng Việt, chạy lại toàn bộ Sổ tay và đối chiếu với bản chép mẫu để đo độ chính xác trước khi tin dùng hàng loạt.
