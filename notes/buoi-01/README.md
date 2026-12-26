# Buổi 1: Tổng quan khai thác dữ liệu

> Ngày học: _chưa điền_. Buổi sau: buổi 2 (chưa tạo thư mục).

**Trạng thái:** repo chưa có đề cương và slide. Note 1–20 là kiến thức nền theo giáo trình phổ biến, **không phải** nội dung đã xác nhận của buổi học. Slide sẽ có sau buổi 1; các điểm chưa xác nhận nằm ở [note 0](00-ghi-chep-tren-lop.md), mục 0.5.

## Các note

| # | Note | Nội dung | Trạng thái |
|---|---|---|---|
| 0 | [`00-ghi-chep-tren-lop.md`](00-ghi-chep-tren-lop.md) | Ghi chép trên lớp: đánh giá, lịch, nhóm, nội dung | Đã có cách tính điểm, chuyên cần, yêu cầu demo, lịch đồ án; thiếu nội dung giảng |
| 1 | [`01-tong-quan-khai-thac-du-lieu.md`](01-tong-quan-khai-thac-du-lieu.md) | Khái niệm, KDD, CRISP-DM, các bài toán, ví dụ luật kết hợp | Có nội dung |
| 2 | [`02-du-lieu-va-tien-xu-ly.md`](02-du-lieu-va-tien-xu-ly.md) | Kiểu thuộc tính, chất lượng dữ liệu, tiền xử lý, rò rỉ dữ liệu | Có nội dung |
| 3 | [`03-kham-pha-tri-thuc-kdd.md`](03-kham-pha-tri-thuc-kdd.md) | **Knowledge Discovery**: 7 bước (Han), 9 bước (Fayyad), so sánh SEMMA và CRISP-DM, mẫu đáng quan tâm, ví dụ đầy đủ trên Online Retail | Có nội dung |
| 4 | [`04-ky-thuat-tien-xu-ly.md`](04-ky-thuat-tien-xu-ly.md) | **Preprocessing**: giá trị thiếu, binning, IQR, χ², rút gọn, mã hóa, mất cân bằng, thí nghiệm rò rỉ | Có nội dung |
| 5 | [`05-cac-bai-toan-khai-thac.md`](05-cac-bai-toan-khai-thac.md) | **Data mining tasks**: phân lớp, hồi quy, luật kết hợp, phân cụm, ngoại lai; ví dụ tính và cách đánh giá | Có nội dung |
| 6 | [`06-ocr-htr-htg.md`](06-ocr-htr-htg.md) | **OCR, HTR, HTG**: khái niệm, quy trình, CTC, các thế hệ mô hình, sinh chữ viết tay, CER/WER, tiếng Việt, paper KDD liên quan | Có nội dung |
| 7 | [`07-phep-bien-doi-va-phan-phoi-chuan.md`](07-phep-bien-doi-va-phan-phoi-chuan.md) | **Phép biến đổi và phân phối chuẩn**: quy tắc 68–95–99,7, định lý giới hạn trung tâm, kiểm tra tính chuẩn, log, Box-Cox, Yeo-Johnson, quantile; so sánh trên dữ liệu thật; hình 2D/3D; liên hệ các bài toán Data Mining và repo `math-for-ml` | Có nội dung |
| 8 | [`08-model-centric-ai.md`](08-model-centric-ai.md) | **Model-centric AI**: định nghĩa, so sánh với data-centric, các đòn bẩy cải thiện mô hình, thí nghiệm sửa mô hình và sửa nhãn, cách chọn hướng, paper KDD liên quan | Có nội dung |
| 9 | [`09-data-centric-ai.md`](09-data-centric-ai.md) | **Data-centric AI**: ba nhóm việc, vòng lặp, đo chất lượng (kappa, PSI), confident learning, active learning, weak supervision, thí nghiệm sửa nhãn theo ngân sách, LLM, checklist đồ án, paper KDD | Có nội dung |
| 10 | [`10-data-valuation.md`](10-data-valuation.md) | **Data valuation**: leave-one-out, Data Shapley có ví dụ tính tay, KNN-Shapley, influence function, so sánh các phương pháp, thí nghiệm bỏ mẫu và tìm nhãn sai, paper KDD | Có nội dung |
| 11 | [`11-gia-tri-shapley.md`](11-gia-tri-shapley.md) | **Shapley và SHAP**: định nghĩa, hai ví dụ tính tay, bốn tính chất, SHAP cho đặc trưng, thí nghiệm trên dữ liệu diabetes, giới hạn và hiểu nhầm, paper KDD | Có nội dung |
| 12 | [`12-model-agnostic.md`](12-model-agnostic.md) | **Model-agnostic**: giải thích mô hình hộp đen bằng permutation importance, PDP, ICE, ALE, mô hình thay thế, LIME, counterfactual; thí nghiệm trên ba mô hình; phân biệt với MAML; paper KDD | Có nội dung |
| 13 | [`13-lava.md`](13-lava.md) | **LAVA**: định giá dữ liệu bằng optimal transport, không cần chọn mô hình; ví dụ tính tay; thí nghiệm so với KNN-Shapley trên nhãn sai và ảnh nhiễu; paper KDD | Có nội dung |
| 14 | [`14-itemset-va-mau-tuan-tu.md`](14-itemset-va-mau-tuan-tu.md) | **Itemset và mẫu tuần tự**: Apriori, Eclat, FP-Growth, tập đóng và tối đại; GSP, SPADE, PrefixSpan; ví dụ tính tay, ràng buộc thời gian, ứng dụng; paper KDD | Có nội dung |
| 15 | [`15-mining-methodology.md`](15-mining-methodology.md) | **Mining methodology**: sáu vấn đề theo Han, khai thác nhiều chiều và nghịch lý Simpson, đánh giá mẫu, khai thác có ràng buộc; thiết kế thí nghiệm và checklist cho đồ án; paper KDD | Có nội dung |
| 16 | [`16-graph-mining.md`](16-graph-mining.md) | **Graph mining**: độ trung tâm, PageRank, phát hiện cộng đồng, dự đoán liên kết, đồ thị con phổ biến, GNN; ví dụ tính tay; thí nghiệm trên karate club; paper KDD | Có nội dung |
| 17 | [`17-data-mining-functionalities.md`](17-data-mining-functionalities.md) | **Data mining functionalities**: bảy chức năng, đặc trưng hóa và phân biệt (AOI, t-weight, d-weight), tương quan (Kulczynski, IR), tiến hóa và concept drift; ví dụ tính tay; paper KDD | Có nội dung |
| 18 | [`18-classification-regression.md`](18-classification-regression.md) | **Classification và regression**: cây, Naive Bayes, k-NN, logistic, SVM, ensemble; hồi quy tuyến tính, Ridge, Lasso, phần dư; chọn ngưỡng, quá khớp; ví dụ tính tay; thí nghiệm trên hai bộ dữ liệu; paper KDD | Có nội dung |
| 19 | [`19-xac-suat-dieu-kien.md`](19-xac-suat-dieu-kien.md) | **Xác suất không điều kiện và có điều kiện**: biên, đồng thời, có điều kiện, Bayes, tỷ lệ nền, độc lập có điều kiện; liên hệ với confidence, lift, phân lớp, precision; ví dụ tính tay | Có nội dung |
| 20 | [`20-mo-hinh-la-ham-so.md`](20-mo-hinh-la-ham-so.md) | **Mô hình AI dưới góc nhìn hàm số**: họ hàm, tham số, hàm hợp, XOR, xấp xỉ phổ quát, softmax, hàm mất mát và hạ gradient, tính chất của hàm; hình 2D/3D; ví dụ tính tay; paper KDD | Có nội dung |

Số liệu Online Retail trong note 3–5 tạo bằng [`code/online_retail.py`](code/online_retail.py). Thí nghiệm của note 8–13, 16, 18 và hình của note 19, 20 chạy bằng [`code/model_centric.py`](code/model_centric.py), [`code/data_centric.py`](code/data_centric.py), [`code/data_valuation.py`](code/data_valuation.py), [`code/shapley.py`](code/shapley.py), [`code/model_agnostic.py`](code/model_agnostic.py), [`code/lava.py`](code/lava.py), [`code/graph_mining.py`](code/graph_mining.py), [`code/classification_regression.py`](code/classification_regression.py), [`code/xac_suat_dieu_kien.py`](code/xac_suat_dieu_kien.py), [`code/mo_hinh_la_ham_so.py`](code/mo_hinh_la_ham_so.py).

Quy trình khám phá tri thức, bản tra cứu và mẫu đồ án: [`docs/03-quy-trinh-kham-pha-tri-thuc.md`](../../docs/03-quy-trinh-kham-pha-tri-thuc.md).

Tài liệu tham khảo: [`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md).

## Mục tiêu

- [ ] Phân biệt khai thác dữ liệu với truy vấn, thống kê và học máy.
- [ ] Kể được các bước của KDD và 6 giai đoạn của CRISP-DM.
- [ ] Gắn được một tình huống thực tế với đúng loại bài toán.
- [ ] Tính tay được support, confidence, lift, và giải thích vì sao confidence cao chưa đủ.
- [ ] Chọn được cách chuẩn hóa khi dữ liệu có ngoại lai.
- [ ] Nhận ra rò rỉ dữ liệu trong bước tiền xử lý.
- [ ] Kể được 7 bước khám phá tri thức theo thứ tự.
- [ ] Trình bày được quy trình KDD trên một bộ dữ liệu cụ thể.
- [ ] Phân biệt MCAR, MAR, MNAR; tính được binning, IQR, χ².
- [ ] Dùng được quy tắc 68–95–99,7 và z-score; giải thích vì sao z-score không làm dữ liệu thành chuẩn; chọn được phép biến đổi cho dữ liệu lệch.
- [ ] Phân biệt OCR, HTR, HTG; tính được CER, WER và biết phải chuẩn hóa Unicode.
- [ ] Phân biệt model-centric với data-centric; chọn được hướng cải thiện từ phân tích lỗi.
- [ ] Tính được Cohen's kappa; giải thích được cách tìm nhãn sai bằng confident learning.
- [ ] Tính tay được Shapley cho 2–3 nguồn dữ liệu; giải thích vì sao leave-one-out chưa đủ.
- [ ] Đọc được một biểu đồ SHAP và nêu được vì sao nó không chứng minh nhân quả.
- [ ] Chọn được phương pháp giải thích model-agnostic hợp với câu hỏi; biết khi nào PDP đánh lừa.
- [ ] Giải thích được LAVA định giá mẫu bằng optimal transport ra sao, khi nào chọn LAVA thay cho Shapley.
- [ ] Chạy tay được Apriori, FP-Growth và PrefixSpan; phân biệt tập đóng với tập tối đại, itemset với mẫu tuần tự.
- [ ] Nêu được các vấn đề về phương pháp khai thác theo Han; phân biệt ràng buộc phản đơn điệu và đơn điệu; thiết kế được thí nghiệm công bằng cho đồ án.
- [ ] Tính tay được PageRank, modularity và điểm dự đoán liên kết trên đồ thị nhỏ; giải thích được vì sao support khó định nghĩa trên một đồ thị lớn.
- [ ] Kể được các chức năng khai thác dữ liệu; tính được t-weight, d-weight; giải thích được khi nào lift đánh lừa.
- [ ] Chạy tay được một bước cây quyết định, Naive Bayes và hồi quy tuyến tính; chọn được ngưỡng và độ đo; nhận ra quá khớp.
- [ ] Phân biệt xác suất biên, đồng thời và có điều kiện; tính được Bayes từ bảng số ca; giải thích được vì sao phải so với tỷ lệ nền.
- [ ] Mô tả được một mô hình bất kỳ như hàm số: đầu vào, đầu ra, tham số, họ hàm, hàm mất mát; chạy tay được vài bước hạ gradient.
- [ ] Tính được information gain, precision, recall, F1 và chạy tay k-means.

## Việc cần làm

- [ ] **Hỏi lại các điểm chưa xác nhận** ([note 0](00-ghi-chep-tren-lop.md), mục 0.5).
- [ ] Điền [`docs/01-de-cuong.md`](../../docs/01-de-cuong.md) từ đề cương chính thức.
- [ ] Điền ghi chép trên lớp và ngày học.
- [ ] Chọn topic và **tối thiểu 3 ứng dụng** để demo ([note 0](00-ghi-chep-tren-lop.md), mục 0.2).
- [ ] Chọn paper từ **hội nghị KDD 2022–2026**, track nghiên cứu hoặc ứng dụng; danh sách và gợi ý ở [`papers/`](../../papers/README.md) ([note 0](00-ghi-chep-tren-lop.md), mục 0.2).
- [ ] Ghi lại phân công và đóng góp của từng thành viên ngay từ đầu, để đưa vào báo cáo 4 trang.
- [ ] Làm **demo thực nghiệm (bắt buộc)**; kiểm tra code và dữ liệu của paper chạy được trước khi chốt paper.
- [ ] Chuẩn bị đồ án để thuyết trình **tuần 12–15**.
- [ ] **Khi có slide (sau buổi 1):** đối chiếu note 1–20 theo bảng ở [note 0](00-ghi-chep-tren-lop.md), mục 0.5 E.
- [ ] Tự kiểm tra các điểm kỹ thuật còn hở ([note 0](00-ghi-chep-tren-lop.md), mục 0.5 F).
- [ ] Đọc Fayyad và cộng sự (1996) và chương 1 của một giáo trình.
