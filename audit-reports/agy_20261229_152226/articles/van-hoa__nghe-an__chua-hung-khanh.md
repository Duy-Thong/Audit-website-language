# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/chua-hung-khanh`

- **Route:** `/van-hoa/nghe-an/chua-hung-khanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/chua-hung-khanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__chua-hung-khanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-hung-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/chua-hung-khanh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/chua-hung-khanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/chua-hung-khanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-hung-khanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/chua-hung-khanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/chua-hung-khanh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[12]` | đại hồng chung bằng đồng với đặc điểm ba vành, bốn vũ | eine große Bronzeglocke mit drei Ringen, vier Flügeln, einem Drachengriff | `cultural_term` | 'bốn vũ' (4 núm chuông) bị dịch nhầm thành 'vier Flügeln' (4 cánh). | Sửa 'vier Flügeln' thành 'vier Buckeln' hoặc 'vier Zierbuckeln'. |
| `es` | 🟡 MEDIUM | `blocks[12]` | đại hồng chung bằng đồng với đặc điểm ba vành, bốn vũ | una gran campana de bronce con características de tres anillos, cuatro pétalos, asa de campana en forma de dragón | `cultural_term` | 'bốn vũ' (4 núm chuông) bị dịch nhầm thành 'cuatro pétalos' (4 cánh hoa). | Sửa 'cuatro pétalos' thành 'cuatro protuberancias' hoặc 'cuatro tetones'. |
| `fr` | 🟡 MEDIUM | `blocks[12]` | đại hồng chung bằng đồng với đặc điểm ba vành, bốn vũ | une grande cloche de bronze avec trois anneaux, quatre ailes, une anse en forme de dragon | `cultural_term` | 'bốn vũ' (4 núm chuông) bị dịch nhầm nghĩa 'vũ' (cánh) thành 'quatre ailes' (4 cánh). | Sửa 'quatre ailes' thành 'quatre mamelons' hoặc 'quatre bosses'. |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Điểm nổi bật của chùa Hưng Khánh hiện nay không nằm ở việc bảo tồn nguyên vẹn một quần thể kiến trúc cổ, bởi ngôi chùa c | 現在のフンカイン寺の際立った点は、古建築群を完全に保存していることにはありません。なぜなら、 旧寺は1950年頃に解体された からです。Giác Ngộに掲載された資料によれば、かつての寺には古い仏像や大きな銅製の大洪鐘がありましたが、多く | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Ngộに掲載された資料によれば、かつての寺には古い仏像や大きな銅製の大洪鐘がありましたが、多くの貴重な遺物は現在行方不明となっています。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | đại hồng chung bằng đồng với đặc điểm ba vành, bốn vũ | 三環四宇、龍の形をした鐘の把手を持つ銅製の大洪鐘 | `cultural_term` | 'bốn vũ' (4 núm chuông, Hán-Việt: 四乳) bị dịch nhầm thành '四宇' (bốn mái hiên). | Sửa '四宇' thành '四乳'. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | đại hồng chung bằng đồng với đặc điểm ba vành, bốn vũ | 삼환(三環), 사우(四禹), 용 머리 모양의 종걸이를 특징으로 하는 청동 대홍종 | `cultural_term` | 'bốn vũ' (4 núm chuông) bị phiên âm Hán tự sai thành '사우(四禹)' (Vua Vũ). | Sửa '사우(四禹)' thành '사유(四乳)' hoặc '4개의 유두(종 유두)'. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | tọa lạc tại làng Yên Nậu, xã Hưng Nguyên Nam, tỉnh Nghệ An | 兴庆寺坐落于安耨村， 乂安省兴原南县 。 | `wrong_admin_unit` | Dịch sai đơn vị hành chính: 'xã Hưng Nguyên Nam' bị dịch thành '兴原南县' (huyện). | Sửa '兴原南县' thành '兴原南乡' hoặc '兴原南社'. |
| `es` | 🔵 LOW | `blocks[11]` | hệ thống khung vì kèo gỗ lim cổ | el sistema de estructura de madera de caoba antigua | `mistranslation` | Dịch sai tên loại gỗ: 'gỗ lim' (ironwood) bị dịch thành 'caoba' (gỗ gụ/mahogany). | Sửa 'madera de caoba' thành 'madera de hierro (lim)'. |
