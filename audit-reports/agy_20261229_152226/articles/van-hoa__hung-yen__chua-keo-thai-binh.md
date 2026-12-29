# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/chua-keo-thai-binh`

- **Route:** `/van-hoa/hung-yen/chua-keo-thai-binh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/chua-keo-thai-binh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__chua-keo-thai-binh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/chua-keo-thai-binh | 🟠 HIGH | 3 | 3 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/chua-keo-thai-binh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/chua-keo-thai-binh | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/chua-keo-thai-binh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/chua-keo-thai-binh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/chua-keo-thai-binh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/chua-keo-thai-binh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[6]` | bố cục theo kiểu "Nội công ngoại quốc" | laid out in the 'domestic work, foreign style' design | `mistranslation` | Dịch sai thuật ngữ kiến trúc "Nội công ngoại quốc" (chữ Công bên trong, chữ Quốc bên ngoài) thành 'domestic work, foreign style'. | laid out in the 'Noi Cong Ngoai Quoc' (inner Gong, outer Guo) style |
| `en` | 🟠 HIGH | `description` | kiệt tác kiến trúc nghệ thuật "Nội công ngoại quốc" | in the 'domestic work, foreign style' design | `mistranslation` | Dịch sai hoàn toàn thuật ngữ kiến trúc truyền thống "Nội công ngoại quốc" (bên trong hình chữ Công 工, bên ngoài hình chữ Quốc 國) thành 'domestic work, foreign style' (công việc nội địa, phong cách nước ngoài). | in the 'Noi Cong Ngoai Quoc' (inner Gong, outer Guo) architectural layout |
| `en` | 🟠 HIGH | `headings[10], blocks[16]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm Craft Village | `untranslated_vi_fragment` | Sót cụm từ tiếng Việt chưa dịch ("chạm Bạc Đồng Xâm và Đền Đồng Xâm") xen lẫn với từ tiếng Anh "Craft Village". | Dong Xam Silver Engraving Craft Village and Dong Xam Temple |
| `ja` | 🟠 HIGH | `headings[10], blocks[16]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm伝統工芸村 | `untranslated_vi_fragment` | Sót cụm từ tiếng Việt chưa dịch xen lẫn với tiếng Nhật "伝統工芸村". | 銅森銀彫刻工芸村と銅森神社 |
| `ko` | 🟠 HIGH | `headings[10], blocks[16]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm 공예 마을 | `untranslated_vi_fragment` | Sót cụm từ tiếng Việt chưa dịch xen lẫn với tiếng Hàn "공예 마을". | 동쌈 은조각 공예마을과 동쌈 사당 |
| `zh` | 🟠 HIGH | `headings[10], blocks[16]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm工艺村 | `untranslated_vi_fragment` | Sót cụm từ tiếng Việt chưa dịch xen lẫn với tiếng Trung "工艺村". | 同沁银雕工艺村与同沁祠 |
| `de` | 🟡 MEDIUM | `blocks[6]` | Chùa Keo giữ được cái hồn nguyên thủy | bewahrt Keo-Pagode seine ursprüngliche Seele | `grammar` | Sai giống danh từ tiếng Đức: "Pagode" là giống cái (die Pagode), phải dùng đại từ sở hữu "ihre", không phải "seine". | bewahrt die Keo-Pagode ihre ursprüngliche Seele |
| `fr` | 🟡 MEDIUM | `blocks[5]` | dựng nên Chùa Keo Dưới (Keo Hạ)... dựng nên Chùa Keo Trên (Keo Thượng) | érigea le Pagode Keo d'en bas (Keo Hạ)... érigea le Pagode Keo d'en haut (Keo Thượng) | `grammar` | Sai giống danh từ tiếng Pháp: "pagode" là giống cái (la pagode), nhưng bản dịch dùng mạo từ giống đực "le Pagode". | érigea la Pagode Keo d'en bas (Keo Hạ)... érigea la Pagode Keo d'en haut (Keo Thượng) |
| `ja` | 🟡 MEDIUM | `blocks[5]` | dựng nên Chùa Keo Dưới (Keo Hạ), nửa lập làng Dũng Nhuệ dựng nên Chùa Keo Trên (Keo Thượng) vào năm 1632. | 1632年に下ケオ寺（ケオ・ハ）を建立し、もう一方はズン・ニュエ村を築き、上ケオ寺（ケオ・トゥオン）を建立した。 | `mistranslation` | Gắn mốc thời gian năm 1632 cho Chùa Keo Dưới (Keo Hạ) thay vì Chùa Keo Trên (Keo Thượng) như bản gốc tiếng Việt. | 下ケオ寺（ケオ・ハ）を建立し、もう一方はズン・ニュエ村を築き、1632年に上ケオ寺（ケオ・トゥオン）を建立した。 |
| `ja` | 🟡 MEDIUM | `description, blocks[6]` | "Nội công ngoại quốc" | 「内功外国」様式 | `terminology` | Dùng sai chữ Hán: "Nội công ngoại quốc" trong kiến trúc là 內工外國 (chữ Công 工), không phải 内功 (nội công). | 「内工外国」様式 |
| `ko` | 🟡 MEDIUM | `description, blocks[6]` | "Nội công ngoại quốc" | '내궁외국' | `terminology` | Dịch sai âm Hán-Hàn thuật ngữ "Nội công ngoại quốc" (內工外國 -> 내공외국) thành '내궁외국' (Nội cung ngoại quốc). | '내공외국' |
