# Paper KDD 2022–2026

3.713 bài từ 7 kỷ yếu chính của hội nghị ACM SIGKDD (2022, 2023, 2024, 2025 V.1–V.2, 2026 V.1–V.2), chia theo topic, rồi theo **nghiên cứu** hoặc **ứng dụng**. Lấy dữ liệu ngày 26/12/2026.

| Topic | Nghiên cứu | Ứng dụng | Bài gợi ý đầu tiên |
|---|---|---|---|
| [Đồ thị](01-do-thi/README.md) | [472](01-do-thi/nghien-cuu.md) | [31](01-do-thi/ung-dung.md) | Less is More: SlimG for Accurate, Robust, and Interpretable Graph Mining |
| [Hệ gợi ý](02-he-goi-y/README.md) | [251](02-he-goi-y/nghien-cuu.md) | [178](02-he-goi-y/ung-dung.md) | Towards Representation Alignment and Uniformity in Collaborative Filtering |
| [Chuỗi thời gian](03-chuoi-thoi-gian/README.md) | [141](03-chuoi-thoi-gian/nghien-cuu.md) | [40](03-chuoi-thoi-gian/ung-dung.md) | TSMixer: Lightweight MLP-Mixer Model for Multivariate Time Series Forecasting |
| [Không gian – thời gian](04-khong-gian-thoi-gian/README.md) | [184](04-khong-gian-thoi-gian/nghien-cuu.md) | [127](04-khong-gian-thoi-gian/ung-dung.md) | ImputeFormer: Low Rankness-Induced Transformers for Generalizable Spatiotemporal Imputation |
| [LLM, agent, NLP](05-llm-agent-nlp/README.md) | [305](05-llm-agent-nlp/nghien-cuu.md) | [96](05-llm-agent-nlp/ung-dung.md) | 'Oh LLM, I'm Asking Thee, Please Give Me a Decision Tree': Zero-Shot Decision Tree Induction and Embedding with Large Language Models |
| [Tìm kiếm, quảng cáo, kinh tế](06-tim-kiem-quang-cao-kinh-te/README.md) | [121](06-tim-kiem-quang-cao-kinh-te/nghien-cuu.md) | [205](06-tim-kiem-quang-cao-kinh-te/ung-dung.md) | Off-Policy Learning-to-Bid with AuctionGym |
| [Bất thường, an ninh](07-bat-thuong-an-ninh/README.md) | [204](07-bat-thuong-an-ninh/nghien-cuu.md) | [79](07-bat-thuong-an-ninh/ung-dung.md) | Deep Weakly-supervised Anomaly Detection |
| [Y tế và khoa học](08-y-te-khoa-hoc/README.md) | [211](08-y-te-khoa-hoc/nghien-cuu.md) | [249](08-y-te-khoa-hoc/ung-dung.md) | ChemicalX: A Deep Learning Library for Drug Pair Scoring |
| [Tin cậy, nhân quả](09-tin-cay-nhan-qua/README.md) | [292](09-tin-cay-nhan-qua/nghien-cuu.md) | [38](09-tin-cay-nhan-qua/ung-dung.md) | Bias Detection via Maximum Subgroup Discrepancy |
| [Thuật toán, học máy](10-thuat-toan-va-hoc-may/README.md) | [416](10-thuat-toan-va-hoc-may/nghien-cuu.md) | [73](10-thuat-toan-va-hoc-may/ung-dung.md) | MCGrad : Multicalibration at Web Scale |
| **Tổng** | **2597** | **1116** | |

Tra cứu và lọc: [`kdd-2022-2026.csv`](kdd-2022-2026.csv).

## Năm bài nên xem đầu tiên

Chọn từ 80 bài gợi ý, ưu tiên dễ giảng, chạy nhẹ và sát môn học. Code chưa được chạy thử.

| Bài | Năm | Loại | Lý do |
|---|---|---|---|
| [Towards Representation Alignment and Uniformity in Collaborative Filtering](https://doi.org/10.1145/3534678.3539253) ([chi tiết](02-he-goi-y/README.md)) | 2022 | Nghiên cứu | Hàm mất mát khoảng 10 dòng; repo kèm 3 bộ dữ liệu khác miền |
| [Simplicial SMOTE: Oversampling Solution to the Imbalanced Learning Problem](https://doi.org/10.1145/3690624.3709268) ([chi tiết](10-thuat-toan-va-hoc-may/README.md)) | 2025 | Nghiên cứu | Minh họa 2D dễ hiểu; nối với phần SMOTE ở buổi 1 |
| [MCGrad : Multicalibration at Web Scale](https://doi.org/10.1145/3770854.3783954) ([chi tiết](10-thuat-toan-va-hoc-may/README.md)) | 2026 | Ứng dụng | Cài bằng pip, có notebook Colab, chạy CPU |
| [Bias Detection via Maximum Subgroup Discrepancy](https://doi.org/10.1145/3711896.3736857) ([chi tiết](09-tin-cay-nhan-qua/README.md)) | 2025 | Nghiên cứu | Cài bằng pip, có notebook, dữ liệu công khai |
| [Less is More: SlimG for Accurate, Robust, and Interpretable Graph Mining](https://doi.org/10.1145/3580305.3599413) ([chi tiết](01-do-thi/README.md)) | 2023 | Nghiên cứu | Mô hình tuyến tính, chạy CPU; repo chưa khai báo license |

## Cách phân loại

| Nhóm | Track của KDD |
|---|---|
| Nghiên cứu | Research (RT) 2309, Datasets and Benchmarks (D&B) 246, bài tổng quan (Survey) 25, Blue Sky Ideas 17 |
| Ứng dụng | Applied Data Science (ADS) 869, AI for Sciences (AI4S) 237, nhóm bài y tế năm 2022 (Health Day) 10 |

- **Danh sách bài:** metadata Crossref. Không gồm keynote, tutorial, workshop, tóm tắt 1–3 trang.
- **Track:** suy từ thứ tự trang trong kỷ yếu, đã đối chiếu với danh sách trên trang KDD cho cả năm 2023, 2024, 2026 và track ADS năm 2025. Năm 2022 và các track còn lại của 2025 chưa có danh sách để đối chiếu. "Health Day" và "Survey" là tên suy đoán cho hai nhóm bài nằm riêng trong kỷ yếu.
- **D&B và AI4S** không có trong lời giảng viên. Xếp D&B vào nghiên cứu, AI4S vào ứng dụng là lựa chọn của người lập; hỏi giảng viên trước khi chọn bài ở hai track này.
- **Topic:** gán tự động bằng từ khóa trên tiêu đề và tóm tắt, sau đó AI duyệt lại theo tiêu đề. Mỗi bài chỉ thuộc một topic nên bài giao thoa có thể nằm ở topic khác; nếu không thấy, tìm trong file CSV.
- **Bài gợi ý:** AI chọn dựa trên tóm tắt và repo. Code **chưa được chạy thử**.

## Trước khi chốt paper

- [ ] Mở DOI, xác nhận bài thuộc đúng năm và track.
- [ ] Chạy được code với dữ liệu mẫu trên Colab hoặc Kaggle.
- [ ] Nêu được 3 ứng dụng cụ thể, mỗi ứng dụng có dữ liệu.
- [ ] Trình bày được phương pháp trong khoảng 10 phút.
