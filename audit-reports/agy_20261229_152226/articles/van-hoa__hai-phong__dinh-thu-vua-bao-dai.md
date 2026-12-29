# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/dinh-thu-vua-bao-dai`

- **Route:** `/van-hoa/hai-phong/dinh-thu-vua-bao-dai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/dinh-thu-vua-bao-dai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__dinh-thu-vua-bao-dai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/dinh-thu-vua-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | thuộc phường Đồ Sơn, thành phố Hải Phòng | 하이퐁시 도선坊에 속한 붕 언덕 정상에 자리잡고 있습니다. | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn '도선坊에'. | 하이퐁시 도선동에 속한 붕 언덕 정상에 자리잡고 있습니다. |
| `en` | 🟡 MEDIUM | `blocks[20]` | Tháp Tường Long | Tường Long Tower | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Tháp Tường Long' \| Thực tế='Tường Long Tower' \| Chuẩn H1='Tuong Long Tower' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Hang | ハン寺（洞窟寺院） | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='ハン寺（洞窟寺院）' \| Chuẩn H1='ハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Đền Bà Đế | バーデー祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Bà Đế' \| Thực tế='バーデー祠' \| Chuẩn H1='バー・デー廟' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[9]` | Tháp Tường Long | Tường Long塔 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '塔'. | トゥオンロン塔 |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Hang | 항 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='항 사찰' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Đền Bà Đế | 바데 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Bà Đế' \| Thực tế='바데 사당' \| Chuẩn H1='바데 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[9]` | Tháp Tường Long | Tường Long 탑 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul '탑'. | 뚜옹롱탑 |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Hang | 洞寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='洞寺' \| Chuẩn H1='杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Đền Bà Đế | 婆帝祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Bà Đế' \| Thực tế='婆帝祠' \| Chuẩn H1='婆帝庙' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | tọa lạc trên đỉnh đồi Vung, thuộc phường Đồ Sơn | 坐落于海防市涂山坊Vung坡顶。 | `mixed_script` | Để sót chữ Latin 'Vung' ghép với chữ Hán '坡' (sườn dốc) thay vì dịch/phiên âm đồi Vung. | 坐落于海防市涂山坊翁山顶。 |
| `zh` | 🟡 MEDIUM | `headings[9]` | Tháp Tường Long | Tường Long塔 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '塔'. | 祥龙塔 |
| `ko` | 🔵 LOW | `title` | Dinh Thự Vua Bảo Đại - Hải Phòng \| Deep Culture | 바오다이 황제 별장 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
