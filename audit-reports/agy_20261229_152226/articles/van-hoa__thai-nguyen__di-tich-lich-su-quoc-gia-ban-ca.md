# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca`

- **Route:** `/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__di-tich-lich-su-quoc-gia-ban-ca.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[6]` | được sử dụng để đặt máy in chữ và làm nơi làm việc | used to house a typewriter and as a workplace | `mistranslation` | "máy in chữ" (máy in typô/chữ chì) bị dịch nhầm thành "typewriter" (máy đánh chữ). | Đổi "typewriter" thành "printing press". |
| `zh` | 🟠 HIGH | `blocks[6]` | được sử dụng để đặt máy in chữ và làm nơi làm việc | 用于放置打字机并作为服务干部的工作场所 | `mistranslation` | "máy in chữ" (máy in typô/chữ chì) bị dịch nhầm thành "打字机" (máy đánh chữ). | Đổi "打字机" thành "活字印刷机" hoặc "印刷机". |
| `de` | 🟡 MEDIUM | `headings[4..6], blocks[19..21]` | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | `untranslated_nearby_place` | Ba tên địa điểm liên quan ở cuối bài vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Đức. | Dịch sang tiếng Đức tương ứng với các địa điểm liên quan. |
| `en` | 🟡 MEDIUM | `blocks[4]` | vừa trải qua Chiến dịch Việt Bắc Thu – Đông 1947 | had just gone through the Việt Bắc Thu – Đông 1947 Campaign | `untranslated_term` | Cụm "Thu – Đông" trong tên chiến dịch không được dịch sang tiếng Anh. | Dịch thành "the 1947 Autumn–Winter Việt Bắc Campaign". |
| `en` | 🟡 MEDIUM | `headings[4..6], blocks[19..21]` | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | `untranslated_nearby_place` | Ba tên địa điểm liên quan ở cuối bài vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Anh. | Dịch thành "Nà Pậu Hill Relic", "Chợ Chu Prison Relic", "Quặng Village Communal House Historical Relic". |
| `es` | 🟡 MEDIUM | `headings[4..6], blocks[19..21]` | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | `untranslated_nearby_place` | Ba tên địa điểm liên quan ở cuối bài vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Tây Ban Nha. | Dịch sang tiếng Tây Ban Nha tương ứng với các địa điểm liên quan. |
| `fr` | 🟡 MEDIUM | `headings[4..6], blocks[19..21]` | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | `untranslated_nearby_place` | Ba tên địa điểm liên quan ở cuối bài vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Pháp. | Dịch sang tiếng Pháp tương ứng với các địa điểm liên quan. |
| `ja` | 🟡 MEDIUM | `headings[4..6], blocks[19..21]` | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | `untranslated_nearby_place` | Ba tên địa điểm liên quan ở cuối bài vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Nhật. | Dịch thành "ナーパウの丘遺跡", "チョチュー刑務所跡", "クアン村の亭の歴史的遺跡". |
| `ko` | 🟡 MEDIUM | `headings[4..6], blocks[19..21]` | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | `untranslated_nearby_place` | Ba tên địa điểm liên quan ở cuối bài vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Hàn. | Dịch thành "나 파우 언덕 유적지", "쩌쭈 감옥 유적", "꽝 마을 정자의 역사 유적지". |
| `zh` | 🟡 MEDIUM | `headings[4..6], blocks[19..21]` | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | Di tích Đồi Nà Pậu \| Di tích Nhà tù Chợ Chu \| Di tích lịch sử Đình làng Quặng | `untranslated_nearby_place` | Ba tên địa điểm liên quan ở cuối bài vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Trung. | Dịch thành "那坡山遗址", "周渚监狱遗址", "矿村亭历史遗迹". |
