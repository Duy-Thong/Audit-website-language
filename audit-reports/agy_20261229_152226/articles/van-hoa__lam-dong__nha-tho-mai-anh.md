# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/nha-tho-mai-anh`

- **Route:** `/van-hoa/lam-dong/nha-tho-mai-anh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/nha-tho-mai-anh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__nha-tho-mai-anh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/nha-tho-mai-anh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/nha-tho-mai-anh | 🔵 LOW | 2 | 0 | 0 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/nha-tho-mai-anh | 🟠 HIGH | 5 | 2 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/nha-tho-mai-anh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/nha-tho-mai-anh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/nha-tho-mai-anh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/nha-tho-mai-anh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | sự hỗ trợ của gia đình Toàn quyền Đông Dương Jean Decoux. | 신자 공동체의 기여와 동양 총독 장 드쿠 부부의 지원이 있었습니다. | `mistranslation` | Dịch nhầm 'Đông Dương' (Indochina / 인도차이나) thành '동양' (Đông Á / Phương Đông), và 'gia đình' thành '부부' (vợ chồng). | Sửa '동양 총독 장 드쿠 부부' thành '인도차이나 총독 장 드쿠 가족'. |
| `ko` | 🟠 HIGH | `blocks[9]` | phu nhân Toàn quyền Jean Decoux | 동양 총독 장 드쿠의 부인으로 | `mistranslation` | Dịch nhầm 'Đông Dương' thành '동양' (Phương Đông) trong '동양 총독' (đúng ra là 인도차이나 총독). | Sửa '동양 총독' thành '인도차이나 총독' hoặc '총독'. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Dinh III Bảo Đại | 바오다이 별장 3세 | `mistranslation` | '3세' nghĩa là 'đời thứ 3' (dùng cho vua chúa), sai khi dịch 'Dinh III'. | Sửa thành '바오다이 3호 별장' hoặc '바오다이 제3별장'. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Tọa lạc trên đồi Mai Anh, tại số 01 đường Ngô Quyền | 마이안 언덕, 응오꾸옌街 01번지에 자리한 | `mixed_script` | Lẫn chữ Hán '街' (phố/đường) vào giữa câu tiếng Hàn. | Sửa '응오꾸옌街' thành '응오꾸옌 거리'. |
| `ko` | 🟡 MEDIUM | `headings[10]` | Dinh III Bảo Đại | 바오다이 별장 3세 | `mistranslation` | '3세' nghĩa là 'đời thứ 3' (dùng cho vua chúa), không dùng cho số thứ tự công trình 'Dinh III'. | Sửa thành '바오다이 3호 별장' hoặc '바오다이 제3별장'. |
| `zh` | 🟡 MEDIUM | `blocks[6]` | gợi liên tưởng đến mái nhà rông của đồng bào dân tộc bản địa | 高耸的陡峭屋顶系统令人联想到当地民族的 communal house 屋顶 | `mixed_script` | Để sót cụm tiếng Anh 'communal house' giữa câu tiếng Trung. | Dịch 'communal house' thành '公社' hoặc '传统长屋（Nhà Rông）'. |
| `zh` | 🟡 MEDIUM | `description` | mái dốc gợi dáng nhà rông Tây Nguyên. | 令人联想到西原地区 communal house 的陡峭屋顶而闻名。 | `mixed_script` | Để sót cụm tiếng Anh 'communal house' giữa câu tiếng Trung. | Dịch 'communal house' thành '公社' hoặc '传统高脚长屋（Nhà Rông）'. |
| `ja` | 🔵 LOW | `blocks[18]` | Điểm tham quan Hồng treo gió Gia Thịnh Farm | ザ・ウィンドドライ・パーシモン・ザイン・ファーム観光スポット | `wrong_name` | Phiên âm sai tên riêng 'Gia Thịnh' thành 'ザイン' (Zain). | Sửa thành 'ザーティン農園（干し柿）観光スポット'. |
| `ja` | 🔵 LOW | `headings[9]` | Điểm tham quan Hồng treo gió Gia Thịnh Farm | ザ・ウィンドドライ・パーシモン・ザイン・ファーム観光スポット | `wrong_name` | Phiên âm sai tên riêng 'Gia Thịnh' thành 'ザイン' (Zain) và dùng katakana tiếng Anh cho 'Hồng treo gió'. | Sửa thành 'ザーティン農園（干し柿）観光スポット'. |
