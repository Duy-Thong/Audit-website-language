# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh`

- **Route:** `/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__nha-luu-niem-co-tong-bi-thu-truong-chinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[5]` | Công trình chính là ngôi nhà gỗ lim 5 gian... Ba gian giữa hiện dành cho không gian tưởng niệm... | Das Hauptbauwerk ist ein fünfgiebeliges Haus aus Limettenholz... Die drei mittleren Giebel sind derzeit... | `mistranslation` | Dịch sai hai thuật ngữ: 'gỗ lim' (ironwood/Eisenholz) bị dịch thành 'Limettenholz' (gỗ cây chanh/bồ đề); 'gian' (nhà 5 gian) bị dịch thành 'Giebel' (đầu hồi/mái hồi). | ein fünfachsiges Haus aus Eisenholz (gỗ lim)... Die drei mittleren Joche (oder Räume) |
| `fr` | 🟡 MEDIUM | `blocks[7]` | ...phục vụ những lần Trường Chinh trở về quê hoạt động và chỉ đạo phong trào. | ...pour les retours de Truong Chinh dans sa patrie afin d'activités et de diriger le mouvement. | `grammar_error` | Sai ngữ pháp tiếng Pháp: 'afin d'activités' dùng danh từ sau 'afin de' thay vì động từ nguyên mẫu. | afin d'y mener des activités et de diriger le mouvement |
| `ja` | 🟡 MEDIUM | `blocks[9]` | ...thường xuyên đón các đoàn cán bộ, học sinh và nhân dân đến tham quan... | ...幹部、学生、一般の人々の代表团を頻繁に迎え... | `mixed_script` | Dùng nhầm chữ Hán giản thể tiếng Trung '团' trong câu tiếng Nhật ('代表团'). | 代表団 |
