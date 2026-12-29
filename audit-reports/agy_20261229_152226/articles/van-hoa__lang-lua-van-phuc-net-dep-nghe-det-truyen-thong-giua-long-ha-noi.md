# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi`

- **Route:** `/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings, blocks` | headings: 4 phần tử; blocks: 21 phần tử | headings: 5 (thừa headings[1]); blocks: 22 (thừa blocks[4] lặp tiêu đề từ description) | `array_mismatch` | Bản dịch chèn thêm tiêu đề phụ 'Van Phuc Silk Village - The Beauty of a Traditional Weaving Craft...' ở headings[1] và blocks[4] không có trong bản gốc tiếng Việt. | Xóa headings[1] và blocks[4] để khớp cấu trúc 4 headings và 21 blocks của bản tiếng Việt. |
| `ja` | 🟡 MEDIUM | `headings, blocks` | headings: 4 phần tử; blocks: 21 phần tử | headings: 5 (thừa headings[1]); blocks: 22 (thừa blocks[4] lặp tiêu đề từ description) | `array_mismatch` | Bản dịch chèn thêm tiêu đề phụ 'ヴァンフック絹織物村 - ハノイの中心部に息づく伝統的な織物の美' ở headings[1] và blocks[4] không có trong bản gốc tiếng Việt. | Xóa headings[1] và blocks[4] để khớp cấu trúc 4 headings và 21 blocks của bản tiếng Việt. |
| `ko` | 🟡 MEDIUM | `headings, blocks` | headings: 4 phần tử; blocks: 21 phần tử | headings: 5 (thừa headings[1]); blocks: 22 (thừa blocks[4] lặp tiêu đề từ description) | `array_mismatch` | Bản dịch chèn thêm tiêu đề phụ '반푹 비단 마을 - 하노이 중심부에 이어지는 전통 직조의 아름다움' ở headings[1] và blocks[4] không có trong bản gốc tiếng Việt. | Xóa headings[1] và blocks[4] để khớp cấu trúc 4 headings và 21 blocks của bản tiếng Việt. |
| `zh` | 🟡 MEDIUM | `headings, blocks` | headings: 4 phần tử; blocks: 21 phần tử | headings: 5 (thừa headings[1]); blocks: 22 (thừa blocks[4] lặp tiêu đề từ description) | `array_mismatch` | Bản dịch chèn thêm tiêu đề phụ '万福丝绸村——河内市中心的传统织造之美' ở headings[1] và blocks[4] không có trong bản gốc tiếng Việt. | Xóa headings[1] và blocks[4] để khớp cấu trúc 4 headings và 21 blocks của bản tiếng Việt. |
