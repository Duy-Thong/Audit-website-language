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
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-thanh-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-thanh-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `description` | Thanh Lương Cổ Tự là một trong những ngôi chùa cổ kính bậc nhất Biên Hòa với niên đại từ năm 1684. Tọa lạc ven sông Đ... | Le Vieux Pagode Thanh Lương est l'un des plus anciens pagodes de Biên Hòa, datant de 1684. Situé au bord de la rivièr... | `grammar` | Dùng sai giống danh từ pagode (giống cái: la/une/de la pagode, không phải le/du pagode). **→ Gợi ý:** Sửa Le Vieux Pagode thành La Vieille Pagode và du pagode thành de la pagode xuyên suốt bài. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Thanh Lương Cổ Tự tọa lạc tại phường Biên Hoà, tỉnh Đồng Nai, là một trong những ngôi chùa cổ tại Biên Hòa, được tạo ... | 타인르엉 고사는 동나이성 비엔호아坊에 위치하며, 1684년경에 세워진 비엔호아의 고사 중 하나입니다. 이 사원은 동나이 지역에 화교 공동체가 정착한 과정과 연결되어 있으며, 역사적 가치를 지닌 건축 흔적과 유물... | `mixed_script` | Trộn chữ Hán (비엔호아坊) vào địa danh hành chính tiếng Hàn. **→ Gợi ý:** Đổi 비엔호아坊 thành 비엔호아동 hoặc 비엔호아방. |
