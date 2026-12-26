# Tìm kiếm, quảng cáo, kinh tế

326 bài: [nghiên cứu](nghien-cuu.md) 121, [ứng dụng](ung-dung.md) 205. Quy ước và cách phân loại: [`../README.md`](../README.md).

| Năm | Nghiên cứu | Ứng dụng |
|---|---|---|
| 2022 | 5 | 33 |
| 2023 | 14 | 39 |
| 2024 | 21 | 36 |
| 2025 | 28 | 36 |
| 2026 | 53 | 61 |

## Hướng con

- Đấu giá quảng cáo và đặt giá tự động: từ thiết kế cơ chế, học tăng cường đến mô hình sinh (diffusion, Transformer).
- Học xếp hạng và hiệu chỉnh xác suất: hàm mất mát theo danh sách, đa mục tiêu, vừa xếp đúng vừa cho xác suất đúng.
- Tìm kiếm web và TMĐT: truy hồi bằng embedding, viết lại truy vấn, chấm độ liên quan bằng LLM.
- Tài chính định lượng: dự báo cổ phiếu, quản lý danh mục, giao dịch bằng học tăng cường và tác tử LLM.
- Uplift và marketing: ước lượng tác động của coupon, phân bổ ngân sách, dự báo giá trị vòng đời khách hàng.
- Thử nghiệm A/B và định giá: tăng độ nhạy, xử lý nhiễu chéo, định giá khách sạn và sản phẩm.

## Bài nên xem trước

Xếp theo mức nên chọn để làm demo. "Gợi ý 3 ứng dụng" là đề xuất, không phải khẳng định của bài báo.

| # | Bài | Năm | Loại | Độ khó |
|---|---|---|---|---|
| 1 | Off-Policy Learning-to-Bid with AuctionGym | 2023 | Ứng dụng | Vừa |
| 2 | Binary Embedding-based Retrieval at Tencent | 2023 | Ứng dụng | Dễ đến Vừa |
| 3 | Pre-training Time Series Models with Stock Data Customization | 2025 | Nghiên cứu | Vừa |
| 4 | Can LLM-based Financial Investing Strategies Outperform the Market in Long Run? | 2026 | Nghiên cứu | Vừa |
| 5 | Rax: Composable Learning-to-Rank Using JAX | 2022 | Ứng dụng | Dễ |
| 6 | TSPRank: Bridging Pairwise and Listwise Methods with a Bilinear Travelling Salesman Model | 2025 | Nghiên cứu | Khó |
| 7 | DoubleAdapt: A Meta-learning Approach to Incremental Learning for Stock Trend Forecasting | 2023 | Nghiên cứu | Khó |
| 8 | MacroHFT: Memory Augmented Context-aware Reinforcement Learning On High Frequency Trading | 2024 | Nghiên cứu | Khó |

### 1. [Off-Policy Learning-to-Bid with AuctionGym](https://doi.org/10.1145/3580305.3599877)

Olivier Jeunen và cộng sự, KDD 2023, track ADS.

Nhà quảng cáo học cách đặt giá thầu từ log đấu giá, nơi không quan sát được kết quả của mức giá chưa đặt. Bài gom các cách học đặt giá vào một khung chung, đề xuất biến thể policy-based và doubly robust, kèm môi trường mô phỏng AuctionGym.

- **Code:** <https://github.com/amazon-science/auction-gym> (207 sao, Apache-2.0, push cuối 11/02/2026; official, README dẫn đúng bài KDD 2023 và DOI; kiểm bằng gh ngày 26/12/2026. Có 2 notebook nhập môn và 6 file cấu hình thí nghiệm.)
- **Dữ liệu:** Không cần tải: dữ liệu do bộ mô phỏng sinh ra (file cấu hình JSON trong repo).
- **Gợi ý 3 ứng dụng:** So sánh số người thầu ảnh hưởng thế nào tới doanh thu sàn và lợi ích nhà quảng cáo; Hạ giá thầu (bid shading) trong đấu giá giá thứ nhất so với đấu giá giá thứ hai; So sánh bộ học value-based, IPS và doubly robust khi thiếu dữ liệu phản thực
- **Độ khó:** Vừa: chạy nhẹ, không cần tải dữ liệu, nhưng phải giảng thêm về đấu giá và off-policy learning.
- **Rủi ro:** requirements.txt ghim phiên bản cũ (numpy 1.22, numba 0.55) dễ xung đột với Colab, có thể phải nới phiên bản; kết quả chỉ là mô phỏng, không phải dữ liệu đấu giá thật.

### 2. [Binary Embedding-based Retrieval at Tencent](https://doi.org/10.1145/3580305.3599782)

Yukang Gan và cộng sự, KDD 2023, track ADS. [arXiv](https://arxiv.org/abs/2302.08714).

Nén embedding số thực thành nhiều vector nhị phân bằng MLP phần dư để giảm chi phí tìm kiếm quy mô lớn, kèm cách tính khoảng cách SDC nhanh trên CPU. Tóm tắt báo cáo tiết kiệm 30–50% chi phí chỉ mục, gần như không giảm độ chính xác.

- **Code:** <https://github.com/ganyk/BEBR> (43 sao, Apache-2.0, push cuối 07/03/2024; official, tóm tắt và PDF bài đều dẫn repo này; README ghi BEBR nhưng không ghi đủ tên bài; kiểm bằng gh ngày 26/12/2026.)
- **Dữ liệu:** Đặc trưng COCO tính sẵn có ngay trong repo (hash, bebr, float; mỗi file 10–20 MB) để đánh giá; muốn huấn luyện lại thì tải COCO 2017 và trích đặc trưng CLIP RN101.
- **Gợi ý 3 ứng dụng:** Tìm ảnh bằng câu mô tả với embedding CLIP đã nén; Tìm sản phẩm tương tự trong danh mục TMĐT; Phát hiện ảnh hoặc văn bản gần trùng
- **Độ khó:** Dễ đến Vừa: phần đánh giá dùng file có sẵn; huấn luyện lại cần trích đặc trưng COCO trước.
- **Rủi ro:** Repo ít tài liệu; script mặc định 1 GPU nhưng dùng torch.distributed.launch kiểu cũ và batch 4096, có thể phải sửa cho Colab. Số tiết kiệm 30–50% là ở hệ thống Tencent, không tái lập được.

### 3. [Pre-training Time Series Models with Stock Data Customization](https://doi.org/10.1145/3711896.3737005)

Mengyu Wang và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2506.16746).

Tiền huấn luyện Transformer hai lớp cho bài toán chọn cổ phiếu bằng ba nhiệm vụ riêng của dữ liệu chứng khoán: phân loại mã, phân loại ngành và dự đoán trung bình động.

- **Code:** <https://github.com/astudentuser/Pre-training-Time-Series-Models-with-Stock-Data-Customization> (49 sao, KHÔNG có license, push cuối 30/05/2025; official, README ghi đúng tên bài và tóm tắt dẫn link; kiểm bằng gh ngày 26/12/2026.)
- **Dữ liệu:** NASDAQ và NYSE từ repo fulifeng/Temporal_Relational_Stock_Ranking (534 sao, AGPL-3.0, còn truy cập được).
- **Gợi ý 3 ứng dụng:** Xếp hạng cổ phiếu NASDAQ hoặc NYSE theo lợi suất dự báo; Áp dụng cho cổ phiếu VN30 (tự thu thập giá và nhãn ngành); So sánh có và không có tiền huấn luyện khi ít dữ liệu
- **Độ khó:** Vừa: mô hình nhỏ, quy trình hai bước rõ ràng.
- **Rủi ro:** Lợi nhuận backtest dao động mạnh theo seed và giai đoạn; cần chạy nhiều seed, tính phí giao dịch và không trình bày như lời khuyên đầu tư.

### 4. [Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?](https://doi.org/10.1145/3770854.3785702)

Weixian Waylon Li và cộng sự, KDD 2026, track D&B. [arXiv](https://arxiv.org/abs/2505.07078).

Kiểm tra lại các chiến lược đầu tư dùng LLM bằng khung backtest FINSABER trên hai thập kỷ và hơn 100 mã. Lợi thế từng được báo cáo giảm mạnh khi mở rộng thời gian và tập cổ phiếu.

- **Code:** <https://github.com/waylonli/FINSABER> (151 sao, Apache-2.0, push cuối 17/09/2026; official, README ghi đúng tên bài KDD 2026; kiểm bằng gh ngày 26/12/2026. Cài được bằng pip install finsaber; nhánh reproduce dành cho kết quả gốc.)
- **Dữ liệu:** FINSABER-V2-Data trên Hugging Face, không yêu cầu xin quyền, tổng khoảng 8,1 GB; riêng thư mục giá price_daily chỉ khoảng 139 MB.
- **Gợi ý 3 ứng dụng:** Backtest mua-giữ so với giao cắt trung bình động qua nhiều năm; Minh họa thiên lệch khi chỉ chọn vài mã nổi tiếng so với chọn rộng; So sánh chiến lược qua thị trường tăng và giảm
- **Độ khó:** Vừa: backtest chạy CPU; phần tác tử LLM khó hơn và tốn phí.
- **Rủi ro:** Tái lập phần LLM có thể cần API trả phí và bộ dữ liệu gốc 27,6 GB; nên giới hạn demo ở chiến lược cổ điển cộng một tác tử LLM nhỏ.

### 5. [Rax: Composable Learning-to-Rank Using JAX](https://doi.org/10.1145/3534678.3539065)

Rolf Jagerman và cộng sự, KDD 2022, track ADS.

Thư viện học xếp hạng viết bằng JAX, có sẵn hàm mất mát và độ đo. Điểm chính là approx_t12n: biến độ đo như NDCG thành dạng khả vi để tối ưu trực tiếp.

- **Code:** <https://github.com/google/rax> (343 sao, Apache-2.0, push cuối 21/12/2026; official, README yêu cầu trích dẫn bài Rax 2022; kiểm bằng gh ngày 26/12/2026. Cài bằng pip install rax.)
- **Dữ liệu:** WEB30K và Istella (dùng trong bài); demo nhẹ có thể dùng MQ2008 hoặc tập con WEB10K.
- **Gợi ý 3 ứng dụng:** Xếp hạng tài liệu theo truy vấn; Xếp hạng sản phẩm hoặc phim cho từng người dùng; Xếp hạng câu trả lời ứng viên trong hỏi đáp
- **Độ khó:** Dễ: API gọn, cài bằng pip, chạy được trên CPU với tập nhỏ.
- **Rủi ro:** Bài thiên về thư viện nên phần thuật toán mỏng; phải tự làm sâu phần xấp xỉ NDCG và so với các hàm mất mát khác.

### 6. [TSPRank: Bridging Pairwise and Listwise Methods with a Bilinear Travelling Salesman Model](https://doi.org/10.1145/3690624.3709234)

Weixian Waylon Li và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2411.12064).

Xem xếp hạng danh sách như bài toán người du lịch (TSP): học điểm cho từng cặp rồi giải tối ưu để có thứ tự toàn cục. Thử trên xếp hạng cổ phiếu, truy hồi thông tin và sắp thứ tự sự kiện lịch sử.

- **Code:** <https://github.com/waylonli/TSPRank-KDD2025> (16 sao, Apache-2.0, push cuối 11/05/2026; official, README ghi đúng tên bài và DOI; kiểm bằng gh ngày 26/12/2026.)
- **Dữ liệu:** MQ2008, OTD2, NASDAQ/NYSE; gói xử lý sẵn 15,5 GB và checkpoint 13,6 GB theo README.
- **Gợi ý 3 ứng dụng:** Xếp hạng tài liệu (MQ2008); Xếp hạng cổ phiếu; Sắp thứ tự thời gian các sự kiện lịch sử
- **Độ khó:** Khó: dữ liệu nặng, có bộ giải TSP. Bù lại bài có sẵn đúng ba miền ứng dụng.
- **Rủi ro:** Link dữ liệu chính trả lỗi 403 khi kiểm ngày 26/12/2026, thư mục Google Drive dự phòng vẫn mở được. Trên 30 phần tử cần license Gurobi; bài chạy trên A100 80 GB nên cần thu nhỏ cho T4. Nên dùng MQ2008 top-10.

### 7. [DoubleAdapt: A Meta-learning Approach to Incremental Learning for Stock Trend Forecasting](https://doi.org/10.1145/3580305.3599315)

Lifan Zhao và cộng sự, KDD 2023, track RT. [arXiv](https://arxiv.org/abs/2306.09862).

Dự báo xu hướng cổ phiếu khi phân phối dữ liệu đổi theo thời gian. DoubleAdapt dùng meta-learning với hai bộ thích nghi, một cho dữ liệu và một cho mô hình, để cập nhật tăng dần.

- **Code:** <https://github.com/SJTU-DMTai/DoubleAdapt> (120 sao, KHÔNG có license, push cuối 25/12/2024; official, README ghi rõ KDD'23; kiểm bằng gh ngày 26/12/2026. Để tái lập, README khuyên dùng fork SJTU-DMTai/qlib (149 sao, MIT).)
- **Dữ liệu:** Dữ liệu qlib với bộ đặc trưng Alpha360; README hướng dẫn cách thay bằng dữ liệu khác.
- **Gợi ý 3 ứng dụng:** Dự báo cổ phiếu khi thị trường đổi chế độ; Dự báo nhu cầu bán lẻ có trôi phân phối; Dự báo phụ tải điện cập nhật hằng tuần
- **Độ khó:** Khó: meta-learning hai tầng và phải dựng môi trường qlib.
- **Rủi ro:** Phụ thuộc qlib và dữ liệu qlib; README nhấn mạnh phải dò learning rate mới ổn định.

### 8. [MacroHFT: Memory Augmented Context-aware Reinforcement Learning On High Frequency Trading](https://doi.org/10.1145/3637528.3672064)

Chuqiao Zong và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2406.14537).

Giao dịch tiền mã hóa theo phút bằng học tăng cường: huấn luyện nhiều tác tử con theo xu hướng và biến động, rồi một siêu tác tử có bộ nhớ trộn các quyết định.

- **Code:** <https://github.com/ZONG0004/MacroHFT> (140 sao, KHÔNG có license, push cuối 09/01/2025; official, README ghi đúng tên bài KDD 2024; kiểm bằng gh ngày 26/12/2026. Có checkpoint tác tử con để bỏ qua bước huấn luyện đầu.)
- **Dữ liệu:** ETHUSDT trên Google Drive theo README (đã mở được, có train/val/test); bài dùng bốn đồng nhưng thư mục chỉ thấy một.
- **Gợi ý 3 ứng dụng:** Giao dịch một đồng tiền mã hóa có tính phí; So sánh tác tử đơn với tác tử trộn theo chế độ thị trường; Phân tích hành vi khi thị trường giảm mạnh
- **Độ khó:** Khó: học tăng cường phân cấp; bài dùng 4 GPU RTX 4090.
- **Rủi ro:** Huấn luyện đủ có thể vượt giới hạn Colab; nên dùng checkpoint có sẵn và chỉ huấn luyện siêu tác tử trên một đồng.

