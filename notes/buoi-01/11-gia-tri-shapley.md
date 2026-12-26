# 11. Giá trị Shapley và SHAP

> Kiến thức nền, chưa đối chiếu với slide của lớp. Dùng Shapley để định giá **mẫu dữ liệu**: [note 10](10-data-valuation.md). Note này nói về nền tảng chung và cách dùng cho **đặc trưng**.

## 11.1. Ý chính

- **Giá trị Shapley** (Lloyd Shapley, 1953) trả lời: một nhóm cùng tạo ra kết quả, **mỗi người đáng được chia bao nhiêu?**
- Cách tính: đóng góp thêm của một người, lấy **trung bình qua mọi thứ tự tham gia**.
- Trong khai thác dữ liệu, chỉ cần đổi "người chơi" và "phần thưởng" là có ứng dụng khác:

| Người chơi | Phần thưởng v(S) | Tên gọi | Trả lời câu hỏi |
|---|---|---|---|
| Đặc trưng | Dự đoán khi chỉ biết các đặc trưng trong S | **SHAP** | Vì sao mô hình đoán như vậy? |
| Mẫu train | Độ chính xác khi train trên S | **Data Shapley** | Mẫu nào có ích? |
| Đơn vị góp dữ liệu | Chất lượng mô hình chung | Shapley cho học liên kết | Chia lợi ích thế nào? |
| Kênh quảng cáo | Doanh số | Attribution | Kênh nào tạo đơn hàng? |

## 11.2. Định nghĩa

Trò chơi gồm tập người chơi N (n người) và hàm v(S) cho mỗi nhóm con S.

```math
\phi_i = \sum_{S \subseteq N \setminus \lbrace i \rbrace} \frac{|S|!\,(n - |S| - 1)!}{n!} \left[ v(S \cup \lbrace i \rbrace) - v(S) \right]
```

Phân số là xác suất để nhóm đứng trước i đúng là S khi xếp hàng ngẫu nhiên.

**Ví dụ 1: giá nhà.** Mô hình đoán giá trung bình 3 tỷ. Căn nhà này được đoán 5 tỷ. Biết riêng *diện tích*: 4 tỷ. Biết riêng *vị trí*: 3,5 tỷ.

| Thứ tự | Diện tích góp | Vị trí góp |
|---|---|---|
| Diện tích → vị trí | 4 − 3 = 1 | 5 − 4 = 1 |
| Vị trí → diện tích | 5 − 3,5 = 1,5 | 3,5 − 3 = 0,5 |
| **Trung bình** | **1,25** | **0,75** |

Tổng: 1,25 + 0,75 = 2 = 5 − 3. Hai đặc trưng có tương tác (cùng nhau được thêm 0,5 tỷ), và phần tương tác được chia đôi.

**Ví dụ 2: găng tay.** An có một chiếc găng trái. Bình và Chi mỗi người có một chiếc găng phải. Một đôi bán được 1.

- An có ích trừ khi đứng đầu hàng: 4/6 thứ tự, φ = **2/3**.
- Bình chỉ có ích khi An đã có mặt mà Chi chưa: chỉ thứ tự An → Bình → Chi, φ = **1/6**. Chi cũng 1/6.

Tổng bằng 1. Người có thứ khan hiếm được nhiều hơn, còn hai người thay thế được cho nhau thì chia phần ít.

## 11.3. Bốn tính chất

| Tính chất | Nghĩa | Với đặc trưng |
|---|---|---|
| **Hiệu quả** | Tổng φ = v(N) − v(∅) | Các đóng góp cộng lại đúng bằng dự đoán trừ mức trung bình |
| **Đối xứng** | Đóng góp như nhau thì phần bằng nhau | Không thiên vị theo thứ tự cột |
| **Người chơi rỗng** | Không bao giờ đóng góp thì φ = 0 | Cột mô hình không dùng có φ = 0 (với cách tính ở 11.4) |
| **Cộng tính** | Shapley của tổng bằng tổng Shapley | Rừng cây: lấy trung bình Shapley của từng cây |

Shapley là cách chia **duy nhất** thỏa cả bốn. Nhưng "duy nhất" là khi **đã chọn v**. Đổi v thì có một bộ giá trị khác, đây là nguồn gốc của nhiều tranh cãi ở mục 11.6.

## 11.4. SHAP: Shapley cho đặc trưng

Vấn đề: mô hình cần đủ mọi cột, vậy "không biết" một cột nghĩa là gì? Cách phổ biến: thay bằng giá trị lấy từ một **tập nền** (background), rồi lấy trung bình dự đoán.

```math
v(S) = \mathbb{E}_{b \sim \text{background}} \left[ f(x_S, b_{\bar{S}}) \right]
```

- v(∅) là dự đoán trung bình trên tập nền, v(N) = f(x).
- φ dương: đặc trưng đẩy dự đoán **lên** so với trung bình. φ âm: kéo xuống.
- **Mô hình tuyến tính** có công thức gọn: φⱼ = wⱼ(xⱼ − x̄ⱼ).

| Thuật toán | Dùng cho | Đặc điểm |
|---|---|---|
| Duyệt hết | Dưới khoảng 15 đặc trưng | Đúng tuyệt đối, 2ⁿ tập con |
| Lấy mẫu thứ tự | Mọi mô hình | Sai số giảm theo 1/√m |
| KernelSHAP | Mọi mô hình | Hồi quy tuyến tính có trọng số trên các tập con được lấy mẫu |
| **TreeSHAP** | Cây, rừng, boosting | Đúng và nhanh nhờ cấu trúc cây |
| LinearSHAP | Tuyến tính | Dùng công thức ở trên |

**Cục bộ và toàn cục.** φ giải thích **một** dự đoán. Muốn xếp hạng đặc trưng chung thì lấy trung bình |φ| trên nhiều mẫu.

## 11.5. Thí nghiệm trên dữ liệu thật

Bộ diabetes của scikit-learn: 442 bệnh nhân, 10 đặc trưng, đoán mức tiến triển bệnh sau một năm. Mô hình gradient boosting. Shapley tính **đúng** bằng cách duyệt 1.024 tập con, tập nền 50 mẫu train.

![Ba biểu đồ: tầm quan trọng toàn cục với bmi và s5 đứng đầu; đóng góp từng đặc trưng cho một bệnh nhân đưa dự đoán từ 145 lên 246; sai số Monte Carlo giảm theo căn bậc hai của số lần lấy mẫu](figures/11-shapley.png)

**Đọc biểu đồ giữa.** Trung bình là 144,8, bệnh nhân này được đoán 245,8. Chênh 101 điểm chủ yếu do chỉ số khối cơ thể `bmi` (+59,6) và huyết áp `bp` (+28,6).

**Kiểm tra cài đặt:**

- Tổng φ bằng f(x) − trung bình với cả 40 bệnh nhân.
- Với mô hình tuyến tính, kết quả trùng công thức wⱼ(xⱼ − x̄ⱼ).
- So với TreeSHAP của thư viện `shap` trên 5 bệnh nhân: lệch nhiều nhất 0,034 điểm.

**Thử chép cột `bmi` thành hai cột giống hệt rồi huấn luyện lại:**

| | R² trên test | Độ lớn φ của `bmi` | Độ lớn φ của bản sao |
|---|---|---|---|
| Ban đầu | 0,26 | **23,9** | không có |
| Sau khi chép | 0,30 | 11,7 | 12,8 |

Thông tin về cân nặng vẫn quan trọng như cũ (11,7 + 12,8 = 24,5), nhưng mỗi cột chỉ còn khoảng một nửa. Ai chỉ nhìn bảng xếp hạng sẽ tưởng `bmi` kém `s5`.

**Lưu ý:** R² chỉ 0,26, tức mô hình đoán chưa tốt. SHAP giải thích **mô hình**, không giải thích **bệnh**. Mô hình kém thì lời giải thích đúng về mô hình cũng ít nói lên điều gì về thực tế.

Chạy lại: [`code/shapley.py`](code/shapley.py).

## 11.6. Giới hạn và hiểu nhầm

| Hiểu nhầm | Thực tế |
|---|---|
| φ lớn nghĩa là **nguyên nhân** | φ chỉ nói mô hình dùng đặc trưng đó ra sao. Muốn nói nhân quả cần thiết kế khác |
| φ là mức giảm nếu **bỏ** đặc trưng rồi train lại | Không. Mô hình giữ nguyên, chỉ thay giá trị đầu vào |
| φ = 0 nghĩa là đặc trưng vô ích | Có thể mô hình đã dùng một cột tương quan với nó |
| Kết quả SHAP là duy nhất | Đổi tập nền thì φ đổi. Phải ghi rõ tập nền |
| SHAP chống được gian lận | Slack và cộng sự (2020) tạo được mô hình thiên lệch mà SHAP không phát hiện |

**Đặc trưng tương quan.** Thay riêng từng cột tạo ra những mẫu không có thật, ví dụ người cao 1,9 m nặng 40 kg, và mô hình bị hỏi ở vùng chưa từng thấy. Có hai lựa chọn:

- **Can thiệp** (interventional, dùng ở note này): trung thực với **mô hình**, nhưng có mẫu phi thực tế.
- **Có điều kiện** (conditional, Aas và cộng sự 2021): trung thực với **dữ liệu**, nhưng cột mô hình không dùng vẫn có thể nhận φ khác 0.

Cách thực dụng: gom các cột tương quan thành một nhóm và tính Shapley cho cả nhóm.

## 11.7. So với cách khác

| Cách | Ưu | Nhược |
|---|---|---|
| Hệ số hồi quy | Đơn giản | Chỉ cho mô hình tuyến tính, phụ thuộc đơn vị |
| Độ giảm impurity của cây | Có sẵn | Thiên vị cột nhiều giá trị, tính trên train |
| Permutation importance | Dễ hiểu, gắn với độ chính xác | Chỉ toàn cục; cũng bị ảnh hưởng bởi tương quan |
| LIME | Nhanh, cục bộ | Phụ thuộc cách chọn vùng lân cận |
| **SHAP** | Cục bộ và toàn cục, cộng lại đúng bằng dự đoán | Chậm với mô hình bất kỳ, dễ bị hiểu là nhân quả |

## 11.8. Trong quy trình khám phá tri thức

- **Bước 6 (đánh giá mẫu):** kiểm tra mô hình dựa vào điều hợp lý hay vào rò rỉ. Một cột có |φ| áp đảo bất thường là dấu hiệu nên kiểm tra [rò rỉ dữ liệu](02-du-lieu-va-tien-xu-ly.md).
- **Bước 7 (trình bày):** giải thích từng trường hợp cho người dùng, ví dụ vì sao hồ sơ vay bị từ chối.
- **Phân tích lỗi:** so φ của nhóm đoán sai với nhóm đoán đúng để biết nên sửa dữ liệu hay mô hình ([note 8](08-model-centric-ai.md)).

**Khi đưa SHAP vào báo cáo đồ án, ghi đủ:** mô hình và độ chính xác, thuật toán SHAP, tập nền (cỡ và cách lấy), số mẫu được giải thích, các cột tương quan mạnh.

## 11.9. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), chọn theo **tiêu đề**, cần đọc bài trước khi trích dẫn.

| Paper | Năm | Track |
|---|---|---|
| [ShapleyFL: Robust Federated Learning Based on Shapley Value](https://doi.org/10.1145/3580305.3599500) | 2023 | Nghiên cứu |
| [Shapley Value-driven Data Pruning for Recommender Systems](https://doi.org/10.1145/3711896.3737127) | 2025 | Nghiên cứu |
| [Can Global XAI Methods Reveal Injected Behaviours in LLMs? SHAP vs Rule Extraction vs RuleSHAP](https://doi.org/10.1145/3770855.3818093) | 2026 | Nghiên cứu |
| [Efficient Shapley-Based Influence Attribution in Social Networks](https://doi.org/10.1145/3770855.3817961) | 2026 | Nghiên cứu |
| [LTSV: Layered Type-Constrained Shapley Value for Heterogeneous Graph Data Valuation](https://doi.org/10.1145/3770855.3817695) | 2026 | Nghiên cứu |

## 11.10. Tự kiểm tra

1. v(∅) = 0, v(A) = 4, v(B) = 2, v(AB) = 10. Tính φ của A và B.
2. Mô hình f = 3x₁ − 2x₂, trung bình x̄ = (1, 1), mẫu x = (3, 2). Tính φ và kiểm tra tính hiệu quả.
3. Trong mô hình duyệt vay, `mã bưu chính` có |φ| lớn. Kết luận được gì?

<details>
<summary>Đáp án</summary>

1. A: (4 + 8)/2 = 6. B: (2 + 6)/2 = 4. Tổng 10.
2. φ₁ = 3 × 2 = 6, φ₂ = −2 × 1 = −2. Tổng 4. f(x) = 9 − 4 = 5, f(x̄) = 1, chênh 4.
3. Mô hình dựa nhiều vào nơi ở. Chưa thể nói nơi ở *gây ra* nợ xấu. Cần kiểm tra vì mã bưu chính có thể đại diện cho thu nhập hoặc dân tộc, dẫn tới phân biệt đối xử.

</details>

## Liên kết trong repo

- Các phương pháp giải thích model-agnostic khác: [note 12](12-model-agnostic.md)
- Data Shapley, KNN-Shapley: [note 10](10-data-valuation.md)
- Đánh giá mô hình: [note 5](05-cac-bai-toan-khai-thac.md)
- Toán (repo `math-for-ml`): [kỳ vọng](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-3-xac-suat/ngay-18-ky-vong-phuong-sai.md), [Monte Carlo](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-3-xac-suat/ngay-20-luat-so-lon-gioi-han-trung-tam.md)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B5.
