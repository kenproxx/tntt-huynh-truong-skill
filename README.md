# Skill Thiếu Nhi Thánh Thể cho Huynh trưởng

Skill mở giúp Tuyên úy, Huynh trưởng các cấp, Trợ úy và Trợ tá dùng AI để tra cứu Nội quy, Quy chế, Sổ tay, soạn bài khóa, giáo án, nghi thức, câu hỏi và xử lý tình huống sinh hoạt Thiếu Nhi Thánh Thể, với nguyên tắc luôn đối chiếu nguồn và không tự bịa quy định.

> Trạng thái hiện tại: bản 0.3.0. Đã nạp tài liệu lõi, Kỹ Năng Sinh Hoạt, Chương Trình Thăng Tiến và 307 bài hát Giáo Lý; references 14 file. Bản OCR chưa hiệu đính toàn văn, khi trích quy định quan trọng phải đối chiếu PDF gốc.

## Dùng trong 1 phút, không cần biết code

Chọn đúng một cách theo AI bạn đang dùng:

| Bạn dùng | Cách dùng |
|---|---|
| ChatGPT, Gemini hoặc AI chat bất kỳ | Tải file `dist/tntt-skill-mot-file.md`, đính kèm vào cuộc trò chuyện, rồi đặt câu hỏi |
| Claude Project hoặc Custom GPT hoặc Gemini Gem | Đưa `dist/tntt-skill-mot-file.md` vào phần kiến thức hoặc chỉ dẫn của Project, GPT hoặc Gem |
| Muse, Codex, Cursor hoặc AI hỗ trợ Agent Skills | Sao chép cả thư mục này vào nơi AI đó nạp skill, AI sẽ đọc `SKILL.md` |
| AI đọc được thư mục dự án | Mở thư mục này làm dự án, AI đọc `AGENTS.md` rồi theo đường dẫn tới `SKILL.md` |

Ví dụ câu lệnh mẫu:

```text
Dùng skill TNTT trong file đính kèm. Soạn bài khóa 45 phút về các nghi thức tại đoàn cho Huynh trưởng cấp II. Ghi nguồn cho từng quy định, phần nào chưa có nguồn thì nói rõ là chưa có nguồn, không tự suy đoán.
```

Thêm ví dụ tại `examples/cau-lenh-mau.md`.

## Vì sao cấu trúc này dùng được cho mọi AI

- `SKILL.md` là bản chuẩn duy nhất chứa cách làm việc. Mọi file adapter chỉ trỏ về đây, không chép lại quy tắc để tránh lệch nhau khi cập nhật.
- `references/` chứa kiến thức đã chưng cất theo chủ đề, viết bằng Markdown thuần, AI nào cũng đọc được.
- `templates/` chứa mẫu đầu ra dùng chung.
- `dist/tntt-skill-mot-file.md` là bản gộp một file cho AI không đọc được thư mục. File này được sinh tự động bằng `scripts/build_bundle.py`, không sửa tay.
- Không phụ thuộc phần mềm, tài khoản hay API riêng nào.

## Tài liệu gốc công khai

Repo công khai bản text Markdown toàn văn Nội quy, Quy chế, Sổ tay Tuyên úy, Sổ tay Huynh trưởng các cấp, Kỹ Năng Sinh Hoạt, Chương Trình Thăng Tiến và tài liệu liên quan trong `sources/` để mọi AI đọc và đối chiếu trực tiếp. File gốc PDF và MP3 tải riêng từng file qua mục lục Drive ở `references/13-muc-luc-tai-file.md`. Xem `BAN-QUYEN-TAI-LIEU.md` về ghi nguồn.

## Tải file gốc PDF và bài hát MP3

File gốc nằm trên Google Drive công khai của người sáng lập, tải riêng từng file đúng nhu cầu: mục lục link xem và tải trực tiếp từng PDF, từng MP3 tại `references/13-muc-luc-tai-file.md`. Bài hát theo bài giáo lý tra tại `references/14-bai-hat-theo-bai-giao-ly.md`.

## Cấu trúc repo

```text
SKILL.md              Bản chuẩn duy nhất của skill
AGENTS.md             Cửa vào cho AI đọc thư mục dự án
README.md             Hướng dẫn cho người dùng
references/           Kiến thức chưng cất theo chủ đề, kèm nguồn
templates/            Mẫu bài khóa và câu hỏi
examples/             Câu lệnh mẫu
adapters/             Hướng dẫn ngắn cho từng nền tảng AI
sources/              Toàn văn tài liệu gốc công khai và sổ đăng ký nguồn
tests/                Bộ câu hỏi kiểm thử, gồm ca bẫy bịa quy định
scripts/              Script gộp bản một file
dist/                 Bản một file sinh tự động
```

## Đóng góp

Xem `CONTRIBUTING.md`. Mọi đóng góp về nội dung phải kèm nguồn gồm tên tài liệu, năm hoặc phiên bản, điều hoặc trang.

## Giấy phép

Phần nội dung do dự án tự viết dùng giấy phép **CC BY-SA 4.0**: dùng và sửa tự do, ghi nguồn, bản sửa phát hành phải mở theo cùng giấy phép. Xem `LICENSE.md`. Văn bản chính thức trong `sources/` thuộc quyền cấp ban hành, xem `BAN-QUYEN-TAI-LIEU.md`.
