# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/chua-linh-phuoc`

- **Route:** `/van-hoa/lam-dong/chua-linh-phuoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/chua-linh-phuoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__chua-linh-phuoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/chua-linh-phuoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/chua-linh-phuoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/chua-linh-phuoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/chua-linh-phuoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/chua-linh-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/chua-linh-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/chua-linh-phuoc | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[6], blocks[14]` | Nhà thờ Giáo xứ Đa Lộc | Giáo xứ Đa Lộc Cathedral | `untranslated_word_mixed` | Cụm 'Giáo xứ' chưa được dịch và 'Nhà thờ Giáo xứ' (nhà thờ giáo xứ) bị dịch thành 'Cathedral' (nhà thờ chính tòa). | Da Loc Parish Church |
| `es` | 🟡 MEDIUM | `headings[7], blocks[15]` | Dinh I Bảo Đại | Casa comunal I Bảo Đại | `mistranslation` | 'Dinh' (dinh thự/cung điện) bị dịch nhầm thành 'Casa comunal' (đình làng). | Palacio I Bảo Đại |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[14]` | Nhà thờ Giáo xứ Đa Lộc | Giáo xứ Đa Lộc大聖堂 | `untranslated_word_mixed` | Cụm 'Giáo xứ Đa Lộc' chưa được dịch sang tiếng Nhật và 'Nhà thờ Giáo xứ' bị dịch nhầm thành '大聖堂' (nhà thờ chính tòa). | ダロック教区教会 |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[14]` | Nhà thờ Giáo xứ Đa Lộc | Giáo xứ Đa Lộc 대성당 | `untranslated_word_mixed` | Cụm 'Giáo xứ Đa Lộc' chưa được dịch sang tiếng Hàn và 'Nhà thờ Giáo xứ' bị dịch nhầm thành '대성당' (nhà thờ chính tòa). | 다록 본당 성당 |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[14]` | Nhà thờ Giáo xứ Đa Lộc | Giáo xứ Đa Lộc大教堂 | `untranslated_word_mixed` | Cụm 'Giáo xứ Đa Lộc' chưa được dịch sang tiếng Trung và 'Nhà thờ Giáo xứ' bị dịch thành '大教堂' (nhà thờ lớn/chính tòa). | 多禄教区教堂 |
| `es` | 🔵 LOW | `blocks[10]` | nghệ thuật tạo hình Phật giáo | arte de la formación budista | `mistranslation` | 'tạo hình' (figurativo/escultórico) bị dịch nhầm thành 'formación' (đào tạo/hình thành). | arte figurativo budista |
