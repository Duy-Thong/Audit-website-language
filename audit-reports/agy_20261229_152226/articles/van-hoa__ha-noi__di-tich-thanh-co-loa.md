# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/di-tich-thanh-co-loa`

- **Route:** `/van-hoa/ha-noi/di-tich-thanh-co-loa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/di-tich-thanh-co-loa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__di-tich-thanh-co-loa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `blocks[4]` | của thời kỳ tiền – sơ sử Việt Nam. | del período protohistórico y protohistórico de Vietnam. | `mistranslation` | Dịch sai và lặp từ: 'tiền – sơ sử' bị dịch thành 'protohistórico y protohistórico' (thiếu 'prehistórico'). | del período prehistórico y protohistórico de Vietnam. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | thuộc xã Đông Anh, thành phố Hà Nội. | 하노이시 동아인社에 위치합니다. | `mixed_script` | Trộn chữ Hán '社' vào giữa câu tiếng Hàn (Hán lẫn Hàn). | 하노이시 동아인면에 위치합니다. |
| `ko` | 🔵 LOW | `title` | Di tích Thành Cổ Loa - Hà Nội \| Deep Culture | 꼴로아 성 유적 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
