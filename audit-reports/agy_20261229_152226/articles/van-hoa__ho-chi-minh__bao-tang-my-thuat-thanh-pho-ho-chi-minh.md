# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh`

- **Route:** `/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__bao-tang-my-thuat-thanh-pho-ho-chi-minh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[11]` | Trong số các tác phẩm tiêu biểu có “Vườn xuân Trung Nam Bắc” của họa sĩ Nguyễn Gia Trí, được công nhận là Bảo vật quốc g | 대표작 중에는 화가 응우옌 자 찌(Nguyễn Gia Trí)의 “중남북 봄 정원”이 있으며, 2013년에 국가 보물로 인정되었습니다. 상설 전시 외에도 미술관은 주제별 전시, 교육 활동, 예술 체험 프로그램을 조직 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (찌(Nguyễn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Công trình từng là dinh thự của Hui Bon Hoa, thường được người Sài Gòn gọi là Chú Hỏa, một thương nhân người Hoa có ảnh | 이 건축물은 한때 후이 본 호아(Hui Bon Hoa)의 저택이었으며, 사이공 사람들은 그를 흔히 쭈호아(Chú Hỏa)라고 불렀습니다. 그는 20세기 초 사이공에서 영향력 있는 중국인 상인이었습니다. 이 단지는 1 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa)라고) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Công trình từng là dinh thự của Hui Bon Hoa, thường được người Sài Gòn gọi là Chú Hỏa, một thương nhân người Hoa có ảnh | 该建筑曾是Hui Bon Hoa的宅邸，西贡人通常称他为“火叔”（Chú Hỏa），他是20世纪初在西贡颇具影响力的华商。建筑群建于约1920年至1950年间，包括三座功能与竣工时间各异的建筑。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa），他是20世纪初在西贡颇具影响力的华商。建筑群建于约1920年至1950年间，包括三座功能与竣工时间各异的建筑。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Bảo tàng Mỹ thuật Thành phố Hồ Chí Minh - Hồ Chí Minh \| Deep Culture | 호찌민시 미술관 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
