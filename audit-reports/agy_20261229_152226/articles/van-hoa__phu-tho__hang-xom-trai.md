# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/hang-xom-trai`

- **Route:** `/van-hoa/phu-tho/hang-xom-trai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/hang-xom-trai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__hang-xom-trai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/hang-xom-trai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/hang-xom-trai | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/hang-xom-trai | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/hang-xom-trai | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/hang-xom-trai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/hang-xom-trai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/hang-xom-trai | 🟠 HIGH | 2 | 2 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `blocks` | Chùa Tam Chúc; Chùa Bà Đanh; Đình Chùa Lương Trung; Làng khảm trai Chuyên Mỹ; Chùa Bầu | (thiếu 5 phần tử cuối trong blocks: es có 17 phần tử so với 22 của vi) | `array_length_mismatch` | Mảng blocks tiếng Tây Ban Nha thiếu 5 địa điểm gần đây cuối cùng (dừng ở Động Tiên Phi). | Bổ sung đủ 5 địa điểm gần đây còn thiếu vào cuối mảng blocks. |
| `es` | 🟠 HIGH | `headings` | Chùa Tam Chúc; Chùa Bà Đanh; Đình Chùa Lương Trung; Làng khảm trai Chuyên Mỹ; Chùa Bầu | (thiếu 5 phần tử cuối trong headings: es có 7 phần tử so với 12 của vi) | `array_length_mismatch` | Mảng headings tiếng Tây Ban Nha thiếu 5 địa điểm gần đây cuối cùng (dừng ở Động Tiên Phi). | Bổ sung đủ 5 mục: Pagoda Tam Chúc, Pagoda Bà Đanh, Casa comunal y Pagoda Lương Trung, Pueblo de nácar Chuyên Mỹ, Pagoda Bầu. |
| `zh` | 🟠 HIGH | `headings[11], blocks[21]` | Chùa Bầu | ầu寺 | `typo_mixed_script` | Lỗi mất chữ 'B' của 'Bầu' và trộn chữ Latin có dấu với chữ Hán. | 宝寺 |
| `fr` | 🟡 MEDIUM | `blocks[7]` | lửng, cầy giông, cầy hương, lợn rừng, bò rừng, nai, tê giác… | blaireau, civette, loutre, sanglier, bœuf sauvage, cerf, rhinocéros… | `mistranslation` | Dịch nhầm 'cầy hương' thành 'loutre' (rái cá) thay vì civette. | blaireau, grande civette de l'Inde, civette palmiste, sanglier... |
| `ja` | 🟡 MEDIUM | `headings[4..6], blocks[14..16]` | Chùa Khánh; Đền Thượng Bồng Lai; Động Tiên Phi | Khánh寺; Thượng Bồng Lai祠; Tiên Phi洞窟 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán/Nhật trong mục địa điểm gần đây. | カイン寺 (Khánh寺); トゥオン・ボン・ライ祠; ティエン・フィ洞窟 |
| `ko` | 🟡 MEDIUM | `headings[4..6], blocks[14..16]` | Chùa Khánh; Đền Thượng Bồng Lai; Động Tiên Phi | Khánh 사찰; Thượng Bồng Lai 사당; Tiên Phi 동굴 | `mixed_script` | Sót tên tiếng Việt có dấu trộn với tiếng Hàn trong mục địa điểm gần đây. | 카인 사찰; 트엉봉라이 사당; 티엔피 동굴 |
| `zh` | 🟡 MEDIUM | `headings[4..6], blocks[14..16]` | Chùa Khánh; Đền Thượng Bồng Lai; Động Tiên Phi | Khánh寺; Thượng Bồng Lai庙; Tiên Phi洞 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán trong mục địa điểm gần đây. | 庆寺; 上蓬莱庙; 仙飞洞 |
| `ja` | 🔵 LOW | `blocks[4]` | thuộc Xóm Trại (hay còn gọi là xóm Trại Sào), xã Mường Vang, trên độ cao 15m | ソム・チャイ集落（別名ソム・チャイ・サオ）に位置し、谷底から15mの高さにあり | `missing_info` | Bản dịch tiếng Nhật bỏ sót địa danh hành chính 'xã Mường Vang'. | ムオン・ヴァン社のソム・チャイ集落（別名ソム・チャイ・サオ）に位置し... |
| `ko` | 🔵 LOW | `description` | Hang Xóm Trại là di tích khảo cổ tiêu biểu của Văn hóa Hòa Bình | 행 쏨 짜이는 호아빈 문화의 대표적인 고고학 유적으로 | `transliteration_inconsistency` | Phiên âm 'Hang' thành '행' thay vì '항' như ở title, h1 và thân bài ('항 쏨 짜이'). | 항 쏨 짜이는 호아빈 문화의 대표적인 고고학 유적으로 |
