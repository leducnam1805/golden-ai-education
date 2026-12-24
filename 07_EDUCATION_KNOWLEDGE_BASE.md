# 07. Kho tri thức giáo dục

**Giai đoạn:** 3/5. **Trạng thái:** bản nháp. **Đọc cùng:** [05](05_AI_ARCHITECTURE.md).

## 1. Nguyên tắc

1. **Nội dung do AI tạo không bao giờ tự trở thành tri thức đã xác thực.** Nó luôn bắt đầu ở `DRAFT` và cần người có chuyên môn duyệt.
2. Mỗi mục có nguồn, quyền sử dụng, người duyệt, phiên bản và ngày rà soát.
3. Hệ thống sản xuất chỉ truy xuất mục `APPROVED` và còn hiệu lực.
4. Dữ liệu học sinh **không nằm trong** kho tri thức.
5. Bắt đầu hẹp: chương trình của GOLDEN FUTURE KIDS trước, môn Toán lớp 2 sau.

## 2. Phạm vi theo giai đoạn

| Giai đoạn | Nội dung | Số lượng mục tiêu |
|---|---|---|
| Q1/2027 | Mục tiêu và rubric của khóa Scratch 8 buổi | 20–30 mục tiêu |
| Q1–Q2 | Hoạt động ở nhà 10 phút | 30 hoạt động |
| Q3 | Mục tiêu Toán lớp 2 theo Chương trình GDPT 2018 | Theo văn bản chính thức |
| Q4 | Ngân hàng câu hỏi Toán lớp 2 | 300 câu đã duyệt |
| 2028 | Các lớp và môn khác | Theo nhu cầu có người trả tiền |

## 3. Mô hình tri thức

```mermaid
flowchart TB
  P[Chương trình] --> S[Môn, lớp]
  S --> TP[Chủ đề]
  TP --> O[Yêu cầu cần đạt]
  O --> SK[Kỹ năng thành phần]
  SK --> Q[Câu hỏi]
  SK --> A[Hoạt động]
  SK --> R[Tiêu chí quan sát]
  SK --> M[Lỗi thường gặp]
  Q --> E[Ma trận và đề]
  SK -.tiên quyết.-> SK
```

| Loại | Trường riêng |
|---|---|
| **Yêu cầu cần đạt** | Mã, nguyên văn, lớp, môn, chủ đề, văn bản nguồn |
| **Kỹ năng thành phần** | Mô tả, kỹ năng tiên quyết, ví dụ |
| **Học liệu, bài giảng** | Mục tiêu, thời lượng, vật liệu, điều chỉnh cho học sinh cần hỗ trợ |
| **Câu hỏi** | Đề, đáp án, giải thích, mức độ, kỹ năng, lỗi mà từng phương án sai phản ánh |
| **Ma trận đề** | Mục tiêu, mức độ, số câu, điểm, thời gian |
| **Tiêu chí đánh giá** | Biểu hiện quan sát được, mức mô tả, ví dụ |
| **Phương pháp sư phạm** | Tình huống dùng, bước, giới hạn, nguồn |

**Trường chung:** `id`, `type`, `title`, `body`, `grade`, `subject`, `status`, `version`, `source_type`, `source_ref`, `license`, `ai_assisted`, `author_id`, `reviewer_id`, `approved_at`, `review_due_at`, `supersedes_id`.

### Ví dụ câu hỏi

```yaml
id: q_math2_add_0001
type: question
grade: 2
subject: math
skill_ids: [add_within_100_with_carry]
stem: "Lan có 27 viên bi, mẹ cho thêm 15 viên. Lan có tất cả bao nhiêu viên bi?"
answer: "42"
explanation: "7 + 5 = 12, viết 2 nhớ 1; 2 + 1 + 1 = 4. Vậy 27 + 15 = 42."
distractors:
  - {value: "32", misconception: "Quên cộng số nhớ"}
  - {value: "12", misconception: "Thực hiện phép trừ"}
status: DRAFT
ai_assisted: true
source_type: original
license: owned
```

## 4. Quy trình kiểm duyệt

```mermaid
stateDiagram-v2
  [*] --> DRAFT
  DRAFT --> IN_REVIEW: Gửi duyệt
  IN_REVIEW --> DRAFT: Cần sửa
  IN_REVIEW --> APPROVED: Đủ người duyệt
  APPROVED --> NEEDS_REVIEW: Có báo lỗi hoặc đến hạn
  NEEDS_REVIEW --> APPROVED: Xác nhận lại
  NEEDS_REVIEW --> RETIRED: Thu hồi
  APPROVED --> RETIRED: Bị thay thế
```

| Loại nội dung | Người duyệt |
|---|---|
| Hoạt động, học liệu | 1 giáo viên không phải tác giả |
| Câu hỏi, đáp án | 1 giáo viên; giải lại độc lập trước khi xem đáp án |
| Yêu cầu cần đạt, tiêu chí đánh giá | 2 người; đối chiếu văn bản chính thức |
| Nội dung về an toàn, sức khỏe tâm lý | Chuyên gia phù hợp; nếu không có thì không đăng |

**Danh sách kiểm:** đúng kiến thức; phù hợp lớp; tiếng Việt rõ; không thiên lệch; đáp án duy nhất khi cần; nguồn và quyền rõ; không có thông tin cá nhân.

## 5. Nguồn và bản quyền

| Nguồn | Cách dùng |
|---|---|
| Văn bản chương trình của Bộ | Lưu nguyên văn phần cần thiết, dẫn số văn bản và phiên bản |
| Sách giáo khoa | Chỉ dẫn tên bài và trang; không sao chép nội dung khi chưa có phép |
| Nội dung GOLDEN tự viết | Giữ bằng chứng tác giả và quyền |
| Giáo viên đóng góp | Có thỏa thuận quyền sử dụng |
| Tài liệu trên mạng | Không nhập khi giấy phép không rõ |
| AI tạo | Ghi `ai_assisted: true`; duyệt như nội dung mới |

## 6. Truy xuất

1. Lọc cứng theo `APPROVED`, lớp, môn, quyền của tổ chức.
2. Tìm theo mã mục tiêu trước, từ khóa tiếng Việt sau. Thêm vector khi kho trên 1.000 mục.
3. Trả mã và phiên bản để trích dẫn.
4. Không tìm thấy thì trả "chưa có nội dung đã duyệt". **Không** để LLM điền vào chỗ trống.

**Đánh giá truy xuất:** 50 câu hỏi do giáo viên viết; mục đúng nằm trong 5 kết quả đầu ở ít nhất 90% trường hợp.

## 7. Cập nhật và phản hồi

- Mỗi lần dùng lưu phiên bản nội dung, để truy ngược khi phát hiện lỗi.
- Nút "Báo sai" chuyển mục sang `NEEDS_REVIEW`. Lỗi kiến thức hoặc an toàn bị ẩn ngay, xử lý trong hai ngày làm việc.
- Rà soát định kỳ 12 tháng, hoặc khi Bộ thay đổi chương trình.
- Tỷ lệ trả lời đúng của từng câu chỉ dùng ở dạng tổng hợp, ít nhất 20 lượt, để tìm câu gây nhầm. Không tự đổi mức độ câu hỏi.

## 8. Vai trò và khối lượng

| Vai trò | Trách nhiệm |
|---|---|
| Chủ kho tri thức | Tiêu chuẩn, ưu tiên, chất lượng cuối |
| Tác giả | Viết, ghi nguồn |
| Người duyệt | Kiểm tra độc lập, có quyền từ chối |

**Giả định khối lượng:** một câu hỏi mất 12 phút viết và 6 phút duyệt. 300 câu cần khoảng 90 giờ. Đo lại sau 30 câu đầu, trước khi cam kết ngày phát hành Quiz.
