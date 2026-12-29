# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/chua-linh-son`

- **Route:** `/van-hoa/lam-dong/chua-linh-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/chua-linh-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__chua-linh-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/chua-linh-son | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/chua-linh-son | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/chua-linh-son | 🟠 HIGH | 4 | 2 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/chua-linh-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/chua-linh-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/chua-linh-son | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/chua-linh-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[6]` | đôi rồng uốn lượn trong thế lưỡng long triều nhật | a pair of dragons curving in the posture of two dragons flanking the moon | `cultural_mistranslation` | 'Lưỡng long triều nhật' là hai rồng chầu mặt trời (nhật), không phải mặt trăng (moon). | a pair of dragons curving in the posture of two dragons adoring the sun |
| `ko` | 🟠 HIGH | `blocks[10]` | những hàng cây xanh | 녹색 나무 열병식과 함께 | `mistranslation` | 'Hàng cây xanh' bị dịch nhầm thành '녹색 나무 열병식' (lễ duyệt binh cây xanh). | 푸른 나무들과 함께 |
| `ko` | 🟠 HIGH | `description` | những hàng thông cao vút | 높이 솟은 소나무 열병식 | `mistranslation` | 'Hàng thông' (hàng cây thông) bị dịch nhầm chữ 'hàng' thành '열병식' (lễ duyệt binh). | 높이 솟은 소나무 숲길 |
| `en` | 🟡 MEDIUM | `headings[4]` | Nhà thờ Mai Anh | Mai Anh Cathedral | `wrong_place_name` | Nhà thờ Mai Anh (Domaine de Marie) là nhà thờ giáo xứ/dòng tu, không phải nhà thờ chính tòa (Cathedral). | Mai Anh Church |
| `ja` | 🟡 MEDIUM | `headings[4]` | Nhà thờ Mai Anh | Mai Anh大聖堂 | `wrong_place_name` | Nhà thờ Mai Anh không phải nhà thờ chính tòa (大聖堂). | マイアイン教会 |
| `ja` | 🟡 MEDIUM | `headings[9]` | Trường Cao đẳng Đà Lạt | ダラット大学 | `wrong_place_name` | Trường Cao đẳng Đà Lạt bị dịch thành 'Đại học Đà Lạt' (là một trường khác). | ダラット短期大学 / ダラット高等専門学校 |
| `ko` | 🟡 MEDIUM | `headings[4]` | Nhà thờ Mai Anh | Mai Anh 대성당 | `wrong_place_name` | Nhà thờ Mai Anh không phải nhà thờ chính tòa (대성당). | 마이안 성당 |
| `ko` | 🟡 MEDIUM | `headings[9]` | Trường Cao đẳng Đà Lạt | 달랏 대학 | `wrong_place_name` | Trường Cao đẳng Đà Lạt bị dịch thành '달랏 대학' (Đại học Đà Lạt). | 달랏 전문대학 |
| `zh` | 🟡 MEDIUM | `headings[4]` | Nhà thờ Mai Anh | Mai Anh大教堂 | `wrong_place_name` | Nhà thờ Mai Anh không phải nhà thờ chính tòa (大教堂). | 梅英教堂 |
| `de` | 🔵 LOW | `blocks[4]` | những hàng thông, bạch đàn và cây sao cao vút | von Kiefern, Eukalyptusbäumen und hoch aufragenden Sternbäumen | `mistranslation` | 'Cây sao' bị dịch nghĩa đen thành 'Sternbäumen' (cây ngôi sao). | von Kiefern, Eukalyptusbäumen und hoch aufragenden Hopea-Bäumen |
| `ja` | 🔵 LOW | `blocks[4]` | những hàng thông, bạch đàn và cây sao cao vút | 松やユーカリ、そびえ立つ星木の緑豊かな空間の中に | `mistranslation` | 'Cây sao' (loài cây gỗ họ Dầu) bị dịch nghĩa đen thành '星木' (cây ngôi sao). | 松やユーカリ、高くそびえるサオの木（ホペア）の緑豊かな空間の中に |
