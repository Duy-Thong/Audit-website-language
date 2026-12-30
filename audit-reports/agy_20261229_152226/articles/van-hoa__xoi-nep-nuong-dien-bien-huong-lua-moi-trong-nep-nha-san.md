# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san`

- **Route:** `/van-hoa/xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san | 🔵 LOW | 2 | 0 | 0 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san | 🔵 LOW | 2 | 0 | 0 | 2 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/xoi-nep-nuong-dien-bien-huong-lua-moi-trong-nep-nha-san | 🟠 HIGH | 2 | 1 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings[5], blocks[5], blocks[26], blocks[29], blocks[34]` | Mùa cơm mới của người Thái Đen | La temporada de arroz nuevo del pueblo tailandés negro | `cultural_term` | Dịch sai dân tộc 'người Thái' / 'người Thái Đen' thành 'tailandés' / 'tailandés negro' (người Thái Lan), mâu thuẫn với 'pueblo thái' ở các đoạn trước. | Dùng 'pueblo thái' và 'pueblo thái negro' (hoặc 'los thái negros'). |
| `ja` | 🟠 HIGH | `blocks[26]` | Trên mâm cơm của người Thái, xôi nếp nương còn được ăn cùng pa pỉnh tộp (cá nướng gập). | タイ族の食卓では、もち米のもち米（コメ）はパ・ピン・トップ（折りたたみ焼き魚）と一緒に食べられる。 | `mistranslation` | Dịch máy bị lặp chữ vô nghĩa 'もち米のもち米（コメ）' cho cụm 'xôi nếp nương'. | タイ族の食卓では、山地糯米のおこわ（蒸し糯米）はパ・ピン・トップ（折りたたみ焼き魚）と一緒に食べられる。 |
| `fr` | 🟡 MEDIUM | `blocks[23]` | ...người Thái còn chấm xôi với chẩm chéo, thứ gia vị mang mùi mắc khén đặc trưng. | ...les Thái trempent aussi le xôi dans le chẩm chéo, cette condiment au parfum caractéristique de mắc khén. | `grammar` | Sai giống ngữ pháp tiếng Pháp: 'condiment' là danh từ giống đực (le condiment), không dùng 'cette'. | ...ce condiment au parfum caractéristique de mắc khén. |
| `ja` | 🟡 MEDIUM | `blocks[27]` | Xôi nếp nương dẻo thơm ăn cùng cá nướng gập đậm vị núi rừng. | 柔らかく香り高いもち米（コメ）と、山と森の味わいが濃い折りたたみ焼き魚。 | `mistranslation` | Dịch 'xôi nếp nương' thành 'もち米（コメ）' (gạo nếp sống) thay vì xôi/cơm nếp đồ. | 柔らかく香り高い山地蒸し糯米と、山と森の味わいが濃い折りたたみ焼き魚。 |
| `zh` | 🟡 MEDIUM | `blocks[29]` | ...người Thái Đen ở Điện Biên lại sửa soạn tổ chức lễ Mừng cơm mới (Pạt tông khẩu mấư). | ...Điện Biên的黑泰人便着手筹办新米节（Pạt tông khẩu mấư）。 | `untranslated_fragment` | Sót địa danh tiếng Việt có dấu 'Điện Biên' giữa câu tiếng Trung, trong khi các đoạn khác đều dịch là 奠边/奠边府. | ...奠边府的黑泰人便着手筹办新米节（Pạt tông khẩu mấư）。 |
| `de` | 🔵 LOW | `blocks[26]` | Trên mâm cơm của người Thái, xôi nếp nương còn được ăn cùng pa pỉnh tộp (cá nướng gập). | Auf dem EssensTablett der Thai wird Klebreis aus dem Bergfeld auch mit pa pỉnh tộp... | `orthography` | Viết hoa sai quy tắc CamelCase giữa từ ghép tiếng Đức ('EssensTablett'); tương tự 'OpferTablett' ở blocks[32] và [33]. | Essenstablett (và Opfertablett ở blocks[32], [33]). |
| `de` | 🔵 LOW | `headings, blocks` | (vi có 5 headings và 35 blocks) | Xôi Nếp Nương Điện Biên – Der Duft des neuen Reises im Haus auf Stelzen | `array_mismatch` | de có 6 headings (vs 5) và 36 blocks (vs 35) do chèn thêm tiêu đề bài viết đã dịch ở headings[1] và blocks[4]. | Đồng bộ số phần tử headings và blocks giữa vi và bản dịch. |
| `en` | 🔵 LOW | `headings, blocks` | (vi có 5 headings và 35 blocks) | Điện Biên Upland Sticky Rice – The Fragrance of New Rice in the Stilt House | `array_mismatch` | en có 6 headings (vs 5) và 36 blocks (vs 35) do chèn thêm tiêu đề bài viết đã dịch ở headings[1] và blocks[4]. | Đồng bộ số phần tử headings và blocks giữa vi và bản dịch. |
| `es` | 🔵 LOW | `headings, blocks` | (vi có 5 headings và 35 blocks) | Xôi Nếp Nương Điện Biên – Aroma de arroz nuevo en la casa de pilotes | `array_mismatch` | es có 6 headings (vs 5) và 36 blocks (vs 35) do chèn thêm tiêu đề bài viết đã dịch ở headings[1] và blocks[4]. | Đồng bộ số phần tử headings và blocks giữa vi và bản dịch. |
| `fr` | 🔵 LOW | `headings, blocks` | (vi có 5 headings và 35 blocks) | Xôi Nếp Nương Điện Biên – Le parfum du riz nouveau dans la maison sur pilotis | `array_mismatch` | fr có 6 headings (vs 5) và 36 blocks (vs 35) do chèn thêm tiêu đề bài viết đã dịch ở headings[1] và blocks[4]. | Đồng bộ số phần tử headings và blocks giữa vi và bản dịch. |
| `ja` | 🔵 LOW | `headings, blocks` | (vi có 5 headings và 35 blocks) | ディエンビエンの山地糯米 – 高床式住居に漂う新米の香り | `array_mismatch` | ja có 6 headings (vs 5) và 36 blocks (vs 35) do chèn thêm tiêu đề bài viết đã dịch ở headings[1] và blocks[4]. | Đồng bộ số phần tử headings và blocks giữa vi và bản dịch. |
| `ko` | 🔵 LOW | `blocks[26]` | Cá được nhồi mắc khén, sả, gừng và rau thơm vào bụng... | 생선 배 속에 마크켄, 레몬그라스, 생강, 향채를 채워 넣은 뒤... | `terminology_inconsistency` | Phiên âm 'mắc khén' thành '마크켄', không nhất quán với '맥켄' ở các đoạn blocks[23]-[25] ngay trước đó. | Thống nhất dùng '맥켄'. |
| `ko` | 🔵 LOW | `headings, blocks` | (vi có 5 headings và 35 blocks) | 디엔비엔 찹쌀밥 – 고상 가옥 안에 깃든 새벼의 향기 | `array_mismatch` | ko có 6 headings (vs 5) và 36 blocks (vs 35) do chèn thêm tiêu đề bài viết đã dịch ở headings[1] và blocks[4]. | Đồng bộ số phần tử headings và blocks giữa vi và bản dịch. |
| `zh` | 🔵 LOW | `headings, blocks` | (vi có 5 headings và 35 blocks) | 奠边府山地糯米——高脚屋里的新米香 | `array_mismatch` | zh có 6 headings (vs 5) và 36 blocks (vs 35) do chèn thêm tiêu đề bài viết đã dịch ở headings[1] và blocks[4]. | Đồng bộ số phần tử headings và blocks giữa vi và bản dịch. |
