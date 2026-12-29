# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet`

- **Route:** `/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[10]` | người sử dụng đàn đáy để đệm cho giọng hát | 껩 단으로, 단 바우를 사용해 노래에 반주한다 | `cultural_term_error` | Nhầm nhạc cụ: dịch 'đàn đáy' thành '단 바우' (đàn bầu). **→ Gợi ý:** 껩 단으로, 단 다이(đàn đáy)를 사용해 노래에 반주한다 |
| `ko` | 🟠 HIGH | `blocks[11]` | thể hiện sự tán thưởng đối với người diễn | 연주자에 대한赞赏을 표현하는 역할을 맡는다 | `unnatural_phrasing` | Lẫn chữ Hán giản thể '赞赏' vào văn bản tiếng Hàn. **→ Gợi ý:** 연주자에 대한 찬사를 표현하는 역할을 맡는다 |
| `fr` | 🟡 MEDIUM | `blocks[10]` | tạo nên đặc trưng âm nhạc của ca trù.để đệ | confère au ca trù sa caractéristique musicale.để đệ | `unnatural_phrasing` | Sót mảnh ký tự lỗi 'để đệ' từ bản gốc. **→ Gợi ý:** confère au ca trù sa caractéristique musicale. |
