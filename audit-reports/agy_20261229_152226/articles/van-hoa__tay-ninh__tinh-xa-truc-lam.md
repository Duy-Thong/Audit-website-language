# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/tinh-xa-truc-lam`

- **Route:** `/van-hoa/tay-ninh/tinh-xa-truc-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/tinh-xa-truc-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__tinh-xa-truc-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/tinh-xa-truc-lam | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/tinh-xa-truc-lam | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/tinh-xa-truc-lam | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/tinh-xa-truc-lam | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/tinh-xa-truc-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/tinh-xa-truc-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/tinh-xa-truc-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[7]` | tại xã Thạnh Tây, huyện Tân Biên | in Thanh Nam Commune, Tan Bien District | `PLACE_NAME` | Dịch sai tên xã: bản gốc là 'xã Thạnh Tây', nhưng bản tiếng Anh dịch nhầm thành 'Thanh Nam Commune'. | in Thanh Tay Commune, Tan Bien District |
| `de` | 🟡 MEDIUM | `headings[7], blocks[14]` | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | `UNTRANSLATED` | Cụm tên địa điểm liên quan dài chưa được dịch sang tiếng Đức. | Historische Gedenkstätte des Zentralbüros für Südvietnam |
| `en` | 🟡 MEDIUM | `headings[7], blocks[14]` | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | `UNTRANSLATED` | Cụm tên địa điểm liên quan dài chưa được dịch sang tiếng Anh. | Central Office for South Vietnam Historical Relic Site |
| `es` | 🟡 MEDIUM | `headings[7], blocks[14]` | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | `UNTRANSLATED` | Cụm tên địa điểm liên quan dài chưa được dịch sang tiếng Tây Ban Nha. | Sitio histórico de la Base de la Oficina Central para Vietnam del Sur |
| `fr` | 🟡 MEDIUM | `headings[7], blocks[14]` | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | `UNTRANSLATED` | Cụm tên địa điểm liên quan dài chưa được dịch sang tiếng Pháp. | Site historique de la base du Bureau central du Sud-Vietnam |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | `UNTRANSLATED` | Tên địa điểm liên quan vẫn giữ nguyên tiếng Việt có dấu trong bản tiếng Nhật. | 南部中央局根拠地歴史遺跡地区 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Núi Bà Đen | Bà Đen山 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Bà Đen) với chữ Hán tiếng Nhật (山). | バー・デン山 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Quan Âm Tự | Quan Âm Tự | `UNTRANSLATED` | Tên địa điểm liên quan vẫn giữ nguyên tiếng Việt có dấu trong bản tiếng Nhật. | 観音寺 |
| `ko` | 🟡 MEDIUM | `headings[14], blocks[21]` | Tòa Thánh Tây Ninh | 떠이닌 성당 | `CULTURAL_TERM` | '성당' là nhà thờ Công giáo, dùng để dịch Tòa Thánh Cao Đài Tây Ninh là sai thuật ngữ tôn giáo. | 떠이닌 성좌 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | `UNTRANSLATED` | Tên địa điểm liên quan vẫn giữ nguyên tiếng Việt có dấu trong bản tiếng Hàn. | 남부 중앙국 근거지 역사 유적지 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Núi Bà Đen | Bà Đen산 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Bà Đen) với tiếng Hàn (산). | 바덴산 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Quan Âm Tự | Quan Âm Tự | `UNTRANSLATED` | Tên địa điểm liên quan vẫn giữ nguyên tiếng Việt có dấu trong bản tiếng Hàn. | 관음사 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam | `UNTRANSLATED` | Tên địa điểm liên quan vẫn giữ nguyên tiếng Việt có dấu trong bản tiếng Trung. | 南方中央局根据地历史遗迹区 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Núi Bà Đen | Bà Đen山 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Bà Đen) với chữ Hán (山). | 黑婆山 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Quan Âm Tự | Quan Âm Tự | `UNTRANSLATED` | Tên địa điểm liên quan vẫn giữ nguyên tiếng Việt có dấu trong bản tiếng Trung. | 观音寺 |
