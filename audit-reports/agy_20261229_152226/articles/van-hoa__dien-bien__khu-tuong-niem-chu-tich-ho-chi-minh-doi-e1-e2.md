# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2`

- **Route:** `/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2 | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2 | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2 | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2 | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2 | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2 | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2 | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[14], blocks[21]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `leftover_vietnamese` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Đức. | Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `fr` | 🟡 MEDIUM | `headings[14], blocks[21]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `leftover_vietnamese` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Pháp. | Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🟡 MEDIUM | `headings[14], blocks[21]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `leftover_vietnamese` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) đứng trước 'バーディン広場'. | バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Nhà tưởng niệm được thiết kế theo kiến trúc truyền thống Việt Nam, có diện tích khoảng 160m², mặt bằng hình chữ “nhất”, | 추모관은 베트남 전통 건축 양식으로 설계되었으며, 면적은 약 160m²이고 평면은 '일(一)'자 형태로 5칸, 2층 지붕 구조이며 철근 콘크리트 구조와 전통 목재 세부 장식이 결합되어 있다. 경내에는 석조 삼문, 좌 | `hanzi_in_ko` | Lẫn chữ Hán (一) trong văn bản tiếng Hàn. | Chuyển chữ Hán (一) sang Hangul tương ứng. |
| `ja` | 🔵 LOW | `title` | Khu Tưởng niệm Chủ tịch Hồ Chí Minh Đồi E1, E2 - Điện Biên \| Deep Culture | ホー・チ・ミン主席記念館（E1、E2の丘） - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Khu Tưởng niệm Chủ tịch Hồ Chí Minh Đồi E1, E2 - Điện Biên \| Deep Culture | E1, E2 언덕 호찌민 주석 추모 구역 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
