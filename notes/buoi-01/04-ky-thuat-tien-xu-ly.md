# 4. Kỹ thuật tiền xử lý (Preprocessing)

> Kiến thức nền, chưa đối chiếu với slide của lớp. [Note 2](02-du-lieu-va-tien-xu-ly.md) là phần tổng quan; note này đi vào kỹ thuật và ví dụ tính.

## 4.1. Thứ tự làm việc

1. Khám phá: kiểu cột, phân phối, tỷ lệ thiếu, trùng lặp.
2. Sửa lỗi không cần học từ dữ liệu: định dạng, đơn vị, dòng trùng.
3. **Chia train/test.**
4. Các bước có `fit`: điền thiếu, chuẩn hóa, mã hóa, chọn đặc trưng, cân bằng lớp. Chỉ `fit` trên train.
5. Áp dụng nguyên trạng lên test.

Quy tắc nhớ: bước nào tính ra một con số từ nhiều dòng (trung bình, min, danh sách đặc trưng) thì phải đứng **sau** bước chia.

## 4.2. Giá trị thiếu

| Cơ chế (Rubin 1976) | Ý nghĩa | Ví dụ | Hệ quả |
|---|---|---|---|
| MCAR | Thiếu hoàn toàn ngẫu nhiên | Cảm biến mất gói tin ngẫu nhiên | Bỏ dòng không gây lệch, chỉ mất dữ liệu |
| MAR | Phụ thuộc cột khác đã quan sát | Người trẻ ít khai thu nhập, có biết tuổi | Điền dựa trên cột đó |
| MNAR | Phụ thuộc chính giá trị bị thiếu | Người thu nhập cao không khai thu nhập | Điền thông thường vẫn lệch, cần giả định thêm |

Không thể phân biệt chắc chắn MAR với MNAR chỉ từ dữ liệu; cần hiểu cách dữ liệu được thu thập.

| Cách xử lý | Nên dùng khi | Nhược điểm |
|---|---|---|
| Bỏ dòng | Thiếu ít, gần MCAR | Mất mẫu, có thể lệch |
| Bỏ cột | Thiếu quá nhiều, ít giá trị | Mất tín hiệu |
| Trung bình, trung vị, mode | Làm mốc so sánh | Giảm phương sai, làm yếu tương quan |
| k-NN, hồi quy, đa điền | MAR | Tốn công, vẫn dựa trên giả định |
| Thêm cờ "bị thiếu" | Việc thiếu mang thông tin | Tăng số cột |

Coi chừng giá trị thiếu trá hình: `0`, `-1`, `999`, `"N/A"`, ngày `01/01/1900`.

## 4.3. Làm mượt bằng chia khoảng (binning)

Dữ liệu đã sắp xếp: 4, 8, 15, 21, 21, 24, 25, 28, 34.

| Cách | Khoảng 1 | Khoảng 2 | Khoảng 3 |
|---|---|---|---|
| Cùng tần số (3 giá trị) | 4, 8, 15 | 21, 21, 24 | 25, 28, 34 |
| → thay bằng trung bình | 9 | 22 | 29 |
| → thay bằng biên gần nhất | 4, 4, 15 | 21, 21, 24 | 25, 25, 34 |
| Cùng độ rộng, (34 − 4)/3 = 10 | [4, 14): 4, 8 | [14, 24): 15, 21, 21 | [24, 34]: 24, 25, 28, 34 |

Chia cùng độ rộng nhạy với ngoại lai: một giá trị rất lớn làm gần hết dữ liệu dồn vào một khoảng.

## 4.4. Phát hiện ngoại lai bằng IQR

Dữ liệu: 12, 14, 15, 15, 16, 18, 19, 20, 22, 60.

- Q1 = 15; Q3 = 19,75; IQR = 4,75 (nội suy tuyến tính; phần mềm khác có thể ra tứ phân vị hơi khác)
- Ngưỡng dưới: 15 − 1,5 × 4,75 = 7,875
- Ngưỡng trên: 19,75 + 1,5 × 4,75 = 26,875
- Kết luận: **60** là ngoại lai

Ngưỡng 1,5 là quy ước, không phải bằng chứng dữ liệu sai. Với phân phối lệch như doanh thu, IQR đánh dấu nhiều khách lớn hoàn toàn thật; nên thử biến đổi log trước.

## 4.5. Tích hợp và thuộc tính dư thừa

Khi ghép nguồn, kiểm tra: khóa có duy nhất không, số dòng sau khi ghép có tăng bất thường không, đơn vị và múi giờ có khớp không.

**Biến số:** dùng hệ số tương quan Pearson (tuyến tính) hoặc Spearman (đơn điệu).

**Biến phân loại:** dùng χ². Ví dụ theo giáo trình của Han, 1.500 người:

| | Chơi cờ | Không chơi cờ | Tổng |
|---|---|---|---|
| Thích truyện hư cấu | 250 (kỳ vọng 90) | 200 (360) | 450 |
| Không thích | 50 (210) | 1.000 (840) | 1.050 |
| Tổng | 300 | 1.200 | 1.500 |

Kỳ vọng = tổng hàng × tổng cột / tổng chung, ví dụ 450 × 300 / 1.500 = 90.

χ² = 160²/90 + 160²/360 + 160²/210 + 160²/840 ≈ **507,9**, bậc tự do 1. Ngưỡng ở mức 0,001 là 10,83, nên hai thuộc tính có liên hệ. χ² tăng theo cỡ mẫu, vì vậy không dùng nó để đo *độ mạnh* của liên hệ; dùng Cramér's V.

## 4.6. Rút gọn dữ liệu

| Hướng | Kỹ thuật | Ghi chú |
|---|---|---|
| Giảm số dòng | Lấy mẫu ngẫu nhiên, phân tầng, theo cụm | Phân tầng giữ tỷ lệ lớp hiếm |
| Chọn đặc trưng: filter | Tương quan, χ², information gain | Nhanh, bỏ qua tương tác giữa các cột |
| Chọn đặc trưng: wrapper | Thêm dần, bớt dần | Tốn thời gian, dễ quá khớp |
| Chọn đặc trưng: embedded | Lasso, cây quyết định | Chọn ngay khi huấn luyện |
| Tạo đặc trưng mới | PCA | Cần chuẩn hóa nếu khác đơn vị; thành phần khó diễn giải |

## 4.7. Biến đổi

| Kỹ thuật | Dùng khi | Lưu ý |
|---|---|---|
| Log, `log1p` | Lệch phải: doanh thu, lượt xem | `log1p` nhận được số 0 |
| One-hot | Định danh, ít giá trị | Quá nhiều cột khi có hàng nghìn giá trị |
| Ordinal | Có thứ tự thật | Đừng dùng cho màu, mã vùng |
| Target encoding | Định danh nhiều giá trị (Micci-Barreca 2001) | **Rất dễ rò rỉ**, phải tính trong từng fold |
| Tách ngày giờ | Có chu kỳ | Tháng 12 và 1 gần nhau: dùng sin/cos |

So sánh min-max, z-score, robust: [note 2](02-du-lieu-va-tien-xu-ly.md), mục 2.4. Box-Cox, Yeo-Johnson và phân phối chuẩn: [note 7](07-phep-bien-doi-va-phan-phoi-chuan.md).

**Tác động thực tế trên Online Retail.** Phân cụm khách theo RFM, đều đã z-score, k = 2:

| | Silhouette | Kích thước cụm |
|---|---|---|
| Không log | **0,896** | 26 và 4.312 |
| Có log | 0,433 | 1.666 và 2.672 |

Bản không log có silhouette cao hơn nhiều, nhưng chỉ tách 26 khách rất lớn khỏi tất cả phần còn lại, nên không giúp phân nhóm khách thường. Chỉ số cao hơn không có nghĩa là hữu ích hơn; hai silhouette này cũng tính trên hai không gian khác nhau nên không so trực tiếp được.

## 4.8. Mất cân bằng lớp

- Thử trước: đổi ngưỡng quyết định, `class_weight="balanced"`, và metric phù hợp (precision, recall, PR-AUC).
- Lấy mẫu: giảm lớp đông, hoặc tăng lớp hiếm như SMOTE (nội suy giữa các điểm lớp hiếm gần nhau).
- **Chỉ lấy mẫu lại trên train.** Test phải giữ tỷ lệ thật. Nếu SMOTE trước khi chia, điểm tổng hợp trong train có thể được tạo từ điểm nằm trong test.

## 4.9. Thí nghiệm: rò rỉ do chọn đặc trưng

Dữ liệu **hoàn toàn ngẫu nhiên**: 100 dòng, 5.000 cột, nhãn không liên quan gì tới dữ liệu. Accuracy đúng phải khoảng 50%.

```python
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline

rng = np.random.RandomState(0)
y = np.repeat([0, 1], 50)
sai, dung = [], []
for seed in range(20):
    X = rng.randn(100, 5000)
    cv = StratifiedKFold(5, shuffle=True, random_state=seed)
    # SAI: chọn cột bằng toàn bộ dữ liệu, rồi mới cross-validation
    X_chon = SelectKBest(f_classif, k=20).fit_transform(X, y)
    sai.append(cross_val_score(LogisticRegression(), X_chon, y, cv=cv).mean())
    # ĐÚNG: chọn cột bên trong từng fold
    pipe = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression())
    dung.append(cross_val_score(pipe, X, y, cv=cv).mean())
print(np.mean(sai), np.mean(dung))
```

| Cách làm | Accuracy trung bình, 20 lần lặp |
|---|---|
| Chọn đặc trưng trước cross-validation | **88,2%** |
| Chọn đặc trưng trong pipeline | **49,2%** |

Cách sai tạo ra "mô hình tốt" từ nhiễu thuần túy. Đây là lý do nên luôn dùng `Pipeline`.

## 4.10. Checklist

- [ ] Biết mỗi dòng đại diện cho cái gì.
- [ ] Đã tìm giá trị thiếu trá hình và dòng trùng.
- [ ] Ghi lại số dòng sau từng bước làm sạch.
- [ ] Chia dữ liệu trước mọi bước có `fit`.
- [ ] Chia theo nhóm hoặc thời gian nếu dữ liệu có cấu trúc đó.
- [ ] Mỗi cột đều có sẵn tại thời điểm dự đoán.

## Liên kết trong repo

- Các dạng rò rỉ: [note 2](02-du-lieu-va-tien-xu-ly.md), mục 2.5
- Tiền xử lý trong một quy trình đầy đủ: [note 3](03-kham-pha-tri-thuc-kdd.md), mục 3.6

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md): Rubin 1976, Chawla 2002 (SMOTE), Micci-Barreca 2001, García 2016 (tiền xử lý dữ liệu lớn).
