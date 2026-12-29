# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm`

- **Route:** `/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__diem-tham-quan-hong-treo-gio-gia-thinh-farm.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `title` | Điểm tham quan Hồng treo gió Gia Thịnh Farm | ザ・ウィンドドライ・パーシモン・ザイン・ファーム観光スポット | `wrong_place_name` | Tên riêng 'Gia Thịnh Farm' bị phiên âm sai thành 'ザイン・ファーム' (Zain Farm), đồng thời lặp lại ở h1 và blocks[4,7,8,9]. | ザーティン・ファーム（Gia Thinh Farm）干し柿観光スポット |
| `ko` | 🟠 HIGH | `blocks[9]` | Gia Thịnh Farm là một điểm dừng chân để khám phá hồng treo gió. | 자 틴 농장은 풍건 감을 탐험할 수 있는 들러리입니다. | `mistranslation` | 'Điểm dừng chân' (điểm ghé thăm) bị dịch sai nghiêm trọng thành '들러리' (người làm nền/phù dâu). | 자 틴 농장은 풍건 감을 탐험할 수 있는 들를 만한 곳(방문지)입니다. |
| `en` | 🟡 MEDIUM | `headings[4]` | Làng hoa Vạn Thành | hoa Vạn Thành Village | `untranslated_word` | Lỗi cắt ghép từ: chỉ dịch 'Làng' thành 'Village' và để sót chữ 'hoa' viết thường chưa dịch. | Van Thanh Flower Village |
| `ja` | 🟡 MEDIUM | `headings[4]` | Làng hoa Vạn Thành | hoa Vạn Thành村 | `untranslated_word` | Để sót từ tiếng Việt 'hoa' viết thường chưa dịch. | ヴァンタイン花村 |
| `ko` | 🟡 MEDIUM | `headings[4]` | Làng hoa Vạn Thành | hoa Vạn Thành 마을 | `untranslated_word` | Để sót từ tiếng Việt 'hoa' viết thường chưa dịch. | 반탄 꽃 마을 |
| `ko` | 🟡 MEDIUM | `headings[7]` | Dinh III Bảo Đại | 바오다이 별장 3세 | `mistranslation` | 'Dinh III' (Dinh số 3) bị dịch thành '3세' (đời thứ 3 dùng cho tên vua chúa). | 바오다이 제3별장 / 바오다이 제3궁전 |
| `zh` | 🟡 MEDIUM | `headings[4]` | Làng hoa Vạn Thành | hoa Vạn Thành村 | `untranslated_word` | Để sót từ tiếng Việt 'hoa' viết thường chưa dịch. | 万成花村 |
