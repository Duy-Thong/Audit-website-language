# Báo cáo Audit Đa ngôn ngữ: Đền Phật Ngọc - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/den-phat-ngoc`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/den-phat-ngoc
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:41:43
- **Tổng số lỗi phát hiện**: `3`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/den-phat-ngoc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/den-phat-ngoc` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/den-phat-ngoc` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/den-phat-ngoc` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/den-phat-ngoc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/den-phat-ngoc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/den-phat-ngoc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **JA** | `/ja/van-hoa/an-giang/den-phat-ngoc` | `description` | Đền Phật Ngọc tọa lạc trong quần thể Khu du lịch Cáp treo Núi Sam, nổi bật với không gian tâm linh hiện đại và hoành tráng. Nơi đây tôn trí pho tượng Phật... | 玉仏寺はサム山ロープウェイ観光地区の複合施設内に位置し、現代的で壮麗な霊的空間で際立っています。ここには精巧に彫刻された一枚岩の玉仏像が祀られ、厳粛で清浄な感覚をもたらします。寺院エリアから、訪問者はチャウドック地方の広大な自然の全景を眺めることができます。 | 🟡 MEDIUM | `unnatural_phrasing` | Bản dịch thêm thông tin không có trong bản gốc (đoạn về tượng một khối ngọc và tầm nhìn ra Châu Đốc). **→ Gợi ý:** 玉仏寺はサム山ロープウェイ観光地区の複合施設内に位置し、現代的で壮麗な霊的空間で際立っています。ここには、平和の象徴である玉仏像が祀られています。 |
| **KO** | `/ko/van-hoa/an-giang/den-phat-ngoc` | `description` | Đền Phật Ngọc tọa lạc trong quần thể Khu du lịch Cáp treo Núi Sam, nổi bật với không gian tâm linh hiện đại và hoành tráng. Nơi đây tôn trí pho tượng Phật... | 옥불사는 삼산 케이블카 관광단지 내에 위치해 있으며, 현대적이고 웅장한 영적 공간으로 두드러집니다. 이곳에는 정교하게 조각된 통옥불상이 봉안되어 있어 존엄하고 청정한 느낌을 줍니다. 사찰 구역에서 방문객들은 쩌우독 지역의 광활한 자연 풍경을 한눈에 내려다볼 수 있습니다. | 🟡 MEDIUM | `unnatural_phrasing` | Bản dịch thêm thông tin không có trong bản gốc (đoạn về tượng một khối ngọc và tầm nhìn ra Châu Đốc). **→ Gợi ý:** 옥불사는 삼산 케이블카 관광단지 내에 위치해 있으며, 현대적이고 웅장한 영적 공간으로 두드러집니다. 이곳에는 평화의 상징인 옥불상이 봉안되어 있습니다. |
| **ZH** | `/zh/van-hoa/an-giang/den-phat-ngoc` | `description` | Đền Phật Ngọc tọa lạc trong quần thể Khu du lịch Cáp treo Núi Sam, nổi bật với không gian tâm linh hiện đại và hoành tráng. Nơi đây tôn trí pho tượng Phật... | 玉佛寺坐落于三山缆车旅游区建筑群内，以现代而宏伟的灵性空间著称。这里供奉着一尊整块玉石精雕而成的玉佛像，带来庄严与清净之感。从寺庙区域，游客可以放眼欣赏朱笃地区广袤的自然全景。 | 🟡 MEDIUM | `unnatural_phrasing` | Bản dịch thêm thông tin không có trong bản gốc (đoạn về tượng một khối ngọc và tầm nhìn ra Châu Đốc). **→ Gợi ý:** 玉佛寺坐落于三山缆车旅游区建筑群内，以现代而宏伟的灵性空间著称。这里供奉着一尊玉佛像。 |
