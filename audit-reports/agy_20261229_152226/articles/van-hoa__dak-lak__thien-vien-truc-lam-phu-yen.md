# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen`

- **Route:** `/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dak-lak__thien-vien-truc-lam-phu-yen.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen | 🟠 HIGH | 6 | 1 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen | 🟠 HIGH | 6 | 2 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | điểm tựa tinh thần cho cộng đồng nhân dân sinh sống trên vùng đất xứ Nẫu. | 쩌우 지역 주민들의 정신적 지주 역할도 하고 있습니다. | `wrong_place_name` | Dịch sai tên vùng 'xứ Nẫu' thành '쩌우 지역' (Châu). | Sửa thành '너우(Xứ Nẫu) 지역 주민들의...'. |
| `zh` | 🟠 HIGH | `blocks[5]` | điểm tựa tinh thần cho cộng đồng nhân dân sinh sống trên vùng đất xứ Nẫu. | 更是生活在乂安故地民众的精神依托。 | `wrong_place_name` | Dịch sai địa danh 'xứ Nẫu' (Phú Yên/Bình Định) thành '乂安' (Nghệ An). | Sửa '乂安故地' thành '富安（Xứ Nẫu）地区' hoặc '“闹地”（Xứ Nẫu）'. |
| `zh` | 🟠 HIGH | `blocks[7]` | du khách và Phật tử có thể phóng tầm mắt về phía núi Chóp Chài, đồng bằng Tuy Hòa và biển Đông. | 游客与佛子可远眺蕉山、绥和平原与东海。 | `wrong_place_name` | Dịch sai tên núi 'Chóp Chài' thành '蕉山' (núi chuối). | Sửa '蕉山' thành 'Chóp Chài山' hoặc '卓柴山'. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Long Thạnh | Long Thạnh寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thạnh寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Thanh Lương | Thanh Lương寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Thanh Lương | Thanh Lương寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương寺' \| Chuẩn H1='タインレオン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Hương Tích | Hương Tích寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Long Thạnh | Long Thạnh 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thạnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Thanh Lương | Thanh Lương 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Thanh Lương | Thanh Lương 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương 사찰' \| Chuẩn H1='타인르엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Hương Tích | Hương Tích 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Long Thạnh | Long Thạnh寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thạnh寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Thanh Lương | Thanh Lương寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Thanh Lương | Thanh Lương寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Hương Tích | Hương Tích寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Thiền viện Trúc Lâm Phú Yên - Đắk Lắk \| Deep Culture | チュックラム・フーイエン禅院 - ダクラク省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Thiền viện Trúc Lâm Phú Yên - Đắk Lắk \| Deep Culture | 쭉럼 푸옌 선원 - 닥락 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
