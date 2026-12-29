# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-co-phuoc-tich`

- **Route:** `/van-hoa/hue/lang-co-phuoc-tich`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-co-phuoc-tich
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-co-phuoc-tich.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-co-phuoc-tich | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-co-phuoc-tich | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-co-phuoc-tich | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-co-phuoc-tich | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-co-phuoc-tich | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-co-phuoc-tich | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-co-phuoc-tich | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[5], blocks[6], blocks[11]` | hệ thống nhà rường truyền thống | ein System traditioneller Pfahlhäuser | `cultural_mistranslation` | Dịch sai thuật ngữ kiến trúc: 'nhà rường' (nhà gỗ truyền thống Huế) bị dịch nhầm thành 'Pfahlhäuser' (nhà sàn). | traditionelle Holzhäuser (Nhà Rường) |
| `fr` | 🟠 HIGH | `blocks[5], blocks[6], blocks[11]` | hệ thống nhà rường truyền thống | un système de maisons sur pilotis traditionnelles | `cultural_mistranslation` | Dịch sai thuật ngữ kiến trúc: 'nhà rường' (nhà gỗ truyền thống Huế) bị dịch nhầm thành 'maisons sur pilotis' (nhà sàn). | maisons traditionnelles en bois (nhà rường) |
| `en` | 🟡 MEDIUM | `headings[5], blocks[15]` | Làng đan lát Bao La | đan lát Bao La Village | `leftover_vietnamese` | Cụm từ tiếng Việt 'đan lát' (viết thường) bị sót lại chưa dịch trong tên làng nghề tiếng Anh. | Bao La Weaving Village |
| `ja` | 🟡 MEDIUM | `headings[10], blocks[20]` | tại đường Mai Thúc Loan | マイルアン・トゥック・ロアン通りにある | `wrong_name` | Tên đường 'Mai Thúc Loan' bị phiên âm sai thành 'マイルアン・トゥック・ロアン' (dư âm 'ルアン' ở chữ Mai). | マイ・トゥック・ロアン通りにある |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[15]` | Làng đan lát Bao La | đan lát Bao La村 | `leftover_vietnamese` | Cụm từ tiếng Việt 'đan lát' bị sót lại chưa dịch trong tên làng nghề tiếng Nhật. | バオラー編み細工村 |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[15]` | Làng đan lát Bao La | đan lát Bao La 마을 | `leftover_vietnamese` | Cụm từ tiếng Việt 'đan lát' bị sót lại chưa dịch trong tên làng nghề tiếng Hàn. | 바오라 대나무 세공 마을 |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[15]` | Làng đan lát Bao La | đan lát Bao La村 | `leftover_vietnamese` | Cụm từ tiếng Việt 'đan lát' bị sót lại chưa dịch trong tên làng nghề tiếng Trung. | 宝罗编织村 |
