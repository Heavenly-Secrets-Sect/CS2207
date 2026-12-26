# 1. Tổng quan khai thác dữ liệu

> Kiến thức nền, chưa đối chiếu với slide của lớp.

## 1.1. Khái niệm

**Khai thác dữ liệu** (data mining) là việc tìm các mẫu có ích trong dữ liệu lớn. Fayyad và cộng sự (1996) yêu cầu mẫu tìm được phải *hợp lệ* (đúng trên dữ liệu mới), *mới*, *có thể hữu ích* và *hiểu được*.

Theo cách dùng của bài báo này, **KDD** (knowledge discovery in databases) là toàn bộ quy trình, còn data mining là một bước trong đó. Ngày nay hai từ thường được dùng thay nhau.

| Lĩnh vực | Câu hỏi điển hình | Ví dụ bán lẻ |
|---|---|---|
| Truy vấn, OLAP | Điều gì đã xảy ra? | Doanh thu tháng 11 theo cửa hàng |
| Thống kê suy diễn | Giả thuyết có được dữ liệu ủng hộ không? | Khuyến mãi có làm tăng doanh thu không? |
| Học máy | Dự đoán tốt đến đâu trên dữ liệu mới? | Khách nào sắp rời bỏ? |
| Khai thác dữ liệu | Có mẫu nào đáng chú ý mà ta chưa biết? | Những món nào hay được mua cùng nhau? |

Ranh giới này không cứng: khai thác dữ liệu dùng công cụ của cả ba lĩnh vực còn lại.

## 1.2. Quy trình

**KDD:** chọn dữ liệu → tiền xử lý → biến đổi → khai thác → diễn giải và đánh giá. Quy trình có vòng lặp, kết quả ở bước sau thường buộc quay lại bước trước.

**CRISP-DM** thêm phần nghiệp vụ và triển khai:

| Giai đoạn | Việc chính | Ví dụ: dự đoán khách rời bỏ |
|---|---|---|
| 1. Hiểu nghiệp vụ | Mục tiêu, tiêu chí thành công | Giữ chân khách với ngân sách gọi 500 khách/tháng |
| 2. Hiểu dữ liệu | Thu thập, khám phá, kiểm tra chất lượng | Lịch sử giao dịch, khiếu nại |
| 3. Chuẩn bị dữ liệu | Làm sạch, tạo đặc trưng | Số ngày từ lần mua cuối |
| 4. Mô hình hóa | Chọn thuật toán, tinh chỉnh | Cây quyết định, hồi quy logistic |
| 5. Đánh giá | So với mục tiêu nghiệp vụ | Precision trong 500 khách có điểm cao nhất |
| 6. Triển khai | Đưa vào dùng, giám sát | Danh sách gọi hằng tháng |

Điểm dễ sai: chọn metric ở giai đoạn 5 mà không nhìn lại giai đoạn 1. Trong ví dụ trên, chỉ gọi được 500 khách nên precision ở nhóm đầu quan trọng hơn accuracy toàn tập.

## 1.3. Các bài toán

| Bài toán | Nhóm | Đầu ra | Thuật toán tiêu biểu |
|---|---|---|---|
| Phân lớp | Dự đoán | Nhãn rời rạc | Cây quyết định, Naive Bayes, SVM, k-NN |
| Hồi quy | Dự đoán | Giá trị số | Hồi quy tuyến tính, cây hồi quy |
| Mẫu phổ biến, luật kết hợp | Mô tả | Tập mục, luật X → Y | Apriori, FP-Growth |
| Phân cụm | Mô tả | Các nhóm | k-means, phân cấp, DBSCAN |
| Phát hiện ngoại lai | Mô tả hoặc dự đoán | Điểm bất thường | LOF, Isolation Forest |

Wu và cộng sự (2008) liệt kê 10 thuật toán có ảnh hưởng: C4.5, k-means, SVM, Apriori, EM, PageRank, AdaBoost, k-NN, Naive Bayes, CART.

## 1.4. Ví dụ tính tay: luật kết hợp

| Giao dịch | Mục |
|---|---|
| 1 | bánh mì, sữa |
| 2 | bánh mì, tã, bia, trứng |
| 3 | sữa, tã, bia, cola |
| 4 | bánh mì, sữa, tã, bia |
| 5 | bánh mì, sữa, tã, cola |

- support(X → Y) = tỷ lệ giao dịch chứa cả X và Y
- confidence(X → Y) = support(X ∪ Y) / support(X)
- lift(X → Y) = confidence(X → Y) / support(Y)

| Luật | Support | Confidence | Lift |
|---|---|---|---|
| tã → bia | 3/5 = 0,6 | 3/4 = 0,75 | 0,75 / 0,6 = **1,25** |
| bánh mì → sữa | 3/5 = 0,6 | 3/4 = 0,75 | 0,75 / 0,8 = **0,94** |

Hai luật có cùng support và confidence, nhưng chỉ luật đầu có lift > 1. Sữa vốn đã có trong 80% giao dịch, nên biết khách mua bánh mì lại làm khả năng mua sữa giảm nhẹ. Vì vậy không nên xếp hạng luật chỉ bằng confidence. Với 5 giao dịch, các con số này chỉ để minh họa cách tính.

**Nguyên lý Apriori:** mọi tập con của một tập phổ biến đều phổ biến. Suy ra, nếu một tập không phổ biến thì mọi tập chứa nó cũng không phổ biến và có thể loại ngay. Với ngưỡng 3 giao dịch, `trứng` và `cola` bị loại từ vòng 1; còn 4 tập phổ biến cỡ 1, 4 tập cỡ 2 và không có tập cỡ 3.

## 1.5. Những cách hiểu sai kết quả

- **Tương quan không phải nhân quả.** Luật tã → bia không cho biết giảm giá tã có làm tăng doanh số bia.
- **Tìm nhiều thì sẽ thấy mẫu ngẫu nhiên.** Kiểm định 1.000 giả thuyết đều sai ở mức 0,05 vẫn cho trung bình 50 kết quả "có ý nghĩa". Cần hiệu chỉnh đa kiểm định hoặc kiểm tra trên dữ liệu giữ riêng.
- **Lớp mất cân bằng.** Nếu 1% giao dịch là gian lận, mô hình luôn đoán "bình thường" đạt accuracy 99% nhưng vô dụng.
- **Dữ liệu cá nhân.** Bỏ tên chưa đủ để ẩn danh, vì tổ hợp thuộc tính như ngày sinh và địa chỉ vẫn có thể nhận diện một người.

## 1.6. Tự ôn

1. Tính lift của luật bia → tã. So với tã → bia, có gì đáng chú ý?
2. Siêu thị muốn chia khách thành nhóm để làm khuyến mãi, chưa có nhãn. Đây là bài toán gì?

<details><summary>Đáp án</summary>

1. Confidence = 3/3 = 1, support(tã) = 0,8, lift = 1,25. Lift đối xứng, confidence thì không.
2. Phân cụm.

</details>

## Liên kết trong repo

- Dữ liệu và tiền xử lý: [`02-du-lieu-va-tien-xu-ly.md`](02-du-lieu-va-tien-xu-ly.md)
- Đào sâu quy trình KDD: [`03-kham-pha-tri-thuc-kdd.md`](03-kham-pha-tri-thuc-kdd.md)
- Đào sâu từng bài toán: [`05-cac-bai-toan-khai-thac.md`](05-cac-bai-toan-khai-thac.md)

## Tài liệu bổ sung

Chi tiết ở [`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md): Fayyad 1996 (định nghĩa KDD), Martínez-Plumed 2021 (CRISP-DM còn phù hợp không), Wu 2008 (10 thuật toán), Han 2000 (FP-Growth).
