# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/dinh-tay-dang`

- **Route:** `/van-hoa/ha-noi/dinh-tay-dang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/dinh-tay-dang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__dinh-tay-dang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/dinh-tay-dang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/dinh-tay-dang | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/dinh-tay-dang | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/dinh-tay-dang | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/dinh-tay-dang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/dinh-tay-dang | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/dinh-tay-dang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5]` | kiểu nội công ngoại quốc | 内功外国的な様式 | `mistranslation` | Dịch sai nghĩa thuật ngữ kiến trúc 'nội công ngoại quốc' (内工外國) thành '内功外国的' (nội công + ngoại quốc). **→ Gợi ý:** 「内工外國」様式 |
| `de` | 🟡 MEDIUM | `description, blocks[4], blocks[6], blocks[7], blocks[8]` | Đình Tây Đằng | Die Tây Đằng-Gemeinschaftshaus | `grammar` | Sai giống ngữ pháp: 'Gemeinschaftshaus' là giống trung, phải dùng 'Das' / 'des', không dùng 'Die' / 'der'. **→ Gợi ý:** Das Tây Đằng-Gemeinschaftshaus |
| `en` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm Village | `leftover_vietnamese` | Sót từ tiếng Việt 'cổ' chưa dịch sang tiếng Anh. **→ Gợi ý:** Duong Lam Ancient Village |
| `fr` | 🟡 MEDIUM | `description, blocks[4], blocks[6], blocks[7], blocks[8]` | Đình Tây Đằng | Le Maison communale Tây Đằng | `grammar` | Sai giống ngữ pháp: 'Maison' là giống cái, phải dùng 'La' / 'de la', không dùng 'Le' / 'du'. **→ Gợi ý:** La Maison communale Tây Đằng |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm村 | `leftover_vietnamese` | Sót từ tiếng Việt 'cổ' chưa dịch sang tiếng Nhật. **→ Gợi ý:** ドゥオンラム古村 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | kiểu nội công ngoại quốc | 내궁외국 양식 | `mistranslation` | Dịch sai 'nội công' (内工) thành '내궁' (nội cung). **→ Gợi ý:** 내공외국(内工外國) 양식 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | bản sắc văn hóa xứ Đoài | 서오아이 지역의 문화 정체성 | `wrong_name` | Phiên âm sai địa danh 'xứ Đoài' thành '서오아이'. **→ Gợi ý:** 도아이(Xứ Đoài) 지역의 문화 정체성 |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm 마을 | `leftover_vietnamese` | Sót từ tiếng Việt 'cổ' chưa dịch sang tiếng Hàn. **→ Gợi ý:** 드엉람 고대 마을 |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[14]` | Đền Ngự Dội | 응오이 사원 | `wrong_name` | Sai tên địa danh 'Ngự Dội' bị phiên âm nhầm thành '응오이' (Ngôi). **→ Gợi ý:** 응으조이 사당 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | bản sắc văn hóa xứ Đoài | 守护西部地区的文化特色 | `wrong_name` | Dịch địa danh riêng 'xứ Đoài' thành danh từ chung '西部地区' (khu vực phía tây), làm mất tên vùng văn hóa. **→ Gợi ý:** 守护兑地（Xứ Đoài）的文化特色 |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm村 | `leftover_vietnamese` | Sót từ tiếng Việt 'cổ' chưa dịch sang tiếng Trung. **→ Gợi ý:** 唐林古村 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[17]` | Đình Thổ Tang | 土江亭 | `wrong_name` | Sai tên địa danh: 'Thổ Tang' bị dịch nhầm 'Tang' thành '江' (Giang). **→ Gợi ý:** 土唐亭 |
| `de` | 🔵 LOW | `blocks[8]` | Di tích quốc gia đặc biệt | nationales Sondendenkmal | `typo` | Lỗi chính tả tiếng Đức: viết nhầm 'Sonderdenkmal' thành 'Sondendenkmal'. **→ Gợi ý:** nationales Sonderdenkmal |
| `ko` | 🔵 LOW | `blocks[8]` | xếp hạng Di tích quốc gia đặc biệt | 국가 특별 유적로 지정되었습니다 | `grammar` | Sai tiểu từ tiếng Hàn: danh từ '유적' có patchim ㄱ phải đi với '으로', không phải '로'. **→ Gợi ý:** 국가 특별 유적으로 지정되었습니다 |
