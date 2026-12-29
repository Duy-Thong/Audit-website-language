# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/chua-linh-son`

- **Route:** `/van-hoa/dien-bien/chua-linh-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/chua-linh-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__chua-linh-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/chua-linh-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/chua-linh-son | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/chua-linh-son | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/chua-linh-son | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/chua-linh-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/chua-linh-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/chua-linh-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | cách trung tâm thành phố Điện Biên Phủ khoảng 8–10 km. | 디엔비엔푸 시 중심에서 약 810km 떨어져 있습니다. | `number_error` | Mất dấu gạch nối '8–10 km' bị ghép thành '810km', sai lệch khoảng cách địa lý. | 디엔비엔푸 시 중심에서 약 8~10km 떨어져 있습니다. |
| `en` | 🟡 MEDIUM | `headings[8], blocks[14]` | Bảo tàng Chiến thắng | Chiến thắng Museum | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với 'Museum' trong mục Địa điểm gần đây. | Victory Museum |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hầm, chỉ, Tập, đoàn, cứ, Điện, Phủ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Đồi A1 | Đồi A1 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[14]` | Bảo tàng Chiến thắng | Chiến thắng博物館 | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với '博物館' trong mục Địa điểm gần đây. | 戦勝博物館 |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hầm, chỉ, Tập, đoàn, cứ, Điện, Phủ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Đồi A1 | Đồi A1 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[14]` | Bảo tàng Chiến thắng | Chiến thắng 박물관 | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với '박물관' trong mục Địa điểm gần đây. | 전승 박물관 |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hầm, chỉ, Tập, đoàn, cứ, Điện, Phủ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Đồi A1 | Đồi A1 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[14]` | Bảo tàng Chiến thắng | Chiến thắng博物馆 | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với '博物馆' trong mục Địa điểm gần đây. | 胜利博物馆 |
| `ja` | 🔵 LOW | `title` | Chùa Linh Sơn - Điện Biên \| Deep Culture | リンソン寺 - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Linh Sơn - Điện Biên \| Deep Culture | 린선 사원 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
