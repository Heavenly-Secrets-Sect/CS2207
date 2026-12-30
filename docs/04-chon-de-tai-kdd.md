# Chọn bài báo KDD để tái lập

Cập nhật ngày 26/12/2026. **Đề xuất: DotHash (KDD 2023), dự phòng: EntropyStop (KDD 2024).** Đã tái lập Bảng 3, Hình 4 và phần lớn Hình 5 của DotHash trên Kaggle (mục 8). Chưa chốt: còn chờ ý kiến giảng viên.

## 1. Yêu cầu

Chọn một bài đăng ở hội nghị ACM SIGKDD (KDD) 2022–2026, tái lập, trình bày trên lớp và viết report 4 trang.

## 2. Tiêu chí

Hai tiêu chí đầu dùng để loại, hai tiêu chí sau dùng để xếp hạng.

| # | Tiêu chí | Cách kiểm tra |
|---|---|---|
| 1 | **Code đầy đủ** | Đối chiếu từng bảng, hình chính với script tạo ra nó. Loại nếu thiếu phương pháp chính, tiền xử lý hoặc thực nghiệm chính. Thiếu baseline hay ablation thì ghi rõ |
| 2 | **Chạy được trên Kaggle** | So với giới hạn ở mục 3; xem các phiên bản thư viện bị ghim |
| 3 | **Clarity** | Đọc theo Keshav (mục 4) |
| 4 | **Ít thực nghiệm** | Đếm số bảng, dataset, baseline |

Ngoài ra, bài phải thuộc kỷ yếu chính của KDD (kiểm bằng DOI trên Crossref), không phải workshop.

## 3. Giới hạn Kaggle

| Tài nguyên | Mức |
|---|---|
| Thời gian một phiên CPU hoặc GPU | 12 giờ |
| CPU, RAM | 4 nhân, khoảng 30 GB |
| Lưu trữ ở `/kaggle/working` | 20 GB |
| Quota GPU | 30 giờ/tuần |

Nguồn: [Notebooks](https://www.kaggle.com/docs/notebooks), [Efficient GPU Usage](https://www.kaggle.com/docs/efficient-gpu-usage). Tài liệu còn nhắc GPU P100, nhưng Kaggle CLI 2.2.6 ghi P100 đã ngừng, nên tính theo T4 x2.

## 4. Đánh giá clarity

Dựa trên [How to Read a Paper](https://web.stanford.edu/class/ee384m/Handouts/HowtoReadPaper.pdf) (S. Keshav):

| Lượt | Thời gian | Kết quả cần có | Dùng cho |
|---|---|---|---|
| 1 | 5–10 phút | Trả lời 5 chữ C: Category, Context, Correctness, Contributions, Clarity | Chọn bài |
| 2 | Tối đa 1 giờ | Tóm tắt được ý chính kèm bằng chứng | Trình bày |
| 3 | 4–5 giờ với người mới | Dựng lại được bài, chỉ ra giả định ngầm và điểm yếu | Tái lập, viết report |

Keshav chỉ hỏi "bài có viết tốt không". Các câu kiểm tra cụ thể dưới đây do nhóm tự thêm:

- Nói được đóng góp chính trong một câu sau lượt 1?
- Ký hiệu và thuật toán được định nghĩa đủ?
- Hình có nhãn trục, kết quả có độ lệch chuẩn hoặc số seed?
- Hyperparameter và cách chia dữ liệu có ghi trong bài?
- Ký hiệu trong bài khớp với tên trong code?

Mức cao, trung bình, thấp là đánh giá chủ quan.

## 5. Các chủ đề ở KDD 2022–2026

Đếm trên 3.188 bài thuộc hai track Research và Applied Data Science. Mỗi ô: số bài (tỷ lệ trong năm).

| Chủ đề | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| Đồ thị, GNN | 88 (19,2%) | 94 (19,2%) | 115 (20,5%) | 138 (19,5%) | 128 (13,2%) |
| LLM, foundation model | 6 (1,3%) | 12 (2,4%) | 56 (10,0%) | 103 (14,6%) | 199 (20,5%) |
| Hệ gợi ý | 51 (11,1%) | 52 (10,6%) | 72 (12,8%) | 89 (12,6%) | 127 (13,1%) |
| Công bằng, giải thích, riêng tư | 55 (12,0%) | 59 (12,0%) | 64 (11,4%) | 72 (10,2%) | 95 (9,8%) |
| Không gian-thời gian, giao thông | 34 (7,4%) | 36 (7,3%) | 42 (7,5%) | 52 (7,4%) | 73 (7,5%) |
| Chuỗi thời gian | 15 (3,3%) | 23 (4,7%) | 36 (6,4%) | 58 (8,2%) | 72 (7,4%) |
| CTR, quảng cáo, xếp hạng | 26 (5,7%) | 42 (8,6%) | 35 (6,2%) | 43 (6,1%) | 65 (6,7%) |
| Nhân quả, uplift | 28 (6,1%) | 34 (6,9%) | 30 (5,3%) | 31 (4,4%) | 51 (5,3%) |
| Bất thường, gian lận | 21 (4,6%) | 25 (5,1%) | 22 (3,9%) | 34 (4,8%) | 32 (3,3%) |
| Dữ liệu bảng, AutoML | 14 (3,1%) | 11 (2,2%) | 20 (3,6%) | 16 (2,3%) | 26 (2,7%) |
| Phân cụm | 11 (2,4%) | 4 (0,8%) | 17 (3,0%) | 11 (1,6%) | 18 (1,9%) |
| Mẫu phổ biến, luật | 5 (1,1%) | 4 (0,8%) | 12 (2,1%) | 8 (1,1%) | 4 (0,4%) |

**Cách đếm và giới hạn:** danh sách bài lấy từ Crossref, gán chủ đề bằng từ khóa trong tiêu đề, một bài có thể thuộc nhiều chủ đề. Khoảng 18–23% số bài mỗi năm không khớp chủ đề nào. Crossref không ghi track nên track là suy ra. Chênh lệch 1–2 điểm % không đủ để coi là xu hướng.

## 6. Danh sách ngắn

| | Bài | Bài toán | Code so với bài | Kaggle | Clarity |
|---|---|---|---|---|---|
| 1 | **DotHash**, 2023 ([DOI](https://doi.org/10.1145/3580305.3599314), [arXiv](https://arxiv.org/abs/2305.17310), [code](https://github.com/mikeheddes/dothash)) | Độ tương đồng tập hợp | Đủ phương pháp và baseline; thiếu lệnh chạy cụ thể và code vẽ hình | Đã chạy trên CPU; DotHash trên `cddb` mất 1,3–1,5 giờ mỗi lần | Cao |
| 2 | **EntropyStop**, 2024 ([DOI](https://doi.org/10.1145/3637528.3671943), [code](https://github.com/goldenNormal/EntropyStop-KDD2024)) | Phát hiện ngoại lai | Đủ 4 bảng chính, gồm baseline; thiếu hình tương quan và phần kiểm định | T4, chia nhiều phiên | Trung bình–cao |
| 3 | **SamRuLe**, 2024 ([DOI](https://doi.org/10.1145/3637528.3671989), [code](https://github.com/VandinLab/SamRuLe)) | Học luật if-then | Đủ 3 nhóm thí nghiệm; thiếu code vẽ hình | CPU, biên dịch C/C++, bỏ 2 dataset lớn | Trung bình |
| 4 | **Affiliation metrics**, 2022 ([DOI](https://doi.org/10.1145/3534678.3539339), [code](https://github.com/ahstat/affiliation-metrics-py)) | Đánh giá phát hiện bất thường | Thiếu 3 độ đo đối chứng | CPU, vài phút (ước lượng) | Cao |

**Dự bị:**

- Simplicial SMOTE, 2025 ([DOI](https://doi.org/10.1145/3690624.3709268)): dễ đọc, nhưng code thiếu 2/14 phương pháp, thí nghiệm dữ liệu tổng hợp và kiểm định thống kê.
- DirectAU, 2022 ([DOI](https://doi.org/10.1145/3534678.3539253)): dễ đọc, nhưng thiếu một baseline và cấu hình các baseline; tốn GPU nhất.

**Một số bài đã loại:**

| Bài | Lý do |
|---|---|
| AnoGraph (2023), SlimG (2023), CLARE (2022) | Thiếu phần lớn hoặc toàn bộ baseline |
| MAGI (2024) | Thiếu 11 baseline; bài dùng GPU A100 40 GB |
| Densest Diverse Subgraphs (2023) | Dựa vào code và dữ liệu không công khai |
| MSD (2025) | Cần giấy phép Gurobi |
| GDFlex (2025) | Toàn bộ code bằng MATLAB |
| DUET (2025) | Tới 25 dataset |

## 7. Đề xuất: DotHash

**Ý chính:** gán cho mỗi phần tử một vector ngẫu nhiên, cộng lại thành sketch của tập hợp; tích vô hướng của hai sketch ước lượng kích thước phần giao, kể cả khi mỗi phần tử có trọng số riêng. MinHash và SimHash chỉ ước lượng được Jaccard.

**Lý do chọn:**

- 1 bảng và 2 hình kết quả chính, 2 baseline, không phải huấn luyện.
- Gần nội dung môn học: độ đo tương đồng, MinHash, khử trùng lặp.
- Bài đọc được không cần nền deep learning; cần kỳ vọng, phương sai, MinHash, Hits@K.

**Số cần tái lập trước** (Bảng 3, Hits@25; 128 hash cho MinHash, 500 chiều cho SimHash, 10.000 chiều cho DotHash):

| Dataset | MinHash | SimHash | DotHash |
|---|---|---|---|
| CORE | 0,6246 | 0,3991 | 0,6286 |
| restaurant | 0,9598 | 0,7745 | 0,9819 |
| cddb | 0,9058 | 0,6496 | 0,9085 |

**Điểm lệch giữa code và bài**, phần khử trùng văn bản:

1. **IDF:** bài định nghĩa `log(|D| / df)`. Code nhân mỗi vector với `sqrt(N / df)`, nên trọng số trong tích vô hướng là `N / df`, không có log.
2. **SimHash:** bài mô tả so sánh theo số bit khác nhau. Code (`simhash_jaccard`) đếm số bit cùng bằng 1.
3. **Kích thước tập trong SimHash:** code lưu `count` (tổng số shingle khác nhau của toàn bộ dữ liệu) thay vì `countt` (số shingle của từng văn bản), nên mọi văn bản có cùng kích thước. Có vẻ là lỗi gõ nhầm.

**Câu hỏi mở rộng cho report:** sau khi sửa SimHash và IDF cho đúng, DotHash còn thắng không (kết quả đầu tiên ở mục 8)? Kết luận có đổi khi các phương pháp dùng cùng số byte không?

**Rủi ro:**

- Link tải Facebook và Wikipedia mà PyG dùng không truy cập được ngày 26/12/2026. Đã thay bằng dữ liệu trong [repo MUSAE](https://github.com/benedekrozemberczki/MUSAE), số nút và số cạnh khớp Bảng 2.
- `requirements.txt` ghim `torch==1.12`. Phần khử trùng văn bản chạy được với torch 2.11 có sẵn trên Kaggle; phần dự đoán liên kết cần sửa kiểu dữ liệu ở 4 phương pháp chính xác (mục 8.2).
- Script bắt mọi lỗi và chỉ in ra, nên một lần chạy hỏng vẫn kết thúc bình thường. Phải kiểm tra file kết quả.
- Bài thiên về thuật toán, không huấn luyện mô hình.

**Phản biện EntropyStop:** AUC trung bình tăng ít (0,741 lên 0,768), và đã có [repo tái lập công khai](https://github.com/Zadkiel-qvux/CS313-EntropyStop-Reproduction), cần hỏi về việc trùng đề tài.

## 8. Kết quả tái lập DotHash trên Kaggle

### 8.1. Khử trùng văn bản (Bảng 3)

Code của tác giả tại commit `f276340`. Môi trường: CPU 4 nhân, Python 3.13, torch 2.11, torch-hd 5.1.2. Số chiều như bài: 128, 500, 10.000. Mỗi ô là trung bình ± độ lệch chuẩn của Hits@25 trên 5 seed (1–5); không lần chạy nào trên hai dataset này lỗi.

| Phương pháp | restaurant, bài | restaurant, chạy lại | cddb, bài | cddb, chạy lại |
|---|---|---|---|---|
| MinHash | 0,9598 | 0,9658 ± 0,0040 | 0,9058 | 0,8886 ± 0,0059 |
| SimHash, code gốc | 0,7745 | 0,7748 ± 0,0230 | 0,6496 | 0,6188 ± 0,0122 |
| DotHash, code gốc | 0,9819 | 0,9820 ± 0,0000 | 0,9085 | 0,9169 ± 0,0018 |
| SimHash, chỉ sửa kích thước tập | – | 0,5982 ± 0,0164 | – | 0,0996 ± 0,0059 |
| SimHash, so tỷ lệ bit trùng | – | **0,9171 ± 0,0215** | – | **0,7475 ± 0,0098** |
| DotHash, IDF có log | – | 0,9820 ± 0,0000 | – | 0,9035 ± 0,0045 |

**Nhận xét:**

- Thứ hạng DotHash > MinHash > SimHash giống bài trên cả hai dataset. `restaurant` khớp sát; `cddb` lệch 0,01–0,03, chưa rõ lý do.
- Baseline SimHash trong code yếu hơn cách bài mô tả. So theo tỷ lệ bit trùng thì SimHash tăng khoảng 0,14 và 0,13, nhưng vẫn thấp nhất.
- Chỉ sửa kích thước tập (điểm lệch 3) làm SimHash kém đi, nên lỗi này không phải nguyên nhân khiến SimHash yếu.
- Dùng IDF có log đúng công thức trong bài thì DotHash trên `cddb` giảm nhẹ (0,9169 xuống 0,9035), vẫn cao hơn MinHash.

**CORE.** Mỗi lần chạy, code chỉ lấy 10.000 văn bản từ vị trí `start` (mặc định 0) cùng các bản trùng của chúng; bài không nói đã dùng đoạn nào. Vì vậy chạy **toàn bộ 1.315.205 văn bản, chia thành 132 đoạn** không chồng nhau, seed 1. Trung bình các đoạn:

| Chỉ số | MinHash | DotHash | SimHash | Số đoạn DotHash hơn MinHash |
|---|---|---|---|---|
| *Hits@25, bài báo* | 0,6246 | 0,6286 | 0,3991 | |
| Hits@5 | 0,5573 | 0,5584 | 0,3397 | 71/132 |
| **Hits@25** | **0,6182** | 0,6125 | 0,3782 | 34/132 |
| Hits@50 | **0,6358** | 0,6257 | 0,3950 | 21/132 |

- **Không tái lập được tuyên bố DotHash vượt MinHash trên CORE.** Ở Hits@25, MinHash cao hơn trung bình 0,005 (khoảng tin cậy 95%: 0,0005–0,010; bootstrap theo khối 10 đoạn liên tiếp, đã phá hòa ngẫu nhiên). Chênh lệch nhỏ, nhưng ngược chiều với bài.
- **Kết quả phụ thuộc đoạn:** DotHash hơn MinHash ở 8/100 đoạn trước vị trí 1.000.000 và 27/32 đoạn từ vị trí đó trở đi (phá hòa ngẫu nhiên). Đoạn sau cũng nhỏ hơn (từ khoảng 25.000 xuống 10.000 văn bản), nên chưa tách được ảnh hưởng của vị trí và kích thước.
- **Điểm hòa:** MinHash 128 chiều chỉ có 129 mức điểm. Cùng code gốc, cùng seed, đoạn 1.000.000: Hits@25 là 0,6206 trên GPU và 0,6278 trên CPU, do `torch.topk` xếp điểm hòa khác nhau. Mức này lớn hơn khoảng cách 0,004 giữa hai phương pháp trong bài. Phá hòa ngẫu nhiên cho trung bình 0,6179, không đổi kết luận.
- **Cách tính:** bản viết lại theo lô (nhân ma trận thay cho lặp từng truy vấn), giữ nguyên cách chọn văn bản, công thức và cách chấm. MinHash và SimHash trùng code gốc trên CPU đến mọi chữ số (đoạn 1.000.000); DotHash lệch tối đa 0,002 so với code gốc trên GPU ở các đoạn đã so. Văn bản không có shingle nào nhận vector 0; code gốc báo lỗi ở trường hợp này (67 văn bản trong toàn bộ các đoạn).

**Thời gian mỗi truy vấn** (giây, tính cả bước ghép tensor như code gốc đo). CORE lấy đoạn 0, đo bằng code gốc; DotHash giữ vector shingle ở RAM vì chúng cần khoảng 16,4 GB, vượt bộ nhớ T4:

| Dataset | MinHash: bài / GPU / CPU | SimHash: bài / GPU / CPU | DotHash: bài / GPU / CPU |
|---|---|---|---|
| restaurant | 0,0014 / 0,0014 / 0,0007 | 0,0011 / 0,0014 / 0,0009 | 0,0006 / 0,0008 / 0,0481 |
| cddb | 0,0094 / 0,0088 / 0,0093 | 0,0084 / 0,0082 / 0,0303 | 0,0066 / 0,0081 / 0,5014 |
| CORE | 0,0269 / 0,0413 / – | 0,0284 / 0,0375 / – | 0,0088 / 0,0228 / – |

Bài không ghi thiết bị ở Bảng 3; số liệu khớp với GPU. Trên GPU, DotHash nhanh nhất ở cả ba dataset như bài viết. Trên CPU, DotHash chậm hơn MinHash hàng chục lần.

### 8.2. Dự đoán liên kết (Hình 4)

Chạy `link_prediction.py` của tác giả trên CPU Kaggle: 6 đồ thị, 4 phương pháp chính xác, 6 phương pháp sketch, số chiều 8–4096, seed 1–5. Tổng cộng đủ 384 cấu hình, 1.904 lần chạy, không lần nào lỗi. Bài không có bảng số cho Hình 4, nên giá trị của bài được đọc từ tọa độ các điểm trong hình vector của file PDF.

**Đã sửa so với code gốc:** nguồn tải Facebook, Wikipedia; đổi tensor sang numpy khi gọi SciPy (bản mới không nhận tensor). Không sửa phép tính.

**Proteins ở 4096 chiều** vượt RAM của Kaggle (khoảng 30 GB; bài dùng máy 93 GB), nên tính từng khối 1024 chiều rồi gộp tích vô hướng, tương đương về phân phối. Kiểm chứng ở 2048 chiều, 5 seed, Hits@100: DotHash AA 0,3067 ± 0,0041 (chia khối) và 0,3060 ± 0,0092 (code gốc); MinHash 0,2114 và 0,2121.

Các phương pháp chính xác trên Proteins chỉ chạy 1 lần vì không có yếu tố ngẫu nhiên.

Hits@K ở 4096 chiều. AA là Adamic-Adar; ô ghi "bài / chạy lại":

| Đồ thị | K | Chiều | AA chính xác | DotHash AA | MinHash | SimHash | Lệch trung bình mọi cấu hình |
|---|---|---|---|---|---|---|---|
| Drugs | 20 | 4096 | 0,186 / 0,186 | 0,191 / 0,197 | 0,000 / 0,000 | 0,001 / 0,001 | 0,003 |
| Proteins | 100 | 4096 | 0,325 / 0,325 | 0,315 / 0,318 | 0,207 / 0,212 | 0,000 / 0,000 | 0,002 |
| Epinions | 100 | 4096 | 0,712 / 0,712 | 0,670 / 0,664 | 0,481 / 0,481 | 0,055 / 0,055 | 0,004 |
| Slashdot | 100 | 4096 | 0,826 / 0,826 | 0,664 / 0,658 | 0,250 / 0,250 | 0,045 / 0,045 | 0,004 |
| Facebook | 20 | 4096 | 0,682 / 0,682 | 0,664 / 0,678 | 0,514 / 0,512 | 0,001 / 0,001 | 0,009 |
| Wikipedia | 50 | 4096 | 0,141 / 0,141 | 0,142 / 0,142 | 0,000 / 0,000 | 0,129 / 0,119 | 0,010 |

**Nhận xét:**

- Hình 4 tái lập được: lệch trung bình 0,005. Lệch lớn nhất là 0,135, ở DotHash AA 128 chiều trên Wikipedia, nơi hình của bài cũng có dải sai số rộng.
- Kết luận chính đúng trên cả 6 đồ thị: với đủ số chiều, DotHash AA cao hơn MinHash và SimHash.
- "Đủ số chiều" là điều kiện quan trọng. DotHash AA chỉ vượt MinHash từ 256 chiều trên Slashdot và từ 512 chiều trên Facebook, Proteins; dưới mức đó MinHash tốt hơn. Trên ba đồ thị còn lại DotHash AA cao hơn ở mọi mức.
- Lợi thế đến từ độ đo, không phải từ sketch: DotHash Jaccard không vượt rõ MinHash trên đồ thị nào.

**Thời gian trên CPU** (tạo sketch và tính điểm cho toàn bộ tập test):

| Đồ thị | AA chính xác | DotHash AA | MinHash | Chiều |
|---|---|---|---|---|
| Drugs | 4,6 s | 34,4 s | 70,6 s | 4096 |
| Proteins (chia khối) | 34,6 s | 651,7 s | 1.257,1 s | 4096 |
| Epinions | 0,2 s | 17,7 s | 26,9 s | 4096 |
| Slashdot | 0,4 s | 22,9 s | 36,3 s | 4096 |
| Facebook | 0,1 s | 7,0 s | 11,6 s | 4096 |
| Wikipedia | 0,2 s | 5,6 s | 9,3 s | 4096 |

- Cùng số chiều, DotHash nhanh hơn MinHash (khoảng 0,57 lần thời gian ở 2048 chiều, trung bình 6 đồ thị). Điều này ủng hộ bài.
- Khi chạy CPU, tính **chính xác** bằng ma trận thưa còn nhanh hơn DotHash ở số chiều cao trên cả 6 đồ thị, và không có sai số.

### 8.3. Thời gian trên GPU (Hình 5)

GPU T4. Tổng thời gian ở 4096 chiều, 5 seed; riêng Proteins ở 1024 chiều, 3 seed (MinHash 1 seed), vì từ 2048 chiều DotHash và SimHash hết bộ nhớ GPU:

| Đồ thị | DotHash AA, GPU | MinHash, GPU | SimHash, GPU | AA chính xác, CPU |
|---|---|---|---|---|
| Proteins (1024 chiều) | 4,3 s | 206,0 s | 4,6 s | 34,6 s |
| Drugs | 0,70 s | 39,05 s | 0,69 s | 4,60 s |
| Slashdot | 0,41 s | 27,43 s | 0,38 s | 0,43 s |
| Epinions | 0,30 s | 21,54 s | 0,29 s | 0,24 s |
| Facebook | 0,13 s | 8,46 s | 0,15 s | 0,14 s |
| Wikipedia | 0,12 s | 7,32 s | 0,15 s | 0,19 s |

- DotHash trên GPU hơn hẳn cách chính xác trên CPU ở hai đồ thị nhiều cạnh nhất: Proteins (khoảng 8 lần, Hits@100 0,271 so với 0,325) và Drugs (khoảng 6,5 lần). Ở bốn đồ thị nhỏ hơn, hai cách gần ngang nhau. Bài không báo thời gian của cách chính xác. Câu hỏi tốt cho report: khi nào thật sự cần sketch?
- MinHash trên GPU chậm hơn nhiều so với Hình 5 của bài, vì code công khai luôn tạo sketch MinHash trên CPU. Không nên coi khoảng cách này là lợi thế thật của DotHash.

### 8.4. Kết luận về khả năng tái lập

| Tuyên bố của bài | Kết quả |
|---|---|
| DotHash vượt MinHash, SimHash trong dự đoán liên kết khi đủ số chiều | Tái lập được, cả 6 đồ thị |
| DotHash chính xác hơn trong khử trùng văn bản, mọi dataset | Đúng với restaurant, cddb; không đúng với CORE (gần ngang, MinHash nhỉnh hơn) |
| DotHash nhanh hơn trong khử trùng văn bản | Đúng trên GPU, sai trên CPU |
| SimHash kém nhất trong khử trùng văn bản | Tái lập được, nhưng SimHash trong code yếu hơn mô tả trong bài |

**Điểm không nhất quán ở Bảng 2 của bài:** số cạnh của Proteins (42.463.862) bằng 2 lần số cạnh tập train, còn của Drugs (1.334.889) là tổng train, validation và test, không nhân đôi.

## 9. Mức độ kiểm chứng

- Đã làm: kiểm DOI, đọc cây thư mục và script, đọc bài ở mức lượt 1 trở lên; chạy lại đủ Bảng 3 (toàn bộ CORE), Hình 4 và Hình 5 cho DotHash.
- Giới hạn: Proteins trên GPU chỉ tới 1024 chiều với DotHash; mỗi đoạn CORE chạy 1 seed (5 seed ở đoạn 0 cho độ lệch chuẩn khoảng 0,002). Giá trị Hình 4 của bài là số đọc từ hình. Các bài còn lại trong danh sách chưa chạy code; "code đầy đủ" ở đó chỉ nghĩa là có đủ file.

## 10. Việc cần làm

- [ ] Đọc lượt 1 cho DotHash và EntropyStop.
- [ ] Hỏi giảng viên: bài thuật toán có được chấp nhận không, có được trùng đề tài không.
- [x] Chạy thử DotHash trên `restaurant` và `cddb`.
- [x] Tái lập phần dự đoán liên kết (Hình 4).
- [x] Chạy toàn bộ CORE, Proteins 4096 chiều và đo thời gian trên GPU.
- [ ] Chốt bài.
