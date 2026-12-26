# Đồ thị

503 bài: [nghiên cứu](nghien-cuu.md) 472, [ứng dụng](ung-dung.md) 31. Quy ước và cách phân loại: [`../README.md`](../README.md).

| Năm | Nghiên cứu | Ứng dụng |
|---|---|---|
| 2022 | 55 | 10 |
| 2023 | 70 | 8 |
| 2024 | 104 | 8 |
| 2025 | 115 | 5 |
| 2026 | 128 | 0 |

## Hướng con

- Khắc phục giới hạn của GNN: đồ thị dị loại, over-smoothing, sức biểu diễn và graph transformer.
- Học tự giám sát, prompt và mô hình nền tảng cho đồ thị, gồm cả kết hợp LLM với đồ thị có văn bản.
- Đồ thị động và đồ thị thời gian: dự đoán liên kết, học liên tục, huấn luyện hiệu quả.
- Đồ thị tri thức: hoàn thiện, suy luận luật, truy vấn phức hợp và GraphRAG.
- Mở rộng quy mô: nén (condensation), lấy mẫu, chưng cất và hệ thống huấn luyện đồ thị hàng tỷ cạnh.
- Thuật toán đồ thị cổ điển: đồ thị con dày đặc, phát hiện cộng đồng, PageRank, siêu đồ thị.

## Bài nên xem trước

Xếp theo mức nên chọn để làm demo. "Gợi ý 3 ứng dụng" là đề xuất, không phải khẳng định của bài báo.

| # | Bài | Năm | Loại | Độ khó |
|---|---|---|---|---|
| 1 | Less is More: SlimG for Accurate, Robust, and Interpretable Graph Mining | 2023 | Nghiên cứu | Dễ |
| 2 | LPFormer: An Adaptive Graph Transformer for Link Prediction | 2024 | Nghiên cứu | Vừa |
| 3 | GraphMAE: Self-Supervised Masked Graph Autoencoders | 2022 | Nghiên cứu | Vừa |
| 4 | All in One: Multi-Task Prompting for Graph Neural Networks | 2023 | Nghiên cứu | Vừa |
| 5 | GraphStorm: All-in-one Graph Machine Learning Framework for Industry Applications | 2024 | Ứng dụng | Vừa |
| 6 | RAG vs. GraphRAG: A Systematic Evaluation and Key Insights | 2026 | Nghiên cứu | Khó |
| 7 | GraphWorld | 2022 | Ứng dụng | Vừa |
| 8 | Hierarchical Lexical Graph for Enhanced Multi-Hop Retrieval | 2025 | Ứng dụng | Khó |

### 1. [Less is More: SlimG for Accurate, Robust, and Interpretable Graph Mining](https://doi.org/10.1145/3580305.3599413)

Jaemin Yoo và cộng sự, KDD 2023, track RT.

Phân loại nút bán giám sát trên nhiều kiểu đồ thị (đồng loại, dị loại, đặc trưng nhiễu). SlimG chỉ dùng mô hình tuyến tính trên vài nhóm đặc trưng chọn kỹ; theo tóm tắt, thắng hoặc hòa trên 10/13 bộ dữ liệu thật và diễn giải được.

- **Code:** <https://github.com/mengchillee/SlimG> (7 sao, không khai báo license, push cuối 2026-10-19. Repo chính thức: README nêu đúng tên bài, DOI và tác giả. Đã đọc README và requirements (torch bản CPU); chưa chạy.)
- **Dữ liệu:** Cora, CiteSeer, PubMed, Computers, Photo, Chameleon, Squirrel, Actor, ogbn-arxiv và 7 kịch bản đồ thị tổng hợp (tự tải/tự sinh); nhận cả CSV tự chuẩn bị
- **Gợi ý 3 ứng dụng:** Phân loại chủ đề bài báo trên mạng trích dẫn (Cora/PubMed); Phân loại sản phẩm trên đồ thị mua kèm (Computers/Photo); Phân loại nút trên mạng dị loại (Actor/Chameleon) hoặc dữ liệu CSV của nhóm, kèm giải thích trọng số
- **Độ khó:** Dễ: chạy CPU, có lệnh pip install và CLI, mô hình tuyến tính dễ giảng
- **Rủi ro:** Phiên bản thư viện ghim cũ có thể xung đột với Colab; repo không có license; ít sao nên ít hỗ trợ cộng đồng

### 2. [LPFormer: An Adaptive Graph Transformer for Link Prediction](https://doi.org/10.1145/3637528.3672025)

Harry Shomer và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2310.11009).

Dự đoán liên kết: thay vì dùng một heuristic cố định cho mọi cặp nút, LPFormer dùng attention để học mã hóa cặp thích ứng cho từng liên kết.

- **Code:** <https://github.com/HarryShomer/LPFormer> (31 sao, không khai báo license, push cuối 2025-11-21. Repo chính thức (README ghi KDD'24). Ngoài ra đã có sẵn trong PyTorch Geometric (đã thấy ví dụ examples/lpformer.py trong repo PyG); chưa chạy.)
- **Dữ liệu:** Cora, CiteSeer, PubMed (tải theo hướng dẫn HeaRT); các bộ OGB link prediction tự tải
- **Gợi ý 3 ứng dụng:** Gợi ý kết bạn hoặc cộng tác viên; Gợi ý trích dẫn bài báo còn thiếu; Dự đoán cặp sản phẩm mua kèm
- **Độ khó:** Vừa: cần giải thích PPR và attention theo cặp, nhưng có sẵn lớp trong PyG
- **Rủi ro:** README nói ogbl-citation2 và ogbl-ddi cần hơn 32 GB GPU, nên chỉ dùng đồ thị nhỏ; cài torch_sparse/torch_scatter dễ lệch phiên bản

### 3. [GraphMAE: Self-Supervised Masked Graph Autoencoders](https://doi.org/10.1145/3534678.3539321)

Zhenyu Hou và cộng sự, KDD 2022, track RT. [arXiv](https://arxiv.org/abs/2205.10803).

Học tự giám sát trên đồ thị: che đặc trưng nút rồi tái tạo lại bằng autoencoder với sai số cosine có hệ số, thay cho học tương phản phức tạp.

- **Code:** <https://github.com/THUDM/GraphMAE> (596 sao, có file LICENSE MIT (GitHub không tự nhận dạng), push cuối 2023-04-12. Repo chính thức: URL nằm trong tóm tắt, README ghi KDD'22. Có nhánh pyg; đã đọc README, chưa chạy.)
- **Dữ liệu:** Cora, CiteSeer, PubMed, ogbn-arxiv; đồ thị nhỏ kiểu TU; phân tử trong thư mục chem
- **Gợi ý 3 ứng dụng:** Phân loại nút khi ít nhãn trên mạng trích dẫn; Phân loại đồ thị protein hoặc phân tử; Dùng embedding học được để phân cụm cộng đồng và trực quan hóa
- **Độ khó:** Vừa: ý tưởng giống BERT nên dễ giảng, kích thước Cora hợp T4
- **Rủi ro:** Nhánh chính cần DGL bản cũ, khó cài trên Colab; nên dùng nhánh pyg. Mã không cập nhật từ 2023

### 4. [All in One: Multi-Task Prompting for Graph Neural Networks](https://doi.org/10.1145/3580305.3599256)

Xiangguo Sun và cộng sự, KDD 2023, track RT. [arXiv](https://arxiv.org/abs/2307.01504).

Mang ý tưởng prompt của NLP sang đồ thị: gắn đồ thị prompt vào đầu vào để một GNN tiền huấn luyện phục vụ được cả tác vụ mức nút, cạnh và đồ thị, tránh chuyển giao tiêu cực.

- **Code:** <https://github.com/sheldonresearch/ProG> (587 sao, MIT, push cuối 2026-06-02. Thư viện graph prompt; README trích dẫn bài này và có chiến lược 'All-in-one'. Bản hiện tại là ProG-V2, là phiên bản mở rộng chứ không phải mã gốc nguyên trạng; chưa chạy.)
- **Dữ liệu:** Cora, CiteSeer, PubMed, Wisconsin, MUTAG, PROTEINS, IMDB-BINARY
- **Gợi ý 3 ứng dụng:** Phân loại nút few-shot (Cora 1/3/5-shot); Dự đoán liên kết few-shot; Phân loại đồ thị phân tử few-shot (MUTAG/PROTEINS)
- **Độ khó:** Vừa: README có lệnh mẫu với --device cpu; phải giảng thêm tiền huấn luyện và meta-learning
- **Rủi ro:** Kết quả few-shot dao động mạnh, và ProG-V2 có thể không tái lập đúng số liệu trong bài gốc

### 5. [GraphStorm: All-in-one Graph Machine Learning Framework for Industry Applications](https://doi.org/10.1145/3637528.3671603)

Da Zheng và cộng sự, KDD 2024, track ADS. [arXiv](https://arxiv.org/abs/2406.06022).

Khung học máy trên đồ thị của AWS: dựng đồ thị, huấn luyện và suy luận bằng một lệnh, cùng cấu hình chạy từ một máy tới đồ thị hàng tỷ nút.

- **Code:** <https://github.com/awslabs/graphstorm> (462 sao, Apache-2.0, push cuối 2026-12-18. Repo chính thức: URL trong tóm tắt, README dẫn link bài báo. README có hướng dẫn cài pip cho CPU và GPU; chưa chạy.)
- **Dữ liệu:** ogbn-arxiv (có ví dụ trong README); bảng dữ liệu tự dựng thành đồ thị
- **Gợi ý 3 ứng dụng:** Phân loại bài báo (ogbn-arxiv); Dự đoán liên kết khách hàng - sản phẩm; Phân loại tài khoản rủi ro trên đồ thị giao dịch
- **Độ khó:** Vừa: nhiều cấu hình nhưng ít phải viết mã
- **Rủi ro:** Phụ thuộc torch 2.3 và DGL, dễ xung đột với Python của Colab; điểm mạnh về quy mô khó thể hiện trên một T4

### 6. [RAG vs. GraphRAG: A Systematic Evaluation and Key Insights](https://doi.org/10.1145/3770855.3817575)

Haoyu Han và cộng sự, KDD 2026, track D&B. [arXiv](https://arxiv.org/abs/2502.11371).

So sánh có hệ thống RAG thường và GraphRAG trên hỏi đáp và tóm tắt theo truy vấn với quy trình đánh giá thống nhất, chỉ ra điểm mạnh riêng của từng loại.

- **Code:** <https://github.com/haoyuhan1/RAGvsGraphRAG> (3 sao, không khai báo license, push cuối 2026-02-27. Repo chính thức: URL trong tóm tắt, README mô tả đúng benchmark. Đã xem mã retrieval.py; chưa chạy.)
- **Dữ liệu:** MultiHop-RAG, HotpotQA, NQ, NovelQA, các bộ tóm tắt SQuALITY/QMSum (kiểm lại giấy phép từng bộ)
- **Gợi ý 3 ứng dụng:** Hỏi đáp quy chế đào tạo của trường; Hỏi đáp nhiều bước trên tập tin tức; Tóm tắt biên bản họp theo câu hỏi
- **Độ khó:** Khó: ý tưởng dễ giảng nhưng nhiều thư viện và phải dựng chỉ mục bằng LLM
- **Rủi ro:** Mã mặc định dùng embedding và LLM của OpenAI (tốn phí) cùng Llama-3.1-8B qua vLLM với ngữ cảnh 100.000 token, phải sửa và thu nhỏ để vừa T4

### 7. [GraphWorld](https://doi.org/10.1145/3534678.3539203)

John Palowitch và cộng sự, KDD 2022, track ADS. [arXiv](https://arxiv.org/abs/2203.00112).

Đánh giá GNN trên vài bộ dữ liệu quen thuộc là chưa đủ. GraphWorld sinh hàng loạt đồ thị tổng hợp đa dạng về thống kê để xem thứ hạng mô hình thay đổi thế nào.

- **Code:** <https://github.com/google-research/graphworld> (181 sao, Apache-2.0, đã archive (chỉ đọc), push cuối 2023-11-02. Repo chính thức: README ghi được nhận tại KDD 2022. Ví dụ nhỏ sinh 500 đồ thị SBM, README ước tính khoảng 5 phút trên máy cá nhân; chưa chạy.)
- **Dữ liệu:** Đồ thị tổng hợp tự sinh (SBM), không cần tải dữ liệu
- **Gợi ý 3 ứng dụng:** Chọn GNN phù hợp theo mức đồng loại của đồ thị; Kiểm tra độ bền mô hình khi đồ thị thưa hoặc nhiễu; Sinh dữ liệu thay thế khi đồ thị thật không chia sẻ được
- **Độ khó:** Vừa: khái niệm dễ, CPU đủ cho ví dụ nhỏ
- **Rủi ro:** Quy trình cần Docker, thường không dùng được trên Colab/Kaggle; có thể phải viết lại bản rút gọn bằng PyG

### 8. [Hierarchical Lexical Graph for Enhanced Multi-Hop Retrieval](https://doi.org/10.1145/3711896.3737233)

Abdellah Ghassel và cộng sự, KDD 2025, track ADS. [arXiv](https://arxiv.org/abs/2506.08074).

RAG yếu khi câu trả lời nằm rải ở nhiều tài liệu. Bài dựng đồ thị từ vựng ba tầng (mệnh đề, chủ đề, thực thể) và hai bộ truy hồi đi theo đồ thị đó.

- **Code:** <https://github.com/awslabs/graphrag-toolkit> (488 sao, Apache-2.0, push cuối 2026-12-23. Repo chính thức: URL trong tóm tắt, README dẫn arXiv 2506.08074. Đã đọc README của lexical-graph; chưa chạy.)
- **Dữ liệu:** Tài liệu văn bản tự chọn; có thể dùng bộ hỏi đáp nhiều bước công khai như HotpotQA hoặc MultiHop-RAG
- **Gợi ý 3 ứng dụng:** Tra cứu tài liệu kỹ thuật nội bộ; Hỏi đáp chéo nhiều văn bản quy định; Tổng hợp thông tin từ nhiều bài báo khoa học
- **Độ khó:** Khó: cần kho đồ thị, kho vector và LLM
- **Rủi ro:** Hỗ trợ sẵn nghiêng về AWS (Bedrock, Neptune); muốn miễn phí phải tự nối Neo4j, pgvector và LLM mở

