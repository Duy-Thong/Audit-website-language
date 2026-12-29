# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/bao-tang-hung-vuong`

- **Route:** `/van-hoa/phu-tho/bao-tang-hung-vuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/bao-tang-hung-vuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__bao-tang-hung-vuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/bao-tang-hung-vuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/bao-tang-hung-vuong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/bao-tang-hung-vuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/bao-tang-hung-vuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/bao-tang-hung-vuong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/bao-tang-hung-vuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/bao-tang-hung-vuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `blocks[7]` | có niên đại khoảng 2.500–2.300 năm cách ngày nay | date d'environ 2 500 à 2 300 ans avant notre ère | `historical_error` | 'cách ngày nay' (before present, khoảng 500–300 TCN) bị dịch sai thành 'avant notre ère' (trước Công nguyên, sai lệch 2.000 năm). | date d'environ 2 500 à 2 300 ans avant nos jours |
| `ja` | 🟠 HIGH | `description, blocks[5]` | văn hóa Phùng Nguyên, Đồng Đậu, Gò Mun và Đông Sơn | フンヴオン文化、ドンダウ文化、ゴームン文化、ドンソン文化 | `mistranslation` | Tên nền văn hóa khảo cổ 'Phùng Nguyên' bị dịch sai thành 'フンヴオン文化' (văn hóa Hùng Vương). | フングエン文化、ドンダウ文化、ゴームン文化、ドンソン文化 |
| `de` | 🟡 MEDIUM | `headings[4..6], blocks[13..15]` | Khu di tích lịch sử Đền Hùng / Đền thờ Quốc Tổ Lạc Long Quân / Làng cổ Hùng Lô | Khu di tích lịch sử Đền Hùng / Đền thờ Quốc Tổ Lạc Long Quân / Làng cổ Hùng Lô | `untranslated_term` | Tên 3 địa điểm gần đây vẫn để nguyên tiếng Việt chưa dịch sang tiếng Đức. | Historischer Denkmalkomplex Đền Hùng / Tempel des Landesvaters Lạc Long Quân / Altes Dorf Hùng Lô |
| `en` | 🟡 MEDIUM | `headings[4..6], blocks[13..15]` | Khu di tích lịch sử Đền Hùng / Đền thờ Quốc Tổ Lạc Long Quân / Làng cổ Hùng Lô | Khu di tích lịch sử Đền Hùng / thờ Quốc Tổ Lạc Long Quân Temple / cổ Hùng Lô Village | `untranslated_term` | Tên địa điểm gần đây chưa dịch hoặc chỉ dịch chữ 'Đền'/'Làng', để sót từ tiếng Việt 'thờ', 'cổ'. | Hung Kings Temple Historical Relic Site / Lac Long Quan National Ancestor Temple / Hung Lo Ancient Village |
| `es` | 🟡 MEDIUM | `headings[4..6], blocks[13..15]` | Khu di tích lịch sử Đền Hùng / Đền thờ Quốc Tổ Lạc Long Quân / Làng cổ Hùng Lô | Khu di tích lịch sử Đền Hùng / Đền thờ Quốc Tổ Lạc Long Quân / Làng cổ Hùng Lô | `untranslated_term` | Tên 3 địa điểm gần đây vẫn để nguyên tiếng Việt chưa dịch sang tiếng Tây Ban Nha. | Sitio Histórico del Templo Hùng / Templo del Ancestro Nacional Lạc Long Quân / Pueblo Antiguo de Hùng Lô |
| `fr` | 🟡 MEDIUM | `headings[4..6], blocks[13..15]` | Khu di tích lịch sử Đền Hùng / Đền thờ Quốc Tổ Lạc Long Quân / Làng cổ Hùng Lô | Khu di tích lịch sử Đền Hùng / Đền thờ Quốc Tổ Lạc Long Quân / Làng cổ Hùng Lô | `untranslated_term` | Tên 3 địa điểm gần đây vẫn để nguyên tiếng Việt chưa dịch sang tiếng Pháp. | Site historique des Temples Hùng / Temple de l'Ancêtre national Lạc Long Quân / Ancien village de Hùng Lô |
| `ja` | 🟡 MEDIUM | `headings[4..6], blocks[13..15]` | Khu di tích lịch sử Đền Hùng / Đền thờ Quốc Tổ Lạc Long Quân / Làng cổ Hùng Lô | Khu di tích lịch sử Đền Hùng / thờ Quốc Tổ Lạc Long Quân祠 / cổ Hùng Lô村 | `mixed_script_untranslated` | Để nguyên tên tiếng Việt và trộn chữ Latin có dấu ('thờ Quốc Tổ Lạc Long Quân', 'cổ Hùng Lô') với Kanji. | フン王廟歴史遺跡群 / 国祖ラック・ロン・クアン祠 / フンロー古村 |
| `ko` | 🟡 MEDIUM | `headings[4..6], blocks[13..15]` | Khu di tích lịch sử Đền Hùng / Đền thờ Quốc Tổ Lạc Long Quân / Làng cổ Hùng Lô | Khu di tích lịch sử Đền Hùng / thờ Quốc Tổ Lạc Long Quân 사당 / cổ Hùng Lô 마을 | `mixed_script_untranslated` | Để nguyên tên tiếng Việt và trộn chữ Latin có dấu ('thờ...', 'cổ...') với Hangul. | 헝 사원 역사 유적지 / 국조 락롱꾸언 사당 / 흥로 고촌 |
| `zh` | 🟡 MEDIUM | `headings[4..6], blocks[13..15]` | Khu di tích lịch sử Đền Hùng / Đền thờ Quốc Tổ Lạc Long Quân / Làng cổ Hùng Lô | Khu di tích lịch sử Đền Hùng / thờ Quốc Tổ Lạc Long Quân庙 / cổ Hùng Lô村 | `mixed_script_untranslated` | Để nguyên tên tiếng Việt và trộn chữ Latin có dấu ('thờ...', 'cổ...') với chữ Hán. | 雄王庙历史遗迹区 / 国祖貉龙君庙 / 雄芦古村 |
