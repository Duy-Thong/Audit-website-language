# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa`

- **Route:** `/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__bao-tang-atk-dinh-hoa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `blocks[7]` | lịch sử đấu tranh cách mạng của địa phương, thời kỳ tiền khởi nghĩa | l'histoire de la lutte révolutionnaire locale, la période prénationale | `mistranslation` | 'thời kỳ tiền khởi nghĩa' (giai đoạn trước Tổng khởi nghĩa) bị dịch sai nghĩa thành 'période prénationale' (thời kỳ tiền quốc gia). | la période pré-insurrectionnelle |
| `ko` | 🟠 HIGH | `headings[2]` | (Không có trong headings của bản vi) | ATK 딘호아에서 근무하던 시기 호찌민 주석, 당과 국가, 전선, 군대 및 중앙 기관 지도자들의 활동을 위한 것이다... | `array_mismatch` | Mảng headings tiếng Hàn có 13 phần tử (bản vi có 12) do đoạn thân bài blocks[9] bị đưa nhầm vào headings[2]. | Xóa phần tử thừa ở headings[2] để khớp 12 mục lục với bản gốc tiếng Việt. |
| `zh` | 🟠 HIGH | `headings[2]` | (Không có trong headings của bản vi) | 用于展示胡志明主席、党和国家、阵线、军队领导人以及各中央机关在定化安全区工作期间的活动... | `array_mismatch` | Mảng headings tiếng Trung có 13 phần tử (bản vi có 12) do đoạn thân bài blocks[9] bị đưa nhầm vào headings[2]. | Xóa phần tử thừa ở headings[2] để khớp 12 mục lục với bản gốc tiếng Việt. |
| `de` | 🟡 MEDIUM | `headings[4..6], blocks[22..24]` | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa được dịch sang tiếng Đức. | Historische Stätte Phạm Văn Đồng; Gemeinschaftshaus Quặng; Gedenkstätte Gefängnis Chợ Chu |
| `en` | 🟡 MEDIUM | `headings[4..6], blocks[22..24]` | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa được dịch sang tiếng Anh. | Phạm Văn Đồng Historical Relic Site; Quặng Village Communal House Historical Relic; Chợ Chu Prison Relic |
| `es` | 🟡 MEDIUM | `headings[4..6], blocks[22..24]` | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa được dịch sang tiếng Tây Ban Nha. | Sitio histórico de Phạm Văn Đồng; Casa comunal de Quặng; Vestigio de la prisión de Chợ Chu |
| `fr` | 🟡 MEDIUM | `headings[4..6], blocks[22..24]` | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa được dịch sang tiếng Pháp. | Site historique de Phạm Văn Đồng; Maison communale de Quặng; Vestige de la prison de Chợ Chu |
| `ja` | 🟡 MEDIUM | `blocks` | blocks[8..10]: Một phần quan trọng của / hệ thống trưng bày... / làm việc trong điều kiện đơn sơ... | blocks[8]: 展示システムの重要な部分は、ATKディンホアでの活動期間におけるホー・チ・ミン主席... | `array_mismatch` | Mảng blocks tiếng Nhật chỉ có 28 phần tử so với 30 ở tiếng Việt do gộp 3 block (blocks[8..10]) thành 1 block (blocks[8]). | Tách blocks[8] thành 3 block tương ứng với cấu trúc đoạn văn của bản gốc tiếng Việt. |
| `ja` | 🟡 MEDIUM | `headings[4..6], blocks[20..22]` | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa được dịch sang tiếng Nhật. | ファム・ヴァン・ドン歴史遺跡区; クアン村亭歴史遺跡; チョーチュー刑務所遺跡 |
| `ko` | 🟡 MEDIUM | `headings[4..6], blocks[22..24]` | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa được dịch sang tiếng Hàn. | 팜반동 역사유적지; 꽝 마을 정자 역사유적; 쩌쭈 감옥 유적 |
| `zh` | 🟡 MEDIUM | `headings[4..6], blocks[22..24]` | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | Khu di tích lịch sử Phạm Văn Đồng; Di tích lịch sử Đình làng Quặng; Di tích Nhà tù Chợ Chu | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa được dịch sang tiếng Trung. | 范文同历史遗迹区; 逛村亭历史遗迹; 楚朱监狱遗迹 |
