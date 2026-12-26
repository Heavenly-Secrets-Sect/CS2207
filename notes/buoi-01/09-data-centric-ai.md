# 9. Data-centric AI

> Kiến thức nền, chưa đối chiếu với slide của lớp. Phần so sánh hai hướng và cách chọn hướng: [note 8](08-model-centric-ai.md).

## 9.1. Ý chính

- **Data-centric AI** là **thiết kế và cải thiện dữ liệu một cách có hệ thống** để xây hệ thống AI, thường giữ nguyên mô hình.
- Khác **data-driven** (dựa vào dữ liệu để ra quyết định): data-driven dùng dữ liệu, data-centric **sửa** dữ liệu (Zha và cộng sự).
- Không phải "càng nhiều dữ liệu càng tốt". Trọng tâm là đúng nhãn, đủ độ phủ, nhất quán.
- Khác tiền xử lý thông thường ở chỗ làm **lặp lại**, dựa trên lỗi của mô hình, và có đo lường.

## 9.2. Ba nhóm việc

Theo khảo sát của Zha và cộng sự (ACM Computing Surveys, 2025):

| Nhóm | Mục tiêu | Việc cụ thể |
|---|---|---|
| **Phát triển dữ liệu huấn luyện** | Dữ liệu train giàu và tốt | Thu thập, gán nhãn, chuẩn bị, rút gọn, tăng cường |
| **Phát triển dữ liệu suy luận** | Dữ liệu để đánh giá và khai thác mô hình | Chia lát (slicing), dữ liệu ngoài phân phối, mẫu đối kháng, prompt |
| **Bảo trì dữ liệu** | Giữ dữ liệu tốt theo thời gian | Hiểu dữ liệu, đảm bảo chất lượng, lưu trữ và truy xuất |

Nhóm thứ hai hay bị quên: **tập test cũng là dữ liệu cần được thiết kế**.

## 9.3. Vòng lặp data-centric

```mermaid
flowchart LR
    A[(Dữ liệu v1)] --> B[Huấn luyện<br/>mô hình cố định]
    B --> C[Đo theo từng<br/>lát dữ liệu]
    C --> D[Phân tích lỗi:<br/>nhãn, độ phủ, nhiễu]
    D --> E[Sửa dữ liệu<br/>có mục tiêu]
    E --> F[(Dữ liệu v2)]
    F --> B
    C -- đạt --> G[Triển khai,<br/>theo dõi drift]
    G -. phân phối đổi .-> D
```

Mỗi vòng chỉ sửa **một loại lỗi**, lưu phiên bản dữ liệu, và so trên cùng một tập test. Nếu tập test có nhãn sai thì sửa test riêng, rồi chấm lại **mọi** phiên bản.

## 9.4. Chất lượng dữ liệu

| Khía cạnh | Câu hỏi | Cách đo |
|---|---|---|
| Đúng nhãn | Nhãn có đúng không? | Kiểm tra mẫu ngẫu nhiên, confident learning |
| Nhất quán | Hai người gán có giống nhau không? | Cohen's kappa |
| Đầy đủ | Có thiếu giá trị không? | Tỷ lệ thiếu theo cột và theo nhóm |
| Độ phủ | Trường hợp hiếm có đủ mẫu không? | Số mẫu và độ chính xác của từng lát |
| Không trùng | Có bản sao, nhất là giữa train và test? | Băm, MinHash |
| Kịp thời | Phân phối còn giống lúc huấn luyện? | PSI, kiểm định Kolmogorov–Smirnov |

**Ví dụ kappa.** Hai người gán 100 mẫu: cùng "có" 40, cùng "không" 40, mỗi chiều bất đồng 10.

- Tỷ lệ đồng ý: p₀ = 0,80.
- Đồng ý do ngẫu nhiên: mỗi người nói "có" 50%, nên pₑ = 0,5 × 0,5 + 0,5 × 0,5 = 0,50.
- κ = (0,80 − 0,50)/(1 − 0,50) = **0,60**.

80% nghe cao, nhưng một nửa có thể do may rủi. Kappa thấp thường do hướng dẫn gán nhãn mơ hồ, không phải do người gán kém.

**Ví dụ PSI.** Lúc huấn luyện hai nhóm khách chiếm 50% và 50%, hiện tại 40% và 60%.

PSI = Σ (qᵢ − pᵢ) ln(qᵢ/pᵢ) = (−0,1) ln 0,8 + (0,1) ln 1,2 ≈ **0,041**.

Quy ước hay dùng: dưới 0,1 là ổn định, trên 0,25 là đổi nhiều. Đây là kinh nghiệm, không phải kiểm định thống kê.

## 9.5. Kỹ thuật chính

| Vấn đề | Kỹ thuật | Ý tưởng | Lưu ý |
|---|---|---|---|
| Nhãn sai | **Confident learning** | Tìm mẫu mà mô hình tin chắc thuộc lớp khác | Người phải xem lại, không tự động xóa |
| Ít ngân sách gán nhãn | **Active learning** | Chọn mẫu mô hình phân vân nhất để hỏi người | Mẫu chọn ra bị lệch, không dùng làm test |
| Không có nhãn | **Weak supervision** (Snorkel) | Viết nhiều luật gán nhãn thô rồi kết hợp | Luật tương quan nhau làm nhãn quá tự tin |
| Ít dữ liệu | **Augmentation**, dữ liệu tổng hợp | Biến đổi giữ nguyên nhãn | Lật ngang chữ số thì sai nhãn |
| Dữ liệu dư thừa | **Khử trùng, coreset** | Giữ phần đại diện | Dễ bỏ mất nhóm hiếm |
| Mẫu nào có giá trị? | **Data Shapley** | Đo đóng góp của từng mẫu | Tốn tính toán, phải xấp xỉ; xem [note 10](10-data-valuation.md) |
| Lỗi ẩn trong trung bình | **Data slicing** | Đo riêng từng nhóm | Lát nhỏ thì số đo dao động mạnh |
| Dữ liệu đổi theo thời gian | **Theo dõi drift** | So phân phối mới với cũ | Drift không luôn làm mô hình kém |
| Không rõ nguồn gốc | **Datasheet** | Tài liệu mô tả cách thu thập, giới hạn | Viết ngay lúc thu thập |

**Confident learning hoạt động thế nào?** Dùng dự đoán chéo để mỗi mẫu được chấm bởi mô hình chưa thấy nó. Ngưỡng của lớp *j* là xác suất trung bình cho *j* trên các mẫu đang mang nhãn *j*. Mẫu nhãn *i* mà xác suất cho *j* vượt ngưỡng của *j* là mẫu đáng ngờ.

| Mẫu | Nhãn đang có | P(mèo) | P(chó) |
|---|---|---|---|
| 1 | mèo | 0,9 | 0,1 |
| 2 | mèo | 0,8 | 0,2 |
| 3 | mèo | 0,1 | **0,9** |
| 4 | chó | 0,1 | 0,9 |
| 5 | chó | 0,3 | 0,7 |

Ngưỡng "mèo" = (0,9 + 0,8 + 0,1)/3 = 0,6. Ngưỡng "chó" = (0,9 + 0,7)/2 = 0,8. Mẫu 3 có P(chó) = 0,9 ≥ 0,8 và P(mèo) dưới ngưỡng, nên nghi là chó bị gán nhầm.

## 9.6. Thí nghiệm: có ít ngân sách thì sửa nhãn nào trước?

**Giữ nguyên mô hình** (hồi quy logistic), chỉ sửa dữ liệu. 1.797 ảnh chữ số 8×8, 60% train. Nhãn train bị làm sai có chủ đích theo hai kiểu. So hai cách chọn mẫu để người xem lại: ngẫu nhiên, hoặc xếp theo **xác suất mô hình gán cho nhãn hiện có, thấp nhất trước**.

![Độ chính xác theo ngân sách xem lại nhãn: sửa theo thứ tự nghi ngờ tăng nhanh, gần chạm mức sửa hết ở ngân sách 20% đến 30%; sửa ngẫu nhiên gần như đi ngang](figures/09-ngan-sach-sua-nhan.png)

| Ngân sách | Sai ngẫu nhiên: chọn ngẫu nhiên | Sai ngẫu nhiên: ưu tiên | Sai có quy luật: chọn ngẫu nhiên | Sai có quy luật: ưu tiên |
|---|---|---|---|---|
| 0% | 88,8 | 88,8 | 84,5 | 84,5 |
| 5% | 89,6 | 89,6 | 85,4 | 86,1 |
| 10% | 89,7 | 91,2 | 85,9 | 88,6 |
| 20% | 89,5 | **95,8** | 87,3 | **93,4** |
| 30% | 90,4 | **96,7** | 88,7 | **95,0** |
| Sửa hết | 96,6 | 96,6 | 96,6 | 96,6 |

Độ chính xác trên test (%), trung bình 5 lần chia.

1. **Sửa đúng chỗ quan trọng hơn sửa nhiều.** Xem lại 20% theo thứ tự nghi ngờ bắt được 95% nhãn sai ngẫu nhiên. Chọn ngẫu nhiên chỉ bắt được 20%.
2. **Nhãn sai có quy luật khó hơn.** Nhầm 4 với 9 làm mô hình học theo lỗi, nên mốc thấp hơn (84,5 so với 88,8) dù tổng số nhãn sai ít hơn (17,6% so với 19,6%), và bộ tìm lỗi cũng bắt được ít hơn (80%).
3. **Ngân sách quá nhỏ chưa thấy khác biệt.** Ở mức 5%, hai cách chênh nhau không quá độ lệch chuẩn.
4. **Khác với lọc bỏ.** Ở [note 8](08-model-centric-ai.md), tự động *xóa* mẫu nghi sai làm hại dữ liệu sạch. Ở đây người *xem lại*, nên nhãn vốn đúng được giữ nguyên.

**Giới hạn:** một bộ dữ liệu nhỏ, lỗi do ta tạo ra, và giả định người gán lại luôn đúng. Thực tế nên giữ một phần ngân sách cho mẫu ngẫu nhiên để ước tính tỷ lệ nhãn sai chung.

Chạy lại: [`code/data_centric.py`](code/data_centric.py).

## 9.7. Data-centric với mô hình ngôn ngữ lớn

Kiến trúc của nhiều LLM khá giống nhau, nên dữ liệu là chỗ tạo khác biệt:

- **Khử trùng:** Lee và cộng sự (2021) cho thấy bỏ văn bản trùng làm mô hình ít lặp lại nguyên văn dữ liệu train hơn.
- **Ít mà chất:** LIMA (2023) tinh chỉnh mô hình 65 tỷ tham số chỉ với 1.000 cặp hỏi đáp được chọn kỹ.
- **Prompt và RAG:** thay đổi dữ liệu đưa vào lúc suy luận, không đổi trọng số.
- **Rủi ro mới:** câu hỏi benchmark lọt vào dữ liệu train; dùng LLM gán nhãn thì lỗi của LLM thành lỗi có quy luật, loại khó phát hiện hơn ở mục 9.6.

## 9.8. Trong quy trình khám phá tri thức

| Bước KDD (Han) | Việc data-centric |
|---|---|
| 1. Làm sạch | Tìm nhãn sai, khử trùng |
| 2. Tích hợp | Khớp định nghĩa nhãn giữa các nguồn |
| 3. Chọn lọc | Active learning, coreset, bổ sung nhóm thiếu |
| 4. Biến đổi | Augmentation, đặc trưng |
| 6. Đánh giá mẫu | Đo theo lát, phân tích lỗi |

Khác biệt chính: KDD truyền thống làm bước 1–4 rồi đi tiếp, còn data-centric **quay lại** bước 1–4 nhiều lần dựa trên lỗi ở bước 6. Xem [quy trình KDD](../../docs/03-quy-trinh-kham-pha-tri-thuc.md).

**Checklist cho đồ án**

- [ ] Gán lại 50–100 mẫu ngẫu nhiên, ghi tỷ lệ nhãn sai.
- [ ] Kiểm tra trùng giữa train và test.
- [ ] Đo kết quả theo ít nhất 3 lát dữ liệu.
- [ ] Đọc 100 mẫu sai, phân loại nguyên nhân.
- [ ] Ghi phiên bản dữ liệu cho mỗi thí nghiệm.
- [ ] Báo cáo (dữ liệu gốc, dữ liệu đã sửa) với cùng một mô hình.
- [ ] Viết nửa trang datasheet: nguồn, cách thu thập, giấy phép, giới hạn.

## 9.9. Lỗi hay gặp

- Sửa nhãn test theo dự đoán của mô hình: điểm tăng giả.
- Tăng cường dữ liệu **trước** khi chia train/test: bản sao của cùng một mẫu nằm ở cả hai bên.
- Xóa mọi mẫu khó vì coi là nhiễu.
- Chỉ xem mẫu mô hình đoán sai. Mẫu đoán "đúng" theo một nhãn sai sẽ bị bỏ qua.
- Thêm dữ liệu tổng hợp nhưng đánh giá trên dữ liệu tổng hợp. Phải đánh giá trên dữ liệu thật.

## 9.10. Paper KDD 2022–2026

Lấy từ [danh mục `papers/`](../../papers/README.md), xếp nhóm theo **tiêu đề**, cần đọc bài trước khi trích dẫn.

| Chủ đề | Paper | Năm | Track |
|---|---|---|---|
| Active learning | [In Defense of Core-set: A Density-aware Core-set Selection for Active Learning](https://doi.org/10.1145/3534678.3539476) | 2022 | Nghiên cứu |
| Nhãn nhiễu | [To Aggregate or Not? Learning with Separate Noisy Labels](https://doi.org/10.1145/3580305.3599522) | 2023 | Nghiên cứu |
| Kiểm tra chất lượng | [Auto-Validate by-History: Auto-Program Data Quality Constraints to Validate Recurring Data Pipelines](https://doi.org/10.1145/3580305.3599776) | 2023 | Ứng dụng |
| Tuyển chọn dữ liệu | [Revisiting Hate Speech Benchmarks: From Data Curation to System Deployment](https://doi.org/10.1145/3580305.3599896) | 2023 | Ứng dụng |
| Coreset | [Efficient Coreset Selection with Cluster-based Methods](https://doi.org/10.1145/3580305.3599326) | 2023 | Nghiên cứu |
| Định giá dữ liệu | [EcoVal: An Efficient Data Valuation Framework for Machine Learning](https://doi.org/10.1145/3637528.3672068) | 2024 | Nghiên cứu |
| Concept drift | [Proactive Model Adaptation Against Concept Drift for Online Time Series Forecasting](https://doi.org/10.1145/3690624.3709210) | 2025 | Nghiên cứu |
| Agent tuyển chọn dữ liệu | [DCA-Bench: A Benchmark for Dataset Curation Agents](https://doi.org/10.1145/3711896.3737422) | 2025 | Dữ liệu và benchmark |
| Weak supervision | [Rethinking Weak Supervision in Anomaly Detection: A Comprehensive Benchmark](https://doi.org/10.1145/3770855.3817536) | 2026 | Dữ liệu và benchmark |

## 9.11. Tự kiểm tra

1. Gom thêm 1 triệu mẫu từ cùng một nguồn có phải data-centric tốt không?
2. Hai người gán đồng ý 90%, nhưng 90% mẫu thuộc lớp "không" và mỗi người đều nói "không" 90%. Kappa bằng bao nhiêu?
3. Vì sao phải dùng dự đoán chéo khi tìm nhãn sai?

<details>
<summary>Đáp án</summary>

1. Chưa chắc. Cùng nguồn thì cùng lỗi và cùng chỗ thiếu. Nên thêm mẫu cho đúng nhóm mô hình đang sai.
2. pₑ = 0,9² + 0,1² = 0,82, κ = (0,90 − 0,82)/(1 − 0,82) ≈ 0,44. Đồng ý 90% nhưng kappa chỉ trung bình.
3. Nếu mô hình đã học chính mẫu đó, nó có thể nhớ luôn nhãn sai và cho xác suất cao, nên lỗi bị che.

</details>

## Liên kết trong repo

- Định giá từng mẫu dữ liệu: [note 10](10-data-valuation.md)
- Model-centric và cách chọn hướng: [note 8](08-model-centric-ai.md)
- Kỹ thuật tiền xử lý, mất cân bằng, rò rỉ: [note 4](04-ky-thuat-tien-xu-ly.md)
- Sinh dữ liệu chữ viết tay cho HTR: [note 6](06-ocr-htr-htg.md)

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B3; Data Shapley ở mục B4.
