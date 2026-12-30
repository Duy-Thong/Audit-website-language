# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/den-tam-giang-bach-hac`

- **Route:** `/van-hoa/phu-tho/den-tam-giang-bach-hac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/den-tam-giang-bach-hac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__den-tam-giang-bach-hac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-tam-giang-bach-hac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/den-tam-giang-bach-hac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/den-tam-giang-bach-hac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/den-tam-giang-bach-hac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-tam-giang-bach-hac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/den-tam-giang-bach-hac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/den-tam-giang-bach-hac | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings, blocks` | headings (12), blocks (18): Chùa Chu Quyến, Chùa Vĩnh Ninh, Tháp Bình Sơn, Bảo tàng Hùng Vương, Đền Bắc Cung | headings (7), blocks (13): chỉ còn Đình Thổ Tang, Làng cổ Hùng Lô, Đền thờ Quốc Tổ Lạc Long Quân | `array_length_mismatch` | Lệch số phần tử (headings 7 vs 12; blocks 13 vs 18) do thiếu 5 địa điểm gần đây: Chùa Chu Quyến, Chùa Vĩnh Ninh, Tháp Bình Sơn, Bảo tàng Hùng Vương, Đền Bắc Cung. | Bổ sung đầy đủ và dịch 5 địa điểm gần đây bị thiếu trong headings và blocks. |
| `en` | 🟡 MEDIUM | `headings[5,7], blocks[11,13]` | Làng cổ Hùng Lô / Đền thờ Quốc Tổ Lạc Long Quân | cổ Hùng Lô Village / thờ Quốc Tổ Lạc Long Quân Temple | `untranslated_fragment` | Sót từ tiếng Việt có dấu 'cổ' và 'thờ' trong tên tiếng Anh. | Hùng Lô Ancient Village / Lạc Long Quân Ancestral Father Temple |
| `ja` | 🟡 MEDIUM | `headings[4,5,7], blocks[10,11,13]` | Đình Thổ Tang / Làng cổ Hùng Lô / Đền thờ Quốc Tổ Lạc Long Quân | Thổ Tang亭 / cổ Hùng Lô村 / thờ Quốc Tổ Lạc Long Quân祠 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu (gồm cả 'cổ', 'thờ') với Hán tự tiếng Nhật. | トー・タン亭 / フンロー古村 / ラク・ロン・クアン国祖祠 |
| `ko` | 🟡 MEDIUM | `headings[4,5,7], blocks[10,11,13]` | Đình Thổ Tang / Làng cổ Hùng Lô / Đền thờ Quốc Tổ Lạc Long Quân | Thổ Tang 정자 / cổ Hùng Lô 마을 / thờ Quốc Tổ Lạc Long Quân 사당 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu (gồm cả 'cổ', 'thờ') với tiếng Hàn. | 토탕 정자 / 흥로 고대 마을 / 락롱꾸언 국조 사당 |
| `zh` | 🟡 MEDIUM | `headings[4,5,7], blocks[10,11,13]` | Đình Thổ Tang / Làng cổ Hùng Lô / Đền thờ Quốc Tổ Lạc Long Quân | Thổ Tang古亭 / cổ Hùng Lô村 / thờ Quốc Tổ Lạc Long Quân庙 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu (gồm cả 'cổ', 'thờ') với chữ Hán. | 土塘古亭 / 雄炉古村 / 貉龙君国祖庙 |
