# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu`

- **Route:** `/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-qua-ho-nam-quoc-thai-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description, blocks[5]` | xã Đức Thọ, tỉnh Hà Tĩnh | 하띤성 득터社에 있으며 | `mixed_script` | Trộn chữ Hán '社' vào giữa văn bản tiếng Hàn (Hangul). | Sửa '득터社' thành '득터사' hoặc '득터면'. |
| `ko` | 🔵 LOW | `title` | Chùa Quả - Hồ Nam Quốc Thái Tự - Hà Tĩnh \| Deep Culture | 과 사원 - 호남국태사 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
