# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/lang-ong-ba-chieu`

- **Route:** `/van-hoa/ho-chi-minh/lang-ong-ba-chieu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/lang-ong-ba-chieu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__lang-ong-ba-chieu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[10]` | được bao quanh bởi tường đá ong. | 石灰岩の壁に囲まれています。 | `mistranslation` | Dịch sai vật liệu 'đá ong' (laterite) thành '石灰岩' (đá vôi). **→ Gợi ý:** ラテライトの壁に囲まれています。 |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Lịch sử Thành phố Hồ Chí Minh | Lịch sử Thành phố Hồ Chí Minh博物館 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). **→ Gợi ý:** ホーチミン市歴史博物館 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). **→ Gợi ý:** ヴィンギエム寺 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). **→ Gợi ý:** ゴックホアン寺 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Lịch sử Thành phố Hồ Chí Minh | Lịch sử Thành phố Hồ Chí Minh 박물관 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. **→ Gợi ý:** 호찌민시 역사 박물관 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. **→ Gợi ý:** 빈응이엠 사찰 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Ngọc Hoàng | Ngọc Hoàng 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. **→ Gợi ý:** 응옥호앙 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Lịch sử Thành phố Hồ Chí Minh | Lịch sử Thành phố Hồ Chí Minh博物馆 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. **→ Gợi ý:** 胡志明市历史博物馆 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. **→ Gợi ý:** 永严寺 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. **→ Gợi ý:** 玉皇寺 |
