# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-lien-hoa`

- **Route:** `/van-hoa/dong-thap/chua-lien-hoa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-lien-hoa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-lien-hoa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-lien-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-lien-hoa | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-lien-hoa | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-lien-hoa | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-lien-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-lien-hoa | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-lien-hoa | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `headings` | 13 phần tử (bắt đầu [2] Chánh điện dưới tượng Phật Thích Ca và Phật Đa Bảo) | 14 phần tử (chèn thêm heading tại [2], gây lệch chỉ số mảng) | `array_shift` | Mảng headings của de có 14 phần tử so với 13 của vi, làm lệch index từ vị trí [2] trở đi. **→ Gợi ý:** Đồng bộ lại mảng headings đúng 13 phần tử tương ứng với bản vi. |
| `es` | 🟠 HIGH | `headings` | 13 phần tử (bắt đầu [2] Chánh điện dưới tượng Phật Thích Ca và Phật Đa Bảo) | 15 phần tử (chèn thêm heading tại [2], gây lệch chỉ số mảng) | `array_shift` | Mảng headings của es có 15 phần tử so với 13 của vi, làm lệch index từ vị trí [2] trở đi. **→ Gợi ý:** Đồng bộ lại mảng headings đúng 13 phần tử tương ứng với bản vi. |
| `ja` | 🟠 HIGH | `headings` | 13 phần tử (bắt đầu [2] Chánh điện dưới tượng Phật Thích Ca và Phật Đa Bảo) | 15 phần tử (chèn thêm heading tại [2], gây lệch chỉ số mảng) | `array_shift` | Mảng headings của ja có 15 phần tử so với 13 của vi, làm lệch index từ vị trí [2] trở đi. **→ Gợi ý:** Đồng bộ lại mảng headings đúng 13 phần tử tương ứng với bản vi. |
| `ko` | 🟠 HIGH | `headings` | 13 phần tử (bắt đầu [2] Chánh điện dưới tượng Phật Thích Ca và Phật Đa Bảo) | 15 phần tử (chèn thêm heading tại [2], gây lệch chỉ số mảng) | `array_shift` | Mảng headings của ko có 15 phần tử so với 13 của vi, làm lệch index từ vị trí [2] trở đi. **→ Gợi ý:** Đồng bộ lại mảng headings đúng 13 phần tử tương ứng với bản vi. |
| `zh` | 🟠 HIGH | `headings` | 13 phần tử (bắt đầu [2] Chánh điện dưới tượng Phật Thích Ca và Phật Đa Bảo) | 15 phần tử (chèn thêm heading tại [2], gây lệch chỉ số mảng) | `array_shift` | Mảng headings của zh có 15 phần tử so với 13 của vi, làm lệch index từ vị trí [2] trở đi. **→ Gợi ý:** Đồng bộ lại mảng headings đúng 13 phần tử tương ứng với bản vi. |
