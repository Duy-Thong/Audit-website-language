# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/van-mieu-mao-dien`

- **Route:** `/van-hoa/hai-phong/van-mieu-mao-dien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/van-mieu-mao-dien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__van-mieu-mao-dien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/van-mieu-mao-dien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/van-mieu-mao-dien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/van-mieu-mao-dien | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/van-mieu-mao-dien | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/van-mieu-mao-dien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/van-mieu-mao-dien | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/van-mieu-mao-dien | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[13]` | Quần thể Văn Miếu gồm nhiều hạng mục như Văn Miếu môn, khu nhà bia, Đông vu, Tây vu, Tiền tế, Hậu cung và nhà Khải Thánh. | ...incluye varias secciones como la puerta del Templo, el área de estelas, Đông vu, Tây vu, Tiền tế, Hậu cung... | `untranslated_term` | Four Vietnamese architectural terms ('Đông vu, Tây vu, Tiền tế, Hậu cung') are left untranslated inside a Spanish sentence. | ...los pabellones este y oeste (Đông vu, Tây vu), la sala de ofrendas (Tiền tế), el santuario posterior (Hậu cung)... |
| `es` | 🟡 MEDIUM | `description` | Nơi đây từng là trường thi Hương của trấn Hải Dương, có chức năng thờ phụng các... | Fue sede del examen Hương del distrito de Hải Dương... | `mistranslation` | 'trấn Hải Dương' (an old province/circuit) is mistranslated as 'distrito de Hải Dương' (district = huyện) here and in headings[3], blocks[7..10]. | Fue sede del examen Hương de la provincia/región de Hải Dương... |
| `de` | 🔵 LOW | `blocks[10]` | Giá trị nổi bật của Văn Miếu Mao Điền được thể hiện qua hệ thống bia đá đề danh các vị đại khoa... | ...zeigt sich im System der Steinstele, die die Namen der großen Gelehrten der Provinz Hải Dương tragen. | `grammar` | Singular 'der Steinstele' used with plural verb 'tragen' (also 'Steinstele' instead of plural 'Steinstelen' in blocks[13]). | ...im System der Steinstelen, die die Namen... |
| `ko` | 🔵 LOW | `title` | Văn miếu Mao Điền - Hải Phòng \| Deep Culture | 마오디엔 문묘 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
