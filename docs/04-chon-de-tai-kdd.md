# Chọn bài báo KDD để tái lập

Cập nhật ngày 26/12/2026. **Đề xuất: DotHash (KDD 2023), dự phòng: EntropyStop (KDD 2024).** Đã chạy thử được một phần Bảng 3 của DotHash trên Kaggle (mục 8). Chưa chốt: còn chờ ý kiến giảng viên.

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

- Link tải Facebook và Wikipedia mà PyG dùng không truy cập được ngày 26/12/2026; cần nguồn khác.
- `requirements.txt` ghim `torch==1.12`. Phần khử trùng văn bản chạy được với torch 2.11 có sẵn trên Kaggle; phần dự đoán liên kết chưa thử.
- Script bắt mọi lỗi và chỉ in ra, nên một lần chạy hỏng vẫn kết thúc bình thường. Phải kiểm tra file kết quả.
- Bài thiên về thuật toán, không huấn luyện mô hình.

**Phản biện EntropyStop:** AUC trung bình tăng ít (0,741 lên 0,768), và đã có [repo tái lập công khai](https://github.com/Zadkiel-qvux/CS313-EntropyStop-Reproduction), cần hỏi về việc trùng đề tài.

## 8. Kết quả chạy thử DotHash trên Kaggle

Chạy ngày 26/12/2026, phần khử trùng văn bản, code của tác giả tại commit `f276340`. Môi trường: CPU 4 nhân, Python 3.13, torch 2.11, torch-hd 5.1.2. Số chiều như bài: 128, 500, 10.000. Mỗi ô là trung bình ± độ lệch chuẩn của Hits@25 trên 5 seed (1–5); không lần chạy nào lỗi.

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

**Thời gian chưa khớp với bài:** trung bình mỗi truy vấn trên CPU Kaggle, tính cả bước ghép tensor như code gốc đo:

| Dataset | MinHash, bài | MinHash, chạy lại | DotHash, bài | DotHash, chạy lại |
|---|---|---|---|---|
| restaurant | 0,0014 s | 0,0007 s | 0,0006 s | 0,0481 s |
| cddb | 0,0094 s | 0,0093 s | 0,0066 s | 0,5014 s |

Bài báo cáo DotHash nhanh hơn MinHash, còn ở đây chậm hơn hàng chục lần. Bảng 3 không ghi đo trên CPU hay GPU, nên cần đo lại trên GPU trước khi kết luận.

## 9. Mức độ kiểm chứng

- Đã làm: kiểm DOI, đọc cây thư mục và script, đọc bài ở mức lượt 1 trở lên; chạy lại 2/3 dataset của Bảng 3 cho DotHash.
- Chưa làm: dataset CORE, phần dự đoán liên kết (Hình 4, 5), đo thời gian trên GPU. Các bài còn lại trong danh sách chưa chạy code; "code đầy đủ" ở đó chỉ nghĩa là có đủ file.

## 10. Việc cần làm

- [ ] Đọc lượt 1 cho DotHash và EntropyStop.
- [ ] Hỏi giảng viên: bài thuật toán có được chấp nhận không, có được trùng đề tài không.
- [x] Chạy thử DotHash trên `restaurant` và `cddb`.
- [ ] Đo thời gian trên GPU, chạy phần dự đoán liên kết trên một đồ thị nhỏ.
- [ ] Chốt bài.
