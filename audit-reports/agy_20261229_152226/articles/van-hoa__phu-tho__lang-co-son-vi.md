# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/lang-co-son-vi`

- **Route:** `/van-hoa/phu-tho/lang-co-son-vi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/lang-co-son-vi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__lang-co-son-vi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/lang-co-son-vi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/lang-co-son-vi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/lang-co-son-vi | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/lang-co-son-vi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/lang-co-son-vi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/lang-co-son-vi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/lang-co-son-vi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description, blocks[4]` | tên Nôm là Kẻ Vầy... sự tích “Chiến lũy làng Vầy”... chống giặc Thục | 베트남어 옛 이름은 Kẻ Vầy... 쭉족의 침입에 맞서 싸운 '께이 마을 전투 보루' 설화 | `mistranslation_wrong_name` | Để nguyên 'Kẻ Vầy' trong câu tiếng Hàn; dịch sai 'làng Vầy' thành '께이 마을' và 'giặc Thục' thành '쭉족' (Thục là nước Thục, không phải tộc Trúc). | 고유어 이름은 깨바이(Kẻ Vầy)... 촉(Thục) 군대에 맞서 싸운 '바이 마을 전투 보루' 설화 |
| `ja` | 🟡 MEDIUM | `headings[4,5,7], blocks[11,12,14]` | Đền Lăng Sương; Đền Dị Nậu; Chùa Vĩnh Ninh | Lăng Sương祠; Dị Nậu祠; Vĩnh Ninh寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán/Nhật trong mục địa điểm gần đây. | ラン・スオン祠; ジ・ナウ祠; ヴィン・ニン寺 |
| `ko` | 🟡 MEDIUM | `headings[4,5,7], blocks[11,12,14]` | Đền Lăng Sương; Đền Dị Nậu; Chùa Vĩnh Ninh | Lăng Sương 사당; Dị Nậu 사당; Vĩnh Ninh 사찰 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với tiếng Hàn trong mục địa điểm gần đây. | 랑스엉 사당; 지냐우 사당; 빈닌 사찰 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Làng cổ Đường Lâm | 동라암 고대 마을 | `wrong_place_name` | Phiên âm sai địa danh 'Đường Lâm' thành '동라암'. | 즈엉럼 고대 마을 |
| `zh` | 🟡 MEDIUM | `headings[4,5,7], blocks[11,12,14]` | Đền Lăng Sương; Đền Dị Nậu; Chùa Vĩnh Ninh | Lăng Sương庙; Dị Nậu庙; Vĩnh Ninh寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán trong mục địa điểm gần đây. | 陵霜庙; 迪那庙; 永宁寺 |
