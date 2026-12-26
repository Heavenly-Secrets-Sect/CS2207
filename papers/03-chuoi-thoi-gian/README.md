# Chuỗi thời gian

181 bài: [nghiên cứu](nghien-cuu.md) 141, [ứng dụng](ung-dung.md) 40. Quy ước và cách phân loại: [`../README.md`](../README.md).

| Năm | Nghiên cứu | Ứng dụng |
|---|---|---|
| 2022 | 9 | 2 |
| 2023 | 13 | 8 |
| 2024 | 24 | 7 |
| 2025 | 43 | 6 |
| 2026 | 52 | 17 |

## Hướng con

- Kiến trúc dự báo đa biến dài hạn: MLP, Transformer, Mamba, miền tần số và quan hệ giữa các kênh.
- Mô hình nền tảng và LLM cho chuỗi thời gian: tiền huấn luyện, truy hồi, bộ nhớ, chưng cất và đánh giá.
- Dữ liệu thiếu và lấy mẫu không đều: điền khuyết bằng khuếch tán, dự báo khi thiếu biến.
- Dữ liệu không dừng: trôi khái niệm, học trực tuyến, thích nghi miền và học liên tục.
- Phân loại và học biểu diễn chuỗi: shapelet, motif, học tương phản, giải thích mô hình.
- Dự báo ứng dụng, phân cấp và có sự kiện: tài chính, năng lượng, nhu cầu hàng hóa, dịch bệnh, môi trường.

## Bài nên xem trước

Xếp theo mức nên chọn để làm demo. "Gợi ý 3 ứng dụng" là đề xuất, không phải khẳng định của bài báo.

| # | Bài | Năm | Loại | Độ khó |
|---|---|---|---|---|
| 1 | TSMixer: Lightweight MLP-Mixer Model for Multivariate Time Series Forecasting | 2023 | Nghiên cứu | Dễ |
| 2 | Greykite: Deploying Flexible Forecasting at Scale at LinkedIn | 2022 | Ứng dụng | Dễ |
| 3 | Proactive Model Adaptation Against Concept Drift for Online Time Series Forecasting | 2025 | Nghiên cứu | Vừa |
| 4 | Retrieval-Augmented Foundation Models for Water Level Prediction in the Everglades | 2026 | Ứng dụng | Dễ |
| 5 | Class-incremental Learning for Time Series: Benchmark and Evaluation | 2024 | Ứng dụng | Vừa |
| 6 | DUET: Dual Clustering Enhanced Multivariate Time Series Forecasting | 2025 | Nghiên cứu | Vừa |
| 7 | ShapeFormer: Shapelet Transformer for Multivariate Time Series Classification | 2024 | Nghiên cứu | Vừa |
| 8 | TimeDistill: Efficient Long-Term Time Series Forecasting with MLP via Cross-Architecture Distillation | 2026 | Nghiên cứu | Vừa |

### 1. [TSMixer: Lightweight MLP-Mixer Model for Multivariate Time Series Forecasting](https://doi.org/10.1145/3580305.3599533)

Vijay Ekambaram và cộng sự, KDD 2023, track RT. [arXiv](https://arxiv.org/abs/2306.09364).

Dự báo chuỗi đa biến bằng kiến trúc chỉ gồm MLP trên các mảnh (patch) chuỗi, thay cho Transformer tốn bộ nhớ. Thêm đầu đối soát trực tuyến, trộn kênh lai và cổng chú ý đơn giản; tóm tắt báo giảm bộ nhớ và thời gian chạy 2–3 lần so với Transformer dạng patch.

- **Code:** <https://github.com/ibm-granite/granite-tsfm> (928 sao, Apache-2.0, push cuối 2026-12-16. Kho chính thức của IBM; mô hình mang tên PatchTSMixer và có trong thư viện Hugging Face transformers. Đã kiểm bằng gh và đọc notebook patch_tsmixer_getting_started.ipynb: notebook dẫn thẳng arXiv 2306.09364.)
- **Dữ liệu:** ETTh1 (notebook tự tải từ GitHub ETDataset); có thể thay bằng CSV bất kỳ có cột thời gian
- **Gợi ý 3 ứng dụng:** Dự báo nhiệt độ dầu và tải máy biến áp (ETT); Dự báo điện năng tiêu thụ của tòa nhà hoặc hộ gia đình; Dự báo thời tiết nhiều biến hoặc doanh số nhiều cửa hàng
- **Độ khó:** Dễ: có notebook hướng dẫn và mô hình huấn luyện sẵn, mô hình nhỏ
- **Rủi ro:** Thư viện đã phát triển tiếp nên số liệu có thể không khớp bài báo; dễ nhầm với TSMixer cùng tên của Google

### 2. [Greykite: Deploying Flexible Forecasting at Scale at LinkedIn](https://doi.org/10.1145/3534678.3539165)

Reza Hosseini và cộng sự, KDD 2022, track ADS. [arXiv](https://arxiv.org/abs/2207.07788).

Thư viện dự báo của LinkedIn với thuật toán Silverkite: mô hình đơn biến diễn giải được, tách xu hướng, mùa vụ, ngày lễ, tự tương quan và biến ngoại sinh. Bài mô tả cả kinh nghiệm triển khai thực tế.

- **Code:** <https://github.com/linkedin/greykite> (1.856 sao, BSD-2-Clause, push cuối 2025-02-20. Chính thức; README dẫn đúng bài KDD'22 (Best Paper Runner-up, ADS). Đã kiểm bằng gh, README và setup.py.)
- **Dữ liệu:** Dữ liệu mẫu qua DataLoader của thư viện; hoặc chuỗi công khai theo ngày/giờ có ngày lễ
- **Gợi ý 3 ứng dụng:** Dự báo lượt truy cập website có ảnh hưởng ngày lễ; Dự báo nhu cầu thuê xe đạp theo thời tiết; Dự báo doanh số và cảnh báo khi giá trị thực lệch khỏi khoảng tin cậy
- **Độ khó:** Dễ: chạy CPU, ít dòng lệnh, biểu đồ thành phần dễ giải thích
- **Rủi ro:** Ghim cứng phiên bản cũ (numpy 1.26.0, pandas < 2, scikit-learn 1.3.1), dễ xung đột với Colab; nên dùng môi trường riêng

### 3. [Proactive Model Adaptation Against Concept Drift for Online Time Series Forecasting](https://doi.org/10.1145/3690624.3709210)

Lifan Zhao và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2412.08435).

Dự báo trực tuyến khi phân phối dữ liệu trôi dần (concept drift). Proceed ước lượng độ trôi giữa mẫu huấn luyện gần nhất và mẫu hiện tại, rồi sinh điều chỉnh tham số trước khi dự báo.

- **Code:** <https://github.com/SJTU-DMTai/OnlineTSF> (72 sao, push cuối 2025-12-25; không có file LICENSE, pyproject.toml ghi Apache-2.0. Chính thức; README dẫn đúng bài KDD 2025. Đã kiểm bằng gh và README.)
- **Dữ liệu:** ETTh2, ETTm1, Weather, ECL, Traffic (repo có sẵn script)
- **Gợi ý 3 ứng dụng:** Dự báo phụ tải điện khi thói quen tiêu thụ thay đổi; Dự báo thời tiết/cảm biến chạy liên tục nhiều tháng; Dự báo lưu lượng giao thông khi mẫu hình đi lại đổi
- **Độ khó:** Vừa: phải huấn luyện trước rồi chạy pha trực tuyến; nên giới hạn ở ETTh2, ETTm1
- **Rủi ro:** Pha trực tuyến cập nhật mô hình liên tục nên có thể chậm trên dữ liệu nhiều kênh (ECL, Traffic)

### 4. [Retrieval-Augmented Foundation Models for Water Level Prediction in the Everglades](https://doi.org/10.1145/3770855.3818897)

Rahuul Rangaraj và cộng sự, KDD 2026, track AI4S. [arXiv](https://arxiv.org/abs/2508.04888).

Dự báo mực nước vùng Everglades bằng mô hình nền tảng chuỗi thời gian có truy hồi: tìm các giai đoạn lịch sử tương tự (theo độ tương đồng hoặc thông tin tương hỗ) để bổ sung ngữ cảnh. Tóm tắt báo cải thiện lớn hơn ở các sự kiện cực đoan.

- **Code:** <https://github.com/rahuul2992000/WaterRAF> (4 sao, không có license, push cuối 2025-12-01. Chính thức: tóm tắt bài dẫn đúng URL này. Đã kiểm bằng gh và README; có notebook, dữ liệu CSV và ứng dụng Streamlit.)
- **Dữ liệu:** final_2025_data.csv đi kèm repo; có thể thử thêm chuỗi thủy văn hoặc ETT
- **Gợi ý 3 ứng dụng:** Dự báo mực nước 7–28 ngày để cảnh báo ngập; Dự báo mực nước hồ chứa hoặc sông khi có dữ liệu trạm đo; Dự báo phụ tải điện bằng cách truy hồi những ngày tương tự
- **Độ khó:** Dễ–Vừa: dùng Chronos-Bolt có sẵn, không cần huấn luyện từ đầu
- **Rủi ro:** Repo nhỏ và không có license; hai ứng dụng ngoài Everglades phải tự viết phần nạp dữ liệu và kho truy hồi

### 5. [Class-incremental Learning for Time Series: Benchmark and Evaluation](https://doi.org/10.1145/3637528.3671581)

Zhongzheng Qiao và cộng sự, KDD 2024, track ADS. [arXiv](https://arxiv.org/abs/2402.12035).

Khung đánh giá học tăng dần theo lớp cho chuỗi thời gian: mô hình học thêm lớp mới mà không quên lớp cũ. So sánh các nhóm phương pháp, gồm cả tình huống không được lưu dữ liệu cũ vì riêng tư.

- **Code:** <https://github.com/zqiao11/TSCIL> (74 sao, Apache-2.0, push cuối 2026-04-16. Chính thức; README ghi đúng tên bài, SIGKDD 2024 (ADS). Đã kiểm bằng gh và README.)
- **Dữ liệu:** UCI-HAR, UWAVE, Dailysports, WISDM, GrabMyo (README có link dữ liệu đã xử lý)
- **Gợi ý 3 ứng dụng:** Nhận dạng hoạt động bằng điện thoại, thêm hoạt động mới (UCI-HAR); Nhận dạng cử chỉ tay, thêm cử chỉ mới (UWAVE); Nhận dạng người dùng hoặc cử chỉ từ tín hiệu điện cơ (GrabMyo)
- **Độ khó:** Vừa: khái niệm dễ minh họa, nhưng có nhiều thuật toán cần hiểu
- **Rủi ro:** Môi trường cũ (PyTorch 1.13.1, Ray 2.3.1); nên chạy main_config.py và bỏ bước dò siêu tham số

### 6. [DUET: Dual Clustering Enhanced Multivariate Time Series Forecasting](https://doi.org/10.1145/3690624.3709325)

Xiangfei Qiu và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2412.10859).

Dự báo đa biến bằng phân cụm kép: phân cụm theo thời gian để xử lý mẫu hình không đồng nhất, phân cụm mềm theo kênh trong miền tần số để giảm ảnh hưởng của kênh nhiễu. Thử trên 25 bộ dữ liệu thuộc 10 lĩnh vực.

- **Code:** <https://github.com/decisionintelligence/DUET> (308 sao, MIT, push cuối 2026-05-12. Chính thức; README ghi là cài đặt PyTorch của bài KDD'25. Đã kiểm bằng gh và README.)
- **Dữ liệu:** Bộ dữ liệu đã xử lý trên Google Drive (link trong README): ETT, ILI, Covid-19, NASDAQ, NN5...
- **Gợi ý 3 ứng dụng:** Dự báo tải máy biến áp (ETTh1); Dự báo số ca cúm (ILI); Dự báo chỉ số chứng khoán (NASDAQ) hoặc giao dịch rút tiền ATM (NN5)
- **Độ khó:** Vừa: có script từng bộ dữ liệu, nhưng kiến trúc nhiều khối, cần thời gian giải thích
- **Rủi ro:** README chỉ kiểm thử với Python 3.8, thư viện ghim phiên bản cũ nên dễ lỗi cài trên Colab

### 7. [ShapeFormer: Shapelet Transformer for Multivariate Time Series Classification](https://doi.org/10.1145/3637528.3671862)

Xuan-May Le và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2405.14608).

Phân loại chuỗi đa biến bằng Transformer kết hợp hai nhánh: đặc trưng riêng của lớp từ shapelet (đoạn con đặc trưng) và đặc trưng chung từ tích chập.

- **Code:** <https://github.com/xuanmay2701/shapeformer> (138 sao, MIT, push cuối 2024-12-05. Chính thức: tóm tắt bài dẫn đúng URL. Đã kiểm bằng gh và README; README còn ghi 'New Version Updating'.)
- **Dữ liệu:** 30 bộ UEA; nên dùng bộ nhỏ như BasicMotions, Epilepsy, Heartbeat
- **Gợi ý 3 ứng dụng:** Nhận dạng vận động từ cảm biến đeo (BasicMotions); Phát hiện cơn động kinh từ gia tốc kế (Epilepsy); Phân loại tiếng tim bình thường/bất thường (Heartbeat)
- **Độ khó:** Vừa: shapelet trực quan, dễ vẽ hình; phải chạy bước tìm shapelet trước
- **Rủi ro:** Bước tìm shapelet chạy CPU có thể lâu với chuỗi dài; repo nặng khoảng 214 MB và requirements ghim CUDA 11

### 8. [TimeDistill: Efficient Long-Term Time Series Forecasting with MLP via Cross-Architecture Distillation](https://doi.org/10.1145/3770854.3780218)

Juntong Ni và cộng sự, KDD 2026, track RT. [arXiv](https://arxiv.org/abs/2502.15016).

Chưng cất tri thức từ mô hình lớn (Transformer, CNN) sang MLP nhỏ bằng cách khớp mẫu hình đa thang thời gian và đa chu kỳ. Tóm tắt báo suy luận nhanh hơn tới 7 lần và ít hơn 130 lần tham số.

- **Code:** <https://github.com/LingFengGold/TimeDistill> (40 sao, Apache-2.0, push cuối 2026-03-22. Chính thức; README ghi KDD'26 và đúng tên bài. Đã kiểm bằng gh và README.)
- **Dữ liệu:** Các bộ dự báo dài hạn đã xử lý trên Google Drive (link trong README); nên bắt đầu với ETT
- **Gợi ý 3 ứng dụng:** Dự báo tải điện trên thiết bị cấu hình thấp; Dự báo thời tiết tại trạm cảm biến biên; Dự báo lưu lượng giao thông cần phản hồi nhanh
- **Độ khó:** Vừa: phải huấn luyện mô hình thầy trước rồi mới đến mô hình trò
- **Rủi ro:** README cảnh báo mới kiểm thử trên A100; chạy đủ mọi bộ dữ liệu và độ dài dự báo sẽ quá sức T4

