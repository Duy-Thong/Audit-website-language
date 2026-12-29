# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh`

- **Route:** `/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__bao-tang-chung-tich-chien-tranh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Ngọc Hoàng | Ngọc Hoàng Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ngọc Hoàng' \| Thực tế='Ngọc Hoàng Pagoda' \| Chuẩn H1='Ngoc Hoang Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[7]` | Tiền thân của Bảo tàng Chứng tích Chiến tranh là Nhà Trưng bày tội ác Mỹ - Ngụy. | The predecessor of the War Remnants Museum was the House for Display of American-Ngụy Crimes. | `untranslated_term` | Sót từ tiếng Việt có dấu 'Ngụy' giữa câu tiếng Anh, gây khó hiểu cho người đọc quốc tế. | The predecessor of the War Remnants Museum was the Exhibition House of US and Puppet Regime Crimes. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Dinh Độc Lập | 統一会堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Dinh Độc Lập' \| Thực tế='統一会堂' \| Chuẩn H1='独立宮殿' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ngọc Hoàng' \| Thực tế='Ngọc Hoàng寺' \| Chuẩn H1='玉皇寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Bảo tàng Thành phố Hồ Chí Minh | Thành phố Hồ Chí Minh博物館 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (phố, Hồ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[7]` | Tiền thân của Bảo tàng Chứng tích Chiến tranh là Nhà Trưng bày tội ác Mỹ - Ngụy. Đến ngày 4/7/1997, theo Quyết định số 4 | 戦争証跡博物館の前身は「米国・傀儡政権の罪悪展示館」でした。1997年7月4日、ホーチミン市人民委員会の決定第4879/QĐ-UBND号により、展示館は戦争証跡博物館に改組されました。運営の過程で、戦争証跡博物館は退役軍人、元政治犯、従軍記 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (戦争証跡博物館の前身は「米国・傀儡政権の罪悪展示館」でした。1997年7月4日、ホーチミン市人民委員会の決定第4879/QĐ-UBND号により、展示館は戦争証跡博物館に改組されました。運営の過程で、戦争証跡博物館は退役軍人、元政治犯、従軍記者、国内外の組織や個人から多くの資料を受け入れました。これらの収集資料には写真、文書、遺物、軍事車両が含まれ、戦争とこの時代の人々の生活に関す... | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Dinh Độc Lập | 통일궁 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Dinh Độc Lập' \| Thực tế='통일궁' \| Chuẩn H1='독립궁' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Ngọc Hoàng | Ngọc Hoàng 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Ngọc Hoàng | Ngọc Hoàng 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ngọc Hoàng' \| Thực tế='Ngọc Hoàng 사찰' \| Chuẩn H1='옥황사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Bảo tàng Thành phố Hồ Chí Minh | Thành phố Hồ Chí Minh 박물관 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (phố, Hồ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | số 28 Võ Văn Tần, phường Xuân Hòa, Thành phố Hồ Chí Minh. | 호치민시 쑤언호아동 보반떤街 28번지에 위치해 있습니다. | `mixed_script` | Trộn chữ Hán '街' vào giữa câu tiếng Hàn thay vì dùng từ tiếng Hàn. | 호치민시 쑤언호아동 보반떤 거리 28번지에 위치해 있습니다. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Tiền thân của Bảo tàng Chứng tích Chiến tranh là Nhà Trưng bày tội ác Mỹ - Ngụy. Đến ngày 4/7/1997, theo Quyết định số 4 | 전쟁 증거 박물관의 전신은 미-괴뢰 만행 전시관이었습니다. 1997년 7월 4일 호치민시 인민위원회의 결정 제4879/QĐ-UBND에 따라 전시관은 전쟁 증거 박물관으로 전환되었습니다. 운영 과정에서 전쟁 증거 박물 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (제4879/QĐ-UBND에) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Dinh Độc Lập | 统一宫 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Dinh Độc Lập' \| Thực tế='统一宫' \| Chuẩn H1='独立宫' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ngọc Hoàng' \| Thực tế='Ngọc Hoàng寺' \| Chuẩn H1='玉皇殿' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Bảo tàng Thành phố Hồ Chí Minh | Thành phố Hồ Chí Minh博物馆 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (phố, Hồ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Tiền thân của Bảo tàng Chứng tích Chiến tranh là Nhà Trưng bày tội ác Mỹ - Ngụy. Đến ngày 4/7/1997, theo Quyết định số 4 | 战争遗迹博物馆的前身是美伪罪行陈列馆。1997年7月4日，根据胡志明市人民委员会第4879/QĐ-UBND号决定，陈列馆改为战争遗迹博物馆。在运营过程中，战争遗迹博物馆接收了许多来自老兵、前政治犯、战地记者以及国内外组织和个人的资料。这些收 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (战争遗迹博物馆的前身是美伪罪行陈列馆。1997年7月4日，根据胡志明市人民委员会第4879/QĐ-UBND号决定，陈列馆改为战争遗迹博物馆。在运营过程中，战争遗迹博物馆接收了许多来自老兵、前政治犯、战地记者以及国内外组织和个人的资料。这些收集来源包括图片、文件、实物和军事装备，有助于补充关于战争及这一时期人们生活的不同视角。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Bảo tàng Chứng tích Chiến tranh - Hồ Chí Minh \| Deep Culture | 전쟁 증거 박물관 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
