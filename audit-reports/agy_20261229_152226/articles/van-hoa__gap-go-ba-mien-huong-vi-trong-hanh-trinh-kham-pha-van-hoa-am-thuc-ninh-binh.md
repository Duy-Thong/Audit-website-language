# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh`

- **Route:** `/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings[4], blocks[5], blocks[14]` | Bánh cuốn chả Phủ Lý | フーリーの生春巻きと揚げ肉巻き | `wrong_cultural_term` | Dịch sai món ăn: 'bánh cuốn chả' (bánh tráng hấp ăn kèm chả nướng) bị dịch thành '生春巻きと揚げ肉巻き' (gỏi cuốn và nem rán). **→ Gợi ý:** Sửa thành 'フーリーのバインクオンと炭火焼き豚肉' (hoặc '蒸し米皮巻きと焼き肉'). |
| `ko` | 🟡 MEDIUM | `blocks[14]` | bánh cuốn chả đã trở thành món ăn quen thuộc | 반쯤 익힌 쌀 피(반꾸온)와 구운 고기(짜)는 일상의 리듬에 깊이 배어든 익숙한 음식이다. | `mistranslation` | Dịch 'bánh cuốn' thành '반쯤 익힌 쌀 피' (vỏ bánh chín một nửa), sai bản chất món bánh cuốn được hấp chín hoàn toàn. **→ Gợi ý:** Sửa '반쯤 익힌 쌀 피(반꾸온)' thành '얇게 찐 쌀 피(반꾸온)'. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Bánh cuốn chả Phủ Lý quyện hương bếp than | Phủ Lý의 반꾸온 찌어는 숯불 향과 만드는 이의 솜씨가 어우러진다. | `typo_transliteration` | Phiên âm sai từ 'chả' thành '찌어' (các đoạn trước dùng '짜'). **→ Gợi ý:** Sửa '반꾸온 찌어' thành '반꾸온 짜'. |
| `zh` | 🟡 MEDIUM | `headings[3], blocks[4]` | Bánh cuốn chả Phủ Lý | Phủ Lý卷粉配肉丸 | `mistranslation` | Dịch 'chả' thành '肉丸' (thịt viên), mâu thuẫn với mô tả ở blocks[14] là thịt lợn thái miếng nướng than hoa ('切成片...烤'). **→ Gợi ý:** Sửa '卷粉配肉丸' thành '卷粉配烤肉' để thống nhất với blocks[14] và blocks[15]. |
| `zh` | 🔵 LOW | `headings, blocks` | Gặp gỡ ba miền hương vị trong hành trình khám phá văn hoá ẩm thực Ninh Bình | (zh có 6 headings vs 7 của vi; 21 blocks vs 22 của vi do bỏ tiêu đề bài lặp lại ở headings[1] và blocks[4]) | `array_mismatch` | Bản vi lặp lại tiêu đề bài ở headings[1] và blocks[4], còn bản zh lược bỏ phần lặp này nên thiếu 1 phần tử ở cả hai mảng. **→ Gợi ý:** Đồng bộ cấu trúc mảng headings và blocks giữa zh và vi. |
