# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem`

- **Route:** `/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[15]` | Trung tâm Hoàng thành Thăng Long – Hà Nội được UNESCO ghi danh là Di sản thế giới từ năm 2010. | The Hoàng thành Thăng Long – Hà Nội Centre was inscribed by UNESCO as a World Heritage Site in 2010. | `mistranslation` | 'Trung tâm' ở đây là khu vực trung tâm di tích (Central Sector), không phải 'Centre' (cơ quan/trung tâm). | The Central Sector of the Imperial Citadel of Thăng Long – Hà Nội was inscribed by UNESCO... |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Trung tâm Hoàng thành Thăng Long – Hà Nội được UNESCO ghi danh là Di sản thế giới từ năm 2010. | Hoàng thành Thăng Long – Hà Nội 中心自2010年起被联合国教科文组织列入世界遗产名录。 | `mistranslation` | Dịch sai 'Trung tâm' thành '中心' và để nguyên tiếng Việt 'Hoàng thành Thăng Long – Hà Nội' dù tên chính thức là 升龙皇城中心区. | 河内升龙皇城中心区自2010年起被联合国教科文组织列入世界遗产名录。 |
| `en` | 🔵 LOW | `blocks` | Bài viết của chuyên mục Đời sống Văn hoá | (thiếu phần tử blocks[4] so với vi: 23 vs 24) | `array_mismatch` | Mảng blocks của en có 23 phần tử so với 24 của vi do thiếu câu giới thiệu chuyên mục ở blocks[4]. | Bổ sung bản dịch của 'Bài viết của chuyên mục Đời sống Văn hoá' vào blocks[4] hoặc đồng bộ cấu trúc. |
| `ja` | 🔵 LOW | `blocks` | Bài viết của chuyên mục Đời sống Văn hoá | (thiếu phần tử blocks[4] so với vi: 23 vs 24) | `array_mismatch` | Mảng blocks của ja có 23 phần tử so với 24 của vi do thiếu câu giới thiệu chuyên mục ở blocks[4]. | Bổ sung bản dịch của 'Bài viết của chuyên mục Đời sống Văn hoá' vào blocks[4] hoặc đồng bộ cấu trúc. |
| `ko` | 🔵 LOW | `blocks` | Bài viết của chuyên mục Đời sống Văn hoá | (thiếu phần tử blocks[4] so với vi: 23 vs 24) | `array_mismatch` | Mảng blocks của ko có 23 phần tử so với 24 của vi do thiếu câu giới thiệu chuyên mục ở blocks[4]. | Bổ sung bản dịch của 'Bài viết của chuyên mục Đời sống Văn hoá' vào blocks[4] hoặc đồng bộ cấu trúc. |
| `zh` | 🔵 LOW | `blocks` | Bài viết của chuyên mục Đời sống Văn hoá | (thiếu phần tử blocks[4] so với vi: 23 vs 24) | `array_mismatch` | Mảng blocks của zh có 23 phần tử so với 24 của vi do thiếu câu giới thiệu chuyên mục ở blocks[4]. | Bổ sung bản dịch của 'Bài viết của chuyên mục Đời sống Văn hoá' vào blocks[4] hoặc đồng bộ cấu trúc. |
