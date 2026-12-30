# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi`

- **Route:** `/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi | 🔵 LOW | 2 | 0 | 0 | 2 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi | 🟠 HIGH | 4 | 3 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi | 🔵 LOW | 2 | 0 | 0 | 2 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[22], blocks[23], blocks[24]` | rượu cần | チューハイ（竹筒酒） / チューハイ | `cultural_term_mistranslation` | Dịch 'rượu cần' thành 'チューハイ' (Chūhai - đồ uống có cồn pha chế kiểu Nhật), gây hiểu lầm hoàn toàn về văn hóa ẩm thực. | Dịch thành 'ルオウ・カン（壺酒）' hoặc '壺酒（ルオウ・カン）'. |
| `zh` | 🟠 HIGH | `blocks[33]` | những ngôi nhà ở được bố trí thành hình vành khuyên | 住房被 arranged 成环形 | `untranslated_english_leak` | Động từ tiếng Anh 'arranged' bị lọt nguyên văn vào giữa câu tiếng Trung. | Sửa thành '排列' hoặc '布置'. |
| `zh` | 🟠 HIGH | `description, blocks[4]` | Nơi ngã ba biên giới Việt Nam, Lào và Campuchia | 在越南、老挝和柬埔寨三国边境的Việt Nam | `mistranslation_and_untranslated` | Vừa dịch '越南' vừa giữ thừa '的Việt Nam' ở cuối cụm từ, khiến câu tối nghĩa và sót từ tiếng Việt có dấu. | Sửa thành '在越南、老挝和柬埔寨三国交界处'. |
| `zh` | 🟠 HIGH | `headings[6], blocks[27], blocks[33], blocks[34], blocks[39]` | Nhà rông | communal house | `untranslated_english_leak` | Từ tiếng Anh 'communal house' bị lọt nguyên văn vào trong bản dịch tiếng Trung ở nhiều đoạn và tiêu đề. | Dịch sang tiếng Trung là '公共屋' hoặc '公房' (như đã dùng ở blocks[49]). |
| `de` | 🟡 MEDIUM | `blocks[13]` | áo chui đầu, tay ngắn, khoét cổ | ein ärmelloses Überziehgewand mit kurzen Ärmeln | `mistranslation` | Tự mâu thuẫn về nghĩa: 'ärmelloses' (không tay) đi cùng 'mit kurzen Ärmeln' (tay ngắn) trong khi bản gốc chỉ nói 'tay ngắn'. | Xóa 'ärmelloses', sửa thành 'ein Überziehgewand mit kurzen Ärmeln'. |
| `ja` | 🟡 MEDIUM | `blocks[19], blocks[20]` | đọt mây | マタタビの若芽 | `mistranslation` | Dịch sai thực vật: 'đọt mây' (ngọn mây/đọt cây mây) bị dịch thành 'マタタビの若芽' (chồi cây matatabi/silver vine). | Dịch thành 'トウ（籐）の若芽'. |
| `ja` | 🟡 MEDIUM | `blocks[49], blocks[50], blocks[51]` | người Brâu | Brâu族 | `mixed_script` | Trộn chữ Latin có dấu 'Brâu' với chữ Hán Nhật '族', không nhất quán với 'ブラウ族' ở các đoạn trên. | Đổi thành 'ブラウ族'. |
| `ja` | 🟡 MEDIUM | `description, blocks[4]` | Nơi ngã ba biên giới Việt Nam, Lào và Campuchia | Việt Nam、ラオス、カンボジアの三国国境の地で | `untranslated_term` | Tên quốc gia 'Việt Nam' bị sót nguyên tiếng Việt có dấu giữa câu tiếng Nhật. | Sửa thành 'ベトナム'. |
| `ja` | 🟡 MEDIUM | `headings[10..12], blocks[53..55]` | Chùa Khánh Vân / Chùa Phổ Hải / Nhà thờ Quảng Ngãi | Khánh Vân寺 / Phổ Hải寺 / Quảng Ngãi大聖堂 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán Nhật ở mục Địa điểm gần đây. | Chuyển sang katakana/chữ Hán nhất quán: 'カインヴァン寺', 'フォハイ寺', 'クアンガイ教会'. |
| `ko` | 🟡 MEDIUM | `blocks[19], blocks[20]` | măng, đọt mây | 죽순, 산죽순 | `mistranslation` | 'Đọt mây' (đọt cây mây/song) bị dịch nhầm thành '산죽순' (măng trúc núi). | Dịch thành '등나무 순'. |
| `ko` | 🟡 MEDIUM | `description, blocks[4]` | Nơi ngã ba biên giới Việt Nam, Lào và Campuchia | Việt Nam, 라오스, 캄보디아의 국경 삼합점에서 | `untranslated_term` | Tên quốc gia 'Việt Nam' bị sót nguyên tiếng Việt có dấu giữa câu tiếng Hàn. | Sửa thành '베트남'. |
| `ko` | 🟡 MEDIUM | `headings[10..12], blocks[53..55]` | Chùa Khánh Vân / Chùa Phổ Hải / Nhà thờ Quảng Ngãi | Khánh Vân 사찰 / Phổ Hải 사찰 / Quảng Ngãi 대성당 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với tiếng Hàn ở mục Địa điểm gần đây. | Chuyển sang tiếng Hàn nhất quán: '카인반 사원', '포하이 사찰', '꽝응아이 성당'. |
| `zh` | 🟡 MEDIUM | `headings[10..12], blocks[53..55]` | Chùa Khánh Vân / Chùa Phổ Hải / Nhà thờ Quảng Ngãi | Khánh Vân寺 / Phổ Hải寺 / Quảng Ngãi大教堂 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ở mục Địa điểm gần đây. | Dịch sang chữ Hán nhất quán: '庆云寺', '普海寺', '广义教堂'. |
| `en` | 🔵 LOW | `blocks[19], blocks[20]` | măng, đọt mây | bamboo shoots, đọt mây | `untranslated_term` | Sót từ tiếng Việt 'đọt mây' chưa dịch trong câu tiếng Anh. | Dịch thành 'rattan shoots'. |
| `en` | 🔵 LOW | `blocks[48], blocks[50]` | diễn tấu cồng chiêng | playing the cồng chiêng / performing the cồng chiêng | `untranslated_term` | Sót từ tiếng Việt 'cồng chiêng' chưa dịch trong câu tiếng Anh. | Dịch thành 'gongs'. |
| `es` | 🔵 LOW | `blocks[47]` | nghề dệt thổ cẩm | El tejido de thổ cẩm | `untranslated_term` | Sót từ tiếng Việt 'thổ cẩm' chưa dịch trong câu tiếng Tây Ban Nha (các đoạn trên đều dịch là 'brocado'). | Sửa thành 'El tejido de brocado'. |
| `es` | 🔵 LOW | `blocks[48], blocks[50]` | diễn tấu cồng chiêng | interpretar el cồng chiêng / interpretan juntos el cồng chiêng | `untranslated_term` | Sót từ tiếng Việt 'cồng chiêng' chưa dịch giữa câu tiếng Tây Ban Nha. | Dịch thành 'gongs'. |
