# 19. Xác suất không điều kiện và có điều kiện

> Kiến thức nền, chưa đối chiếu với slide của lớp. Note này gắn xác suất với Data Mining. Phần toán đầy đủ (tiên đề, chứng minh, bài tập) ở repo `math-for-ml`: [ngày 15](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-3-xac-suat/ngay-15-bien-co-xac-suat.md), [ngày 16](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-3-xac-suat/ngay-16-xac-suat-co-dieu-kien-bayes.md).

## 19.1. Ý chính

- **Không điều kiện**, P(A): khả năng xảy ra A khi **chưa biết gì thêm**. Tính trên toàn bộ dữ liệu.
- **Có điều kiện**, P(A | B): khả năng xảy ra A khi **đã biết B xảy ra**. Chỉ tính trong phần dữ liệu có B.
- Biết B mà xác suất của A thay đổi thì B **mang thông tin** về A. Phần lớn Data Mining là đi tìm những B như vậy.

| | Không điều kiện | Có điều kiện |
|---|---|---|
| Ký hiệu | P(A) | P(A \| B), đọc là "xác suất A khi biết B" |
| Tên khác | Biên (marginal), tiên nghiệm (prior), tỷ lệ nền (base rate) | Hậu nghiệm (posterior) khi B là bằng chứng |
| Mẫu số | Tất cả | Chỉ những trường hợp có B |
| Ví dụ | 18% khách mua hàng | 30% khách **có ưu đãi** mua hàng |

"Tiên nghiệm" và "hậu nghiệm" là vai trò trong định lý Bayes: trước và sau khi thấy bằng chứng.

## 19.2. Ba loại xác suất từ một bảng

1.000 khách (số liệu tự đặt):

| | Mua | Không mua | Tổng |
|---|---|---|---|
| Có ưu đãi | 120 | 280 | 400 |
| Không ưu đãi | 60 | 540 | 600 |
| **Tổng** | **180** | **820** | **1.000** |

| Loại | Câu hỏi | Tính | Kết quả |
|---|---|---|---|
| Biên | Một khách bất kỳ có mua không? | 180/1.000 | P(mua) = **0,18** |
| Đồng thời (joint) | Vừa có ưu đãi vừa mua? | 120/1.000 | P(mua, ưu đãi) = **0,12** |
| Có điều kiện | Khách **có ưu đãi** có mua không? | 120/**400** | P(mua \| ưu đãi) = **0,30** |
| Có điều kiện | Khách **không** ưu đãi có mua không? | 60/**600** | P(mua \| không ưu đãi) = **0,10** |

Tử số của P(mua, ưu đãi) và P(mua | ưu đãi) giống nhau, chỉ khác **mẫu số**. Công thức:

```math
P(A \mid B) = \frac{P(A, B)}{P(B)}, \qquad P(B) > 0
```

Kiểm tra: 0,12/0,40 = 0,30.

## 19.3. Bốn quy tắc cần nhớ

**Quy tắc nhân:** P(A, B) = P(A | B) × P(B).

**Xác suất toàn phần:** xác suất biên là **trung bình có trọng số** của các xác suất có điều kiện.

```math
P(A) = \sum_i P(A \mid B_i)\, P(B_i)
```

Ví dụ: 0,30 × 0,4 + 0,10 × 0,6 = 0,18. Trọng số đổi thì P(A) đổi, dù từng nhóm không đổi. Đây là nguồn gốc của nghịch lý Simpson ([note 15](15-mining-methodology.md), mục 15.3).

**Độc lập:** A và B độc lập khi biết B không làm thay đổi A, tức P(A | B) = P(A), tương đương P(A, B) = P(A) × P(B). Ở đây 0,30 ≠ 0,18 nên mua và ưu đãi **không** độc lập.

**Định lý Bayes:** đảo chiều điều kiện.

```math
P(B \mid A) = \frac{P(A \mid B)\, P(B)}{P(A)}
```

Ví dụ: P(ưu đãi | mua) = 0,30 × 0,4/0,18 = 0,67. Đếm trực tiếp: 120/180 = 0,67.

## 19.4. Đừng đảo chiều

**P(A | B) khác P(B | A).** Ở trên: P(mua | ưu đãi) = 0,30, còn P(ưu đãi | mua) = 0,67.

Ví dụ quan trọng nhất là hệ thống cảnh báo gian lận:

- Tỷ lệ nền: P(gian lận) = 1%.
- Bắt được: P(báo | gian lận) = 90%.
- Báo nhầm: P(báo | bình thường) = 5%.

**Khi có báo động, khả năng gian lận thật là bao nhiêu?** Nhiều người đoán khoảng 90%. Đếm trên 10.000 giao dịch:

| | Báo động | Không báo | Tổng |
|---|---|---|---|
| Gian lận | 90 | 10 | 100 |
| Bình thường | 495 | 9.405 | 9.900 |
| **Tổng** | **585** | 9.415 | 10.000 |

P(gian lận | báo) = 90/585 ≈ **15%**. Giao dịch bình thường đông gấp 99 lần, nên chỉ 5% báo nhầm cũng đã nhiều hơn số ca thật.

Bỏ qua tỷ lệ nền như vậy gọi là **ngụy biện tỷ lệ nền** (base rate fallacy). Cách tránh: đổi phần trăm thành **số ca** như bảng trên. Gigerenzer và Hoffrage (1995) cho thấy cách trình bày này giúp người ta suy luận đúng hơn.

**Trong đánh giá mô hình:** recall = P(báo | gian lận), precision = P(gian lận | báo). Precision phụ thuộc tỷ lệ nền, recall thì không. Vì vậy precision đo trên tập test cân bằng 50–50 sẽ **đẹp giả** so với thực tế.

![Ba biểu đồ: A là tỷ lệ mua trong hai nhóm khách, 30 và 10 phần trăm, so với 18 phần trăm chung; B là 90 ca gian lận thật so với 495 ca báo nhầm; C là xác suất gian lận khi có báo động tăng theo tỷ lệ nền](figures/19-xac-suat-dieu-kien.png)

Hình C: với cùng khả năng bắt 90%, tỷ lệ nền 1% cho 15%, còn nền 10% cho 67%.

**Thêm bằng chứng:** nếu một hệ thống thứ hai cũng báo, và hai hệ thống độc lập khi đã biết lớp, thì dùng 15% làm tiên nghiệm mới. Kết quả tăng lên **77%**. Hậu nghiệm lần này là tiên nghiệm lần sau.

## 19.5. Độc lập và độc lập có điều kiện

Hai khái niệm này **không** suy ra nhau.

**Trường hợp 1: phụ thuộc, nhưng độc lập khi biết nguyên nhân chung.** Nửa số ngày nóng, nửa số ngày mát. Trong từng loại ngày, bán kem chạy và đuối nước độc lập.

| | P(kem chạy) | P(có đuối nước) |
|---|---|---|
| Ngày nóng | 0,8 | 0,2 |
| Ngày mát | 0,2 | 0,02 |

- P(đuối) = 0,5 × 0,2 + 0,5 × 0,02 = 0,11
- P(kem, đuối) = 0,5 × 0,8 × 0,2 + 0,5 × 0,2 × 0,02 = 0,082
- P(đuối | kem) = 0,082/0,5 = **0,164**, cao hơn 0,11

Không biết thời tiết thì kem có vẻ "liên quan" đến đuối nước. Biết thời tiết rồi thì hết liên quan. Thời tiết là **biến gây nhiễu**.

**Trường hợp 2: độc lập, nhưng phụ thuộc khi biết kết quả chung.** Máy có hai lỗi độc lập, mỗi lỗi 10%, lỗi nào cũng làm đèn sáng.

- Đèn sáng: P(lỗi 1 | đèn) = 0,1/0,19 = **53%**
- Đèn sáng và biết đã có lỗi 2: P(lỗi 1 | đèn, lỗi 2) = **10%**

Lỗi 2 đã giải thích được đèn sáng nên nghi ngờ lỗi 1 giảm. Hệ quả: chỉ phân tích dữ liệu **đã lọc** theo kết quả (ví dụ chỉ khách đã khiếu nại) có thể tạo ra tương quan giả.

## 19.6. Xác suất có điều kiện ở đâu trong Data Mining?

| Khái niệm | Viết theo xác suất | So với mốc không điều kiện |
|---|---|---|
| Support của {X, Y} | P(X, Y) | |
| **Confidence** X → Y | P(Y \| X) | So với P(Y) |
| **Lift** | P(Y \| X) / P(Y) | Bằng 1 là độc lập |
| **Phân lớp** | P(lớp \| x) | P(lớp): luôn đoán lớp đông nhất |
| **Hồi quy** (bình phương sai số) | Kỳ vọng E[y \| x] | E[y]: luôn đoán trung bình |
| Naive Bayes | P(lớp) × tích các P(xⱼ \| lớp) | Độc lập **khi biết lớp** |
| Precision, recall | P(thật \| báo), P(báo \| thật) | Tỷ lệ nền |
| t-weight, d-weight | P(dòng \| lớp), P(lớp \| dòng) | d-weight so với P(lớp) |
| Mẫu tuần tự, Markov | P(bước sau \| bước trước) | P(bước sau) |
| Information gain | Entropy của lớp trừ entropy của lớp khi biết thuộc tính | Mức giảm so với gốc |
| Thiếu dữ liệu MCAR | P(thiếu \| dữ liệu) = P(thiếu) | Thiếu không phụ thuộc gì |
| Concept drift | P(y \| x) thay đổi | Khác với P(x) thay đổi |

Cột cuối là bài học chính: **con số có điều kiện chỉ có nghĩa khi so với con số không điều kiện**. Confidence 75% nghe cao, nhưng nếu P(Y) = 80% thì luật đó làm giảm khả năng ([note 1](01-tong-quan-khai-thac-du-lieu.md), mục 1.4).

Trong ví dụ 19.2, lift(ưu đãi → mua) = 0,30/0,18 ≈ **1,67**.

## 19.7. Ước lượng từ dữ liệu

- Ước lượng P(A | B) = số ca có cả A và B, chia cho số ca có B.
- **Càng nhiều điều kiện, càng ít dữ liệu.** 10 thuộc tính có/không tạo ra 1.024 tổ hợp, nhiều ô sẽ trống. Naive Bayes, cây quyết định và mô hình tham số đều là cách né việc đếm từng ô.
- **Ô bằng 0** không có nghĩa là không thể xảy ra. Dùng làm trơn Laplace ([note 18](18-classification-regression.md), mục 18.3).
- **Mẫu số nhỏ thì đừng tin:** 3/3 = 100% không đáng tin bằng 280/300 = 93%. Luôn báo kèm số ca, hoặc đặt support tối thiểu.
- Biến liên tục có P(X = x) = 0; khi đó dùng mật độ có điều kiện f(y | x) hoặc chia khoảng.

## 19.8. Có điều kiện không phải là nhân quả

P(mua | ưu đãi) cao hơn P(mua | không ưu đãi) chưa chứng minh ưu đãi làm khách mua. Có thể ưu đãi được gửi cho khách vốn đã hay mua.

| | Quan sát | Can thiệp |
|---|---|---|
| Câu hỏi | Trong những khách **đã có** ưu đãi, bao nhiêu người mua? | Nếu **ta gửi** ưu đãi cho mọi người, bao nhiêu người mua? |
| Ký hiệu | P(mua \| ưu đãi) | P(mua \| do(ưu đãi)) |
| Cần | Dữ liệu có sẵn | Thử nghiệm ngẫu nhiên (A/B), hoặc giả định nhân quả |

## 19.9. Lỗi hay gặp

- Đảo P(A | B) thành P(B | A).
- Bỏ qua tỷ lệ nền.
- Nhầm đồng thời với có điều kiện: "12% khách có ưu đãi và mua" khác "30% khách có ưu đãi thì mua".
- Cộng P(A | B) với P(A | không B) rồi tưởng bằng 1. Ở đây 0,30 + 0,10 = 0,40. Cặp có tổng bằng 1 là P(A | B) và P(không A | B).
- Nhân xác suất khi các biến cố không độc lập.
- Nhầm **độc lập** với **xung khắc**. Hai biến cố không thể cùng xảy ra thì phụ thuộc rất mạnh (trừ khi một biến cố có xác suất 0).

## 19.10. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), chọn theo **tiêu đề**, cần đọc bài trước khi trích dẫn. Đây là chủ đề nền tảng nên các bài chỉ liên quan ở phần ứng dụng: phụ thuộc có điều kiện và hiệu chỉnh xác suất.

| Paper | Năm | Track |
|---|---|---|
| [How Well Calibrated are Extreme Multi-label Classifiers? An Empirical Analysis](https://doi.org/10.1145/3690624.3709333) | 2025 | Nghiên cứu |
| [BiCD: Learning Conditional Dependence for Continuous Dataset Shift in Regression](https://doi.org/10.1145/3770854.3780210) | 2026 | Nghiên cứu |
| [MCGrad : Multicalibration at Web Scale](https://doi.org/10.1145/3770854.3783954) | 2026 | Ứng dụng |

## 19.11. Tự kiểm tra

1. Lớp có 50 sinh viên: 30 người ôn bài, trong đó 24 người đậu; 20 người không ôn, trong đó 8 người đậu. Tính P(đậu), P(đậu | ôn), P(ôn | đậu) và lift(ôn → đậu).
2. Tỷ lệ nền 0,1%, bắt được 99%, báo nhầm 1%. Có báo động thì xác suất gian lận là bao nhiêu?
3. Tung đồng xu cân đối 5 lần đều ngửa. Xác suất lần 6 ngửa là bao nhiêu?
4. P(Y | X) = 0,6 và P(Y) = 0,6. Nói gì về X và Y? Luật X → Y có ích không?

<details>
<summary>Đáp án</summary>

1. P(đậu) = 32/50 = 0,64. P(đậu | ôn) = 24/30 = 0,8. P(ôn | đậu) = 24/32 = 0,75. Lift = 0,8/0,64 = 1,25.
2. Trên 100.000 giao dịch: 100 gian lận, báo đúng 99; 99.900 bình thường, báo nhầm 999. Kết quả 99/1.098 ≈ 9%.
3. 0,5. Các lần tung độc lập nên có điều kiện hay không đều như nhau.
4. Độc lập, lift = 1. Luật không cho thêm thông tin.

</details>

## Liên kết trong repo

- Support, confidence, lift: [note 1](01-tong-quan-khai-thac-du-lieu.md), [note 14](14-itemset-va-mau-tuan-tu.md)
- Naive Bayes, chọn ngưỡng: [note 18](18-classification-regression.md)
- t-weight, d-weight, concept drift: [note 17](17-data-mining-functionalities.md)
- MCAR, MAR, MNAR: [note 4](04-ky-thuat-tien-xu-ly.md)
- Hình và kiểm tra bằng mô phỏng: [`code/xac_suat_dieu_kien.py`](code/xac_suat_dieu_kien.py)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B13.
