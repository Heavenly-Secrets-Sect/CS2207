# 14. Tập mục (itemset) và mẫu tuần tự (sequential pattern)

> Kiến thức nền, chưa đối chiếu với slide của lớp. Đọc sau [note 1](01-tong-quan-khai-thac-du-lieu.md), mục 1.4 (support, confidence, lift).

## 14.1. Ý chính

- **Itemset** trả lời: những thứ nào hay xuất hiện **cùng nhau**?
- **Sequential pattern** trả lời: cái gì hay xảy ra **sau** cái gì?
- Cả hai dựa vào một ý: mẫu lớn chỉ phổ biến khi mọi mẫu con của nó phổ biến. Nhờ vậy loại được phần lớn ứng viên mà không cần đếm.

| | Itemset | Sequential pattern |
|---|---|---|
| Một bản ghi | Một giao dịch (giỏ hàng) | Một chuỗi các giao dịch của **một đối tượng** |
| Thứ tự thời gian | Bỏ qua | Giữ lại |
| Support đếm theo | Số giao dịch | Số **đối tượng**, mỗi đối tượng tính một lần |
| Cần cột nào | Mã giao dịch, mặt hàng | Mã khách, **thời gian**, mặt hàng |
| Ví dụ | {tã, bia} | ⟨{điện thoại}, {ốp lưng}⟩ |
| Thuật toán | Apriori, Eclat, FP-Growth | GSP, SPADE, SPAM, PrefixSpan |

## 14.2. Tập mục phổ biến

- **Itemset**: một tập mặt hàng. Có k mặt hàng thì gọi là **k-itemset**.
- **Support** của X: tỷ lệ (hoặc số) giao dịch chứa đủ mọi mục trong X.
- **Tập phổ biến**: support ≥ ngưỡng `minsup` do ta chọn.

Với d mặt hàng có 2^d − 1 itemset khác rỗng. Chỉ 30 mặt hàng đã hơn 1 tỷ tập, nên không thể đếm hết.

**Tính chất Apriori** (support chỉ giảm hoặc giữ nguyên khi thêm mục):

```math
X \subseteq Y \ \Rightarrow\ \text{support}(X) \ge \text{support}(Y)
```

## 14.3. Ba thuật toán tìm tập phổ biến

Dùng lại 5 giao dịch ở note 1, `minsup` = 3 giao dịch:

| Giao dịch | Mục |
|---|---|
| 1 | bánh mì, sữa |
| 2 | bánh mì, tã, bia, trứng |
| 3 | sữa, tã, bia, cola |
| 4 | bánh mì, sữa, tã, bia |
| 5 | bánh mì, sữa, tã, cola |

### Apriori: sinh ứng viên theo từng cỡ

Lặp ba việc: **ghép** các tập phổ biến cỡ k thành ứng viên cỡ k + 1, **tỉa** ứng viên có tập con không phổ biến, rồi **đếm** trên dữ liệu.

| Vòng | Ứng viên | Phổ biến |
|---|---|---|
| 1 | 6 mục | bánh mì 4, sữa 4, tã 4, bia 3 (loại trứng 1, cola 2) |
| 2 | 6 cặp | {bánh mì, sữa} 3, {bánh mì, tã} 3, {sữa, tã} 3, {tã, bia} 3 (loại {bánh mì, bia} 2, {sữa, bia} 2) |
| 3 | {bánh mì, sữa, tã} | Không có: chỉ nằm trong giao dịch 4 và 5 |

{bánh mì, tã, bia} bị **tỉa mà không cần đếm**, vì {bánh mì, bia} đã không phổ biến.

### Eclat: lấy giao của danh sách giao dịch

Lưu mỗi mục kèm các giao dịch chứa nó: tã = {2, 3, 4, 5}, bia = {2, 3, 4}. Giao của hai danh sách là {2, 3, 4}, nên support{tã, bia} = 3. Chỉ cần đọc dữ liệu gốc lúc đầu, đổi lại phải giữ các danh sách trong bộ nhớ.

### FP-Growth: nén vào cây

1. Đếm từng mục, bỏ mục hiếm. Xếp mục trong mỗi giao dịch theo support giảm dần: bánh mì, sữa, tã, bia.
2. Chèn từng giao dịch vào cây. Phần đầu trùng nhau thì đi chung nhánh.

```mermaid
graph TD
  R((gốc)) --> B1["bánh mì: 4"]
  R --> S2["sữa: 1"]
  B1 --> S1["sữa: 3"]
  B1 --> T2["tã: 1"]
  S1 --> T1["tã: 2"]
  T1 --> A1["bia: 1"]
  T2 --> A2["bia: 1"]
  S2 --> T3["tã: 1"]
  T3 --> A3["bia: 1"]
```

3. Khai thác từ mục ít phổ biến nhất. Với **bia**, các đường đi lên gốc là: (bánh mì, sữa, tã): 1; (bánh mì, tã): 1; (sữa, tã): 1.
4. Đếm trên các đường này: tã 3, bánh mì 2, sữa 2. Chỉ tã đạt ngưỡng, nên có {tã, bia}: 3. Lặp lại với các mục khác.

| | Apriori | Eclat | FP-Growth |
|---|---|---|---|
| Sinh ứng viên | Có | Có | Không |
| Quét dữ liệu gốc | Mỗi cỡ một lần | Một lần để lập danh sách | Hai lần |
| Yếu khi | `minsup` thấp, mẫu dài | Danh sách quá dài | Dữ liệu ít phần chung, cây lớn |
| Hợp với | Học, dữ liệu nhỏ | Dữ liệu vừa bộ nhớ | Dữ liệu lớn, đặc |

Ba thuật toán cho **cùng kết quả**, chỉ khác tốc độ và bộ nhớ.

## 14.4. Tập đóng và tập tối đại

Một tập phổ biến gồm 100 mục kéo theo 2¹⁰⁰ − 1 tập con cũng phổ biến. Cần cách ghi gọn:

| Loại | Định nghĩa | Giữ được gì |
|---|---|---|
| **Tập đóng** (closed) | Không có tập cha nào **cùng support** | Toàn bộ thông tin: suy lại được mọi tập phổ biến và support |
| **Tập tối đại** (maximal) | Không có tập cha nào **phổ biến** | Chỉ biết tập nào phổ biến, mất support |

Tối đại ⊆ đóng ⊆ phổ biến. Trong ví dụ trên:

- 8 tập phổ biến: 4 mục đơn và 4 cặp.
- 7 tập đóng: {bia} bị loại vì {tã, bia} cũng có support 3. Nghĩa là ai mua bia cũng mua tã.
- 4 tập tối đại: bốn cặp.

## 14.5. Từ tập phổ biến đến luật

Với mỗi tập phổ biến Z, tách thành X → Y sao cho X ∪ Y = Z, giữ luật đạt `minconf`. Từ Z cỡ k có 2^k − 2 luật.

Không cần đọc lại dữ liệu: confidence = support(Z) / support(X), mà X là tập con của Z nên support đã có sẵn. Sau đó lọc tiếp bằng lift, vì confidence cao vẫn có thể vô nghĩa (note 1, mục 1.4).

## 14.6. Mẫu tuần tự: định nghĩa

- **Chuỗi** (sequence): danh sách itemset **có thứ tự**, ví dụ ⟨{a}, {b, c}, {d}⟩. Các mục trong cùng ngoặc { } xảy ra cùng lúc.
- **Chuỗi con**: α nằm trong β nếu mỗi itemset của α nằm trong một itemset của β, **đúng thứ tự**. Được phép bỏ cách ở giữa.
- **Support**: số đối tượng có chuỗi chứa α. Một khách lặp lại mẫu 10 lần vẫn tính **một**.

| Mẫu | Có trong ⟨{a}, {b, c}, {d}⟩? | Vì sao |
|---|---|---|
| ⟨{a}, {d}⟩ | Có | Được bỏ qua {b, c} |
| ⟨{b, c}⟩ | Có | Cùng một lần mua |
| ⟨{b}, {c}⟩ | **Không** | b và c cùng lúc, không phải trước sau |
| ⟨{d}, {a}⟩ | **Không** | Sai thứ tự |

Có hai cách nối dài một mẫu. Lấy ⟨{a}⟩ và mục b:

- **Nối chuỗi** (s-extension): ⟨{a}, {b}⟩, tức b xảy ra **sau**.
- **Nối tập** (i-extension): ⟨{a, b}⟩, tức b xảy ra **cùng lúc**.

Vì vậy không gian tìm kiếm lớn hơn itemset nhiều. Với n mục, số mẫu gồm hai mục là n² + n(n − 1)/2, so với n(n − 1)/2 cặp. Với n = 4: 22 so với 6.

## 14.7. Ví dụ tính tay: PrefixSpan

a = điện thoại, b = sạc, c = ốp lưng, d = tai nghe. `minsup` = 3 khách.

| Khách | Chuỗi mua |
|---|---|
| 1 | ⟨{a}, {b, c}, {d}⟩ |
| 2 | ⟨{a, b}, {c}⟩ |
| 3 | ⟨{b}, {a}, {d}⟩ |
| 4 | ⟨{a}, {c}, {d}⟩ |

**Bước 1. Đếm từng mục:** a 4, b 3, c 3, d 3. Đều phổ biến.

**Bước 2. Chiếu theo ⟨a⟩:** với mỗi khách, giữ phần **sau lần đầu gặp a**. Ký hiệu `_b` là b cùng lúc với a.

| Khách | Phần còn lại |
|---|---|
| 1 | ⟨{b, c}, {d}⟩ |
| 2 | ⟨{_b}, {c}⟩ |
| 3 | ⟨{d}⟩ |
| 4 | ⟨{c}, {d}⟩ |

Đếm: c 3, d 3, b 1, _b 1. Vậy ⟨{a}, {c}⟩ và ⟨{a}, {d}⟩ phổ biến.

**Bước 3. Chiếu tiếp theo ⟨{a}, {c}⟩:** còn ⟨{d}⟩, rỗng, ⟨{d}⟩ (khách 1, 2, 4). d chỉ đạt 2, dừng. Chiếu theo ⟨{a}, {d}⟩ thì không còn gì.

**Bước 4. Chiếu theo ⟨b⟩, ⟨c⟩, ⟨d⟩:** cao nhất là d với 2 khách, không đạt.

**Kết quả:** 4 mẫu một mục, thêm ⟨{a}, {c}⟩ và ⟨{a}, {d}⟩: mua điện thoại rồi **về sau** mua ốp lưng, hoặc tai nghe.

**So với itemset.** Gom mọi thứ mỗi khách từng mua và bỏ thứ tự, thì {a, b} có ở 3 khách nên phổ biến. Nhưng khách 1 mua a trước, khách 2 mua cùng lúc, khách 3 mua b trước. Không có mẫu tuần tự nào giữa a và b. **Hay đi cùng không có nghĩa là có thứ tự.**

## 14.8. Các thuật toán tuần tự

| Thuật toán | Giống bên itemset | Ý tưởng | Lưu ý |
|---|---|---|---|
| **GSP** (1996) | Apriori | Sinh ứng viên theo độ dài, quét nhiều lần | Hỗ trợ khoảng cách thời gian, cửa sổ, phân cấp mặt hàng |
| **SPADE** (2001) | Eclat | Lưu vị trí xuất hiện (khách, thời điểm) rồi nối | Ít lần quét |
| **SPAM** (2002) | Eclat | Vị trí lưu bằng bitmap, dùng phép bit | Nhanh với chuỗi dài, tốn bộ nhớ |
| **PrefixSpan** (2001, bản đầy đủ 2004) | FP-Growth | Chiếu dữ liệu theo tiền tố, không sinh ứng viên | Tốn công nếu sao chép phần chiếu; thường chỉ lưu con trỏ |
| **CloSpan** (2003), **BIDE** (2004) | Tập đóng | Chỉ tìm chuỗi đóng | Kết quả gọn hơn |

## 14.9. Ràng buộc thời gian

Mẫu "mua điện thoại rồi 3 năm sau mua ốp lưng" thường vô ích. Nên đặt ràng buộc:

| Ràng buộc | Nghĩa | Ví dụ |
|---|---|---|
| max-gap | Hai bước liền nhau cách tối đa bao lâu | Ốp lưng trong 30 ngày |
| min-gap | Cách tối thiểu bao lâu | Bỏ lần mua bù trong ngày |
| Cửa sổ (window) | Gộp các giao dịch gần nhau thành một itemset | Hai hóa đơn cùng ngày |
| max-span | Cả mẫu kéo dài tối đa bao lâu | Trọn hành trình trong 90 ngày |

**Cẩn thận với max-gap:** tính chất Apriori bản thường không còn đúng. Chuỗi a (ngày 0), b (ngày 20), c (ngày 40) với max-gap 30 chứa ⟨{a}, {b}, {c}⟩ nhưng **không** chứa ⟨{a}, {c}⟩ vì cách 40 ngày. GSP xử lý bằng cách chỉ xét các chuỗi con liền kề khi tỉa.

## 14.10. Ứng dụng

| Lĩnh vực | Itemset | Sequential pattern |
|---|---|---|
| Bán lẻ | Bán combo, xếp kệ | Gợi ý món tiếp theo, chọn lúc nhắc mua |
| Web, ứng dụng | Trang hay xem trong cùng phiên | Đường đi trước khi mua hoặc rời bỏ |
| Y tế | Bệnh hay đi kèm | Trình tự chẩn đoán, dùng thuốc |
| An ninh, vận hành | Cảnh báo cùng xuất hiện | Chuỗi sự kiện trước sự cố |
| Giáo dục | Môn hay học cùng kỳ | Lộ trình môn dẫn tới kết quả tốt |

**Gợi ý demo cho đồ án:** một bộ giao dịch có mã khách và thời gian, chạy cả hai bài toán, rồi làm ba ứng dụng: bán combo (itemset), gợi ý món tiếp theo (tuần tự), phát hiện hành trình rời bỏ. Online Retail ở [note 5](05-cac-bai-toan-khai-thac.md) có đủ các cột này; nhớ bỏ dòng thiếu `CustomerID` khi làm phần tuần tự.

**Công cụ:** [mlxtend](https://rasbt.github.io/mlxtend/user_guide/frequent_patterns/fpgrowth/) (Python; Apriori, FP-Growth) và [SPMF](https://www.philippe-fournier-viger.com/spmf/) (Java; cả itemset lẫn tuần tự).

## 14.11. Lỗi hay gặp

- **Đếm support tuần tự theo giao dịch** thay vì theo khách. Một khách mua đều sẽ làm mẫu trông phổ biến giả.
- **Đặt `minsup` một lần rồi thôi.** Cao quá chỉ ra điều ai cũng biết, thấp quá thì bùng nổ số mẫu. Nên bắt đầu cao rồi hạ dần.
- **Mục hiếm nhưng quan trọng** bị `minsup` loại, ví dụ hàng giá trị cao. Có thể dùng ngưỡng riêng cho từng mục, hoặc khai thác theo lợi nhuận (high-utility itemset mining).
- **Tìm được nhiều mẫu thì tin hết.** Thử hàng nghìn mẫu thì sẽ có mẫu do ngẫu nhiên. Kiểm tra lại trên dữ liệu giữ riêng.
- **Coi "sau" là "do".** Mặt hàng B mới bán từ tháng 11 thì gần như luôn xuất hiện sau A. Nên so support của A → B với B → A, và kiểm tra thời điểm mở bán.
- **Quên so với tỷ lệ nền.** Ở mục 14.7, 3/4 khách mua a rồi về sau mua c, nhưng c vốn đã có ở 3/4 khách, nên biết khách mua a không giúp đoán c tốt hơn.
- **Xáo trộn thứ tự khi làm sạch**, hoặc hai giao dịch cùng thời điểm bị xếp trước sau tùy tiện.

## 14.12. Liên hệ với mô hình chuỗi hiện nay

Gợi ý tuần tự (sequential recommendation) bằng Transformer cũng dùng lịch sử có thứ tự, nhưng mục tiêu khác:

| | Sequential pattern mining | Sequential recommendation |
|---|---|---|
| Loại | Mô tả | Dự đoán |
| Kết quả | Danh sách mẫu đọc được | Điểm cho món tiếp theo |
| Đánh giá | Support, confidence, mức bất ngờ | Hit@K, NDCG@K |
| Mạnh ở | Dễ giải thích | Độ chính xác, gom được nhiều tín hiệu |

Mẫu tuần tự có thể làm mốc so sánh đơn giản, hoặc giúp giải thích gợi ý.

## 14.13. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), chọn theo **tiêu đề**, cần đọc bài trước khi trích dẫn.

| Paper | Năm | Track |
|---|---|---|
| [Discovering Significant Patterns under Sequential False Discovery Control](https://doi.org/10.1145/3534678.3539398) | 2022 | Nghiên cứu |
| [Below the Surface: Summarizing Event Sequences with Generalized Sequential Patterns](https://doi.org/10.1145/3580305.3599264) | 2023 | Nghiên cứu |
| [Text Is All You Need: Learning Language Representations for Sequential Recommendation](https://doi.org/10.1145/3580305.3599519) | 2023 | Nghiên cứu |
| [FLEXIS: FLEXible Frequent Subgraph Mining using Maximal Independent Sets](https://doi.org/10.1145/3711896.3736966) | 2025 | Nghiên cứu |
| [Non-overlapped Frequency based Episode Significance under Markov Null Models](https://doi.org/10.1145/3770854.3780274) | 2026 | Nghiên cứu |
| [BITIRP - Efficient Time Intervals-Related Pattern Mining](https://doi.org/10.1145/3770855.3818157) | 2026 | Nghiên cứu |

Theo tiêu đề, bài của Cüppers và Vreeken (2023, *Below the Surface*) gần chủ đề mẫu tuần tự nhất.

## 14.14. Tự kiểm tra

1. {A, B} có support 10%. {A, B, C} có thể có support 12% không?
2. Một tập đóng có luôn là tập tối đại không?
3. ⟨{a}, {c}⟩ có nằm trong ⟨{a, c}, {b}⟩ không?
4. Khách X lặp lại chuỗi "xem → mua" 20 lần, khách Y và Z không lần nào. Support là bao nhiêu?

<details>
<summary>Đáp án</summary>

1. Không. Thêm mục thì support không thể tăng.
2. Không. {bánh mì} ở mục 14.4 là tập đóng (support 4, không cặp nào bằng 4) nhưng không tối đại, vì {bánh mì, sữa} vẫn phổ biến.
3. Không. a và c cùng lúc; c không xuất hiện sau a.
4. 1/3. Mỗi khách chỉ tính một lần.

</details>

## Liên kết trong repo

- Support, confidence, lift: [note 1](01-tong-quan-khai-thac-du-lieu.md), mục 1.4
- Luật kết hợp trên Online Retail: [note 5](05-cac-bai-toan-khai-thac.md), mục 5.4
- Mẫu nào đáng quan tâm: [note 3](03-kham-pha-tri-thuc-kdd.md), mục 3.5
- Quy trình: [`docs/03-quy-trinh-kham-pha-tri-thuc.md`](../../docs/03-quy-trinh-kham-pha-tri-thuc.md), bước khai thác và đánh giá mẫu

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B8.
