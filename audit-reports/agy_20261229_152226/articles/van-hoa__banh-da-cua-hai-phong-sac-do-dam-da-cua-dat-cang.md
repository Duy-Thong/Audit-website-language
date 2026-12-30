# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang`

- **Route:** `/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[15]` | rủ đi ăn bánh đa cua cùng nem cua bể | 게 국수와 바다게 완자를 함께 먹으러 데려가 | `cultural_term_error` | Dịch nhầm 'nem cua bể' thành '바다게 완자' (thịt viên cua biển). | 게 국수와 바다게 튀김만두(넴 꾸어 베)를 함께 먹으러 |
| `ko` | 🟡 MEDIUM | `headings[4]` | Ký ức đô thị, kỷ lục và hành trình giữ nghề | 도시의 기억, 기록, 그리고 직업을 지키는 여정 | `unnatural_phrasing` | Dịch 'nghề' (nghề truyền thống) thành '직업' (việc làm). | 도시의 기억, 기록, 그리고 전통을 지키는 여정 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Sợi bánh đa nâu đỏ, gạch cua vàng óng, rau muống xanh mướt cùng hành phi thơm lừng làm nên bát bánh đa cua Hải Phòng rực | 棕红色的宽粉、金黄的蟹膏、翠绿的空心菜与香气扑鼻的炸葱，共同成就了一碗色彩绚烂的海防蟹肉宽粉。这道美食与黎真坊的Dư Hàng Kênh地区紧密相连，既是日常的吃食，也是海港人向远近朋友介绍家乡时寄托的一份自豪。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (棕红色的宽粉、金黄的蟹膏、翠绿的空心菜与香气扑鼻的炸葱，共同成就了一碗色彩绚烂的海防蟹肉宽粉。这道美食与黎真坊的Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Làm nên sợi bánh ấy phải kể đến vùng Dư Hàng Kênh, trước thuộc quận Lê Chân, nay thuộc phường Lê Chân, được biết đến là | 成就这宽粉的，不能不提Dư Hàng Kênh地区，此地原属黎真郡，今属黎真坊，是海防最重要的红宽粉产地之一。粉坊近在咫尺，食肆就在旁边，制粉的手艺与品尝的乐趣就这样交织在一起，形成了难以混淆的独特风貌。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (成就这宽粉的，不能不提Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
