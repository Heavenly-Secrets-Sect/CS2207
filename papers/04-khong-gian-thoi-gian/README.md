# Không gian – thời gian

311 bài: [nghiên cứu](nghien-cuu.md) 184, [ứng dụng](ung-dung.md) 127. Quy ước và cách phân loại: [`../README.md`](../README.md).

| Năm | Nghiên cứu | Ứng dụng |
|---|---|---|
| 2022 | 15 | 28 |
| 2023 | 21 | 23 |
| 2024 | 29 | 13 |
| 2025 | 44 | 16 |
| 2026 | 75 | 47 |

## Hướng con

- Dự báo giao thông và đô thị: GNN, Transformer quy mô lớn, chuyển giao giữa các thành phố, dữ liệu lệch phân phối.
- Quỹ đạo và di chuyển của con người: biểu diễn, đo tương đồng, khôi phục, sinh quỹ đạo và dự đoán điểm đến.
- Gọi xe, giao hàng và logistics: ETA, dự đoán lộ trình, điều phối đơn và phân vùng giao hàng.
- Điều khiển giao thông và quy hoạch đô thị bằng học tăng cường: đèn tín hiệu, trạm sạc, đường sá.
- Mô hình nền tảng và LLM cho đô thị: dự báo zero-shot, biểu diễn vùng, benchmark và agent lập lộ trình.
- Thời tiết, khí hậu và môi trường: dự báo cực đoan, tăng độ phân giải, ngập lụt, đại dương và phát thải.

## Bài nên xem trước

Xếp theo mức nên chọn để làm demo. "Gợi ý 3 ứng dụng" là đề xuất, không phải khẳng định của bài báo.

| # | Bài | Năm | Loại | Độ khó |
|---|---|---|---|---|
| 1 | ImputeFormer: Low Rankness-Induced Transformers for Generalizable Spatiotemporal Imputation | 2024 | Nghiên cứu | Dễ |
| 2 | Collaborative Deterministic-Probabilistic Learning for Real-World Spatiotemporal Dynamics | 2026 | Ứng dụng | Vừa |
| 3 | Urban Region Representation Learning with OpenStreetMap Building Footprints | 2023 | Nghiên cứu | Dễ nếu đánh giá embedding có sẵn |
| 4 | LaDe: The First Comprehensive Last-mile Express Dataset from Industry | 2024 | Ứng dụng | Dễ |
| 5 | UniST: A Prompt-Empowered Universal Model for Urban Spatio-Temporal Prediction | 2024 | Nghiên cứu | Vừa |
| 6 | Spatio-temporal Diffusion Point Processes | 2023 | Nghiên cứu | Vừa |
| 7 | Efficient Large-Scale Traffic Forecasting with Transformers: A Spatial Data Management Perspective | 2025 | Nghiên cứu | Vừa |
| 8 | Uncertainty Quantification of Sparse Travel Demand Prediction with Spatial-Temporal Graph Neural Networks | 2022 | Ứng dụng | Vừa |

### 1. [ImputeFormer: Low Rankness-Induced Transformers for Generalizable Spatiotemporal Imputation](https://doi.org/10.1145/3637528.3671751)

Tong Nie và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2312.01728).

Điền dữ liệu thiếu trong chuỗi không gian–thời gian (giao thông, điện mặt trời, công tơ, chất lượng không khí). Đưa tính hạng thấp (low-rank) vào Transformer để cân bằng giữa giả định cấu trúc và khả năng biểu diễn.

- **Code:** <https://github.com/tongnie/ImputeFormer> (57 sao, MIT, push 08/05/2025; official, README ghi đúng tên bài KDD'24. Có thêm bản cài lại trong thư viện PyPOTS (bên thứ ba, 2.107 sao, BSD-3, push 25/12/2026), đã thấy thư mục pypots/imputation/imputeformer. Đã kiểm 26/12/2026 bằng gh (README/cây file); chưa chạy.)
- **Dữ liệu:** METR-LA, PEMS-BAY, PEMS03/04/07/08, chất lượng không khí AQI (repo có config cho từng bộ); có thể tự che dữ liệu để đo sai số
- **Gợi ý 3 ứng dụng:** Bù số liệu cảm biến giao thông bị mất; Bù số liệu trạm quan trắc không khí; Bù chỉ số công tơ điện hoặc sản lượng điện mặt trời
- **Độ khó:** Dễ–Vừa: ý tưởng dễ minh họa; dùng PyPOTS tránh được môi trường conda cũ của repo gốc
- **Rủi ro:** Bản PyPOTS có thể cho kết quả khác repo gốc; cần nói rõ đang dùng bản nào và so với nội suy tuyến tính, SAITS, BRITS

### 2. [Collaborative Deterministic-Probabilistic Learning for Real-World Spatiotemporal Dynamics](https://doi.org/10.1145/3770855.3818828)

Zhi Sheng và cộng sự, KDD 2026, track AI4S.

CoST dự báo xác suất cho hệ không gian–thời gian: mô hình tất định dự báo xu hướng trung bình, mô hình khuếch tán nhỏ chỉ học phần dư nên có khoảng bất định với chi phí thấp hơn.

- **Code:** <https://github.com/tsinghua-fib-lab/CoST> (16 sao, GitHub không nhận diện file license (README có huy hiệu MIT), push 05/02/2026; official, README ghi đúng tên bài và KDD 2026 AI4S. Đã kiểm 26/12/2026 bằng gh (README/cây file); chưa chạy.)
- **Dữ liệu:** Có sẵn trong repo, mỗi file khoảng 2–12 MB: SST (nhiệt độ mặt biển), MobileNJ/MobileSH, BikeDC, CrowdBJ, TaxiBJ, Los_Speed
- **Gợi ý 3 ứng dụng:** Dự báo nhiệt độ mặt biển kèm khoảng tin cậy; Dự báo lưu lượng mạng di động để dự phòng công suất; Dự báo nhu cầu xe đạp/taxi theo vùng
- **Độ khó:** Vừa: phải giải thích diffusion, nhưng dữ liệu nhỏ, có sẵn và torch 2.5.1 còn mới
- **Rủi ro:** Bài mới, ít tài liệu phụ trợ; chưa đo thời gian huấn luyện hai giai đoạn trên T4, README không đưa checkpoint

### 3. [Urban Region Representation Learning with OpenStreetMap Building Footprints](https://doi.org/10.1145/3580305.3599538)

Yi Li và cộng sự, KDD 2023, track RT.

RegionDCL học biểu diễn vùng đô thị không cần nhãn từ hình dạng tòa nhà OpenStreetMap và POI bằng học tương phản hai mức, rồi dùng để suy ra loại sử dụng đất và mật độ dân số.

- **Code:** <https://github.com/LightChaser666/RegionDCL> (36 sao, không có license, push 18/04/2024; official, README ghi đúng tên bài. Đã kiểm 26/12/2026 bằng gh (README/cây file): có sẵn embedding và baseline; chưa chạy.)
- **Dữ liệu:** Singapore và New York đã xử lý, embedding tính sẵn trong repo; dữ liệu gốc từ OpenStreetMap
- **Gợi ý 3 ứng dụng:** Suy luận loại sử dụng đất; Ước lượng mật độ dân số; Tìm khu vực tương tự để chọn địa điểm mở cửa hàng
- **Độ khó:** Dễ nếu đánh giá embedding có sẵn (CPU); Vừa–Khó nếu huấn luyện lại (README khuyên khoảng 16 GB GPU)
- **Rủi ro:** Chỉ dùng embedding sẵn thì demo hơi mỏng; áp dụng cho thành phố Việt Nam phải tự xử lý OSM và huấn luyện lại

### 4. [LaDe: The First Comprehensive Last-mile Express Dataset from Industry](https://doi.org/10.1145/3637528.3671548)

Lixia Wu và cộng sự, KDD 2024, track ADS.

LaDe là bộ dữ liệu giao hàng chặng cuối công khai: 10,677 triệu kiện, 21 nghìn shipper, 6 tháng. Bài kiểm chứng bằng ba tác vụ: dự đoán lộ trình, thời gian đến (ETA) và dự báo đồ thị không gian–thời gian.

- **Code:** <https://github.com/wenhaomin/LaDe> (131 sao, không có license cho code, push 08/11/2026; official, README ghi đúng tên bài, có thư mục cho đủ ba tác vụ. Đã kiểm 26/12/2026 bằng gh (README/cây file); chưa chạy.)
- **Dữ liệu:** Hugging Face Cainiao-AI/LaDe-D (Apache-2.0, không cần xin quyền; Jilin khoảng 2 MB, Yantai khoảng 15 MB dạng parquet) và LaDe-P
- **Gợi ý 3 ứng dụng:** Dự đoán ETA giao hàng; Dự đoán thứ tự giao/nhận của shipper; Dự báo số đơn theo khu vực để xếp nhân sự
- **Độ khó:** Dễ: bắt đầu với Jilin/Yantai trên CPU, ba tác vụ khớp yêu cầu ba ứng dụng
- **Rủi ro:** Đóng góp chính là dữ liệu, không phải thuật toán mới; cần hỏi trước giảng viên có chấp nhận loại bài này không

### 5. [UniST: A Prompt-Empowered Universal Model for Urban Spatio-Temporal Prediction](https://doi.org/10.1145/3637528.3671662)

Yuan Yuan và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2402.11838).

UniST là một mô hình chung cho dự báo không gian–thời gian đô thị: tiền huấn luyện trên nhiều bộ dữ liệu rồi tinh chỉnh bằng prompt theo tri thức không gian–thời gian, nhắm tới few-shot và zero-shot.

- **Code:** <https://github.com/tsinghua-fib-lab/UniST> (236 sao, không có license, push 09/01/2025; official, README ghi đúng tên bài. Đã kiểm 26/12/2026 bằng gh (README/cây file): có hai file trọng số khoảng 9,5 MB; chưa chạy.)
- **Dữ liệu:** Crowd, Cellular, TaxiNYC, TrafficSH... tải qua Google Drive/Tsinghua Cloud (link nêu trong README, chưa thử tải)
- **Gợi ý 3 ứng dụng:** Dự báo dòng người theo ô lưới; Dự báo lưu lượng di động; Dự báo taxi/xe đạp ở nơi ít dữ liệu
- **Độ khó:** Vừa: mô hình nhỏ nhưng có hai giai đoạn và nhiều loại prompt
- **Rủi ro:** README vẫn ghi trọng số 'coming soon' dù thư mục có file, chưa rõ khớp cấu hình nào; tiền huấn luyện đủ dữ liệu có thể quá lâu

### 6. [Spatio-temporal Diffusion Point Processes](https://doi.org/10.1145/3580305.3599511)

Yuan Yuan và cộng sự, KDD 2023, track RT. [arXiv](https://arxiv.org/abs/2305.12403).

DSTPP dùng mô hình khuếch tán để học phân phối chung của thời điểm và vị trí sự kiện tiếp theo, thay vì giả định thời gian và không gian độc lập có điều kiện.

- **Code:** <https://github.com/tsinghua-fib-lab/Spatio-temporal-Diffusion-Point-Processes> (78 sao, không có license, push 25/03/2024; official, README ghi đúng tên bài. Đã kiểm 26/12/2026 bằng gh (README/cây file): có dữ liệu; chưa chạy.)
- **Dữ liệu:** Có sẵn trong repo, vài MB: Earthquake, COVID19, Citibike, Crime
- **Gợi ý 3 ứng dụng:** Dự báo vị trí và thời điểm động đất tiếp theo; Dự báo điểm nóng tội phạm; Dự báo ca bệnh hoặc lượt thuê xe tiếp theo
- **Độ khó:** Vừa–Khó: cần nền tảng về point process và diffusion, dữ liệu thì gọn
- **Rủi ro:** Lệnh mẫu chạy 2.000 epoch, 500 bước lấy mẫu; phải giảm mạnh. PyTorch 1.7.1 cũ, cần sửa để chạy trên Colab

### 7. [Efficient Large-Scale Traffic Forecasting with Transformers: A Spatial Data Management Perspective](https://doi.org/10.1145/3690624.3709177)

Yuchen Fang và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2412.09972).

PatchSTG dự báo giao thông quy mô lớn bằng Transformer: chia cảm biến phân bố không đều thành các patch bằng KDTree, rồi luân phiên attention trong patch và giữa các patch để giảm chi phí.

- **Code:** <https://github.com/LMissher/PatchSTG> (93 sao, MIT, push 30/11/2025; official, README ghi đúng tên bài KDD'25. Đã kiểm 26/12/2026 bằng gh (README/cây file): có config và log bốn vùng; chưa chạy.)
- **Dữ liệu:** LargeST (SD, GBA, GLA, CA) đã xử lý, tải qua Google Drive (chưa thử tải); nên dùng SD, tập nhỏ nhất
- **Gợi ý 3 ứng dụng:** Dự báo lưu lượng đường cao tốc; Dự báo mạng cảm biến không khí có tọa độ; Dự báo phụ tải theo trạm điện có tọa độ
- **Độ khó:** Vừa: KDTree rất dễ vẽ minh họa, nhưng dữ liệu lớn
- **Rủi ro:** Bộ lớn khó huấn luyện trên T4; hai ứng dụng ngoài giao thông phải tự chuẩn bị dữ liệu

### 8. [Uncertainty Quantification of Sparse Travel Demand Prediction with Spatial-Temporal Graph Neural Networks](https://doi.org/10.1145/3534678.3539093)

Dingyi Zhuang và cộng sự, KDD 2022, track ADS. [arXiv](https://arxiv.org/abs/2208.05908).

STZINB-GNN dự báo nhu cầu đi lại giữa các cặp điểm đi–đến khi ma trận có rất nhiều số 0: mạng đồ thị xuất ra tham số phân phối nhị thức âm phồng số 0, nên có cả độ bất định.

- **Code:** <https://github.com/ZhuangDingyi/STZINB> (29 sao, MIT, push 31/12/2021; official: bản arXiv 2208.05908 dẫn đúng URL này (README không nêu nguyên tên bài). Đã kiểm 26/12/2026 bằng gh (README/cây file); chưa chạy.)
- **Dữ liệu:** New York 5/15/60 phút có sẵn trong repo; dữ liệu taxi NYC TLC và Chicago Data Portal công khai
- **Gợi ý 3 ứng dụng:** Dự báo nhu cầu gọi xe theo cặp vùng; Dự báo đơn giao hàng ở khu ít đơn; Dự báo số vụ tai nạn hiếm theo khu vực
- **Độ khó:** Vừa: phân phối dễ giải thích, nhưng README chỉ vài dòng
- **Rủi ro:** Code cũ, ghi cứng đường dẫn và GPU số 2; mỗi ma trận kề khoảng 80 MB nên cần lấy tập con

