# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/ban-men`

- **Route:** `/van-hoa/dien-bien/ban-men`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/ban-men
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__ban-men.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ban-men | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/ban-men | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/ban-men | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/ban-men | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ban-men | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/ban-men | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/ban-men | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[13], blocks[18]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi Village | `partial_translation` | Chỉ dịch 'Bản' thành 'Village', để sót cụm từ tiếng Việt 'Văn hóa Du lịch' chưa dịch. **→ Gợi ý:** Phieng Loi Cultural Tourism Village |
| `ja` | 🟡 MEDIUM | `headings[13], blocks[18]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi村 | `partial_translation` | Chỉ dịch 'Bản' thành '村', để sót cụm tiếng Việt có dấu 'Văn hóa Du lịch' lẫn chữ Hán. **→ Gợi ý:** ピエンロイ文化観光村 |
| `ko` | 🟡 MEDIUM | `headings[13], blocks[18]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi 마을 | `partial_translation` | Chỉ dịch 'Bản' thành '마을', để sót cụm tiếng Việt 'Văn hóa Du lịch' chưa dịch. **→ Gợi ý:** 피엥러이 문화관광마을 |
| `zh` | 🟡 MEDIUM | `headings[13], blocks[18]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi村 | `partial_translation` | Chỉ dịch 'Bản' thành '村', để sót cụm tiếng Việt có dấu 'Văn hóa Du lịch' lẫn chữ Hán. **→ Gợi ý:** 扁莱文化旅游村 |
| `zh` | 🟡 MEDIUM | `headings[3], blocks[7]` | nghệ thuật Xòe Thái / múa xòe Thái | 泰族扇舞艺术 / 泰族扇舞 | `cultural_term` | Dịch sai thuật ngữ văn hóa: Xòe Thái là múa vòng tròn (圈舞), không phải múa quạt (扇舞). **→ Gợi ý:** 泰族圈舞艺术 / 泰族圈舞 |
| `ja` | 🔵 LOW | `blocks[7]` | tại Bản Mển | バン・・メンにおける | `typo` | Lỗi đánh máy lặp hai dấu chấm giữa 'バン・・メン'. **→ Gợi ý:** バン・メンにおける |
| `zh` | 🔵 LOW | `blocks[10]` | thịt trâu gác bếp | 腊肉 | `mistranslation` | '腊肉' chỉ thịt xông khói nói chung (thường là thịt lợn), làm mất nghĩa đặc sản 'thịt trâu gác bếp'. **→ Gợi ý:** 烟熏水牛肉干 |
