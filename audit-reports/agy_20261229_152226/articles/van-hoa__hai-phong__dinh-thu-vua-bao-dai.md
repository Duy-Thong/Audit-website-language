# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/dinh-thu-vua-bao-dai`

- **Route:** `/van-hoa/hai-phong/dinh-thu-vua-bao-dai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/dinh-thu-vua-bao-dai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__dinh-thu-vua-bao-dai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | thuộc phường Đồ Sơn, thành phố Hải Phòng | 하이퐁시 도선坊에 속한 붕 언덕 정상에 자리잡고 있습니다. | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn '도선坊에'. **→ Gợi ý:** 하이퐁시 도선동에 속한 붕 언덕 정상에 자리잡고 있습니다. |
| `ja` | 🟡 MEDIUM | `headings[9]` | Tháp Tường Long | Tường Long塔 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '塔'. **→ Gợi ý:** トゥオンロン塔 |
| `ko` | 🟡 MEDIUM | `headings[9]` | Tháp Tường Long | Tường Long 탑 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul '탑'. **→ Gợi ý:** 뚜옹롱탑 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | tọa lạc trên đỉnh đồi Vung, thuộc phường Đồ Sơn | 坐落于海防市涂山坊Vung坡顶。 | `mixed_script` | Để sót chữ Latin 'Vung' ghép với chữ Hán '坡' (sườn dốc) thay vì dịch/phiên âm đồi Vung. **→ Gợi ý:** 坐落于海防市涂山坊翁山顶。 |
| `zh` | 🟡 MEDIUM | `headings[9]` | Tháp Tường Long | Tường Long塔 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '塔'. **→ Gợi ý:** 祥龙塔 |
