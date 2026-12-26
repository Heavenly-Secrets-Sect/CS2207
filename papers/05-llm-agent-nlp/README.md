# LLM, agent, NLP

401 bài: [nghiên cứu](nghien-cuu.md) 305, [ứng dụng](ung-dung.md) 96. Quy ước và cách phân loại: [`../README.md`](../README.md).

| Năm | Nghiên cứu | Ứng dụng |
|---|---|---|
| 2022 | 14 | 15 |
| 2023 | 12 | 15 |
| 2024 | 25 | 17 |
| 2025 | 56 | 14 |
| 2026 | 198 | 35 |

## Hướng con

- RAG và hỏi đáp nhiều bước: lập chỉ mục rẻ hơn, truy hồi lặp, RAG cho video, bảng và tài liệu (KET-RAG, KnowTrace, VideoRAG).
- LLM agent và benchmark cho agent: dùng công cụ/MCP, điều khiển web và di động, bộ nhớ dài hạn, quy trình doanh nghiệp.
- Độ tin cậy của LLM: phát hiện ảo giác, chèn lệnh gián tiếp, giữ an toàn khi fine-tune, chỉnh sửa tri thức.
- Suy luận và huấn luyện hiệu quả: nén, lượng tử hóa, LoRA, bộ đệm KV, suy luận ngắn gọn, mô hình thưởng theo bước.
- Khai thác văn bản với ít nhãn: phân loại few-shot, sinh bộ nhãn, gán nhãn bằng LLM, trích xuất thông tin.
- LLM làm việc với dữ liệu có cấu trúc: Text-to-SQL, bảng tính, cây quyết định, agent khoa học dữ liệu.

## Bài nên xem trước

Xếp theo mức nên chọn để làm demo. "Gợi ý 3 ứng dụng" là đề xuất, không phải khẳng định của bài báo.

| # | Bài | Năm | Loại | Độ khó |
|---|---|---|---|---|
| 1 | 'Oh LLM, I'm Asking Thee, Please Give Me a Decision Tree': Zero-Shot Decision Tree Induction and Embedding with Large Language Models | 2025 | Nghiên cứu | Dễ |
| 2 | Dripper: Token-Efficient Main HTML Extraction with a Lightweight LM | 2026 | Nghiên cứu | Dễ |
| 3 | On Early Detection of Hallucinations in Factual Question Answering | 2024 | Nghiên cứu | Vừa |
| 4 | Your UnEmbedding Matrix is Secretly a Feature Lens for Text Embeddings | 2026 | Nghiên cứu | Vừa |
| 5 | Benchmarking and Defending against Indirect Prompt Injection Attacks on Large Language Models | 2025 | Nghiên cứu | Vừa |
| 6 | EmoLLMs: A Series of Emotional Large Language Models and Annotation Tools for Comprehensive Affective Analysis | 2024 | Ứng dụng | Dễ |
| 7 | TnT-LLM: Text Mining at Scale with Large Language Models | 2024 | Ứng dụng | Vừa |
| 8 | TwHIN-BERT: A Socially-Enriched Pre-trained Language Model for Multilingual Tweet Representations at Twitter | 2023 | Ứng dụng | Dễ |

### 1. ['Oh LLM, I'm Asking Thee, Please Give Me a Decision Tree': Zero-Shot Decision Tree Induction and Embedding with Large Language Models](https://doi.org/10.1145/3711896.3736818)

Ricardo Knauer và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2409.18594).

Dùng tri thức sẵn có của LLM để sinh cây quyết định mà không cần dữ liệu huấn luyện, rồi dùng chính cây đó làm embedding cho mô hình học máy. Theo tóm tắt, cây zero-shot có thể vượt cây học từ dữ liệu trên một số bộ dữ liệu bảng nhỏ.

- **Code:** <https://github.com/ml-lab-htw/llm-trees> (24 sao, MIT, push cuối 2026-12-21; official. Đã kiểm bằng gh: README ghi 'Official repo' và đúng tên bài; tóm tắt cũng dẫn link này. README hướng dẫn pip install llm-trees, API kiểu scikit-learn.)
- **Dữ liệu:** Bộ dữ liệu bảng nhỏ công khai (UCI/OpenML, ví dụ Heart Disease, Credit-G); đây là gợi ý, chưa đối chiếu với danh sách bộ dữ liệu trong bài.
- **Gợi ý 3 ứng dụng:** Sàng lọc nguy cơ bệnh khi có rất ít hồ sơ; Chấm điểm tín dụng có luật giải thích được; Dự đoán sinh viên có nguy cơ bỏ học
- **Độ khó:** Dễ: phần học máy chạy CPU, dễ so với CART của scikit-learn; chỉ cần gọi LLM vài lần.
- **Rủi ro:** Mặc định cần khóa OpenRouter (hoặc máy chủ tương thích OpenAI như Ollama/vLLM); LLM có thể đã 'thuộc' bộ dữ liệu nổi tiếng. README cảnh báo thư viện thực thi mã Python do LLM sinh, nên chạy trong sandbox.

### 2. [Dripper: Token-Efficient Main HTML Extraction with a Lightweight LM](https://doi.org/10.1145/3770855.3817915)

Mengjie Liu và cộng sự, KDD 2026, track RT. [arXiv](https://arxiv.org/abs/2511.23119).

Trích nội dung chính của trang web bằng cách coi đây là bài toán gán nhãn chuỗi có ràng buộc cho mô hình ngôn ngữ nhỏ, tránh sinh nội dung bịa. Tóm tắt báo cáo bản 0.6B vượt Trafilatura và ngang các mô hình rất lớn trên WebMainBench.

- **Code:** <https://github.com/opendatalab/MinerU-HTML> (309 sao, Apache-2.0, push cuối 2026-11-06; official. Đã kiểm bằng gh: README trích dẫn đúng tên bài và arXiv 2511.23119. Trọng số có trên Hugging Face, không khóa. Bản v1.1 mới hơn mô hình trong bài.)
- **Dữ liệu:** WebMainBench (Hugging Face opendatalab/WebMainBench, Apache-2.0; bài nêu 7.809 trang gán nhãn tay)
- **Gợi ý 3 ứng dụng:** Làm sạch báo điện tử tiếng Việt để dựng kho ngữ liệu; Tiền xử lý trang web cho hệ hỏi đáp RAG; Trích nội dung trang sản phẩm, tuyển dụng hoặc văn bản hành chính
- **Độ khó:** Dễ–Vừa: mô hình dưới 1B tham số, có backend Transformers; nên lấy mẫu vài trăm trang.
- **Rủi ro:** Cài vLLM trên Colab có thể xung đột phiên bản; số đo v1.1 không so trực tiếp được với số trong bài. Chưa chạy thử trên T4.

### 3. [On Early Detection of Hallucinations in Factual Question Answering](https://doi.org/10.1145/3637528.3671796)

Ben Snyder và cộng sự, KDD 2024, track RT. [arXiv](https://arxiv.org/abs/2312.14183).

Kiểm tra xem dấu vết khi LLM sinh câu trả lời (softmax, attention, activation, attribution) có báo trước ảo giác không, rồi huấn luyện bộ phân loại nhị phân trên các dấu vết đó. Tóm tắt báo cáo AUROC tới 0,80.

- **Code:** <https://github.com/amazon-science/llm-hallucinations-factual-qa> (15 sao, Apache-2.0, push cuối 2025-02-08; official. README không ghi nguyên tên bài, nhưng bản PDF arXiv 2312.14183 dẫn đúng link này; đã đối chiếu.)
- **Dữ liệu:** TriviaQA; T-REx (repo có script tạo tập capitals, founders, place of birth)
- **Gợi ý 3 ứng dụng:** Cảnh báo câu trả lời đáng ngờ của chatbot hỏi đáp; Chọn câu cần người duyệt trong trợ lý học tập; Quyết định khi nào phải tra cứu thêm (kích hoạt RAG)
- **Độ khó:** Vừa: thay mô hình lớn bằng LLM 0.5–3B thì vừa T4; bộ phân loại chạy CPU.
- **Rủi ro:** README nói bước thu thập dấu vết rất tốn thời gian, nên bỏ Integrated Gradients và giảm mẫu; đổi mô hình thì AUROC có thể khác bài.

### 4. [Your UnEmbedding Matrix is Secretly a Feature Lens for Text Embeddings](https://doi.org/10.1145/3770855.3818204)

Songhao Wu và cộng sự, KDD 2026, track RT. [arXiv](https://arxiv.org/abs/2606.07502).

Embedding văn bản lấy trực tiếp từ LLM bị kéo về các token phổ biến ít thông tin. EmbedFilter dùng ma trận unembedding để lọc không gian con đó bằng một phép biến đổi tuyến tính, đồng thời giảm số chiều.

- **Code:** <https://github.com/CentreChen/EmbFilter> (28 sao, MIT, push cuối 2026-06-08; official. Đã kiểm bằng gh: README ghi 'Official Implementation' và trích dẫn đúng arXiv 2606.07502. Script Qwen mặc định dùng Qwen2.5-0.5B.)
- **Dữ liệu:** Các tác vụ MTEB (STS, phân cụm, xếp hạng lại), tải tự động qua thư viện mteb
- **Gợi ý 3 ứng dụng:** Tìm kiếm ngữ nghĩa với chỉ mục nhỏ hơn; Phân cụm tin tức hoặc phản hồi khách hàng; Phát hiện câu hỏi trùng lặp trong diễn đàn
- **Độ khó:** Vừa: không cần huấn luyện, mô hình 0.5B vừa T4; phần toán cần hiểu không gian con và ma trận unembedding.
- **Rủi ro:** Chạy đủ MTEB rất lâu, nên chọn 3–4 tác vụ; mã phụ thuộc phiên bản transformers/mteb cụ thể.

### 5. [Benchmarking and Defending against Indirect Prompt Injection Attacks on Large Language Models](https://doi.org/10.1145/3690624.3709179)

Jingwei Yi và cộng sự, KDD 2025, track RT. [arXiv](https://arxiv.org/abs/2312.14197).

BIPIA là benchmark đầu tiên về tấn công chèn lệnh gián tiếp: lệnh độc nằm trong email, trang web, bảng mà LLM đọc. Bài đề xuất hai cơ chế phòng thủ là nhận biết ranh giới và nhắc nhở tường minh.

- **Code:** <https://github.com/microsoft/BIPIA> (163 sao, tệp LICENSE là MIT, push cuối 2024-04-15; official, đã bị lưu trữ (chỉ đọc). Đã kiểm bằng gh: README ghi đúng tên bài; có demo.ipynb.)
- **Dữ liệu:** BIPIA trong repo (email, bảng, mã nguồn); phần WebQA và tóm tắt phải tự tạo theo hướng dẫn vì bản quyền
- **Gợi ý 3 ứng dụng:** Kiểm thử trợ lý đọc email; Bảo vệ hệ RAG đọc trang web ngoài; Bảo vệ trợ lý phân tích bảng dữ liệu
- **Độ khó:** Vừa: phòng thủ bằng prompt chạy được với LLM nhỏ trên T4; phòng thủ white-box cần fine-tune (README dùng 8 GPU V100).
- **Rủi ro:** Repo không còn bảo trì, thư viện cũ; một số loại tấn công cần LLM làm giám khảo nên có thể tốn API. Bài nằm giữa topic 05 và 07.

### 6. [EmoLLMs: A Series of Emotional Large Language Models and Annotation Tools for Comprehensive Affective Analysis](https://doi.org/10.1145/3637528.3671552)

Zhiwei Liu và cộng sự, KDD 2024, track ADS. [arXiv](https://arxiv.org/abs/2401.08508).

Fine-tune nhiều LLM bằng bộ chỉ dẫn 234 nghìn mẫu để vừa phân loại cảm xúc vừa chấm cường độ cảm xúc, kèm benchmark đánh giá AEB.

- **Code:** <https://github.com/lzw108/EmoLLMs> (111 sao, MIT, push cuối 2025-06-15; official. Đã kiểm bằng gh: README đúng tên bài và ghi được nhận tại KDD 2024. Đã xác nhận Emot5-large và Emobart-large còn trên Hugging Face, không khóa.)
- **Dữ liệu:** Hugging Face lzw1008/EmoLLMs_data (MIT), có AEB và các tập SemEval, SST
- **Gợi ý 3 ứng dụng:** Theo dõi mức độ bức xúc trong đánh giá sản phẩm; Ưu tiên phiếu hỗ trợ khách hàng theo cường độ cảm xúc; Theo dõi cảm xúc bài đăng về một sự kiện
- **Độ khó:** Dễ: bản T5-large/BART-large vừa T4, chỉ cần suy luận; bản 7B nên lượng tử hóa.
- **Rủi ro:** Dữ liệu chính là tiếng Anh, tiếng Việt có thể kém; ý tưởng chủ yếu là instruction tuning nên cần tự thêm phân tích để báo cáo có chiều sâu.

### 7. [TnT-LLM: Text Mining at Scale with Large Language Models](https://doi.org/10.1145/3637528.3671647)

Mengting Wan và cộng sự, KDD 2024, track ADS. [arXiv](https://arxiv.org/abs/2403.12173).

Hai pha: LLM tự xây và tinh chỉnh bộ nhãn từ văn bản thô, rồi gán nhãn giả để huấn luyện bộ phân loại nhẹ chạy ở quy mô lớn. Đã áp dụng cho hội thoại Bing Copilot.

- **Code:** không tìm thấy (Không tìm thấy repo official. Có bản của bên thứ ba dựa trên TnT-LLM: https://github.com/nzuchna/textonomy (0 sao, MIT, push cuối 2026-10-18, kèm bài ICNLSP 2026), đã kiểm bằng gh; đây là phương pháp phái sinh, không phải bản tái hiện nguyên gốc.)
- **Dữ liệu:** Bing Copilot không công khai; thay bằng 20 Newsgroups, Banking77, hoặc Bills/WikiText-103 mà Textonomy dùng
- **Gợi ý 3 ứng dụng:** Tự phân nhóm phản ánh của người dân; Khám phá ý định khách hàng trong hội thoại chatbot; Lập danh mục chủ đề cho kho bài báo khoa học
- **Độ khó:** Vừa: phải tự viết pipeline prompt, nhưng LLM nhỏ và hồi quy logistic chạy được trên T4/CPU; rất sát môn khai thác dữ liệu.
- **Rủi ro:** Không có code và dữ liệu gốc nên không tái lập được số trong bài; chất lượng bộ nhãn phụ thuộc LLM và khó chấm khách quan.

### 8. [TwHIN-BERT: A Socially-Enriched Pre-trained Language Model for Multilingual Tweet Representations at Twitter](https://doi.org/10.1145/3580305.3599921)

Xinyang Zhang và cộng sự, KDD 2023, track ADS. [arXiv](https://arxiv.org/abs/2209.07562).

Mô hình ngôn ngữ đa ngữ cho tweet, huấn luyện trên 7 tỷ tweet của hơn 100 ngôn ngữ, kết hợp mục tiêu văn bản với tín hiệu tương tác xã hội.

- **Code:** <https://github.com/xinyangz/TwHIN-BERT> (30 sao, Apache-2.0, push cuối 2023-07-31; official. Đã kiểm bằng gh: README đúng tên bài. Mô hình Twitter/twhin-bert-base còn trên Hugging Face, không khóa.)
- **Dữ liệu:** Hugging Face Twitter/HashtagPrediction (CC BY 4.0, chỉ chứa ID tweet); có thể thay bằng tập tweet công khai như TweetEval
- **Gợi ý 3 ứng dụng:** Gợi ý hashtag cho bài đăng; Phân loại cảm xúc bài đăng đa ngữ; Gom nhóm bài đăng theo chủ đề nóng
- **Độ khó:** Dễ: bản base 280M tham số, dùng như BERT, fine-tune được trên T4 với tập nhỏ.
- **Rủi ro:** Không tái lập được giai đoạn tiền huấn luyện với tín hiệu xã hội; tập hashtag chỉ có ID, bản đầy đủ ở Dropbox chưa kiểm còn tải được.

