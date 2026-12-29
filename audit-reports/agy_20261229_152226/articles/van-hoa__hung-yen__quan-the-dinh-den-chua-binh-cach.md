# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach`

- **Route:** `/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__quan-the-dinh-den-chua-binh-cach.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[5]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm Craft Village | `untranslated_fragment` | Sót nguyên cụm tiếng Việt 'chạm Bạc Đồng Xâm và Đền Đồng Xâm' ghép với 'Craft Village'. Lỗi tương tự ở blocks[12]. | Dong Xam Silver Engraving Craft Village and Dong Xam Temple |
| `ja` | 🟠 HIGH | `headings[5]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm伝統工芸村 | `untranslated_fragment` | Sót nguyên cụm tiếng Việt 'chạm Bạc Đồng Xâm và Đền Đồng Xâm' ghép với tiếng Nhật. Lỗi tương tự ở blocks[12]. | 銅森銀彫刻工芸村と銅森神社 |
| `ko` | 🟠 HIGH | `headings[5]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm 공예 마을 | `untranslated_fragment` | Sót nguyên cụm tiếng Việt 'chạm Bạc Đồng Xâm và Đền Đồng Xâm' ghép với tiếng Hàn. Lỗi tương tự ở blocks[12]. | 동쌈 은조각 공예마을과 동쌈 사당 |
| `zh` | 🟠 HIGH | `headings[5]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm工艺村 | `untranslated_fragment` | Sót nguyên cụm tiếng Việt 'chạm Bạc Đồng Xâm và Đền Đồng Xâm' ghép với tiếng Trung. Lỗi tương tự ở blocks[12]. | 同沁银雕工艺村与同沁祠 |
| `de` | 🟡 MEDIUM | `blocks[7]` | quần thể đình – đền – chùa Bình Cách còn gắn với nhiều sự kiện lịch sử | ist der Ensemble aus Đình – Tempel – Pagode Bình Cách auch mit vielen historischen Ereignissen verbunden | `grammar` | Sai giống danh từ tiếng Đức: 'Ensemble' là giống trung ('das Ensemble'), không phải 'der Ensemble'. Lỗi tương tự ở blocks[8]. | ist das Ensemble aus Đình – Tempel – Pagode Bình Cách auch mit vielen historischen Ereignissen verbunden |
| `ja` | 🟡 MEDIUM | `blocks[4]` | đình được hoàn thiện vào thời Lê Trung Hưng | 亭は黎朝中兴期に完成し | `character_mixing` | Dùng chữ Hán giản thể '兴' trong văn bản tiếng Nhật thay vì '興' (中興). | 亭は黎朝中興期に完成し |
| `ja` | 🟡 MEDIUM | `headings[9]` | Đền Tiên La | ティエンラ寺 | `cultural_term` | 'Đền' bị dịch sai thành '寺' (chùa) thay vì '祠'/'廟'. Lỗi tương tự ở headings[7] ('ヘット寺院'), blocks[14], blocks[16]. | ティエンラ祠 |
| `zh` | 🟡 MEDIUM | `blocks[4]` | di tích lịch sử và kiến trúc nghệ thuật tiêu biểu... Di tích lịch sử và kiến trúc nghệ thuật cấp Quốc gia. | 典型的歷史与艺术建筑遗迹群... 国家級历史与艺术建筑遗迹。 | `character_mixing` | Trộn chữ Hán phồn thể ('歷史', '級') vào văn bản tiếng Trung giản thể. | 典型的历史与艺术建筑遗迹群... 国家级历史与艺术建筑遗迹。 |
| `en` | 🔵 LOW | `blocks[6]` | chạm khắc tinh xảo trên vì kèo, đầu dư, cốn, bẩy và cửa võng. | finely carved panels on trusses, dau du, con, bay, and cua vong. | `untranslated_term` | Nhiều thuật ngữ kiến trúc tiếng Việt (dau du, con, bay, cua vong) để nguyên không dịch hoặc không giải thích. | finely carved panels on trusses, beam ends, struts, brackets, and arched altar doors. |
