# 5. Các bài toán khai thác dữ liệu (Data Mining Tasks)

> Kiến thức nền, chưa đối chiếu với slide của lớp. Bảng tổng quan ở [note 1](01-tong-quan-khai-thac-du-lieu.md), mục 1.3.

## 5.1. Chọn bài toán

| Câu hỏi của bạn | Bài toán |
|---|---|
| Có nhãn, nhãn là loại? | Phân lớp |
| Có nhãn, nhãn là số? | Hồi quy |
| Cái gì hay đi cùng nhau? | Luật kết hợp |
| Cái gì hay xảy ra *sau* cái gì? | Mẫu tuần tự |
| Có những nhóm tự nhiên nào? | Phân cụm |
| Điểm nào khác thường? | Phát hiện ngoại lai |

**Dự đoán** (predictive): dùng biến đã biết để đoán biến chưa biết. **Mô tả** (descriptive): tìm cấu trúc để con người hiểu dữ liệu.

## 5.2. Phân lớp

**Đầu vào:** các cặp (x, nhãn). **Đầu ra:** mô hình gán nhãn cho x mới.

| Thuật toán | Ý tưởng | Mạnh | Yếu |
|---|---|---|---|
| Cây quyết định | Chia dần theo thuộc tính | Dễ giải thích | Dễ quá khớp |
| Naive Bayes | Bayes, giả định các thuộc tính độc lập theo lớp | Nhanh, tốt với văn bản | Xác suất thường lệch |
| k-NN | Theo k hàng xóm gần nhất | Không cần huấn luyện | Dự đoán chậm, cần chuẩn hóa |
| SVM | Lề phân cách lớn nhất | Tốt ở chiều cao | Chậm khi dữ liệu lớn (kernel) |
| Random forest, boosting | Kết hợp nhiều cây | Thường mạnh trên dữ liệu bảng | Khó giải thích hơn |

**Ví dụ: chọn thuộc tính cho cây (ID3).** Bộ "play tennis" kinh điển có 14 ngày, 9 ngày chơi và 5 ngày không.

- Entropy gốc: −(9/14)log₂(9/14) − (5/14)log₂(5/14) = 0,940
- *Outlook*: nắng (2 chơi, 3 không), âm u (4, 0), mưa (3, 2). Gain = **0,247**
- *Wind*: yếu (6, 2), mạnh (3, 3). Gain = 0,048

Chọn *Outlook* trước *Wind* vì giảm entropy nhiều hơn. Information gain thiên vị thuộc tính nhiều giá trị (mã khách hàng có gain tối đa nhưng vô dụng), nên C4.5 dùng gain ratio.

**Ví dụ: đánh giá.** 10.000 giao dịch, 100 gian lận:

| | Đoán gian lận | Đoán bình thường |
|---|---|---|
| Thật sự gian lận | TP = 60 | FN = 40 |
| Thật sự bình thường | FP = 90 | TN = 9.810 |

| Chỉ số | Cách tính | Giá trị |
|---|---|---|
| Accuracy | (60 + 9.810) / 10.000 | 98,7% |
| Precision | 60 / 150 | 40% |
| Recall | 60 / 100 | 60% |
| F1 | 2 × 0,4 × 0,6 / (0,4 + 0,6) | 0,48 |

Mô hình luôn đoán "bình thường" đạt accuracy 99,0%, cao hơn mô hình này, nhưng không bắt được vụ nào. FPR chỉ 0,9% nên đường ROC trông rất đẹp trong khi 60% cảnh báo là sai. Saito và Rehmsmeier (2015) khuyên dùng đường precision–recall khi lớp mất cân bằng.

## 5.3. Hồi quy

**Đầu ra:** một số, như giá nhà hay nhu cầu tuần tới.

Ví dụ: thực tế 10, 12, 15, 20; dự đoán 11, 12, 13, 26. Sai số −1, 0, 2, −6.

| Chỉ số | Giá trị | Ý nghĩa |
|---|---|---|
| MAE | 2,25 | Sai trung bình, cùng đơn vị với y |
| RMSE | 3,20 | Phạt nặng sai số lớn (−6) |
| R² | 0,28 | So với việc luôn đoán trung bình; có thể âm trên test |

Luôn so với mốc đơn giản, ví dụ "bằng tuần trước".

## 5.4. Luật kết hợp và mẫu tuần tự

Support, confidence, lift và cách tính tay: [note 1](01-tong-quan-khai-thac-du-lieu.md), mục 1.4.

**Kết quả trên Online Retail** (19.773 giỏ, 3.900 mặt hàng, support ≥ 2%):

| X → Y | Support | Confidence | Lift |
|---|---|---|---|
| Tách Regency hồng → tách Regency xanh | 3,2% | 82,6% | 16,1 |
| Tách Regency xanh → tách Regency hồng | 3,2% | 62,4% | 16,1 |
| Đệm quỳ "Cup of Tea" → đệm quỳ "Keep Calm" | 2,8% | 72,0% | 15,6 |
| Tách Regency hồng → tách Regency hoa hồng | 3,0% | 78,2% | 14,5 |

Hai dòng đầu là cùng một cặp: lift như nhau nhưng confidence khác, nên chiều gợi ý có ý nghĩa. Ai mua tách hồng thì nên gợi ý tách xanh.

**Apriori tiết kiệm bao nhiêu?** 3.900 mặt hàng tạo ra 7.603.050 cặp. Chỉ 298 mặt hàng đạt support 2%, còn 44.253 cặp ứng viên, tức giảm khoảng 99,4%. Cuối cùng có 88 cặp phổ biến.

| Thuật toán | Cách làm |
|---|---|
| Apriori | Sinh ứng viên theo từng cỡ, quét dữ liệu nhiều lần |
| FP-Growth | Nén vào cây FP, không sinh ứng viên |
| Eclat | Lưu danh sách giao dịch theo mục rồi lấy giao |

**Mẫu tuần tự** thêm thứ tự thời gian, ví dụ mua điện thoại rồi mua ốp lưng trong 30 ngày. Thuật toán: GSP, PrefixSpan. Chi tiết và ví dụ tính tay cho cả itemset lẫn mẫu tuần tự: [note 14](14-itemset-va-mau-tuan-tu.md).

## 5.5. Phân cụm

| Thuật toán | Ý tưởng | Cần chọn | Hạn chế |
|---|---|---|---|
| k-means | Gán về tâm gần nhất, cập nhật tâm | k | Hợp cụm dạng cầu, nhạy ngoại lai |
| Phân cấp | Gộp dần, vẽ dendrogram | Cách đo khoảng cách cụm | Tốn bộ nhớ khi dữ liệu lớn |
| DBSCAN | Vùng dày đặc | eps, minPts | Khó khi mật độ các cụm khác nhau |
| GMM (EM) | Trộn phân phối chuẩn | Số thành phần | Giả định phân phối |

**k-means tính tay.** Dữ liệu 1, 2, 3, 8, 9, 10, 25; k = 2; tâm ban đầu 1 và 2.

| Vòng | Cụm A | Cụm B | Tâm mới |
|---|---|---|---|
| 1 | 1 | 2, 3, 8, 9, 10, 25 | 1 và 9,5 |
| 2 | 1, 2, 3 | 8, 9, 10, 25 | 2 và 13 |
| 3 | 1, 2, 3 | 8, 9, 10, 25 | không đổi, dừng |

Tâm cụm B là 13, không gần điểm nào, vì bị ngoại lai 25 kéo đi (không có 25 thì tâm là 9). k-means chỉ đảm bảo cực tiểu cục bộ, nên cần chạy nhiều lần với tâm khởi tạo khác nhau.

**Kết quả trên Online Retail:** RFM, log rồi z-score, k = 4. Các cột R, F, M là trung vị.

| Nhóm (tên do người viết đặt) | Số khách | R (ngày) | F (hóa đơn) | M (£) | Tỷ trọng doanh thu |
|---|---|---|---|---|---|
| Khách chủ lực | 713 | 8 | 10 | 3.723 | 65% |
| Khá, đang giảm tương tác | 1.166 | 57 | 4 | 1.345 | 24% |
| Mới hoặc mua ít gần đây | 837 | 17 | 2 | 480 | 5% |
| Gần như đã rời | 1.622 | 174,5 | 1 | 296 | 6% |

Silhouette theo k: 2 → 0,433; 3 → 0,337; 4 → 0,338; 5 → 0,316. Chỉ số ủng hộ k = 2, còn k = 4 được chọn vì cho ra các nhóm có cách chăm sóc khác nhau. Silhouette quanh 0,34 cho thấy các nhóm không tách rời rõ: đây là cách chia tiện dùng, không phải bốn "loại khách" có thật trong tự nhiên.

## 5.6. Phát hiện ngoại lai

| Loại | Ví dụ |
|---|---|
| Điểm | Một đơn hàng 80.995 sản phẩm (số lượng lớn nhất trong Online Retail) |
| Theo ngữ cảnh | 30 °C là bình thường vào mùa hè, bất thường vào mùa đông |
| Tập thể | Chuỗi nhiều giao dịch nhỏ liên tiếp trên một thẻ |

| Thuật toán | Ý tưởng |
|---|---|
| IQR, z-score | Lệch xa phân phối của một biến |
| LOF | Mật độ thấp hơn hàng xóm |
| Isolation Forest | Điểm lạ bị tách ra sau ít lần chia ngẫu nhiên |

Thường không có nhãn, nên hãy nhờ chuyên gia kiểm tra nhóm điểm bất thường cao nhất và báo cáo precision@k.

## 5.7. Các bài toán mở rộng

| Bài toán | Ví dụ |
|---|---|
| Hệ gợi ý | Gợi ý phim theo người dùng tương tự |
| Khai thác văn bản | Phân tích cảm xúc, chủ đề |
| Khai thác đồ thị và liên kết | PageRank, phát hiện cộng đồng ([note 16](16-graph-mining.md)) |
| Chuỗi thời gian | Dự báo nhu cầu |
| Luồng dữ liệu | Phát hiện thay đổi trên dữ liệu đến liên tục |

## 5.8. Đánh giá: bảng tóm tắt

| Bài toán | Chỉ số | Bẫy thường gặp |
|---|---|---|
| Phân lớp | Precision, recall, F1, PR-AUC | Dùng accuracy khi lớp lệch |
| Hồi quy | MAE, RMSE, R² | Không so với mốc đơn giản |
| Luật kết hợp | Support, confidence, lift | Chỉ xếp theo confidence |
| Phân cụm | Silhouette, ARI (khi có nhãn) | Coi cụm nào cũng là thật |
| Ngoại lai | Precision@k, PR-AUC | Tự động xóa điểm lạ |

## 5.9. Tự ôn

Mỗi tình huống là bài toán gì?

1. Đoán số xe qua trạm thu phí ngày mai.
2. Chia bài báo thành các nhóm chủ đề, chưa có nhãn.
3. Đánh dấu email là spam hoặc không.
4. Tìm các môn học sinh viên thường đăng ký cùng học kỳ.
5. Tìm máy chủ có hành vi khác hẳn các máy còn lại.

<details><summary>Đáp án</summary>

1. Hồi quy (dự báo chuỗi thời gian). 2. Phân cụm. 3. Phân lớp. 4. Luật kết hợp. 5. Phát hiện ngoại lai.

</details>

## Liên kết trong repo

- Phân lớp và hồi quy chi tiết, có thí nghiệm: [note 18](18-classification-regression.md)
- Khung chức năng, đặc trưng hóa, phân biệt, tương quan: [note 17](17-data-mining-functionalities.md)
- Quy trình đầy đủ của ví dụ Online Retail: [note 3](03-kham-pha-tri-thuc-kdd.md), mục 3.6
- Vì sao phải log trước khi phân cụm: [note 4](04-ky-thuat-tien-xu-ly.md), mục 4.7

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md): Saito 2015, Rousseeuw 1987 (silhouette), Ester 1996 (DBSCAN), Breunig 2000 (LOF), Liu 2008 (Isolation Forest), Chandola 2009.
