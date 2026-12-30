# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/dinh-chua-luong-trung`

- **Route:** `/van-hoa/thanh-hoa/dinh-chua-luong-trung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/dinh-chua-luong-trung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__dinh-chua-luong-trung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/dinh-chua-luong-trung | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/dinh-chua-luong-trung | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/dinh-chua-luong-trung | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/dinh-chua-luong-trung | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/dinh-chua-luong-trung | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/dinh-chua-luong-trung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/dinh-chua-luong-trung | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[8], blocks[14]` | Đền thờ Tống Duy Tân | thờ Tống Duy Tân Temple | `leftover_vietnamese` | Sót từ tiếng Việt viết thường 'thờ' trong tên địa điểm tiếng Anh. | Tống Duy Tân Temple |
| `ja` | 🟠 HIGH | `headings[8], blocks[14]` | Đền thờ Tống Duy Tân | thờ Tống Duy Tân祠 | `character_mixing` | Sót tiếng Việt có dấu 'thờ Tống Duy Tân' ghép với chữ Hán '祠'. | トン・ズイ・タン廟 |
| `ko` | 🟠 HIGH | `headings[8], blocks[14]` | Đền thờ Tống Duy Tân | thờ Tống Duy Tân 사당 | `character_mixing` | Sót tiếng Việt có dấu 'thờ Tống Duy Tân' ghép với tiếng Hàn '사당'. | 똥주이떤 사당 |
| `zh` | 🟠 HIGH | `headings[8], blocks[14]` | Đền thờ Tống Duy Tân | thờ Tống Duy Tân庙 | `character_mixing` | Sót tiếng Việt có dấu 'thờ Tống Duy Tân' ghép với chữ Hán '庙'. | 宋维新祠 |
| `en` | 🟡 MEDIUM | `headings[10], blocks[16]` | Di tích Lam Kinh | Di tích Lam Kinh | `untranslated` | Tên địa điểm liên quan chưa được dịch sang tiếng Anh. | Lam Kinh Relic Site |
| `ja` | 🟡 MEDIUM | `headings[10], blocks[16]` | Di tích Lam Kinh | Di tích Lam Kinh | `untranslated` | Tên địa điểm liên quan chưa được dịch sang tiếng Nhật. | ラムキン遺跡 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[15]` | Chùa Tranh | Tranh寺 | `character_mixing` | Sót chữ Latin 'Tranh' ghép với chữ Hán '寺' trong tiếng Nhật. | チャイン寺 |
| `ko` | 🟡 MEDIUM | `headings[10], blocks[16]` | Di tích Lam Kinh | Di tích Lam Kinh | `untranslated` | Tên địa điểm liên quan chưa được dịch sang tiếng Hàn. | 람낀 유적지 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[15]` | Chùa Tranh | Tranh 사찰 | `character_mixing` | Sót chữ Latin 'Tranh' ghép với tiếng Hàn '사찰'. | 짜인 사찰 |
| `zh` | 🟡 MEDIUM | `headings[10], blocks[16]` | Di tích Lam Kinh | Di tích Lam Kinh | `untranslated` | Tên địa điểm liên quan chưa được dịch sang tiếng Trung. | 蓝京遗迹 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[15]` | Chùa Tranh | Tranh寺 | `character_mixing` | Sót chữ Latin 'Tranh' ghép với chữ Hán '寺' trong tiếng Trung. | 争寺 |
| `de` | 🔵 LOW | `description` | đời sống tín ngưỡng văn hóa làng quê Bá Thước. | des religiösen und kulturellen Lebens des ländlichen Raums von Bá... | `truncation` | Mô tả bị cắt cụt giữa tên địa danh 'Bá Thước' thành 'Bá...'. | des religiösen und kulturellen Lebens der ländlichen Gegend von Bá Thước. |
