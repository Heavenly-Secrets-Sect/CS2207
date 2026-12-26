# 8. Model-centric AI

> Kiến thức nền, chưa đối chiếu với slide của lớp.

## 8.1. Ý chính

- **Model-centric AI** (lấy mô hình làm trung tâm): **giữ nguyên dữ liệu**, cải thiện kết quả bằng cách thay đổi mô hình, hàm mất mát, siêu tham số, cách huấn luyện.
- **Data-centric AI** (lấy dữ liệu làm trung tâm): **giữ nguyên mô hình**, cải thiện dữ liệu một cách có hệ thống.
- Hai hướng **bổ sung cho nhau**. Câu hỏi đúng là "lúc này lỗi nằm ở đâu?", không phải "hướng nào tốt hơn?".

| | Model-centric | Data-centric |
|---|---|---|
| Giữ cố định | Dữ liệu | Mô hình |
| Thay đổi | Kiến trúc, loss, siêu tham số, thuật toán tối ưu | Nhãn, độ phủ, đặc trưng, mẫu lỗi |
| Vòng lặp | Huấn luyện → đo → sửa mô hình | Huấn luyện → phân tích lỗi → sửa dữ liệu |
| Hợp khi | Dữ liệu đủ tốt, có bộ chuẩn chung | Nhãn nhiễu, dữ liệu ít hoặc lệch |
| Rủi ro | Học theo lỗi của dữ liệu, khớp quá vào bộ test chung | Tốn công gán nhãn, sửa dữ liệu theo ý chủ quan |
| Ai làm nhiều | Nghiên cứu, thi đấu trên benchmark | Triển khai thực tế |

## 8.2. Vòng lặp model-centric

```mermaid
flowchart LR
    D[(Dữ liệu cố định)] --> S[Chia train / validation / test]
    S --> B[Mốc đơn giản]
    B --> M[Đổi mô hình, loss,<br/>siêu tham số]
    M --> T[Huấn luyện]
    T --> V[Đo trên validation]
    V -- chưa đạt --> M
    V -- chọn xong --> K[Đo trên test, một lần]
    V -. hết cải thiện: xem lại dữ liệu .-> D
```

Mũi tên nét đứt là chỗ chuyển sang data-centric.

## 8.3. Các đòn bẩy của model-centric

| Đòn bẩy | Ví dụ | Khi nào thử |
|---|---|---|
| Chọn họ mô hình | Tuyến tính → cây tăng cường → mạng nơ-ron | Mốc còn kém trên **cả train** (underfit) |
| Kiến trúc | CNN, Transformer, GNN | Dữ liệu có cấu trúc riêng: ảnh, chuỗi, đồ thị |
| Hàm mất mát | Trọng số lớp, focal loss | Loss mặc định không khớp mục tiêu |
| Điều chuẩn | L1, L2, dropout, dừng sớm | Train tốt, validation kém (overfit) |
| Siêu tham số | Grid, random, Bayesian optimization | Đã chọn được họ mô hình |
| Học chuyển giao | Fine-tune, LoRA | Ít nhãn, có mô hình huấn luyện trước |
| Kết hợp mô hình | Bagging, boosting, stacking | Cần thêm chút chính xác, chấp nhận chậm hơn |
| Tăng quy mô | Nhiều tham số hơn | Có thêm dữ liệu và tài nguyên tương ứng |

- **Dữ liệu bảng:** Grinsztajn và cộng sự (2022) thấy mô hình cây vẫn hơn deep learning trên các bộ dữ liệu cỡ vừa (khoảng 10 nghìn mẫu). Đừng mặc định mô hình mới hơn là tốt hơn.
- **Mô hình ngôn ngữ lớn:** Hoffmann và cộng sự (2022) cho thấy với ngân sách tính toán cố định, số tham số và số token nên tăng **cùng nhau**. Chỉ tăng mô hình là chưa tối ưu.

## 8.4. Vì sao có tranh luận này

- Andrew Ng cổ vũ data-centric từ năm 2021. Ví dụ ông hay kể là bài toán phát hiện lỗi thép: mốc 76,2%, chỉnh mô hình không cải thiện, sửa dữ liệu lên 93,1%. Số này đến từ [bài nói và báo chí](https://aibusiness.com/document.asp?doc_id=776605), **không phải nghiên cứu có bình duyệt**, nên chỉ dùng để minh họa.
- Sambasivan và cộng sự (2021) phỏng vấn 53 người làm AI ở lĩnh vực rủi ro cao: 92% gặp ít nhất một *data cascade*, tức lỗi dữ liệu ban đầu lan thành hậu quả về sau.
- Northcutt và cộng sự (2021) ước tính trung bình ít nhất 3,3% nhãn sai trong **tập test** của 10 bộ dữ liệu phổ biến. Khi hai mô hình chỉ hơn nhau vài phần nghìn, thứ hạng có thể do nhãn sai. Họ cũng thấy mô hình nhỏ hơn có thể thực dụng hơn khi dữ liệu nhiều nhãn sai.

## 8.5. Thí nghiệm: sửa mô hình hay sửa nhãn?

Dữ liệu: 1.797 ảnh chữ số 8×8 có sẵn trong scikit-learn, 60% train, 40% test. Nhãn train bị làm sai **có chủ đích** ở mức 0%, 10%, 30%. Test giữ nhãn gốc. Số liệu là trung bình 5 lần chia.

![Độ chính xác của bảy cách làm ở ba mức nhãn sai 0%, 10%, 30%: đổi sang SVM tăng ở cả ba mức; lọc nhãn giúp khi có nhãn sai nhưng làm giảm khi nhãn sạch; SVM với nhãn đúng luôn cao nhất hoặc đồng hạng nhất](figures/08-model-centric-vs-data-centric.png)

| Cách làm | Sai 0% | Sai 10% | Sai 30% |
|---|---|---|---|
| Mốc: hồi quy logistic (C = 1) | 96,6 | 91,2 | 84,9 |
| *Mô hình:* tinh chỉnh C | 96,5 | 94,5 | 92,4 |
| *Mô hình:* đổi sang SVM RBF | **98,0** | 97,8 | 96,4 |
| *Dữ liệu:* lọc nhãn nghi sai | 94,9 | 95,1 | 94,0 |
| *Dữ liệu:* sửa đúng mọi nhãn | 96,6 | 96,6 | 96,6 |
| *Cả hai:* SVM + lọc nhãn | 96,7 | 96,7 | 95,9 |
| *Cả hai:* SVM + nhãn đúng | **98,0** | **98,0** | **98,0** |

**Đọc kết quả:**

1. **Đổi mô hình có tác dụng thật.** Khi 10% nhãn sai, SVM trên nhãn bẩn (97,8) hơn cả hồi quy logistic trên nhãn đúng (96,6).
2. **Dữ liệu càng bẩn, sửa dữ liệu càng đáng giá.** Với SVM, sửa hết nhãn thêm 0 điểm ở mức 0%, 0,2 ở mức 10% và 1,6 ở mức 30%.
3. **"Làm sạch" tự động có thể gây hại.** Khi nhãn vốn đúng, bộ lọc vẫn bỏ 6,5% mẫu mà mô hình đoán sai, tức các mẫu khó, và kết quả giảm từ 96,6 xuống 94,9.
4. **Kết hợp cả hai cho kết quả tốt nhất**, nhưng phải là sửa đúng nhãn, không phải lọc máy móc.

**Giới hạn:** một bộ dữ liệu nhỏ, nhãn sai ngẫu nhiên đều. Nhãn sai ngoài thực tế thường có quy luật (nhầm 4 với 9), khó hơn cho mô hình. "Sửa đúng mọi nhãn" là mức trần lý tưởng, thực tế phải trả công gán lại.

Chạy lại: [`code/model_centric.py`](code/model_centric.py).

## 8.6. Chọn hướng nào trước?

| Dấu hiệu | Ưu tiên |
|---|---|
| Kém trên cả train lẫn validation, nhãn đã kiểm tra | Mô hình: mạnh hơn, thêm đặc trưng |
| Train tốt, validation kém | Mô hình: điều chuẩn. Dữ liệu: thêm mẫu |
| Nhiều mô hình khác nhau cùng sai trên một nhóm mẫu | Dữ liệu: xem nhãn và độ phủ của nhóm đó |
| Hai người gán nhãn không đồng ý với nhau | Dữ liệu: viết lại hướng dẫn gán nhãn |
| Offline tốt, triển khai kém | Dữ liệu: rò rỉ hoặc phân phối đã đổi |
| Tinh chỉnh mãi chỉ thêm phần nghìn | Dừng chỉnh mô hình, phân tích lỗi |

Cách rẻ nhất để quyết định: lấy khoảng 100 mẫu dự đoán sai, đọc từng mẫu, đếm xem bao nhiêu do nhãn, bao nhiêu do mô hình.

## 8.7. Trong quy trình khám phá tri thức

- **Model-centric** nằm ở bước 5 (khai thác). **Data-centric** nằm ở bước 1–4 (tiền xử lý).
- Các mũi tên quay lui trong [quy trình KDD](../../docs/03-quy-trinh-kham-pha-tri-thuc.md) chính là lúc chuyển giữa hai hướng.
- Mẫu đồ án: báo cáo cả hai, ví dụ bảng 2 × 2 gồm (mô hình gốc, mô hình mới) × (dữ liệu gốc, dữ liệu đã sửa). Bảng này cho biết cải thiện đến từ đâu.

**Lỗi hay gặp khi làm model-centric:**

- Tinh chỉnh kỹ mô hình của mình nhưng để mốc so sánh ở tham số mặc định. Ở mục 8.5, riêng việc chỉnh C đã thêm 7,5 điểm khi 30% nhãn sai.
- Chọn mô hình theo điểm test. Phải chọn trên validation.
- Báo cáo một lần chạy, không có độ lệch chuẩn.
- Đổi nhiều thứ cùng lúc nên không biết thứ nào có tác dụng. Cần ablation: bỏ từng thành phần rồi đo lại.

## 8.8. Paper KDD 2022–2026 theo hai hướng

Lấy từ [danh mục `papers/`](../../papers/README.md). Việc xếp nhóm dựa trên **tiêu đề**, cần đọc bài trước khi trích dẫn.

| Hướng | Paper | Năm |
|---|---|---|
| Model | [TSMixer: Lightweight MLP-Mixer Model for Multivariate Time Series Forecasting](https://doi.org/10.1145/3580305.3599533) | 2023 |
| Model | [Deep Pipeline Embeddings for AutoML](https://doi.org/10.1145/3580305.3599303) | 2023 |
| Model | [AutoSTF: Decoupled Neural Architecture Search for Cost-Effective Automated Spatio-Temporal Forecasting](https://doi.org/10.1145/3690624.3709323) | 2025 |
| Model | [On the Hyperparameter Loss Landscapes of Machine Learning Models](https://doi.org/10.1145/3690624.3709229) | 2025 |
| Data | [A Data-centric Framework to Endow GNNs with Out-Of-Distribution Detection Ability](https://doi.org/10.1145/3580305.3599244) | 2023 |
| Data | [Graph Anomaly Detection with Few Labels: A Data-Centric Approach](https://doi.org/10.1145/3637528.3671929) | 2024 |
| Data | [Advancing Graph Foundation Models: A Data-Centric Perspective](https://doi.org/10.1145/3711896.3736833) | 2025 |
| Data (ứng dụng) | [Data-Centric Dual-Layer Adversarial Learning for Fraud Detection under Label Delay and Concept Drift](https://doi.org/10.1145/3770854.3783941) | 2026 |

## 8.9. Tự kiểm tra

1. Nhóm A thay ResNet bằng ViT, nhóm B gán lại 500 nhãn mâu thuẫn. Nhóm nào model-centric?
2. Tăng cường dữ liệu (augmentation) thuộc hướng nào?
3. Vì sao ở mục 8.5 lọc nhãn lại làm kết quả kém đi khi nhãn sạch?

<details>
<summary>Đáp án</summary>

1. Nhóm A. Nhóm B là data-centric.
2. Thường xếp vào data-centric vì thay đổi dữ liệu huấn luyện, nhưng nhiều người coi nó là một phần của công thức huấn luyện. Ranh giới không tuyệt đối.
3. Bộ lọc bỏ mẫu mà mô hình đoán sai. Khi nhãn đúng, đó là các mẫu khó nằm gần ranh giới lớp, chính là các mẫu mang nhiều thông tin.

</details>

## Liên kết trong repo

- Data-centric AI chi tiết: [note 9](09-data-centric-ai.md)
- Nhãn sai, giá trị thiếu, rò rỉ: [note 2](02-du-lieu-va-tien-xu-ly.md), [note 4](04-ky-thuat-tien-xu-ly.md)
- Cách đánh giá mô hình: [note 5](05-cac-bai-toan-khai-thac.md)
- Toán của phần mô hình (repo `math-for-ml`): [tối ưu](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-4-thong-ke-toi-uu/ngay-27-toi-uu-loi-gradient-descent.md), [bias–variance](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-4-thong-ke-toi-uu/ngay-22-thong-ke-mo-ta-uoc-luong.md)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B3.
