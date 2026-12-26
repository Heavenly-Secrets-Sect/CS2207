# 17. Các chức năng khai thác dữ liệu (data mining functionalities)

> Kiến thức nền, chưa đối chiếu với slide của lớp. Khung chia theo giáo trình Han, viết theo hiểu biết, chưa so với sách. Kỹ thuật của từng bài toán ở [note 5](05-cac-bai-toan-khai-thac.md); note này đi sâu vào phần note 5 **chưa có**: mô tả khái niệm, tương quan và phân tích tiến hóa.

## 17.1. Ý chính

**Functionality** = **loại mẫu** mà việc khai thác có thể tìm ra. Chọn chức năng trước, chọn thuật toán sau.

| Từ | Trả lời | Ví dụ |
|---|---|---|
| Chức năng (functionality) | Muốn tìm **loại tri thức** nào? | Phân cụm |
| Nhiệm vụ (task) | Bài toán **cụ thể** cần giải | Chia 4.338 khách thành nhóm chăm sóc |
| Thuật toán | Giải **bằng cách** nào? | k-means |

Nhiều tài liệu dùng "functionality" và "task" thay nhau.

| # | Chức năng | Câu hỏi | Nhóm | Chi tiết |
|---|---|---|---|---|
| 1 | **Mô tả khái niệm**: đặc trưng hóa và phân biệt | Nhóm này trông thế nào? Khác nhóm kia ở đâu? | Mô tả | 17.2, 17.3 |
| 2 | **Mẫu phổ biến, kết hợp, tương quan** | Cái gì đi cùng nhau, có thật sự liên quan không? | Mô tả | 17.4, [note 14](14-itemset-va-mau-tuan-tu.md) |
| 3 | **Phân lớp và hồi quy** | Giá trị chưa biết là gì? | Dự đoán | [Note 5](05-cac-bai-toan-khai-thac.md), mục 5.2–5.3 |
| 4 | **Phân cụm** | Có những nhóm tự nhiên nào? | Mô tả | [Note 5](05-cac-bai-toan-khai-thac.md), mục 5.5 |
| 5 | **Phân tích ngoại lai** | Cái gì khác thường? | Cả hai | [Note 5](05-cac-bai-toan-khai-thac.md), mục 5.6 |
| 6 | **Phân tích tiến hóa, xu hướng** | Thay đổi theo thời gian ra sao? | Cả hai | 17.5 |
| 7 | **Phân tích cấu trúc, mạng** | Các đối tượng liên kết ra sao? | Cả hai | [Note 16](16-graph-mining.md) |

Số lượng và cách gộp khác nhau giữa các ấn bản và tài liệu. Năm chức năng đầu là phần gần như luôn có.

## 17.2. Đặc trưng hóa (characterization)

**Tóm tắt đặc điểm chung của một nhóm đích**, ví dụ "khách rời bỏ là người thế nào?".

Hai cách làm chính:

- **OLAP trên khối dữ liệu:** người dùng tự gộp lên (roll-up) hoặc đi sâu (drill-down) theo chiều.
- **Quy nạp theo thuộc tính** (attribute-oriented induction, AOI; Han, Cai, Cercone, 1993): thay giá trị chi tiết bằng khái niệm cao hơn, rồi gộp các dòng giống nhau và đếm.

**AOI từng bước** với khách hàng ngân hàng:

| Thuộc tính | Nhiều giá trị khác nhau? | Có khái niệm cao hơn? | Xử lý |
|---|---|---|---|
| Họ tên, mã khách | Rất nhiều | Không | **Bỏ** |
| Tuổi: 23, 27, 45… | Nhiều | Có | Trẻ (dưới 35), trung niên (35 trở lên) |
| Quận, huyện | Nhiều | Có | Thành thị, nông thôn |
| Số dư | Nhiều | Có | Thấp, cao |

Gộp các dòng trùng nhau, ta được 4 dòng thay cho 1.000 khách (số liệu tự đặt để minh họa):

| Tuổi | Vùng | Số dư | Rời bỏ | Ở lại |
|---|---|---|---|---|
| Trẻ | Thành thị | Thấp | 120 | 80 |
| Trẻ | Thành thị | Cao | 20 | 220 |
| Trung niên | Nông thôn | Thấp | 40 | 160 |
| Trung niên | Thành thị | Cao | 20 | 340 |
| **Tổng** | | | **200** | **800** |

**Mức khái quát vừa phải:** thấp quá thì quá nhiều dòng, cao quá thì chỉ còn điều hiển nhiên. Thường đặt ngưỡng số giá trị cho mỗi thuộc tính.

## 17.3. Phân biệt (discrimination)

**So nhóm đích với nhóm đối chứng**: khách rời bỏ khác khách ở lại ở đâu? Hai trọng số trả lời hai câu khác nhau:

- **t-weight** (điển hình): trong nhóm đích, bao nhiêu phần trăm thuộc dòng này?
- **d-weight** (phân biệt): trong dòng này, bao nhiêu phần trăm thuộc nhóm đích?

| Dòng | t-weight của "rời bỏ" | d-weight của "rời bỏ" |
|---|---|---|
| Trẻ, thành thị, số dư thấp | 120/200 = **60%** | 120/200 = **60%** |
| Trẻ, thành thị, số dư cao | 20/200 = 10% | 20/240 = 8,3% |
| Trung niên, nông thôn, số dư thấp | 40/200 = 20% | 40/200 = **20%** |
| Trung niên, thành thị, số dư cao | 20/200 = 10% | 20/360 = 5,6% |

Mốc so sánh: 20% toàn bộ khách rời bỏ.

- **Dòng 1:** chiếm phần lớn người rời bỏ, và tỷ lệ rời gấp 3 lần mốc. Vừa điển hình vừa phân biệt, nên ưu tiên chăm sóc.
- **Dòng 3:** chiếm tới 20% người rời bỏ, nhưng d-weight đúng bằng mốc. Nó **không** giúp phân biệt.

| | Đặc trưng hóa | Phân biệt | Phân lớp |
|---|---|---|---|
| Mục đích | Hiểu một nhóm | Hiểu khác biệt giữa các nhóm | Gán nhãn cho mẫu mới |
| Cần nhóm đối chứng? | Không | Có | Có (các lớp) |
| Đầu ra | Bảng, biểu đồ, luật tóm tắt | Luật so sánh | Mô hình |
| Đánh giá | Dễ hiểu, độ phủ | d-weight so với mốc | Precision, recall trên test |

## 17.4. Từ kết hợp đến tương quan

Support và confidence cao chưa đủ (note 1, mục 1.4). Lift tốt hơn, nhưng có một điểm yếu: nó phụ thuộc số giao dịch **không chứa cả hai món** (null-transaction).

Hai cửa hàng có số liệu sữa và cà phê giống nhau, chỉ khác số giao dịch không liên quan:

| | Có cả hai | Chỉ sữa | Chỉ cà phê | Không có cả hai | Lift | Kulczynski |
|---|---|---|---|---|---|---|
| Cửa hàng 1 | 100 | 10 | 10 | **1.000** | 9,26 | 0,91 |
| Cửa hàng 2 | 100 | 10 | 10 | **1** | 1,00 | 0,91 |

Ở cả hai nơi, hơn 90% người mua sữa cũng mua cà phê. Lift lại cho kết luận trái ngược. **Kulczynski** không đổi vì chỉ nhìn các giao dịch có ít nhất một món:

```math
\text{Kulc}(A, B) = \frac{1}{2} \left[ P(B \mid A) + P(A \mid B) \right]
```

Kulc gần 1 là liên quan dương mạnh, gần 0 là liên quan âm, quanh 0,5 là chưa rõ. Khi đó xem thêm **tỷ lệ mất cân bằng**:

```math
IR(A, B) = \frac{\left| s(A) - s(B) \right|}{s(A) + s(B) - s(A \cup B)}
```

s(A ∪ B) là support của tập chứa **cả** A và B.

**Ví dụ.** 1.000 giao dịch có sữa, 110 có cà phê, 100 có cả hai. P(cà phê | sữa) = 0,10; P(sữa | cà phê) = 0,91. Kulc ≈ 0,50 và IR = 890/1.010 ≈ 0,88: hai chiều rất lệch. Người mua cà phê gần như luôn mua sữa, chiều ngược lại thì không.

**Dùng khi nào?** Lift hợp khi mọi giao dịch đều có ý nghĩa và cần so với mức độc lập. Kulc cùng IR hợp khi dữ liệu có rất nhiều giao dịch không liên quan, như siêu thị hàng nghìn mặt hàng.

## 17.5. Phân tích tiến hóa và xu hướng

| Dạng | Câu hỏi | Ví dụ |
|---|---|---|
| Xu hướng, mùa vụ | Tăng hay giảm, có lặp lại không? | Doanh số tăng mỗi quý 4 |
| Mẫu tuần tự | Cái gì xảy ra sau cái gì? | Mua điện thoại rồi mua ốp lưng ([note 14](14-itemset-va-mau-tuan-tu.md)) |
| Mẫu tuần hoàn | Bao lâu lặp lại một lần? | Đặt hàng mỗi thứ Hai |
| Tương tự chuỗi | Chuỗi nào giống chuỗi này? | Hai mã cổ phiếu biến động giống nhau |
| **Thay đổi khái niệm** (concept drift) | Quy luật cũ còn đúng không? | Hành vi mua sắm đổi sau dịch bệnh |

**Concept drift** có hai loại hay bị nhầm:

- **Đầu vào đổi**, P(x) đổi: thêm nhiều khách trẻ, nhưng hành vi mỗi nhóm vẫn vậy.
- **Quan hệ đổi**, P(y | x) đổi: cùng một kiểu khách, nay lại rời bỏ nhiều hơn. Loại này buộc phải học lại mô hình.

Tốc độ có thể đột ngột, từ từ, hoặc lặp theo mùa. Cách theo dõi P(x) bằng PSI ở [note 9](09-data-centric-ai.md).

## 17.6. Một bộ dữ liệu, bảy chức năng

Cùng bảng giao dịch bán lẻ có mã khách, thời gian, mặt hàng, số tiền:

| Chức năng | Câu hỏi cụ thể | Dùng để |
|---|---|---|
| Đặc trưng hóa | Khách mua trên 10 triệu mỗi năm là ai? | Viết chân dung khách |
| Phân biệt | Họ khác khách mua ít ở đâu? | Chọn thông điệp quảng cáo |
| Kết hợp, tương quan | Món nào hay đi cùng và thật sự liên quan? | Bán combo |
| Phân lớp, hồi quy | Ai sắp rời bỏ? Tháng sau bán được bao nhiêu? | Giữ khách, nhập hàng |
| Phân cụm | Có những kiểu khách nào? | Chia nhóm chăm sóc |
| Ngoại lai | Đơn nào bất thường? | Kiểm tra gian lận |
| Tiến hóa | Nhu cầu thay đổi thế nào qua các mùa? | Lên kế hoạch |

Các chức năng thường **nối nhau**: phân cụm để tìm nhóm, đặc trưng hóa để đặt tên nhóm, rồi phân lớp để gán khách mới vào nhóm.

**Gợi ý cho đồ án:** nếu "tối thiểu 3 ứng dụng" được tính theo chức năng (chưa xác nhận, [note 0](00-ghi-chep-tren-lop.md), mục 0.5), chọn ba dòng trong bảng này trên cùng một bộ dữ liệu là cách ít tốn công nhất.

## 17.7. Mẫu nào cũng đáng quan tâm?

Ba câu hỏi kinh điển đi kèm phần này:

1. **Mẫu nào đáng quan tâm?** Dễ hiểu, đúng trên dữ liệu mới, có ích, và mới. Gồm thước đo khách quan lẫn chủ quan ([note 3](03-kham-pha-tri-thuc-kdd.md), mục 3.5).
2. **Tìm được *hết* mẫu đáng quan tâm không?** (tính đầy đủ.) Thường không cần và không khả thi; người dùng đặt ngưỡng và ràng buộc. Với `minsup` cho trước, Apriori tìm được hết các tập phổ biến.
3. **Tìm được *chỉ* mẫu đáng quan tâm không?** (tính tối ưu.) Vẫn khó. Cách gần nhất là đẩy ràng buộc vào thuật toán ([note 15](15-mining-methodology.md), mục 15.5).

## 17.8. Bốn góc nhìn để phân loại một hệ khai thác

| Góc nhìn | Câu hỏi | Ví dụ |
|---|---|---|
| Dữ liệu | Khai thác cái gì? | Bảng, văn bản, đồ thị, chuỗi thời gian |
| **Tri thức** | Tìm loại mẫu nào? | Bảy chức năng ở trên |
| Kỹ thuật | Bằng phương pháp gì? | Thống kê, học máy, cơ sở dữ liệu |
| Ứng dụng | Cho lĩnh vực nào? | Bán lẻ, y tế, tài chính |

Khi đọc một paper KDD, điền bốn ô này là tóm tắt được bài trong một phút.

## 17.9. Lỗi hay gặp

- Chọn thuật toán trước rồi mới tìm câu hỏi cho nó.
- **Nhầm phân cụm với phân lớp:** phân cụm không có nhãn cho trước, tên nhóm do người đặt.
- **Nhầm phân biệt với phân lớp:** luật phân biệt để hiểu, chưa chắc dự đoán tốt trên dữ liệu mới.
- Chỉ nhìn t-weight rồi kết luận "đây là dấu hiệu rời bỏ" (dòng 3, mục 17.3).
- Xóa ngoại lai như nhiễu, trong khi đó là thứ cần tìm.
- Mô tả xong rồi kết luận nhân quả.

## 17.10. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), chọn theo **tiêu đề**, cần đọc bài trước khi trích dẫn. Cột "Chức năng" là suy đoán từ tiêu đề.

| Paper | Năm | Track | Chức năng |
|---|---|---|---|
| [Sparx: Distributed Outlier Detection at Scale](https://doi.org/10.1145/3534678.3539076) | 2022 | Ứng dụng | Ngoại lai |
| [Below the Surface: Summarizing Event Sequences with Generalized Sequential Patterns](https://doi.org/10.1145/3580305.3599264) | 2023 | Nghiên cứu | Mẫu tuần tự, tóm tắt |
| [Scalable Rule Lists Learning with Sampling](https://doi.org/10.1145/3637528.3671989) | 2024 | Nghiên cứu | Phân lớp bằng luật |
| [CURLS: Causal Rule Learning for Subgroups with Significant Treatment Effect](https://doi.org/10.1145/3637528.3671951) | 2024 | Nghiên cứu | Phân biệt nhóm con |
| [Detecting Interpretable Subgroup Drifts](https://doi.org/10.1145/3690624.3709259) | 2025 | Nghiên cứu | Nhóm con, tiến hóa |
| [Characterizing the Risk of Atrial Fibrillation in Cardiac Patients with Exceptional Electrocardiogram Phenotypes](https://doi.org/10.1145/3711896.3737200) | 2025 | Ứng dụng | Đặc trưng hóa |
| [BSP k-Means](https://doi.org/10.1145/3770854.3780248) | 2026 | Nghiên cứu | Phân cụm |
| [A Framework for Evaluating and Benchmarking Concept Drift Detection Methods](https://doi.org/10.1145/3770855.3819070) | 2026 | Nghiên cứu | Tiến hóa |

## 17.11. Tự kiểm tra

1. Mỗi câu là chức năng nào? (a) "Sinh viên học bổng thường có đặc điểm gì?" (b) "Họ khác sinh viên cảnh báo học vụ ở đâu?" (c) "Sinh viên mới này có nguy cơ bị cảnh báo không?"
2. Nhóm đích có 50 người, nhóm đối chứng 150. Một dòng có 30 người đích và 10 người đối chứng. Tính t-weight, d-weight. Dòng này có phân biệt tốt không?
3. Thêm 10.000 giao dịch không có cả sữa lẫn cà phê. Lift và Kulczynski đổi thế nào?

<details>
<summary>Đáp án</summary>

1. (a) Đặc trưng hóa. (b) Phân biệt. (c) Phân lớp.
2. t = 30/50 = 60%. d = 30/40 = 75%, gấp 3 lần mốc 50/200 = 25%, nên phân biệt tốt.
3. Lift tăng vì tổng số giao dịch tăng. Kulczynski không đổi.

</details>

## Liên kết trong repo

- Kỹ thuật và cách đánh giá từng bài toán: [note 5](05-cac-bai-toan-khai-thac.md)
- Phương pháp luận: [note 15](15-mining-methodology.md)
- Quy trình: [`docs/03-quy-trinh-kham-pha-tri-thuc.md`](../../docs/03-quy-trinh-kham-pha-tri-thuc.md)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B11.
