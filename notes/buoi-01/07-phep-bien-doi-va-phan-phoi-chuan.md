# 7. Phép biến đổi và phân phối chuẩn

> Kiến thức nền, chưa đối chiếu với slide của lớp. Phần này đào sâu bước **Data Transformation** trong [quy trình khám phá tri thức](../../docs/03-quy-trinh-kham-pha-tri-thuc.md).

## 7.1. Ý chính

- **Chuẩn hóa (min-max, z-score) chỉ đổi thang đo, không đổi hình dạng phân phối.** Dữ liệu lệch vẫn lệch sau z-score.
- Muốn bớt lệch phải dùng phép **phi tuyến**: log, căn, Box-Cox, Yeo-Johnson, quantile.
- Không phải thuật toán nào cũng cần dữ liệu có phân phối chuẩn.

## 7.2. Phân phối chuẩn

Phân phối chuẩn (normal, Gaussian) N(μ, σ²) có dạng hình chuông, đối xứng quanh trung bình μ; σ quyết định độ rộng.

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$$

- Trung bình = trung vị = mode = μ. Độ lệch (skewness) bằng 0.
- **Phân phối chuẩn tắc:** μ = 0, σ = 1.

**Quy tắc 68–95–99,7:**

![Đường cong chuẩn hình chuông, tô ba vùng 1, 2, 3 độ lệch chuẩn ứng với 68,3%, 95,4% và 99,7%](figures/07-quy-tac-68-95-99.png)

| Khoảng | Tỷ lệ dữ liệu | Nằm ngoài |
|---|---|---|
| μ ± 1σ | 68,27% | khoảng 1/3 |
| μ ± 2σ | 95,45% | khoảng 1/22 |
| μ ± 3σ | 99,73% | khoảng 1/370 |

Khoảng chứa đúng 95% là μ ± 1,96σ.

**Ví dụ.** Giả sử chiều cao theo N(165, 10²), đơn vị cm.

- Tỷ lệ người cao 155–175 cm: μ ± 1σ, khoảng **68,3%**.
- Tỷ lệ cao hơn 180 cm: z = (180 − 165)/10 = 1,5, tra bảng P(Z > 1,5) ≈ **6,7%**.

### Hai biến cùng lúc: nhìn trong 3D

Với hai thuộc tính, phân phối chuẩn là một **quả đồi**: vị trí trên mặt sàn là cặp giá trị (A, B), độ cao là mật độ. Các vòng ở đáy là đường mức, như trên bản đồ địa hình.

![Ba quả đồi Gauss 3D với tương quan 0, 0,6 và 0,9; đường mức ở đáy đổi từ hình tròn sang elip hẹp](figures/07-gauss-2-chieu-3d.png)

- Tương quan 0: đường mức tròn. Biết A không giúp đoán B.
- Tương quan càng cao, đồi càng hẹp theo đường chéo: A cao thì B thường cao.
- **Liên hệ Data Mining:** PCA tìm trục dài của elip. Một điểm có A và B đều bình thường vẫn có thể là ngoại lai nếu nằm lệch khỏi đường chéo; xét từng cột riêng sẽ bỏ sót, cần khoảng cách Mahalanobis.

## 7.3. Vì sao phân phối chuẩn quan trọng?

**Định lý giới hạn trung tâm.** Lấy mẫu độc lập cỡ n từ một phân phối có phương sai hữu hạn. Khi n lớn, **trung bình mẫu** gần phân phối chuẩn, với độ lệch chuẩn σ/√n, dù dữ liệu gốc không chuẩn.

Mô phỏng với phân phối mũ (lệch phải mạnh, σ = 1), 100.000 lần mỗi cỡ mẫu:

| Cỡ mẫu n | Độ lệch của trung bình mẫu | Độ lệch chuẩn |
|---|---|---|
| 1 | 2,01 | 1,002 |
| 5 | 0,89 | 0,448 |
| 30 | 0,36 | 0,182 |
| 200 | 0,14 | 0,071 |

![Bốn biểu đồ mô phỏng trung bình mẫu với n = 1, 5, 30, 200, dần khớp với đường cong chuẩn](figures/07-gioi-han-trung-tam.png)

Tại n = 30 độ lệch vẫn còn 0,36, nên "n ≥ 30 là đủ" chỉ là quy tắc kinh nghiệm; dữ liệu càng lệch càng cần n lớn.

**Hiểu sai thường gặp:** định lý nói về *trung bình mẫu*, không nói dữ liệu sẽ thành chuẩn khi thu thập nhiều. Một triệu đơn hàng vẫn lệch như một nghìn đơn hàng.

**Trong khai thác dữ liệu, phân phối chuẩn xuất hiện ở:**

| Chỗ dùng | Giả định chuẩn về |
|---|---|
| Phát hiện ngoại lai bằng z-score | Dữ liệu |
| Gaussian Naive Bayes, LDA | Thuộc tính trong từng lớp |
| Gaussian Mixture (EM) | Từng thành phần |
| Kiểm định và khoảng tin cậy của hồi quy tuyến tính | **Sai số**, không phải biến đầu vào |

Với ngoại lai: nếu dữ liệu chuẩn, quy tắc 1,5 × IQR vẫn đánh dấu khoảng 0,7% số điểm. Một triệu dòng bình thường sẽ có khoảng 7.000 "ngoại lai".

## 7.4. Kiểm tra dữ liệu có gần chuẩn không

| Cách | Xem gì |
|---|---|
| Histogram | Đối xứng, một đỉnh? |
| Q–Q plot | Điểm nằm trên đường thẳng? Cong ở đuôi nghĩa là lệch hoặc đuôi dày |
| Độ lệch (skewness) | 0 là đối xứng; > 0 lệch phải; < 0 lệch trái |
| Độ nhọn dư (excess kurtosis) | 0 như phân phối chuẩn; > 0 đuôi dày |
| Kiểm định Shapiro–Wilk | p nhỏ: bác bỏ giả thuyết "chuẩn" |

**Bẫy của kiểm định.** Cùng một nguồn dữ liệu gần chuẩn (độ lệch khoảng 0,12):

| Số điểm | p của Shapiro–Wilk |
|---|---|
| 50 | 0,24 |
| 500 | 0,10 |
| 5.000 | 0,001 |

Mẫu nhỏ thì khó phát hiện lệch; mẫu lớn thì lệch không đáng kể cũng bị bác bỏ. p lớn không chứng minh dữ liệu chuẩn. Với dữ liệu lớn, hãy xem Q–Q plot và độ lệch trước.

## 7.5. Các phép biến đổi

### Tuyến tính: đổi thang, giữ hình dạng

| Phép | Công thức | Kết quả | Dùng khi |
|---|---|---|---|
| Min-max | (x − min)/(max − min) | [0, 1] | Cần khoảng cố định; ít ngoại lai |
| Z-score | (x − μ)/σ | Trung bình 0, độ lệch chuẩn 1 | Mặc định cho k-means, SVM, PCA |
| Robust | (x − trung vị)/IQR | Trung vị 0 | Có ngoại lai |
| Decimal scaling | x/10^j, j nhỏ nhất để max\|x'\| < 1 | (−1, 1) | Tính tay, giáo trình |

Z-score **không** biến dữ liệu thành phân phối chuẩn. Nó cho trung bình 0 và độ lệch chuẩn 1, còn hình dạng giữ nguyên.

Ví dụ decimal scaling: giá trị từ −986 đến 917, chọn j = 3, −986 thành −0,986.

### Phi tuyến: đổi hình dạng

| Phép | Công thức | Điều kiện | Dùng khi |
|---|---|---|---|
| Căn bậc hai | √x | x ≥ 0 | Lệch phải nhẹ, dữ liệu đếm |
| Log | ln x | x > 0 | Lệch phải mạnh; thay đổi theo tỷ lệ |
| `log1p` | ln(1 + x) | x > −1 | Có số 0 |
| Nghịch đảo | 1/x | x ≠ 0, cùng dấu | Lệch phải rất mạnh; **đảo thứ tự** |
| Bình phương | x² | x ≥ 0 | Lệch trái |
| Box-Cox | (x^λ − 1)/λ; λ = 0 thì ln x | **x > 0** | Tự tìm λ |
| Yeo-Johnson | Mở rộng Box-Cox | Mọi số thực | Có số 0 hoặc số âm |
| Quantile | Theo thứ hạng, ánh xạ sang phân phối đích | Đủ nhiều điểm | Phân phối rất lạ; chấp nhận mất khoảng cách |

**λ của Box-Cox** cho biết phép biến đổi tương ứng, sai khác một hằng số và hệ số:

| λ | 2 | 1 | 0,5 | 0 | −1 |
|---|---|---|---|---|---|
| Tương đương | x² | giữ nguyên hình dạng | √x | ln x | 1/x (giữ thứ tự) |

**Vì sao log hữu ích?** Log biến phép nhân thành phép cộng. Với 1, 10, 100, 1.000, 10.000:

- log₁₀ cho 0, 1, 2, 3, 4: cách đều.
- Trung bình thường là 2.222,2, bị giá trị lớn nhất chi phối.
- Đưa trung bình của log về thang gốc được **100**, chính là trung bình nhân.

## 7.6. So sánh trên dữ liệu thật

Cột *area error* của bộ breast cancer (569 mẫu, từ 6,8 đến 542,2; trung vị 24,5; trung bình 40,3). Script: [`code/phep_bien_doi.py`](code/phep_bien_doi.py).

| Phép | Độ lệch | Độ nhọn dư | Shapiro W (gần 1 là gần chuẩn) | Số điểm \|z\| > 3 |
|---|---|---|---|---|
| Gốc | 5,43 | 48,77 | 0,564 | 6 |
| Min-max | **5,43** | 48,77 | 0,564 | 6 |
| Z-score | **5,43** | 48,77 | 0,564 | 6 |
| Căn bậc hai | 2,14 | 7,82 | 0,812 | 6 |
| Log | 0,80 | 0,36 | 0,950 | 2 |
| Box-Cox (λ = −0,44) | **0,06** | −0,41 | 0,989 | 0 |
| Yeo-Johnson (λ = −0,48) | 0,07 | −0,46 | 0,988 | 0 |
| Quantile | 0,00 | 1,62 | 0,989 | 2 |

![Hàng trên là biểu đồ tần suất, hàng dưới là Q–Q plot của dữ liệu gốc, z-score, căn, log và Box-Cox; độ lệch giảm từ 5,43 xuống 0,06](figures/07-so-sanh-bien-doi.png)

Hàng dưới là Q–Q plot: điểm càng bám đường nét đứt thì càng gần chuẩn. Hai cột xanh giống hệt nhau, chỉ khác số trên trục.

Nhận xét:

1. Min-max và z-score không thay đổi gì về hình dạng.
2. Log giảm lệch nhiều và dễ giải thích. Box-Cox tốt hơn nhưng khó diễn giải với λ = −0,44.
3. Số "ngoại lai" giảm từ 6 xuống 0 chỉ do đổi thang. Ngoại lai theo z-score phụ thuộc vào thang đo, nên cần nói rõ đang xét trên thang nào.
4. Ngay cả sau Box-Cox, Shapiro vẫn bác bỏ (p ≈ 0,0002). "Gần chuẩn" là đủ cho đa số mục đích.

## 7.7. Liên hệ với các bài toán Data Mining

| Bài toán | Phép biến đổi ảnh hưởng thế nào | Toán phía sau |
|---|---|---|
| Phân cụm | Log đổi khoảng cách từ "chênh lệch" sang "tỷ lệ": 100 so với 200 xa bằng 10.000 so với 20.000 | \|ln a − ln b\| = \|ln(a/b)\| |
| Ngoại lai | Trên dữ liệu lệch, quy tắc \|z\| > 3 đánh dấu nhầm phần đuôi bình thường | Đuôi của phân phối |
| Phân lớp Gaussian Naive Bayes | Xác suất sai khi thuộc tính trong từng lớp bị lệch | Mật độ chuẩn |
| Hồi quy | Log biến đích giúp sai số đều hơn; phải đưa kết quả về thang gốc | Trung vị khác trung bình |
| Luật kết hợp | Không cần, vì chỉ xét có hay không có mặt hàng | |
| Cây quyết định | Hầu như không đổi | Phép đơn điệu giữ thứ tự |

**Ví dụ thật: phân nhóm 4.338 khách hàng.** Mỗi điểm là một khách, ba trục là số ngày từ lần mua cuối (R), số hóa đơn (F) và tổng tiền (M).

![Hai đồ thị 3D của khách hàng: không log thì gần hết khách dồn sát đáy và k-means tách 26 khách lớn; có log thì đám mây trải đều và chia thành 2.672 và 1.666 khách](figures/07-rfm-3d.png)

- **Không log:** vài khách rất lớn kéo giãn trục, 4.312 khách còn lại dồn sát đáy. k-means chỉ tách được 26 khách lớn.
- **Có log:** đám mây trải đều, hai nhóm có ý nghĩa hơn: mua ít, đã lâu và mua nhiều, gần đây.
- Trong hình phải, hai nhóm nằm **liền nhau**, không có khe hở. Đây là cách chia tiện dùng, không phải hai loại khách tách biệt.

## 7.8. Chọn phép nào?

```mermaid
flowchart TD
    A{Thuật toán có nhạy với thang đo<br/>hoặc phân phối không?} -- Không: cây, random forest --> B[Thường không cần biến đổi]
    A -- Có --> C{Lệch mạnh?}
    C -- Không --> D{Có ngoại lai?}
    D -- Không --> E[Z-score hoặc min-max]
    D -- Có --> F[Robust]
    C -- Có --> G{Có số 0 hoặc âm?}
    G -- Không --> H[Log hoặc Box-Cox, rồi z-score]
    G -- Có số 0 --> I[log1p hoặc Yeo-Johnson, rồi z-score]
    G -- Có số âm --> J[Yeo-Johnson, rồi z-score]
```

| Thuật toán | Cần cùng thang đo | Lợi khi bớt lệch |
|---|---|---|
| k-NN, k-means, SVM, PCA | Có | Thường có |
| Mạng nơ-ron | Có | Thường có |
| Hồi quy tuyến tính, logistic | Có, nếu có regularization | Tùy trường hợp |
| Gaussian Naive Bayes | Không | Có, nếu trong từng lớp bị lệch |
| Cây, random forest, boosting | Không | Hầu như không, với biến đầu vào |

## 7.9. Lỗi thường gặp

- **Rò rỉ:** min, max, μ, σ, λ phải tính trên train rồi áp dụng cho test. Giá trị test có thể nằm ngoài [0, 1] sau min-max, đó là bình thường.
- **Quên đưa kết quả về thang gốc.** Nếu dự đoán log(giá), phải lấy exp trước khi báo cáo.
- **exp của trung bình log là trung bình nhân,** thường thấp hơn trung bình thường. Dùng nó để ước lượng tổng doanh thu sẽ bị thấp.
- **Cộng hằng số tùy ý** trước khi log: log(x + 1) và log(x + 0,001) cho kết quả rất khác nhau khi có nhiều số 0.
- **Trộn hai nhóm:** phân phối hai đỉnh thường do hai nhóm khác nhau. Nên tách nhóm, không nên ép thành chuẩn.
- **So khoảng cách sau quantile:** phép này chỉ giữ thứ hạng, khoảng cách ban đầu không còn ý nghĩa.

```python
from sklearn.compose import TransformedTargetRegressor
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PowerTransformer
import numpy as np

# Yeo-Johnson kèm z-score; chỉ fit trên train khi nằm trong pipeline
model = make_pipeline(PowerTransformer(method="yeo-johnson"), Ridge())
# Học trên log1p(y), tự động đưa dự đoán về thang gốc
model = TransformedTargetRegressor(model, func=np.log1p, inverse_func=np.expm1)
```

## 7.10. Tự ôn

1. Điểm thi theo N(6; 1,5²). Bao nhiêu phần trăm sinh viên được từ 3 đến 9?
2. Sau z-score, dữ liệu có thành phân phối chuẩn không?
3. Doanh thu khách hàng lệch phải mạnh, có nhiều khách bằng 0. Chọn phép nào trước khi chạy k-means?
4. Vì sao không dùng được Box-Cox cho cột lợi nhuận?

<details><summary>Đáp án</summary>

1. 3 và 9 là μ ± 2σ, nên khoảng 95,4%.
2. Không. Chỉ có trung bình 0 và độ lệch chuẩn 1; hình dạng giữ nguyên.
3. `log1p` (hoặc Yeo-Johnson) rồi z-score. Nếu quá nhiều số 0, cân nhắc tách nhóm này riêng.
4. Lợi nhuận có thể âm hoặc bằng 0, còn Box-Cox cần x > 0. Dùng Yeo-Johnson.

</details>

## Liên kết trong repo

- Ví dụ min-max, z-score, robust tính tay: [note 2](02-du-lieu-va-tien-xu-ly.md), mục 2.4
- Tác động của log lên phân cụm khách hàng: [note 4](04-ky-thuat-tien-xu-ly.md), mục 4.7
- Ngoại lai bằng IQR: [note 4](04-ky-thuat-tien-xu-ly.md), mục 4.4

- Vẽ lại các hình: [`code/ve_hinh_note_7.py`](code/ve_hinh_note_7.py)

## Học sâu phần toán (repo `math-for-ml`)

Chứng minh, suy dẫn và hình 3D: [Phụ lục: Biến đổi dữ liệu và phân phối](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/phu-luc/bien-doi-du-lieu-va-phan-phoi.md).

| Muốn hiểu | Đọc |
|---|---|
| Các phân phối cơ bản | [Ngày 17](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-3-xac-suat/ngay-17-bien-ngau-nhien-phan-phoi.md) |
| Vì sao log biến log-normal thành chuẩn | [Ngày 18](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-3-xac-suat/ngay-18-ky-vong-phuong-sai.md), rồi phụ lục mục 2.2 |
| Quả đồi Gauss, Mahalanobis | [Ngày 19](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-3-xac-suat/ngay-19-phan-phoi-dong-thoi-gauss-nhieu-chieu.md) |
| Định lý giới hạn trung tâm | [Ngày 20](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-3-xac-suat/ngay-20-luat-so-lon-gioi-han-trung-tam.md) |
| Box-Cox chọn λ thế nào | Phụ lục mục 2.4 |
| χ², Beta, Dirichlet | Phụ lục mục 2.6 và 4 |

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B: Box và Cox 1964, Yeo và Johnson 2000, Shapiro và Wilk 1965; mục C: hướng dẫn tiền xử lý của scikit-learn.
