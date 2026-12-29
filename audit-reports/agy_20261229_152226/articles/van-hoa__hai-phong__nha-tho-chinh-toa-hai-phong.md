# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong`

- **Route:** `/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__nha-tho-chinh-toa-hai-phong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[8..10]` | Bảo tàng Hải Phòng / Chùa Nam Hải / Chùa Dư Hàng | Hải Phòng博物館 / Nam Hải寺 / Dư Hàng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. **→ Gợi ý:** ハイフォン博物館 / ナムハイ寺 / ズーハン寺 |
| `ko` | 🟡 MEDIUM | `headings[8..10]` | Bảo tàng Hải Phòng / Chùa Nam Hải / Chùa Dư Hàng | Hải Phòng 박물관 / Nam Hải 사찰 / Dư Hàng 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. **→ Gợi ý:** 하이퐁 박물관 / 남하이 사찰 / 즈항 사찰 |
| `zh` | 🟡 MEDIUM | `headings[8..10]` | Bảo tàng Hải Phòng / Chùa Nam Hải / Chùa Dư Hàng | Hải Phòng博物馆 / Nam Hải寺 / Dư Hàng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. **→ Gợi ý:** 海防博物馆 / 南海寺 / 余杭寺 |
| `en` | 🔵 LOW | `blocks[12]` | Đức cha Phêrô Maria Khuất Văn Tạo | Bishop Pheros Maria Khuat Van Tao | `proper_noun` | Tên thánh 'Phêrô' viết sai thành 'Pheros' (thừa chữ s). **→ Gợi ý:** Bishop Phero Maria Khuat Van Tao |
