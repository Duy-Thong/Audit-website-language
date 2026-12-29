# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/chua-de-tu`

- **Route:** `/van-hoa/ninh-binh/chua-de-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/chua-de-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__chua-de-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-de-tu | 🔵 LOW | 2 | 0 | 0 | 2 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/chua-de-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/chua-de-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/chua-de-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-de-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/chua-de-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/chua-de-tu | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks` | 21 phần tử (gồm 8 địa điểm gần đây ở cuối) | 16 phần tử (thiếu 5 mục cuối: Chùa Phúc Chỉ, Chùa Cổ Lễ, Chùa Keo, Chùa Keo Hành Thiện, Nhà lưu niệm Trường Chinh) | `array_length_mismatch` | Mảng blocks bản es bị thiếu 5 phần tử cuối (blocks[16..20] của bản vi): Chùa Phúc Chỉ, Chùa Cổ Lễ, Chùa Keo (Thái Bình), Chùa Keo Hành Thiện, Nhà lưu niệm cố Tổng bí thư Trường Chinh. | Bổ sung 5 địa điểm gần đây còn thiếu vào cuối mảng blocks. |
| `es` | 🟡 MEDIUM | `headings` | 12 phần tử (gồm 8 địa điểm gần đây) | 7 phần tử (thiếu 5 mục cuối: Chùa Phúc Chỉ, Chùa Cổ Lễ, Chùa Keo, Chùa Keo Hành Thiện, Nhà lưu niệm Trường Chinh) | `array_length_mismatch` | Mảng headings bản es bị cắt cụt còn 7 phần tử so với 12 phần tử của bản vi, thiếu 5 mục cuối: Chùa Phúc Chỉ, Chùa Cổ Lễ, Chùa Keo (Thái Bình), Chùa Keo Hành Thiện, Nhà lưu niệm cố Tổng bí thư Trường Chinh. | Bổ sung 5 địa điểm gần đây còn thiếu vào cuối mảng headings. |
| `zh` | 🟡 MEDIUM | `headings[10], blocks[19]` | Chùa Keo Hành Thiện | 行善科寺 | `mistranslation_proper_name` | Tên 'Chùa Keo' ở headings[9] dịch là '胶寺' (Keo = 胶) nhưng ở headings[10] 'Chùa Keo Hành Thiện' lại dịch nhầm 'Keo' thành '科' (行善科寺). | 行善胶寺 |
| `en` | 🔵 LOW | `blocks[7]` | cùng các công trình phụ trợ như nhà Tổ, nhà khách, phủ Mẫu, tăng phòng | along with auxiliary structures such as the nhà Tổ, nhà khách, phủ Mẫu, tăng phòng | `untranslated_terms_in_sentence` | Các danh từ chung tiếng Việt như 'nhà khách' (guest house), 'tăng phòng' (monks' quarters) bị để nguyên chưa dịch giữa câu tiếng Anh. | along with auxiliary structures such as the Ancestral House, guest house, Mother Goddess shrine, monks' quarters |
| `en` | 🔵 LOW | `blocks[8]` | Trên các xà, câu đầu và bẩy xuất hiện các hoa văn long chầu, tứ quý | On the xà, câu đầu, and bẩy, there are patterns of long chầu, tứ quý | `untranslated_terms_in_sentence` | Nhiều từ tiếng Việt phổ thông ('xà', 'bẩy', 'long chầu', 'tứ quý') bị sót nguyên dạng giữa câu tiếng Anh. | On the beams, tie beams, and cantilevers, there are motifs of flanking dragons, the four seasons |
