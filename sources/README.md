# Tài liệu gốc công khai

Toàn văn bản text Markdown đặt tại đây để mọi AI đọc và đối chiếu trực tiếp. File gốc PDF và MP3 không nằm trong Git, tải riêng từng file qua `../references/13-muc-luc-tai-file.md`.

```text
sources/
  noi-quy/           Nội quy TNTT
  quy-che/           Quy chế TNTT
  so-tay-tuyen-uy/   Sổ tay Tuyên úy
  so-tay-cap-1/      Sổ tay Huynh trưởng cấp I
  so-tay-cap-2/      Sổ tay Huynh trưởng cấp II
  so-tay-cap-3/      Sổ tay Huynh trưởng cấp III
  nghi-thuc/         Sách và tài liệu nghi thức
  ky-nang-sinh-hoat/ Kỹ Năng Sinh Hoạt KN-01 đến KN-09
  chuong-trinh-thang-tien/ Sách Giáo Khoa SGK và Sách Giáo Án SGA theo 12 cấp
  bai-hat-giao-ly/   307 MP3 bài hát Giáo Lý theo 12 cấp, giữ tên file gốc
  lien-doan/         Quy định Giáo phận, Liên đoàn, Hiệp đoàn
  private/           Tài liệu cá nhân tại máy, không đẩy lên Git
```

## Cách đặt tên và định dạng

Mỗi tài liệu gồm hai file cùng tên:

- Bản gốc giữ nguyên, ví dụ `NN-01_noi-quy-tntt_2024.pdf`.
- Bản text Markdown trích từ bản gốc, ví dụ `NN-01_noi-quy-tntt_2024.md`, để AI đọc chính xác từng điều và tìm kiếm được. Bản scan phải OCR rồi kiểm tra lại các trang chứa điều khoản, con số và trình tự nghi thức.

Mã nguồn dùng thống nhất trong toàn repo: `NN` Nội quy, `QC` Quy chế, `ST-TU` Sổ tay Tuyên úy, `ST-1`, `ST-2`, `ST-3` Sổ tay từng cấp, `NT` nghi thức, `KN` Kỹ Năng Sinh Hoạt, `SGK` Sách Giáo Khoa, `SGA` Sách Giáo Án, `LD` Liên đoàn.

Bản text Markdown luôn phải có trong repo vì đó là bản AI đọc chính.

Sổ đăng ký nguồn và thứ tự ưu tiên khi mâu thuẫn nằm tại `../references/00-nguon-va-thu-tu-uu-tien.md`.
