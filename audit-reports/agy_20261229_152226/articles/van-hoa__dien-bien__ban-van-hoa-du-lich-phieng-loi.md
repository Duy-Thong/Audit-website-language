# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi`

- **Route:** `/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__ban-van-hoa-du-lich-phieng-loi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[8]` | xôi nếp nương, pa pỉnh tộp, thịt trâu gác bếp | 山地のもち米、パピンtộp、乾燥させた水牛肉 | `mixed_script` | Sót chữ tiếng Việt có dấu 'tộp' ghép trực tiếp vào katakana 'パピンtộp'. | 山地のもち米、パ・ピン・トップ、燻製の水牛肉 |
| `ja` | 🟡 MEDIUM | `blocks[8]` | Ẩm thực cũng là một phần rõ nét trong trải nghiệm tại Phiêng Lơi. Các hoạt động giới thiệu ẩm thực của bản từng có xôi n | 食もまた、ピエンロイでの体験において明確な要素の一つです。村の食文化紹介活動では、山地のもち米、パピンtộp、乾燥させた水牛肉、焼き川魚、酒などが提供されており、地元の住民が直接飲食および宿泊サービスを提供しています。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (食もまた、ピエンロイでの体験において明確な要素の一つです。村の食文化紹介活動では、山地のもち米、パピンtộp、乾燥させた水牛肉、焼き川魚、酒などが提供されており、地元の住民が直接飲食および宿泊サービスを提供しています。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
