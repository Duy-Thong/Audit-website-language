# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-bao-ha`

- **Route:** `/van-hoa/lao-cai/den-bao-ha`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-bao-ha
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-bao-ha.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-bao-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-bao-ha | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-bao-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-bao-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-bao-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-bao-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-bao-ha | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings[2]` | Đền Bảo Hà – Nơi lưu giữ tín ngưỡng Thần Vệ quốc Hoàng Bảy | バオハー祠 – 神威国ホアンバイの信仰を伝える場所 | `mistranslation` | Dùng sai chữ Hán '神威国' cho 'Thần Vệ quốc' (cũng lặp lại ở headings[3], blocks[4], blocks[5], blocks[6]). | バオハー祠 – 護国神ホアンバイの信仰を伝える場所 |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Đền Bảo Hà mang kiến trúc truyền thống, tựa đồi Cấm và hướng ra sông Hồng. Không gian thờ tự gồm đại bái, cung cấm, cung | バオハー祠は伝統的な建築様式を持ち、カム丘に寄り添い、紅河に面しています。祭祀空間は拝殿、禁宮、共同体の宮殿、および民間信仰と母神信仰に属する多くの祭壇で構成されています。この遺跡は1997年11月5日、決定番号3457-VH/QĐにより国 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: バオハー祠は伝統的な建築様式を持ち、カム丘に寄り添い、紅河に面しています。祭祀空間は拝殿、禁宮、共同体の宮殿、および民間信仰と母神信仰に属する多くの祭壇で構成されています。この遺跡は1997年11月5日、決定番号3457-VH/QĐにより国家級の歴史・文化遺跡に指定されました。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Đền Bảo Hà mang kiến trúc truyền thống, tựa đồi Cấm và hướng ra sông Hồng. Không gian thờ tự gồm đại bái, cung cấm, cung | 바오하 사원은 껌 언덕에 기대어 홍강을 향한 전통 건축 양식을 갖추고 있습니다. 제사 공간은 대배, 금궁, 공동궁과 민간 신앙 및 마우 숭배에 속하는 여러 제단으로 구성되어 있습니다. 이 유적은 1997년 11월 5 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 3457-VH/QĐ에 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Đền Bảo Hà mang kiến trúc truyền thống, tựa đồi Cấm và hướng ra sông Hồng. Không gian thờ tự gồm đại bái, cung cấm, cung | 保河祠为传统建筑风格，背靠禁山，面向红河。祭祀空间包括大拜殿、禁宫、共祭宫以及多个属于民间信仰和母神信仰的神龛。该遗迹于1997年11月5日根据第3457-VH/QĐ号决定被列为国家级历史文化遗迹。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 保河祠为传统建筑风格，背靠禁山，面向红河。祭祀空间包括大拜殿、禁宫、共祭宫以及多个属于民间信仰和母神信仰的神龛。该遗迹于1997年11月5日根据第3457-VH/QĐ号决定被列为国家级历史文化遗迹。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
