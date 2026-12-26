# Quy trình khám phá tri thức (Process of Knowledge Discovery)

Tài liệu tra cứu và mẫu áp dụng cho đồ án. Bản học nhanh ở [note 3 của buổi 1](../notes/buoi-01/03-kham-pha-tri-thuc-kdd.md). Nội dung theo giáo trình và bài báo, chưa đối chiếu với slide của lớp.

## 1. Toàn cảnh

```mermaid
flowchart LR
    A[(Nguồn dữ liệu)] --> B[1. Làm sạch]
    B --> C[2. Tích hợp]
    C --> D[(Kho dữ liệu)]
    D --> E[3. Chọn lọc]
    E --> F[4. Biến đổi]
    F --> G[5. Khai thác]
    G --> H[6. Đánh giá mẫu]
    H --> I[7. Trình bày tri thức]
    I --> K((Quyết định))
    H -. mẫu vô ích .-> G
    H -. dữ liệu sai .-> B
    H -. thiếu đặc trưng .-> F
    K -. câu hỏi mới .-> E
```

Hai tính chất chính (Fayyad 1996): quy trình **lặp** (có thể quay lại bất kỳ bước nào) và **tương tác** (nhiều quyết định do con người đưa ra).

## 2. Bảy bước theo giáo trình Han

| # | Bước | Việc làm | Sản phẩm | Xong khi |
|---|---|---|---|---|
| 1 | **Data cleaning** (làm sạch) | Xử lý thiếu, nhiễu, trùng, mâu thuẫn | Dữ liệu sạch, nhật ký số dòng bỏ | Giải thích được mọi dòng bị bỏ |
| 2 | **Data integration** (tích hợp) | Ghép nguồn, khớp khóa, thống nhất đơn vị | Bảng hợp nhất hoặc kho dữ liệu | Số dòng sau khi ghép đúng như dự kiến |
| 3 | **Data selection** (chọn lọc) | Lấy phần liên quan đến câu hỏi | Tập dữ liệu đích | Mỗi cột có lý do giữ lại |
| 4 | **Data transformation** (biến đổi) | Tổng hợp, chuẩn hóa, tạo đặc trưng | Dữ liệu sẵn sàng cho thuật toán | Đúng định dạng đầu vào, không rò rỉ |
| 5 | **Data mining** (khai thác) | Chạy thuật toán tìm mẫu | Mô hình, luật, cụm | Có kết quả so với mốc đơn giản |
| 6 | **Pattern evaluation** (đánh giá mẫu) | Lọc mẫu thực sự đáng quan tâm | Danh sách mẫu đã kiểm chứng | Đúng trên dữ liệu giữ riêng |
| 7 | **Knowledge presentation** (trình bày) | Trực quan hóa, giải thích | Báo cáo, dashboard, demo | Người dùng ra được quyết định |

- Bước 1–4 đều là **tiền xử lý**; bước 5 là lõi; bước 6–7 biến mẫu thành tri thức.
- Thứ tự bước 1–4 không cứng. Nhiều dự án chọn lọc trước để đỡ phải làm sạch dữ liệu không dùng.
- Cách chọn phép biến đổi ở bước 4: [note 7](../notes/buoi-01/07-phep-bien-doi-va-phan-phoi-chuan.md).
- Kết quả chưa đạt thì sửa mô hình (bước 5) hay sửa dữ liệu (bước 1–4): [note 8](../notes/buoi-01/08-model-centric-ai.md). Cách sửa dữ liệu có hệ thống: [note 9](../notes/buoi-01/09-data-centric-ai.md).
- Khi có học có giám sát, phải **chia train/test trước** mọi bước cần `fit`; xem [note 4](../notes/buoi-01/04-ky-thuat-tien-xu-ly.md), mục 4.1.

## 3. So sánh các mô hình quy trình

| Han (7 bước) | Fayyad 1996 (9 bước) | CRISP-DM (6 giai đoạn) |
|---|---|---|
| (không nêu riêng) | 1. Hiểu lĩnh vực và mục tiêu | Hiểu nghiệp vụ |
| 3. Chọn lọc | 2. Tạo tập dữ liệu đích | Hiểu dữ liệu, chuẩn bị dữ liệu |
| 1. Làm sạch, 2. Tích hợp | 3. Làm sạch, tiền xử lý | Chuẩn bị dữ liệu |
| 4. Biến đổi | 4. Rút gọn và chiếu | Chuẩn bị dữ liệu |
| 5. Khai thác | 5. Chọn bài toán; 6. Chọn mô hình; 7. Khai thác | Mô hình hóa |
| 6. Đánh giá mẫu | 8. Diễn giải | Đánh giá |
| 7. Trình bày | 9. Hành động | Triển khai |

Ánh xạ chỉ gần đúng.

| Khi cần | Nên dùng |
|---|---|
| Trả lời câu hỏi lý thuyết, vẽ sơ đồ | 7 bước của Han |
| Phân tích sâu từng quyết định | 9 bước của Fayyad |
| Làm đồ án, dự án có người dùng | CRISP-DM, vì có mục tiêu và triển khai |

Kurgan và Musilek (2006), Mariscal và cộng sự (2010) khảo sát nhiều mô hình quy trình khác.

## 4. Khi nào phải quay lại?

| Dấu hiệu | Nguyên nhân thường gặp | Quay lại |
|---|---|---|
| Kết quả tốt bất thường | Rò rỉ dữ liệu | Chọn lọc, biến đổi |
| Train tốt, test kém | Quá khớp, hoặc train và test khác phân phối | Khai thác, chọn lọc |
| Train cũng kém | Thiếu đặc trưng, mô hình quá đơn giản | Biến đổi, khai thác |
| Quá nhiều luật | Ngưỡng support thấp | Khai thác |
| Luật toàn điều hiển nhiên | Thiếu thước đo chủ quan | Đánh giá mẫu |
| Một cụm chứa gần hết dữ liệu | Ngoại lai, chưa biến đổi log | Làm sạch, biến đổi |
| Người dùng không biết làm gì với kết quả | Mục tiêu chưa rõ | Hiểu nghiệp vụ |

## 5. Bảy bước trên Online Retail

Số liệu tạo bằng [`online_retail.py`](../notes/buoi-01/code/online_retail.py).

| Bước | Đã làm | Kết quả |
|---|---|---|
| Mục tiêu | Tìm combo sản phẩm và phân nhóm khách | |
| 1. Làm sạch | Bỏ dòng trùng, hóa đơn hủy, số lượng hoặc giá ≤ 0 | 541.909 → 524.878 dòng |
| 2. Tích hợp | Không cần, chỉ có một nguồn | |
| 3. Chọn lọc | Luật: chỉ mã sản phẩm bắt đầu bằng 5 chữ số. Phân nhóm: chỉ dòng có `CustomerID` | 19.773 giỏ; 4.338 khách |
| 4. Biến đổi | Gom thành giỏ hàng; tính RFM, log, z-score | Hai bảng đầu vào |
| 5. Khai thác | Apriori (support ≥ 2%); k-means (k = 4) | 88 cặp phổ biến; 4 nhóm khách |
| 6. Đánh giá | Lift; silhouette | Lift cao nhất 16,1; silhouette 0,338 |
| 7. Trình bày | Bảng luật, bảng nhóm khách | Nhóm 713 khách chiếm 65% doanh thu |

**Một lần quay lại:** phân cụm khi chưa log cho silhouette 0,896 nhưng chỉ tách 26 khách rất lớn khỏi 4.312 khách còn lại. Bước 6 phát hiện kết quả vô ích, phải trở về bước 4 để thêm log.

**Còn thiếu:** luật chưa được kiểm trên giai đoạn giữ riêng. Muốn hoàn chỉnh, nên tìm luật trên các tháng đầu rồi đo lại lift trên các tháng cuối.

## 6. Mẫu cho đồ án

Mỗi ứng dụng demo điền một bảng (lớp yêu cầu tối thiểu 3 ứng dụng):

| Mục | Điền |
|---|---|
| Người dùng và quyết định cần hỗ trợ | |
| Loại bài toán | |
| Nguồn dữ liệu, giấy phép | |
| Mỗi dòng đại diện cho cái gì | |
| Các bước làm sạch, số dòng trước và sau | |
| Đặc trưng, cách chia dữ liệu | |
| Thuật toán của paper và mốc so sánh | |
| Chỉ số đánh giá, lý do chọn | |
| Kết quả và một ví dụ sai | |
| Hạn chế | |

**Nối với báo cáo 4 trang:**

| Phần báo cáo | Lấy từ bước |
|---|---|
| Introduction | Mục tiêu, người dùng |
| Problem | Loại bài toán, đầu vào, đầu ra |
| Method | Biến đổi, khai thác |
| Experiment | Làm sạch, chọn lọc, đánh giá |
| Conclusion | Diễn giải, hạn chế |
| Assigned task | Phân công theo từng bước ở trên |

## 7. Sai lầm thường gặp

- Chạy thuật toán trước rồi mới nghĩ câu hỏi.
- Không ghi lại đã bỏ bao nhiêu dòng và vì sao.
- Đánh giá trên chính dữ liệu dùng để tìm mẫu.
- Chọn chỉ số cao nhất thay vì kết quả hữu ích nhất.
- Kết luận nhân quả từ dữ liệu quan sát.
- Dừng ở bước 5: có mô hình nhưng không ai dùng được.

## 8. Quy trình KDD ngày nay

Một số bài KDD 2026 nghiên cứu cách tự động hóa chính quy trình này. Mô tả dưới đây chỉ dựa trên tiêu đề, chưa đọc toàn văn.

| Bước | Bài |
|---|---|
| Chuẩn bị dữ liệu tự động | [DAGPipe](https://doi.org/10.1145/3770855.3817984) |
| Agent làm khoa học dữ liệu | [EvoDS](https://doi.org/10.1145/3770855.3818002) |

Tự động hóa giúp thử nhanh hơn, nhưng việc đặt mục tiêu, kiểm tra rò rỉ và đánh giá mẫu có hữu ích không vẫn cần con người chịu trách nhiệm.

## Tài liệu

- Fayyad, Piatetsky-Shapiro, Smyth (1996). *From Data Mining to Knowledge Discovery in Databases*. AI Magazine 17(3). [Link](https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/view/1230)
- Fayyad, Piatetsky-Shapiro, Smyth (1996). *The KDD process for extracting useful knowledge from volumes of data*. CACM 39(11), 27–34. [DOI](https://doi.org/10.1145/240455.240464)
- Kurgan, Musilek (2006). *A survey of Knowledge Discovery and Data Mining process models*. Knowledge Engineering Review 21(1), 1–24. [DOI](https://doi.org/10.1017/S0269888906000737)
- Mariscal, Marbán, Fernández (2010). *A survey of data mining and knowledge discovery process models and methodologies*. Knowledge Engineering Review 25(2), 137–166. [DOI](https://doi.org/10.1017/S0269888910000032)
- Han, Pei, Tong (2022). *Data Mining: Concepts and Techniques*, ấn bản 4, chương 1.
- CRISP-DM: xem [`02-tai-lieu-tham-khao.md`](02-tai-lieu-tham-khao.md), mục B.
