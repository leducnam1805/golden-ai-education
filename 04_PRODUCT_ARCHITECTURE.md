# 04. Kiến trúc sản phẩm

**Giai đoạn:** 2/5. **Trạng thái:** bản nháp, theo giả định khách hàng tạm ở [03](03_BUSINESS_ARCHITECTURE.md).

## 1. Nguyên tắc chọn sản phẩm

Một sản phẩm chỉ được xây khi trả lời được bốn câu hỏi: ai trả tiền, bằng chứng nhu cầu là gì, dùng lại phần nào của lõi chung, và có thật sự cần AI không.

**Mức ưu tiên:** P0 là MVP. P1 làm sau khi qua cổng tháng 4/2027. P2 xem xét từ 2028. "Không làm" nghĩa là dùng công cụ có sẵn.

## 2. Bản đồ sản phẩm

### 2.1. GOLDEN AI TEACHER

| Sản phẩm | Vấn đề | Tính năng cốt lõi | Cần AI? | Ưu tiên |
|---|---|---|---|---|
| **AI ClassMate** (gộp ClassMaster và Student Analyst) | Quan sát rời rạc, khó thấy em cần giúp | Ghi quan sát, dòng thời gian, danh sách cần chú ý | Một phần | **P0** |
| **AI Parent Report** | Báo cáo mất thời gian, chung chung | Nháp có minh chứng, giáo viên duyệt | Có | **P0** |
| AI Worksheet | Cần bài luyện đúng điểm yếu | Lấy câu hỏi đã duyệt theo mục tiêu | Chủ yếu là tìm kiếm | P1 |
| AI Lesson Planner | Soạn bài | Đã có nhiều công cụ rẻ hoặc miễn phí | Có | Không làm |
| AI Exam Generator | Ra đề theo ma trận | Đã có nhiều công cụ | Có | P2, chỉ khi có ngân hàng câu hỏi đã duyệt |

### 2.2. GOLDEN AI PARENT

| Sản phẩm | Tính năng cốt lõi | Cần AI? | Ưu tiên |
|---|---|---|---|
| Xem báo cáo qua liên kết có xác thực | Đọc báo cáo đã duyệt, phản hồi một chạm | Không | **P0** |
| Gợi ý hoạt động 10 phút ở nhà | Chọn từ kho đã duyệt | Xếp hạng gợi ý | P1 |
| Lịch sử tiến bộ | Các báo cáo theo thời gian | Không | P1 |
| Trò chuyện với AI về cách đồng hành | Hỏi đáp trên tài liệu đã duyệt | Có | P2 |

### 2.3. GOLDEN FUTURE KIDS

| Sản phẩm | Tính năng cốt lõi | Cần AI? | Ưu tiên |
|---|---|---|---|
| **Khóa dự án 8 buổi** | Scratch, sản phẩm cuối khóa, an toàn số | Không | **P0** |
| Tin học và kỹ năng máy tính | Ghép vào ba buổi đầu của khóa dự án | Không | P0, không tách khóa |
| Khóa AI có trách nhiệm | Giáo viên trình diễn, trẻ thảo luận và làm dự án | Giáo viên điều khiển | P1 |
| Robotics | Cần bộ thiết bị riêng | Không | P2 |

### 2.4. GOLDEN AI SCHOOL

| Sản phẩm | Ưu tiên | Lý do |
|---|---|---|
| Quản lý lớp, giáo viên, học viên ở mức tối thiểu | **P0** | ClassMate cần dữ liệu này |
| Bảng tổng hợp cho chủ trung tâm | P1 | Hỗ trợ bán gói trung tâm |
| Học phí, chấm công, nhiều cơ sở | Không làm | Easy Edu và Easyklass đã có; ưu tiên nhập và xuất dữ liệu |
| Quản trị trường công | P2 | Bán chậm, yêu cầu tuân thủ cao |

### 2.5. GOLDEN AI STUDENT

| Sản phẩm | Ưu tiên | Điều kiện mở |
|---|---|---|
| AI Quiz từ ngân hàng đã duyệt, chấm bằng quy tắc | P1 | Có ít nhất 300 câu đã duyệt |
| AI Learning Path | P2 | Có dữ liệu tiến bộ và đánh giá sư phạm |
| AI Tutor, Math, English, Vietnamese | P2 | Nhà cung cấp LLM cho phép dùng với trẻ, có ý kiến pháp lý, có bằng chứng an toàn |
| AI Coding Kids | P2 | Khóa học trực tiếp đã ổn định |

## 3. Phụ thuộc và phần dùng chung

```mermaid
flowchart LR
  ID[Tài khoản, tổ chức, quyền] --> CM[AI ClassMate]
  CON[Đồng ý của phụ huynh] --> CM
  LO[Danh mục mục tiêu học tập] --> CM
  CM --> PR[Báo cáo phụ huynh]
  LO --> QB[Ngân hàng câu hỏi đã duyệt]
  QB --> WS[Worksheet]
  QB --> QZ[Quiz]
  CM --> LP[Learning Path]
  QZ --> LP
  LP --> TU[AI Tutor]
```

| Thành phần dùng chung | P0 dùng | Sản phẩm sau dùng lại |
|---|---|---|
| Tổ chức, vai trò, đồng ý | ClassMate, báo cáo | Tất cả |
| Mục tiêu học tập | Gắn quan sát | Worksheet, Quiz, Learning Path |
| Quan sát và bằng chứng | Dòng thời gian | Bảng tổng hợp, Learning Path |
| Quy trình nháp, duyệt, gửi | Báo cáo | Mọi nội dung do AI tạo |
| Cổng gọi LLM | Hai tác vụ AI | Tất cả |

## 4. MVP: AI ClassMate

### 4.1. Kế thừa từ bản mẫu

| Phần hiện có | Quyết định |
|---|---|
| Next.js, FastAPI, PostgreSQL, Docker | Giữ |
| Tám quy tắc rà soát dữ liệu thi đua | Giữ như một mô-đun tùy chọn |
| Trạng thái nháp và duyệt | Giữ và siết: duyệt từng bản |
| Nhận xét theo mẫu câu | Thay bằng LLM có trích dẫn quan sát; mẫu câu làm phương án dự phòng |
| Duyệt hàng loạt mọi bản nháp | **Bỏ**, vì làm mất ý nghĩa của việc giáo viên giám sát |
| Tháng và lớp cố định trong mã | Thay bằng tổ chức, lớp và kỳ báo cáo |
| Chưa có đăng nhập, CORS mở | Làm trước khi dùng dữ liệu thật |
| Điểm cộng, trừ về nề nếp | Tắt mặc định; trọng tâm là mục tiêu học tập |
| Dữ liệu khởi tạo | Thay toàn bộ bằng dữ liệu giả lập |

### 4.2. Luồng chính

```mermaid
sequenceDiagram
  actor T as Giáo viên
  participant C as ClassMate
  participant A as Dịch vụ AI
  actor P as Phụ huynh
  T->>C: Ghi quan sát trong 10 giây
  C->>C: Quy tắc tìm em cần chú ý
  C-->>T: Danh sách kèm lý do
  T->>C: Yêu cầu nháp báo cáo
  C->>A: Quan sát đã bỏ định danh
  A-->>C: Nháp, mỗi ý có mã quan sát
  C-->>T: Nháp và minh chứng
  T->>C: Sửa, duyệt
  C-->>P: Liên kết báo cáo đã duyệt
```

### 4.3. Yêu cầu và tiêu chí nghiệm thu

| Mã | Yêu cầu | Tiêu chí nghiệm thu |
|---|---|---|
| F1 | Ghi quan sát | Trung vị dưới 15 giây trên điện thoại; dùng được khi mạng chập chờn |
| F2 | Gắn mục tiêu | Chọn từ danh mục đã duyệt; có thể để trống và bổ sung sau |
| F3 | Dòng thời gian | Mỗi mục hiện người ghi và thời gian; sửa có lịch sử |
| F4 | Danh sách cần chú ý | Chỉ dùng quy tắc giải thích được, ví dụ "14 ngày chưa có quan sát" |
| F5 | Nháp báo cáo | Mỗi nhận định dẫn ít nhất một quan sát; thiếu dữ liệu thì nói thiếu |
| F6 | Duyệt | Không thể gửi khi chưa mở và duyệt từng bản |
| F7 | Phụ huynh xem | Liên kết hết hạn, cần mã xác thực, thu hồi được |
| F8 | Đồng ý | Chưa có đồng ý hợp lệ thì không gọi AI và không gửi báo cáo |
| F9 | Xuất và xóa | Quản lý xuất được dữ liệu; yêu cầu xóa có theo dõi thời hạn |

**Ngoài phạm vi MVP:** ứng dụng di động riêng, chat, giọng nói, ảnh chụp bài làm, tích hợp vnEdu, thanh toán trong ứng dụng.

### 4.4. Chỉ số sản phẩm

| Chỉ số | Mục tiêu tháng 4/2027 |
|---|---|
| Giáo viên dùng hằng tuần (chỉ số chính) | 70% trong 5 tuần dùng thật |
| Giảm thời gian làm báo cáo so với đo ban đầu | Ít nhất 30% |
| Nháp được duyệt sau khi sửa ít | Ít nhất 60%, định nghĩa là thay đổi dưới 20% số từ |
| Nhận định không có minh chứng | 0 trong mẫu kiểm tra 50 báo cáo |
| Phụ huynh mở báo cáo | Ít nhất 70% |

Các mục tiêu này do nhóm đặt ra để ra quyết định, không phải chuẩn ngành. Thời gian phải được đo trực tiếp trước và sau, có nhật ký, trước khi dùng trong quảng cáo hoặc hồ sơ bán hàng.

## 5. Lộ trình sản phẩm

| Mốc | Phát hành | Điều kiện để làm tiếp |
|---|---|---|
| **R0**, 30/01/2027 | Bản mẫu với dữ liệu giả lập | Phỏng vấn đạt ngưỡng |
| **R1**, 15/3/2027 | Bản thí điểm rút gọn cho 5 giáo viên: F1, F3, F5, F6, F8 và xuất PDF | Đăng nhập, phân quyền, đồng ý, sao lưu hoạt động |
| **R2**, 30/6/2027 | MVP đầy đủ F1–F9, gói trung tâm, nhập từ Excel | Qua cổng tháng 4 |
| **R3**, 30/9/2027 | Bảng tổng hợp trung tâm, hoạt động ở nhà | Ít nhất 5 trung tâm trả tiền |
| **R4**, 31/12/2027 | Worksheet và Quiz từ ngân hàng đã duyệt | Ít nhất 300 câu đã duyệt |
| **2028** | Learning Path, gói trường, xem lại AI Tutor | Quyết định bằng dữ liệu 2027 |

## 6. Phần còn mở

- Tên thương mại thay cho "ClassMate".
- Mục tiêu học tập đầu tiên: đề xuất bắt đầu với chương trình GOLDEN FUTURE KIDS, vì GOLDEN sở hữu nội dung.
- Trung tâm muốn báo cáo qua Zalo, bản in hay liên kết web.
