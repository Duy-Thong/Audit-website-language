# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/cho-da-lat`

- **Route:** `/van-hoa/lam-dong/cho-da-lat`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/cho-da-lat
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__cho-da-lat.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/cho-da-lat | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/cho-da-lat | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/cho-da-lat | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/cho-da-lat | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/cho-da-lat | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/cho-da-lat | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/cho-da-lat | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[10]` | điểm dừng chân quen thuộc | 익숙한 들러리로 남아 있습니다 | `mistranslation` | 'điểm dừng chân' (điểm dừng chân/tham quan) bị dịch nhầm thành '들러리' (phù dâu/kẻ làm nền). | 익숙한 방문지로 남아 있습니다 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[17]` | Điểm tham quan Hồng treo gió Gia Thịnh Farm | ザ・ウィンドドライ・パーシモン・ザイン・ファーム観光スポット | `mistranslation` | Tên riêng 'Gia Thịnh' bị biến dạng thành 'ザイン', cụm 'Hồng treo gió' dịch bằng katakana tiếng Anh thiếu tự nhiên. | ザティン農園の吊るし柿観光スポット |
| `ko` | 🟡 MEDIUM | `blocks[5]` | khu họp chợ ở ấp Ánh Sáng | 안선 ấp Ánh Sáng의 시장 | `untranslated_word_mixed` | Sót nguyên cụm tiếng Việt 'ấp Ánh Sáng' trong câu tiếng Hàn và lặp/sai phiên âm '안선'. | 아인상(Ánh Sáng) 마을의 시장 |
| `ko` | 🔵 LOW | `headings[8], blocks[16]` | Dinh III Bảo Đại | 바오다이 별장 3세 | `mistranslation` | '3세' dùng cho đời vua (đệ tam), gắn sau '별장' (biệt thự) gây sai nghĩa thành 'biệt thự đời thứ 3'. | 바오다이 제3별장 |
