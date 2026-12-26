# 16. Khai thác đồ thị (graph mining)

> Kiến thức nền, chưa đối chiếu với slide của lớp. Phần tìm đồ thị con phổ biến nối tiếp [note 14](14-itemset-va-mau-tuan-tu.md).

## 16.1. Ý chính

- Nhiều dữ liệu có giá trị nằm ở **quan hệ**: ai quen ai, tài khoản nào chuyển tiền cho tài khoản nào, trang nào dẫn tới trang nào.
- Bảng thông thường coi mỗi dòng là độc lập. Đồ thị thì ngược lại: **láng giềng nói lên nhiều điều về một đỉnh**.
- Graph mining gồm hai kiểu đầu vào: **một đồ thị lớn** (mạng xã hội), hoặc **nhiều đồ thị nhỏ** (mỗi phân tử một đồ thị).

| Bài toán | Câu hỏi | Phương pháp tiêu biểu | Mục |
|---|---|---|---|
| Đo độ quan trọng | Đỉnh nào quan trọng? | Bậc, betweenness, PageRank | 16.3 |
| Phát hiện cộng đồng | Nhóm nào gắn chặt với nhau? | Louvain, Leiden, phân cụm phổ | 16.4 |
| Dự đoán liên kết | Cặp nào sẽ hoặc nên nối? | Adamic–Adar, node2vec, GNN | 16.5 |
| Đồ thị con phổ biến | Cấu trúc nào lặp lại nhiều? | AGM, FSG, gSpan | 16.6 |
| Phân lớp đỉnh, đồ thị | Tài khoản này gian lận? Phân tử này độc? | GCN, GraphSAGE, GIN | 16.7 |
| Lan truyền ảnh hưởng | Chọn k người nào để tin lan xa nhất? | Thuật toán tham lam (Kempe, 2003) | |
| Phát hiện bất thường | Cụm nào đáng ngờ? | Đồ thị con dày đặc, GNN | |

## 16.2. Khái niệm cần nhớ

Đồ thị G = (V, E) có n đỉnh và m cạnh. Có thể **có hướng** (theo dõi), **có trọng số** (số tiền), **dị thể** (nhiều loại đỉnh, cạnh: khách – mua – sản phẩm), hoặc **động** (thay đổi theo thời gian).

Ví dụ dùng suốt note: hai tam giác nối nhau bằng cạnh C–D.

```mermaid
graph LR
  A --- B
  A --- C
  B --- C
  C --- D
  D --- E
  D --- F
  E --- F
```

| Khái niệm | Nghĩa | Trong ví dụ |
|---|---|---|
| Bậc (degree) | Số láng giềng | A, B, E, F: 2; C, D: 3 |
| Mật độ | m / [n(n − 1)/2] | 7/15 ≈ 0,47 |
| Hệ số cụm (clustering coefficient) | Trong các cặp láng giềng của đỉnh, bao nhiêu cặp quen nhau | A: 1/1 = 1; C: 1/3 (chỉ có A–B) |
| Đường đi ngắn nhất | Số cạnh ít nhất giữa hai đỉnh | A đến E: 3 |

**Mạng thật thường** thưa, hệ số cụm cao, đường đi ngắn ("thế giới nhỏ") và bậc rất lệch: đa số đỉnh có ít cạnh, vài **hub** có rất nhiều. Vì vậy "bậc trung bình" dễ gây hiểu nhầm (hình D bên dưới).

**Lưu trữ:** ma trận kề tốn n² ô nên chỉ hợp với đồ thị nhỏ. Đồ thị lớn dùng danh sách kề hoặc ma trận thưa.

## 16.3. Đỉnh nào quan trọng?

"Quan trọng" có nhiều nghĩa, mỗi độ đo trả lời một câu:

| Độ đo | Câu hỏi | Trong ví dụ |
|---|---|---|
| Bậc | Quen nhiều người không? | C, D: 3 |
| Trung gian (betweenness) | Có nằm trên đường đi giữa người khác không? | C, D: 6; còn lại 0 |
| Gần (closeness) | Tới mọi người có nhanh không? | C, D: 5/7 ≈ 0,71; còn lại 0,5 |
| PageRank | Có được đỉnh **quan trọng** trỏ tới không? | Xem dưới |

Betweenness của C: các cặp (A hoặc B) với (D, E, F) đều phải qua C, tức 2 × 3 = 6.

**PageRank** mô phỏng người lướt web: với xác suất α = 0,85 đi theo một liên kết ngẫu nhiên, còn lại nhảy tới trang bất kỳ.

```math
PR(v) = \frac{1 - \alpha}{n} + \alpha \sum_{u \to v} \frac{PR(u)}{\text{bậc ra}(u)}
```

**Tính tay.** Ba trang: A → B, A → C, B → C, C → A. Bắt đầu từ 1/3 mỗi trang.

| Vòng | A | B | C |
|---|---|---|---|
| 0 | 0,333 | 0,333 | 0,333 |
| 1 | 0,05 + 0,85 × 0,333 = 0,333 | 0,05 + 0,85 × 0,167 = 0,192 | 0,05 + 0,85 × (0,167 + 0,333) = 0,475 |
| Hội tụ | 0,388 | 0,215 | **0,397** |

C đứng đầu vì có hai trang trỏ tới. A chỉ có một, nhưng đó là C nên vẫn gần bằng.

## 16.4. Phát hiện cộng đồng

**Cộng đồng**: nhóm đỉnh nối với nhau nhiều hơn mức ngẫu nhiên. **Modularity** Q đo điều đó:

```math
Q = \sum_{c} \left[ \frac{L_c}{m} - \left( \frac{d_c}{2m} \right)^2 \right]
```

L_c là số cạnh trong nhóm c, d_c là tổng bậc của nhóm. Phần trừ là tỷ lệ kỳ vọng nếu nối ngẫu nhiên mà giữ nguyên bậc.

**Tính tay** với m = 7:

| Cách chia | Tính | Q |
|---|---|---|
| {A, B, C}, {D, E, F} | 2 × [3/7 − (7/14)²] | **0,357** |
| {A, B}, {C, D, E, F} | [1/7 − (4/14)²] + [4/7 − (10/14)²] = 0,061 + 0,061 | 0,122 |
| Tất cả một nhóm | 7/7 − 1² | 0 |

| Thuật toán | Ý tưởng | Lưu ý |
|---|---|---|
| Girvan–Newman | Bỏ dần cạnh có betweenness cao nhất (ở đây là C–D) | Dễ hiểu, chậm |
| **Louvain** | Chuyển từng đỉnh để tăng Q, gộp nhóm, lặp lại | Rất nhanh; kết quả phụ thuộc thứ tự duyệt |
| **Leiden** | Sửa Louvain, đảm bảo mỗi nhóm liên thông | Nên dùng thay Louvain |
| Phân cụm phổ | Dùng véc-tơ riêng của Laplacian | Phải chọn số nhóm |
| Lan truyền nhãn | Mỗi đỉnh theo nhãn đông nhất quanh nó | Nhanh, kém ổn định |

**Giới hạn phân giải:** tối đa Q có thể gộp các cộng đồng nhỏ trong mạng lớn. Có thể chỉnh bằng tham số `resolution`.

## 16.5. Dự đoán liên kết

Cho điểm mỗi cặp chưa nối, điểm cao thì dễ có cạnh. Γ(x) là tập láng giềng của x.

| Điểm | Công thức | A–D | A–E |
|---|---|---|---|
| Láng giềng chung | số phần tử của Γ(x) ∩ Γ(y) | 1 (là C) | 0 |
| Jaccard | giao chia hợp | 1/4 = 0,25 | 0 |
| Adamic–Adar | Σ 1/ln(bậc của láng giềng chung) | 1/ln 3 ≈ 0,91 | 0 |
| Tích bậc (preferential attachment) | bậc(x) × bậc(y) | 6 | 4 |

Adamic–Adar cho láng giềng chung **ít bạn** nặng ký hơn: cùng quen một người kín tiếng nói lên nhiều hơn cùng theo dõi một người nổi tiếng.

**Đánh giá đúng cách:** giấu một phần cạnh, tính điểm **chỉ trên phần còn lại**, rồi xem cạnh bị giấu có điểm cao hơn cặp không nối hay không. Đồ thị có thời gian thì giấu các cạnh **mới nhất**.

## 16.6. Đồ thị con phổ biến

Giống itemset, nhưng mẫu là một **cấu trúc**. Support = số đồ thị chứa mẫu, ví dụ nhóm nguyên tử có trong 70% phân tử có tác dụng. Tính chất Apriori vẫn đúng: đồ thị con của một mẫu phổ biến cũng phổ biến.

| Thuật toán | Giống | Cách làm |
|---|---|---|
| AGM, FSG | Apriori | Ghép mẫu cỡ k thành cỡ k + 1, rồi đếm |
| **gSpan** (2002) | FP-Growth | Nối dài từng cạnh theo DFS; mã DFS nhỏ nhất giúp không xét trùng một mẫu |

**Khó hơn itemset ở đâu?** Kiểm tra một đồ thị có chứa mẫu hay không (đẳng cấu đồ thị con) là bài toán **NP-đầy đủ**.

**Khi chỉ có một đồ thị lớn**, đếm số lần xuất hiện làm hỏng tính chất Apriori. Ví dụ một đỉnh X nối với 5 đỉnh Y:

- Mẫu "X" xuất hiện 1 lần, nhưng mẫu lớn hơn "X–Y" lại xuất hiện 5 lần.
- Cách sửa thường dùng là **MNI**: với mỗi vị trí trong mẫu, đếm số đỉnh khác nhau từng đứng ở đó, rồi lấy nhỏ nhất. "X–Y" có MNI = min(1, 5) = 1.

**Motif** là mẫu nhỏ xuất hiện **nhiều hơn mức ngẫu nhiên**, không chỉ là nhiều. Ví dụ vòng chuyển tiền khép kín A → B → C → A.

## 16.7. Từ đặc trưng thủ công tới GNN

| Thế hệ | Ý tưởng | Ví dụ | Hạn chế |
|---|---|---|---|
| Đặc trưng thủ công | Bậc, hệ số cụm, PageRank đưa vào bảng | Kết hợp với cây quyết định | Phải tự nghĩ |
| Embedding | Đi bộ ngẫu nhiên trên đồ thị, coi đường đi như câu văn | DeepWalk (2014), node2vec (2016) | Đỉnh mới phải học lại; bỏ qua đặc trưng đỉnh |
| **GNN** | Mỗi lớp gộp thông tin từ láng giềng | GCN, GraphSAGE (2017), GIN (2019) | Khó giải thích, tốn tài nguyên |

**Một lớp GNN đơn giản nhất**: lấy trung bình của chính mình và láng giềng (chưa có trọng số học). Cho A, B, C giá trị 1; D, E, F giá trị 0.

- C mới = (1 + 1 + 1 + 0)/4 = 0,75
- D mới = (0 + 1 + 0 + 0)/4 = 0,25
- A mới = 1; E mới = 0

Đỉnh ở ranh giới bắt đầu "pha" thông tin từ nhóm kia. Qua k lớp, mỗi đỉnh nhìn được tới k bước. Quá nhiều lớp thì các đỉnh giống hệt nhau, gọi là **over-smoothing**, nên nhiều GNN chỉ dùng 2–3 lớp.

**Lưu ý:** GNN cơ bản hợp khi láng giềng thường **cùng loại** (homophily). Với gian lận, kẻ gian thường nối với người thật nên cần biến thể khác.

## 16.8. Thí nghiệm

Karate club (Zachary, 1977): 34 thành viên, 78 quan hệ. Câu lạc bộ sau đó **tách làm hai phe**, nên ta có đáp án để so. Dữ liệu có sẵn trong `networkx`, bỏ trọng số cạnh.

![Bốn biểu đồ: A là mạng karate với bốn cụm Louvain và hai phe thật; B là bốn độ trung tâm của tám đỉnh bậc cao nhất; C là AUC dự đoán cạnh bị giấu, từ 0,60 đến 0,69; D là phân bố bậc của mạng gắn kết ưu tiên có đuôi dài hơn hẳn mạng ngẫu nhiên](figures/16-graph-mining.png)

**Phát hiện cộng đồng:**

| Cách chia | Số nhóm | Modularity Q | Khớp hai phe thật (ARI) |
|---|---|---|---|
| Louvain, Q cao nhất trong 100 seed | 4 | **0,420** | 0,46 |
| Girvan–Newman, dừng ở 2 nhóm | 2 | 0,360 | **0,77** |
| Phân cụm phổ, 2 nhóm | 2 | 0,360 | **0,77** |
| Hai phe thật | 2 | 0,358 | 1,00 |

ARI = 1 là khớp hoàn toàn, khoảng 0 là như chia bừa.

1. **Q cao hơn không có nghĩa là đúng hơn.** Louvain có Q cao nhất nhưng khớp phe thật kém nhất. Hình A cho thấy nó chủ yếu chia nhỏ từng phe, chỉ xếp lẫn đỉnh 8. Đó là một cách nhìn chi tiết hơn, không hẳn là sai.
2. **Louvain đổi theo seed:** 100 lần chạy cho 3 hoặc 4 nhóm, Q từ 0,385 đến 0,420. Nên chạy nhiều lần.
3. **Mỗi độ trung tâm chọn người khác nhau.** Đỉnh 33 đứng đầu về bậc và PageRank, đỉnh 0 đứng đầu về trung gian và gần. Đỉnh 3 có bậc đồng hạng sáu nhưng gần như không làm cầu nối.
4. **Dự đoán cạnh hơn đoán bừa nhưng chưa mạnh:** AUC từ 0,60 (Jaccard) đến 0,69 (resource allocation, một biến thể của Adamic–Adar chia cho bậc thay vì ln của bậc). Độ lệch chuẩn khoảng 0,05–0,08, nên bốn cách đứng đầu **chưa phân biệt được**.
5. **Hub (hình D, đồ thị mô phỏng):** cùng 5.000 đỉnh và bậc trung bình 6, bậc lớn nhất là 295 ở mạng gắn kết ưu tiên, chỉ 17 ở mạng ngẫu nhiên.

**Giới hạn:** mạng rất nhỏ, và là ví dụ kinh điển nên dễ đẹp hơn thực tế. Không thử GNN.

Chạy lại: [`code/graph_mining.py`](code/graph_mining.py). Script cũng in lại các ví dụ tính tay ở 16.2–16.5.

## 16.9. Lỗi hay gặp

- **Rò rỉ khi dự đoán cạnh:** tính đặc trưng hoặc embedding trên đồ thị còn cả cạnh test.
- **Chia train/test đỉnh ngẫu nhiên** khi dữ liệu có thời gian, để mô hình thấy cạnh của tương lai.
- **Chỉ báo AUC với đồ thị rất thưa.** Cặp không nối nhiều áp đảo; nên thêm Hits@K hoặc average precision.
- **Dựng đồ thị tùy tiện.** Chọn đỉnh, cạnh, ngưỡng khác nhau thì ra kết quả khác nhau. Phải ghi rõ cạnh nghĩa là gì.
- **Tin hình vẽ.** Cách bố trí đỉnh do thuật toán vẽ quyết định; hai đỉnh gần nhau trên hình chưa chắc liên quan.
- **Dùng GNN ngay.** Nên có mốc là đặc trưng thủ công hoặc MLP bỏ qua cạnh, để biết đồ thị có thật sự giúp không.
- **Quyền riêng tư:** quan hệ có thể lộ danh tính dù đã xóa tên.

## 16.10. Ứng dụng và gợi ý đồ án

| Lĩnh vực | Đỉnh – cạnh | Bài toán |
|---|---|---|
| Ngân hàng | Tài khoản – chuyển tiền | Tìm vòng gian lận |
| Thương mại điện tử | Khách – mua – sản phẩm | Gợi ý (dự đoán liên kết) |
| Dược | Nguyên tử – liên kết hóa học | Dự đoán tính chất phân tử |
| Giao thông | Nút giao – đường | Dự báo lưu lượng |
| Tri thức | Thực thể – quan hệ | Hỏi đáp, GraphRAG |

**Gợi ý ba ứng dụng trên một mã nguồn:** dự đoán liên kết để gợi ý bạn bè, gợi ý sản phẩm, và gợi ý trích dẫn bài báo. Đồ thị cũng là nhóm đông nhất trong danh mục paper của repo (503 bài); danh sách nên xem trước ở [`papers/01-do-thi/`](../../papers/01-do-thi/README.md).

**Công cụ:** [NetworkX](https://networkx.org/) để học và đồ thị nhỏ, [igraph](https://igraph.org/) khi cần nhanh hơn, [PyTorch Geometric](https://pytorch-geometric.readthedocs.io/) cho GNN.

## 16.11. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), chọn theo **tiêu đề**, cần đọc bài trước khi trích dẫn.

| Paper | Năm | Track |
|---|---|---|
| [Analyzing Online Transaction Networks with Network Motifs](https://doi.org/10.1145/3534678.3539096) | 2022 | Ứng dụng |
| [GraphMAE: Self-Supervised Masked Graph Autoencoders](https://doi.org/10.1145/3534678.3539321) | 2022 | Nghiên cứu |
| [Less is More: SlimG for Accurate, Robust, and Interpretable Graph Mining](https://doi.org/10.1145/3580305.3599413) | 2023 | Nghiên cứu |
| [Capacity Constrained Influence Maximization in Social Networks](https://doi.org/10.1145/3580305.3599267) | 2023 | Nghiên cứu |
| [LPFormer: An Adaptive Graph Transformer for Link Prediction](https://doi.org/10.1145/3637528.3672025) | 2024 | Nghiên cứu |
| [Paths2Pair: Meta-path Based Link Prediction in Billion-Scale Commercial Heterogeneous Graphs](https://doi.org/10.1145/3637528.3671563) | 2024 | Ứng dụng |
| [Pre-train and Refine: Towards Higher Efficiency in K-Agnostic Community Detection without Quality Degradation](https://doi.org/10.1145/3637528.3671686) | 2024 | Nghiên cứu |
| [FLEXIS: FLEXible Frequent Subgraph Mining using Maximal Independent Sets](https://doi.org/10.1145/3711896.3736966) | 2025 | Nghiên cứu |
| [RAG vs. GraphRAG: A Systematic Evaluation and Key Insights](https://doi.org/10.1145/3770855.3817575) | 2026 | Nghiên cứu |

## 16.12. Tự kiểm tra

1. Thêm cạnh A–D vào đồ thị ví dụ. Hệ số cụm của C bằng bao nhiêu?
2. Vì sao trong một đồ thị lớn không thể dùng số lần xuất hiện làm support?
3. Hai cách chia cộng đồng có Q = 0,42 và 0,36. Chọn ngay cách đầu được không?
4. Muốn tìm người mà nếu nghỉ việc thì hai phòng ban mất liên lạc, dùng độ đo nào?

<details>
<summary>Đáp án</summary>

1. Láng giềng của C vẫn là A, B, D. Các cặp quen nhau: A–B, A–D. Hệ số cụm = 2/3.
2. Vì mẫu lớn có thể xuất hiện nhiều hơn mẫu con của nó, làm mất tính chất Apriori nên không tỉa được. Dùng MNI thay thế.
3. Không. Q chỉ đo cấu trúc so với ngẫu nhiên. Cần xem mục đích, độ ổn định qua nhiều seed và thông tin bên ngoài.
4. Betweenness.

</details>

## Liên kết trong repo

- Itemset, tính chất Apriori: [note 14](14-itemset-va-mau-tuan-tu.md)
- Các bài toán khai thác: [note 5](05-cac-bai-toan-khai-thac.md)
- Dữ liệu có liên kết trong phương pháp luận: [note 15](15-mining-methodology.md), mục 15.2
- Toán (repo `math-for-ml`): [xích Markov, Laplacian và phân cụm phổ](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/phu-luc/xich-markov-va-do-thi.md), [trị riêng và PageRank](https://github.com/Heavenly-Secrets-Sect/math-for-ml/blob/main/tuan-1-dai-so-tuyen-tinh/ngay-06-tri-rieng-vector-rieng.md)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B10.
