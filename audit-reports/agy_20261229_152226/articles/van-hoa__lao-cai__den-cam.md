# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-cam`

- **Route:** `/van-hoa/lao-cai/den-cam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-cam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-cam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-cam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-cam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-cam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-cam | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-cam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-cam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-cam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[11]` | gồm Đại điện, hậu cung, Tả vu, Hữu vu, lầu Cô, lầu Cậu cùng các công trình phụ trợ. | 大電、後宮、左廡、右廡、コーの楼、カウの楼、および付属施設を含む。 | `mistranslation` | Lỗi sai chữ Hán nghiêm trọng: 'Đại điện' (大殿 - điện chính) bị viết nhầm thành '大電' (điện lực/sấm sét). | 大殿、後宮、左廡、右廡、コーの楼、カウの楼、および付属施設を含む。 |
| `zh` | 🟠 HIGH | `blocks[5]` | giữa tục thờ rừng của người Giáy với tín ngưỡng thờ Mẫu Tam phủ, Tứ phủ của người Việt. | 在于岱依族（Giáy）的森林崇拜与京族的三府、四府母神信仰之间的交融。 | `cultural_term` | '岱依族' là tên tiếng Trung của dân tộc Tày, không phải người Giáy (lặp lại ở headings[4], blocks[7], blocks[10], blocks[13]). | 在于热依族（Giáy）的森林崇拜与京族的三府、四府母神信仰之间的交融。 |
| `de` | 🟡 MEDIUM | `blocks[11]` | gồm Đại điện, hậu cung, Tả vu, Hữu vu, lầu Cô, lầu Cậu cùng các công trình phụ trợ. | bestehend aus Đại điện, hậu cung, Tả vu, Hữu vu, Cô-Turm, Cậu-Turm und weiteren Nebengebäuden. | `untranslated_fragment` | Sót nhiều thuật ngữ kiến trúc tiếng Việt (Đại điện, hậu cung, Tả vu, Hữu vu) chưa dịch trong câu tiếng Đức. | bestehend aus Haupthalle, hinterem Heiligtum, linkem und rechtem Seitenflügel, Cô-Pavillon, Cậu-Pavillon... |
| `es` | 🟡 MEDIUM | `blocks[11]` | gồm Đại điện, hậu cung, Tả vu, Hữu vu, lầu Cô, lầu Cậu cùng các công trình phụ trợ. | que incluye el Đại điện, el hậu cung, el Tả vu, el Hữu vu, el lầu Cô, el lầu Cậu y otras estructuras auxiliares. | `untranslated_fragment` | Sót toàn bộ thuật ngữ kiến trúc tiếng Việt (Đại điện, hậu cung, Tả vu, Hữu vu, lầu Cô, lầu Cậu) chưa dịch trong câu tiếng Tây Ban Nha. | que incluye el salón principal, el santuario posterior, las alas izquierda y derecha, los pabellones Cô y Cậu... |
| `fr` | 🟡 MEDIUM | `blocks[11]` | gồm Đại điện, hậu cung, Tả vu, Hữu vu, lầu Cô, lầu Cậu cùng các công trình phụ trợ. | comprenant le Đại điện, le hậu cung, le Tả vu, le Hữu vu, la tour Cô, la tour Cậu et d'autres ouvrages annexes. | `untranslated_fragment` | Sót nhiều thuật ngữ kiến trúc tiếng Việt (Đại điện, hậu cung, Tả vu, Hữu vu) chưa dịch trong câu tiếng Pháp. | comprenant le grand sanctuaire, le sanctuaire arrière, les ailes gauche et droite, le pavillon Cô, le pavillon Cậu... |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Đền Cấm Lào Cai nằm tại thôn Soi Mười xã Vạn Hòa (nay là phường Lào Cai, tỉnh Lào Cai) là di tích gắn với lịch sử vùng b | 老街禁祠位于万和乡（今老街省老街坊）Soi Mười村，是一处与边境历史及当地社区信仰生活紧密相连的遗迹。禁祠的特别之处在于岱依族（Giáy）的森林崇拜与京族的三府、四府母神信仰之间的交融。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Mười村，是一处与边境历史及当地社区信仰生活紧密相连的遗迹。禁祠的特别之处在于岱依族的森林崇拜与京族的三府、四府母神信仰之间的交融。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `en` | 🔵 LOW | `blocks[11]` | gồm Đại điện, hậu cung, Tả vu, Hữu vu, lầu Cô, lầu Cậu cùng các công trình phụ trợ. | including the Main Hall, the rear palace, the Left and Right corridors, the lầu Cô, lầu Cậu, and auxiliary structures. | `untranslated_fragment` | Sót cụm từ tiếng Việt 'lầu Cô, lầu Cậu' chưa được dịch hoặc giải thích trong câu tiếng Anh. | including the Main Hall, the rear palace, the Left and Right corridors, the Cô and Cậu pavilions... |
| `ko` | 🔵 LOW | `blocks[5]` | tín ngưỡng thờ Mẫu Tam phủ, Tứ phủ của người Việt. | 베트남인의 삼부 사원, 사부 사원 마우 숭배 신앙이 교차한다는 것입니다. | `cultural_term` | 'Tam phủ, Tứ phủ' là ba/bốn miền vũ trụ trong Đạo Mẫu, dịch thành '삼부 사원, 사부 사원' (đền/chùa Tam phủ, Tứ phủ) làm lệch nghĩa. | 베트남인의 삼부·사부 마우 숭배 신앙이 교차한다는 것입니다. |
