# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/chua-bai-dinh`

- **Route:** `/van-hoa/ninh-binh/chua-bai-dinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/chua-bai-dinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__chua-bai-dinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-bai-dinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/chua-bai-dinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/chua-bai-dinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/chua-bai-dinh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-bai-dinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/chua-bai-dinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/chua-bai-dinh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[10]` | tưởng nhớ Quốc sư Nguyễn Minh Không, thần Cao Sơn và Mẫu Thượng Ngàn | 缅怀国师阮明空、高山神和上元圣母的仪式 | `mistranslation_cultural_term` | Danh xưng Mẫu Thượng Ngàn (Thánh Mẫu cai quản miền rừng núi) bị dịch nhầm thành '上元圣母' (Thượng Nguyên Thánh Mẫu). | 缅怀国师阮明空、高山神和上岸圣母（或山林圣母）的仪式 |
| `es` | 🟡 MEDIUM | `blocks` | 21 phần tử (gồm 8 địa điểm gần đây ở cuối) | 16 phần tử (thiếu 5 địa điểm cuối: Đền Thái Vi, Chùa Non Nước, Đền Thờ Trương Hán Siêu, Chùa Phúc Chỉ, Phủ Giầy) | `array_length_mismatch` | Mảng blocks bản es bị thiếu 5 phần tử cuối (tương ứng blocks[16..20] của bản vi) thuộc danh sách Địa điểm gần đây. | Bổ sung 5 địa điểm gần đây còn thiếu vào cuối mảng blocks. |
| `es` | 🟡 MEDIUM | `headings` | 12 phần tử (gồm 8 địa điểm gần đây) | 7 phần tử (thiếu 5 địa điểm cuối: Đền Thái Vi, Chùa Non Nước, Đền Thờ Trương Hán Siêu, Chùa Phúc Chỉ, Phủ Giầy) | `array_length_mismatch` | Mảng headings bản es bị cắt cụt còn 7 phần tử so với 12 phần tử của bản vi, thiếu 5 mục cuối trong danh sách Địa điểm gần đây. | Bổ sung 5 mục còn thiếu: Templo Thái Vi, Pagoda Non Nước, Templo de Trương Hán Siêu, Pagoda Phúc Chỉ, Phủ Giầy. |
