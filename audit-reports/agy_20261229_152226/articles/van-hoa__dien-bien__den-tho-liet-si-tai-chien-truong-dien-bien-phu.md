# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu`

- **Route:** `/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__den-tho-liet-si-tai-chien-truong-dien-bien-phu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[9], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng Museum | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với 'Museum' trong mục Địa điểm gần đây. | Victory Museum |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Đồi A1 | Đồi A1 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nghĩa, Liệt, sĩ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[7]` | Trong Chiến dịch Điện Biên Phủ, Đồi F có tên Mont Fictif, nằm ngay phía Đông Đồi A1. Đây là vị trí được Quân đội nhân dâ | ディエンビエンフー作戦において、F丘はモン・フィクティフ（Mont Fictif）と呼ばれ、A1丘のすぐ東に位置していました。ここはベトナム人民軍が防御陣地およびA1丘攻撃の足がかりとして選んだ場所で、1954年3月30日に始まった第二波攻 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Fictif）と呼ばれ、A1丘のすぐ東に位置していました。ここはベトナム人民軍が防御陣地およびA1丘攻撃の足がかりとして選んだ場所で、1954年3月30日に始まった第二波攻撃の際に使用されました。焼けた丘（Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng博物館 | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với '博物館' trong mục Địa điểm gần đây. | 戦勝博物館 |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Công trình đền thờ được khởi công ngày 13/3/2021 và có tổng diện tích khu đất khoảng 49.534m², trong đó đền thờ chính rộ | 사당 건축물은 2021년 3월 13일에 착공되었으며, 총 대지 면적은 약 49,534m²이고, 그중 주 사당은 303m²로 베트남 전통 건축 양식에 따라 설계되었으며, 철근 콘크리트 구조와 목조 구조, 기와지붕을 결 | `hanzi_in_ko` | Lẫn chữ Hán (心靜) trong văn bản tiếng Hàn. | Chuyển chữ Hán (心靜) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Đồi A1 | Đồi A1 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nghĩa, Liệt, sĩ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Khép lại những tháng năm khói lửa, Đền thờ tại Đồi F được cất lên như một nén tâm hương thành kính, ôm trọn lấy một khôn | 전화(戰火)의 세월을 마감하며, F 언덕의 사당은 쓰러진 영웅들을 위한 엄숙한 추모 공간을 품은 경건한 마음의 향으로 세워졌습니다. | `hanzi_in_ko` | Lẫn chữ Hán (戰火) trong văn bản tiếng Hàn. | Chuyển chữ Hán (戰火) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng 박물관 | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với '박물관' trong mục Địa điểm gần đây. | 전승 박물관 |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Đồi A1 | Đồi A1 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nghĩa, Liệt, sĩ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng博物馆 | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với '博物馆' trong mục Địa điểm gần đây. | 胜利博物馆 |
| `ja` | 🔵 LOW | `title` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ - Điện Biên \| Deep Culture | ディエンビエンフー戦場烈士寺院 - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ - Điện Biên \| Deep Culture | 디엔비엔푸 전장 열사 사당 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
