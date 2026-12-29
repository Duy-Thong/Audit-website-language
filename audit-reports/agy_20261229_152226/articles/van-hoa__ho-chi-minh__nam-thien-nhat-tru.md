# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/nam-thien-nhat-tru`

- **Route:** `/van-hoa/ho-chi-minh/nam-thien-nhat-tru`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/nam-thien-nhat-tru
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__nam-thien-nhat-tru.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/nam-thien-nhat-tru | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/nam-thien-nhat-tru | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/nam-thien-nhat-tru | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/nam-thien-nhat-tru | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/nam-thien-nhat-tru | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/nam-thien-nhat-tru | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/nam-thien-nhat-tru | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[11]` | Đây là điểm dừng chân phù hợp | 적합한 들러리입니다. | `mistranslation` | Dịch sai 'điểm dừng chân' thành '들러리' (phù dâu/kẻ làm nền) do nhầm lẫn từ vựng với '들르다' (ghé qua). **→ Gợi ý:** 적합한 방문지입니다. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Diệu Pháp | Diệu Pháp寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). **→ Gợi ý:** ジエウファップ寺 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Diệu Pháp | Diệu Pháp 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. **→ Gợi ý:** 지우팝 사찰 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Diệu Pháp | Diệu Pháp寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. **→ Gợi ý:** 妙法寺 |
| `ko` | 🔵 LOW | `blocks[5]` | phường Thủ Đức | 투득 프엉 | `untranslated_word` | Sót đơn vị hành chính 'phường' phiên âm sang Hangul ('프엉') thay vì dịch nghĩa ('동'). **→ Gợi ý:** 투득동 |
