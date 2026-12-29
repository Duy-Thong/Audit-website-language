# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh`

- **Route:** `/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title` | Chả mực Hạ Long – tiếng chày giã nên hương vị vùng biển Quảng Ninh - Quảng Ninh \| Deep Culture | 하롱 찹쌀오징어 떡 – 절구 소리가 빚어낸 꽝닌 바다의 맛 - 꽝닌 \| Deep Culture | `wrong_cultural_term` | Dịch 'Chả mực' thành '찹쌀오징어 떡' (bánh nếp mực) là sai bản chất món ăn. **→ Gợi ý:** 하롱 오징어 어묵(짜믁) – 절구 소리가 빚어낸 꽝닌 바다의 맛 - 꽝닌 \| Deep Culture |
| `zh` | 🟡 MEDIUM | `headings` | Mảng headings có 6 phần tử | Mảng headings có 5 phần tử (thiếu headings[1]) | `array_index_shift` | Lệch độ dài mảng headings (5 vs 6) làm lệch index từ headings[1] trở đi. **→ Gợi ý:** Đồng bộ số lượng phần tử mảng headings với bản vi. |
