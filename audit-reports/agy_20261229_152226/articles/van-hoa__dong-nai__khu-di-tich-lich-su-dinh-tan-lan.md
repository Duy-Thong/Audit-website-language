# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan`

- **Route:** `/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__khu-di-tich-lich-su-dinh-tan-lan.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[22]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `blocks[8]` | tôn kính ông với tên gọi Đức ông. | l'ont vénéré sous le nom de Monsieur. | `cultural_term` | Dịch danh xưng tôn kính 'Đức ông' thành 'Monsieur' (ông/ngài thông thường) làm mất sắc thái tôn kính văn hóa; các tiêu đề headings[2], headings[3] cũng dịch 'Đức ông' thành 'Monsieur'. | l'ont vénéré sous le titre de Đức ông. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Tổ đình Long Thiền | Tổ đình Long Thiền | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình, Thiền) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Hiển Lâm Sơn Tự | Hiển Lâm Sơn Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hiển, Sơn, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Văn Miếu Trấn Biên | Văn Miếu Trấn Biên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, Miếu, Trấn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Đình Tân Lân được xây dựng trên khuôn viên rộng khoảng 3.000 m², mặt tiền hướng về phía tây nam và phía trước là không g | 떤런 사당은 약 3,000m²의 넓은 부지에 지어졌으며, 정면은 남서쪽을 향하고 앞쪽은 동나이 강변 공간입니다. 전체 건물은 三자 구조로 배치되어 전정, 정전, 후궁의 세 주요 공간이 연이어 있습니다. | `hanzi_in_ko` | Lẫn chữ Hán (三) trong văn bản tiếng Hàn. | Chuyển chữ Hán (三) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Tổ đình Long Thiền | Tổ đình Long Thiền | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình, Thiền) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Hiển Lâm Sơn Tự | Hiển Lâm Sơn Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hiển, Sơn, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Văn Miếu Trấn Biên | Văn Miếu Trấn Biên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, Miếu, Trấn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Tổ đình Long Thiền | Tổ đình Long Thiền | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình, Thiền) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Hiển Lâm Sơn Tự | Hiển Lâm Sơn Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hiển, Sơn, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Văn Miếu Trấn Biên | Văn Miếu Trấn Biên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, Miếu, Trấn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `en` | 🔵 LOW | `blocks[11]` | xây dựng trên khuôn viên rộng khoảng 3.000 m² | built on a grounds of approximately 3,000 m² | `grammar` | Lỗi ngữ pháp tiếng Anh: dùng mạo từ số ít 'a' trước danh từ số nhiều 'grounds'. | built on grounds of approximately 3,000 m² |
| `ja` | 🔵 LOW | `title` | Khu di tích lịch sử Đình Tân Lân - Đồng Nai \| Deep Culture | タンラン亭歴史遺跡地区 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Khu di tích lịch sử Đình Tân Lân - Đồng Nai \| Deep Culture | 떤런 사당 역사 유적지 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
