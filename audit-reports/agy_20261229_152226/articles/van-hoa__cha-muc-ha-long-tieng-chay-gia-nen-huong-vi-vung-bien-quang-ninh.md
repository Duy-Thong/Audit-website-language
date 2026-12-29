# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh`

- **Route:** `/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 25/24, headings 6/6 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 25/24, headings 6/6 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 25/24, headings 6/6 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 25/24, headings 6/6 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 25/24, headings 6/6 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 25/24, headings 6/6 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `title` | Chả mực Hạ Long – tiếng chày giã nên hương vị vùng biển Quảng Ninh - Quảng Ninh \| Deep Culture | 하롱 찹쌀오징어 떡 – 절구 소리가 빚어낸 꽝닌 바다의 맛 - 꽝닌 \| Deep Culture | `wrong_cultural_term` | Dịch 'Chả mực' thành '찹쌀오징어 떡' (bánh nếp mực) là sai bản chất món ăn. | 하롱 오징어 어묵(짜믁) – 절구 소리가 빚어낸 꽝닌 바다의 맛 - 꽝닌 \| Deep Culture |
| `ko` | 🟡 MEDIUM | `blocks[9]` | Nhiều tư liệu cho rằng nghề làm chả mực xuất hiện từ khoảng năm 1946, gắn với cụ Tài Lễ — một đầu bếp ở Hòn Gai thời Phá | 여러 자료에 따르면 차무억 제조는 1946년경 프랑스 식민지 시기 혼가이의 요리사였던 따이레(Tài Lễ) 노인과 함께 시작된 것으로 전해진다. 가업을 이은 그의 가문의 작업장은 지금도 그 업에 관한 기억을 간직하고 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lễ, 면(phường)과) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[8]` | Quảng Ninh có vùng biển rộng với nhiều đảo, tạo điều kiện thuận lợi cho nghề khai thác hải sản phát triển. Trong số các | 许多资料认为，制作墨鱼饼的行业约出现于1946年，与法属时期鸿基的一位厨师Tài Lễ老先生有关。其家族传承的作坊至今仍保留着关于这一行业的记忆。随着时间推移，制作技艺传播到许多家庭和店铺。1993年鸿基市镇成为下龙市后，这道美食更加商业化 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lễ老先生有关。其家族传承的作坊至今仍保留着关于这一行业的记忆。随着时间推移，制作技艺传播到许多家庭和店铺。1993年鸿基市镇成为下龙市后，这道美食更加商业化，并与旅游业紧密结合进行推广。经过两级政府调整后，如今的地址按坊和省份记录，典型如广宁省鸿基坊、白斋坊。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings` | Mảng headings có 6 phần tử | Mảng headings có 5 phần tử (thiếu headings[1]) | `array_index_shift` | Lệch độ dài mảng headings (5 vs 6) làm lệch index từ headings[1] trở đi. | Đồng bộ số lượng phần tử mảng headings với bản vi. |
