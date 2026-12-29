# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/ban-che-can`

- **Route:** `/van-hoa/dien-bien/ban-che-can`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/ban-che-can
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__ban-che-can.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ban-che-can | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/ban-che-can | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/ban-che-can | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/ban-che-can | 🟠 HIGH | 5 | 2 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ban-che-can | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/ban-che-can | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/ban-che-can | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `description` | Bản Che Căn nằm tại xã Mường Phăng, tỉnh Điện Biên... Đây là nơi sinh sống lâu đời của đồng bào dân tộc... | ここは白タイ族の古くからの居住地であり、伝統文化の価値がかなり原型を保ったまま残されています... | `factual_error_ethnic_group` | Dịch sai dân tộc thành '白タイ族' (Thái Trắng), trong khi toàn bài nói về người Thái Đen. | Sửa '白タイ族' thành '黒タイ族'. |
| `ko` | 🟠 HIGH | `description` | Bản Che Căn nằm tại xã Mường Phăng, tỉnh Điện Biên... Đây là nơi sinh sống lâu đời của đồng bào dân tộc... | 이곳은 타이짱(흰 타이) 민족이 오랫동안 거주해 온 곳으로, 전통 문화 가치를 상당 부분 원형 그대로 보존하고... | `factual_error_ethnic_group` | Dịch sai dân tộc thành '타이짱(흰 타이)' (Thái Trắng), trong khi toàn bài nói về người Thái Đen. | Sửa '타이짱(흰 타이)' thành '타이덴(검은 타이)'. |
| `zh` | 🟠 HIGH | `blocks[7]` | Các ngôi nhà sàn tại bản Che Căn mang đậm kiến trúc người Thái Đen với phần mái lợp khau cút đặc trưng | 班车根村的干栏式房屋带有浓厚的黑泰人建筑风格，拥有独特的“考古”草屋顶 | `mistranslation_cultural_term` | 'khau cút' (biểu tượng trang trí nóc mái nhà Thái Đen) bị dịch sai nghĩa hoàn toàn thành '“考古”草屋顶' (mái cỏ 'khảo cổ'). | Sửa thành '独特的“考库”（khau cút）屋顶装饰'. |
| `zh` | 🟠 HIGH | `description` | Bản Che Căn nằm tại xã Mường Phăng, tỉnh Điện Biên... Đây là nơi sinh sống lâu đời của đồng bào dân tộc... | 这里是白泰族同胞世代居住之地，至今仍较为完整地保留着传统文化价值…… | `factual_error_ethnic_group` | Dịch sai dân tộc thành '白泰族' (Thái Trắng), trong khi toàn bài nói về người Thái Đen. | Sửa '白泰族' thành '黑泰族'. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Sở chỉ huy Chiến dịch Điện Biên Phủ | Sở chỉ huy Chiến dịch Điện Biên Phủ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sở, chỉ, Chiến, Điện, Phủ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Tượng đài Kéo Pháo | Tượng đài Kéo Pháo | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tượng, đài) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Trận địa Pháo 105mm | Trận địa Pháo 105mm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trận, địa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Sở chỉ huy Chiến dịch Điện Biên Phủ | Sở chỉ huy Chiến dịch Điện Biên Phủ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sở, chỉ, Chiến, Điện, Phủ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Tượng đài Kéo Pháo | Tượng đài Kéo Pháo | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tượng, đài) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Trận địa Pháo 105mm | Trận địa Pháo 105mm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trận, địa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Sở chỉ huy Chiến dịch Điện Biên Phủ | Sở chỉ huy Chiến dịch Điện Biên Phủ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sở, chỉ, Chiến, Điện, Phủ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Tượng đài Kéo Pháo | Tượng đài Kéo Pháo | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (đài) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Trận địa Pháo 105mm | Trận địa Pháo 105mm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trận, địa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Bản Che Căn - Điện Biên \| Deep Culture | バン・チェ・カン - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bản Che Căn - Điện Biên \| Deep Culture | 반 체 껀 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
