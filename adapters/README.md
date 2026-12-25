# Dùng skill trên từng nền tảng AI

Nguyên tắc chung: mọi nền tảng đều dùng cùng một nội dung chuẩn. Khác nhau chỉ ở cách đưa file vào.

## AI chat bất kỳ như ChatGPT, Gemini

Đính kèm `dist/tntt-skill-mot-file.md` vào cuộc trò chuyện và dùng câu lệnh mẫu trong `examples/cau-lenh-mau.md`. Cách này không cần cài đặt gì.

## Custom GPT, Claude Project, Gemini Gem

Đưa `dist/tntt-skill-mot-file.md` vào phần kiến thức hoặc chỉ dẫn. Đặt tên trợ lý là Huynh trưởng TNTT. Khi repo ra bản mới, thay file cũ bằng file mới, không sửa tay nội dung trong trợ lý để tránh lệch bản chuẩn.

## AI hỗ trợ Agent Skills như Muse, Codex, Cursor

Sao chép cả thư mục repo vào nơi nền tảng nạp skill. AI đọc phần mô tả trong `SKILL.md` để tự kích hoạt khi người dùng nhắc tới TNTT hoặc Huynh trưởng, và chỉ mở file chủ đề trong `references/` khi cần.

## AI đọc thư mục dự án

Mở thư mục repo làm dự án. `AGENTS.md` ở thư mục gốc chỉ đường cho AI tới `SKILL.md`.
