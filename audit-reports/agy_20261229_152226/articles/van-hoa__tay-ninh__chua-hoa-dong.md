# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-hoa-dong`

- **Route:** `/van-hoa/tay-ninh/chua-hoa-dong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-hoa-dong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-hoa-dong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-hoa-dong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-hoa-dong | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-hoa-dong | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-hoa-dong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-hoa-dong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-hoa-dong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-hoa-dong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[4], blocks[10], blocks[11], blocks[13]` | Ba gian, ba nhịp | 三間、三柱 / 三間三柱 | `wrong_cultural_term` | Dịch 'ba nhịp' (ba bước gian/nhịp kiến trúc) thành '三柱' (ba cột), mâu thuẫn với '四柱式' (tứ trụ) ở cùng đoạn. | 三間・三スパン（または三間三架） |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[16]` | Chùa Thiền Lâm (Chùa Gò Kén) | Thiền Lâm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Thiền Lâm) với chữ Hán (寺) và thiếu phần '(Chùa Gò Kén)'. | ティエンラム寺（ゴーケン寺） |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[17]` | Chùa Bảo Pháp | Bảo Pháp寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bảo Pháp) với chữ Hán (寺). | バオファップ寺 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[16]` | Chùa Thiền Lâm (Chùa Gò Kén) | Thiền Lâm 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Thiền Lâm) với tiếng Hàn (사찰) và thiếu phần '(Chùa Gò Kén)'. | 티엔럼 사찰 (고껜 사찰) |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[17]` | Chùa Bảo Pháp | Bảo Pháp 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bảo Pháp) với tiếng Hàn (사찰). | 바오파프 사원 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[16]` | Chùa Thiền Lâm (Chùa Gò Kén) | Thiền Lâm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Thiền Lâm) với chữ Hán (寺) và thiếu phần '(Chùa Gò Kén)'. | 禅林寺（鹅茧寺） |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[17]` | Chùa Bảo Pháp | Bảo Pháp寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bảo Pháp) với chữ Hán (寺). | 保法寺 |
| `ja` | 🔵 LOW | `description` | Núi Bà Đen (ngầm định trong mô tả) | バデ山へ巡礼する仏教徒 | `wrong_place_name` | Lỗi chính tả phiên âm tên núi Bà Đen thành 'バデ山' (thiếu âm 'ン'). | バデン山へ巡礼する仏教徒 |
| `ko` | 🔵 LOW | `description` | Núi Bà Đen (ngầm định trong mô tả) | 바데산으로 순례를 떠나는 | `wrong_place_name` | Lỗi chính tả phiên âm tên núi Bà Đen thành '바데산' (thiếu âm 'ㄴ'). | 바덴산으로 순례를 떠나는 |
