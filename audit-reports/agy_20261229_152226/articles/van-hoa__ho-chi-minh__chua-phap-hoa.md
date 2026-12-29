# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/chua-phap-hoa`

- **Route:** `/van-hoa/ho-chi-minh/chua-phap-hoa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/chua-phap-hoa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__chua-phap-hoa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/chua-phap-hoa | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/chua-phap-hoa | 🔵 LOW | 2 | 0 | 0 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/chua-phap-hoa | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | tọa lạc tại số 870 đường Trường Sa, phường Nhiêu Lộc, Thành phố Hồ Chí Minh | 坐落于胡志明市饶禄坊长征路870号 | `wrong_place_name` | Dịch sai tên đường: 'đường Trường Sa' bị dịch thành '长征路' (đường Trường Chinh). **→ Gợi ý:** 坐落于胡志明市饶禄坊长沙路870号 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Phụ nữ Nam Bộ | Phụ nữ Nam Bộ博物館 | `mixed_script` | Trộn cụm từ tiếng Việt có dấu (Phụ nữ Nam Bộ) với chữ Hán (博物館) trong tiếng Nhật; các bài khác dịch là 南部女性博物館. **→ Gợi ý:** 南部女性博物館 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt (Vĩnh Nghiêm) với chữ Hán (寺) trong tiếng Nhật; các bài khác dịch là ヴィンギエム寺. **→ Gợi ý:** ヴィンギエム寺 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Phụ nữ Nam Bộ | Phụ nữ Nam Bộ博物馆 | `mixed_script` | Trộn cụm từ tiếng Việt có dấu (Phụ nữ Nam Bộ) với chữ Hán (博物馆); các bài khác dịch là 南部妇女博物馆. **→ Gợi ý:** 南部妇女博物馆 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt (Vĩnh Nghiêm) với chữ Hán (寺); các bài khác dịch là 永严寺. **→ Gợi ý:** 永严寺 |
| `ko` | 🔵 LOW | `headings[8], blocks[15]` | Bảo tàng Phụ nữ Nam Bộ | Phụ nữ Nam Bộ 박물관 | `untranslated_fragment` | Sót cụm từ tiếng Việt có dấu (Phụ nữ Nam Bộ) trong tiếng Hàn; các bài khác dịch là 남부 여성 박물관. **→ Gợi ý:** 남부 여성 박물관 |
| `ko` | 🔵 LOW | `headings[9], blocks[16]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm 사찰 | `untranslated_fragment` | Sót tên tiếng Việt có dấu (Vĩnh Nghiêm) trong tiếng Hàn; các bài khác dịch là 빈응히엠 사원. **→ Gợi ý:** 빈응히엠 사원 |
