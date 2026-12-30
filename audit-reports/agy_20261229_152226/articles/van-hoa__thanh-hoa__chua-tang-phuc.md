# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-tang-phuc`

- **Route:** `/van-hoa/thanh-hoa/chua-tang-phuc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-tang-phuc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-tang-phuc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-tang-phuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-tang-phuc | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-tang-phuc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-tang-phuc | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-tang-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-tang-phuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-tang-phuc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[15], blocks[24]` | Chùa Thanh Hà | 清化寺 | `wrong_entity_name` | Dịch sai tên chùa: 'Chùa Thanh Hà' bị dịch nhầm thành '清化寺' (Chùa Thanh Hóa). | Sửa thành '清河寺'. |
| `de` | 🟡 MEDIUM | `blocks[11]` | Chùa hiện còn lưu giữ bia đá cổ | Die Pagode bewahrt noch einen alten Steinstele sowie einige Gegenstände | `grammar_error` | Sai giống ngữ pháp tiếng Đức: danh từ 'Stele' là giống cái (die Stele), nhưng lại chia mạo từ giống đực 'einen alten Steinstele'. | Sửa 'einen alten Steinstele' thành 'eine alte Steinstele'. |
| `en` | 🟡 MEDIUM | `blocks[10]` | mái lợp ngói mũi hài và các chi tiết kiến trúc truyền thống. | roofs covered with yin-yang tiles, and traditional architectural details. | `cultural_mistranslation` | Dịch sai loại ngói: 'ngói mũi hài' (shoe-tip tiles) bị dịch thành 'yin-yang tiles' (ngói âm dương). | Sửa thành 'mũi hài tiles' hoặc 'traditional curved-tip tiles'. |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Đền Bà Triệu / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | Bà Triệu祠 / Sùng Nghiêm寺 / Trúc Lâm Hàm Rồng禅寺 | `mixed_script_untranslated` | Tên địa danh lân cận còn sót tiếng Việt có dấu ghép với hậu tố chữ Hán (祠, 寺, 禅寺). | Phiên âm sang katakana: バー・チュウ祠 / スンギエム寺 / チュック・ラム・ハムロン禅院. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | được kết cấu bằng hệ khung gỗ lim | 자단목 목재 골조, 암막새 기와 지붕, 전통 건축 세부 요소로 이루어져 있습니다. | `mistranslation` | Dịch sai loại gỗ: 'gỗ lim' (ironwood / 철목) bị dịch thành '자단목' (gỗ tử đàn / rosewood). | Sửa '자단목' thành '철목(lim 나무)' hoặc '림 목재'. |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Đền Bà Triệu / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | Bà Triệu 사당 / Sùng Nghiêm 사찰 / Trúc Lâm Hàm Rồng 선사 | `leftover_vietnamese` | Tên địa danh lân cận còn sót tiếng Việt có dấu ghép với danh từ tiếng Hàn (사당, 사찰, 선사). | Phiên âm sang Hangul: 바찌에우 사당 / 숭응이엠 사찰 / 쭉럼 함롱 선원. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | mái lợp ngói mũi hài và các chi tiết kiến trúc truyền thống. | 采用格木框架结构，阴阳瓦屋顶及传统建筑细节。 | `cultural_mistranslation` | Dịch sai loại ngói: 'ngói mũi hài' bị dịch thành '阴阳瓦' (ngói âm dương). | Sửa '阴阳瓦' thành '鞋头瓦' (hoặc '鱼尾瓦' như bài Sùng Nghiêm). |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Đền Bà Triệu / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | Bà Triệu庙 / Sùng Nghiêm寺 / Trúc Lâm Hàm Rồng禅院 | `mixed_script_untranslated` | Tên địa danh lân cận còn sót tiếng Việt có dấu ghép với chữ Hán (庙, 寺, 禅院). | Dịch sang Hán-Việt: 赵夫人庙 / 崇严寺 / 竹林含龙禅院. |
| `ja` | 🔵 LOW | `description` | thuộc vùng đất giàu truyền thống Hậu Lộc. | 後ロックの伝統豊かな地に属する、穏やかな仏教古刹。 | `mixed_script_transliteration` | Tên địa danh 'Hậu Lộc' bị ghép chữ Hán '後' với katakana 'ロック' tạo cách viết nửa Hán nửa phiên âm. | Phiên âm thống nhất sang katakana 'ハウロック' (hoặc Hán-Nhật '厚禄'). |
