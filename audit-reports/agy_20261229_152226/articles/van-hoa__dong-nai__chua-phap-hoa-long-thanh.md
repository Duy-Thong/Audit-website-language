# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-phap-hoa-long-thanh`

- **Route:** `/van-hoa/dong-nai/chua-phap-hoa-long-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-phap-hoa-long-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-phap-hoa-long-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[11]` | ...với các không gian chính gồm tiền điện, chánh điện và hậu Tổ. | ...avec les espaces principaux comprenant le tiền điện, le chánh điện et le hậu Tổ. | `untranslated_term` | Để sót các từ tiếng Việt 'tiền điện', 'chánh điện', 'hậu Tổ' trong câu tiếng Pháp mà không dịch. | Dịch sang tiếng Pháp: 'le vestibule (tiền điện), le sanctuaire principal (chánh điện) et la salle des patriarches (hậu Tổ)'. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Kiến trúc Chùa Pháp Hoa được tổ chức theo bố cục dạng chữ Công, với các không gian chính gồm tiền điện, chánh điện và hậ | 파프호아 사의 건축은 '공(工)'자 형태의 배치로 구성되어 있으며, 주요 공간으로는 전전(前殿), 정전(正殿), 후조(後祖)가 있습니다. 건축물은 견고한 구조를 사용한 반면, 겹처마 지붕 구조는 북종 사찰 건축의 익 | `hanzi_in_ko` | Lẫn chữ Hán (前工後正殿祖) trong văn bản tiếng Hàn. | Chuyển chữ Hán (前工後正殿祖) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Pháp Hoa tọa lạc tại xã An Phước, tỉnh Đồng Nai. Ngôi chùa được biết đến qua dấu ấn hành đạo của cố Hòa thượng Thíc | 파프호아 사는 동나이성 안프억 사에 자리하고 있습니다. 이 사찰은 고(故) 틱 티엔 탕(Thích Thiện Thắng) 화상의 수행과 포교의 흔적, 그리고 주민들을 위한 남약 치료 활동으로 잘 알려져 있습니다. 파 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thiện, Thắng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Pháp Hoa Long Thành - Đồng Nai \| Deep Culture | ロンタイン・ファップホア寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Pháp Hoa Long Thành - Đồng Nai \| Deep Culture | 파프호아롱타인 사원 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
