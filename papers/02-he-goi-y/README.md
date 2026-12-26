# Hệ gợi ý

429 bài: [nghiên cứu](nghien-cuu.md) 251, [ứng dụng](ung-dung.md) 178. Quy ước và cách phân loại: [`../README.md`](../README.md).

| Năm | Nghiên cứu | Ứng dụng |
|---|---|---|
| 2022 | 23 | 32 |
| 2023 | 28 | 34 |
| 2024 | 50 | 27 |
| 2025 | 59 | 36 |
| 2026 | 91 | 49 |

## Hướng con

- Gợi ý sinh và semantic ID: mã hóa món thành token rồi sinh món kế tiếp; tăng mạnh từ 2025 (RPG, SIDReasoner, ReSOT).
- LLM và mô hình ngôn ngữ cho gợi ý: biểu diễn món bằng văn bản, kết hợp tín hiệu cộng tác, xử lý khởi động lạnh (UniSRec, Recformer, A-LLMRec, LLM2Rec).
- Lọc cộng tác và học tương phản: đồ thị, hàm mất mát, khử nhiễu phản hồi ngầm (DirectAU, AdaGCL, SL@K).
- Dự đoán CTR và mở rộng quy mô: tương tác đặc trưng, chuỗi hành vi dài, scaling law trong công nghiệp (TWIN, FCN, MixFormer, Kunlun).
- Gợi ý đa miền, đa hành vi, đa nhiệm: chuyển tri thức và tránh chuyển giao tiêu cực (CCDR, PEPNet, HorizonRec).
- Gợi ý có trách nhiệm và mục tiêu dài hạn: khử thiên lệch, đa dạng, công bằng, liên kết riêng tư, giữ chân người dùng.

## Bài nên xem trước

Xếp theo mức nên chọn để làm demo. "Gợi ý 3 ứng dụng" là đề xuất, không phải khẳng định của bài báo.

| # | Bài | Năm | Loại | Độ khó |
|---|---|---|---|---|
| 1 | Towards Representation Alignment and Uniformity in Collaborative Filtering | 2022 | Nghiên cứu | Dễ |
| 2 | Breaking the Top- K Barrier: Advancing Top- K Ranking Metrics Optimization in Recommender Systems | 2025 | Nghiên cứu | Vừa |
| 3 | ERASE: Benchmarking Feature Selection Methods for Deep Recommender Systems | 2024 | Ứng dụng | Dễ đến Vừa |
| 4 | FCN: Fusing Exponential and Linear Cross Network for Click-Through Rate Prediction | 2026 | Nghiên cứu | Vừa |
| 5 | Generating Long Semantic IDs in Parallel for Recommendation | 2025 | Nghiên cứu | Vừa |
| 6 | Adaptive Graph Contrastive Learning for Recommendation | 2023 | Ứng dụng | Vừa |
| 7 | MerRec: A Large-scale Multipurpose Mercari Dataset for Consumer-to-Consumer Recommendation Systems | 2025 | Ứng dụng | Vừa |
| 8 | Large Language Models meet Collaborative Filtering: An Efficient All-round LLM-based Recommender System | 2024 | Nghiên cứu | Khó |

### 1. [Towards Representation Alignment and Uniformity in Collaborative Filtering](https://doi.org/10.1145/3534678.3539253)

Chenyang Wang và cộng sự, KDD 2022, track RT. [arXiv](https://arxiv.org/abs/2206.12811).

Phân tích lọc cộng tác qua hai tính chất của embedding: alignment (người dùng gần món họ thích) và uniformity (embedding trải đều trên mặt cầu). Đề xuất hàm mất mát DirectAU tối ưu trực tiếp hai tính chất này, chỉ cần mô hình matrix factorization đơn giản.

- **Code:** <https://github.com/THUwangcy/DirectAU> (73 sao, MIT, push cuối 2022-10-27. Official: README ghi rõ tên bài KDD'22 và arXiv trỏ tới repo. Dựa trên RecBole; đã xem README và danh sách file qua GitHub API, chưa chạy.)
- **Dữ liệu:** Beauty (4 MB), Gowalla (11 MB), Yelp (17 MB) có sẵn trong repo; thêm bộ khác theo định dạng atomic file của RecBole.
- **Gợi ý 3 ứng dụng:** Gợi ý mỹ phẩm (Beauty); Gợi ý địa điểm check-in (Gowalla); Gợi ý quán ăn, dịch vụ (Yelp)
- **Độ khó:** Dễ: hàm mất mát khoảng 10 dòng, mô hình nhỏ, dữ liệu kèm sẵn.
- **Rủi ro:** Repo không cập nhật từ 2022 nên bản RecBole kèm theo có thể xung đột với PyTorch/NumPy mới trên Colab; dự phòng: tự viết lại MF + loss.

### 2. [Breaking the Top- K Barrier: Advancing Top- K Ranking Metrics Optimization in Recommender Systems](https://doi.org/10.1145/3711896.3736866)

Weiqin Yang và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2508.05673).

NDCG@K khó tối ưu vì rời rạc và bị cắt ở Top-K. Bài đề xuất hàm mất mát SL@K: dùng kỹ thuật phân vị để xử lý phần cắt Top-K và một cận trên trơn cho NDCG@K; tóm tắt báo cáo cải thiện trung bình 6,03% so với các loss khác.

- **Code:** <https://github.com/Tiny-Snow/IR-Benchmark> (30 sao, GPL-3.0, push cuối 2025-06-07. Official: tóm tắt trỏ tới repo, README nêu tên bài SIGKDD 2025. Có sẵn MF, LightGCN, XSimGCL và các loss BPR, SL, PSL, SL@K; chưa chạy.)
- **Dữ liệu:** Repo dữ liệu đi kèm Tiny-Snow/IR-Benchmark-Dataset: MovieLens-100K/1M, Amazon (Beauty, Health, Electronic...), Douban, Gowalla, Yelp, Food, Yahoo Music; nhiều bộ dưới 5 MB nén.
- **Gợi ý 3 ứng dụng:** Gợi ý phim (MovieLens-1M); Gợi ý sản phẩm (Amazon Health/Electronic); Gợi ý món ăn hoặc âm nhạc (Food, Yahoo Music)
- **Độ khó:** Vừa: chạy một lệnh CLI, dữ liệu xử lý sẵn; phần toán (phân vị, cận trên) cần giải thích kỹ.
- **Rủi ro:** Môi trường cho bằng conda environment.yml, phải cài tay trên Colab; thư mục data là git submodule, nên tải riêng bộ nhỏ thay vì cả repo dữ liệu (khoảng 360 MB).

### 3. [ERASE: Benchmarking Feature Selection Methods for Deep Recommender Systems](https://doi.org/10.1145/3637528.3671571)

Pengyue Jia và cộng sự, KDD 2024, track ADS. [arXiv](https://arxiv.org/abs/2403.12660).

Benchmark so sánh công bằng 11 phương pháp chọn đặc trưng (cả truyền thống lẫn học sâu) cho hệ gợi ý sâu, trên 4 bộ dữ liệu công khai, dữ liệu công nghiệp và một nền tảng thương mại thật.

- **Code:** <https://github.com/Applied-Machine-Learning-Lab/ERASE> (30 sao, Apache-2.0, push cuối 2025-01-02. Official: README trùng tên bài, arXiv trỏ tới repo. fs_run.py có tùy chọn cpu và dataset movielens-1m; chưa chạy.)
- **Dữ liệu:** Hugging Face Jia-py/ERASE_Dataset đã xử lý sẵn: ml-1m.csv 75 MB; Ali-CCP 2,7 GB (zip); Avazu 3,2 GB; Criteo 6,8 GB.
- **Gợi ý 3 ứng dụng:** Chọn đặc trưng dự đoán sở thích phim (ML-1M); Chọn đặc trưng dự đoán click quảng cáo (mẫu con Avazu); Chọn đặc trưng dự đoán click trong TMĐT (mẫu con Ali-CCP)
- **Độ khó:** Dễ đến Vừa: khái niệm quen thuộc, có lasso, GBDT, PCA để đối chiếu; một script chạy chung.
- **Rủi ro:** ML-1M ít trường nên khác biệt giữa các phương pháp có thể nhỏ; Avazu/Criteo cần lấy mẫu con để vừa RAM Colab. Là bài benchmark, không có thuật toán mới.

### 4. [FCN: Fusing Exponential and Linear Cross Network for Click-Through Rate Prediction](https://doi.org/10.1145/3770854.3780177)

Honghao Li và cộng sự, KDD 2026, track RT. [arXiv](https://arxiv.org/abs/2407.13349).

Mô hình dự đoán CTR gồm hai mạng con: ECN học tương tác đặc trưng bậc rất cao (tăng theo hàm mũ với độ sâu) và LCN học bậc thấp, nên không cần dựa vào DNN. Kèm loss Tri-BCE giám sát riêng từng mạng con.

- **Code:** <https://github.com/salmon1802/FCN> (66 sao, không khai báo license, push cuối 2026-05-20. Official: tóm tắt trỏ tới repo; README nêu tên cũ DCNv3. Có config và log huấn luyện; cần FuxiCTR 2.0.1; chưa chạy.)
- **Dữ liệu:** Repo có config cho ML-1M, Avazu, Criteo, KDD12, KKBox, iPinYou; dữ liệu ở reczoo/Datasets. Có thể thêm bộ nhỏ MovielensLatest_x1 (16 MB), Frappe_x1 (2,8 MB) trên Hugging Face nhưng phải tự viết config.
- **Gợi ý 3 ứng dụng:** Dự đoán người xem thích phim (ML-1M); Dự đoán click quảng cáo (mẫu con Avazu hoặc iPinYou); Dự đoán nghe lại bài hát (KKBox)
- **Độ khó:** Vừa: mô hình gọn, công thức cross network dễ trình bày; phải quen FuxiCTR.
- **Rủi ro:** Ghim FuxiCTR 2.0.1 có thể lệch phiên bản Python của Colab; Criteo/Avazu đầy đủ quá nặng, mà trên mẫu con chênh lệch AUC thường rất nhỏ. Không có license.

### 5. [Generating Long Semantic IDs in Parallel for Recommendation](https://doi.org/10.1145/3711896.3736979)

Yupeng Hou và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2506.05781).

Gợi ý bằng semantic ID: mỗi món được mã hóa thành một chuỗi token có nghĩa. RPG dự đoán song song tới 64 token không thứ tự thay vì sinh lần lượt, rồi giải mã có đồ thị dẫn đường; tóm tắt báo cáo NDCG@10 tăng trung bình 12,6% so với baseline sinh.

- **Code:** <https://github.com/facebookresearch/RPG_KDD2025> (149 sao, CC BY-NC 4.0, push cuối 2026-07-02. Official: README nêu tên bài KDD'25. Đã xem README, config và requirements; chưa chạy.)
- **Dữ liệu:** Amazon Reviews 2014: Sports, Beauty, Toys, CDs; script tự tải.
- **Gợi ý 3 ứng dụng:** Gợi ý mỹ phẩm kế tiếp (Beauty); Gợi ý đồ thể thao kế tiếp (Sports); Gợi ý đồ chơi kế tiếp (Toys)
- **Độ khó:** Vừa: Transformer 2 lớp nhỏ, một lệnh chạy; cần giải thích lượng tử hóa và giải mã trên đồ thị.
- **Rủi ro:** Config mặc định dùng embedding OpenAI (cần API key trả phí); phải đổi sang sentence-t5-base đang để dạng chú thích, kết quả có thể khác bài. Cả ba bộ đều là Amazon nên ứng dụng dễ bị xem là giống nhau.

### 6. [Adaptive Graph Contrastive Learning for Recommendation](https://doi.org/10.1145/3580305.3599768)

Yangqin Jiang và cộng sự, KDD 2023, track ADS. [arXiv](https://arxiv.org/abs/2305.10837).

Học tương phản trên đồ thị người dùng–món. AdaGCL dùng hai bộ sinh khung nhìn học được (một mô hình sinh đồ thị, một mô hình khử nhiễu) thay cho tăng cường dữ liệu chọn thủ công, giảm ảnh hưởng của dữ liệu thưa và nhiễu.

- **Code:** <https://github.com/HKUDS/AdaGCL> (69 sao, không khai báo license, push cuối 2024-03-17. Official: README nêu tên bài KDD 2023; cũng được tích hợp vào HKUDS/SSLRec. Chưa chạy.)
- **Dữ liệu:** Last.FM, Yelp, BeerAdvocate có sẵn trong repo (tổng khoảng 28 MB).
- **Gợi ý 3 ứng dụng:** Gợi ý nghệ sĩ âm nhạc (Last.FM); Gợi ý quán ăn, dịch vụ (Yelp); Gợi ý bia, đồ uống (BeerAdvocate)
- **Độ khó:** Vừa: ba bộ dữ liệu khác miền có sẵn, code ít file; cần nền GNN và học tương phản.
- **Rủi ro:** Cần torch-sparse 0.6.17 với torch 1.11, dễ lỗi cài đặt trên Colab. Được xếp ở track ADS nhưng nội dung thiên về phương pháp.

### 7. [MerRec: A Large-scale Multipurpose Mercari Dataset for Consumer-to-Consumer Recommendation Systems](https://doi.org/10.1145/3690624.3709394)

Lichi Li và cộng sự, KDD 2025, track ADS. [arXiv](https://arxiv.org/abs/2402.14230).

Bộ dữ liệu lớn đầu tiên cho gợi ý C2C (người dùng vừa mua vừa bán), lấy từ sàn Mercari trong 6 tháng năm 2023: loại hành động có thời gian, cây danh mục, thuộc tính văn bản. Đánh giá trên ba bài toán gợi ý.

- **Code:** <https://github.com/mercari/mercari-ml-merrec-pub-us> (33 sao, MIT, push cuối 2024-07-18. Official: README nêu tên bài, tóm tắt trỏ tới repo. Có lệnh chạy GRU4Rec, SASRec, BERT4Rec, DeepFM, DCN và đa nhiệm; chưa chạy.)
- **Dữ liệu:** Hugging Face mercari-us/merrec (CC BY-NC 4.0, không cần xin quyền), chia nhiều file parquet; các file đầu khoảng 70 MB nên có thể chỉ tải vài file.
- **Gợi ý 3 ứng dụng:** Gợi ý món tiếp theo trong phiên; Dự đoán click (CTR); Đa nhiệm trên nhiều loại hành động, ví dụ click và mua
- **Độ khó:** Vừa: ba bài toán có sẵn lệnh; công sức chính là lấy mẫu và tiền xử lý.
- **Rủi ro:** Toàn bộ dữ liệu cỡ tỷ dòng, bắt buộc lấy mẫu nên số liệu không so được với bài; ba ứng dụng cùng một nguồn dữ liệu; ít thuật toán mới để trình bày.

### 8. [Large Language Models meet Collaborative Filtering: An Efficient All-round LLM-based Recommender System](https://doi.org/10.1145/3637528.3671931)

Sein Kim và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2404.11343).

A-LLMRec đưa embedding người dùng/món từ một mô hình lọc cộng tác đã huấn luyện vào LLM, nhờ đó tốt ở cả tình huống lạnh (ít tương tác) lẫn ấm mà không cần tinh chỉnh LLM nặng.

- **Code:** <https://github.com/ghdtjr/A-LLMRec> (173 sao, không khai báo license, push cuối 2025-04-01. Official: README nêu tên bài KDD 2024, tóm tắt trỏ tới repo. Mã nạp OPT-6.7B ở 8-bit; chưa chạy.)
- **Dữ liệu:** Amazon Review 2018 (README dùng Movies_and_TV); nên chọn danh mục nhỏ hơn.
- **Gợi ý 3 ứng dụng:** Gợi ý phim cho món mới (cold item); Gợi ý cho người dùng mới (cold user); Chuyển miền giữa hai danh mục sản phẩm
- **Độ khó:** Khó: ba bước huấn luyện (SASRec, stage 1, stage 2) cộng suy luận LLM.
- **Rủi ro:** OPT-6.7B 8-bit sát giới hạn T4 16 GB và chậm; bitsandbytes/transformers ghim bản cũ. Có thể phải đổi LLM nhỏ hơn và giảm dữ liệu.

