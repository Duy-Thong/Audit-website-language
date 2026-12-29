# Báo cáo Audit Đa ngôn ngữ: 5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam - Toàn quốc | Deep Culture

- **Route gốc**: `/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:01:12
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | `full_article` | Toàn quốc / | 5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (14/15 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **ES** | `/es/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | `full_article` | Toàn quốc / | 5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (14/16 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ES). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Spanish (Español). |
| **FR** | `/fr/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | `full_article` | Toàn quốc / | 5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (14/16 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch FR). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang French (Français). |
| **EN** | `/en/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | `block[14]` | Phú Quốc (An Giang) có khí hậu nhiệt đới | Phú Quốc (An Giang) has a tropical climate | 🟠 HIGH | `mistranslated` | Phú Quốc thuộc tỉnh Kiên Giang, không phải An Giang. **→ Gợi ý:** Phú Quốc (Kiên Giang) has a tropical climate |
| **JA** | `/ja/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | `block[14]` | Phú Quốc (An Giang) | Phú Quốc（An Giang） | 🟠 HIGH | `mistranslated` | Phú Quốc thuộc tỉnh Kiên Giang, không phải An Giang. **→ Gợi ý:** Phú Quốc（Kiên Giang） |
| **KO** | `/ko/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | `block[14]` | 푸꾸옥(An Giang) | 푸꾸옥(An Giang) | 🟠 HIGH | `mistranslated` | Phú Quốc thuộc tỉnh Kiên Giang, không phải An Giang. **→ Gợi ý:** 푸꾸옥(Kiên Giang) |
| **ZH** | `/zh/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam` | `block[14]` | Phú Quốc (An Giang) | Phú Quốc（An Giang） | 🟠 HIGH | `mistranslated` | Phú Quốc thuộc tỉnh Kiên Giang, không phải An Giang. **→ Gợi ý:** Phú Quốc（Kiên Giang） |
