# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/nha-tho-lon-ha-noi`

- **Route:** `/van-hoa/ha-noi/nha-tho-lon-ha-noi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/nha-tho-lon-ha-noi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__nha-tho-lon-ha-noi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/nha-tho-lon-ha-noi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/nha-tho-lon-ha-noi | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/nha-tho-lon-ha-noi | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/nha-tho-lon-ha-noi | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/nha-tho-lon-ha-noi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/nha-tho-lon-ha-noi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/nha-tho-lon-ha-noi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[10], blocks[16]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường). | Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `fr` | 🟡 MEDIUM | `headings[10], blocks[16]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường). | Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🟡 MEDIUM | `blocks[12]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[10], blocks[16]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường). | バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ja` | 🟡 MEDIUM | `headings[4], blocks[10]` | Chùa Quán Sứ | Quán Sứ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với Kanji (寺). | クアンスー寺 |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[11]` | Đền Bạch Mã | Bạch Mã祠 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bạch Mã) với Kanji (祠). | 白馬殿 |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[10]` | Chùa Quán Sứ | Quán Sứ 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với Hangul (사찰). | 꽌스 사원 |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[11]` | Đền Bạch Mã | Bạch Mã 사당 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bạch Mã) với Hangul (사당). | 백마사 |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[10]` | Chùa Quán Sứ | Quán Sứ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hán (寺). | 馆使寺 |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[11]` | Đền Bạch Mã | Bạch Mã庙 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bạch Mã) với chữ Hán (庙). | 白马祠 |
| `ko` | 🔵 LOW | `title` | Nhà thờ Lớn Hà Nội - Hà Nội \| Deep Culture | 하노이 대성당 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
