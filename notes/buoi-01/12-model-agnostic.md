# 12. Phương pháp không phụ thuộc mô hình (model-agnostic)

> Kiến thức nền, chưa đối chiếu với slide của lớp. SHAP là một phương pháp trong nhóm này, xem riêng ở [note 11](11-gia-tri-shapley.md).

## 12.1. Ý chính

- **Model-agnostic** nghĩa là coi mô hình như **hộp đen**: chỉ cần đưa đầu vào, nhận dự đoán. Không cần biết bên trong là cây, SVM hay mạng nơ-ron.
- Trong khai thác dữ liệu, từ này thường nói về **phương pháp giải thích mô hình**.
- Lợi ích lớn nhất: **đổi mô hình mà không đổi cách giải thích**, nên so sánh được nhiều mô hình bằng cùng một thước.
- Cái giá: tốn nhiều lần gọi mô hình, và có thể hỏi mô hình ở vùng không có dữ liệu thật.

> **Đừng nhầm:** *Model-Agnostic Meta-Learning* (MAML, Finn và cộng sự 2017) là chuyện khác: học điểm khởi tạo để thích nghi nhanh với tác vụ mới, dùng được cho mọi mô hình huấn luyện bằng gradient. "Model-agnostic" cũng khác [model-centric](08-model-centric-ai.md).

## 12.2. Phân loại

| Câu hỏi | Loại 1 | Loại 2 |
|---|---|---|
| Giải thích từ đâu? | **Tự thân**: mô hình đơn giản, đọc được ngay (cây nông, hồi quy) | **Hậu kiểm**: giải thích sau khi huấn luyện |
| Cần biết cấu trúc? | **Model-specific**: TreeSHAP, gradient, trọng số attention | **Model-agnostic**: chỉ cần `predict` |
| Phạm vi? | **Toàn cục**: mô hình nói chung hoạt động ra sao | **Cục bộ**: vì sao có dự đoán này |

| Phương pháp model-agnostic | Phạm vi | Trả lời |
|---|---|---|
| Permutation importance | Toàn cục | Đặc trưng nào quan trọng với độ chính xác? |
| PDP | Toàn cục | Trung bình, dự đoán đổi ra sao theo x? |
| ICE | Cục bộ, xem nhiều mẫu cùng lúc | Từng mẫu đổi ra sao theo x? |
| ALE | Toàn cục | Như PDP, dùng được khi đặc trưng tương quan |
| Mô hình thay thế | Toàn cục | Có thể tóm tắt mô hình bằng một cây nhỏ không? |
| LIME | Cục bộ | Quanh điểm này, mô hình giống đường thẳng nào? |
| SHAP | Cục bộ, gộp thành toàn cục | Mỗi đặc trưng góp bao nhiêu? |
| Counterfactual | Cục bộ | Cần đổi gì để có kết quả khác? |
| Anchors | Cục bộ | Điều kiện nào đủ để giữ nguyên dự đoán? |

## 12.3. Permutation importance

Xáo trộn **một** cột trên tập test rồi xem sai số tăng bao nhiêu. Mô hình không huấn luyện lại.

**Ví dụ.** Mô hình f(x) = x, nhãn y = (1, 2, 3), x = (1, 2, 3): MSE = 0. Xáo x thành (2, 3, 1): sai số bình phương là 1, 1, 4, MSE = 2. Tầm quan trọng = 2 − 0 = **2**.

- Lặp nhiều lần và báo cáo độ lệch chuẩn.
- Tính trên **test**. Tính trên train thì đặc trưng bị học vẹt cũng trông quan trọng.
- Giá trị quanh 0 hoặc âm: xáo cột không làm kết quả tệ đi trên tập test này.

## 12.4. PDP, ICE và ALE

Cả ba vẽ ảnh hưởng của một đặc trưng x_j.

- **ICE:** với từng mẫu, giữ các cột khác, cho x_j chạy qua nhiều giá trị. Mỗi mẫu một đường.
- **PDP:** trung bình các đường ICE.
- **ALE:** chia x_j thành khoảng. Trong mỗi khoảng, chỉ dùng **mẫu thật** nằm ở đó để đo mức thay đổi, rồi cộng dồn.

**Ví dụ.** f = x₁·x₂, ba mẫu có x₂ = 1, −1, 2. Đặt x₁ = 2: ba đường ICE cho 2, −2, 4, nên PDP(2) = 4/3 ≈ 1,33. Mẫu thứ hai đi **ngược chiều** với trung bình, và PDP không cho thấy điều đó.

| | PDP | ICE | ALE |
|---|---|---|---|
| Thấy tương tác | Không | **Có** | Không (cần ALE bậc hai) |
| Chịu được tương quan | Không | Không | **Tốt hơn** |
| Dễ giải thích | **Dễ** | Dễ | Khó hơn |

## 12.5. Mô hình thay thế và LIME

**Mô hình thay thế toàn cục.** Huấn luyện một cây nhỏ để bắt chước **dự đoán của hộp đen**, không phải nhãn thật. Phải báo cáo **độ trung thực**: cây giống hộp đen bao nhiêu (R² hoặc tỷ lệ trùng).

**LIME** (Ribeiro và cộng sự, **KDD 2016**) làm điều tương tự nhưng chỉ quanh một điểm:

1. Tạo nhiều mẫu gần điểm cần giải thích.
2. Hỏi hộp đen dự đoán các mẫu đó.
3. Gán trọng số lớn cho mẫu gần.
4. Khớp mô hình tuyến tính đơn giản. Hệ số là lời giải thích.

Điểm yếu là phải chọn "gần" bao nhiêu. Mục 12.7 cho thấy lựa chọn này đổi cả con số lẫn độ ổn định.

## 12.6. Counterfactual

Tìm thay đổi **nhỏ nhất** làm dự đoán đổi. Đây là dạng dễ hành động nhất với người dùng.

**Ví dụ.** Điểm vay = 0,02 × thu nhập − 0,01 × nợ (triệu đồng), duyệt khi đạt 0,5. Hồ sơ có thu nhập 20, nợ 10: điểm 0,3, bị từ chối.

- Tăng thu nhập lên 30: 0,6 − 0,1 = 0,5, **được duyệt**.
- Giảm nợ: cần giảm 20 trong khi chỉ nợ 10, **không khả thi**.

Vì vậy lời giải phải khả thi, chỉ đổi thứ người ta đổi được (không đổi tuổi, giới tính), và nên đưa vài phương án.

## 12.7. Thí nghiệm

![Ba biểu đồ: tầm quan trọng hoán vị của ba mô hình trên dữ liệu diabetes; các đường ICE chéo nhau trong khi PDP gần nằm ngang; với đặc trưng tương quan, PDP lệch ở hai đầu còn ALE bám đường đúng](figures/12-model-agnostic.png)

**A. Một cách đo, ba mô hình** (dữ liệu diabetes thật, 442 bệnh nhân; MSE tăng thêm khi xáo cột):

| Mô hình | R² test | `s5` | `bmi` | `s1` |
|---|---|---|---|---|
| Tuyến tính | 0,36 | 1456 ± 400 | 898 ± 293 | **1170 ± 269** |
| Gradient boosting | 0,26 | 720 ± 290 | 740 ± 271 | gần 0 |
| SVM RBF | 0,27 | 759 ± 309 | 605 ± 280 | âm |

- `s5` và `bmi` quan trọng ở **cả ba** mô hình, nên đáng tin hơn là kết luận từ một mô hình.
- `s1` chỉ quan trọng ở mô hình tuyến tính. `s1` và `s2` tương quan 0,90, và mô hình tuyến tính gán cho chúng hai hệ số lớn **trái dấu** để bù nhau. Xáo riêng `s1` phá thế bù trừ đó. Đây là đặc điểm của **mô hình**, không phải của bệnh.
- Cây thay thế sâu 3 giống gradient boosting với R² = 0,78: tóm tắt được phần lớn, không phải tất cả.

**LIME phụ thuộc độ rộng vùng lân cận** (gradient boosting, một bệnh nhân, 10 lần chạy, hệ số theo một độ lệch chuẩn):

| Độ rộng | `s5` | `bmi` | `bp` |
|---|---|---|---|
| 0,5 | 42,3 ± 9,3 | 19,2 ± 12,3 | 14,4 ± 8,6 |
| 2 | 32,0 ± 0,6 | 18,3 ± 0,5 | 12,8 ± 0,5 |
| 10 | 28,2 ± 0,6 | 17,2 ± 0,6 | 12,2 ± 0,2 |

Vùng hẹp thì sát điểm cần giải thích nhưng dao động mạnh. Vùng rộng thì ổn định nhưng không còn cục bộ.

**B. PDP che mất tương tác** (mô phỏng: y = x₁ nếu x₂ > 0, ngược lại y = −x₁). PDP gần nằm ngang, dễ kết luận nhầm là x₁ vô dụng. Các đường ICE thì dốc rõ rệt theo hai chiều ngược nhau. **Luôn vẽ ICE kèm PDP.**

**C. Đặc trưng tương quan** (mô phỏng: y = x₁ + x₂², tương quan 0,97; độ dốc đúng của x₁ là 1). PDP cho 0,88 và lệch ở hai đầu, vì nó hỏi mô hình về những cặp (x₁, x₂) không tồn tại. ALE cho 1,02.

Chạy lại: [`code/model_agnostic.py`](code/model_agnostic.py).

## 12.8. Chọn phương pháp nào?

| Cần | Dùng |
|---|---|
| Xếp hạng đặc trưng | Permutation importance trên test, kèm độ lệch chuẩn |
| Xem chiều và hình dạng ảnh hưởng | PDP + ICE; đặc trưng tương quan thì ALE |
| Giải thích một dự đoán | SHAP |
| Trả lời "tôi cần làm gì để được duyệt?" | Counterfactual |
| Tóm tắt cho người không chuyên | Cây thay thế, kèm độ trung thực |
| Mô hình là cây hoặc boosting | TreeSHAP (model-specific, nhanh và đúng hơn) |

**Cân nhắc trước:** Rudin (2019) cho rằng với quyết định rủi ro cao, nên dùng **mô hình tự giải thích được** thay vì giải thích hộp đen. Hãy thử mô hình đơn giản trước. Ở thí nghiệm A, hồi quy tuyến tính còn đạt R² cao nhất trong ba mô hình.

## 12.9. Lỗi hay gặp

- Coi lời giải thích là **nhân quả**. Tất cả phương pháp trên chỉ mô tả mô hình.
- Giải thích một mô hình đoán kém.
- Xáo từng cột khi các cột tương quan mạnh. Nên xáo cả nhóm.
- Đọc PDP ở vùng không có dữ liệu. Nên vẽ thêm phân bố của x hoặc chỉ vẽ giữa phân vị 2,5% và 97,5%.
- Dùng LIME một lần rồi kết luận. Cần chạy lại với nhiều seed và độ rộng.
- Không báo cáo độ trung thực của mô hình thay thế.

## 12.10. Trong quy trình khám phá tri thức

Các phương pháp này phục vụ bước 6 (đánh giá mẫu) và bước 7 (trình bày tri thức) trong [quy trình KDD](../../docs/03-quy-trinh-kham-pha-tri-thuc.md): biến mô hình dự đoán thành **hiểu biết** mà con người kiểm tra được.

**Gợi ý cho đồ án:** so mô hình của paper với mốc bằng cùng một phương pháp model-agnostic. Nếu hai mô hình cùng độ chính xác nhưng dựa vào đặc trưng khác nhau, đó là một phát hiện đáng báo cáo.

## 12.11. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), chọn theo **tiêu đề**, cần đọc bài trước khi trích dẫn. Nhiều paper dùng "model-agnostic" theo nghĩa rộng: **khung gắn được vào nhiều mô hình**, không phải giải thích mô hình.

| Nghĩa | Paper | Năm |
|---|---|---|
| Giải thích | [CounterNet: End-to-End Training of Prediction Aware Counterfactual Explanations](https://doi.org/10.1145/3580305.3599290) | 2023 |
| Giải thích | [Feature-based Learning for Diverse and Privacy-Preserving Counterfactual Explanations](https://doi.org/10.1145/3580305.3599343) | 2023 |
| Giải thích | [Counterfactual Explanations with Probabilistic Guarantees on their Robustness to Model Change](https://doi.org/10.1145/3690624.3709300) | 2025 |
| Giải thích | [Realistic Counterfactual Explanations via Denial Constraints](https://doi.org/10.1145/3770855.3817712) | 2026 |
| Giải thích | [Explaining Black-Box Language Models: Learning to Optimize Linguistically-Structured Word Subsets](https://doi.org/10.1145/3770855.3817677) | 2026 |
| Khung gắn thêm | [MAP: A Model-agnostic Pretraining Framework for Click-through Rate Prediction](https://doi.org/10.1145/3580305.3599422) | 2023 |
| Khung gắn thêm | [Model-Agnostic Random Weighting for Out-of-Distribution Generalization](https://doi.org/10.1145/3637528.3671762) | 2024 |
| Meta-learning | [MAML-en-LLM: Model Agnostic Meta-Training of LLMs for Improved In-Context Learning](https://doi.org/10.1145/3637528.3671905) | 2024 |

## 12.12. Tự kiểm tra

1. TreeSHAP và KernelSHAP: cái nào model-agnostic?
2. PDP của một đặc trưng nằm ngang. Kết luận được là nó vô dụng không?
3. Hai cột giống hệt nhau, rừng ngẫu nhiên dùng cả hai. Permutation importance của mỗi cột sẽ ra sao?

<details>
<summary>Đáp án</summary>

1. KernelSHAP. TreeSHAP cần cấu trúc cây nên là model-specific.
2. Không. Có thể các nhóm mẫu đi ngược chiều và triệt tiêu. Xem ICE.
3. Thường bị thấp hơn thực tế, vì khi xáo một cột thì mô hình vẫn còn thông tin ở cột kia. Nên xáo cả hai cùng lúc.

</details>

## Liên kết trong repo

- Shapley và SHAP: [note 11](11-gia-tri-shapley.md)
- Đánh giá mô hình: [note 5](05-cac-bai-toan-khai-thac.md)
- Toán (repo `math-for-ml`): [hồi quy và đa cộng tuyến](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-4-thong-ke-toi-uu/ngay-26-hoi-quy-goc-nhin-thong-ke.md)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B6.
