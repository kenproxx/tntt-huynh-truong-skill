# Phiếu nạp tài liệu vào repo

Trạng thái cập nhật khi nhận từng tài liệu. Ưu tiên nạp theo thứ tự từ trên xuống.

| Thứ tự | Mã nguồn | Tài liệu | Thư mục đích | Năm hoặc phiên bản | Cấp ban hành | Trạng thái |
|---|---|---|---|---|---|---|
| 1 | NN-01 | Nội quy TNTT | sources/noi-quy/ | 2019 | Hội đồng Giám mục Việt Nam, Ủy ban Giới trẻ và Thiếu nhi | Đã tải bản gốc 18 trang quét ảnh và chép nguyên văn thành Markdown, Điều 1-71, còn 2 chỗ không rõ ở lời bài ca |
| 2 | QC-01 | Quy chế Huấn luyện | sources/quy-che/ | 2019 | Thiếu Nhi Thánh Thể Việt Nam | Đã tải bản gốc 18 trang quét ảnh và chép nguyên văn thành Markdown; bản Google Docs chưa trích được vì Docs connector chưa kết nối, cần đối chiếu sau |
| 3 | ST-TU | Sổ tay Tuyên úy và các cấp lãnh đạo TNTT (có cập nhật và bổ sung) | sources/so-tay-tuyen-uy/ | 2019 | Thiếu Nhi Thánh Thể Việt Nam | Đã tải 69,5 MB, 160 trang quét ảnh, đã OCR thành Markdown cùng tên, chưa hiệu đính toàn văn |
| 4 | ST-1 | Sổ tay Huấn luyện Huynh trưởng cấp 1 (lần 7, có sửa chữa và bổ sung) | sources/so-tay-cap-1/ | Lần 7, chưa rõ năm | Thiếu Nhi Thánh Thể Việt Nam | Đã tải 52,4 MB, 128 trang quét ảnh, đã OCR thành Markdown cùng tên, chưa hiệu đính toàn văn |
| 5 | ST-2 | Sổ tay Huấn luyện Huynh trưởng cấp II (lần 6, có sửa chữa và bổ sung) | sources/so-tay-cap-2/ | Lần 6, chưa rõ năm | Thiếu Nhi Thánh Thể Việt Nam | Đã tải 132,7 MB, 176 trang quét ảnh, trên 100 MB, đã OCR thành Markdown cùng tên, chưa hiệu đính toàn văn, còn phương án GitHub cho PDF gốc |
| 6 | ST-3 | Sổ tay Huấn luyện Huynh trưởng cấp III (có cập nhật và bổ sung) | sources/so-tay-cap-3/ | 2008 | Thiếu Nhi Thánh Thể Việt Nam | Đã tải 232,2 MB, 288 trang quét ảnh, trên 100 MB, đã OCR thành Markdown cùng tên, chưa hiệu đính toàn văn, còn phương án GitHub cho PDF gốc |
| 7 | NT-01 | Nghi thức Thiếu Nhi Thánh Thể Việt Nam | sources/nghi-thuc/ | 2025 (theo tên file) | Thiếu Nhi Thánh Thể Việt Nam | Đã tải 40,6 MB, 48 trang PDF dạng 2 trang sách mỗi trang, nội dung sách tới trang 91, đã OCR thành Markdown cùng tên, chưa hiệu đính toàn văn |
| 8 | ST-TRU | Sổ tay Trợ úy TNTT (có cập nhật và bổ sung), file Drive tên 07. STTU nhưng bìa là Trợ úy | sources/so-tay-tro-uy/ | 2007 | Thiếu Nhi Thánh Thể Việt Nam | Đã tải 50,1 MB, 112 trang quét ảnh, đã OCR thành Markdown cùng tên, chưa hiệu đính toàn văn |
| 9 | SM-01 | Tài liệu hướng dẫn tổ chức sa mạc | sources/sa-mac/ | Chưa rõ | Chưa rõ | Đã tải pptx 0,2 MB, 43 slide, đã trích text Markdown |
| 10 | LD-01 | Quy định Giáo phận hoặc Liên đoàn | sources/lien-doan/ | Chưa rõ | Chưa rõ | Chờ nhận |

## Việc làm ngay khi nhận một tài liệu

1. Giữ nguyên bản gốc, đổi tên theo mã nguồn và đặt vào đúng thư mục.
2. Trích text thành file Markdown cùng tên. Bản scan thì OCR và kiểm tra lại trang chứa điều khoản, con số, trình tự nghi thức.
3. Điền sổ đăng ký nguồn trong references/00-nguon-va-thu-tu-uu-tien.md.
4. Chưng cất vào file chủ đề tương ứng trong references/, mỗi ý quan trọng kèm mã nguồn, điều hoặc trang.
5. Ghi điểm khác biệt với phiên bản cũ nếu có.
6. Chạy lại bộ kiểm thử và gộp lại dist/tntt-skill-mot-file.md.
