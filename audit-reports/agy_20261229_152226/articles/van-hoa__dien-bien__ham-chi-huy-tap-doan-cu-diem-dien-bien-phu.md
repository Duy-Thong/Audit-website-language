# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu`

- **Route:** `/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__ham-chi-huy-tap-doan-cu-diem-dien-bien-phu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng Museum | `partial_translation` | Chỉ dịch 'Bảo tàng' sang 'Museum', để sót danh từ chung 'Chiến thắng' chưa dịch. **→ Gợi ý:** Victory Museum |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng博物館 | `partial_translation` | Chỉ dịch 'Bảo tàng' sang '博物館', để sót 'Chiến thắng' chưa dịch. **→ Gợi ý:** 戦勝博物館 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng 박물관 | `partial_translation` | Chỉ dịch 'Bảo tàng' sang '박물관', để sót 'Chiến thắng' chưa dịch. **→ Gợi ý:** 전승 박물관 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng博物馆 | `partial_translation` | Chỉ dịch 'Bảo tàng' sang '博物馆', để sót 'Chiến thắng' chưa dịch. **→ Gợi ý:** 胜利博物馆 |
| `ko` | 🔵 LOW | `blocks[5]` | thuộc phường Điện Biên Phủ, tỉnh Điện Biên | 디엔비엔 성 디엔비엔푸 시에 속한 | `wrong_place_name` | Dịch nhầm cấp hành chính 'phường Điện Biên Phủ' thành '디엔비엔푸 시' (thành phố Điện Biên Phủ). **→ Gợi ý:** 디엔비엔성 디엔비엔푸방에 속한 |
