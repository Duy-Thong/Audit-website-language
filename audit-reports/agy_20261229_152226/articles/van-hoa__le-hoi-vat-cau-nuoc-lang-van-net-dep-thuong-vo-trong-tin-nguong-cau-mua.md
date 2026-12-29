# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua`

- **Route:** `/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội vật cầu nước làng Vân... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: Das Wasser-Cầu-Fest im Dorf Vân... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Đức ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `en` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội vật cầu nước làng Vân... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: The Vân Village Water Ball... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Anh ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `es` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội vật cầu nước làng Vân... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: Festival de lucha por la pelota... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Tây Ban Nha ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `fr` | 🟡 MEDIUM | `blocks[18]` | người cầm trịch lại gõ những tiếng “cắc, cắc” | le arbitre frappe des « cắc, cắc » | `grammar` | Sai ngữ pháp tiếng Pháp: thiếu lược âm trước nguyên âm ('le arbitre' thay vì 'l'arbitre'). | Sửa 'le arbitre' thành 'l'arbitre'. |
| `fr` | 🟡 MEDIUM | `blocks[23]` | Đông đảo người dân và du khách tập trung | Une foule de habitants et de visiteurs se rassemble | `grammar` | Sai ngữ pháp tiếng Pháp: 'habitants' bắt đầu bằng 'h' câm nên phải lược âm thành 'd'habitants'. | Sửa 'de habitants' thành 'd'habitants'. |
| `fr` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội vật cầu nước làng Vân... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: La lutte à la balle dans l'eau... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Pháp ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `ja` | 🟡 MEDIUM | `blocks[21]` | nghi thức và lề luật vật cầu | 物取り相撲の儀式と作法 | `mistranslation` | Đoạn cuối (blocks[21,22,24]) dịch nhầm 'vật cầu' thành '物取り相撲' (vật lấy đồ) thay vì '鞠相撲' như phần đầu. | Thống nhất dùng '鞠相撲' / '水鞠相撲' xuyên suốt bài. |
| `ja` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội vật cầu nước làng Vân... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: ヴァン村の水鞠相撲祭り... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Nhật ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `ko` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội vật cầu nước làng Vân... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: 반(Vân) 마을의 물 씨름 축제... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Hàn ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | trao truyền những nghi thức và lề luật vật cầu | 物球仪式的传承 | `mistranslation` | Đoạn cuối (blocks[21,22,24]) dịch nhầm chữ 'vật' (vật lộn) thành '物' (vật thể) trong '物球'/'水物球会'. | Thống nhất dùng '球摔跤'/'水球摔跤会' như phần đầu bài. |
| `zh` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội vật cầu nước làng Vân... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: 云村水球摔跤节... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Trung ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `es` | 🔵 LOW | `blocks[22]` | Theo hương ước, làng Vân bốn năm mở hội vật cầu nước một lần | Según el hương ước, la aldea Vân celebra el festival de vật cầu nước una vez cada cuatro años. | `untranslated_term` | Đoạn cuối (blocks[21-24]) để sót nhiều từ tiếng Việt chưa dịch như 'hương ước', 'vật cầu nước', 'dân ca Quan họ', 'lộc bùn'. | Dịch sang tiếng Tây Ban Nha (vd: 'estatuto de la aldea', 'lucha por la pelota en el agua'). |
| `fr` | 🔵 LOW | `blocks[22]` | Theo hương ước, làng Vân bốn năm mở hội vật cầu nước một lần | Selon la coutume du village, Vân organise la fête du vật cầu nước tous les quatre ans. | `untranslated_term` | Đoạn cuối (blocks[21-24]) để sót nhiều từ tiếng Việt chưa dịch như 'vật cầu nước', 'dân ca Quan họ Bắc Ninh', 'lộc bùn'. | Dịch hoặc chú thích rõ (vd: 'chants folkloriques Quan họ de Bắc Ninh', 'bénédiction de la boue'). |
| `ko` | 🔵 LOW | `blocks[21]` | nghi thức và lề luật vật cầu bắt đầu từ khi các xóm tuyển chọn quân cầu | 쩐꺼우(tranh cầu) 의식과 규율을 전수하는 일이 각 촌락에서 꾸언 꺼우(quân cầu)를... | `untranslated_term` | Đoạn này chuyển sang phiên âm '쩐꺼우(tranh cầu)' và '꾸언 꺼우(quân cầu)' thay vì dùng '씨름'/'씨름꾼' như các đoạn trước. | Thống nhất dùng '물 씨름' và '씨름꾼' để đồng bộ với toàn bài. |
