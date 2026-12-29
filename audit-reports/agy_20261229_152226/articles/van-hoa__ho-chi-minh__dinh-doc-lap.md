# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/dinh-doc-lap`

- **Route:** `/van-hoa/ho-chi-minh/dinh-doc-lap`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/dinh-doc-lap
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__dinh-doc-lap.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/dinh-doc-lap | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/dinh-doc-lap | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/dinh-doc-lap | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/dinh-doc-lap | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/dinh-doc-lap | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/dinh-doc-lap | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/dinh-doc-lap | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). **→ Gợi ý:** ゴックホアン寺（玉皇殿） |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Bảo tàng Thành phố Hồ Chí Minh | Thành phố Hồ Chí Minh博物館 | `mixed_script` | Trộn cụm tiếng Việt có dấu với chữ Hán (CJK) và không dịch 'Thành phố'. **→ Gợi ý:** ホーチミン市博物館 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | phường Bến Thành | 벤탄坊 | `mixed_script` | Lẫn chữ Hán (坊) vào giữa câu tiếng Hàn. **→ Gợi ý:** 벤탄동 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Ngọc Hoàng | Ngọc Hoàng 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. **→ Gợi ý:** 응옥호앙 사찰 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Bảo tàng Thành phố Hồ Chí Minh | Thành phố Hồ Chí Minh 박물관 | `mixed_script` | Trộn cụm tiếng Việt có dấu với chữ Hangul và không dịch 'Thành phố'. **→ Gợi ý:** 호찌민시 박물관 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. **→ Gợi ý:** 玉皇寺 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Bảo tàng Thành phố Hồ Chí Minh | Thành phố Hồ Chí Minh博物馆 | `mixed_script` | Trộn cụm tiếng Việt có dấu với chữ Hán và không dịch 'Thành phố'. **→ Gợi ý:** 胡志明市博物馆 |
