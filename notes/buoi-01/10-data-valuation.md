# 10. Data valuation (định giá dữ liệu)

> Kiến thức nền, chưa đối chiếu với slide của lớp. Đây là phần đào sâu của [data-centric AI](09-data-centric-ai.md).

## 10.1. Ý chính

- **Data valuation** gán cho mỗi mẫu (hoặc mỗi nguồn dữ liệu) một con số: nó **đóng góp bao nhiêu** vào kết quả của mô hình.
- Giá trị **không phải thuộc tính riêng của mẫu**. Nó phụ thuộc thuật toán học, thước đo, tập validation và **các mẫu còn lại**.
- Giá trị âm nghĩa là mẫu làm hại mô hình, thường do nhãn sai hoặc khác phân phối.

| Dùng để | Cách dùng giá trị |
|---|---|
| Làm sạch | Xem lại mẫu có giá trị thấp nhất trước |
| Rút gọn | Bỏ mẫu giá trị thấp, giữ độ chính xác |
| Thu thập thêm | Tìm thêm mẫu giống nhóm giá trị cao |
| Chia lợi ích | Trả tiền cho người góp dữ liệu, học liên kết (federated learning) |
| Giải thích | Dự đoán này chịu ảnh hưởng của mẫu train nào? |

Đừng nhầm với **data pricing**: giá bán trên thị trường còn phụ thuộc cung cầu, quyền riêng tư, chi phí thu thập (Pei, 2022).

## 10.2. Ba thành phần

1. **Tập dữ liệu** D gồm n mẫu.
2. **Thuật toán học** 𝒜, ví dụ hồi quy logistic hoặc k-NN.
3. **Hàm lợi ích** v(S): huấn luyện 𝒜 trên tập con S rồi đo trên validation, ví dụ độ chính xác.

Đổi bất kỳ thành phần nào thì giá trị đổi theo.

## 10.3. Leave-one-out và vì sao chưa đủ

Cách đơn giản nhất: bỏ mẫu i ra xem kết quả giảm bao nhiêu.

```math
\phi_i^{LOO} = v(D) - v(D \setminus \lbrace i \rbrace)
```

**Ví dụ.** Ba mẫu A, B, C, trong đó **B là bản sao của A**. Chưa có dữ liệu thì đoán bừa đúng 0,5.

| Tập S | ∅ | A | B | C | AB | AC | BC | ABC |
|---|---|---|---|---|---|---|---|---|
| v(S) | 0,5 | 0,7 | 0,7 | 0,5 | 0,7 | 0,8 | 0,8 | 0,8 |

- LOO của A: v(ABC) − v(BC) = 0,8 − 0,8 = **0**. Của B cũng **0**. Của C: 0,8 − 0,7 = **0,1**.

LOO nói A và B vô giá trị, nhưng bỏ cả hai thì độ chính xác rơi từ 0,8 xuống 0,5. LOO chỉ xét mẫu khi **mọi mẫu khác đã có mặt**, nên mẫu có bản sao luôn bị coi thường.

## 10.4. Data Shapley

Shapley (1953) chia công bằng phần thưởng cho nhóm người chơi. Ghorbani và Zou (2019) coi mỗi mẫu là một người chơi: lấy **đóng góp thêm trung bình qua mọi tập con**.

```math
\phi_i = \frac{1}{n} \sum_{S \subseteq D \setminus \lbrace i \rbrace} \binom{n-1}{|S|}^{-1} \left[ v(S \cup \lbrace i \rbrace) - v(S) \right]
```

Cách hiểu tương đương: xếp n mẫu theo thứ tự ngẫu nhiên, thêm dần từng mẫu, ghi mức tăng khi thêm mẫu i, rồi lấy trung bình qua mọi thứ tự.

**Tính tiếp ví dụ.** Với 3 mẫu có 6 thứ tự.

| Mẫu | Đứng đầu (2/6) | Đứng thứ hai (1/6 mỗi trường hợp) | Đứng cuối (2/6) | Shapley |
|---|---|---|---|---|
| A | +0,2 | sau B: 0; sau C: +0,3 | 0 | **0,117** |
| B | +0,2 | sau A: 0; sau C: +0,3 | 0 | **0,117** |
| C | 0 | sau A: +0,1; sau B: +0,1 | +0,1 | **0,067** |

Tổng: 0,117 + 0,117 + 0,067 ≈ 0,3 = v(ABC) − v(∅). Shapley ghi nhận A và B, và chia đều cho hai bản sao.

**Vì sao chọn Shapley?** Đây là cách chia **duy nhất** thỏa cả bốn tính chất:

| Tính chất | Nghĩa |
|---|---|
| Hiệu quả | Tổng giá trị = v(D) − v(∅) |
| Đối xứng | Hai mẫu đóng góp như nhau thì giá trị bằng nhau |
| Người chơi rỗng | Mẫu không bao giờ thay đổi kết quả có giá trị 0 |
| Cộng tính | Giá trị theo tổng hai thước đo bằng tổng hai giá trị |

**Trở ngại:** phải xét 2ⁿ tập con, mỗi tập một lần huấn luyện. Với 1.000 mẫu là không thể tính trực tiếp.

## 10.5. Các phương pháp

| Phương pháp | Ý tưởng | Huấn luyện lại? | Lưu ý |
|---|---|---|---|
| Leave-one-out | Bỏ từng mẫu | n lần | Bỏ qua mẫu có bản sao |
| TMC-Shapley (2019) | Lấy mẫu hoán vị, dừng sớm khi v gần v(D) | Rất nhiều lần | Đúng nghĩa Shapley nhưng chậm, có nhiễu |
| **KNN-Shapley** (2019) | Công thức chính xác khi mô hình là k-NN | Không | Nhanh; giá trị là theo k-NN |
| Beta Shapley (2021) | Tăng trọng số cho tập con nhỏ, nơi tín hiệu rõ | Nhiều lần | Bỏ tính chất hiệu quả |
| Data Banzhaf (2022) | Mọi tập con cùng trọng số | Nhiều lần | Thứ hạng bền với nhiễu huấn luyện |
| Influence function (2017) | Đạo hàm: tăng nhẹ trọng số một mẫu thì sao? | Không | Cần Hessian; kém tin cậy với mạng sâu |
| TracIn (2020), TRAK (2023) | Dùng gradient trong huấn luyện hoặc phép chiếu ngẫu nhiên | Không, hoặc vài mô hình | Cho mạng lớn |
| DVRL (2019) | Học bộ chọn mẫu bằng học tăng cường | Huấn luyện chung | Khó chỉnh |
| [LAVA](13-lava.md) (2023) | Khoảng cách phân phối giữa train và validation | Không | Không cần chọn trước mô hình |
| In-Run Data Shapley (2024) | Cộng dồn đóng góp qua từng bước gradient | Một lần chạy | Giá trị cho đúng lần chạy đó |

**KNN-Shapley.** Với một mẫu validation nhãn y, xếp các mẫu train từ gần tới xa. Đặt mᵢ = 1 nếu mẫu thứ i có nhãn y, ngược lại 0. Khi n ≥ K:

```math
s_n = \frac{m_n}{n}, \qquad s_i = s_{i+1} + \frac{m_i - m_{i+1}}{K} \cdot \frac{\min(K, i)}{i}
```

Lấy trung bình qua các mẫu validation. Chi phí chủ yếu là sắp xếp: O(n log n) cho mỗi mẫu validation.

**Ví dụ.** K = 1, mẫu validation là "mèo". Ba mẫu train từ gần tới xa: mèo, chó, mèo.

- s₃ = 1/3
- s₂ = 1/3 + (0 − 1) × 1/2 = −1/6
- s₁ = −1/6 + (1 − 0) × 1 = 5/6

Tổng bằng 1, đúng bằng v(D): láng giềng gần nhất là mèo nên đoán đúng. Mẫu "chó" chen gần có giá trị **âm**.

## 10.6. Thí nghiệm

1.797 ảnh chữ số 8×8: 60% train, 16% validation, 24% test. 20% nhãn train bị làm sai có chủ đích. Giá trị tính trên **validation** bằng k-NN (K = 5), còn mô hình được huấn luyện lại là **hồi quy logistic**, chấm trên test. Trung bình 5 lần chia.

![Ba biểu đồ so KNN-Shapley, leave-one-out và ngẫu nhiên: bỏ mẫu giá trị thấp theo KNN-Shapley làm độ chính xác tăng rồi giảm; bỏ mẫu giá trị cao làm độ chính xác rơi nhanh; xem 20% mẫu giá trị thấp nhất tìm được khoảng 96% nhãn sai](figures/10-data-valuation.png)

| | KNN-Shapley | Leave-one-out | Ngẫu nhiên |
|---|---|---|---|
| Chưa bỏ mẫu nào | 88,6 | 88,6 | 88,6 |
| Bỏ 20% **giá trị thấp** nhất | **95,4** | 89,6 | 86,3 |
| Bỏ 50% giá trị thấp nhất | **92,1** | 89,1 | 80,6 |
| Bỏ 50% **giá trị cao** nhất | 57,1 | 70,9 | 81,7 |
| Nhãn sai tìm được khi xem 20% giá trị thấp nhất | **96%** | 63% | 19% |

1. **Bỏ bớt dữ liệu làm mô hình tốt hơn**, nếu bỏ đúng mẫu: từ 88,6 lên 95,4. Bỏ một nửa vẫn hơn dùng tất cả.
2. **Quá tay thì giảm.** Kết quả cao nhất ở khoảng 20%, gần đúng tỷ lệ nhãn sai. Sau đó ta bắt đầu bỏ mẫu tốt.
3. **LOO kém hơn hẳn, dù vẫn hơn ngẫu nhiên.** 67% số mẫu có giá trị LOO đúng bằng 0 nên không xếp hạng được với nhau. Với k-NN, bỏ một mẫu ngoài K láng giềng gần nhất thì dự đoán không đổi, còn bỏ một láng giềng thì mẫu kế tiếp thế chỗ.
4. **Giá trị chuyển được sang mô hình khác.** Tính bằng k-NN nhưng vẫn có ích cho hồi quy logistic. Điều này không được đảm bảo với mọi cặp mô hình.

**So với [note 9](09-data-centric-ai.md):** chỉ để tìm nhãn sai, cách xếp theo xác suất dự đoán chéo cũng tìm được 95% ở mức 20%, và **không cần tập validation sạch**. Data valuation đáng dùng hơn khi cần rút gọn dữ liệu, so các nguồn dữ liệu, hoặc chia lợi ích.

**Giới hạn:** một bộ dữ liệu nhỏ, nhãn sai ngẫu nhiên, tập validation có nhãn đúng.

Chạy lại: [`code/data_valuation.py`](code/data_valuation.py). Script tự kiểm tra công thức KNN-Shapley bằng cách duyệt hết tập con trên một bộ 8 mẫu.

## 10.7. Khi nào dùng cách nào?

| Tình huống | Gợi ý |
|---|---|
| Vài chục nghìn mẫu, muốn nhanh | KNN-Shapley trên embedding |
| Vài nguồn dữ liệu, cần chia công bằng | Shapley trên **từng nguồn**: 5 nguồn chỉ có 32 tập con, tính chính xác được |
| Mô hình lớn, chỉ huấn luyện được một lần | TracIn, TRAK, In-Run Data Shapley |
| Chưa biết sẽ dùng mô hình nào | LAVA ([note 13](13-lava.md)) |
| Chỉ cần tìm nhãn sai | Confident learning ([note 9](09-data-centric-ai.md)) |

Thư viện [OpenDataVal](https://arxiv.org/abs/2306.10577) gom nhiều phương pháp để so trên cùng một chuẩn.

## 10.8. Lỗi hay gặp

- **Tính giá trị trên tập test** rồi bỏ mẫu theo đó: rò rỉ dữ liệu, điểm test không còn tin được.
- Coi giá trị là tuyệt đối. Đổi tập validation thì thứ hạng có thể đổi.
- Validation bị lệch: nhóm hiếm trong validation sẽ bị định giá thấp rồi bị xóa, làm mô hình bất công hơn.
- Tự động xóa mẫu giá trị thấp. Mẫu khó và mẫu hiếm cũng có thể có giá trị thấp, nên cần người xem.
- Trả tiền theo Shapley mà không kiểm tra **sao chép**. Ở mục 10.4, nếu chỉ có A và C thì A được 0,25 và C được 0,05. Khi người khác nộp B chép từ A, B vẫn được 0,117 dù không thêm thông tin mới, còn A tụt xuống 0,117. Cần khử trùng trước khi định giá.

## 10.9. Trong quy trình khám phá tri thức

Data valuation nối bước 6 (đánh giá) ngược về bước 1 (làm sạch) và bước 3 (chọn lọc) trong [quy trình KDD](../../docs/03-quy-trinh-kham-pha-tri-thuc.md): kết quả của mô hình cho biết nên giữ, sửa hay tìm thêm dữ liệu nào.

**Gợi ý demo cho đồ án:** một bảng dữ liệu, một mô hình, ba đường cong như mục 10.6. Có thể làm thành ba ứng dụng: tìm nhãn sai, rút gọn dữ liệu, và chia lợi ích giữa các nguồn.

## 10.10. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), chọn theo **tiêu đề**, cần đọc bài trước khi trích dẫn.

| Paper | Năm | Track |
|---|---|---|
| [ShapleyFL: Robust Federated Learning Based on Shapley Value](https://doi.org/10.1145/3580305.3599500) | 2023 | Nghiên cứu |
| [NFT-Based Data Marketplace with Digital Watermarking](https://doi.org/10.1145/3580305.3599876) | 2023 | Ứng dụng |
| [EcoVal: An Efficient Data Valuation Framework for Machine Learning](https://doi.org/10.1145/3637528.3672068) | 2024 | Nghiên cứu |
| [On the Support Vector Effect in DNNs: Rethinking Data Selection and Attribution](https://doi.org/10.1145/3690624.3709295) | 2025 | Nghiên cứu |
| [FLMarket: Enabling Privacy-preserved Pre-training Data Pricing for Federated Learning](https://doi.org/10.1145/3690624.3709346) | 2025 | Nghiên cứu |
| [Shapley Value-driven Data Pruning for Recommender Systems](https://doi.org/10.1145/3711896.3737127) | 2025 | Nghiên cứu |
| [LTSV: Layered Type-Constrained Shapley Value for Heterogeneous Graph Data Valuation](https://doi.org/10.1145/3770855.3817695) | 2026 | Nghiên cứu |
| [Accelerating Influence Function Estimation for Large Language Models: A Practical Design](https://doi.org/10.1145/3770855.3817953) | 2026 | Nghiên cứu |

## 10.11. Tự kiểm tra

1. Hai nguồn dữ liệu X, Y: v(∅) = 0,5, v(X) = 0,8, v(Y) = 0,6, v(XY) = 0,9. Tính Shapley của mỗi nguồn.
2. Vì sao LOO của phần lớn mẫu gần bằng 0 khi dữ liệu lớn?
3. Mẫu có giá trị âm có chắc là nhãn sai không?

<details>
<summary>Đáp án</summary>

1. X: (0,3 + 0,3)/2 = 0,3. Y: (0,1 + 0,1)/2 = 0,1. Tổng 0,4 = 0,9 − 0,5.
2. Các mẫu khác thường đã chứa thông tin tương tự, nên bỏ một mẫu không đổi kết quả.
3. Không. Có thể là mẫu hiếm, mẫu khó, hoặc tập validation không đại diện. Giá trị âm là lý do để xem lại, chưa phải bằng chứng.

</details>

## Liên kết trong repo

- Nền tảng Shapley và SHAP cho đặc trưng: [note 11](11-gia-tri-shapley.md)
- Định giá không cần chọn mô hình: [note 13](13-lava.md)
- Data-centric AI, tìm nhãn sai: [note 9](09-data-centric-ai.md)
- Model-centric AI: [note 8](08-model-centric-ai.md)
- Rò rỉ dữ liệu: [note 2](02-du-lieu-va-tien-xu-ly.md), mục 2.5
- Toán (repo `math-for-ml`): [Hessian](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-2-giai-tich/ngay-12-jacobian-hessian.md) cho influence function, [Monte Carlo](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-3-xac-suat/ngay-20-luat-so-lon-gioi-han-trung-tam.md) cho TMC-Shapley

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B4.
