# Y tế và khoa học

460 bài: [nghiên cứu](nghien-cuu.md) 211, [ứng dụng](ung-dung.md) 249. Quy ước và cách phân loại: [`../README.md`](../README.md).

| Năm | Nghiên cứu | Ứng dụng |
|---|---|---|
| 2022 | 33 | 36 |
| 2023 | 25 | 14 |
| 2024 | 20 | 13 |
| 2025 | 61 | 14 |
| 2026 | 72 | 172 |

## Hướng con

- Dự đoán lâm sàng trên hồ sơ sức khỏe điện tử (EHR) đa phương thức: xử lý thiếu phương thức/thiếu nhãn, học đa nhiệm, sinh dữ liệu EHR tổng hợp (M3Care, FlexCare, Diffmv, TarDiff).
- Thiết kế và biểu diễn phân tử - protein - thuốc: docking, sinh phân tử/peptide, inverse folding, dự đoán tương tác thuốc-thuốc và tái định vị thuốc (FABind+, LSSAMP, SurfDesign, K-Paths).
- Mô hình nền cho tín hiệu sinh lý và ảnh y khoa: EEG/ECG/PPG tự giám sát, phân đoạn ảnh y khoa, phân tích mạng não (EEG2Rep, Brant-X, AnyPPG, FlanS).
- LLM và tác tử cho y sinh: benchmark năng lực lâm sàng, chẩn đoán bệnh hiếm, hỏi đáp tài liệu y khoa, tác tử khám phá khoa học (RareBench, EHRBench, ClinicalAgents, Chem-R).
- Tin sinh học omics và tế bào đơn: tích hợp đa omics, phiên mã không gian, suy luận mạng điều hòa gene, chọn gene (CausalGeD, scHelix, scTranslation).
- AI cho khoa học vật lý - vật liệu: neural operator giải PDE, sinh cấu trúc tinh thể, thiết kế vật liệu/quang tử, thiên văn và vật lý hạt (AMG, IDToolkit, DMFlow, PhyGHT).

## Bài nên xem trước

Xếp theo mức nên chọn để làm demo. "Gợi ý 3 ứng dụng" là đề xuất, không phải khẳng định của bài báo.

| # | Bài | Năm | Loại | Độ khó |
|---|---|---|---|---|
| 1 | ChemicalX: A Deep Learning Library for Drug Pair Scoring | 2022 | Ứng dụng | Dễ |
| 2 | ComputAgeBench: Epigenetic Aging Clocks Benchmark | 2025 | Nghiên cứu | Dễ |
| 3 | EEG2Rep: Enhancing Self-supervised EEG Representation Through Informative Masked Inputs | 2024 | Ứng dụng | Vừa |
| 4 | AnyPPG: An ECG-Guided PPG Foundation Model Trained on Over 100,000 Hours of Recordings for Holistic Health Profiling | 2026 | Ứng dụng | Vừa |
| 5 | FlexCare: Leveraging Cross-Task Synergy for Flexible Multimodal Healthcare Prediction | 2024 | Nghiên cứu | Khó |
| 6 | Harnessing Scale and Physics: A Multi-Graph Neural Operator Framework for PDEs on Arbitrary Geometries | 2025 | Nghiên cứu | Vừa |
| 7 | Accelerating Antimicrobial Peptide Discovery with Latent Structure | 2023 | Nghiên cứu | Vừa |
| 8 | M3Care: Learning with Missing Modalities in Multimodal Healthcare Data | 2022 | Nghiên cứu | Khó |

### 1. [ChemicalX: A Deep Learning Library for Drug Pair Scoring](https://doi.org/10.1145/3534678.3539023)

Benedek Rozemberczki và cộng sự, KDD 2022, track ADS. [arXiv](https://arxiv.org/abs/2202.05240).

ChemicalX là thư viện PyTorch/TorchDrug gom các mô hình học sâu cho bài toán chấm điểm cặp thuốc (drug pair scoring), kèm sẵn data loader, batch iterator và nhiều kiến trúc SOTA; chạy được trên phần cứng phổ thông với bộ dữ liệu hàng trăm nghìn hợp chất.

- **Code:** <https://github.com/AstraZeneca/chemicalx> (Chính chủ (AstraZeneca), 793 sao, Apache-2.0, push cuối 2023-09-11, không archived; mô tả repo ghi rõ 'drug pair scoring (KDD 2022)'. Kiểm bằng `gh repo view`.)
- **Dữ liệu:** Bộ dữ liệu công khai tải tự động trong thư viện: DrugCombDB, DrugComb, TwoSides, DrugbankDDI, OncoPolyPharmacology.
- **Gợi ý 3 ứng dụng:** Dự đoán tương tác thuốc-thuốc (DDI) cho cảnh báo kê đơn; Dự đoán tác dụng phụ khi dùng nhiều thuốc (polypharmacy side effect); Dự đoán hiệp đồng tổ hợp thuốc trong điều trị ung thư (drug combination synergy)
- **Độ khó:** Dễ - API cấp cao kiểu scikit-learn, demo 3 bài toán chỉ cần đổi dataset, chạy được trên CPU hoặc T4.
- **Rủi ro:** Repo không cập nhật từ 2023; phụ thuộc torchdrug/torch cũ nên có thể xung đột phiên bản trên Colab mới - cần ghim version hoặc dùng venv/pip install có ràng buộc.

### 2. [ComputAgeBench: Epigenetic Aging Clocks Benchmark](https://doi.org/10.1145/3711896.3737382)

Dmitrii Kriukov và cộng sự, KDD 2025, track D&B.

ComputAgeBench chuẩn hóa cách đánh giá 'đồng hồ lão hóa biểu sinh' (epigenetic aging clock): gom 66 bộ dữ liệu methyl hóa DNA máu công khai với 19 bệnh gây lão hóa nhanh, và kiểm tra 13 mô hình đồng hồ đã công bố theo tiêu chí phân biệt người khỏe với người có bệnh.

- **Code:** <https://github.com/ComputationalAgingLab/ComputAge> (Chính chủ, 38 sao, CC BY-SA 4.0, push cuối 2025-01-29; README xác nhận là thư viện thiết kế và benchmark aging clock, cài bằng `pip install computage`. Kiểm bằng `gh repo view` + đọc README qua API.)
- **Dữ liệu:** HuggingFace `computage/computage_bench` (66 bộ methyl hóa DNA đã hợp nhất) + 46 bộ dữ liệu huấn luyện kèm theo.
- **Gợi ý 3 ứng dụng:** Chấm điểm và so sánh các mô hình đồng hồ lão hóa sẵn có trên cùng một thước đo; Huấn luyện mô hình tuổi sinh học mới từ dữ liệu methyl hóa (hồi quy ElasticNet/MLP) rồi nộp vào benchmark; Sàng lọc dấu ấn sinh học phân biệt bệnh gây lão hóa nhanh (tiểu đường, HIV, hội chứng Down...)
- **Độ khó:** Dễ - dữ liệu dạng bảng, mô hình tuyến tính/cây là đủ, chạy CPU; chỉ cần RAM cho ma trận methyl hóa.
- **Rủi ro:** Dữ liệu methyl hóa khá nặng (hàng trăm nghìn CpG x hàng nghìn mẫu) nên dễ hết RAM Colab miễn phí; cần tải từng phần.

### 3. [EEG2Rep: Enhancing Self-supervised EEG Representation Through Informative Masked Inputs](https://doi.org/10.1145/3637528.3671600)

Navid Mohammadi Foumani và cộng sự, KDD 2024, track ADS. [arXiv](https://arxiv.org/abs/2402.17772).

EEG2Rep học biểu diễn EEG tự giám sát bằng cách dự đoán phần bị che trong KHÔNG GIAN biểu diễn (không phải trên tín hiệu thô) và dùng kiểu che mới giữ lại chuỗi con có nghĩa (semantic subsequence preserving); vượt SOTA trên 6 tác vụ EEG có biến thiên theo người dùng.

- **Code:** <https://github.com/Navidfoumani/EEG2Rep> (Chính chủ, 85 sao, chưa khai báo license, push cuối 2025-10-13; README ghi 'KDD24 - EEG2Rep' và dẫn đúng DOI 10.1145/3637528.3671600. Kiểm bằng `gh repo view` + README.)
- **Dữ liệu:** Bộ EEG công khai của Emotiv (link Google Drive trong README) và TUEV/TUAB của Temple University (miễn phí nhưng phải đăng ký).
- **Gợi ý 3 ứng dụng:** Phát hiện sự kiện bất thường/động kinh trên EEG lâm sàng (TUEV, TUAB); Phân loại trạng thái nhận thức - tải trí nhớ, mệt mỏi, mất tập trung của người lái xe; Tiền huấn luyện rồi tinh chỉnh few-shot cho người dùng mới ở thiết bị EEG đeo (BCI cá nhân hóa)
- **Độ khó:** Vừa - mã PyTorch gọn, mô hình nhỏ, chạy tốt trên T4; tốn công nhất là tải và tiền xử lý dữ liệu thành NumPy.
- **Rủi ro:** TUEV/TUAB phải đăng ký và khá nặng; nếu chỉ dùng dữ liệu Emotiv từ Google Drive thì có nguy cơ link bị giới hạn tải.

### 4. [AnyPPG: An ECG-Guided PPG Foundation Model Trained on Over 100,000 Hours of Recordings for Holistic Health Profiling](https://doi.org/10.1145/3770855.3818911)

Guangkun Nie và cộng sự, KDD 2026, track AI4S. [arXiv](https://arxiv.org/abs/2511.01747).

AnyPPG là mô hình nền cho tín hiệu PPG, tiền huấn luyện có hướng dẫn từ ECG trên hơn 100.000 giờ ghi đồng bộ, rồi dùng để khảo sát khả năng phát hiện bệnh ở quy mô phenome (1.468 kiểu hình bệnh) và 15 tác vụ hạ nguồn trên 8 bộ dữ liệu.

- **Code:** <https://github.com/Ngk03/AnyPPG> (Chính chủ, 26 sao, MIT, push cuối 2026-12-07; README ghi đúng tên bài, tác giả, 'KDD 2026 AI4Science Track' và DOI 10.1145/3770855.3818911, có sẵn checkpoint encoder trong repo. Kiểm bằng `gh repo view` + README.)
- **Dữ liệu:** Trọng số tiền huấn luyện kèm repo; dữ liệu PPG/ECG công khai để tinh chỉnh (MIMIC-IV Waveform, VitalDB, PPG-BP, WESAD...) - cần đối chiếu danh sách trong repo.
- **Gợi ý 3 ứng dụng:** Phát hiện rung nhĩ / loạn nhịp từ PPG đồng hồ thông minh; Ước lượng huyết áp hoặc sàng lọc tăng huyết áp không xâm lấn; Sàng lọc đa bệnh (phenome-wide) hoặc phân loại trạng thái stress/giấc ngủ từ PPG đeo tay
- **Độ khó:** Vừa - không cần tiền huấn luyện lại, chỉ tải encoder rồi tinh chỉnh tuyến tính/nhẹ trên T4.
- **Rủi ro:** Bài mới (KDD 2026) nên tài liệu và pipeline dữ liệu có thể chưa ổn định; một số bộ dữ liệu PPG lâm sàng cần xin quyền (PhysioNet credentialed).

### 5. [FlexCare: Leveraging Cross-Task Synergy for Flexible Multimodal Healthcare Prediction](https://doi.org/10.1145/3637528.3671974)

Muhao Xu và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2406.11928).

FlexCare dự đoán nhiều tác vụ y tế từ EHR đa phương thức khi dữ liệu thiếu phương thức và thiếu nhãn, bằng cách tách dự đoán đa nhiệm song song thành chuỗi dự đoán đơn nhiệm bất đồng bộ với module trích xuất thông tin bất khả tri tác vụ.

- **Code:** <https://github.com/mhxu1998/FlexCare> (Chính chủ, 19 sao, chưa khai báo license, push cuối 2024-09-04; README ghi đúng tên bài và dẫn DOI 10.1145/3637528.3671974. Kiểm bằng `gh repo view` + README.)
- **Dữ liệu:** MIMIC-IV / MIMIC-CXR (công khai nhưng phải hoàn thành khóa CITI và xin quyền trên PhysioNet).
- **Gợi ý 3 ứng dụng:** Dự báo tử vong trong viện và thời gian nằm viện từ chuỗi sinh hiệu + ghi chú; Phân loại kiểu hình bệnh (phenotyping) từ EHR đa phương thức; Chẩn đoán từ ảnh X-quang ngực kết hợp dữ liệu bảng khi thiếu một phương thức
- **Độ khó:** Khó - không phải vì mô hình mà vì khâu xin quyền và tiền xử lý MIMIC-IV mất nhiều ngày và nhiều dung lượng.
- **Rủi ro:** Rào cản dữ liệu: nếu nhóm không kịp được cấp quyền PhysioNet thì không có demo; phương án dự phòng là dữ liệu tổng hợp nhưng sẽ không tái lập được số liệu bài báo.

### 6. [Harnessing Scale and Physics: A Multi-Graph Neural Operator Framework for PDEs on Arbitrary Geometries](https://doi.org/10.1145/3690624.3709173)

Zhihao Li và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2411.15178).

AMG là khung neural operator đa đồ thị (GraphFormer + chú ý động) giải PDE trên hình học bất kỳ: xây đồ thị đa tỉ lệ cho các tần số đặc trưng khác nhau và một đồ thị vật lý mã hóa tính chất vật lý, thay vì bị giới hạn ở lưới đều.

- **Code:** <https://github.com/lizhihao2022/AMG> (Chính chủ, 25 sao, chưa khai báo license, push cuối 2025-02-17; mô tả repo ghi '[KDD 2025] Harnessing Scale and Physics...' trùng tên bài, URL cũng chính là link in trong tóm tắt. Kiểm bằng `gh repo view`.)
- **Dữ liệu:** Sáu benchmark PDE công khai (họ dữ liệu kiểu FNO/Geo-FNO, PDEBench: Darcy, Airfoil, Elasticity, Plasticity, Pipe, NS).
- **Gợi ý 3 ứng dụng:** Mô phỏng nhanh dòng chảy quanh biên dạng cánh (airfoil) thay cho CFD; Dự đoán ứng suất - biến dạng vật liệu đàn hồi/dẻo trên lưới bất quy tắc; Mô hình thay thế (surrogate) cho bài toán thấm Darcy / truyền nhiệt trong thiết kế kỹ thuật
- **Độ khó:** Vừa - cần GPU để huấn luyện nhưng mỗi benchmark nhỏ có thể huấn luyện rút gọn trên T4; dễ giải thích bằng hình ảnh trường nghiệm.
- **Rủi ro:** Dữ liệu PDE công khai thường nặng vài GB mỗi bộ; thiếu license rõ ràng và README có thể thiếu hướng dẫn tải dữ liệu chi tiết.

### 7. [Accelerating Antimicrobial Peptide Discovery with Latent Structure](https://doi.org/10.1145/3580305.3599249)

Danqing Wang và cộng sự, KDD 2023, track RT. [arXiv](https://arxiv.org/abs/2212.09450).

LSSAMP sinh peptide kháng khuẩn (AMP) bằng mô hình tiềm ẩn kết hợp chuỗi và cấu trúc: lượng tử hóa vector đa tỉ lệ trong không gian tiềm ẩn để biểu diễn cấu trúc bậc hai (xoắn alpha, phiến beta), nhờ đó sinh được peptide vừa đạt thuộc tính chuỗi vừa đạt cấu trúc mong muốn; 2/21 ứng viên đã được kiểm chứng kháng khuẩn mạnh trong phòng thí nghiệm.

- **Code:** <https://github.com/dqwang122/LSSAMP> (Chính chủ, 12 sao, chưa khai báo license, push cuối 2024-03-21; mô tả repo ghi 'Code for paper Accelerating Antimicrobial Peptide Discovery with Latent Sequence-Structure Model' - đúng bài. Kiểm bằng `gh repo view`; URL này cũng được in trong tóm tắt bài báo.)
- **Dữ liệu:** Cơ sở dữ liệu peptide kháng khuẩn công khai (APD3/DBAASP/UniProt) theo hướng dẫn trong repo.
- **Gợi ý 3 ứng dụng:** Sinh ứng viên peptide kháng khuẩn mới có ràng buộc cấu trúc bậc hai; Sinh có điều kiện theo thuộc tính (độc tính tế bào thấp, điện tích, tính kỵ nước) cho peptide trị liệu khác; Học biểu diễn chuỗi-cấu trúc để phân loại/sàng lọc peptide có hoạt tính (kháng ung thư, kháng nấm)
- **Độ khó:** Vừa - peptide ngắn nên mô hình nhẹ, huấn luyện được trên T4; cần thêm công cụ ngoài (dự đoán cấu trúc bậc hai) để đánh giá kết quả sinh ra.
- **Rủi ro:** Rất ít sao và không có license; đánh giá chất lượng peptide sinh ra chỉ mang tính in-silico, khó thuyết phục nếu không cài được bộ phân loại hoạt tính.

### 8. [M3Care: Learning with Missing Modalities in Multimodal Healthcare Data](https://doi.org/10.1145/3534678.3539388)

Chaohe Zhang và cộng sự, KDD 2022, track RT. [arXiv](https://arxiv.org/abs/2210.17292).

M3Care xử lý tình huống thiếu phương thức trong EHR đa phương thức bằng cách KHÔNG sinh lại dữ liệu thô mà bù thông tin liên quan tác vụ ngay trong không gian tiềm ẩn, lấy từ các bệnh nhân tương tự theo một độ đo tương đồng thích nghi theo phương thức và có hướng dẫn bởi tác vụ.

- **Code:** <https://github.com/choczhang/M3Care> (Chính chủ, 33 sao, chưa khai báo license, push cuối 2022-08-16; README ghi đúng tiêu đề bài 'M3Care: Learning with Missing Modalities in Multimodal Healthcare Data' và có link Google Drive cho model đã huấn luyện. Kiểm bằng `gh repo view` + README.)
- **Dữ liệu:** MIMIC-III/IV (cần quyền PhysioNet); bộ nhãn khoa trong bài là dữ liệu riêng, không công khai.
- **Gợi ý 3 ứng dụng:** Dự báo tử vong/tái nhập viện khi thiếu một phần xét nghiệm hoặc ghi chú; Bù phương thức thiếu cho dữ liệu đa phương thức ngoài y tế (ảnh + văn bản + bảng); Phân tầng nguy cơ bệnh nhân dựa trên tìm láng giềng tương tự (case-based reasoning)
- **Độ khó:** Khó - mã từ 2022 ít bảo trì, phụ thuộc PyTorch 1.5, và phần dữ liệu quan trọng nhất của bài không công khai.
- **Rủi ro:** Không tái lập được thí nghiệm chính vì dataset nhãn khoa là riêng tư; rủi ro cao nhất là phải tự dựng lại kịch bản thiếu phương thức trên MIMIC.

