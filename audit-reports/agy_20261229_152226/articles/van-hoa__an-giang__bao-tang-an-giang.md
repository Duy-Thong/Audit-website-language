# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/bao-tang-an-giang`

- **Route:** `/van-hoa/an-giang/bao-tang-an-giang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/bao-tang-an-giang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__bao-tang-an-giang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/bao-tang-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/bao-tang-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/bao-tang-an-giang | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/bao-tang-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/bao-tang-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/bao-tang-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/bao-tang-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[8]` | đáp ứng tốt nhu cầu nghiên cứu và học tập trực quan. | 연구와 시각적 학습的수요를 잘 충족시킵니다. | `unnatural_phrasing` | Lẫn ký tự chữ Hán '的' vào giữa câu tiếng Hàn. **→ Gợi ý:** 연구와 시각적 학습의 수요를 잘 충족시킵니다. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | giá trị lịch sử và nghệ thuật chế tác độc bản của quốc gia cổ Phù Nam. | 이들은 푸남 고국의 독창적인 역사적, 예술적 가치를 지닌 원형 유물입니다. | `mistranslated` | '푸남 고국' mang nghĩa 'quê hương Phù Nam' thay vì 'quốc gia cổ đại Phù Nam'. **→ Gợi ý:** 고대 국가 푸남의 |
