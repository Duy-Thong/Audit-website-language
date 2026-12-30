# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac`

- **Route:** `/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en, ja, ko` | 🟡 MEDIUM | `headings, blocks` | headings: 4 phần tử; blocks: 25 phần tử | headings: 5 phần tử (thừa headings[1]); blocks: 26 phần tử (thừa blocks[4]) | `array_mismatch` | Bản en, ja, ko chèn thêm 1 tiêu đề phụ lặp lại dòng đầu của description vào headings[1] và blocks[4], làm lệch độ dài mảng so với vi. | Xóa headings[1] và blocks[4] dư thừa ở en, ja, ko để khớp cấu trúc 4 headings và 25 blocks của bản vi. |
| `ja` | 🟡 MEDIUM | `description, blocks[5], blocks[15], blocks[16], blocks[17]` | giấy điệp / giấy dó phủ một lớp hồ điệp / bột điệp | điệp 紙 / dó 紙に điệp の糊 / dó 紙 / điệp の粉 | `mixed_language` | Để nguyên từ tiếng Việt có dấu ('điệp', 'dó') xen giữa câu tiếng Nhật thay vì phiên âm katakana hoặc giải nghĩa. | Chuyển sang katakana kèm giải thích nếu cần (vd: ゾー紙 / ドー紙, ディエップの貝殻粉). |
| `ja, ko, zh` | 🟡 MEDIUM | `blocks[17]` | Màu đỏ thường lấy từ sỏi son | ja: 辰砂の石から / ko: 주사(朱砂) 돌에서 / zh: 取自朱砂矿石 | `mistranslation` | 'sỏi son' trong tranh Đông Hồ là đá/sỏi son tự nhiên (quặng sắt/oxit sắt màu đỏ), không phải 'chu sa' (辰砂 / 朱砂 - thủy ngân sunfua). | Sửa thành đất/đá son tự nhiên (ja: 赤土・ベンガラ石, ko: 붉은 황토석/소이선, zh: 红土石/赭石). |
