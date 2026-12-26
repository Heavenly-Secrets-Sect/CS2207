# 18. Phân lớp (classification) và hồi quy (regression)

> Kiến thức nền, chưa đối chiếu với slide của lớp. Đọc sau [note 5](05-cac-bai-toan-khai-thac.md), mục 5.2–5.3 (information gain trên "play tennis", precision, recall, MAE, RMSE). Note này đi sâu hơn vào cách từng thuật toán hoạt động, cách chọn và cách đánh giá.

## 18.1. Ý chính

Cả hai là **học có giám sát**: học hàm f từ các cặp (x, y) đã biết để đoán y cho x mới. Khác nhau ở **y**.

| | Phân lớp | Hồi quy |
|---|---|---|
| y là | Nhãn rời rạc | Số |
| Ví dụ | Khách có vỡ nợ không? | Khách sẽ chi bao nhiêu? |
| Đầu ra hữu ích | **Xác suất** từng lớp, rồi mới chọn nhãn | Giá trị, nên kèm khoảng dự đoán |
| Hàm mất mát thường dùng | Cross-entropy, hinge | Bình phương sai số, trị tuyệt đối |
| Mốc đơn giản nhất | Luôn đoán lớp đông nhất | Luôn đoán trung bình |
| Độ đo | Precision, recall, F1, PR-AUC | MAE, RMSE, R² |

**Dễ nhầm:**

- **Hồi quy logistic** là thuật toán **phân lớp**, dù tên có chữ "hồi quy".
- Mã hóa lớp thành số 1, 2, 3 không biến bài toán thành hồi quy.
- Nhãn có thứ tự (1–5 sao) nằm giữa hai loại, gọi là hồi quy thứ bậc (ordinal).
- Chia số thành khoảng để phân lớp được, nhưng mất thông tin: đoán lệch 1 đồng hay 1 triệu đều tính là sai như nhau.

**Các bước:** chia dữ liệu → dựng mốc → huấn luyện trên train → chọn tham số trên validation → chấm một lần trên test → phân tích lỗi.

---

**PHẦN A. PHÂN LỚP**

## 18.2. Cây quyết định

Hỏi lần lượt từng thuộc tính, mỗi câu hỏi làm các nhóm con "thuần" hơn. Dữ liệu tự đặt: 10 khách vay, 7 trả đúng hạn, 3 vỡ nợ.

| Thu nhập | Từng nợ xấu | Trả đúng hạn | Vỡ nợ |
|---|---|---|---|
| Cao | Không | 4 | 0 |
| Cao | Có | 1 | 1 |
| Thấp | Không | 2 | 1 |
| Thấp | Có | 0 | 1 |

Độ "lẫn" của một nút, với p là tỷ lệ từng lớp:

```math
\text{Entropy} = -\sum_c p_c \log_2 p_c, \qquad \text{Gini} = 1 - \sum_c p_c^2
```

Tại gốc: Entropy = 0,881; Gini = 1 − 0,7² − 0,3² = 0,42.

| Chia theo | Nhóm con (trả, vỡ) | Giảm entropy (information gain) | Giảm Gini |
|---|---|---|---|
| Thu nhập | cao (5, 1), thấp (2, 2) | 0,091 | 0,053 |
| **Từng nợ xấu** | không (6, 1), có (1, 2) | **0,192** | **0,115** |

Cả hai tiêu chí đều chọn "từng nợ xấu" làm câu hỏi đầu tiên.

| Thuật toán | Tiêu chí | Đặc điểm |
|---|---|---|
| ID3 | Information gain | Thiên vị thuộc tính nhiều giá trị |
| C4.5 | Gain ratio | Sửa thiên vị đó, xử lý được số và giá trị thiếu |
| CART | Gini (phân lớp), phương sai (hồi quy) | Luôn chia hai; bản dùng trong scikit-learn |

**Chống quá khớp:** giới hạn độ sâu, số mẫu tối thiểu mỗi lá (cắt trước), hoặc cho cây mọc hết rồi tỉa (cắt sau).

## 18.3. Naive Bayes

Dùng định lý Bayes và giả định các thuộc tính **độc lập khi đã biết lớp**:

```math
P(y \mid x) \ \propto\ P(y) \prod_j P(x_j \mid y)
```

**Tính tay.** Khách mới: thu nhập thấp, từng nợ xấu.

- Trả đúng hạn: 7/10 × 2/7 × 1/7 = 0,029
- Vỡ nợ: 3/10 × 2/3 × 2/3 = 0,133

Chuẩn hóa: P(vỡ nợ) = 0,133/(0,029 + 0,133) ≈ **82%**. Dự đoán vỡ nợ.

**Vấn đề số 0:** nếu một giá trị chưa từng xuất hiện trong một lớp thì cả tích bằng 0. Cách sửa là **làm trơn Laplace**: cộng 1 vào tử, cộng số giá trị của thuộc tính vào mẫu. Ở đây: 0,7 × 3/9 × 2/9 = 0,052 và 0,3 × 3/5 × 3/5 = 0,108, tức 68% vỡ nợ. Ít dữ liệu nên làm trơn thay đổi kết quả khá nhiều.

Giả định độc lập thường sai, nhưng **thứ hạng lớp** vẫn hay đúng. Xác suất thì thường quá tự tin.

## 18.4. k-NN, hồi quy logistic, SVM

**k-NN:** nhìn k mẫu gần nhất rồi bầu chọn. k nhỏ thì nhạy nhiễu, k lớn thì mờ ranh giới. **Bắt buộc cân nhắc chuẩn hóa**: thu nhập (hàng triệu) sẽ lấn át tuổi (hàng chục).

**Hồi quy logistic:** tính tổng có trọng số rồi ép về khoảng 0–1.

```math
P(y = 1 \mid x) = \frac{1}{1 + e^{-(b + w^\top x)}}
```

Hệ số w đọc được: tăng xⱼ một đơn vị thì **odds** nhân với e^wⱼ. Ví dụ w = 0,7 thì odds tăng khoảng gấp đôi (e^0,7 ≈ 2,01). Odds tăng gấp đôi **không** có nghĩa là xác suất tăng gấp đôi.

**SVM:** tìm ranh giới có **lề rộng nhất**. Chỉ các mẫu sát lề (véc-tơ hỗ trợ) quyết định ranh giới. Kernel cho phép ranh giới cong. Tham số C lớn thì cố phân đúng từng mẫu, dễ quá khớp.

## 18.5. Kết hợp nhiều mô hình (ensemble)

| | Bagging, random forest | Boosting (AdaBoost, XGBoost, LightGBM) |
|---|---|---|
| Cách làm | Nhiều cây **song song**, mỗi cây thấy một mẫu dữ liệu và nhóm thuộc tính ngẫu nhiên | Cây **nối tiếp**, cây sau sửa lỗi cây trước |
| Chủ yếu giảm | Phương sai (dao động) | Độ chệch (bias) |
| Thêm nhiều cây | Hầu như không gây quá khớp thêm | Có thể quá khớp, nên dừng sớm |
| Công chỉnh tham số | Ít | Nhiều hơn |

## 18.6. Từ xác suất đến quyết định

Mô hình cho xác suất, còn **ngưỡng** là quyết định nghiệp vụ. Nếu bỏ sót tốn C_FN, báo nhầm tốn C_FP, và xác suất đáng tin, thì ngưỡng nên là:

```math
t = \frac{C_{FP}}{C_{FP} + C_{FN}}
```

Bỏ sót đắt gấp 9 lần báo nhầm thì t = 1/(1 + 9) = 0,1.

| Câu hỏi | Độ đo |
|---|---|
| Trong số báo động, bao nhiêu đúng? | Precision |
| Trong số ca thật, bắt được bao nhiêu? | Recall |
| Xếp hạng tốt không, chưa cần ngưỡng? | ROC-AUC; lớp hiếm thì xem thêm PR-AUC |
| Xác suất có đúng nghĩa đen không? | Biểu đồ hiệu chỉnh (calibration), Brier score |

**Nhiều lớp:** *macro* lấy trung bình đều các lớp, nên lớp hiếm được coi trọng ngang lớp đông. *Micro* gộp mọi mẫu, nên lớp đông chi phối.

**Lớp mất cân bằng:** thử trước việc đổi ngưỡng và đặt trọng số lớp; SMOTE chỉ làm trên train ([note 4](04-ky-thuat-tien-xu-ly.md)).

---

**PHẦN B. HỒI QUY**

## 18.7. Hồi quy tuyến tính

Tìm đường ŷ = a + bx có **tổng bình phương sai số** nhỏ nhất.

```math
b = \frac{\sum_i (x_i - \bar{x})(y_i - \bar{y})}{\sum_i (x_i - \bar{x})^2}, \qquad a = \bar{y} - b\,\bar{x}
```

**Tính tay.** x = 1, 2, 3, 4, 5 và y = 2, 4, 5, 4, 5. Trung bình: 3 và 4.

- Tử số: (−2)(−2) + (−1)(0) + 0(1) + 1(0) + 2(1) = 6
- Mẫu số: 4 + 1 + 0 + 1 + 4 = 10
- b = **0,6**; a = 4 − 0,6 × 3 = **2,2**

| x | y | ŷ | Phần dư y − ŷ |
|---|---|---|---|
| 1 | 2 | 2,8 | −0,8 |
| 2 | 4 | 3,4 | 0,6 |
| 3 | 5 | 4,0 | 1,0 |
| 4 | 4 | 4,6 | −0,6 |
| 5 | 5 | 5,2 | −0,2 |

- SSE = 0,64 + 0,36 + 1 + 0,36 + 0,04 = 2,4; tổng biến động quanh trung bình SST = 6
- R² = 1 − 2,4/6 = **0,6**; MAE = 0,64; RMSE = √(2,4/5) = 0,69

**Nhạy với ngoại lai:** đổi điểm cuối từ 5 thành 25 thì b nhảy từ 0,6 lên **4,6**. Khi có ngoại lai, cân nhắc MAE hoặc Huber làm hàm mất mát.

## 18.8. Hồi quy có phạt

Nhiều đặc trưng hoặc đặc trưng tương quan mạnh làm hệ số phình to và dao động. Thêm phạt để kìm lại:

| | Phạt | Tác dụng | Hợp khi |
|---|---|---|---|
| Ridge | λ Σ w² | Co mọi hệ số, hiếm khi về 0 | Nhiều đặc trưng tương quan |
| Lasso | λ Σ (trị tuyệt đối của w) | Đưa một số hệ số về **đúng 0** | Muốn chọn đặc trưng |
| Elastic Net | Cả hai | Ở giữa | Nhiều đặc trưng tương quan và muốn chọn |

Phải **chuẩn hóa trước**, vì phạt phụ thuộc đơn vị đo. λ chọn bằng cross-validation.

**Hồi quy phi tuyến:** thêm đặc trưng bậc cao, cây hồi quy (mỗi lá trả về **trung bình**), k-NN (trung bình k láng giềng), random forest, boosting. Cây, random forest và k-NN **không ngoại suy**: chúng không đoán được giá trị vượt quá khoảng y đã thấy.

## 18.9. Đọc phần dư

| Thấy gì ở biểu đồ phần dư | Nghĩa | Cách xử lý |
|---|---|---|
| Rải đều quanh 0 | Ổn | |
| Đường cong | Thiếu quan hệ phi tuyến | Thêm đặc trưng, đổi mô hình |
| Hình phễu | Sai số tăng theo giá trị | Lấy log của y, hoặc đặt trọng số |
| Vài điểm rất xa | Ngoại lai hoặc lỗi nhập | Kiểm tra từng điểm |
| Có nhịp theo thời gian | Phần dư tự tương quan | Dùng mô hình chuỗi thời gian |

**Lưu ý về độ đo:** R² có thể **âm** trên test, tức là tệ hơn đoán trung bình. MAPE hỏng khi y gần 0.

---

**PHẦN C. CHỌN VÀ SO SÁNH**

## 18.10. Quá khớp và chưa khớp

| | Lỗi train | Lỗi kiểm định | Cách sửa |
|---|---|---|---|
| Chưa khớp (bias cao) | Cao | Cao | Mô hình mạnh hơn, thêm đặc trưng |
| Vừa | Thấp | Gần bằng train | |
| Quá khớp (variance cao) | Rất thấp | Cao | Thêm dữ liệu, đơn giản hóa, phạt |

## 18.11. Chọn mô hình nào?

| Tình huống | Thử trước |
|---|---|
| Cần giải thích được | Hồi quy tuyến tính, logistic, cây nông |
| Dữ liệu bảng, cần chính xác | Random forest, boosting; luôn kèm mốc tuyến tính |
| Văn bản, nhiều chiều, ít mẫu | Naive Bayes, logistic hoặc SVM tuyến tính |
| Ít mẫu, ranh giới cong | SVM kernel, k-NN |
| Ảnh, âm thanh, văn bản lớn | Mạng nơ-ron, mô hình huấn luyện sẵn |

## 18.12. Thí nghiệm

Hai bộ có sẵn trong scikit-learn: **ung thư vú** (569 ca, 30 đặc trưng, 37% ác tính) và **tiểu đường** (442 người, 10 đặc trưng, đoán mức tiến triển bệnh). Cross-validation 5 phần, lặp 3 lần. Mô hình để gần mặc định, chưa chỉnh kỹ.

![Bốn biểu đồ: A là ba ranh giới phân lớp thẳng, vụn và cong mượt trên dữ liệu mô phỏng; B là precision tăng và recall giảm khi nâng ngưỡng; C là lỗi train của cây hồi quy giảm mãi còn lỗi kiểm định thấp nhất ở độ sâu 2 rồi tăng; D là phần dư của hồi quy tuyến tính](figures/18-classification-regression.png)

**Phân lớp** ("dương" = ác tính):

| Mô hình | Accuracy | Recall | F1 |
|---|---|---|---|
| Đoán lớp đông nhất | 0,627 | 0 | 0 |
| Cây quyết định | 0,927 | 0,907 | 0,903 |
| k-NN, **chưa** chuẩn hóa | 0,933 | 0,888 | 0,908 |
| Naive Bayes | 0,937 | 0,887 | 0,912 |
| Random forest | 0,963 | 0,940 | 0,950 |
| k-NN, **đã** chuẩn hóa | 0,967 | 0,928 | 0,953 |
| SVM (RBF) | 0,974 | 0,953 | 0,964 |
| **Hồi quy logistic** | **0,975** | **0,956** | **0,967** |

Độ lệch chuẩn của F1 giữa các lần chia khoảng 0,02–0,03, nên nhóm dẫn đầu **chưa phân biệt được** với nhau.

**Hồi quy:**

| Mô hình | R² train | R² kiểm định | MAE |
|---|---|---|---|
| Đoán trung bình | 0 | −0,01 | 65,8 |
| Cây không giới hạn | **1,00** | **−0,17** | 65,5 |
| Cây sâu 3 | 0,52 | 0,31 | 50,6 |
| Bậc 2, không phạt | 0,61 | 0,39 | 47,1 |
| Random forest | 0,92 | 0,44 | 46,7 |
| k-NN (k = 15) | 0,51 | 0,44 | 46,0 |
| Bậc 2, Ridge | 0,57 | 0,48 | 44,9 |
| **Tuyến tính** | 0,52 | **0,49** | **44,4** |

1. **Mô hình đơn giản thắng hoặc ngang** trên cả hai bộ nhỏ này. Luôn chạy mốc tuyến tính trước.
2. **R² train không nói lên gì.** Cây không giới hạn khớp train hoàn hảo nhưng tệ hơn đoán trung bình. Hình C: lỗi kiểm định thấp nhất ở độ sâu 2.
3. **Chuẩn hóa giúp k-NN:** F1 từ 0,908 lên 0,953, không đổi thuật toán.
4. **Phạt cứu mô hình phức tạp:** đặc trưng bậc 2 từ 0,39 lên 0,48 nhờ Ridge. Với mô hình tuyến tính gốc thì Ridge và Lasso không giúp thêm (đều 0,49), vì chỉ có 10 đặc trưng.
5. **Phần dư (hình D)** có dạng hơi phễu: độ lệch chuẩn khoảng 41 ở nhóm dự đoán thấp, khoảng 60 ở hai nhóm còn lại.

**Đổi ngưỡng của hồi quy logistic** (212 ca ác tính):

| Ngưỡng | Precision | Recall | Bỏ sót | Báo nhầm |
|---|---|---|---|---|
| 0,1 | 0,845 | 0,976 | 5 | 38 |
| 0,5 | 0,986 | 0,962 | 8 | 3 |
| 0,9 | 0,995 | 0,873 | 27 | 1 |

Nếu bỏ sót đắt gấp 9 lần, công thức ở 18.6 cho ngưỡng 0,1 với chi phí 5 × 9 + 38 = 83. Ngưỡng 0,5 lại chỉ tốn 8 × 9 + 3 = 75. Công thức đúng khi xác suất được hiệu chỉnh tốt và mẫu đủ lớn; thực tế nên **kiểm tra chi phí trên validation**.

**Giới hạn:** hai bộ nhỏ, sạch, kinh điển. Không kết luận được mô hình nào tốt hơn nói chung. Đây không phải công cụ chẩn đoán.

Chạy lại: [`code/classification_regression.py`](code/classification_regression.py). Script cũng in lại các ví dụ tính tay.

## 18.13. Lỗi hay gặp

- Chuẩn hóa, chọn đặc trưng hoặc SMOTE trên toàn bộ dữ liệu trước khi chia: rò rỉ dữ liệu.
- Báo accuracy khi lớp lệch.
- Giữ ngưỡng 0,5 mà không hỏi chi phí của từng loại sai.
- Coi hệ số hồi quy là tác động nhân quả.
- So độ lớn hệ số khi đặc trưng chưa cùng thang đo.
- Dùng hồi quy tuyến tính để đoán ngoài khoảng x đã thấy.
- Chỉ báo R², không báo MAE theo đơn vị thật.

## 18.14. Ba ứng dụng gợi ý cho đồ án

| Ứng dụng | Loại | Điểm đáng trình bày |
|---|---|---|
| Dự đoán khách rời bỏ | Phân lớp | Chọn ngưỡng theo ngân sách chăm sóc |
| Dự đoán giá trị đơn hàng | Hồi quy | Phần dư hình phễu, log của y |
| Phát hiện giao dịch gian lận | Phân lớp, lớp hiếm | PR-AUC, trọng số lớp |

## 18.15. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), chọn theo **tiêu đề**, cần đọc bài trước khi trích dẫn.

| Paper | Năm | Track |
|---|---|---|
| [Retrieval-Based Gradient Boosting Decision Trees for Disease Risk Assessment](https://doi.org/10.1145/3534678.3539052) | 2022 | Ứng dụng |
| [Tree based Progressive Regression Model for Watch-Time Prediction in Short-video Recommendation](https://doi.org/10.1145/3580305.3599919) | 2023 | Ứng dụng |
| [Can a Deep Learning Model be a Sure Bet for Tabular Prediction?](https://doi.org/10.1145/3637528.3671893) | 2024 | Nghiên cứu |
| [Bivariate Decision Trees: Smaller, Interpretable, More Accurate](https://doi.org/10.1145/3637528.3671903) | 2024 | Nghiên cứu |
| [Team up GBDTs and DNNs: Advancing Efficient and Effective Tabular Prediction with Tree-hybrid MLPs](https://doi.org/10.1145/3637528.3671964) | 2024 | Nghiên cứu |
| [Simplicial SMOTE: Oversampling Solution to the Imbalanced Learning Problem](https://doi.org/10.1145/3690624.3709268) | 2025 | Nghiên cứu |
| [DistPred: A Distribution-Free Probabilistic Inference Method for Regression and Forecasting](https://doi.org/10.1145/3690624.3709286) | 2025 | Nghiên cứu |
| [MultiTab: A Comprehensive Benchmark Suite for Multi-Dimensional Evaluation in Tabular Domains](https://doi.org/10.1145/3770855.3817455) | 2026 | Nghiên cứu |

## 18.16. Tự kiểm tra

1. Dự đoán số sao 1–5 của đánh giá là phân lớp hay hồi quy?
2. Trong ví dụ 18.7, đoán y khi x = 6. Có nên tin không?
3. Mô hình có R² train 0,95 và R² kiểm định 0,40. Vấn đề gì, sửa thế nào?
4. Bỏ sót đắt gấp 4 lần báo nhầm. Ngưỡng theo công thức là bao nhiêu?

<details>
<summary>Đáp án</summary>

1. Hợp nhất là hồi quy thứ bậc. Phân lớp thì mất thứ tự; hồi quy thường thì coi khoảng cách giữa các sao là đều nhau.
2. ŷ = 2,2 + 0,6 × 6 = 5,8. Đây là ngoại suy ra ngoài khoảng 1–5 nên cần thận trọng.
3. Quá khớp. Đơn giản hóa mô hình, thêm phạt hoặc thêm dữ liệu.
4. 1/(1 + 4) = 0,2.

</details>

## Liên kết trong repo

- Tổng quan các bài toán: [note 5](05-cac-bai-toan-khai-thac.md); khung chức năng: [note 17](17-data-mining-functionalities.md)
- Chia dữ liệu và kiểm định thống kê: [note 15](15-mining-methodology.md), mục 15.7
- Giải thích mô hình: [note 12](12-model-agnostic.md), [note 11](11-gia-tri-shapley.md)
- Toán (repo `math-for-ml`): [bình phương tối thiểu](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-1-dai-so-tuyen-tinh/ngay-05-hinh-chieu-binh-phuong-toi-thieu.md), [hồi quy góc nhìn thống kê](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-4-thong-ke-toi-uu/ngay-26-hoi-quy-goc-nhin-thong-ke.md), [Lasso](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/phu-luc/lasso-duoi-gradient.md), [kernel và SVM](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/phu-luc/kernel-doi-ngau-svm.md)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B12.
