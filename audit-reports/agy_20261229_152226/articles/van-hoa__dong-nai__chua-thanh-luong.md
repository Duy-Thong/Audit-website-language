# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-thanh-luong`

- **Route:** `/van-hoa/dong-nai/chua-thanh-luong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-thanh-luong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-thanh-luong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-thanh-luong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-thanh-luong | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-thanh-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `blocks[5]` | Thanh Lương Cổ Tự tọa lạc tại phường Biên Hoà, tỉnh Đồng Nai, là một trong những ngôi chùa cổ tại Biên Hòa... | Le Vieux Pagode Thanh Lương est situé dans le quartier Biên Hoà... et est l'un des anciens pagodes de Biên Hòa... | `grammar` | Sai giống danh từ 'pagode' (giống cái) xuyên suốt các đoạn blocks[5,7,8,10,11,12]: 'Le Vieux Pagode', 'est situé', 'l'un des anciens pagodes', 'fondé', 'lié', 'du pagode'. | Đổi toàn bộ về giống cái: 'La Vieille Pagode', 'située', 'l'une des anciennes pagodes', 'fondée', 'liée', 'de la pagode'. |
| `fr` | 🟠 HIGH | `headings[2]` | Chùa Thanh Lương – Dấu ấn ngôi cổ tự hơn ba thế kỷ ở Biên Hòa | Pagode Thanh Lương – Empreinte d'un vieux pagode de plus de trois siècles à Biên Hòa | `grammar` | Sai giống danh từ 'pagode' (giống cái): dùng 'un vieux pagode' (cũng lặp lại ở blocks[4]). | Sửa thành 'd'une vieille pagode'. |
| `es` | 🟡 MEDIUM | `blocks[2]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Trải qua nhiều lần tu sửa, diện mạo hiện nay của chùa được bổ sung thêm một số hạng mục mới. Đợt tu sửa mặt tiền năm 199 | 여러 차례 수리를 거치면서 사원의 현재 모습에는 새로운 항목이 추가되었습니다. 1990년 정면 수리로 도자기 장식 세부가 있는 3칸 건축이 만들어졌으며, 여기에는 린, 연꽃 봉오리, 비엔호아 도자기로 만든 일월(日– | `hanzi_in_ko` | Lẫn chữ Hán (日月) trong văn bản tiếng Hàn. | Chuyển chữ Hán (日月) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Thanh Lương Cổ Tự tọa lạc tại phường Biên Hoà, tỉnh Đồng Nai... | 타인르엉 고사는 동나이성 비엔호아坊에 위치하며... | `mixed_script` | Trộn chữ Hán (坊) trực tiếp vào câu tiếng Hàn. | Sửa '비엔호아坊' thành '비엔호아 동' hoặc '비엔호아 방'. |
