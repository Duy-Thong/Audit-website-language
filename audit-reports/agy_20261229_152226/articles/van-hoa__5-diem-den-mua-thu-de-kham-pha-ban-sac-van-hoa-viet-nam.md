# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam`

- **Route:** `/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[7]` | Mùa thu ở Hà Nội gắn với hương hoa sữa trên các tuyến phố | ハノイの秋は、Phan Đình Phùng、Quán Thánh、Quang Trung などの通りに漂うキンモクセイの香り | `cultural_term_error` | Dịch sai loài hoa đặc trưng: hoa sữa bị dịch thành hoa mộc tê (キンモクセイ). **→ Gợi ý:** ホアスア（ミルクウッド）の花の香り |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Từ thức quà mùa thu Hà Nội đến đời sống làng chài Phú Quốc | ハノイの秋の贈り物からフーコックの漁村の暮らしまで | `cultural_term_error` | Dịch nhầm 'thức quà' thành 'quà tặng' (贈り物). **→ Gợi ý:** ハノイの秋の味覚からフーコックの漁村の暮らしまで |
| `ja` | 🟡 MEDIUM | `blocks[7]` | thói quen thưởng thức quà theo mùa của người Hà Nội | 季節の贈り物を味わう習慣 | `cultural_term_error` | Dịch nhầm 'quà' (thức quà/đặc sản ăn vặt) thành 'quà tặng' (贈り物). **→ Gợi ý:** 旬の味覚（季節の菓子・軽食）を味わう習慣 |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Ở Đà Lạt (Lâm Đồng), hoa dã quỳ thường nở từ cuối tháng 10 | Đà Lạt(Lâm Đồng)에서는 양키풀꽃이 대개 10월 말부터 피어 | `mistranslated` | Dịch sai tên loài hoa dã quỳ thành '양키풀꽃'. **→ Gợi ý:** 들해바라기(멕시코해바라기) 꽃이 |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Những làng chài, nhà thùng sản xuất nước mắm và vườn tiêu | 어촌, 액젓을 생산하는 통염장고, 후추 농장은 | `unnatural_phrasing` | Từ ghép Hán-Hàn tự chế '통염장고' không tự nhiên cho nhà thùng nước mắm. **→ Gợi ý:** 어촌, 피시소스 숙성고(양조장), 후추 농장은 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | thói quen thưởng thức quà theo mùa của người Hà Nội | 계절 선물을 즐기는 습관 | `cultural_term_error` | Dịch nhầm 'quà' thành 'quà tặng' (선물). **→ Gợi ý:** 제철 별미를 즐기는 습관 |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Từ thức quà mùa thu Hà Nội đến đời sống làng chài Phú Quốc | 从河内秋天的时令礼物到Phú Quốc渔村的生活 | `cultural_term_error` | Dịch nhầm 'thức quà' thành '时令礼物' (quà tặng). **→ Gợi ý:** 从河内秋天的时令美食到Phú Quốc渔村的生活 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | thói quen thưởng thức quà theo mùa của người Hà Nội | 按时令品尝礼物的习惯 | `cultural_term_error` | Dịch nhầm 'quà' thành '礼物' (quà tặng). **→ Gợi ý:** 按时令品尝风味小吃的习惯 |
| `es` | 🔵 LOW | `title` | 5 điểm đến mùa thu... - Toàn quốc \| Deep Culture | 5 điểm đến mùa thu... - Todo el pais \| Deep Culture | `unnatural_phrasing` | Thiếu dấu sắc trên chữ 'í' trong 'Todo el país'. **→ Gợi ý:** Todo el país |
