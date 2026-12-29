# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/trung-tam-de-khang-him-lam`

- **Route:** `/van-hoa/dien-bien/trung-tam-de-khang-him-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/trung-tam-de-khang-him-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__trung-tam-de-khang-him-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/trung-tam-de-khang-him-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/trung-tam-de-khang-him-lam | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/trung-tam-de-khang-him-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/trung-tam-de-khang-him-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/trung-tam-de-khang-him-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/trung-tam-de-khang-him-lam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/trung-tam-de-khang-him-lam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[9]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ Temple | `broken_proper_name` | Mất chữ 'Đền' ở đầu tên di tích khi ghép thêm 'Temple' (lặp lại ở blocks[16]). **→ Gợi ý:** Martyrs' Temple at Dien Bien Phu Battlefield |
| `ja` | 🟡 MEDIUM | `headings[9]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ祠 | `broken_proper_name` | Mất chữ 'Đền' ở đầu tên di tích khi ghép thêm '祠' (lặp lại ở blocks[16]). **→ Gợi ý:** ディエンビエンフー戦場烈士寺院 |
| `ko` | 🟡 MEDIUM | `headings[9]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ 사당 | `broken_proper_name` | Mất chữ 'Đền' ở đầu tên di tích khi ghép thêm '사당' (lặp lại ở blocks[16]). **→ Gợi ý:** 디엔비엔푸 전장 열사 사당 |
| `zh` | 🟡 MEDIUM | `headings[9]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ庙 | `broken_proper_name` | Mất chữ 'Đền' ở đầu tên di tích khi ghép thêm '庙' (lặp lại ở blocks[16]). **→ Gợi ý:** 奠边府战场烈士祠 |
| `de` | 🔵 LOW | `blocks[10]` | Di tích quốc gia đặc biệt | des nationalen Sondendenkmals Schlachtfeld Điện Biên Phủ | `typo` | Lỗi chính tả tiếng Đức: viết nhầm 'Sonderdenkmals' thành 'Sondendenkmals'. **→ Gợi ý:** des nationalen Sonderdenkmals Schlachtfeld Điện Biên Phủ |
| `ja` | 🔵 LOW | `blocks[10]` | Di tích quốc gia đặc biệt Chiến trường Điện Biên Phủ | ディエンビエンフー戦場国特別遺跡 | `typo` | Thiếu chữ '家' trong cụm '国家特別遺跡' (ghi nhầm thành '国特別遺跡'). **→ Gợi ý:** ディエンビエンフー戦場国家特別遺跡 |
