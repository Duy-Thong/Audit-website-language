# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/chua-luong`

- **Route:** `/van-hoa/ninh-binh/chua-luong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/chua-luong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__chua-luong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/chua-luong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/chua-luong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/chua-luong | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/chua-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/chua-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[9], blocks[10]` | Cầu Ngói chợ Lương và Đền thờ Thủy tổ | ロイ橋（カウ・ゴイ・チョ・ルオン）、水祖祠 | `mistranslation` | 'Cầu Ngói' (Cầu mái ngói/瓦橋) bị dịch sai thành 'ロイ橋', và 'Thủy tổ' (始祖) bị dịch nhầm thành '水祖' (tổ nước). | ルオン市場の瓦橋（カウ・ゴイ・チョ・ルオン）、始祖祠 |
| `ko` | 🟠 HIGH | `blocks[8]` | cặp cây muỗm cổ thụ được công nhận là Cây di sản Việt Nam | 베트남 유산 나무로 인정된 한 쌍의 고목 멍게나무가 남아 있어 | `mistranslation` | 'cây muỗm' bị dịch sai hoàn toàn thành '멍게나무' ('멍게' là con hải sâm/hải tiêu trong tiếng Hàn). | 고목 무엄나무 (또는 야생 망고나무) |
| `zh` | 🟠 HIGH | `blocks[9], blocks[10]` | đời sống văn hóa của cư dân Hải Hậu / vùng Quần Anh – Hải Hậu | 海域居民的文化生活 / 群英—海域地区 | `proper_noun_error` | Tên địa danh 'Hải Hậu' (海后) bị dịch nhầm nghĩa thành '海域' (hải vực/vùng biển). | 海后居民 / 群英—海后地区 |
| `es` | 🟡 MEDIUM | `blocks[8]` | cặp cây muỗm cổ thụ | un par de árboles de mangostán centenarios | `mistranslation` | 'cây muỗm' (cùng họ xoài) bị dịch nhầm thành 'mangostán' (cây măng cụt). | un par de árboles centenarios de muỗm (mango silvestre) |
| `ko` | 🟡 MEDIUM | `description, blocks[4], blocks[10]` | xã Hải Anh, tỉnh Ninh Bình | 닌빈성 하이안社 | `mixed_script` | Trộn chữ Hán '社' vào giữa câu tiếng Hàn ('하이안社'). | 하이안 면 (또는 하이안 사) |
| `zh` | 🔵 LOW | `blocks[8]` | cặp cây muỗm cổ thụ | 一对古树（muỗm树） | `untranslated_term` | Để sót từ tiếng Việt chữ Latin 'muỗm' trong câu tiếng Trung. | 一对古老的杧果属古树 |
