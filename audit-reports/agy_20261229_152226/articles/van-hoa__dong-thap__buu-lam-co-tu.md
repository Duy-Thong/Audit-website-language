# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/buu-lam-co-tu`

- **Route:** `/van-hoa/dong-thap/buu-lam-co-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/buu-lam-co-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__buu-lam-co-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/buu-lam-co-tu | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/buu-lam-co-tu | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/buu-lam-co-tu | 🟡 MEDIUM | 8 | 0 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/buu-lam-co-tu | 🟡 MEDIUM | 7 | 0 | 7 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/buu-lam-co-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/buu-lam-co-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/buu-lam-co-tu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[3]` | Ba long trụ và năm bộ bao lam trong chánh điện | Three long pillars and five sets of bao lam in the main hall | `mistranslation` | 'long trụ' (cột rồng / 龍柱) bị dịch nhầm chữ Hán-Việt 'long' thành tính từ tiếng Anh 'long' (dài); lỗi lặp lại ở blocks[5], [6], [7], [11]. | Dịch 'long trụ' thành 'dragon pillars' ở cả tiêu đề và các đoạn văn bản liên quan. |
| `de` | 🟡 MEDIUM | `description` | mang kiến trúc "Nội công ngoại quốc" đặc sắc. | weist die besondere Architektur "Innen geschlossen, außen offen" auf. | `mistranslation` | Dịch sai nghĩa thuật ngữ kiến trúc 'Nội công ngoại quốc' (hình chữ 工 ở trong, chữ 國 ở ngoài) thành 'Innen geschlossen, außen offen' (trong đóng, ngoài mở); lặp lại ở blocks[7]. | Giữ nguyên thuật ngữ kèm giải thích: '„Nội công ngoại quốc“ (Innenform 工, Außenform 國)'. |
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Bửu Lâm - Chùa Tổ | Bửu Lâm - Chùa Tổ Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Bửu Lâm - Chùa Tổ' \| Thực tế='Bửu Lâm - Chùa Tổ Pagoda' \| Chuẩn H1='Buu Lam Pagoda - Ancestral Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền Pagoda' \| Chuẩn H1='Hung Thien Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Liên Hoa | Liên Hoa Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Liên Hoa' \| Thực tế='Liên Hoa Pagoda' \| Chuẩn H1='Lien Hoa Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[8]` | Đáng chú ý nhất là các mảng chạm Cửu long tranh châu và mẫu đơn – chim trĩ | Most notable are the carvings of Cửu long tranh châu and mẫu đơn – chim trĩ | `vi_leftover` | Sót nguyên cụm từ tiếng Việt 'Cửu long tranh châu' và 'mẫu đơn – chim trĩ' chưa dịch giữa câu tiếng Anh. | Dịch thành 'Nine Dragons vying for the pearl and peony – pheasant'. |
| `es` | 🟡 MEDIUM | `blocks[17]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[7]` | gồm ba phần chính: tiền đường, chánh điện và hậu tổ. | y consta de tres partes principales: tiền đường, chánh điện y hậu tổ. | `vi_leftover` | Sót nguyên các từ tiếng Việt 'tiền đường, chánh điện, hậu tổ' chưa dịch giữa câu tiếng Tây Ban Nha. | Dịch thành 'vestíbulo (tiền đường), sala principal (chánh điện) y sala ancestral (hậu tổ)'. |
| `es` | 🟡 MEDIUM | `blocks[8]` | Đáng chú ý nhất là các mảng chạm Cửu long tranh châu và mẫu đơn – chim trĩ | Lo más notable son los paneles tallados de Cửu long tranh châu y mẫu đơn – chim trĩ | `vi_leftover` | Sót nguyên cụm từ tiếng Việt 'Cửu long tranh châu' và 'mẫu đơn – chim trĩ' chưa dịch giữa câu tiếng Tây Ban Nha. | Dịch thành 'Nueve Dragones disputándose la perla y peonía – faisán'. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Bửu Lâm - Chùa Tổ | Bửu Lâm - Chùa Tổ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bửu, Tổ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Bửu Lâm - Chùa Tổ | Bửu Lâm - Chùa Tổ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Bửu Lâm - Chùa Tổ' \| Thực tế='Bửu Lâm - Chùa Tổ寺' \| Chuẩn H1='ブウ林寺 - 祖寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng, Thiền寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền寺' \| Chuẩn H1='フン・ティエン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Liên Hoa | Liên Hoa寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Liên Hoa' \| Thực tế='Liên Hoa寺' \| Chuẩn H1='蓮華寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `description` | mang kiến trúc "Nội công ngoại quốc" đặc sắc. | 「内功外郭」様式の独特な建築を有しています。 | `cultural_term` | Kiến trúc 'Nội công ngoại quốc' (內工外國) bị viết nhầm chữ Hán thành '内功外郭'; lặp lại ở blocks[7]. | Sửa '内功外郭' thành '内工外国'. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Bửu Lâm - Chùa Tổ | Bửu Lâm - Chùa Tổ 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bửu, Tổ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Bửu Lâm - Chùa Tổ | Bửu Lâm - Chùa Tổ 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Bửu Lâm - Chùa Tổ' \| Thực tế='Bửu Lâm - Chùa Tổ 사찰' \| Chuẩn H1='부우럼 사찰 - 조사 사찰' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng, Thiền) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền 사찰' \| Chuẩn H1='흥티엔 사찰' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Liên Hoa | Liên Hoa 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Liên Hoa' \| Thực tế='Liên Hoa 사찰' \| Chuẩn H1='리엔호아 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Thanh Lương | 타인르엉 사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='타인르엉 사' \| Chuẩn H1='타인르엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `description` | mang kiến trúc "Nội công ngoại quốc" đặc sắc. | '내궁외국' 양식의 독특한 건축으로 유명합니다. | `cultural_term` | Kiến trúc 'Nội công ngoại quốc' (內工外國) bị phiên âm Hán-Hàn nhầm '工' (공) thành '宮' (궁 -> 내궁외국); lặp lại ở blocks[7]. | Sửa '내궁외국' thành '내공외국'. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Bửu Lâm - Chùa Tổ | Bửu Lâm - Chùa Tổ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bửu, Tổ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Bửu Lâm - Chùa Tổ | Bửu Lâm - Chùa Tổ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Bửu Lâm - Chùa Tổ' \| Thực tế='Bửu Lâm - Chùa Tổ寺' \| Chuẩn H1='宝林寺 - 祖寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng, Thiền寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền寺' \| Chuẩn H1='兴禅寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Liên Hoa | Liên Hoa寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Liên Hoa' \| Thực tế='Liên Hoa寺' \| Chuẩn H1='莲华寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Thanh Lương | 清涼寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='清涼寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `description` | mang kiến trúc "Nội công ngoại quốc" đặc sắc. | 具有独特的“内宫外国”建筑风格。 | `cultural_term` | Kiến trúc chữ 'Nội công ngoại quốc' (內工外國 - trong hình chữ Công 工, ngoài hình chữ Quốc 國) bị viết nhầm thành '内宫外国' (cung điện); lặp lại ở blocks[7]. | Sửa '内宫外国' thành '内工外国'. |
| `ja` | 🔵 LOW | `title` | Bửu Lâm Cổ Tự - Đồng Tháp \| Deep Culture | ブウ・ラム古寺 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bửu Lâm Cổ Tự - Đồng Tháp \| Deep Culture | 부우럼 고사 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
