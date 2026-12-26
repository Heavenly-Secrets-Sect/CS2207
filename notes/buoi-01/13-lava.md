# 13. LAVA: định giá dữ liệu không cần chọn mô hình

> Kiến thức nền, chưa đối chiếu với slide của lớp. Đây là phần đào sâu của [data valuation](10-data-valuation.md), theo bài *LAVA: Data Valuation without Pre-Specified Learning Algorithms* (Just và cộng sự, ICLR 2023).

## 13.1. Ý chính

- Data Shapley hỏi: "mẫu này giúp **mô hình** tốt lên bao nhiêu?". Đổi mô hình thì giá trị đổi.
- LAVA hỏi: "mẫu này kéo tập train **lại gần hay ra xa tập validation**?". Không huấn luyện mô hình dự đoán nào.
- Khoảng cách được đo bằng **optimal transport** (vận chuyển tối ưu), tính trên cả đặc trưng lẫn nhãn.
- Giá trị từng mẫu lấy thẳng từ **nghiệm đối ngẫu** của bài toán vận chuyển, gần như không tốn thêm chi phí.

**Dùng khi nào?** Khi cần biết dữ liệu đáng giá bao nhiêu *trước khi* chốt mô hình: chọn nguồn để mua, xếp ưu tiên thu thập, lọc dữ liệu xấu.

## 13.2. Optimal transport trong một phút

Coi mỗi mẫu train là một đống cát nặng 1/N, mỗi mẫu validation là một cái hố chứa 1/M. Chở cát từ i đến j tốn C(i, j) cho mỗi đơn vị khối lượng. Tìm kế hoạch chở π **rẻ nhất** sao cho hết cát và đầy hố:

```math
OT(\mu_t, \mu_v) = \min_{\pi \ge 0} \sum_{i,j} \pi_{ij}\, C(i,j), \qquad \sum_j \pi_{ij} = \frac{1}{N}, \quad \sum_i \pi_{ij} = \frac{1}{M}
```

Hai tập càng giống nhau thì tổng chi phí càng nhỏ. Khi C là một khoảng cách, tổng này gọi là **khoảng cách Wasserstein**.

## 13.3. Ba bước của LAVA

**Bước 1. Chi phí giữa hai mẫu có nhãn.** Khoảng cách giữa hai đặc trưng thì dễ, còn giữa nhãn "mèo" và nhãn "chó" là bao nhiêu? LAVA lấy ý tưởng của Alvarez-Melis và Fusi (2020): so **đám mây đặc trưng** của hai nhãn, cũng bằng Wasserstein.

```math
C\big((x_t, y_t), (x_v, y_v)\big) = d(x_t, x_v) + c \cdot W_d\big(\mu_t(\cdot \mid y_t),\ \mu_v(\cdot \mid y_v)\big)
```

Hệ số c cân bằng phần đặc trưng và phần nhãn.

**Bước 2. Khoảng cách giữa hai tập.** Giải OT với chi phí C. Bài báo chứng minh (Định lý 1), dưới các giả định Lipschitz:

```math
\text{lỗi trên validation} \ \le\ \text{lỗi trên train} + k\epsilon \cdot W_C(\mu_t, \mu_v) + O(kM)
```

Ở đây k và ε là hằng số Lipschitz của hàm mất mát và của mô hình, M là chặn trên của đầu ra (không phải số mẫu validation). Khoảng cách nhỏ thì chặn trên nhỏ. Đây là **chặn trên**, không phải dự đoán độ chính xác.

**Bước 3. Giá trị từng mẫu.** Bài toán OT có dạng đối ngẫu:

```math
OT(\mu_t, \mu_v) = \max_{f,g} \ \sum_i \frac{f_i}{N} + \sum_j \frac{g_j}{M}, \qquad f_i + g_j \le C(i,j)
```

fᵢ cho biết khoảng cách đổi thế nào khi tăng khối lượng của mẫu i. Vì tổng khối lượng phải luôn bằng 1, tăng mẫu i thì phải giảm đều các mẫu khác. Từ đó có **gradient hiệu chỉnh**:

```math
G_i = f_i - \frac{1}{N-1} \sum_{j \ne i} f_j, \qquad \text{giá trị}_i = -G_i
```

| Gᵢ | Nghĩa | Giá trị |
|---|---|---|
| Dương, lớn | Thêm trọng lượng cho mẫu này làm hai tập **xa** nhau | Thấp, nên xem lại |
| Âm, lớn | Làm hai tập **gần** nhau | Cao, nên giữ |

Cộng một hằng số vào mọi fᵢ (và trừ khỏi mọi gⱼ) vẫn là nghiệm đối ngẫu. Phép trừ trung bình khử hằng số này.

## 13.4. Ví dụ tính tay

Một đặc trưng, c = 1. Mẫu 2 nằm sát lớp A nhưng bị **gán nhầm nhãn B**.

- Train: ① x = 0, nhãn A; ② x = 1, nhãn B (sai); ③ x = 10, nhãn B. Mỗi mẫu nặng 1/3.
- Validation: a: x = 0, nhãn A; b: x = 10, nhãn B. Mỗi mẫu nặng 1/2.

**Khoảng cách nhãn** (train → validation): A→A = 0; A→B = 10; B→A = (1 + 10)/2 = 5,5; B→B = (9 + 0)/2 = 4,5.

**Chi phí C** = khoảng cách đặc trưng + khoảng cách nhãn:

| | đến a | đến b |
|---|---|---|
| ① | 0 + 0 = **0** | 10 + 10 = 20 |
| ② | 1 + 5,5 = **6,5** | 9 + 4,5 = **13,5** |
| ③ | 10 + 5,5 = 15,5 | 0 + 4,5 = **4,5** |

**Kế hoạch tối ưu:** ① chở hết 1/3 đến a, ③ chở hết 1/3 đến b, ② chia đôi 1/6 và 1/6.

OT = 0 + 6,5/6 + 13,5/6 + 4,5/3 = **4,833**.

**Đối ngẫu:** chọn g_a = 0. Ở mọi tuyến có hàng thì f + g = C, nên f₁ = 0, f₂ = 6,5, g_b = 13,5 − 6,5 = 7, f₃ = 4,5 − 7 = −2,5. Kiểm tra: (0 + 6,5 − 2,5)/3 + (0 + 7)/2 = 4,833, khớp.

**Gradient hiệu chỉnh:**

| Mẫu | Tính | Gᵢ | Giá trị |
|---|---|---|---|
| ① | 0 − (6,5 − 2,5)/2 | −2 | 2 |
| ② | 6,5 − (0 − 2,5)/2 | **7,75** | **−7,75** |
| ③ | −2,5 − (0 + 6,5)/2 | −5,75 | 5,75 |

Mẫu sai nhãn có giá trị thấp nhất.

**Dự đoán khi bỏ mẫu ②:** 4,833 − 7,75/3 = **2,25**. Tính lại thật thì được **0**. Lý do lệch: gradient giữ nguyên bảng khoảng cách nhãn, còn khi bỏ ② thì đám mây của nhãn B cũng đổi. Dấu và thứ hạng vẫn đúng, nhưng đừng coi con số là chính xác.

## 13.5. Tính nhanh bằng Sinkhorn

Giải OT chính xác tốn khoảng bậc ba theo số mẫu. Bài báo thêm một lượng phạt entropy ε để dùng thuật toán **Sinkhorn**, nhanh hơn và chạy tốt trên GPU. Định lý 2 cho cách suy ra chênh lệch giá trị đúng giữa hai mẫu từ nghiệm có phạt, sai khác một lượng tỷ lệ với ε. (ε ở đây khác ε Lipschitz ở mục 13.3; bài báo dùng hai ký hiệu gần giống nhau.)

## 13.6. So với các cách định giá khác

| | Data Shapley | KNN-Shapley | LAVA |
|---|---|---|---|
| Đo cái gì | Đóng góp vào độ chính xác | Đóng góp vào độ chính xác của k-NN | Đóng góp vào khoảng cách train – validation |
| Cần chọn mô hình? | Có | Ngầm chọn k-NN | Không, nhưng cần chọn **đặc trưng** |
| Huấn luyện lại | Rất nhiều lần | Không | Không |
| Cần tập validation sạch | Có | Có | Có |
| Chia lợi ích công bằng | Có 4 tính chất Shapley | Có, theo k-NN | **Không có** các tính chất đó |
| Tham số | Số hoán vị | K | c, ε, cách tạo đặc trưng |

## 13.7. Thí nghiệm

Cùng dữ liệu và cách chia như [note 10](10-data-valuation.md): 1.797 ảnh chữ số 8×8, trung bình 5 lần chia. Hai kiểu hỏng, mỗi kiểu 20% tập train: **nhãn sai**, hoặc **ảnh bị cộng nhiễu mạnh** (nhãn vẫn đúng). Đây là bản mình viết lại theo công thức, dùng OT chính xác trên pixel và c = 1, không phải mã của tác giả.

![Bốn biểu đồ: A là kế hoạch vận chuyển 2D, hai mẫu gán nhãn sai được nối bằng đường đỏ; B là độ chính xác giảm khi khoảng cách tăng; C là LAVA tìm nhãn sai kém KNN-Shapley; D là LAVA tìm ảnh nhiễu tốt hơn KNN-Shapley](figures/13-lava.png)

Hình A: đường nối là tuyến chở, càng dày thì chở càng nhiều. Hai mẫu gán nhãn sai (vòng đỏ) có Gᵢ lớn nhất.

| | LAVA | KNN-Shapley | Ngẫu nhiên |
|---|---|---|---|
| **Nhãn sai** tìm được khi xem 20% | 79% | **96%** | 19% |
| Nhãn sai tìm được khi xem 30% | 94% | **100%** | 30% |
| Độ chính xác sau khi bỏ 20% (ban đầu 88,6) | 91,3 | **95,4** | 86,3 |
| **Ảnh nhiễu** tìm được khi xem 20% | **99%** | 89% | 20% |
| Độ chính xác sau khi bỏ 20% (ban đầu 96,1) | 96,1 | 95,9 | 96,1 |
| Độ chính xác sau khi bỏ 50% (ban đầu 96,1) | 89,4 | 91,9 | **95,4** |

1. **Khoảng cách đi cùng chất lượng.** Tăng nhãn sai từ 0% lên 60%, khoảng cách tăng từ 2,81 lên 3,76. Độ chính xác trên validation giảm theo ở cả hai mô hình (96 → 66 và 98 → 64).
2. **LAVA không phải lúc nào cũng thắng.** Với nhãn sai, KNN-Shapley tốt hơn rõ. Bài báo kết luận ngược lại, nhưng trên CIFAR-10 với đặc trưng từ mạng sâu; ở đây là bộ nhỏ, dùng pixel.
3. **LAVA mạnh khi đặc trưng bị hỏng.** Ảnh nhiễu nằm xa mọi ảnh validation nên chi phí chở cao. KNN-Shapley khó thấy hơn, nhiều khả năng vì mẫu ở xa hiếm khi là láng giềng gần, nên giá trị gần 0 chứ không âm hẳn.
4. **Tìm được mẫu hỏng chưa chắc làm mô hình tốt hơn.** Với ảnh nhiễu, bỏ đúng 20% không tăng độ chính xác. Bỏ tới 50% thì cả hai cách đều thua bỏ ngẫu nhiên, có thể vì đã bỏ sang ảnh tốt nhưng hiếm (mình chưa kiểm tra riêng).
5. **Trọng số c rất quan trọng.** Tỷ lệ nhãn sai tìm được khi xem 20%:

| c | 0 | 0,5 | 1 | 2 | 5 |
|---|---|---|---|---|---|
| Tìm được | 21% | 58% | **79%** | 74% | 47% |

c = 0 là bỏ qua nhãn, nên chỉ ngang ngẫu nhiên.

6. **Sinkhorn đủ tốt nếu ε nhỏ.** Tương quan thứ hạng với OT chính xác là 0,99 ở ε = 0,1, nhưng chỉ còn 0,60 ở ε = 1.

**Giới hạn:** một bộ dữ liệu nhỏ, lỗi nhân tạo, validation sạch. Ở cỡ này cả LAVA và KNN-Shapley đều dưới một giây, nên thí nghiệm **không** kiểm chứng được nhận định về tốc độ của bài báo.

Chạy lại: [`code/lava.py`](code/lava.py), cần thêm thư viện [POT](https://pythonot.github.io/). Script tự kiểm tra ví dụ mục 13.4 và so gradient với sai phân hữu hạn.

## 13.8. Lỗi hay gặp và giới hạn

- **"Không cần mô hình" không có nghĩa là không cần lựa chọn nào.** Với ảnh, bài báo huấn luyện một mạng trên tập validation để lấy đặc trưng. Đặc trưng kém thì khoảng cách vô nghĩa.
- **Validation phải sạch và đại diện.** LAVA coi validation là đích, nên validation lệch thì mẫu tốt cũng bị chấm thấp.
- **Mất cân bằng lớp lẫn vào giá trị.** Trên bộ 2D, khi mình đổi nhãn hai mẫu từ A sang B, lớp B thành thừa và *mọi* mẫu lớp B, kể cả mẫu đúng, đều có Gᵢ dương. Lúc đó hai mẫu sai không còn đứng đầu.
- **Nhầm dấu.** Gᵢ lớn là xấu. Giá trị là −Gᵢ.
- **Dùng để trả tiền như Shapley.** Giá trị LAVA không cộng lại thành tổng lợi ích, nên không thay được cách chia công bằng.
- Tác giả tự nêu: còn phụ thuộc validation; có thể bị qua mặt bởi dữ liệu đầu độc được làm cho giống dữ liệu sạch; chưa xét mục tiêu ngoài độ chính xác như công bằng; chưa điều chỉnh cho văn bản.

## 13.9. Trong quy trình khám phá tri thức

LAVA dùng được ngay ở bước làm sạch và chọn lọc của [quy trình KDD](../../docs/03-quy-trinh-kham-pha-tri-thuc.md), **trước** bước khai phá, vì không cần có mô hình. Data Shapley thì phải đợi có mô hình và thước đo.

**Gợi ý demo cho đồ án:** ba ứng dụng trên cùng một mã: tìm nhãn sai, tìm mẫu nhiễu, và xếp hạng nhiều nguồn dữ liệu theo khoảng cách tới validation. So với KNN-Shapley như mục 13.7. Bài LAVA thuộc ICLR, **không phải KDD**, nên chỉ dùng làm nền hoặc phương pháp so sánh; paper chính vẫn phải chọn từ KDD 2022–2026.

## 13.10. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), chọn theo **tiêu đề** (optimal transport hoặc định giá, chọn lọc dữ liệu), cần đọc bài trước khi trích dẫn.

| Paper | Năm | Track |
|---|---|---|
| [EcoVal: An Efficient Data Valuation Framework for Machine Learning](https://doi.org/10.1145/3637528.3672068) | 2024 | Nghiên cứu |
| [Reimagining Graph Classification from a Prototype View with Optimal Transport: Algorithm and Theorem](https://doi.org/10.1145/3637528.3671696) | 2024 | Nghiên cứu |
| [Enhancing Unsupervised Graph Few-shot Learning via Set Functions and Optimal Transport](https://doi.org/10.1145/3690624.3709208) | 2025 | Nghiên cứu |
| [GORACS: Group-level Optimal Transport-guided Coreset Selection for LLM-based Recommender Systems](https://doi.org/10.1145/3711896.3736985) | 2025 | Nghiên cứu |
| [ReSOT: Re-balance Semantic ID with Optimal Transport for Generative Recommendation](https://doi.org/10.1145/3770855.3817834) | 2026 | Nghiên cứu |
| [OTPCL: Optimal Transport Driven Pseudo-Labeling with Contrastive Learning for Social Bot Detection](https://doi.org/10.1145/3770855.3818069) | 2026 | Nghiên cứu |

Theo tiêu đề, **GORACS** gần LAVA nhất: dùng optimal transport để chọn tập con dữ liệu.

## 13.11. Tự kiểm tra

1. Ba mẫu train có f = (1, 4, 1). Tính gradient hiệu chỉnh. Mẫu nào nên xem lại trước?
2. Đặt c = 0 thì LAVA còn tìm được nhãn sai không? Vì sao?
3. Có 5 nguồn dữ liệu, cần chia tiền công bằng theo đóng góp vào một mô hình đã chốt. Chọn LAVA hay Shapley?

<details>
<summary>Đáp án</summary>

1. G₁ = 1 − (4 + 1)/2 = −1,5; G₂ = 4 − (1 + 1)/2 = 3; G₃ = −1,5. Xem mẫu 2 trước.
2. Không. Chi phí chỉ còn khoảng cách đặc trưng, mà nhãn sai không làm đặc trưng đổi. Thí nghiệm cho 21%, ngang ngẫu nhiên.
3. Shapley trên từng nguồn. Mô hình đã chốt, chỉ có 32 tập con, và cần tính chất chia công bằng. LAVA hợp hơn khi chưa chốt mô hình.

</details>

## Liên kết trong repo

- Data Shapley, KNN-Shapley: [note 10](10-data-valuation.md); nền tảng Shapley: [note 11](11-gia-tri-shapley.md)
- Tìm nhãn sai không cần validation sạch: [note 9](09-data-centric-ai.md)
- Phương pháp không phụ thuộc mô hình để **giải thích** (khác với định giá dữ liệu): [note 12](12-model-agnostic.md)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B7.
