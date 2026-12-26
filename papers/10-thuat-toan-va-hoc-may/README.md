# Thuật toán, học máy

489 bài: [nghiên cứu](nghien-cuu.md) 416, [ứng dụng](ung-dung.md) 73. Quy ước và cách phân loại: [`../README.md`](../README.md).

| Năm | Nghiên cứu | Ứng dụng |
|---|---|---|
| 2022 | 53 | 17 |
| 2023 | 54 | 15 |
| 2024 | 76 | 9 |
| 2025 | 88 | 14 |
| 2026 | 145 | 18 |

## Hướng con

- Phân cụm: dựa trên mật độ, đa khung nhìn, phân cấp/luồng, phân cụm sâu và benchmark.
- Dữ liệu bảng và AutoML: kết hợp GBDT với mạng sâu, mô hình nền cho bảng, tối ưu siêu tham số, chọn đặc trưng.
- Luồng dữ liệu và sketch: đếm phần tử khác nhau, tìm phần tử tần suất cao, ước lượng phân vị với bộ nhớ nhỏ.
- Học với nhãn yếu, nhiễu hoặc mất cân bằng: nhãn một phần, bán giám sát, học chủ động, tăng cường dữ liệu.
- Tối ưu và thuật toán xấp xỉ: hàm submodular, bandit, học tăng cường cho tối ưu tổ hợp, tối ưu ngẫu nhiên.
- Tìm kiếm vector, phân rã tensor và mô hình thị giác/đa phương thức hiệu quả (chưng cất, diffusion, nén).

## Bài nên xem trước

Xếp theo mức nên chọn để làm demo. "Gợi ý 3 ứng dụng" là đề xuất, không phải khẳng định của bài báo.

| # | Bài | Năm | Loại | Độ khó |
|---|---|---|---|---|
| 1 | MCGrad : Multicalibration at Web Scale | 2026 | Ứng dụng | Dễ |
| 2 | Simplicial SMOTE: Oversampling Solution to the Imbalanced Learning Problem | 2025 | Nghiên cứu | Dễ |
| 3 | Connecting the Dots -- Density-Connectivity Distance unifies DBSCAN, k-Center and Spectral Clustering | 2023 | Nghiên cứu | Vừa |
| 4 | Improving Synthetic Image Detection Towards Generalization: An Image Transformation Perspective | 2025 | Ứng dụng | Vừa |
| 5 | CLUBench: A Clustering Benchmark | 2026 | Nghiên cứu | Vừa |
| 6 | Scalable Rule Lists Learning with Sampling | 2024 | Nghiên cứu | Vừa |
| 7 | Team up GBDTs and DNNs: Advancing Efficient and Effective Tabular Prediction with Tree-hybrid MLPs | 2024 | Nghiên cứu | Vừa |
| 8 | A Stochastic Shortest Path Algorithm for Optimizing Spaced Repetition Scheduling | 2022 | Ứng dụng | Vừa |

### 1. [MCGrad : Multicalibration at Web Scale](https://doi.org/10.1145/3770854.3783954)

Niek Tax và cộng sự, KDD 2026, track ADS. [arXiv](https://arxiv.org/abs/2509.19884).

Hiệu chỉnh xác suất dự đoán sao cho đúng trên từng phân nhóm dữ liệu (multicalibration), không cần chỉ định nhóm trước. MCGrad mở rộng được và thường không làm giảm log loss/PRAUC; đã chạy trong hàng trăm mô hình tại Meta.

- **Code:** <https://github.com/facebookincubator/MCGrad> (Official; 53 sao, MIT, push 2026-12-08; pip install mcgrad (0.1.5, Python >= 3.10), README có notebook Colab và dẫn đúng arXiv 2509.19884. Repo tái lập thí nghiệm: https://github.com/facebookresearch/mcgrad_multicalibration_at_web_scale (5 sao, MIT, push 2026-09-02). Kiểm bằng gh, README và PyPI; chưa chạy.)
- **Dữ liệu:** UCI Bank Marketing, UCI Default of Credit Card Clients, ACSIncome (folktables), HMDA
- **Gợi ý 3 ứng dụng:** Chấm điểm rủi ro vỡ nợ, kiểm tra xác suất theo tuổi/học vấn/hạn mức; Dự đoán khách đăng ký tiền gửi để chọn khách gọi điện; Dự đoán thu nhập trên dữ liệu ACS, so sai lệch giữa các nhóm nghề/vùng
- **Độ khó:** Dễ: có gói pip và notebook, dữ liệu bảng, chạy CPU; phần khó là giải thích lý thuyết multicalibration
- **Rủi ro:** Mức cải thiện có thể nhỏ nếu mô hình gốc đã hiệu chỉnh tốt; cần chọn mô hình nền và phân nhóm làm lộ sai lệch

### 2. [Simplicial SMOTE: Oversampling Solution to the Imbalanced Learning Problem](https://doi.org/10.1145/3690624.3709268)

Oleg Kachan và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2503.03418).

Cân bằng lớp thiểu số: thay vì nội suy giữa 2 điểm như SMOTE, lấy mẫu trong đơn hình (simplex) tạo bởi nhiều điểm gần nhau, nhờ đó phủ phân bố dữ liệu tốt hơn. Áp dụng được cho cả các biến thể SMOTE sẵn có.

- **Code:** <https://github.com/av-savchenko/simplical-smote> (Repo dưới tài khoản av-savchenko, khớp tên đồng tác giả Andrey Savchenko; README nêu đúng tên bài và DOI; 4 sao, không có license, push 2025-08-29, kèm data/datasets.hdf5 (khoảng 31 MB). Bản của tác giả đầu: https://github.com/oleg-kachan/simplicial-smote-kdd2025 (0 sao, MIT, push 2026-01-22). LƯU Ý: link in trong paper (simplicial-smote-kdd25) là repo RỖNG. Kiểm bằng gh; chưa chạy.)
- **Dữ liệu:** 21 bộ mất cân bằng UCI/LIBSVM theo paper; repo có kèm tệp HDF5; có thể thêm Credit Card Fraud trên Kaggle
- **Gợi ý 3 ứng dụng:** Phát hiện giao dịch gian lận; Sàng lọc bệnh hiếm từ dữ liệu bảng; Dự báo lỗi thiết bị hoặc sản phẩm lỗi
- **Độ khó:** Dễ: thuật toán ngắn, minh họa 2D trực quan, chạy CPU
- **Rủi ro:** Cải thiện F1 có thể không rõ trên dữ liệu tự chọn; phải oversample chỉ trong tập train để tránh rò rỉ dữ liệu

### 3. [Connecting the Dots -- Density-Connectivity Distance unifies DBSCAN, k-Center and Spectral Clustering](https://doi.org/10.1145/3580305.3599283)

Anna Beer và cộng sự, KDD 2023, track RT.

Đề xuất khoảng cách mật độ - liên thông (dc-dist) và chứng minh DBSCAN, k-center, spectral clustering tương đương trong không gian này. Tính dc-dist một lần cho được phân cụm DBSCAN ở mọi giá trị epsilon.

- **Code:** <https://github.com/Andrew-Draganov/dc_dist> (Official (tóm tắt paper dẫn đúng link); 8 sao, không có license, push 2023-10-24. Kiểm bằng gh và README; chưa chạy. Thư viện ClustPy (bên thứ ba, có trên PyPI) có lớp DCTree tính dc-dist, theo tài liệu của thư viện.)
- **Dữ liệu:** Dữ liệu tổng hợp (two moons, vòng tròn) và Digits của scikit-learn; COIL-100 trên Kaggle như README hướng dẫn
- **Gợi ý 3 ứng dụng:** Tìm điểm nóng từ tọa độ sự kiện (tai nạn, đón khách); Phân khúc khách hàng có cụm hình dạng bất kỳ và nhiễu; Gom nhóm ảnh theo vector đặc trưng
- **Độ khó:** Vừa: code thuần Python chạy CPU, nhưng cần trình bày chứng minh và ultrametric
- **Rủi ro:** Ma trận khoảng cách từng cặp tốn O(n^2) bộ nhớ nên phải lấy mẫu vài nghìn điểm; code cũ có thể lệch phiên bản thư viện

### 4. [Improving Synthetic Image Detection Towards Generalization: An Image Transformation Perspective](https://doi.org/10.1145/3690624.3709392)

Ouxiang Li và cộng sự, KDD 2025, track ADS. [arXiv](https://arxiv.org/abs/2408.06741).

Phát hiện ảnh do AI tạo bằng bộ phát hiện nhẹ SAFE với ba biến đổi ảnh: cắt thay cho thu nhỏ, đổi màu/xoay, và che ngẫu nhiên theo mảnh, nhằm tổng quát sang mô hình sinh chưa gặp.

- **Code:** <https://github.com/Ouxiang-Li/SAFE> (Official; 116 sao, Apache-2.0, push 2026-06-30; có sẵn checkpoint khoảng 5,8 MB trong repo; README nêu tên bài và KDD 2025 ADS. Kiểm bằng gh và README; chưa chạy.)
- **Dữ liệu:** DiTFake (Hugging Face, công khai: Flux, PixArt, SD3); ảnh thật từ COCO; T2I-CoReBench-Images
- **Gợi ý 3 ứng dụng:** Kiểm tra ảnh minh họa tin tức; Phát hiện ảnh sản phẩm do AI tạo trên sàn TMĐT; Lọc ảnh đại diện giả trên mạng xã hội
- **Độ khó:** Vừa: chỉ suy luận bằng checkpoint thì nhẹ; huấn luyện lại cần tải tập CNNDetection lớn
- **Rủi ro:** Độ chính xác có thể giảm với ảnh nén/đổi kích thước hoặc mô hình sinh mới; cần tập ảnh thật cùng định dạng để so công bằng

### 5. [CLUBench: A Clustering Benchmark](https://doi.org/10.1145/3770855.3817483)

Feng Xiao và cộng sự, KDD 2026, track D&B. [arXiv](https://arxiv.org/abs/2605.29933).

Benchmark 24 thuật toán phân cụm trên 131 bộ dữ liệu bảng, văn bản, ảnh. Kết quả đáng chú ý: trên dữ liệu bảng, phân cụm sâu không vượt đáng kể các phương pháp truyền thống tốt nhất như KMeans.

- **Code:** <https://github.com/xiaofeng-github/CLUBench> (Official (paper trên arXiv dẫn link); 13 sao, MIT, push 2026-08-03; cài bằng pip install -e ., repo kèm một số bộ .npz nhỏ. Kiểm bằng gh và README; chưa chạy.)
- **Dữ liệu:** Feng-001/Clustering-Benchmark trên Hugging Face (công khai); các tệp .npz nhỏ có sẵn trong repo
- **Gợi ý 3 ứng dụng:** Phân khúc khách hàng từ dữ liệu bảng; Gom chủ đề văn bản bằng embedding + KMeans; Gom nhóm ảnh bằng đặc trưng CLIP
- **Độ khó:** Vừa: tập con chạy được trên CPU/T4, nhưng nhiều thuật toán phải giới thiệu
- **Rủi ro:** Không thể chạy lại toàn bộ 178.815 thí nghiệm; là bài benchmark nên phần thuật toán mới để trình bày ít

### 6. [Scalable Rule Lists Learning with Sampling](https://doi.org/10.1145/3637528.3671989)

Leonardo Pellegrina và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2406.12803).

Học danh sách luật if-then dễ hiểu từ dữ liệu lớn bằng cách lấy mẫu, có bảo đảm lý thuyết là gần tối ưu. Nhanh hơn phương pháp chính xác tới hai bậc độ lớn.

- **Code:** <https://github.com/VandinLab/SamRuLe> (Official; 0 sao, GPL-3.0, push 2026-06-15; README nêu đúng tên bài, DOI. Phải make CORELS và SBRL (C/C++). Kiểm bằng gh và README; chưa biên dịch.)
- **Dữ liệu:** Gói zip dữ liệu của tác giả trên Google Drive (link trong README còn phản hồi, chưa tải); có thể tự nhị phân hóa UCI Adult, Mushroom
- **Gợi ý 3 ứng dụng:** Luật duyệt vay có thể giải thích; Luật sàng lọc nguy cơ bệnh; Luật nhận biết khách hàng sắp rời bỏ
- **Độ khó:** Vừa: chạy CPU, luật dễ trình bày; khó ở chặn VC-dimension và bước biên dịch
- **Rủi ro:** Lỗi biên dịch phụ thuộc C/C++ trên Colab; dữ liệu mới phải rời rạc hóa đúng định dạng

### 7. [Team up GBDTs and DNNs: Advancing Efficient and Effective Tabular Prediction with Tree-hybrid MLPs](https://doi.org/10.1145/3637528.3671964)

Jiahuan Yan và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2407.09790).

T-MLP ghép ưu điểm của GBDT (cổng chọn đặc trưng, cắt tỉa, kết hợp mô hình) vào mạng MLP để dự đoán dữ liệu bảng, giảm việc phải chọn mô hình và dò siêu tham số.

- **Code:** <https://github.com/jyansir/tmlp> (Official; 13 sao, MIT, push 2025-03-03; README chỉ có tên bài, không hướng dẫn chạy; có main.py và cấu hình cho XGBoost, FT-Transformer, MLP. Kiểm bằng gh; chưa chạy.)
- **Dữ liệu:** California Housing (mặc định trong main.py); có thể thêm UCI Adult, Credit Default
- **Gợi ý 3 ứng dụng:** Dự đoán giá nhà; Dự đoán vỡ nợ thẻ tín dụng; Dự đoán khách hàng rời bỏ
- **Độ khó:** Vừa: mô hình nhỏ, hợp T4, nhưng phải đọc code để tự dựng cách chạy
- **Rủi ro:** Thiếu tài liệu và danh sách phiên bản thư viện; kết quả có thể không hơn XGBoost đã tinh chỉnh

### 8. [A Stochastic Shortest Path Algorithm for Optimizing Spaced Repetition Scheduling](https://doi.org/10.1145/3534678.3539081)

Junyao Ye và cộng sự, KDD 2022, track ADS.

Lập lịch ôn tập ngắt quãng: mô hình hóa trí nhớ có tính Markov từ 220 triệu lượt ôn rồi giải bài toán đường đi ngắn nhất ngẫu nhiên để giảm chi phí ôn. Đã triển khai trong ứng dụng học từ MaiMemo.

- **Code:** <https://github.com/maimemo/SSP-MMC> (Official; 233 sao, MIT, push 2025-11-28; README trích đúng bài KDD 2022; Python + một tệp C++. Kiểm bằng gh và README; chưa chạy.)
- **Dữ liệu:** Nhật ký ôn tập MaiMemo trên Harvard Dataverse, doi:10.7910/DVN/VAGUL0 (1,6 GB nén theo README)
- **Gợi ý 3 ứng dụng:** Lịch ôn từ vựng ngoại ngữ; Lịch ôn thẻ kiến thức y khoa hoặc luyện thi; Lịch nhắc lại đào tạo an toàn cho nhân viên
- **Độ khó:** Vừa: chạy CPU và có trình mô phỏng, nhưng quy trình nhiều bước, phải chép tham số thủ công sang C++
- **Rủi ro:** Dữ liệu lớn dễ tràn RAM Colab nên cần lấy mẫu; ba ứng dụng đều quanh việc ghi nhớ, dữ liệu thật chỉ có cho từ vựng

