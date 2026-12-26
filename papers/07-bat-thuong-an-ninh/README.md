# Bất thường, an ninh

283 bài: [nghiên cứu](nghien-cuu.md) 204, [ứng dụng](ung-dung.md) 79. Quy ước và cách phân loại: [`../README.md`](../README.md).

| Năm | Nghiên cứu | Ứng dụng |
|---|---|---|
| 2022 | 18 | 24 |
| 2023 | 27 | 17 |
| 2024 | 28 | 10 |
| 2025 | 48 | 14 |
| 2026 | 83 | 14 |

## Hướng con

- Bất thường trên chuỗi thời gian và luồng dữ liệu: mô hình phát hiện (DCdetector, KAD-Disformer) và cách đánh giá đúng (affiliation, PATE).
- Bất thường trên dữ liệu bảng khi ít hoặc không có nhãn: học giám sát yếu, chọn mô hình không nhãn, benchmark lớn (PReNet, EntropyStop, MacrOData).
- Gian lận và rửa tiền trên đồ thị giao dịch, đồ thị động: GNN, prompt/foundation model cho đồ thị, dữ liệu mô phỏng (Elliptic++, AnomalyGFM, TransXion).
- Vận hành hệ thống lớn (AIOps): phát hiện sự cố từ log/chỉ số, dự báo hỏng phần cứng và truy nguyên nhân gốc (CIRCA, LatentScope, MultiLog).
- Tấn công và phòng thủ mô hình học máy: mẫu đối kháng, backdoor, đầu độc dữ liệu trong học liên kết, GNN và RAG.
- Tin giả, bot, xâm nhập mạng và mã độc: phát hiện bền vững trước LLM và trước sự thay đổi của kẻ tấn công (SheepDog, FSNID, EMBER2024).

## Bài nên xem trước

Xếp theo mức nên chọn để làm demo. "Gợi ý 3 ứng dụng" là đề xuất, không phải khẳng định của bài báo.

| # | Bài | Năm | Loại | Độ khó |
|---|---|---|---|---|
| 1 | Deep Weakly-supervised Anomaly Detection | 2023 | Nghiên cứu | Dễ |
| 2 | Fake News in Sheep's Clothing: Robust Fake News Detection Against LLM-Empowered Style Attacks | 2024 | Nghiên cứu | Vừa |
| 3 | Demystifying Fraudulent Transactions and Illicit Nodes in the Bitcoin Network for Financial Forensics | 2023 | Ứng dụng | Dễ |
| 4 | EntropyStop: Unsupervised Deep Outlier Detection with Loss Entropy | 2024 | Nghiên cứu | Dễ |
| 5 | Local Evaluation of Time Series Anomaly Detection Algorithms | 2022 | Nghiên cứu | Dễ |
| 6 | Redefining Maritime Anomaly Detection via Equation-Grounded Synthetic Anomalies | 2026 | Ứng dụng | Vừa |
| 7 | Causal Inference-Based Root Cause Analysis for Online Service Systems with Intervention Recognition | 2022 | Ứng dụng | Vừa |
| 8 | AnomalyGFM: Graph Foundation Model for Zero/Few-shot Anomaly Detection | 2025 | Nghiên cứu | Khó |

### 1. [Deep Weakly-supervised Anomaly Detection](https://doi.org/10.1145/3580305.3599302)

Guansong Pang và cộng sự, KDD 2023, track RT. [arXiv](https://arxiv.org/abs/1910.13601).

Phát hiện bất thường khi chỉ có ít mẫu bất thường đã gán nhãn và nhiều dữ liệu chưa nhãn. PReNet học quan hệ của từng cặp mẫu (bất thường–bất thường, bất thường–chưa nhãn, chưa nhãn–chưa nhãn) nên bắt được cả loại bất thường chưa từng thấy.

- **Code:** <https://github.com/mala-lab/PReNet> (Official, 22 sao, MIT, push cuối 2026-02-27, TensorFlow 1.14/Keras 2.3.1. Bản thay thế của bên thứ ba bằng PyTorch: https://github.com/xuhongzuo/DeepOD (580 sao, BSD-2-Clause, push 2025-07-24), README ghi có PReNet cho dữ liệu bảng và chuỗi thời gian. Đã kiểm bằng GitHub API và README (nhắc đúng tên bài); chưa chạy thử.)
- **Dữ liệu:** Có sẵn CSV trong thư mục data/ của repo: UNSW-NB15 (DoS, Backdoor, Fuzzers, Reconnaissance), bank-additional, annthyroid, KDD2014 donors, celeba, w7a, news20.
- **Gợi ý 3 ứng dụng:** Phát hiện tấn công mạng, kể cả loại tấn công chưa có nhãn (UNSW-NB15); Sàng lọc bệnh tuyến giáp (annthyroid); Tìm nhóm khách hàng hiếm trong chiến dịch tiếp thị ngân hàng (bank-additional)
- **Độ khó:** Dễ: dữ liệu bảng nhỏ, mạng nhỏ, ý tưởng cặp mẫu dễ vẽ hình minh họa.
- **Rủi ro:** Code gốc cần TensorFlow 1.14, khó cài trên Colab hiện nay; dùng DeepOD thì phải đối chiếu lại với số liệu của bài.

### 2. [Fake News in Sheep's Clothing: Robust Fake News Detection Against LLM-Empowered Style Attacks](https://doi.org/10.1145/3637528.3671977)

Jiaying Wu và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2310.10830).

LLM có thể viết lại tin giả theo văn phong báo uy tín, làm bộ phát hiện dựa trên văn bản giảm tới 38% F1. SheepDog huấn luyện trên các bản viết lại nhiều văn phong để dự đoán theo nội dung thay vì văn phong.

- **Code:** <https://github.com/jiayingwu19/SheepDog> (Official, 50 sao, KHÔNG có license, push cuối 2025-01-23, PyTorch + RoBERTa-base. Đã kiểm bằng GitHub API và README (nhắc đúng tên bài); chưa chạy thử.)
- **Dữ liệu:** Có sẵn trong repo: PolitiFact, GossipCop, LUN, 4 bộ test đối kháng A–D và các bản viết lại do LLM sinh, nên không cần gọi API LLM.
- **Gợi ý 3 ứng dụng:** Kiểm tra tin chính trị (PolitiFact); Kiểm tra tin giải trí, người nổi tiếng (GossipCop); Đo độ bền của bộ lọc khi tin giả bị LLM đổi văn phong (test A–D)
- **Độ khó:** Vừa: tinh chỉnh RoBERTa-base, batch 4, dự kiến vừa T4; PolitiFact nhỏ nhất nên làm trước.
- **Rủi ro:** Repo ghim Python 3.7, torch 1.10, transformers 4.13 nên phải chỉnh cho bản mới; dữ liệu tiếng Anh, áp dụng cho tiếng Việt cần thêm dữ liệu.

### 3. [Demystifying Fraudulent Transactions and Illicit Nodes in the Bitcoin Network for Financial Forensics](https://doi.org/10.1145/3580305.3599803)

Youssef Elmougy và cộng sự, KDD 2023, track ADS. [arXiv](https://arxiv.org/abs/2306.06108).

Công bố Elliptic++, mở rộng Elliptic với hơn 822 nghìn địa chỉ ví Bitcoin và 4 loại đồ thị, để phát hiện cả giao dịch gian lận lẫn địa chỉ bất hợp pháp.

- **Code:** <https://github.com/git-disl/EllipticPlusPlus> (Official, 175 sao, KHÔNG có license, push cuối 2023-11-25; có sẵn notebook thống kê, vẽ đồ thị, phân loại (Random Forest, XGBoost, MLP, LSTM). Đã kiểm bằng GitHub API và README (nhắc đúng tên bài); chưa chạy thử.)
- **Dữ liệu:** Elliptic++: 203.769 giao dịch (4.545 bất hợp pháp), 822.942 địa chỉ ví. README dẫn tới Google Drive; CSV trong repo là con trỏ Git LFS (txs_features khoảng 695 MB).
- **Gợi ý 3 ứng dụng:** Phát hiện giao dịch rửa tiền; Chấm điểm rủi ro địa chỉ ví; Trực quan hóa dòng tiền quanh một ví đáng ngờ để hỗ trợ điều tra
- **Độ khó:** Dễ: notebook có sẵn, mô hình cây chạy được trên CPU.
- **Rủi ro:** Thư mục Google Drive mở được, chưa tải thử. File lớn, mất cân bằng nhãn nặng; đóng góp chính là dữ liệu nên phần thuật toán để thuyết trình hơi mỏng.

### 4. [EntropyStop: Unsupervised Deep Outlier Detection with Loss Entropy](https://doi.org/10.1145/3637528.3671943)

Yihong Huang và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2405.12502).

Mạng phát hiện ngoại lai huấn luyện trên dữ liệu lẫn bất thường sẽ kém dần nếu học quá lâu. EntropyStop theo dõi entropy của phân phối loss để dừng đúng lúc mà không cần nhãn.

- **Code:** <https://github.com/goldenNormal/EntropyStop-KDD2024> (Official, 7 sao, Apache-2.0, push cuối 2025-03-16; README ghi có thể thử phiên bản thư viện mới. Đã kiểm bằng GitHub API và README (nhắc đúng tên bài); chưa chạy thử.)
- **Dữ liệu:** 47 bộ dữ liệu bảng dạng .npz (README), nằm trong thư mục data/ của repo, ví dụ fraud, http, fault, cover, Hepatitis.
- **Gợi ý 3 ứng dụng:** Phát hiện gian lận thẻ (fraud); Phát hiện truy cập mạng lạ (http); Phát hiện lỗi sản xuất (fault)
- **Độ khó:** Dễ: autoencoder nhỏ trên dữ liệu bảng; đường AUC và entropy theo epoch rất trực quan.
- **Rủi ro:** Thí nghiệm RQ3 cần trên 24 GB RAM, nên chỉ chạy AE trên vài bộ; tương quan entropy–AUC có thể không rõ ở mọi bộ dữ liệu.

### 5. [Local Evaluation of Time Series Anomaly Detection Algorithms](https://doi.org/10.1145/3534678.3539339)

Alexis Huet và cộng sự, KDD 2022, track RT. [arXiv](https://arxiv.org/abs/2206.13167).

Chỉ ra precision/recall và các độ đo theo sự kiện dễ bị đánh lừa khi chấm phát hiện bất thường trên chuỗi thời gian. Đề xuất độ đo affiliation dựa trên khoảng cách thời gian giữa dự đoán và sự thật, không tham số, dễ diễn giải.

- **Code:** <https://github.com/ahstat/affiliation-metrics-py> (Official, 29 sao, MIT, push cuối 2022-05-30, chỉ dùng thư viện chuẩn Python. Đã kiểm bằng GitHub API và README (nhắc đúng tên bài); chưa chạy thử.)
- **Dữ liệu:** Dự đoán và nhãn có sẵn trong repo: machinetemp, nyctaxi, twitteraapl, SWaT.
- **Gợi ý 3 ứng dụng:** Chọn bộ phát hiện sự cố nhiệt độ máy (machinetemp); Đánh giá cảnh báo nhu cầu taxi bất thường (nyctaxi); So sánh cảnh báo tấn công hệ thống xử lý nước (SWaT)
- **Độ khó:** Dễ: chạy CPU, không cần huấn luyện; phần chứng minh toán cần đọc kỹ.
- **Rủi ro:** Bài về độ đo, không phải mô hình; nên tự ghép thêm vài bộ phát hiện để demo đủ sức nặng.

### 6. [Redefining Maritime Anomaly Detection via Equation-Grounded Synthetic Anomalies](https://doi.org/10.1145/3770855.3818984)

Youngseok Hwang và cộng sự, KDD 2026, track AI4S. [arXiv](https://arxiv.org/abs/2606.29721).

Dữ liệu AIS của tàu biển thường không có nhãn bất thường. Bài định nghĩa 3 loại bằng công thức (hoạt động AIS lạ, lệch tuyến, áp sát), dùng LLM chấm độ hợp lý rồi chèn bất thường và gán nhãn từng thời điểm để làm benchmark.

- **Code:** <https://github.com/snudial/open-maritime-anomaly-detection> (Official, 6 sao, MIT, push cuối 2026-08-20. Đã kiểm bằng GitHub API và README (nhắc đúng tên bài); chưa chạy thử.)
- **Dữ liệu:** OMTAD (https://github.com/EdithCowan/OMTAD, đã mở được); file .npz sinh sẵn trên Google Drive (trang data.zip mở được, chưa tải).
- **Gợi ý 3 ứng dụng:** Cảnh báo tàu lệch tuyến; Cảnh báo hai tàu áp sát nguy hiểm; Phát hiện hành vi AIS bất thường
- **Độ khó:** Vừa: dùng .npz sinh sẵn thì bỏ qua được bước LLM; tự sinh lại cần Qwen3-8B, trên T4 có lẽ phải lượng tử hóa.
- **Rủi ro:** Cây thư mục trong README chỉ có bước tạo dữ liệu, không thấy mô hình phát hiện, nên phải tự ghép; bất thường là tổng hợp.

### 7. [Causal Inference-Based Root Cause Analysis for Online Service Systems with Intervention Recognition](https://doi.org/10.1145/3534678.3539041)

Mingjie Li và cộng sự, KDD 2022, track ADS. [arXiv](https://arxiv.org/abs/2206.05871).

Tìm chỉ số gây sự cố trong hệ thống trực tuyến bằng suy luận nhân quả: một chỉ số là nguyên nhân gốc nếu phân phối của nó, khi biết các nút cha trong đồ thị nhân quả, bị thay đổi.

- **Code:** <https://github.com/NetManAIOps/CIRCA> (Official, 101 sao, BSD-3-Clause, push cuối 2023-02-13, có gói PyPI circa-clue. Đã kiểm bằng GitHub API và README (nhắc đúng tên bài); chưa chạy thử.)
- **Dữ liệu:** Dữ liệu mô phỏng tự sinh bằng code của repo. Thêm Dataset B trong repo của bài kế thừa: https://github.com/NetManAIOps/LatentScope (Apache-2.0).
- **Gợi ý 3 ứng dụng:** Truy nguyên nhân sự cố microservice; Tìm chỉ số gây chậm cơ sở dữ liệu; Truy nguyên nhân lỗi dây chuyền sản xuất khi đã biết sơ đồ quy trình
- **Độ khó:** Vừa: chạy CPU, nhưng cần hiểu mạng Bayes nhân quả.
- **Rủi ro:** Cài đặt vướng R (pcalg, rpy2) và thư viện cũ; bộ dữ liệu thật trong bài không thấy trong repo.

### 8. [AnomalyGFM: Graph Foundation Model for Zero/Few-shot Anomaly Detection](https://doi.org/10.1145/3711896.3736843)

Hezhe Qiao và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2502.09254).

Mô hình nền cho phát hiện nút bất thường trên đồ thị: học nguyên mẫu bình thường/bất thường từ độ lệch giữa nút và hàng xóm, dùng được cho đồ thị mới không cần nhãn hoặc chỉ vài nhãn.

- **Code:** <https://github.com/mala-lab/AnomalyGFM> (Official, 61 sao, KHÔNG có license, push cuối 2026-08-26, PyTorch. Đã kiểm bằng GitHub API và README (nhắc đúng tên bài); chưa chạy thử.)
- **Dữ liệu:** Bộ đã căn chỉnh đặc trưng trên Google Drive (đã mở được thư mục): Amazon, Facebook, Reddit, Elliptic, T-Finance, Tolokers, Questions, Disney.
- **Gợi ý 3 ứng dụng:** Tìm người đánh giá giả (Amazon); Tìm tài khoản đáng ngờ trên mạng xã hội (Reddit, Facebook); Tìm giao dịch tài chính bất thường (Elliptic, T-Finance)
- **Độ khó:** Khó: cần nền GNN và prompt tuning; nên chọn đồ thị nhỏ để vừa T4.
- **Rủi ro:** Ghim torch 1.11, torch_geometric 2.1, numpy 1.21 nên dễ xung đột trên Colab; đồ thị lớn có thể hết bộ nhớ.

