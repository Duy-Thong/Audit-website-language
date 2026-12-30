# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac`

- **Route:** `/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | Giữa những bản làng nằm dưới chân núi, bên những dòng suối uốn quanh vùng Tây Bắc... | blocks[4]: Fußspuren der Lao auf dem vietnamesischen Land | `array_mismatch_missing_intro` | blocks có 47 phần tử so với 48 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). | Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 48 phần tử với bản tiếng Việt. |
| `en` | 🟠 HIGH | `blocks` | Giữa những bản làng nằm dưới chân núi, bên những dòng suối uốn quanh vùng Tây Bắc... | blocks[4]: Footprints of the Lao people on Vietnamese soil | `array_mismatch_missing_intro` | blocks có 47 phần tử so với 48 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). | Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 48 phần tử với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks` | Giữa những bản làng nằm dưới chân núi, bên những dòng suối uốn quanh vùng Tây Bắc... | blocks[4]: Huellas lao en la tierra de Vietnam | `array_mismatch_missing_intro` | blocks có 47 phần tử so với 48 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). | Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 48 phần tử với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks` | Giữa những bản làng nằm dưới chân núi, bên những dòng suối uốn quanh vùng Tây Bắc... | blocks[4]: Les traces du peuple Lao sur le territoire vietnamien | `array_mismatch_missing_intro` | blocks có 47 phần tử so với 48 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). | Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 48 phần tử với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `blocks` | Giữa những bản làng nằm dưới chân núi, bên những dòng suối uốn quanh vùng Tây Bắc... | blocks[4]: ベトナムの地に刻まれたラオ族の足跡 | `array_mismatch_missing_intro` | blocks có 47 phần tử so với 48 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). | Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 48 phần tử với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks` | Giữa những bản làng nằm dưới chân núi, bên những dòng suối uốn quanh vùng Tây Bắc... | blocks[4]: 베트남 땅 위의 라오족 발자취 | `array_mismatch_missing_intro` | blocks có 47 phần tử so với 48 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). | Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 48 phần tử với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `blocks` | Giữa những bản làng nằm dưới chân núi, bên những dòng suối uốn quanh vùng Tây Bắc... | blocks[4]: 老挝人在越南土地上的足迹 | `array_mismatch_missing_intro` | blocks có 47 phần tử so với 48 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). | Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 48 phần tử với bản tiếng Việt. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Bộ trang phục gồm khăn đội đầu, áo và quần kiểu lá tọa | The outfit consists of a headscarf, shirt and leaf-shaped trousers | `mistranslation_cultural_term` | 'quần kiểu lá tọa' bị dịch sai nghĩa đen thành 'leaf-shaped trousers' (quần hình chiếc lá). | Sửa thành 'wide-legged traditional trousers (quần lá tọa)'. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Lời ca, điệu múa – nhịp sống ngân vang nơi bản làng | ラオ族の精神生活において、民謡と民族舞踊は重要な位置を占め、共同体の集い、祭り、出会いの場に現れる。同胞の民謡の宝庫には、lăm、khắp、kạp、ăn nẳng xử…など多くのジャンルがある。各ジャンルは独自の趣を持ち、それぞれの地方や | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (ラオ族の精神生活において、民謡と民族舞踊は重要な位置を占め、共同体の集い、祭り、出会いの場に現れる。同胞の民謡の宝庫には、lăm、khắp、kạp、ăn, nẳng, xử…など多くのジャンルがある。各ジャンルは独自の趣を持ち、それぞれの地方や演奏の状況に結びついている。歌を通じて、人々は家族の情愛、男女の愛、生活の中の物語、そして何世代にもわたって蓄積された経験を託している。)... | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[5]` | Dấu chân người Lào trên dải đất Việt Nam | ラオ族は、タイ・カダイ語族のタイ・タイ諸語グループに属する住民共同体の一つである。共同体の中では、ラオ族は自らをThay、Thay Duồn、Thay Nhuồnとも呼び、その他の名称としてPhu Thay、Phu Làoも用いられている。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Duồn、Thay, Nhuồnとも呼び、その他の名称としてPhu, Bốc（乾ラオ）とLào, Nọi（小ラオ）の二つの地方集団が存在した。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Lời ca, điệu múa – nhịp sống ngân vang nơi bản làng | 在老挝人的精神生活中，民歌和民间舞蹈占有重要地位，出现在社区活动、节日和聚会场合。同胞的民歌宝库有多种体裁，如lăm、khắp、kạp、ăn nẳng xử等。每种体裁都有独特的色彩，与各个地方和表演情境相关联。通过歌声，人们寄托家庭情感、 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (在老挝人的精神生活中，民歌和民间舞蹈占有重要地位，出现在社区活动、节日和聚会场合。同胞的民歌宝库有多种体裁，如lăm、khắp、kạp、ăn, nẳng, xử等。每种体裁都有独特的色彩，与各个地方和表演情境相关联。通过歌声，人们寄托家庭情感、爱情、生活中的故事以及代代总结的经验。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[28]` | Một trong những dịp lễ quan trọng của người Lào là Tết Bunpimay, thường diễn ra vào giữa tháng 4 dương lịch. Đây là dịp | 除了泼水节，一些地方还有带有社区独特印记的节庆活动。可以提到莱州省老挝人的Bun Vốc Nặm节，与祈求水源和丰收的仪式相关。这样的节庆活动不仅满足精神需求，也是民众相聚、实践习俗和向年轻一代传承文化特色的空间。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vốc, Nặm节，与祈求水源和丰收的仪式相关。这样的节庆活动不仅满足精神需求，也是民众相聚、实践习俗和向年轻一代传承文化特色的空间。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[33]` | Mâm cơm truyền thống của người Lào | 饮食文化中的一大特色是pa-đẹc——按传统方式腌制发酵的鱼。这道菜体现了食品保存经验以及山区生活条件下居民的创造力。此外，拉普（lạp）也是老挝人饮食文化中为人熟知的菜肴，通常由肉类搭配各种调料和香草制成。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (饮食文化中的一大特色是pa-đẹc——按传统方式腌制发酵的鱼。这道菜体现了食品保存经验以及山区生活条件下居民的创造力。此外，拉普（lạp）也是老挝人饮食文化中为人熟知的菜肴，通常由肉类搭配各种调料和香草制成。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Dấu chân người Lào trên dải đất Việt Nam | 老挝族是泰-卡岱语系傣-泰语族群体中的一支。在族群内部，老挝人还自称Thay、Thay Duồn、Thay Nhuồn；其他使用的名称有Phu Thay、Phu Lào。据越南民族学博物馆资料，老挝人约在13至14世纪出现在西北地区，分为两 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Duồn、Thay, Nhuồn；其他使用的名称有Phu, Bốc（旱老挝）和Lào, Nọi（小老挝）。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
