# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/den-thuong-bong-lai`

- **Route:** `/van-hoa/phu-tho/den-thuong-bong-lai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/den-thuong-bong-lai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__den-thuong-bong-lai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-thuong-bong-lai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/den-thuong-bong-lai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/den-thuong-bong-lai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/den-thuong-bong-lai | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-thuong-bong-lai | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/den-thuong-bong-lai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/den-thuong-bong-lai | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings, blocks` | 12 headings / 21 blocks (8 địa điểm gần đây) | 7 headings / 16 blocks (chỉ có 3 địa điểm gần đây) | `array_length_mismatch` | Thiếu 5 địa điểm gần đây cuối cùng trong cả headings và blocks: Đền Lăng Sương, Chùa Tây Phương, Làng cổ Sơn Vi, Chùa Thầy, Làng Ước Lễ. | Bổ sung đủ 5 địa điểm gần đây còn thiếu vào headings và blocks. |
| `zh` | 🟠 HIGH | `description, blocks[5], blocks[6], blocks[9]` | Cô Đôi Thượng Ngàn | 两位上元圣女 | `cultural_term_mistranslation` | 'Cô Đôi Thượng Ngàn' là một vị thánh cô (Đệ nhị Thượng Ngàn), không phải 'hai vị' (两位), và 'Thượng Ngàn' bị dịch nhầm thành '上元' (Thượng Nguyên). | 上千双圣姑（或高对上千仙娘） |
| `ja` | 🟡 MEDIUM | `headings[4..6], blocks[13..15]` | Chùa Khánh / Động Tiên Phi / Hang Xóm Trại | Khánh寺 / Tiên Phi洞窟 / Xóm Trại洞窟 | `mixed_script_untranslated` | Tên địa danh tiếng Việt có dấu trộn lẫn với chữ Hán (寺, 洞窟) trong phần Địa điểm gần đây. | カイン寺 / ティエンフィ洞窟 / ソムチャイ洞窟 |
| `ko` | 🟡 MEDIUM | `headings[4..6], blocks[13..15]` | Chùa Khánh / Động Tiên Phi / Hang Xóm Trại | Khánh 사찰 / Tiên Phi 동굴 / Xóm Trại 동굴 | `mixed_script_untranslated` | Tên địa danh tiếng Việt có dấu trộn lẫn với Hangul trong phần Địa điểm gần đây. | 카인 사찰 / 티엔피 동굴 / 솜짜이 동굴 |
| `zh` | 🟡 MEDIUM | `headings[4..6], blocks[13..15]` | Chùa Khánh / Động Tiên Phi / Hang Xóm Trại | Khánh寺 / Tiên Phi洞 / Xóm Trại洞 | `mixed_script_untranslated` | Tên địa danh tiếng Việt có dấu trộn lẫn với chữ Hán (寺, 洞) trong phần Địa điểm gần đây. | 庆寺 / 仙飞洞 / 村寨洞 |
