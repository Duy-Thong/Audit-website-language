# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren`

- **Route:** `/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__cao-bang__lang-lam-giay-ban-dia-tren.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren | 🟠 HIGH | 4 | 1 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title` | Làng Làm Giấy Bản Dìa Trên - Cao Bằng \| Deep Culture | 라오까이 디아트렌 전통 종이 마을 - 까오방 \| Deep Culture | `wrong_place_name` | Thêm nhầm địa danh '라오까이' (Lào Cai) dù làng nghề ở Cao Bằng. | 디아트렌 전통 한지 마을 - 까오방 \| Deep Culture |
| `zh` | 🟠 HIGH | `title` | Làng Làm Giấy Bản Dìa Trên - Cao Bằng \| Deep Culture | Trên Dìa 手工造纸村 - 高平 \| Deep Culture | `mixed_script` | Đảo ngược tên làng thành 'Trên Dìa' và trộn chữ Latin có dấu với chữ Hán. | 上夷手工造纸村 - 高平 \| Deep Culture |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Làng hương Phia Thắp | hương Phia Thắp村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (hương, Thắp村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Làng nghề làm ngói đất nung Lũng Rì | làm ngói đất nung Lũng Rì伝統工芸村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (đất, Lũng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `title` | Làng Làm Giấy Bản Dìa Trên - Cao Bằng \| Deep Culture | ラム・ザイ・バン・ディア・チャン紙製造村 - カオバン省 \| Deep Culture | `mistranslation` | Phiên âm cả cụm 'Làm Giấy Bản' thành katakana rồi lặp lại '紙製造村'. | ディアチェン伝統手漉き紙の村 - カオバン省 \| Deep Culture |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Làng hương Phia Thắp | hương Phia Thắp 마을 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (hương, Thắp) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Làng nghề làm ngói đất nung Lũng Rì | làm ngói đất nung Lũng Rì 공예 마을 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (đất, Lũng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Làng hương Phia Thắp | hương Phia Thắp村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (hương, Thắp村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Làng nghề làm ngói đất nung Lũng Rì | làm ngói đất nung Lũng Rì工艺村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (đất, Lũng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[6]` | Nguyên liệu chính để làm giấy là vỏ cây được người dân địa phương gọi là mạy sla. Từ nguồn nguyên liệu tự nhiên này, ngư | 造纸的主要原料是当地居民称为 mạy sla 的树皮。从这种天然原料出发，工匠必须经过多个工序，如处理树皮、浸泡、煮制、研磨或捣碎成浆、将纸浆与天然粘合剂混合、抄纸和晾干。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (mạy) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Làng Làm Giấy Bản Dìa Trên - Cao Bằng \| Deep Culture | ラム・ザイ・バン・ディア・チャン紙製造村 - カオバン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Làng Làm Giấy Bản Dìa Trên - Cao Bằng \| Deep Culture | 라오까이 디아트렌 전통 종이 마을 - 까오방 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
