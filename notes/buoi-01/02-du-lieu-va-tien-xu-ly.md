# 2. Dữ liệu và tiền xử lý

> Kiến thức nền, chưa đối chiếu với slide của lớp.

## 2.1. Kiểu thuộc tính

| Kiểu | Phép so sánh có nghĩa | Ví dụ | Đo trung tâm |
|---|---|---|---|
| Định danh (nominal) | =, ≠ | Màu, mã vùng | Mode |
| Thứ bậc (ordinal) | thêm <, > | Mức hài lòng 1–5 | Trung vị |
| Khoảng (interval) | thêm hiệu | Nhiệt độ °C | Trung bình |
| Tỷ lệ (ratio) | thêm tỷ số | Doanh thu, tuổi | Trung bình |

Mã bưu chính viết bằng số nhưng là định danh, nên lấy trung bình là vô nghĩa. 20 °C không "nóng gấp đôi" 10 °C vì 0 °C không phải mốc không thật.

## 2.2. Vấn đề chất lượng và cách xử lý

| Vấn đề | Cách xử lý | Lưu ý |
|---|---|---|
| Thiếu giá trị | Bỏ dòng, điền trung vị/mode, điền bằng mô hình, thêm cờ "bị thiếu" | Hỏi *vì sao* thiếu trước; việc thiếu có thể tự nó mang thông tin |
| Nhiễu | Làm mượt, chia khoảng | Có thể xóa mất tín hiệu thật |
| Ngoại lai | Kiểm tra nguồn, giữ, cắt ngưỡng, tách riêng | Ngoại lai có thể chính là thứ cần tìm, ví dụ gian lận |
| Trùng lặp | Khử trùng theo khóa | Bản trùng nằm ở cả train và test gây rò rỉ |
| Không nhất quán | Thống nhất đơn vị, định dạng, mã | "HCM", "TP.HCM", "Hồ Chí Minh" |

## 2.3. Bốn nhóm việc

1. **Làm sạch:** xử lý các vấn đề ở mục 2.2.
2. **Tích hợp:** ghép nhiều nguồn, khớp thực thể, xử lý thuộc tính dư thừa.
3. **Rút gọn:** lấy mẫu, chọn đặc trưng, giảm chiều (PCA).
4. **Biến đổi:** chuẩn hóa, rời rạc hóa, mã hóa biến phân loại.

## 2.4. Ví dụ: chuẩn hóa khi có ngoại lai

Dữ liệu: 12, 15, 14, 10, 300.

| Cách | Công thức | Kết quả |
|---|---|---|
| Min-max | (x − min) / (max − min) | 0,007; 0,017; 0,014; 0; 1 |
| Z-score | (x − trung bình) / độ lệch chuẩn | −0,51; −0,48; −0,49; −0,52; 2,00 |
| Robust | (x − trung vị) / IQR | −0,67; 0,33; 0; −1,33; 95,33 |

(Trung bình 70,2; độ lệch chuẩn tổng thể 114,9; trung vị 14; Q1 = 12, Q3 = 15.)

Min-max và z-score ép bốn giá trị bình thường gần như trùng nhau. Cách robust giữ được khác biệt giữa chúng, còn ngoại lai vẫn lộ rõ.

Chuẩn hóa quan trọng với thuật toán dựa trên khoảng cách hoặc phương sai (k-NN, k-means, SVM, PCA). Cây quyết định hầu như không bị ảnh hưởng vì chỉ so sánh với ngưỡng trên từng thuộc tính.

## 2.5. Rò rỉ dữ liệu

**Rò rỉ** (data leakage) là khi mô hình dùng thông tin không có được lúc dự đoán thật, làm kết quả đánh giá cao giả tạo. Kapoor và Narayanan (2023) cho thấy lỗi này xuất hiện ở nhiều ngành khoa học dùng học máy.

| Lỗi | Cách đúng |
|---|---|
| Chuẩn hóa hoặc điền thiếu trên toàn bộ dữ liệu rồi mới chia | Chia trước, chỉ `fit` trên train |
| Chọn đặc trưng bằng cả tập test | Đặt bước chọn trong pipeline và cross-validation |
| Một khách hàng có mặt ở cả train và test | Chia theo nhóm khách hàng, nếu mục tiêu là khách mới |
| Dùng dữ liệu tương lai để dự đoán quá khứ | Chia theo thời gian |
| Đặc trưng sinh ra sau khi biết kết quả | Kiểm tra thời điểm có của từng cột |

Mẫu code (đã chạy thử với bộ breast cancer của scikit-learn; `X`, `y` là dữ liệu số và nhãn của bạn):

```python
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import RobustScaler

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)
model = make_pipeline(
    SimpleImputer(strategy="median"), RobustScaler(), LogisticRegression()
)
# Mỗi fold tự fit lại imputer và scaler trên phần train của fold đó
print(cross_val_score(model, X_train, y_train, cv=5).mean())
# Chỉ chạy test một lần, sau khi đã chốt mô hình
print(model.fit(X_train, y_train).score(X_test, y_test))
```

## 2.6. Tự ôn

1. Vì sao điền thiếu bằng trung bình của toàn bộ dữ liệu trước khi chia là rò rỉ?
2. Dự đoán khách rời bỏ, có cột "ngày hủy hợp đồng". Có nên dùng không?

<details><summary>Đáp án</summary>

1. Trung bình đó được tính từ cả giá trị trong test, nên train đã chứa thông tin của test.
2. Không. Cột này chỉ có giá trị sau khi khách đã rời bỏ.

</details>

## Liên kết trong repo

- Quy trình KDD và CRISP-DM: [`01-tong-quan-khai-thac-du-lieu.md`](01-tong-quan-khai-thac-du-lieu.md), mục 1.2
- Kỹ thuật chi tiết và ví dụ tính: [`04-ky-thuat-tien-xu-ly.md`](04-ky-thuat-tien-xu-ly.md)

## Tài liệu bổ sung

Chi tiết ở [`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md): Wickham 2014 (tổ chức bảng dữ liệu), Kaufman 2012 và Kapoor 2023 (rò rỉ), hướng dẫn scikit-learn.
