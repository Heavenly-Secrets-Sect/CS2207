# Tin cậy, nhân quả

330 bài: [nghiên cứu](nghien-cuu.md) 292, [ứng dụng](ung-dung.md) 38. Quy ước và cách phân loại: [`../README.md`](../README.md).

| Năm | Nghiên cứu | Ứng dụng |
|---|---|---|
| 2022 | 28 | 9 |
| 2023 | 44 | 9 |
| 2024 | 59 | 11 |
| 2025 | 74 | 0 |
| 2026 | 87 | 9 |

## Hướng con

- Công bằng: đo, truy vết và giảm thiên lệch theo nhóm hoặc cá nhân, kể cả trên đồ thị.
- Học liên kết: xử lý dữ liệu/mô hình không đồng nhất, cá nhân hóa, chi phí truyền thông và tinh chỉnh LLM.
- Riêng tư và quên dữ liệu: differential privacy, dữ liệu tổng hợp, machine unlearning.
- Giải thích mô hình: phản thực, tập luật, mô hình cộng tính và Shapley.
- Ước lượng tác động can thiệp: CATE/uplift, nhiễu ẩn, thử nghiệm A/B và chọn nhóm con.
- Khám phá và biểu diễn nhân quả: học đồ thị nhân quả, chuỗi thời gian, benchmark nhân quả cho LLM.

## Bài nên xem trước

Xếp theo mức nên chọn để làm demo. "Gợi ý 3 ứng dụng" là đề xuất, không phải khẳng định của bài báo.

| # | Bài | Năm | Loại | Độ khó |
|---|---|---|---|---|
| 1 | Bias Detection via Maximum Subgroup Discrepancy | 2025 | Nghiên cứu | Dễ |
| 2 | ExDBSCAN: Explaining DBSCAN with Counterfactual Reasoning | 2026 | Nghiên cứu | Dễ đến vừa |
| 3 | Interpretability, Then What? Editing Machine Learning Models to Reflect Human Knowledge and Values | 2022 | Ứng dụng | Dễ |
| 4 | AIM: Attributing, Interpreting, Mitigating Data Unfairness | 2024 | Nghiên cứu | Vừa |
| 5 | Causal Machine Learning for Cost-Effective Allocation of Development Aid | 2024 | Ứng dụng | Vừa |
| 6 | HtFLlib: A Comprehensive Heterogeneous Federated Learning Library and Benchmark | 2025 | Nghiên cứu | Vừa |
| 7 | CounterNet: End-to-End Training of Prediction Aware Counterfactual Explanations | 2023 | Nghiên cứu | Vừa |
| 8 | MOSIC: Model-Agnostic Optimal Subgroup Identification with Multi-Constraint for Improved Reliability | 2026 | Ứng dụng | Khó vừa phải |

### 1. [Bias Detection via Maximum Subgroup Discrepancy](https://doi.org/10.1145/3711896.3736857)

Jiří Němeček và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2502.02221).

Đo thiên lệch bằng Maximum Subgroup Discrepancy (MSD): tìm nhóm con giao thoa (ví dụ giới tính × tuổi × chủng tộc) có chênh lệch lớn nhất giữa hai phân phối. Độ phức tạp mẫu chỉ tuyến tính theo số đặc trưng, dù số nhóm con tăng theo hàm mũ.

- **Code:** <https://github.com/humancompatible/detect> (Official. Thư viện: 4 sao, Apache-2.0, push cuối 2026-03-24, có trên PyPI (humancompatible-detect 0.1.6) và có notebook mẫu. Repo tái lập thí nghiệm: https://github.com/Epanemu/MSD (1 sao, Apache-2.0, push 2025-09-19). Đã kiểm bằng gh repo view và đọc README; bản arXiv dẫn cả hai link, README thư viện trích dẫn bài KDD '25.)
- **Dữ liệu:** ACSIncome (Folktables, có sẵn CSV California trong repo thư viện); có thể thêm Adult, COMPAS, German Credit
- **Gợi ý 3 ứng dụng:** Kiểm toán thiên lệch dữ liệu thu nhập/tuyển dụng theo nhóm giao thoa; Tìm nhóm khách hàng bị mô hình duyệt vay từ chối bất thường; So sánh dữ liệu huấn luyện với dữ liệu tổng thể để phát hiện nhóm bị lệch đại diện
- **Độ khó:** Dễ: cài bằng pip, chạy CPU, solver HiGHS miễn phí đi kèm; phần cần giải thích kỹ là quy hoạch nguyên (MIO)
- **Rủi ro:** MIO có thể chậm khi nhiều thuộc tính bảo vệ, nên lấy mẫu và giới hạn số thuộc tính. Repo tái lập có phần dùng Gurobi (cần giấy phép), nên ưu tiên thư viện.

### 2. [ExDBSCAN: Explaining DBSCAN with Counterfactual Reasoning](https://doi.org/10.1145/3770855.3817692)

Pernille Matthews và cộng sự, KDD 2026, track RT. [arXiv](https://arxiv.org/abs/2605.30225).

Giải thích kết quả phân cụm DBSCAN bằng phản thực: cần đổi điểm này tối thiểu ra sao để nó từ nhiễu vào cụm, hoặc sang cụm khác. Phản thực được bảo đảm hợp lệ, đa dạng và gần điểm gốc.

- **Code:** <https://github.com/tommasoamico/ExDBSCAN> (Official. 0 sao, không có license, push cuối 2026-05-20. Đã kiểm bằng gh repo view và đọc README: README ghi đúng tên bài và KDD '26, bản arXiv dẫn link này.)
- **Dữ liệu:** 30 bộ bảng nhỏ trên OpenML (iris, wine, glass, diabetes, breast-w...)
- **Gợi ý 3 ứng dụng:** Giải thích vì sao một khách hàng không thuộc phân khúc nào và cần đổi gì; Giải thích điểm bị coi là nhiễu trong dữ liệu cảm biến/chất lượng; Gợi ý thay đổi chỉ số để hồ sơ sức khỏe chuyển sang cụm khác (minh họa, có khóa thuộc tính bất biến)
- **Độ khó:** Dễ đến vừa: gắn trực tiếp với kiến thức DBSCAN trong môn học, dữ liệu nhỏ, chạy CPU
- **Rủi ro:** Repo chưa đóng gói: utilityFunctions import nhiều thư viện phụ (SHADE, clustpy, umap, dice_ml, baycon) và script đọc file data/ không có trong repo. Nên tách lõi hoặc tự cài lại hai bước chính. Không có license nên không phát tán lại code.

### 3. [Interpretability, Then What? Editing Machine Learning Models to Reflect Human Knowledge and Values](https://doi.org/10.1145/3534678.3539074)

Zijie J. Wang và cộng sự, KDD 2022, track ADS. [arXiv](https://arxiv.org/abs/2206.15465).

GAM Changer: công cụ tương tác cho phép chuyên gia xem và sửa trực tiếp mô hình cộng tính tổng quát (GAM) khi mô hình học phải quy luật sai, thay vì chỉ dừng ở giải thích.

- **Code:** <https://github.com/interpretml/gam-changer> (Official. 131 sao, MIT, push cuối 2023-10-03; có gói PyPI gamchanger 0.1.13 và demo web https://interpret.ml/gam-changer (đã kiểm, còn mở). Đã kiểm bằng gh repo view và đọc README: README dẫn DOI của bài.)
- **Dữ liệu:** Adult, Iowa House, Lending Club (có mẫu trong repo); có thể thêm dữ liệu bảng khác qua EBM của InterpretML
- **Gợi ý 3 ứng dụng:** Sửa quy luật bất hợp lý trong mô hình rủi ro y tế; Chỉnh đường ảnh hưởng của thu nhập/tuổi trong mô hình duyệt vay; Áp ràng buộc nghiệp vụ (đơn điệu) cho mô hình định giá nhà
- **Độ khó:** Dễ: chạy CPU và trình duyệt, demo trực quan; ít nội dung thuật toán, nên bổ sung phần EBM/GAM
- **Rủi ro:** Gói không cập nhật từ 2023, có thể không khớp bản interpret mới. Cần khóa phiên bản cũ; dự phòng bằng demo web với mô hình có sẵn.

### 4. [AIM: Attributing, Interpreting, Mitigating Data Unfairness](https://doi.org/10.1145/3637528.3671797)

Zhining Liu và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2406.08819).

AIM truy vết thiên lệch về từng mẫu huấn luyện: mẫu nào mang định kiến và vì sao, rồi giảm bất công bằng cách bỏ hoặc bổ sung một lượng nhỏ dữ liệu.

- **Code:** <https://github.com/ZhiningLiu1998/AIM> (Official. 0 sao, Apache-2.0, push cuối 2024-06-13. Đã kiểm bằng gh repo view và đọc README: README ghi đúng tên bài và KDD'24, tóm tắt bài cũng dẫn link này. README nói code mới ở dạng script phát triển, chưa dọn.)
- **Dữ liệu:** Adult, COMPAS hoặc dữ liệu bảng có thuộc tính nhạy cảm (tự tải; không thấy CSV trong repo)
- **Gợi ý 3 ứng dụng:** Tìm hồ sơ vay có nhãn nghi do định kiến; Làm sạch dữ liệu tuyển dụng trước khi huấn luyện; Rà soát nhãn rủi ro tái phạm trên COMPAS
- **Độ khó:** Vừa: dữ liệu bảng, chạy CPU được, nhưng phải tự ráp từ notebook
- **Rủi ro:** Thiếu hướng dẫn chạy và file dữ liệu; tính độ gần giữa các mẫu có thể tốn RAM, nên lấy mẫu nhỏ.

### 5. [Causal Machine Learning for Cost-Effective Allocation of Development Aid](https://doi.org/10.1145/3637528.3671551)

Milan Kuzmanovic và cộng sự, KDD 2024, track ADS. [arXiv](https://arxiv.org/abs/2401.16986).

Khung học máy nhân quả CG-CT ước lượng đường đáp ứng theo mức viện trợ của từng nước, qua đó gợi ý phân bổ ngân sách hiệu quả hơn. Minh họa với viện trợ HIV/AIDS ở 105 nước.

- **Code:** <https://github.com/mkuzma96/CG-CT> (Official. 4 sao, không có license, push cuối 2024-08-25. Đã kiểm bằng gh repo view và đọc README: README ghi đúng tên bài và DOI. README nói demo.py chạy khoảng 1–2 phút trên máy bàn không GPU.)
- **Dữ liệu:** Có sẵn trong repo: HIV_data.csv và dữ liệu mô phỏng (nguồn gốc UN SDG, OECD, World Bank)
- **Gợi ý 3 ứng dụng:** Phân bổ viện trợ/ngân sách y tế giữa các nước; Chọn mức học bổng theo từng nhóm sinh viên (dữ liệu mô phỏng); Chọn mức giảm giá theo từng nhóm khách hàng (dữ liệu mô phỏng)
- **Độ khó:** Vừa: dữ liệu nhỏ, chạy CPU, nhưng cần nền suy luận nhân quả với can thiệp liên tục
- **Rủi ro:** README yêu cầu Python 3.7 và PyTorch 1.7, phải chuyển sang bản mới. Dữ liệu thật không có đáp án phản thực nên chỉ đo được sai số trên dữ liệu mô phỏng.

### 6. [HtFLlib: A Comprehensive Heterogeneous Federated Learning Library and Benchmark](https://doi.org/10.1145/3711896.3737379)

Jianqing Zhang và cộng sự, KDD 2025, track D&B. [arXiv](https://arxiv.org/abs/2506.03954).

HtFLlib: thư viện và benchmark học liên kết khi các bên dùng kiến trúc mô hình khác nhau. README công bố 40 kiến trúc và 10 thuật toán không cần dữ liệu chung.

- **Code:** <https://github.com/TsingZ0/HtFLlib> (Official. 252 sao, Apache-2.0, push cuối 2026-04-23. Đã kiểm bằng gh repo view và đọc README: README ghi KDD'25 Benchmark Track, Runner Up Best Paper Award (theo README, chưa đối chiếu nguồn khác).)
- **Dữ liệu:** MNIST (ví dụ trong README) và các bộ ảnh/văn bản công khai khác, chia không đồng nhất bằng phân phối Dirichlet
- **Gợi ý 3 ứng dụng:** Các bệnh viện cùng huấn luyện mà không chia sẻ ảnh; Điện thoại mạnh/yếu dùng mô hình khác nhau; Nhiều chi nhánh ngân hàng cùng học khi dữ liệu lệch nhãn
- **Độ khó:** Vừa: code tốt nhưng nhiều cấu hình; cần thu nhỏ số client, số vòng và mô hình để vừa T4
- **Rủi ro:** Thời gian huấn luyện nhiều vòng dễ vượt phiên Colab; môi trường conda theo CUDA mới cần chỉnh.

### 7. [CounterNet: End-to-End Training of Prediction Aware Counterfactual Explanations](https://doi.org/10.1145/3580305.3599290)

Hangzhi Guo và cộng sự, KDD 2023, track RT. [arXiv](https://arxiv.org/abs/2109.07557).

CounterNet huấn luyện chung bộ dự đoán và bộ sinh giải thích phản thực trong một mạng, thay vì tối ưu riêng cho từng mẫu sau khi có mô hình.

- **Code:** <https://github.com/BirkhoffG/counternet> (Official nhưng là bản sớm. 4 sao, Apache-2.0, push cuối 2021-09-18, trước bản KDD 2023. Đã kiểm bằng gh repo view và đọc README: README tự nhận là repo chính thức, dẫn bản workshop ICML 2021 với tên bài hơi khác.)
- **Dữ liệu:** Có sẵn CSV trong repo: Adult, HELOC, Student, German Credit, Credit Card, Heart, Titanic...
- **Gợi ý 3 ứng dụng:** Gợi ý người bị từ chối vay cần đổi gì; Gợi ý sinh viên có nguy cơ trượt cần cải thiện gì; Giải thích dự đoán bệnh tim bằng thay đổi tối thiểu
- **Độ khó:** Vừa: mô hình nhỏ, chạy CPU/T4, ý tưởng dễ trình bày
- **Rủi ro:** PyTorch Lightning bản cũ dễ lỗi trên Colab; code có thể khác bản KDD nên số liệu có thể không khớp.

### 8. [MOSIC: Model-Agnostic Optimal Subgroup Identification with Multi-Constraint for Improved Reliability](https://doi.org/10.1145/3770855.3818926)

Wenxin Chen và cộng sự, KDD 2026, track AI4S. [arXiv](https://arxiv.org/abs/2504.20908).

MOSIC tìm nhóm bệnh nhân hưởng lợi nhiều nhất từ điều trị, đồng thời thỏa ràng buộc như cỡ nhóm và độ chồng lấp propensity ngay trong lúc tối ưu, không lọc sau.

- **Code:** <https://github.com/Wenxin-Elmon-Chen/MOSIC-KDD> (Official. 0 sao, không có license, push cuối 2026-06-12; có notebook MOSIC_Example.ipynb. Đã kiểm bằng gh repo view và đọc README: README ghi đúng tên phương pháp, bản arXiv dẫn link này.)
- **Dữ liệu:** Dữ liệu mô phỏng có sẵn trong repo; có thể thử thêm IHDP hoặc Hillstrom (tự chuyển đổi)
- **Gợi ý 3 ứng dụng:** Chọn nhóm bệnh nhân nên điều trị; Chọn nhóm khách hàng nhận khuyến mãi trong ngân sách; Chọn học viên nhận hỗ trợ với ràng buộc công bằng
- **Độ khó:** Khó vừa phải: dữ liệu nhỏ nhưng cần nền CATE, propensity và tối ưu min-max
- **Rủi ro:** Repo chỉ thấy dữ liệu mô phỏng nên phải tự ghép hai ứng dụng còn lại; yêu cầu khóa cả torch và tensorflow, dễ xung đột trên Colab.

