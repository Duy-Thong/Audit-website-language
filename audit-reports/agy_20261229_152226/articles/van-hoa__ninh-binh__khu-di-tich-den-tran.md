# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/khu-di-tich-den-tran`

- **Route:** `/van-hoa/ninh-binh/khu-di-tich-den-tran`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/khu-di-tich-den-tran
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__khu-di-tich-den-tran.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/khu-di-tich-den-tran | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/khu-di-tich-den-tran | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/khu-di-tich-den-tran | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/khu-di-tich-den-tran | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/khu-di-tich-den-tran | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/khu-di-tich-den-tran | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/khu-di-tich-den-tran | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[6]` | ...năm 1694, dưới niên hiệu Chính Hòa đời Lê Hy Tông... | ...1694年、黎朝ヒエントン帝の正和年号の下で... | `historical_name_error` | Phiên âm sai tên vua 'Lê Hy Tông' (黎熙宗) thành 'ヒエントン' (Hiển Tông). | 黎朝ヒートン（熙宗）帝 |
| `zh` | 🟠 HIGH | `blocks[7]` | ...tưởng niệm vị danh tướng có vai trò đặc biệt quan trọng... | ...以纪念这位在13世纪抗元—蒙战争中具有特别重要作用的名称。 | `mistranslation` | Dịch nhầm 'vị danh tướng' thành '名称' (tên gọi) thay vì '名将'. | 名将 |
| `zh` | 🟡 MEDIUM | `blocks[5], blocks[9]` | ...nghi môn, giải vũ và các công trình phụ trợ. | ...仪门、解武和辅助工程体系。 | `cultural_term_mistranslation` | Thuật ngữ kiến trúc 'giải vũ' bị viết nhầm thành '解武' (đúng là 解宇 hoặc 廊庑). | 解宇（或廊庑） |
| `zh` | 🟡 MEDIUM | `headings[10], blocks[20]` | Chùa Keo Hành Thiện | 行善科寺 | `proper_name_error` | Dịch sai tên 'Chùa Keo' thành '科寺' (trong khi Chùa Keo Thái Bình ở mục ngay trên dịch là '胶寺'). | 行善胶寺 |
| `de` | 🔵 LOW | `blocks[4]` | ...được xếp hạng Di tích quốc gia đặc biệt năm 2012. | ...im Jahr 2012 als nationales Sondendenkmal eingestuft. | `spelling_error` | Lỗi chính tả tiếng Đức 'Sondendenkmal' thay vì 'Sonderdenkmal'. | Sonderdenkmal |
