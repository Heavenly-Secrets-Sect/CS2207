# 15. Phương pháp luận khai thác dữ liệu (mining methodology)

> Kiến thức nền, chưa đối chiếu với slide của lớp. Phần A tóm lược và diễn giải nhóm vấn đề "Mining methodology" trong giáo trình Han; phần B bổ sung cách thiết kế thí nghiệm cho đồ án.

## 15.1. Ý chính

"Mining methodology" có thể hiểu theo hai nghĩa:

| Nghĩa | Câu hỏi | Ở đâu trong note |
|---|---|---|
| **A. Trong giáo trình Han** | Phương pháp khai thác phải giải quyết được những vấn đề gì? | 15.2–15.5 |
| **B. Trong một nghiên cứu** | Làm sao để kết quả của mình đáng tin? | 15.6–15.8 |

Đừng nhầm với **quy trình** (KDD, CRISP-DM): quy trình nói *làm bước nào trước*, phương pháp luận nói *làm mỗi bước thế nào cho đúng, và vì sao*. Quy trình xem [`docs/03`](../../docs/03-quy-trinh-kham-pha-tri-thuc.md).

---

**PHẦN A. Các vấn đề về phương pháp khai thác**

## 15.2. Sáu vấn đề

Giáo trình Han xếp các vấn đề lớn của data mining thành năm nhóm: **phương pháp khai thác**, tương tác người dùng, hiệu quả và khả năng mở rộng, sự đa dạng của kiểu dữ liệu, tác động xã hội. Riêng nhóm phương pháp khai thác gồm:

| # | Vấn đề | Nghĩa | Ví dụ bán lẻ | Xem thêm |
|---|---|---|---|---|
| 1 | Nhiều loại tri thức | Cùng một dữ liệu, mỗi bài toán cần một phương pháp | Luật mua kèm, nhóm khách, dự đoán rời bỏ | [Note 5](05-cac-bai-toan-khai-thac.md) |
| 2 | Không gian nhiều chiều | Tìm mẫu theo nhiều tổ hợp chiều và nhiều mức chi tiết | Theo tháng × vùng × nhóm hàng | 15.3 |
| 3 | Liên ngành | Mượn phương pháp từ lĩnh vực khác | Xử lý ngôn ngữ cho đánh giá sản phẩm, OCR cho hóa đơn giấy | [Note 6](06-ocr-htr-htg.md) |
| 4 | Dữ liệu có liên kết | Tri thức ở nguồn này giúp khai thác nguồn kia | Nối khách – đơn – sản phẩm – đánh giá thành đồ thị | Topic đồ thị ở [`papers/`](../../papers/README.md) |
| 5 | Bất định, nhiễu, thiếu | Dữ liệu xấu sinh mẫu sai | Thiếu mã khách, nhãn sai | [Note 4](04-ky-thuat-tien-xu-ly.md), [note 9](09-data-centric-ai.md) |
| 6 | Đánh giá mẫu và khai thác có định hướng | Không phải mẫu nào cũng đáng quan tâm; dùng thước đo và ràng buộc để dẫn đường | Chỉ tìm combo dưới 100.000 đồng | 15.4, 15.5 |

## 15.3. Khai thác trong không gian nhiều chiều

Mẫu có thể ẩn ở một mức chi tiết mà ta không nhìn.

- **Nhiều mức**: "sữa → bánh mì" có thể phổ biến, còn "sữa tươi hãng X 1 lít → bánh mì gối hãng Y" thì quá hiếm. Mức thấp thường cần `minsup` nhỏ hơn.
- **Nhiều chiều**: luật có thể gồm cả thuộc tính của khách, ví dụ *tuổi 20–29 và là sinh viên → mua laptop*.

**Nghịch lý Simpson:** kết luận ở mức gộp có thể ngược với từng nhóm. Tỷ lệ mua sau khi gửi hai loại email:

| | Email A | Email B |
|---|---|---|
| Khách mới | 10/100 = 10% | 108/900 = **12%** |
| Khách quen | 360/900 = 40% | 45/100 = **45%** |
| **Gộp** | 370/1.000 = **37%** | 153/1.000 = 15,3% |

B tốt hơn ở **cả hai** nhóm, nhưng gộp lại thì A có vẻ hơn hẳn, vì A được gửi chủ yếu cho khách quen, vốn dễ mua. Luôn xem lại kết quả theo các chiều quan trọng.

## 15.4. Đánh giá mẫu

Thuật toán có thể trả về hàng nghìn mẫu. Lọc theo ba lớp:

1. **Khách quan**: support, confidence, lift.
2. **Thống kê**: mẫu có thể chỉ do ngẫu nhiên không?
3. **Chủ quan**: có mới, có bất ngờ, có làm được gì không? ([Note 3](03-kham-pha-tri-thuc-kdd.md), mục 3.5.)

**Hiệu chỉnh khi kiểm định nhiều mẫu.** Giả sử có 5 luật với p-value đã xếp tăng dần, α = 0,05:

| Hạng i | p-value | Không hiệu chỉnh (≤ 0,05) | Bonferroni (≤ 0,05/5 = 0,01) | Benjamini–Hochberg (ngưỡng i × 0,05/5) |
|---|---|---|---|---|
| 1 | 0,001 | giữ | giữ | 0,01: giữ |
| 2 | 0,012 | giữ | bỏ | 0,02: giữ |
| 3 | 0,028 | giữ | bỏ | 0,03: giữ |
| 4 | 0,045 | giữ | bỏ | 0,04: bỏ |
| 5 | 0,300 | bỏ | bỏ | 0,05: bỏ |
| **Giữ lại** | | 4 | 1 | 3 |

- **Bonferroni** hạn chế khả năng có *dù chỉ một* phát hiện sai. Chặt, dễ bỏ sót.
- **Benjamini–Hochberg** giữ hạng lớn nhất còn đạt ngưỡng và mọi hạng trước nó, để kiểm soát *tỷ lệ kỳ vọng* phát hiện sai trong số được giữ. Hợp với khám phá.
- Phải chia cho số mẫu **đã xét**, không phải số mẫu còn lại sau khi lọc.

Cách đơn giản hơn (Webb, 2007 có phân tích): tìm mẫu trên một nửa dữ liệu, kiểm định trên nửa còn lại. Khi đó chỉ cần hiệu chỉnh theo số mẫu mang sang kiểm định.

## 15.5. Khai thác có ràng buộc

Người dùng thường biết mình cần gì. Thay vì tìm hết rồi lọc, đưa ràng buộc **vào trong** thuật toán để tỉa sớm. Tỉa được hay không tùy loại ràng buộc.

Dùng lại 8 tập phổ biến ở [note 14](14-itemset-va-mau-tuan-tu.md), mục 14.3. Giá giả định (nghìn đồng): bánh mì 15, sữa 30, bia 90, tã 200.

| Loại | Tính chất | Ví dụ | Tận dụng |
|---|---|---|---|
| **Phản đơn điệu** (anti-monotone) | Đã vi phạm thì mọi tập cha cũng vi phạm | tổng giá ≤ 100 | Tỉa ngay, giống `minsup` |
| **Đơn điệu** (monotone) | Đã thỏa thì mọi tập cha cũng thỏa | tổng giá ≥ 200 | Thỏa rồi thì khỏi kiểm tra lại; **không** được tỉa khi chưa thỏa |
| **Súc tích** (succinct) | Biết trước tập nào thỏa chỉ từ danh sách mục | phải chứa mục giá ≥ 150 | Chỉ sinh các tập thỏa |
| **Chuyển đổi được** (convertible) | Trở thành một trong hai loại đầu nếu xếp mục theo thứ tự thích hợp | giá trung bình ≥ 100 | Xếp giá giảm dần rồi tỉa theo tiền tố |

**Ví dụ 1, tổng giá ≤ 100.** Tã (200) vi phạm ngay ở vòng 1 nên bỏ. Vòng 2 còn 3 cặp ứng viên thay vì 6. Kết quả: {bánh mì}, {sữa}, {bia}, {bánh mì, sữa}.

**Ví dụ 2, tổng giá ≥ 200.** {bia} = 90 chưa thỏa, nhưng {tã, bia} = 290 thì thỏa. Nếu tỉa {bia} khỏi tìm kiếm là mất kết quả đúng.

**Ví dụ 3, giá trung bình ≥ 100.** {bia} = 90 không thỏa nhưng {tã, bia} = 145 lại thỏa, nên không phản đơn điệu. Xếp giá giảm dần (tã, bia, sữa, bánh mì) và chỉ nối thêm mục rẻ hơn, thì trung bình chỉ có thể giảm. Tiền tố nào đã dưới 100 là dừng được.

---

**PHẦN B. Phương pháp luận cho đồ án**

## 15.6. Từ câu hỏi đến kết luận

| Bước | Phải viết ra được | Lỗi thường gặp |
|---|---|---|
| 1. Câu hỏi | Một câu có thể trả lời "đúng" hoặc "sai" | "Ứng dụng AI vào bán lẻ" |
| 2. Giả thuyết | X tốt hơn Y, theo thước đo Z, trên dữ liệu D | Nghĩ ra sau khi thấy kết quả |
| 3. Dữ liệu | Nguồn, đơn vị một dòng, cách chia | Chia ngẫu nhiên dữ liệu có thời gian |
| 4. Mốc so sánh | Mốc đơn giản **và** phương pháp mạnh đã có | Chỉ so với mốc yếu |
| 5. Thước đo | Chọn trước khi chạy, gắn với mục tiêu | Chạy nhiều thước đo, báo cái đẹp nhất |
| 6. Thí nghiệm | Lặp nhiều lần, ghi trung bình và độ lệch chuẩn | Chạy một lần với một seed |
| 7. Phân tích | Ablation, phân tích lỗi | Chỉ có một bảng điểm |
| 8. Kết luận | Đúng phạm vi đã thử, có giới hạn | Suy rộng từ một bộ dữ liệu |

**Ablation**: bỏ từng thành phần của phương pháp để biết phần nào thật sự có ích.

## 15.7. Chia dữ liệu và so sánh công bằng

| Tình huống | Cách chia |
|---|---|
| Mẫu độc lập, đủ nhiều | Train / validation / test |
| Ít dữ liệu | k-fold cross-validation |
| Lớp mất cân bằng | Chia phân tầng (stratified) |
| Có thời gian | Train ở quá khứ, test ở tương lai |
| Nhiều dòng cùng một khách | Chia theo khách (group split) |
| Vừa chỉnh tham số vừa đánh giá | Nested cross-validation, hoặc giữ riêng một tập test |

Nguyên tắc: **tập test chỉ dùng một lần, ở cuối**. Mọi bước học từ dữ liệu (chuẩn hóa, chọn đặc trưng, điền giá trị thiếu) chỉ được fit trên train ([note 2](02-du-lieu-va-tien-xu-ly.md), mục 2.5).

**So sánh công bằng:** cùng cách chia, cùng tiền xử lý, và cùng công sức chỉnh tham số cho mọi phương pháp.

**Kiểm định thống kê:**

| So sánh | Kiểm định thường dùng |
|---|---|
| 2 mô hình phân lớp, 1 tập test | McNemar |
| 2 mô hình, nhiều bộ dữ liệu | Wilcoxon signed-rank |
| Từ 3 mô hình, nhiều bộ dữ liệu | Friedman, rồi so từng cặp có hiệu chỉnh |

Các lần chạy k-fold dùng chung phần lớn dữ liệu train nên không độc lập; t-test ghép cặp thông thường dễ báo khác biệt giả (Dietterich, 1998). Ngoài p-value, luôn báo **chênh lệch bao nhiêu**: khác biệt có ý nghĩa thống kê vẫn có thể quá nhỏ để dùng.

**Bài toán không có nhãn** thì đánh giá khác: phân cụm dùng silhouette, độ ổn định khi lấy mẫu lại và ý kiến chuyên gia; luật kết hợp dùng dữ liệu giữ riêng và kiểm định như mục 15.4.

## 15.8. Viết vào báo cáo 4 trang

Theo yêu cầu đã ghi ở [note 0](00-ghi-chep-tren-lop.md): intro, problem, method, experiment, conclusion, phân công.

| Phần | Nội dung về phương pháp luận |
|---|---|
| Problem | Câu hỏi, giả thuyết, đầu vào và đầu ra |
| Method | Vì sao chọn phương pháp này, khác gì mốc so sánh |
| Experiment | Dữ liệu, cách chia, thước đo, số lần lặp, bảng kết quả, ablation |
| Conclusion | Trả lời lại câu hỏi, nêu giới hạn |

**Checklist trước khi nộp:**

- [ ] Câu hỏi và thước đo được chốt trước khi chạy.
- [ ] Có mốc đơn giản và ít nhất một phương pháp đã công bố.
- [ ] Không rò rỉ dữ liệu; test chỉ dùng ở cuối.
- [ ] Kết quả có trung bình ± độ lệch chuẩn.
- [ ] Đã xem kết quả theo từng nhóm quan trọng (tránh Simpson).
- [ ] Kết quả xấu cũng được báo cáo.
- [ ] Người khác chạy lại được: mã, seed, phiên bản thư viện, nguồn dữ liệu.

**Gắn với ba ứng dụng demo:** cả ba nên dùng chung cách chia, mốc so sánh và cách báo cáo, chỉ đổi dữ liệu hoặc mục tiêu.

## 15.9. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), chọn theo **tiêu đề**, cần đọc bài trước khi trích dẫn.

| Paper | Năm | Track |
|---|---|---|
| [Discovering Significant Patterns under Sequential False Discovery Control](https://doi.org/10.1145/3534678.3539398) | 2022 | Nghiên cứu |
| [From Variability to Stability: Advancing RecSys Benchmarking Practices](https://doi.org/10.1145/3637528.3671655) | 2024 | Ứng dụng |
| [ERASE: Benchmarking Feature Selection Methods for Deep Recommender Systems](https://doi.org/10.1145/3637528.3671571) | 2024 | Ứng dụng |
| [EBES: Easy Benchmarking for Event Sequences](https://doi.org/10.1145/3711896.3737428) | 2025 | Nghiên cứu |
| [DCA-Bench: A Benchmark for Dataset Curation Agents](https://doi.org/10.1145/3711896.3737422) | 2025 | Nghiên cứu |
| [Non-overlapped Frequency based Episode Significance under Markov Null Models](https://doi.org/10.1145/3770854.3780274) | 2026 | Nghiên cứu |

## 15.10. Tự kiểm tra

1. Ràng buộc "giá cao nhất trong tập ≤ 50" là phản đơn điệu hay đơn điệu?
2. Thử 200 luật ở α = 0,05 và tất cả đều chỉ do ngẫu nhiên. Trung bình có bao nhiêu luật "có ý nghĩa"? Ngưỡng Bonferroni là bao nhiêu?
3. Dự đoán doanh số tháng sau mà chia train/test ngẫu nhiên thì sai ở đâu?
4. Mô hình mới hơn mốc 0,3 điểm sau một lần chạy. Kết luận được chưa?

<details>
<summary>Đáp án</summary>

1. Phản đơn điệu. Đã có mục giá trên 50 thì thêm mục nào cũng vẫn vi phạm.
2. 200 × 0,05 = 10 luật. Ngưỡng Bonferroni: 0,05/200 = 0,00025.
3. Mô hình được học từ tương lai để đoán quá khứ, nên điểm test cao giả. Cần chia theo thời gian.
4. Chưa. Cần lặp với nhiều seed hoặc cách chia, xem độ lệch chuẩn và kiểm định.

</details>

## Liên kết trong repo

- Quy trình và mẫu đồ án: [`docs/03-quy-trinh-kham-pha-tri-thuc.md`](../../docs/03-quy-trinh-kham-pha-tri-thuc.md)
- Các bài toán và thước đo: [note 5](05-cac-bai-toan-khai-thac.md)
- Itemset và mẫu tuần tự: [note 14](14-itemset-va-mau-tuan-tu.md)
- Cải thiện mô hình hay dữ liệu: [note 8](08-model-centric-ai.md), [note 9](09-data-centric-ai.md)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B9.
