# Buổi 1: Tổng quan khai thác dữ liệu

> Ngày học: _chưa điền_. Buổi sau: buổi 2 (chưa tạo thư mục).

**Trạng thái:** repo chưa có đề cương và slide. Note 1–7 là kiến thức nền theo giáo trình phổ biến, **không phải** nội dung đã xác nhận của buổi học. Khi có slide, đối chiếu rồi sửa lại.

## Các note

| # | Note | Nội dung | Trạng thái |
|---|---|---|---|
| 0 | [`00-ghi-chep-tren-lop.md`](00-ghi-chep-tren-lop.md) | Ghi chép trên lớp: đánh giá, lịch, nhóm, nội dung | Đã có cách tính điểm, chuyên cần, yêu cầu demo, lịch đồ án; thiếu nội dung giảng |
| 1 | [`01-tong-quan-khai-thac-du-lieu.md`](01-tong-quan-khai-thac-du-lieu.md) | Khái niệm, KDD, CRISP-DM, các bài toán, ví dụ luật kết hợp | Có nội dung |
| 2 | [`02-du-lieu-va-tien-xu-ly.md`](02-du-lieu-va-tien-xu-ly.md) | Kiểu thuộc tính, chất lượng dữ liệu, tiền xử lý, rò rỉ dữ liệu | Có nội dung |
| 3 | [`03-kham-pha-tri-thuc-kdd.md`](03-kham-pha-tri-thuc-kdd.md) | **Knowledge Discovery**: 7 bước (Han), 9 bước (Fayyad), so sánh SEMMA và CRISP-DM, mẫu đáng quan tâm, ví dụ đầy đủ trên Online Retail | Có nội dung |
| 4 | [`04-ky-thuat-tien-xu-ly.md`](04-ky-thuat-tien-xu-ly.md) | **Preprocessing**: giá trị thiếu, binning, IQR, χ², rút gọn, mã hóa, mất cân bằng, thí nghiệm rò rỉ | Có nội dung |
| 5 | [`05-cac-bai-toan-khai-thac.md`](05-cac-bai-toan-khai-thac.md) | **Data mining tasks**: phân lớp, hồi quy, luật kết hợp, phân cụm, ngoại lai; ví dụ tính và cách đánh giá | Có nội dung |
| 6 | [`06-ocr-htr-htg.md`](06-ocr-htr-htg.md) | **OCR, HTR, HTG**: khái niệm, quy trình, CTC, các thế hệ mô hình, sinh chữ viết tay, CER/WER, tiếng Việt, paper KDD liên quan | Có nội dung |
| 7 | [`07-phep-bien-doi-va-phan-phoi-chuan.md`](07-phep-bien-doi-va-phan-phoi-chuan.md) | **Phép biến đổi và phân phối chuẩn**: quy tắc 68–95–99,7, định lý giới hạn trung tâm, kiểm tra tính chuẩn, log, Box-Cox, Yeo-Johnson, quantile; so sánh trên dữ liệu thật; hình 2D/3D; liên hệ các bài toán Data Mining và repo `math-for-ml` | Có nội dung |

Số liệu Online Retail trong note 3–5 tạo bằng [`code/online_retail.py`](code/online_retail.py).

Quy trình khám phá tri thức, bản tra cứu và mẫu đồ án: [`docs/03-quy-trinh-kham-pha-tri-thuc.md`](../../docs/03-quy-trinh-kham-pha-tri-thuc.md).

Tài liệu tham khảo: [`docs/02-tai-lieu-tham-khao.md`](../../docs/02-tai-lieu-tham-khao.md).

## Mục tiêu

- [ ] Phân biệt khai thác dữ liệu với truy vấn, thống kê và học máy.
- [ ] Kể được các bước của KDD và 6 giai đoạn của CRISP-DM.
- [ ] Gắn được một tình huống thực tế với đúng loại bài toán.
- [ ] Tính tay được support, confidence, lift, và giải thích vì sao confidence cao chưa đủ.
- [ ] Chọn được cách chuẩn hóa khi dữ liệu có ngoại lai.
- [ ] Nhận ra rò rỉ dữ liệu trong bước tiền xử lý.
- [ ] Kể được 7 bước khám phá tri thức theo thứ tự.
- [ ] Trình bày được quy trình KDD trên một bộ dữ liệu cụ thể.
- [ ] Phân biệt MCAR, MAR, MNAR; tính được binning, IQR, χ².
- [ ] Dùng được quy tắc 68–95–99,7 và z-score; giải thích vì sao z-score không làm dữ liệu thành chuẩn; chọn được phép biến đổi cho dữ liệu lệch.
- [ ] Phân biệt OCR, HTR, HTG; tính được CER, WER và biết phải chuẩn hóa Unicode.
- [ ] Tính được information gain, precision, recall, F1 và chạy tay k-means.

## Việc cần làm

- [ ] **Hỏi lại các điểm chưa xác nhận** ([note 0](00-ghi-chep-tren-lop.md), mục 0.5).
- [ ] Điền [`docs/01-de-cuong.md`](../../docs/01-de-cuong.md) từ đề cương chính thức.
- [ ] Điền ghi chép trên lớp và ngày học.
- [ ] Chọn topic và **tối thiểu 3 ứng dụng** để demo ([note 0](00-ghi-chep-tren-lop.md), mục 0.2).
- [ ] Chọn paper từ **hội nghị KDD 2022–2026**, track nghiên cứu hoặc ứng dụng; danh sách và gợi ý ở [`papers/`](../../papers/README.md) ([note 0](00-ghi-chep-tren-lop.md), mục 0.2).
- [ ] Ghi lại phân công và đóng góp của từng thành viên ngay từ đầu, để đưa vào báo cáo 4 trang.
- [ ] Làm **demo thực nghiệm (bắt buộc)**; kiểm tra code và dữ liệu của paper chạy được trước khi chốt paper.
- [ ] Chuẩn bị đồ án để thuyết trình **tuần 12–15**.
- [ ] Đối chiếu note 1–7 với slide.
- [ ] Đọc Fayyad và cộng sự (1996) và chương 1 của một giáo trình.
