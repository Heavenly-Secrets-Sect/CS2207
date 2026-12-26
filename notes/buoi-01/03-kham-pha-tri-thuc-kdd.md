# 3. Khám phá tri thức (Knowledge Discovery)

> Kiến thức nền, chưa đối chiếu với slide của lớp. Đọc sau [note 1](01-tong-quan-khai-thac-du-lieu.md).

## 3.1. Từ dữ liệu đến tri thức

| Mức | Ý nghĩa | Ví dụ bán lẻ |
|---|---|---|
| Dữ liệu | Ghi nhận thô | Hóa đơn 536365, mã 85123A, số lượng 6 |
| Thông tin | Dữ liệu có ngữ cảnh | Mặt hàng này có trong 11,0% hóa đơn |
| Mẫu (pattern) | Quy luật tìm được | Khách mua tách hồng thường mua tách xanh |
| Tri thức | Mẫu đã đánh giá, dùng được | Trưng bày hai loại cạnh nhau, đo lại doanh số |

Thuật toán chỉ đưa ra **mẫu**. Mẫu thành tri thức khi đã qua đánh giá và có người hiểu nghiệp vụ diễn giải.

## 3.2. Bảy bước theo giáo trình Han

Bản hay gặp nhất trong giáo trình:

> **Làm sạch → Tích hợp → Chọn lọc → Biến đổi → Khai thác → Đánh giá mẫu → Trình bày tri thức**
>
> Cleaning → Integration → Selection → Transformation → Data mining → Pattern evaluation → Knowledge presentation

| Nhóm | Bước | Mục đích |
|---|---|---|
| Tiền xử lý | 1–4 | Có dữ liệu đúng và đúng dạng |
| Lõi | 5 | Tìm mẫu |
| Hậu xử lý | 6–7 | Giữ mẫu đáng quan tâm, giúp người dùng hiểu |

Quy trình **lặp** và **tương tác**: đánh giá không đạt thì quay lại bước trước, và con người quyết định ở nhiều chỗ. Sơ đồ, tiêu chí hoàn thành từng bước, bảng "khi nào quay lại" và mẫu cho đồ án: [`docs/03-quy-trinh-kham-pha-tri-thuc.md`](../../docs/03-quy-trinh-kham-pha-tri-thuc.md).

## 3.3. Chín bước của Fayyad

Theo Fayyad và cộng sự (1996), chi tiết hơn ở phần đặt mục tiêu và chọn mô hình. Năm giai đoạn ở note 1 là bản rút gọn của chín bước này.

| # | Bước | Câu hỏi cần trả lời |
|---|---|---|
| 1 | Hiểu lĩnh vực và mục tiêu | Ai dùng kết quả, để quyết định gì? |
| 2 | Tạo tập dữ liệu đích | Lấy bảng nào, thời gian nào, đơn vị là gì? |
| 3 | Làm sạch, tiền xử lý | Thiếu, nhiễu, trùng xử lý ra sao? |
| 4 | Rút gọn và chiếu dữ liệu | Đặc trưng nào biểu diễn được mục tiêu? |
| 5 | Chọn loại bài toán | Phân lớp, phân cụm hay luật kết hợp? |
| 6 | Phân tích thăm dò, chọn mô hình | Thuật toán, tham số nào hợp với dữ liệu? |
| 7 | Khai thác dữ liệu | Chạy và thu mẫu |
| 8 | Diễn giải mẫu | Mẫu có hợp lý không, cần quay lại bước nào? |
| 9 | Hành động | Đưa vào quyết định, kiểm tra mâu thuẫn với tri thức cũ |

Trong bản này, data mining chỉ là bước 7. Các bước trước quyết định thuật toán được nhìn thấy gì, nên lỗi ở đó không thuật toán nào sửa được.

## 3.4. So sánh KDD, SEMMA, CRISP-DM

SEMMA là quy trình của SAS: Sample, Explore, Modify, Model, Assess.

| KDD | SEMMA | CRISP-DM |
|---|---|---|
| 1. Hiểu lĩnh vực | (không có) | Hiểu nghiệp vụ |
| 2. Tạo tập đích | Sample | Hiểu dữ liệu |
| 3. Làm sạch | Explore, Modify | Hiểu và chuẩn bị dữ liệu |
| 4. Rút gọn | Modify | Chuẩn bị dữ liệu |
| 5–7. Chọn bài toán, mô hình, khai thác | Model | Mô hình hóa |
| 8. Diễn giải | Assess | Đánh giá |
| 9. Hành động | (không có) | Triển khai |

Ánh xạ này chỉ gần đúng. Với đồ án, CRISP-DM thường dễ dùng nhất vì buộc nêu mục tiêu và tiêu chí thành công từ đầu.

## 3.5. Mẫu nào đáng quan tâm?

**Thước đo khách quan** tính từ dữ liệu: support, confidence, lift, accuracy, silhouette.

**Thước đo chủ quan** dựa vào người dùng: bất ngờ so với hiểu biết sẵn có, hoặc có thể hành động.

| Mẫu | Khách quan | Chủ quan |
|---|---|---|
| "Mang thai → nữ" | Confidence 100% | Vô ích, ai cũng biết |
| "Mua đĩa giấy → mua ly giấy cùng bộ" | Lift cao | Dễ đoán, vẫn dùng được để bán combo |
| "Khách mua đều bỗng ngừng 60 ngày" | Phải đo | Đáng quan tâm nếu còn kịp liên hệ |

Geng và Hamilton (2006) tổng hợp nhiều thước đo và cách chọn.

## 3.6. Ví dụ đầy đủ: Online Retail

Bộ dữ liệu UCI: giao dịch của một nhà bán lẻ trực tuyến ở Anh, từ 01/12/2010 đến 09/12/2011. Số liệu tạo bằng [`code/online_retail.py`](code/online_retail.py).

**Bước 1. Mục tiêu.** (a) Tìm mặt hàng để bán combo. (b) Chia nhóm khách để chăm sóc.

**Bước 2. Tập đích.** 541.909 dòng, 8 cột. Mỗi dòng là một mặt hàng trong một hóa đơn, **không phải** một hóa đơn hay một khách.

**Bước 3. Làm sạch.**

| Thao tác | Số dòng còn lại | Đã bỏ |
|---|---|---|
| Dữ liệu gốc | 541.909 | |
| Bỏ dòng trùng hoàn toàn | 536.641 | 5.268 |
| Bỏ hóa đơn hủy (mã bắt đầu bằng "C") | 527.390 | 9.251 |
| Bỏ số lượng hoặc đơn giá ≤ 0 | 524.878 | 2.512 |

`CustomerID` thiếu 135.080 dòng (24,9%). Mục tiêu (a) chỉ cần mã hóa đơn nên **giữ** các dòng này; mục tiêu (b) cần biết khách nên phải bỏ. Cùng một lỗi dữ liệu, cách xử lý tùy vào mục tiêu.

**Bước 4. Biến đổi.** (a) Gom thành 19.773 giỏ hàng. (b) Gom thành 4.338 khách với ba đặc trưng RFM: số ngày từ lần mua cuối (R), số hóa đơn (F), tổng tiền (M).

**Bước 5–7. Khai thác.** (a) Luật kết hợp, support tối thiểu 2%. (b) k-means. Kết quả chi tiết ở [note 5](05-cac-bai-toan-khai-thac.md), mục 5.4 và 5.5.

**Bước 8. Diễn giải.**

- (a) Luật mạnh nhất là các tách trà cùng dòng "Regency" khác màu: lift 16,1. Nhiều khả năng khách mua theo bộ.
- (b) Với 4 cụm, nhóm tốt nhất gồm 713 khách (16%) nhưng chiếm 65% doanh thu.

**Bước 9. Hành động.** Thử bán bộ tách nhiều màu; ưu tiên giữ nhóm 713 khách. Cần thử nghiệm A/B để biết combo có thực sự tăng doanh số, vì dữ liệu này chỉ cho thấy tương quan.

**Hạn chế:** một công ty, khoảng một năm, 91% số dòng là khách ở Anh. Không nên suy rộng.

## 3.7. Tự ôn

1. Vì sao "accuracy cao" chưa đủ để gọi là tri thức?
2. Nếu bước 8 của Fayyad (diễn giải) cho kết quả vô lý, nên quay lại bước nào?
3. Kể 7 bước của Han theo thứ tự. Bước nào là tiền xử lý?

<details><summary>Đáp án</summary>

1. Mẫu còn phải mới, hữu ích và hiểu được. Accuracy cao cũng có thể do rò rỉ hoặc mất cân bằng lớp.
2. Tùy nguyên nhân. Thường kiểm tra bước 2–4 của Fayyad (dữ liệu, đặc trưng) trước khi đổi thuật toán.
3. Làm sạch, tích hợp, chọn lọc, biến đổi, khai thác, đánh giá mẫu, trình bày tri thức. Bốn bước đầu là tiền xử lý.

</details>

## Liên kết trong repo

- Tài liệu tra cứu về quy trình: [`docs/03-quy-trinh-kham-pha-tri-thuc.md`](../../docs/03-quy-trinh-kham-pha-tri-thuc.md)
- CRISP-DM từng giai đoạn: [note 1](01-tong-quan-khai-thac-du-lieu.md), mục 1.2
- Kỹ thuật cho bước 3–4: [note 4](04-ky-thuat-tien-xu-ly.md)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md): Fayyad 1996, Geng 2006, Chen 2012 (phân tích RFM trên một nhà bán lẻ trực tuyến).
