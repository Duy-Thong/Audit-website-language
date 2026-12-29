# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep`

- **Route:** `/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[4]` | gợi nhắc mỗi người gìn giữ bản sắc | 공동체 안에서 아름다운 삶의 방식을 키워나가도록每个人에게 상기시키는 계기이다 | `mixed_script` | Trộn chữ Hán giản thể '每个人' vào giữa câu tiếng Hàn (lặp lại ở blocks[16]). | Thay '每个人에게' thành '모든 사람에게' hoặc '각자에게'. |
| `de` | 🔵 LOW | `blocks` | 23 blocks | blocks has 24 items vs 23 in vi (added fallback notice at blocks[5]) | `array_mismatch` | blocks có thêm thông báo chưa có bản dịch đầy đủ ở blocks[5] nên có 24 phần tử so với 23 của vi. | Dịch đầy đủ bài viết và gỡ thông báo fallback ở blocks[5]. |
| `en` | 🔵 LOW | `blocks` | Bài viết của chuyên mục Đời sống Văn hoá | blocks has 22 items vs 23 in vi (missing vi.blocks[4] category tagline) | `array_mismatch` | blocks thiếu dòng chú thích chuyên mục vi.blocks[4] ('Bài viết của chuyên mục Đời sống Văn hoá') nên có 22 phần tử so với 23 của vi. | Bổ sung bản dịch cho vi.blocks[4] vào sau blocks[3] nếu cần khớp cấu trúc. |
| `es` | 🔵 LOW | `blocks` | 23 blocks | blocks has 24 items vs 23 in vi (added fallback notice at blocks[5]) | `array_mismatch` | blocks có thêm thông báo chưa có bản dịch đầy đủ ở blocks[5] nên có 24 phần tử so với 23 của vi. | Dịch đầy đủ bài viết và gỡ thông báo fallback ở blocks[5]. |
| `fr` | 🔵 LOW | `blocks` | 23 blocks | blocks has 24 items vs 23 in vi (added fallback notice at blocks[5]) | `array_mismatch` | blocks có thêm thông báo chưa có bản dịch đầy đủ ở blocks[5] nên có 24 phần tử so với 23 của vi. | Dịch đầy đủ bài viết và gỡ thông báo fallback ở blocks[5]. |
| `ja` | 🔵 LOW | `blocks` | Bài viết của chuyên mục Đời sống Văn hoá | blocks has 22 items vs 23 in vi (missing vi.blocks[4] category tagline) | `array_mismatch` | blocks thiếu dòng chú thích chuyên mục vi.blocks[4] nên có 22 phần tử so với 23 của vi. | Bổ sung bản dịch cho vi.blocks[4] vào sau blocks[3] nếu cần khớp cấu trúc. |
| `ko` | 🔵 LOW | `blocks` | Bài viết của chuyên mục Đời sống Văn hoá | blocks has 22 items vs 23 in vi (missing vi.blocks[4] category tagline) | `array_mismatch` | blocks thiếu dòng chú thích chuyên mục vi.blocks[4] nên có 22 phần tử so với 23 của vi. | Bổ sung bản dịch cho vi.blocks[4] vào sau blocks[3] nếu cần khớp cấu trúc. |
| `zh` | 🔵 LOW | `blocks` | Bài viết của chuyên mục Đời sống Văn hoá | blocks has 22 items vs 23 in vi (missing vi.blocks[4] category tagline) | `array_mismatch` | blocks thiếu dòng chú thích chuyên mục vi.blocks[4] nên có 22 phần tử so với 23 của vi. | Bổ sung bản dịch cho vi.blocks[4] vào sau blocks[3] nếu cần khớp cấu trúc. |
