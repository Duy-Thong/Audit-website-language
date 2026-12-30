# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/hang-xom-trai`

- **Route:** `/van-hoa/phu-tho/hang-xom-trai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/hang-xom-trai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__hang-xom-trai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/hang-xom-trai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/hang-xom-trai | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/hang-xom-trai | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/hang-xom-trai | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/hang-xom-trai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/hang-xom-trai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/hang-xom-trai | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[7]` | lửng, cầy giông, cầy hương, lợn rừng, bò rừng, nai, tê giác… | blaireau, civette, loutre, sanglier, bœuf sauvage, cerf, rhinocéros… | `mistranslation` | Dịch nhầm 'cầy hương' thành 'loutre' (rái cá) thay vì civette. | blaireau, grande civette de l'Inde, civette palmiste, sanglier... |
| `ja` | 🔵 LOW | `blocks[4]` | thuộc Xóm Trại (hay còn gọi là xóm Trại Sào), xã Mường Vang, trên độ cao 15m | ソム・チャイ集落（別名ソム・チャイ・サオ）に位置し、谷底から15mの高さにあり | `missing_info` | Bản dịch tiếng Nhật bỏ sót địa danh hành chính 'xã Mường Vang'. | ムオン・ヴァン社のソム・チャイ集落（別名ソム・チャイ・サオ）に位置し... |
| `ko` | 🔵 LOW | `description` | Hang Xóm Trại là di tích khảo cổ tiêu biểu của Văn hóa Hòa Bình | 행 쏨 짜이는 호아빈 문화의 대표적인 고고학 유적으로 | `transliteration_inconsistency` | Phiên âm 'Hang' thành '행' thay vì '항' như ở title, h1 và thân bài ('항 쏨 짜이'). | 항 쏨 짜이는 호아빈 문화의 대표적인 고고학 유적으로 |
