# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham`

- **Route:** `/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[23]` | ...tổ chức Lễ hội Gốm Chăm Bàu Trúc lần thứ I... Gốm Bàu Trúc là kết tinh... | ...并举办第一届婆诺克占族陶艺节... (blocks[24]: 婆诺克陶艺是占族妇女...) | `wrong_place_name` | Dịch sai địa danh 'Bàu Trúc' thành '婆诺克' (Pó Nư 克?) ở cả blocks[23] và blocks[24], trong khi toàn bài phía trên đều dịch là '婆竹'. **→ Gợi ý:** Thay '婆诺克' bằng '婆竹' ở blocks[23] và blocks[24]. |
| `de` | 🟡 MEDIUM | `blocks` | 24 phần tử (gồm 4 chú thích ảnh ở blocks[8,14,16,20], tách riêng blocks[13] và [15]) | 20 phần tử: thêm Informationen, Mehr entdecken...; thiếu 4 chú thích ảnh; gộp đoạn 13+15 | `array_mismatch` | Lệch số phần tử blocks (20 vs 24): thiếu toàn bộ 4 chú thích ảnh (vi blocks[8,14,16,20]), gộp 2 đoạn tạo hình & trang trí vào blocks[12], và thêm 2 block UI. **→ Gợi ý:** Bổ sung 4 chú thích ảnh bị thiếu và tách đoạn cho khớp bản gốc tiếng Việt. |
| `en` | 🟡 MEDIUM | `blocks` | 24 phần tử (blocks[2] là tiêu đề bài, blocks[4] là đoạn mở đầu) | 25 phần tử: blocks[2] và blocks[4] đều là tiêu đề bài | `array_mismatch` | Lệch số phần tử blocks (25 vs 24) do blocks[4] chèn thêm bản dịch tiêu đề lặp lại. **→ Gợi ý:** Xóa blocks[4] bị lặp. |
| `en` | 🟡 MEDIUM | `headings` | 4 phần tử (tiêu đề bài + 3 mục H2) | 5 phần tử: [0] Bau Truc Pottery - A Unique Feature in the Craft Art..., [1] ...Handicraft Art... | `array_mismatch` | Lệch số phần tử headings (5 vs 4) do lặp tiêu đề bài ở headings[1] với biến thể 'Craft Art' vs 'Handicraft Art'. **→ Gợi ý:** Xóa headings[1] bị lặp. |
| `es` | 🟡 MEDIUM | `blocks` | 24 phần tử (gồm 4 chú thích ảnh ở blocks[8,14,16,20], tách riêng blocks[13] và [15]) | 20 phần tử: thêm Información, Explorar más...; thiếu 4 chú thích ảnh; gộp đoạn 13+15 | `array_mismatch` | Lệch số phần tử blocks (20 vs 24): thiếu toàn bộ 4 chú thích ảnh (vi blocks[8,14,16,20]), gộp 2 đoạn tạo hình & trang trí vào blocks[12], và thêm 2 block UI. **→ Gợi ý:** Bổ sung 4 chú thích ảnh bị thiếu và tách đoạn cho khớp bản gốc tiếng Việt. |
| `fr` | 🟡 MEDIUM | `blocks` | 24 phần tử (gồm 4 chú thích ảnh ở blocks[8,14,16,20], tách riêng blocks[13] và [15]) | 20 phần tử: thêm Informations, Découvrir davantage...; thiếu 4 chú thích ảnh; gộp đoạn 13+15 | `array_mismatch` | Lệch số phần tử blocks (20 vs 24): thiếu toàn bộ 4 chú thích ảnh (vi blocks[8,14,16,20]), gộp 2 đoạn tạo hình & trang trí vào blocks[12], và thêm 2 block UI. **→ Gợi ý:** Bổ sung 4 chú thích ảnh bị thiếu và tách đoạn cho khớp bản gốc tiếng Việt. |
| `fr` | 🟡 MEDIUM | `blocks[4]` | Hình thành từ cuối thế kỷ XII tại vùng đất đầy nắng gió, làng nghề lưu giữ... | Née à la fin du XIIe siècle sur une terre baignée de soleil et de vent, ce village artisanal perpétue... | `grammar_error` | Sai giống ngữ pháp: phân từ 'Née' (giống cái) đi với chủ ngữ 'ce village artisanal' (giống đực). **→ Gợi ý:** Sửa 'Née' thành 'Né' (hoặc dùng 'elle' nếu quy về 'la poterie'). |
| `ko` | 🟡 MEDIUM | `blocks` | 24 phần tử (blocks[2] là tiêu đề bài, blocks[4] là đoạn mở đầu) | 25 phần tử: blocks[2] và blocks[4] đều là tiêu đề bài | `array_mismatch` | Lệch số phần tử blocks (25 vs 24) do blocks[4] chèn thêm bản dịch tiêu đề lặp lại. **→ Gợi ý:** Xóa blocks[4] bị lặp và thống nhất '바우쭉' ở blocks[2]. |
| `ko` | 🟡 MEDIUM | `headings` | 4 phần tử (tiêu đề bài + 3 mục H2) | 5 phần tử: [0] 바우짝 도자기..., [1] 바우쭉 도자기... | `array_mismatch` | Lệch số phần tử headings (5 vs 4) do lặp tiêu đề bài ở headings[1], đồng thời phiên âm Bàu Trúc không nhất quán ('바우짝' vs '바우쭉'). **→ Gợi ý:** Xóa headings[1] bị lặp và thống nhất dùng '바우쭉'. |
| `zh` | 🟡 MEDIUM | `blocks` | 24 phần tử (blocks[2] là tiêu đề bài, blocks[4] là đoạn mở đầu) | 25 phần tử: blocks[2] và blocks[4] đều là tiêu đề bài | `array_mismatch` | Lệch số phần tử blocks (25 vs 24) do blocks[4] chèn thêm bản dịch tiêu đề lặp lại. **→ Gợi ý:** Xóa blocks[4] bị lặp. |
| `zh` | 🟡 MEDIUM | `headings` | 4 phần tử (tiêu đề bài + 3 mục H2) | 5 phần tử: [0] 婆竹陶器..., [1] 婆竹陶... | `array_mismatch` | Lệch số phần tử headings (5 vs 4) do lặp tiêu đề bài ở headings[1]. **→ Gợi ý:** Xóa headings[1] bị lặp. |
| `de` | 🔵 LOW | `headings` | 4 phần tử (tiêu đề + 3 mục H2) | 6 phần tử: thêm [1] Informationen và [5] Mehr entdecken in Khanh Hoa | `array_mismatch` | Lệch số phần tử headings (6 vs 4) do thêm 2 heading giao diện ('Informationen' và 'Mehr entdecken in Khanh Hoa'). **→ Gợi ý:** Đồng bộ cấu trúc headings bỏ các heading UI thừa nếu cần khớp schema. |
| `es` | 🔵 LOW | `headings` | 4 phần tử (tiêu đề + 3 mục H2) | 6 phần tử: thêm [1] Información và [5] Explorar más en Khanh Hoa | `array_mismatch` | Lệch số phần tử headings (6 vs 4) do thêm 2 heading giao diện ('Información' và 'Explorar más en Khanh Hoa'). **→ Gợi ý:** Đồng bộ cấu trúc headings bỏ các heading UI thừa nếu cần khớp schema. |
| `fr` | 🔵 LOW | `headings` | 4 phần tử (tiêu đề + 3 mục H2) | 6 phần tử: thêm [1] Informations và [5] Découvrir davantage à Khanh Hoa | `array_mismatch` | Lệch số phần tử headings (6 vs 4) do thêm 2 heading giao diện ('Informations' và 'Découvrir davantage à Khanh Hoa'). **→ Gợi ý:** Đồng bộ cấu trúc headings bỏ các heading UI thừa nếu cần khớp schema. |
