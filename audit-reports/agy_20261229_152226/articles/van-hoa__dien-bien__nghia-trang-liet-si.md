# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/nghia-trang-liet-si`

- **Route:** `/van-hoa/dien-bien/nghia-trang-liet-si`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/nghia-trang-liet-si
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__nghia-trang-liet-si.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/nghia-trang-liet-si | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/nghia-trang-liet-si | 🟠 HIGH | 4 | 1 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/nghia-trang-liet-si | 🟠 HIGH | 6 | 2 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/nghia-trang-liet-si | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/nghia-trang-liet-si | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/nghia-trang-liet-si | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/nghia-trang-liet-si | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[9], blocks[16]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ Temple | `partial_translation` | Chữ 'Đền' bị tách dịch thành 'Temple' ở cuối, để sót cụm tiếng Việt 'thờ Liệt sĩ tại Chiến trường Điện Biên Phủ'. | Martyrs' Temple at Dien Bien Phu Battlefield |
| `ja` | 🟠 HIGH | `headings[9], blocks[16]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ祠 | `partial_translation` | Chữ 'Đền' bị tách dịch thành '祠' ở cuối, để sót cụm tiếng Việt 'thờ Liệt sĩ tại Chiến trường Điện Biên Phủ'. | ディエンビエンフー戦場烈士祠 |
| `ko` | 🟠 HIGH | `description` | cách Di tích Đồi A1 khoảng 100–300 m về phía Nam... | A1 언덕 유적에서 남쪽으로 약 100300m 떨어져 있습니다. | `wrong_number` | Mất dấu gạch nối/dấu ngã giữa '100' và '300', biến khoảng cách '100–300 m' thành '100300m'. | 약 100~300m |
| `ko` | 🟠 HIGH | `headings[9], blocks[16]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ 사당 | `partial_translation` | Chữ 'Đền' bị tách dịch thành '사당' ở cuối, để sót cụm tiếng Việt 'thờ Liệt sĩ tại Chiến trường Điện Biên Phủ'. | 디엔비엔푸 전장 열사 사당 |
| `zh` | 🟠 HIGH | `headings[9], blocks[16]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ庙 | `partial_translation` | Chữ 'Đền' bị tách dịch thành '庙' ở cuối, để sót cụm tiếng Việt 'thờ Liệt sĩ tại Chiến trường Điện Biên Phủ'. | 奠边府战场烈士祠 |
| `en` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng Museum | `partial_translation` | Chỉ dịch 'Bảo tàng' sang 'Museum', để sót 'Chiến thắng' chưa dịch. | Victory Museum |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Đồi A1 | Đồi A1 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng博物館 | `partial_translation` | Chỉ dịch 'Bảo tàng' sang '博物館', để sót 'Chiến thắng' chưa dịch. | 戦勝博物館 |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Đồi A1 | Đồi A1 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[2], blocks[4]` | Nơi an nghỉ của những người con đã hy sinh tại Điện Biên Phủ | 디엔비엔푸에서 희생된 이들의 영면之地 | `mixed_script` | Lẫn chữ Hán '之地' trong câu tiếng Hàn. | 디엔비엔푸에서 희생된 이들의 영면지 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng 박물관 | `partial_translation` | Chỉ dịch 'Bảo tàng' sang '박물관', để sót 'Chiến thắng' chưa dịch. | 전승 박물관 |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Đồi A1 | Đồi A1 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Chiến thắng | Chiến thắng博物馆 | `partial_translation` | Chỉ dịch 'Bảo tàng' sang '博物馆', để sót 'Chiến thắng' chưa dịch. | 胜利博物馆 |
| `de` | 🔵 LOW | `blocks[8]` | nhà quản trang mang dáng nhà sàn Thái | ein Verwaltungsgebäude im Stil eines thailändischen Pfahlhauses | `wrong_cultural_term` | Dịch nhầm dân tộc Thái (Việt Nam) thành 'thailändisch' (thuộc nước Thái Lan). | im Stil eines Pfahlhauses der Thái-Ethnie |
| `es` | 🔵 LOW | `blocks[8]` | nhà quản trang mang dáng nhà sàn Thái | una casa de administración con forma de casa sobre pilotes tailandesa | `wrong_cultural_term` | Dịch nhầm dân tộc Thái (Việt Nam) thành 'tailandesa' (thuộc nước Thái Lan). | casa sobre pilotes de la etnia thái |
| `ja` | 🔵 LOW | `title` | Nghĩa trang Liệt sĩ - Điện Biên \| Deep Culture | 烈士墓地 - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Nghĩa trang Liệt sĩ - Điện Biên \| Deep Culture | 열사 묘지 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
