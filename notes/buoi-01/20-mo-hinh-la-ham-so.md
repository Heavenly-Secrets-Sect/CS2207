# 20. Mô hình AI dưới góc nhìn hàm số

> Kiến thức nền, chưa đối chiếu với slide của lớp. Note này nối các thuật toán ở [note 18](18-classification-regression.md) bằng một ý chung: **mô hình là một hàm số**. Phần toán chi tiết ở repo `math-for-ml` (liên kết cuối note).

## 20.1. Ý chính

Mọi mô hình dự đoán đều có dạng:

```math
\hat{y} = f_\theta(x)
```

| Ký hiệu | Là gì | Ví dụ: đoán giá nhà |
|---|---|---|
| x | Đầu vào, một véc-tơ số | (diện tích, số phòng) |
| θ (theta) | **Tham số**, học từ dữ liệu | Giá mỗi m², giá mỗi phòng, giá nền |
| f | **Dạng hàm**, do người chọn | Tổng có trọng số |
| ŷ | Đầu ra | Giá dự đoán |

Từ đó có ba câu gói gọn cả lĩnh vực:

1. **Chọn mô hình** = chọn một **họ hàm**.
2. **Huấn luyện** = tìm trong họ đó hàm **khớp dữ liệu nhất**.
3. **Dự đoán** = **thay số** vào hàm đã tìm được.

Ta giả định có một quy luật thật f\* (kèm nhiễu) sinh ra dữ liệu, nhưng không bao giờ thấy nó. Mô hình chỉ là hàm **xấp xỉ**.

## 20.2. Đầu vào và đầu ra: miền xác định và tập giá trị

| Bài toán | Hàm đi từ → đến | Đầu ra |
|---|---|---|
| Hồi quy | ℝᵈ → ℝ | Một số |
| Phân lớp hai lớp | ℝᵈ → [0, 1] | Xác suất |
| Phân lớp K lớp | ℝᵈ → K số không âm có tổng bằng 1 | Phân phối xác suất |
| Phân cụm (k-means) | ℝᵈ → {1, …, K} | Số thứ tự cụm |
| Embedding | Văn bản, ảnh → ℝᵐ | Một véc-tơ |
| Mô hình ngôn ngữ | Chuỗi token → phân phối trên từ vựng | Xác suất của token kế tiếp |

- **Dữ liệu phải thành số trước.** Ảnh 28 × 28 là véc-tơ 784 chiều; chữ được đổi thành token rồi thành véc-tơ.
- **"Sinh" văn bản vẫn là hàm.** Hàm trả về một phân phối; tính ngẫu nhiên đến từ bước **lấy mẫu** sau đó.
- Luật kết hợp và itemset **không** phải hàm dự đoán theo nghĩa này: chúng mô tả dữ liệu.

## 20.3. Mỗi thuật toán là một họ hàm

| Mô hình | Công thức hoặc hình dạng | Tham số |
|---|---|---|
| Hồi quy tuyến tính | w·x + b: đường thẳng, mặt phẳng | w, b |
| Hồi quy logistic | σ(w·x + b): chữ S | w, b |
| Cây quyết định | **Bậc thang**: hằng số trên từng hộp | Điểm cắt, giá trị ở lá |
| k-NN | Bậc thang, ranh giới theo láng giềng | Không có; giữ cả tập train |
| Random forest, boosting | Trung bình hoặc tổng nhiều hàm bậc thang | Của mọi cây |
| SVM kernel | Tổng có trọng số các hàm "đồi" quanh mẫu | Trọng số, b |
| Mạng ReLU | **Hợp** của nhiều hàm, kết quả gấp khúc từng đoạn | Mọi trọng số |

**Siêu tham số** (độ sâu cây, k, số lớp) chọn **họ hàm nào**. **Tham số** chọn **hàm nào trong họ**.

![Bốn hình: A là năm họ hàm khớp cùng dữ liệu hình sin và tách nhau rất xa ngoài vùng dữ liệu; B là hai hàm ReLU cộng lại thành hình tam giác giải bài toán XOR; C là mặt 3D của mạng XOR; D là mặt mất mát 3D hình lòng chảo với đường hạ gradient tới điểm thấp nhất](figures/20-mo-hinh-la-ham-so.png)

**Hình A** dùng 40 điểm mô phỏng quanh hàm sin, x từ −3 đến 3. Sai số RMSE so với hàm thật:

| Họ hàm | Trong vùng dữ liệu | Ngoài vùng (3 đến 4,5) |
|---|---|---|
| Tuyến tính | 0,70 | 0,54 |
| k-NN (k = 3) | 0,13 | 0,68 |
| Cây (sâu 4) | 0,19 | 0,65 |
| Mạng ReLU 30–30 | 0,06 | 1,89 |
| Đa thức bậc 7 | **0,05** | **13,39** |

- Trong vùng dữ liệu, các hàm linh hoạt gần như trùng nhau. **Ra ngoài thì mỗi họ đi một hướng**: cây và k-NN đi ngang, mạng ReLU kéo thẳng, đa thức lao đi.
- Cách hàm hành xử ở nơi không có dữ liệu do **họ hàm** quyết định. Đó gọi là **thiên kiến quy nạp** (inductive bias).
- Đường thẳng có sai số ngoài vùng thấp nhất chỉ do may mắn ở đoạn này: nó sai nhiều ngay cả trong vùng.

## 20.4. Mạng nơ-ron là hàm hợp

Mỗi lớp là một hàm: nhân ma trận, cộng véc-tơ, rồi qua hàm phi tuyến. Cả mạng là **hợp** của các lớp:

```math
f(x) = f_L(\cdots f_2(f_1(x))), \qquad f_l(h) = \sigma(W_l h + b_l)
```

**Vì sao cần phi tuyến?** Hợp của các hàm tuyến tính vẫn là tuyến tính: 3(2x + 1) + 4 = 6x + 7. Không có phi tuyến thì 100 lớp cũng chỉ bằng 1 lớp.

**Ví dụ XOR tính tay.** Cần f = 1 khi đúng một trong hai đầu vào bằng 1. Không đường thẳng nào tách được. Mạng hai nơ-ron ẩn, với ReLU(z) = max(z, 0):

```math
f(x_1, x_2) = \text{ReLU}(x_1 + x_2) - 2\,\text{ReLU}(x_1 + x_2 - 1)
```

| x₁, x₂ | Nơ-ron 1 | Nơ-ron 2 | f |
|---|---|---|---|
| 0, 0 | 0 | 0 | **0** |
| 0, 1 hoặc 1, 0 | 1 | 0 | **1** |
| 1, 1 | 2 | 1 | 2 − 2 = **0** |

Hình B: cộng hai đường gấp khúc được một hình tam giác. Hình C: cùng hàm đó vẽ thành mặt 3D.

**Định lý xấp xỉ phổ quát** (Cybenko, 1989; Hornik và cộng sự, 1989): mạng một lớp ẩn đủ rộng xấp xỉ được mọi hàm **liên tục** trên một miền **đóng và bị chặn**, chính xác tùy ý. Định lý **không** nói:

- cần bao nhiêu nơ-ron,
- thuật toán huấn luyện có tìm ra được không,
- hàm tìm được có đúng trên dữ liệu mới không.

**Đếm tham số:** mạng 784 → 128 → 10 có (784 + 1) × 128 + (128 + 1) × 10 = **101.770** tham số. Mô hình ngôn ngữ lớn cũng là một hàm như vậy, chỉ khác là có hàng tỷ tham số.

**Softmax** biến điểm số thành phân phối. Điểm (2; 1; 0):

```math
p_k = \frac{e^{z_k / T}}{\sum_j e^{z_j / T}}
```

| Nhiệt độ T | Xác suất |
|---|---|
| 0,5 | 0,87; 0,12; 0,02 |
| 1 | 0,67; 0,24; 0,09 |
| 2 | 0,51; 0,31; 0,19 |

T thấp thì dồn vào lựa chọn cao nhất, T cao thì trải đều. Đây là tham số "temperature" của các mô hình ngôn ngữ.

## 20.5. Học là tìm cực tiểu của một hàm khác

Hàm **mất mát** đo mô hình sai bao nhiêu:

```math
L(\theta) = \frac{1}{n} \sum_{i=1}^{n} \ell\big(f_\theta(x_i),\, y_i\big), \qquad \hat{\theta} = \arg\min_\theta L(\theta)
```

**Đổi vai:** trong f, biến là x và θ cố định. Trong L, biến là **θ** và dữ liệu cố định.

**Tính tay.** Mô hình ŷ = wx, dữ liệu (1, 2) và (2, 4).

- L(w) = [(w − 2)² + (2w − 4)²]/2 = **2,5(w − 2)²**: một parabol, đáy tại w = 2.
- Đạo hàm L′(w) = 5(w − 2).
- **Hạ gradient:** w mới = w − η × L′(w), đi ngược chiều dốc. η là tốc độ học.

| η | w qua các bước, bắt đầu từ 0 | Kết quả |
|---|---|---|
| 0,1 | 0 → 1 → 1,5 → 1,75 → 1,875 | Hội tụ về 2 |
| 0,4 | 0 → 4 → 0 → 4 → 0 | Nhảy qua lại mãi |
| 0,5 | 0 → 5 → −2,5 → 8,75 → −8,125 | Phân kỳ |

**Hình D:** hồi quy ở note 18 (mục 18.7) có hai tham số nên L là một **mặt lòng chảo**. Hạ gradient đi tới b = 0,6 và a = 2,2, đúng bằng kết quả tính theo công thức.

| Mô hình | Mất mát theo θ | Cách tìm |
|---|---|---|
| Tuyến tính với bình phương sai số | Lồi | Công thức, hoặc hạ gradient |
| Logistic | Lồi | Hạ gradient, Newton |
| Mạng nơ-ron | **Không lồi** | SGD, Adam; không đảm bảo tối ưu toàn cục |
| Cây quyết định | Không có đạo hàm theo điểm cắt | Tham lam từng bước |
| k-means | Không lồi | Lặp gán và cập nhật tâm |

Với mạng sâu, đạo hàm được tính bằng **lan truyền ngược**, tức quy tắc đạo hàm hàm hợp áp dụng từ lớp cuối về lớp đầu.

## 20.6. Tính chất của hàm và ý nghĩa thực tế

| Tính chất | Nghĩa | Vì sao quan tâm |
|---|---|---|
| Liên tục | Đầu vào đổi ít thì đầu ra không nhảy | Cây **không** liên tục: thu nhập hơn 1 đồng có thể đổi kết quả vay |
| Khả vi | Có đạo hàm (gần như mọi nơi) | Huấn luyện bằng gradient; giải thích bằng gradient |
| Lipschitz | Đầu ra đổi không quá K lần đầu vào | Chống tấn công đối kháng; giả định của [LAVA](13-lava.md) |
| Đơn điệu | Đầu vào tăng thì đầu ra không giảm | Ràng buộc hợp lý: nợ xấu nhiều hơn thì rủi ro không được giảm |
| Lồi (của **L** theo θ) | Mọi cực tiểu địa phương là toàn cục | Huấn luyện ổn định |
| Bất biến | Đổi đầu vào theo cách nào đó, đầu ra giữ nguyên | Ảnh mèo dịch sang trái vẫn là mèo; đổi thứ tự đỉnh đồ thị ([note 16](16-graph-mining.md)) |

## 20.7. Các khái niệm quen thuộc, nói bằng hàm số

| Khái niệm | Nói bằng hàm |
|---|---|
| Quá khớp | Họ hàm quá rộng, chọn trúng hàm đi qua cả nhiễu |
| Chưa khớp | Trong họ không có hàm nào gần f\* |
| Điều chuẩn | Phạt hàm phức tạp: L(θ) + λ × độ lớn của θ |
| Feature engineering | Thay f(x) bằng f(φ(x)), với φ tự thiết kế |
| Deep learning | Học luôn cả φ |
| Transfer learning | Giữ φ đã học, chỉ học lớp cuối |
| Ensemble | Trung bình hoặc tổng của nhiều hàm |
| Giải thích mô hình | Khảo sát hàm: PDP cho x thay đổi, đo f ([note 12](12-model-agnostic.md)) |
| Phân lớp, hồi quy theo xác suất | f(x) xấp xỉ P(y \| x) hoặc E[y \| x] ([note 19](19-xac-suat-dieu-kien.md)) |
| Model-centric, data-centric | Đổi f, hay đổi các cặp (x, y)? ([note 8](08-model-centric-ai.md), [note 9](09-data-centric-ai.md)) |

## 20.8. Góc nhìn này bỏ sót gì?

- **Hàm chỉ biết cái có trong x.** Thiếu thông tin quan trọng thì f tốt đến đâu cũng không bù được.
- **Khớp tốt không có nghĩa là hiểu nguyên nhân.** f(x) mô tả quan hệ trong dữ liệu, không cho biết điều gì xảy ra khi ta can thiệp.
- **Hàm cố định, thế giới thì đổi.** f\* có thể thay đổi theo thời gian (concept drift, [note 17](17-data-mining-functionalities.md)).
- **L nhỏ chưa chắc là hữu ích.** Hàm mất mát chỉ thay mặt cho mục tiêu thật.
- Hệ thống AI thực tế thường gồm nhiều hàm cộng với luật, dữ liệu tra cứu và con người.

## 20.9. Lỗi hay gặp

- Nhầm tham số (học được) với siêu tham số (chọn trước).
- Nhầm đạo hàm theo θ (để học) với đạo hàm theo x (để giải thích hoặc tấn công).
- Tin dự đoán ngoài vùng dữ liệu.
- Nghĩ rằng định lý xấp xỉ phổ quát đảm bảo mạng sẽ học tốt.
- Coi nhiều tham số hơn đương nhiên là tốt hơn, hoặc đương nhiên quá khớp. Cả hai đều tùy dữ liệu và cách huấn luyện.

## 20.10. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), chọn theo **tiêu đề**, cần đọc bài trước khi trích dẫn.

| Paper | Năm | Track |
|---|---|---|
| [Symbolic Regression: A Pathway to Interpretability Towards Automated Scientific Discovery](https://doi.org/10.1145/3637528.3671464) | 2024 | Tổng quan |
| [On the Hyperparameter Loss Landscapes of Machine Learning Models: An Exploratory Study](https://doi.org/10.1145/3690624.3709229) | 2025 | Nghiên cứu |
| [Harnessing Scale and Physics: A Multi-Graph Neural Operator Framework for PDEs on Arbitrary Geometries](https://doi.org/10.1145/3690624.3709173) | 2025 | Nghiên cứu |
| [Differential-Integral Neural Operator for Long-Term Turbulence Forecasting](https://doi.org/10.1145/3770855.3818015) | 2026 | Nghiên cứu |
| [Efficient Piecewise-Linear Embeddings for Deep Tabular Regression by Guided Breakpoint Allocation](https://doi.org/10.1145/3770855.3818128) | 2026 | Nghiên cứu |

**Symbolic regression** tìm hẳn một **công thức** đọc được. **Neural operator** học ánh xạ từ **hàm sang hàm**, ví dụ từ điều kiện ban đầu tới nghiệm của phương trình vật lý.

## 20.11. Tự kiểm tra

1. Trong ŷ = 3x + 5, đâu là đầu vào, tham số, họ hàm?
2. Tính hợp của f₁(x) = 2x − 1 và f₂(h) = −h + 3, tức f₂(f₁(x)). Hàm này thuộc loại gì?
3. Với L(w) = 2,5(w − 2)², đi một bước từ w = 4 với η = 0,2. w mới là bao nhiêu?
4. Mạng 10 → 5 → 1 có bao nhiêu tham số (tính cả bias)?
5. Cây quyết định học giá nhà từ 1 đến 5 tỷ. Căn nhà rất lớn, giá thật 12 tỷ, thì cây đoán tối đa bao nhiêu?

<details>
<summary>Đáp án</summary>

1. Đầu vào x; tham số 3 và 5; họ hàm: các đường thẳng wx + b.
2. −(2x − 1) + 3 = −2x + 4, vẫn là tuyến tính.
3. L′(4) = 10. w = 4 − 0,2 × 10 = 2, tới đáy ngay trong một bước.
4. (10 + 1) × 5 + (5 + 1) × 1 = 61.
5. Không quá 5 tỷ, vì mỗi lá trả về trung bình của các giá trị đã thấy.

</details>

## Liên kết trong repo

- Từng thuật toán, có thí nghiệm: [note 18](18-classification-regression.md)
- Hình và ví dụ tính tay: [`code/mo_hinh_la_ham_so.py`](code/mo_hinh_la_ham_so.py)
- Toán (repo `math-for-ml`): [hàm số, đạo hàm](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-2-giai-tich/ngay-08-ham-so-gioi-han-dao-ham.md), [gradient](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-2-giai-tich/ngay-11-dao-ham-rieng-gradient.md), [lan truyền ngược](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-2-giai-tich/ngay-14-lan-truyen-nguoc.md), [hạ gradient](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-4-thong-ke-toi-uu/ngay-27-toi-uu-loi-gradient-descent.md)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B14.
