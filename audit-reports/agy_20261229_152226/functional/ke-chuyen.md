# Báo cáo Audit Trang Chức Năng — `/ke-chuyen`

- **Route:** `/ke-chuyen`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/ke-chuyen
- **Nguồn dữ liệu:** `data/functional/by-slug/ke-chuyen.json`
- **Người đánh giá:** AGY (Giai đoạn 2 — Functional)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | CRITICAL | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/ke-chuyen | 🔴 CRITICAL | 4 | 4 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/ke-chuyen | 🔴 CRITICAL | 4 | 4 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/ke-chuyen | 🔴 CRITICAL | 4 | 4 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/ke-chuyen | 🔴 CRITICAL | 4 | 4 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/ke-chuyen | 🔴 CRITICAL | 4 | 4 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/ke-chuyen | 🔴 CRITICAL | 4 | 4 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/ke-chuyen | 🔴 CRITICAL | 4 | 4 | 0 | 0 | 0 |

## Chi tiết lỗi cần rà soát

| Locale | Mức độ | Trường (`field`) | Nguồn / Vị trí sửa | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de`, `en`, `es`, `fr`, `ja`, `ko`, `zh` | 🔴 CRITICAL | `blocks[1]` | CMS / API bài viết (`/ke-chuyen`) | Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời | Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời | `untranslated` | Chưa dịch sang các ngôn ngữ này. **→ Gợi ý:** Dịch nội dung `blocks[1]` sang ngôn ngữ đích |
| `de` | 🔴 CRITICAL | `blocks[3..8]` | CMS / API bài viết (`/ke-chuyen`) | Từ mái đình đến tình làng ở miền quê Bắc Bộ; Quan niệm về “An cư lạc nghiệp”; Mùa nào thức nấy... (6 tiêu đề bài viết) | 6 tiêu đề bài viết trong danh sách mới nhất vẫn là tiếng Việt (chỉ dịch nhãn chuyên mục & ngày). | `untranslated` | 6 tiêu đề bài viết mới nhất chưa dịch sang DE. **→ Gợi ý:** Dịch cả 6 tiêu đề bài viết sang German (Deutsch). |
| `de`, `en`, `es`, `fr`, `ja`, `ko`, `zh` | 🔴 CRITICAL | `h1` | CMS / API bài viết (`/ke-chuyen`) | Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời | Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời | `untranslated` | Chưa dịch sang các ngôn ngữ này. **→ Gợi ý:** Dịch nội dung `h1` sang ngôn ngữ đích |
| `de`, `en`, `es`, `fr`, `ja`, `ko`, `zh` | 🔴 CRITICAL | `headings[0]` | CMS / API bài viết (`/ke-chuyen`) | Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời | Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời | `untranslated` | Chưa dịch sang các ngôn ngữ này. **→ Gợi ý:** Dịch nội dung `headings[0]` sang ngôn ngữ đích |
| `en` | 🔴 CRITICAL | `blocks[3..8]` | CMS / API bài viết (`/ke-chuyen`) | Từ mái đình đến tình làng ở miền quê Bắc Bộ; Quan niệm về “An cư lạc nghiệp”; Mùa nào thức nấy... (6 tiêu đề bài viết) | 6 tiêu đề bài viết trong danh sách mới nhất vẫn là tiếng Việt (chỉ dịch nhãn chuyên mục & ngày). | `untranslated` | 6 tiêu đề bài viết mới nhất chưa dịch sang EN. **→ Gợi ý:** Dịch cả 6 tiêu đề bài viết sang English. |
| `es` | 🔴 CRITICAL | `blocks[3..8]` | CMS / API bài viết (`/ke-chuyen`) | Từ mái đình đến tình làng ở miền quê Bắc Bộ; Quan niệm về “An cư lạc nghiệp”; Mùa nào thức nấy... (6 tiêu đề bài viết) | 6 tiêu đề bài viết trong danh sách mới nhất vẫn là tiếng Việt (chỉ dịch nhãn chuyên mục & ngày). | `untranslated` | 6 tiêu đề bài viết mới nhất chưa dịch sang ES. **→ Gợi ý:** Dịch cả 6 tiêu đề bài viết sang Spanish (Español). |
| `fr` | 🔴 CRITICAL | `blocks[3..8]` | CMS / API bài viết (`/ke-chuyen`) | Từ mái đình đến tình làng ở miền quê Bắc Bộ; Quan niệm về “An cư lạc nghiệp”; Mùa nào thức nấy... (6 tiêu đề bài viết) | 6 tiêu đề bài viết trong danh sách mới nhất vẫn là tiếng Việt (chỉ dịch nhãn chuyên mục & ngày). | `untranslated` | 6 tiêu đề bài viết mới nhất chưa dịch sang FR. **→ Gợi ý:** Dịch cả 6 tiêu đề bài viết sang French (Français). |
| `ja` | 🔴 CRITICAL | `blocks[3..8]` | CMS / API bài viết (`/ke-chuyen`) | Từ mái đình đến tình làng ở miền quê Bắc Bộ; Quan niệm về “An cư lạc nghiệp”; Mùa nào thức nấy... (6 tiêu đề bài viết) | 6 tiêu đề bài viết trong danh sách mới nhất vẫn là tiếng Việt (chỉ dịch nhãn chuyên mục & ngày). | `untranslated` | 6 tiêu đề bài viết mới nhất chưa dịch sang JA. **→ Gợi ý:** Dịch cả 6 tiêu đề bài viết sang Japanese (日本語). |
| `ko` | 🔴 CRITICAL | `blocks[3..8]` | CMS / API bài viết (`/ke-chuyen`) | Từ mái đình đến tình làng ở miền quê Bắc Bộ; Quan niệm về “An cư lạc nghiệp”; Mùa nào thức nấy... (6 tiêu đề bài viết) | 6 tiêu đề bài viết trong danh sách mới nhất vẫn là tiếng Việt (chỉ dịch nhãn chuyên mục & ngày). | `untranslated` | 6 tiêu đề bài viết mới nhất chưa dịch sang KO. **→ Gợi ý:** Dịch cả 6 tiêu đề bài viết sang Korean (한국어). |
| `zh` | 🔴 CRITICAL | `blocks[3..8]` | CMS / API bài viết (`/ke-chuyen`) | Từ mái đình đến tình làng ở miền quê Bắc Bộ; Quan niệm về “An cư lạc nghiệp”; Mùa nào thức nấy... (6 tiêu đề bài viết) | 6 tiêu đề bài viết trong danh sách mới nhất vẫn là tiếng Việt (chỉ dịch nhãn chuyên mục & ngày). | `untranslated` | 6 tiêu đề bài viết mới nhất chưa dịch sang ZH. **→ Gợi ý:** Dịch cả 6 tiêu đề bài viết sang Chinese Simplified (中文). |
