# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-phuc-khanh`

- **Route:** `/van-hoa/lao-cai/den-phuc-khanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-phuc-khanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-phuc-khanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-phuc-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-phuc-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-phuc-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-phuc-khanh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-phuc-khanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-phuc-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-phuc-khanh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[2]` | Đền Phúc Khánh – Dấu ấn chúa Bầu trên đồi Tấp | 福庆祠——塔丘上的主簿王印记 | `wrong_cultural_term` | Danh xưng lịch sử 'chúa Bầu' (họ Vũ) bị dịch sai thành '主簿王' (vua chủ bộ/thư ký). Lặp lại ở headings[3], blocks[4,5,7,11]. | Sửa '主簿王' thành '瓢主' hoặc '保主' (hoặc giữ nguyên 'Bầu主'). |
| `es` | 🟡 MEDIUM | `blocks[10]` | cổng nách, trụ biểu | portones laterales, pilares biểu | `untranslated_word` | Sót từ tiếng Việt 'biểu' trong cụm 'pilares biểu'. | Dịch sang tiếng Tây Ban Nha là 'pilares ceremoniales' hoặc 'pilares de entrada'. |
| `es` | 🟡 MEDIUM | `blocks[11]` | vào ngày Thìn đầu tháng Giêng âm lịch | el primer día Thin del mes de Gieng según el calendario lunar | `untranslated_word` | Sót từ tiếng Việt 'Thin' và 'Gieng' giữa câu tiếng Tây Ban Nha. | Sửa thành 'el primer día del Dragón del primer mes lunar'. |
| `fr` | 🟡 MEDIUM | `blocks[8]` | lập đền để tưởng nhớ ông và dòng họ Vũ | ont érigé un temple pour commémorer lui et la famille Vũ | `grammar_error` | Lỗi ngữ pháp tiếng Pháp: 'commémorer lui' không đúng; đại từ 'lui' không đứng trực tiếp sau ngoại động từ 'commémorer'. | Sửa thành 'pour le commémorer, lui et la famille Vũ' hoặc 'pour commémorer sa mémoire et celle de la famille Vũ'. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | nay thuộc xã Bảo Yên, tỉnh Lào Cai | 现属老街省保安县 | `wrong_terminology` | Đơn vị hành chính 'xã Bảo Yên' bị dịch thành '保安县' (huyện Bảo Yên). | Sửa thành '现属老街省保安社'. |
| `zh` | 🟡 MEDIUM | `description` | nay là xã Bảo Yên, tỉnh Lào Cai | 现为老街省保安县 | `wrong_terminology` | Đơn vị hành chính 'xã Bảo Yên' bị dịch thành '保安县' (huyện Bảo Yên). | Sửa thành '老街省保安社'. |
