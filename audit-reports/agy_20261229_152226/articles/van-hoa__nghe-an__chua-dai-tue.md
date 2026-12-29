# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/chua-dai-tue`

- **Route:** `/van-hoa/nghe-an/chua-dai-tue`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/chua-dai-tue
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__chua-dai-tue.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-dai-tue | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/chua-dai-tue | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/chua-dai-tue | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/chua-dai-tue | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-dai-tue | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/chua-dai-tue | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/chua-dai-tue | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[12]` | hệ thống tượng gỗ dâu nguyên khối lớn nhất | the largest monolithic jackfruit wood statue system | `mistranslation` | Dịch sai chất liệu: 'gỗ dâu' (mulberry wood) bị dịch nhầm thành 'jackfruit wood' (gỗ mít). | the largest monolithic mulberry wood statue system |
| `ja` | 🟠 HIGH | `blocks[7]` | trước khi tiến quân ra Thăng Long đánh quân Thanh | タインホアを攻める前に | `mistranslation` | Sai nghiêm trọng về lịch sử/địa danh: dịch 'tiến quân ra Thăng Long đánh quân Thanh' thành 'tấn công Thanh Hóa' (タインホアを攻める). | タンロンへ進軍して清軍を討つ前に |
| `en` | 🟡 MEDIUM | `headings[2], blocks[4]` | Thờ Phật Bà Đại Tuệ | Worshipping Phật Bà Đại Tuệ | `untranslated_fragment` | Sót cụm danh từ tiếng Việt 'Phật Bà' trong tiêu đề tiếng Anh. | Worshipping Goddess Buddha Đại Tuệ |
| `es` | 🟡 MEDIUM | `blocks[7]` | Đức Phật Thích Ca Mâu Ni, Phật Di Lặc... đánh quân Thanh | Buda Thích Ca Mâu Ni, al Buda Di Lặc... ejército Thanh | `untranslated_fragment` | Sót tên gọi tiếng Việt 'Thích Ca Mâu Ni', 'Di Lặc' và 'Thanh' (quân Thanh) trong câu tiếng Tây Ban Nha. | Buda Sakyamuni, al Buda Maitreya... ejército Qing |
| `fr` | 🟡 MEDIUM | `headings[2], blocks[4]` | Ngôi Cổ Tự Thờ Phật Bà Đại Tuệ | d'un ancien temple dédié à la Bouddha Đại Tuệ | `grammar` | Sai giống ngữ pháp của danh từ 'Bouddha' (giống đực 'le Bouddha', không dùng 'la Bouddha'). | dédié à la Bouddha Mère Đại Tuệ |
| `ja` | 🟡 MEDIUM | `headings[9..10], blocks[18..19]` | Chùa Hà, Làng Sen Quê Bác | Hà寺, Sen Quê Bác村 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Nhật/Hán ở mục địa điểm gần đây. | ハー寺, ランセン（ホーおじさんの故郷）村 |
| `ko` | 🟡 MEDIUM | `headings[9..10], blocks[18..19]` | Chùa Hà, Làng Sen Quê Bác | Hà 사찰, Sen Quê Bác 마을 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul ở mục địa điểm gần đây. | 하 사원, 호찌민 주석 고향 센 마을 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Quần thể chùa gồm Chùa Trình, Chùa Hạ, Chùa Trung và Chùa Thượng | 寺庙建筑群包括下寺、中寺和上寺，沿山腰石阶依次相连。 | `omission` | Bỏ sót 'Chùa Trình' trong danh sách 4 ngôi chùa của quần thể. | 寺庙建筑群包括呈寺、下寺、中寺和上寺 |
| `zh` | 🟡 MEDIUM | `headings[9..10], blocks[18..19]` | Chùa Hà, Làng Sen Quê Bác | Hà寺, Sen Quê Bác村 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ở mục địa điểm gần đây. | 河寺, 莲村（胡伯伯故乡） |
| `en` | 🔵 LOW | `blocks[11]` | Quần thể chùa gồm Chùa Trình, Chùa Hạ, Chùa Trung và Chùa Thượng | The pagoda complex includes Chùa Trình, Chùa Hạ, Chùa Trung, and Chùa Thượng | `untranslated_fragment` | Các danh từ chung 'Chùa' trong tên các hạng mục chưa được dịch sang 'Pagoda'. | Trình Pagoda, Hạ Pagoda, Trung Pagoda, and Thượng Pagoda |
