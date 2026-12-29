# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/bao-tang-an-giang`

- **Route:** `/van-hoa/an-giang/bao-tang-an-giang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/bao-tang-an-giang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__bao-tang-an-giang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/bao-tang-an-giang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/bao-tang-an-giang | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/bao-tang-an-giang | 🟠 HIGH | 6 | 1 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/bao-tang-an-giang | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/bao-tang-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/bao-tang-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/bao-tang-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[8]` | đáp ứng tốt nhu cầu nghiên cứu và học tập trực quan. | 연구와 시각적 학습的수요를 잘 충족시킵니다. | `unnatural_phrasing` | Lẫn ký tự chữ Hán '的' vào giữa câu tiếng Hàn. | 연구와 시각적 학습의 수요를 잘 충족시킵니다. |
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức Pagoda' \| Chuẩn H1='Van Duc Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vạn, Đức寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức寺' \| Chuẩn H1='ヴァン・ドゥック寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Tịnh Xá Ngọc Giang | Tịnh Xá Ngọc Giang | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | giá trị lịch sử và nghệ thuật chế tác độc bản của quốc gia cổ Phù Nam. | 이들은 푸남 고국의 독창적인 역사적, 예술적 가치를 지닌 원형 유물입니다. | `mistranslated` | '푸남 고국' mang nghĩa 'quê hương Phù Nam' thay vì 'quốc gia cổ đại Phù Nam'. | 고대 국가 푸남의 |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vạn, Đức) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức 사찰' \| Chuẩn H1='반득사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Tịnh Xá Ngọc Giang | Tịnh Xá Ngọc Giang | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Điểm nhấn đặc sắc nhất thu hút giới nghiên cứu và du khách tại Bảo tàng An Giang chính là hệ thống Bảo vật Quốc gia thuộ | 安江博物馆最吸引研究者和游客的亮点，是属奥克埃奥文化（公元2至7世纪）的国家宝物体系。这些是原始文物，具有扶南古国独特的历史和艺术制作价值。典型的有用整块砂岩雕刻的Giồng Xoài梵天雕像，展现了精湛的雕刻技艺；用宝石制成的Linh S | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (安江博物馆最吸引研究者和游客的亮点，是属奥克埃奥文化（公元2至7世纪）的国家宝物体系。这些是原始文物，具有扶南古国独特的历史和艺术制作价值。典型的有用整块砂岩雕刻的Giồng, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vạn, Đức寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức寺' \| Chuẩn H1='万德寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Tịnh Xá Ngọc Giang | Tịnh Xá Ngọc Giang | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Bảo tàng An Giang - An Giang \| Deep Culture | アンザン博物館 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bảo tàng An Giang - An Giang \| Deep Culture | 안장 박물관 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
