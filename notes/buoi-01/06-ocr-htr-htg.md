# 6. OCR, HTR và HTG

> Kiến thức nền, chưa đối chiếu với slide của lớp.

## 6.1. Ba khái niệm

| | OCR | HTR | HTG |
|---|---|---|---|
| Tên đầy đủ | Optical Character Recognition | Handwritten Text Recognition | Handwritten Text Generation |
| Tiếng Việt | Nhận dạng ký tự quang học | Nhận dạng chữ viết tay | Sinh chữ viết tay |
| Đầu vào → đầu ra | Ảnh → văn bản | Ảnh chữ viết tay → văn bản | Văn bản + mẫu nét chữ → ảnh |
| Loại bài toán | Nhận dạng | Nhận dạng | Sinh dữ liệu |
| Khó nhất ở | Bố cục, ảnh mờ, nhiều phông | Mỗi người một nét, chữ dính nhau | Vừa đúng nội dung vừa giống nét chữ |
| Đánh giá | CER, WER | CER, WER | FID, HWD, CER của bộ nhận dạng |

- OCR theo nghĩa rộng bao gồm cả HTR. Theo nghĩa hẹp, OCR chỉ chữ **in**, còn HTR chỉ chữ **viết tay**.
- **HTR và HTG ngược chiều nhau.** HTG tạo thêm dữ liệu huấn luyện cho HTR; HTR kiểm tra ảnh do HTG sinh ra có đọc được không.
- HTR **offline** đọc từ ảnh. HTR **online** đọc từ tọa độ nét bút theo thời gian (bút cảm ứng), nên có thêm thông tin thứ tự nét.

## 6.2. Liên hệ với khai thác dữ liệu

OCR và HTR nằm ở **đầu quy trình KDD** (bước 2–3 theo Fayyad, [note 3](03-kham-pha-tri-thuc-kdd.md)): biến ảnh giấy tờ thành văn bản để khai thác tiếp.

> Ảnh hóa đơn → OCR → trích tên hàng, số lượng, giá → bảng giao dịch → luật kết hợp, phát hiện bất thường

Lỗi OCR lan xuống các bước sau. Đọc `1.000.000` thành `1.000.00` tạo ra một ngoại lai giả; đọc "sữa" thành "sửa" tách một mặt hàng thành hai. Vì vậy cần kiểm tra hợp lệ sau OCR, ví dụ số lượng × đơn giá = thành tiền.

## 6.3. Quy trình OCR/HTR

| Bước | Việc làm |
|---|---|
| 1. Tiền xử lý ảnh | Chỉnh nghiêng, khử nhiễu, tăng tương phản, nhị phân hóa |
| 2. Phân tích bố cục | Tách đoạn văn, bảng, hình; xác định thứ tự đọc |
| 3. Phát hiện chữ | Tìm khung từng dòng hoặc từng từ |
| 4. Nhận dạng | Ảnh dòng → chuỗi ký tự |
| 5. Hậu xử lý | Sửa lỗi bằng từ điển hoặc mô hình ngôn ngữ, kiểm tra định dạng |

Mô hình đầu-cuối như Donut bỏ qua bước OCR riêng và sinh thẳng kết quả có cấu trúc từ ảnh.

Mô hình ngôn ngữ ở bước 5 có thể "sửa" tên riêng hoặc con số thành thứ nghe hợp lý hơn nhưng sai. Không nên tự động sửa số tiền, mã số, họ tên.

## 6.4. Các thế hệ mô hình nhận dạng

| Thế hệ | Đại diện | Ý tưởng | Ghi chú |
|---|---|---|---|
| CNN + RNN + CTC | CRNN (2015) | CNN lấy đặc trưng, RNN đọc theo chiều ngang, CTC căn chỉnh | Nhẹ, vẫn là mốc so sánh tốt |
| Transformer mã hóa–giải mã | TrOCR (2021) | Encoder ảnh, decoder ngôn ngữ, đều huấn luyện trước | Có trọng số cho chữ in và chữ viết tay (tiếng Anh) |
| Transformer gọn cho HTR | HTR-VT (2024) | Vision Transformer cho ảnh dòng chữ viết tay | Code công khai |
| Không cần OCR | Donut (2021) | Ảnh tài liệu → kết quả có cấu trúc | Hợp với hóa đơn, biểu mẫu |
| Mô hình thị giác–ngôn ngữ | GOT-OCR (2024), olmOCR (2025), DeepSeek-OCR (2025) | Một mô hình đọc cả trang, giữ bảng và công thức | Nặng hơn, có thể bịa chữ |

**CTC (Graves 2006).** Dữ liệu chỉ cho biết ảnh ứng với chuỗi nào, không cho biết ký tự nằm ở cột nào. CTC thêm ký hiệu trống `-` và gộp mọi cách căn chỉnh cho cùng một chuỗi. Khi giải mã: gộp ký tự lặp liền nhau, rồi bỏ ký hiệu trống.

| Đầu ra từng cột | Kết quả |
|---|---|
| `t t - o o -` | "to" |
| `x o o n g` | "xong" |
| `x o - o n g` | "xoong" |

Nhờ ký hiệu trống ở giữa, mô hình phân biệt được "xong" với "xoong".

## 6.5. HTG: sinh chữ viết tay

**Đầu vào:** nội dung cần viết và một hoặc vài ảnh mẫu nét chữ. **Đầu ra:** ảnh nội dung đó theo nét chữ mẫu.

| Hướng | Đại diện | Đặc điểm |
|---|---|---|
| RNN trên nét bút | Graves (2013) | Sinh chữ online theo từng điểm |
| GAN | ScrabbleGAN (2020), GANwriting (2020) | ScrabbleGAN sinh từ dài tùy ý; GANwriting theo nội dung và nét chữ mẫu |
| Transformer | Handwriting Transformers (2021) | Học nét chữ tổng thể và chi tiết |
| Khuếch tán (diffusion) | WordStylist (2023), DiffusionPen (2024), One-DM (2024) | DiffusionPen dùng 5 ảnh mẫu, One-DM chỉ cần 1 |

**Ứng dụng:** tăng dữ liệu cho HTR khi thiếu nhãn, phông chữ cá nhân, hỗ trợ người khó viết tay, phục chế tài liệu.

**Rủi ro:** giả mạo chữ viết và chữ ký. Khi làm demo, chỉ dùng nét chữ của người đã đồng ý hoặc bộ dữ liệu công khai, ghi rõ ảnh là do máy sinh, và **không sinh chữ ký**.

## 6.6. Đánh giá

**CER** (character error rate) và **WER** (word error rate):

  CER = (S + D + I) / N

S, D, I là số lần thay, xóa, chèn ít nhất để sửa kết quả thành đáp án; N là số ký tự của đáp án. WER tính tương tự theo từ. Cả hai có thể vượt 100%.

**Ví dụ.** Đáp án: `Khai thác dữ liệu`. Mô hình đọc: `Khai thac dử liệu`.

| Chỉ số | Cách tính | Kết quả |
|---|---|---|
| CER | 2 thay (á→a, ữ→ử) / 17 ký tự, tính cả dấu cách | **11,8%** |
| WER | 2 từ sai / 4 từ | **50%** |

Tiếng Việt chỉ sai dấu là sai cả từ, nên WER thường cao hơn CER nhiều.

**Bẫy Unicode.** Cùng một câu nhìn giống hệt nhau có thể lưu theo dạng dựng sẵn (NFC, 17 ký tự) hoặc tổ hợp (NFD, 22 ký tự). So sánh thẳng hai dạng cho khoảng cách 8, tức CER 47% dù mô hình đọc đúng hoàn toàn. Luôn chuẩn hóa trước:

```python
import unicodedata

def chuan_hoa(s):
    return " ".join(unicodedata.normalize("NFC", s).split())
```

**Với HTG:**

- **FID:** khoảng cách phân phối giữa ảnh thật và ảnh sinh. Đặc trưng lấy từ mạng huấn luyện trên ảnh tự nhiên nên không hợp lắm với chữ viết.
- **HWD (2023):** khoảng cách tính trên đặc trưng nét chữ, thiết kế riêng cho HTG.
- **CER của một bộ HTR trên ảnh sinh:** kiểm tra chữ có đọc được và đúng nội dung không.
- **Tăng dữ liệu:** thêm ảnh sinh vào tập train có làm HTR tốt hơn trên ảnh **thật** không. Đây là phép thử sát mục đích nhất.

**Tránh rò rỉ:** chia train/test theo **người viết**. Nếu một người có mặt ở cả hai tập, kết quả không cho biết mô hình đọc được nét chữ mới hay không.

## 6.7. Dữ liệu và công cụ

| Dữ liệu | Nội dung |
|---|---|
| IAM (2002) | Câu tiếng Anh viết tay; bộ chuẩn của HTR và HTG |
| **UIT-HWDB** (2022) | Chữ viết tay tiếng Việt, dựng bằng phương pháp chuyển đổi; tên bộ dữ liệu có "UIT" |
| HANDS-VNOnDB (2018) | Chữ viết tay tiếng Việt **online**, dùng trong cuộc thi VOHTR2018 |
| MathWriting (KDD 2025) | Công thức toán viết tay |
| DocLayNet (KDD 2022) | Bố cục trang tài liệu |

| Công cụ | Dùng khi | License |
|---|---|---|
| [Tesseract](https://github.com/tesseract-ocr/tesseract) | Chữ in rõ, chạy CPU | Apache-2.0 |
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | Cả phát hiện, nhận dạng, bảng | Apache-2.0 |
| [EasyOCR](https://github.com/JaidedAI/EasyOCR) | Thử nhanh bằng vài dòng Python | Apache-2.0 |
| [VietOCR](https://github.com/pbcquoc/vietocr) | Nhận dạng **dòng chữ** tiếng Việt; cần ghép thêm bộ phát hiện chữ | Apache-2.0 |
| [TrOCR handwritten](https://huggingface.co/microsoft/trocr-base-handwritten) | Dòng chữ viết tay tiếng Anh | MIT |
| [olmOCR](https://github.com/allenai/olmocr) | Đọc cả trang PDF, cần GPU | Apache-2.0 |
| [DiffusionPen](https://github.com/koninik/DiffusionPen), [One-DM](https://github.com/dailenson/One-DM) | HTG theo nét chữ mẫu | MIT |

Repo đều truy cập được ngày 26/12/2026; **chưa chạy thử**. License của code có thể khác license của trọng số và dữ liệu, cần kiểm tra riêng.

## 6.8. Paper KDD liên quan

Lọc theo tiêu đề và tóm tắt trong danh sách KDD 2022–2026. Đây là chủ đề ít gặp ở KDD: tìm được khoảng 10 bài về tài liệu và OCR, một bài tập trung vào chữ viết tay (MathWriting), và **không thấy bài nào về HTG**.

| Bài | Năm, track | Liên quan |
|---|---|---|
| [MathWriting](https://doi.org/10.1145/3711896.3737436) | 2025, D&B | HTR cho công thức toán |
| [End-to-End Structured Information Extraction from Mixed-Script Documents](https://doi.org/10.1145/3770855.3817959) | 2026, RT | Trích thông tin từ tài liệu nhiều hệ chữ |
| [UniDocVLM](https://doi.org/10.1145/3770855.3817934) | 2026, RT | Hiểu tài liệu bằng mô hình thị giác–ngôn ngữ |
| [DocRetriever](https://doi.org/10.1145/3770855.3817680) | 2026, RT | Truy hồi tài liệu đa phương thức |
| [Hyper-Local Deformable Transformers for Text Spotting on Historical Maps](https://doi.org/10.1145/3637528.3671589) | 2024, ADS | Đọc chữ trên bản đồ cổ |
| [Lumos](https://doi.org/10.1145/3637528.3671633) | 2024, ADS | Nhận dạng chữ trong ảnh cho trợ lý đa phương thức |
| [VRDU](https://doi.org/10.1145/3580305.3599929) | 2023, ADS | Bộ đánh giá trích thông tin từ biểu mẫu |
| [DocLayNet](https://doi.org/10.1145/3534678.3539043) | 2022, ADS | Dữ liệu phân tích bố cục |

Nếu nhóm muốn làm HTG, paper chính khó lấy từ KDD. Có thể dùng một bài KDD về OCR/HTR làm paper chính, và dùng HTG làm một trong ba ứng dụng demo.

**Gợi ý 3 ứng dụng demo:** (1) số hóa hóa đơn rồi tìm luật kết hợp; (2) đọc phiếu khảo sát viết tay rồi phân cụm câu trả lời; (3) dùng HTG tăng dữ liệu và đo CER trước, sau.

## 6.9. Tự ôn

1. Đáp án "sữa", mô hình đọc "sưa". Tính CER và WER.
2. Vì sao FID thấp chưa chứng tỏ ảnh HTG dùng được?
3. Có 50 người viết, mỗi người 100 dòng. Chia train/test thế nào?

<details><summary>Đáp án</summary>

1. CER = 1/3 ≈ 33% (dạng NFC, "sữa" có 3 ký tự); WER = 100%.
2. FID chỉ đo phân phối ảnh trông giống nhau, không kiểm tra nội dung có đúng chữ hay đúng nét của người cần bắt chước.
3. Chia theo người, ví dụ 40 người train, 10 người test. Không trộn dòng của cùng một người vào hai tập.

</details>

## Liên kết trong repo

- Vị trí trong quy trình KDD: [note 3](03-kham-pha-tri-thuc-kdd.md), mục 3.3
- Rò rỉ và chia theo nhóm: [note 2](02-du-lieu-va-tien-xu-ly.md), mục 2.5

## Tài liệu bổ sung

[`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md), mục B2. Nên đọc trước: CRNN, TrOCR, UIT-HWDB, DiffusionPen.
