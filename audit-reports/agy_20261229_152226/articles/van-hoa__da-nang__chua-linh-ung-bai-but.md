# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/da-nang/chua-linh-ung-bai-but`

- **Route:** `/van-hoa/da-nang/chua-linh-ung-bai-but`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/chua-linh-ung-bai-but
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__da-nang__chua-linh-ung-bai-but.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-linh-ung-bai-but | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/da-nang/chua-linh-ung-bai-but | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/da-nang/chua-linh-ung-bai-but | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/da-nang/chua-linh-ung-bai-but | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-linh-ung-bai-but | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/da-nang/chua-linh-ung-bai-but | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/da-nang/chua-linh-ung-bai-but | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Mỹ Khê | Mỹ Khê Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Mỹ Khê' \| Thực tế='Mỹ Khê Pagoda' \| Chuẩn H1='My Khe Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Mỹ thuật Đà Nẵng | Mỹ thuật Đà Nẵng Museum | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Mỹ thuật Đà Nẵng' \| Thực tế='Mỹ thuật Đà Nẵng Museum' \| Chuẩn H1='Da Nang Museum of Fine Arts' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `description` | Chùa Linh Ứng Bãi Bụt tọa lạc trên bán đảo Sơn Trà... | Le pagode Linh Ứng Bãi Bụt est situé sur la péninsule de Sơn Trà... | `grammar` | 'pagode' trong tiếng Pháp là danh từ giống cái (la pagode), dùng 'Le pagode' / 'du pagode' là sai ngữ pháp (lặp lại ở blocks[4,5,8,9,11]). | Đổi 'Le pagode' thành 'La pagode', 'du pagode' thành 'de la pagode' và chia tính từ giống cái. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Mỹ Khê | Mỹ Khê寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mỹ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Mỹ Khê | Mỹ Khê寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Mỹ Khê' \| Thực tế='Mỹ Khê寺' \| Chuẩn H1='ミーケー寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Mỹ thuật Đà Nẵng | Mỹ thuật Đà Nẵng博物館 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mỹ, thuật, Đà, Nẵng博物館) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Mỹ thuật Đà Nẵng | Mỹ thuật Đà Nẵng博物館 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Mỹ thuật Đà Nẵng' \| Thực tế='Mỹ thuật Đà Nẵng博物館' \| Chuẩn H1='ダナン美術館' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Bát Nhã | Bát Nhã寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nhã寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Mỹ Khê | Mỹ Khê 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mỹ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Mỹ Khê | Mỹ Khê 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Mỹ Khê' \| Thực tế='Mỹ Khê 사찰' \| Chuẩn H1='미케 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Mỹ thuật Đà Nẵng | Mỹ thuật Đà Nẵng 박물관 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mỹ, thuật, Đà, Nẵng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Mỹ thuật Đà Nẵng | Mỹ thuật Đà Nẵng 박물관 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Mỹ thuật Đà Nẵng' \| Thực tế='Mỹ thuật Đà Nẵng 박물관' \| Chuẩn H1='다낭 미술관' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Bát Nhã | Bát Nhã 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nhã) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Nhiều năm sau, cố Hòa thượng Thích Thiện Nguyên – vị khai sơn Chùa Linh Ứng Bãi Bụt – có dịp đi qua khu vực này bằng đườ | 여러 해 후, 린응 바이붓 사원의 개산조인 고(故) 틱티엔응우옌 화상이 해로로 이 지역을 지나다 선짜의 경관이 가람을 세우기에 적합하다고 여겼습니다. 그 염원은 2004년 다낭시가 사원 건립을 허가하면서 실현되었습니 | `hanzi_in_ko` | Lẫn chữ Hán (故) trong văn bản tiếng Hàn. | Chuyển chữ Hán (故) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Mỹ Khê | Mỹ Khê寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mỹ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Mỹ Khê | Mỹ Khê寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Mỹ Khê' \| Thực tế='Mỹ Khê寺' \| Chuẩn H1='美溪寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Mỹ thuật Đà Nẵng | Mỹ thuật Đà Nẵng博物馆 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mỹ, thuật, Đà, Nẵng博物馆) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Mỹ thuật Đà Nẵng | Mỹ thuật Đà Nẵng博物馆 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Mỹ thuật Đà Nẵng' \| Thực tế='Mỹ thuật Đà Nẵng博物馆' \| Chuẩn H1='岘港美术博物馆' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Bát Nhã | Bát Nhã寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nhã寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Linh Ứng - Bãi Bụt - Đà Nẵng \| Deep Culture | リンウン寺 - バーイブット - ダナン \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Linh Ứng - Bãi Bụt - Đà Nẵng \| Deep Culture | 린응 사원 - 바이붓 - 다낭 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
