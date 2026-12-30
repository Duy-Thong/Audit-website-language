# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/chua-khanh`

- **Route:** `/van-hoa/phu-tho/chua-khanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/chua-khanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__chua-khanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/chua-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/chua-khanh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/chua-khanh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/chua-khanh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/chua-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/chua-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/chua-khanh | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[4..6] / blocks[15..17]` | Hang Xóm Trại / Đền Thượng Bồng Lai / Động Tiên Phi | Xóm Trại洞窟 / Thượng Bồng Lai祠 / Tiên Phi洞窟 | `mixed_script` | Trộn tên tiếng Việt có dấu với chữ Hán (洞窟, 祠) trong mục địa điểm gần đây. | Chuyển tên riêng sang Katakana nhất quán (ví dụ: ソムチャイ洞窟, トゥオンボンライ祠, ティエンフィー洞窟). |
| `ko` | 🟡 MEDIUM | `blocks[5]` | tại đây còn ghi nhận một cây đại cổ | 이곳에는 ... 고대 대수(大樹) 한 그루와 ... 남아 있는 것으로 기록되었다. | `mistranslation` | Dịch nhầm 'cây đại' (cây hoa đại/sứ) thành '대수(大樹)' (cây to/đại thụ). | Sửa thành '오래된 플루메리아(꽃대나무) 한 그루'. |
| `ko` | 🟡 MEDIUM | `headings[4..6] / blocks[15..17]` | Hang Xóm Trại / Đền Thượng Bồng Lai / Động Tiên Phi | Xóm Trại 동굴 / Thượng Bồng Lai 사당 / Tiên Phi 동굴 | `mixed_script` | Trộn tên tiếng Việt có dấu với Hangul trong mục địa điểm gần đây. | Phiên âm sang Hangul nhất quán (솜짜이 동굴, 트엉봉라이 사당, 띠엔피 동굴). |
| `zh` | 🟡 MEDIUM | `headings[4..6] / blocks[15..17]` | Hang Xóm Trại / Đền Thượng Bồng Lai / Động Tiên Phi | Xóm Trại洞 / Thượng Bồng Lai庙 / Tiên Phi洞 | `mixed_script` | Trộn tên tiếng Việt có dấu với chữ Hán (洞, 庙) trong mục địa điểm gần đây. | Dịch hoàn toàn sang chữ Hán (ví dụ: 村寨洞 / 上蓬莱庙 / 仙妃洞). |
| `es` | 🔵 LOW | `blocks[5]` | tại đây còn ghi nhận một cây đại cổ | se registró allí un árbol đại antiguo | `untranslated_word` | Sót từ tiếng Việt có dấu 'đại' giữa câu tiếng Tây Ban Nha. | Dịch sang 'árbol frangipani antiguo' (hoặc 'plumeria'). |
| `ja` | 🔵 LOW | `blocks[10]` | Sự giao thoa giữa không gian tâm linh, dấu ấn cách mạng và cảnh quan vùng Mường | 精神的空间、革命の刻印、ムオン地方の景観の交差は | `mixed_script` | Dùng chữ Hán giản thể '间' (Trung Quốc) lẫn trong văn bản tiếng Nhật thay vì '間'. | Sửa '精神的空间' thành '精神的空間'. |
| `zh` | 🔵 LOW | `blocks[5]` | tại đây còn ghi nhận một cây đại cổ | 这里还记录有一棵古树 | `omission` | Dịch thiếu tên loài cây 'cây đại' (cây hoa đại/鸡蛋花), chỉ dịch chung thành '古树' (cây cổ thụ). | Sửa thành '一棵古鸡蛋花树' (hoặc '一棵古缅栀树'). |
