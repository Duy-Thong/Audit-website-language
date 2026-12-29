# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dak-lak/chua-hoa-son`

- **Route:** `/van-hoa/dak-lak/chua-hoa-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dak-lak/chua-hoa-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dak-lak__chua-hoa-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-hoa-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dak-lak/chua-hoa-son | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dak-lak/chua-hoa-son | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dak-lak/chua-hoa-son | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-hoa-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dak-lak/chua-hoa-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dak-lak/chua-hoa-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[26]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[20]` | Chùa Bảo Tịnh | Bảo Tịnh寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bảo, Tịnh寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Chùa Nghĩa Phú | Nghĩa Phú寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nghĩa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Chùa Hòa Sơn hiện tọa lạc tại đường Nguyễn Tất Thành, thôn Phú Vang, phường Bình Kiến, tỉnh Đắk Lắk, dưới chân phía bắc | 호아선 사원은 현재 닥락성 빈키엔坊 푸방 마을 응우옌 떳 타인 거리에, 쩝짜이산 북쪽 기슭에 위치해 있습니다. 사원의 건축 복합체는 삼관문, 전정, 중앙정, 후정, 대웅전, 종루, 고루, 그리고 대웅전 뒤의 조당으로 | `MIXED_SCRIPT` | Chữ Hán "坊" lẫn trong văn bản tiếng Hàn (빈키엔坊). | Thay "빈키엔坊" bằng "빈키엔방" hoặc "빈키엔동". |
| `ko` | 🟡 MEDIUM | `blocks[20]` | Chùa Bảo Tịnh | Bảo Tịnh 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bảo, Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Chùa Nghĩa Phú | Nghĩa Phú 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nghĩa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Tọa lạc tại thôn Phú Vang, phường Bình Kiến, tỉnh Đắk Lắk, chùa Hòa Sơn là ngôi bảo tự có lịch sử lâu đời và giá trị văn | 닥락성 빈키엔坊 푸방 마을에 위치한 호아선 사원은 오랜 역사와 독특한 문화적·영적 가치를 지닌 고찰입니다. 쩝짜이산 북쪽 기슭에 자리한 이 사원은 푸방 마을 주민들의 신앙생활과 깊이 연결되어 있을 뿐만 아니라, 지역 | `MIXED_SCRIPT` | Chữ Hán "坊" lẫn trong văn bản tiếng Hàn (빈키엔坊). | Thay "빈키엔坊" bằng "빈키엔방" hoặc "빈키엔동". |
| `zh` | 🟡 MEDIUM | `blocks[20]` | Chùa Bảo Tịnh | Bảo Tịnh寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bảo, Tịnh寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Chùa Nghĩa Phú | Nghĩa Phú寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nghĩa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[26]` | Chùa Thanh Lương | 清涼寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='清涼寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Chùa Hòa Sơn - Đắk Lắk \| Deep Culture | ホアソン寺 - ダクラク省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Hòa Sơn - Đắk Lắk \| Deep Culture | 호아선 사원 - 닥락 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
