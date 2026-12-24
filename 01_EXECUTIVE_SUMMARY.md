# 01. Tóm tắt điều hành: GOLDEN AI EDUCATION

**Ngày:** 24/12/2026. **Trạng thái:** bản nháp để chủ dự án duyệt.

## 1. Đề xuất

Năm 2027, GOLDEN nên làm **hai việc**, không triển khai năm trụ cột cùng lúc:

1. **GOLDEN FUTURE KIDS** mở khóa dự án công nghệ 8 buổi cho trẻ 7–11 tuổi, để có doanh thu sớm và một lớp học thật.
2. **AI ClassMate** trở thành công cụ theo dõi tiến bộ có bằng chứng cho trung tâm nhỏ. AI soạn nháp, giáo viên duyệt, phụ huynh nhận báo cáo rõ ràng.

AI Tutor cho trẻ, phần mềm quản trị trường công và công cụ soạn giáo án được hoãn hoặc không làm.

## 2. Vì sao

| Phát hiện | Hệ quả |
|---|---|
| Khảo sát 34.571 giáo viên: 76% đã dùng AI | Không cần thêm một công cụ tạo văn bản chung |
| Công cụ nhận xét tiểu học có giá 30.000đ/năm; AI Buddy miễn phí | Không bán lời nhận xét đơn lẻ |
| Danh mục AI rủi ro cao có tự động đánh giá và phân tích hành vi người học | Giáo viên duyệt từng bản, không xếp hạng |
| Điều khoản Gemini API không cho phép ứng dụng dành cho người dưới 18 tuổi | Chưa cho trẻ trò chuyện trực tiếp với AI |
| Đã có bản mẫu ClassMate bằng Next.js, FastAPI và PostgreSQL | Kế thừa, không viết lại từ đầu |

Nguồn và mức độ tin cậy nằm trong [02](02_MARKET_RESEARCH.md) và [05](05_AI_ARCHITECTURE.md).

## 3. Con số chính

Tất cả là **giả định mô hình**, không phải dự báo đã kiểm chứng.

| Năm 2027 | Thận trọng | Cơ sở | Tăng trưởng |
|---|---|---|---|
| Doanh thu | 100 triệu | 190 triệu | 310 triệu |
| Dòng tiền vận hành | −9 triệu | +0,6 triệu | +18 triệu |
| Trung tâm trả phí cuối năm | 5 | 15 | 30 |

Kết quả chưa trả công người sáng lập. Công phát triển MVP khoảng 4 tháng, quy đổi 138 triệu đồng. Với giá 399.000đ/tháng, cần khoảng 151 trung tâm để nuôi một lập trình viên. **Năm 2027 vì vậy là năm chứng minh nhu cầu, chưa phải năm tạo lợi nhuận lớn.**

Nên chuẩn bị 35–40 triệu đồng tiền mặt và giải ngân theo từng cổng.

## 4. Kiến trúc trong một đoạn

Một ứng dụng modular monolith gồm Next.js, FastAPI và PostgreSQL. MVP có hai tác vụ LLM đi qua một gateway chung. Tên học sinh được thay bằng mã trước khi gọi LLM, mỗi nhận định phải dẫn về quan sát, và không có duyệt hàng loạt. Bảy Agent được thiết kế như vai trò có quyền giới hạn; chỉ ba vai trò có mặt trong MVP.

## 5. Các cổng quyết định

| Ngày | Câu hỏi | Đi tiếp khi |
|---|---|---|
| 16/01/2027 | Vấn đề có thật không? | 5/8 trung tâm coi báo cáo tiến bộ là ưu tiên |
| 30/4/2027 | Có được dùng không? | Đạt 3/4 điều kiện, trong đó an toàn là bắt buộc |
| 30/6/2027 | Có trả tiền không? | 2/3 trung tâm thử trả 399.000đ/tháng |
| 30/9/2027 | Có bán lặp lại được không? | 5 trung tâm đang trả tiền |
| 31/12/2027 | Có mở rộng không? | 15 trung tâm, rời bỏ dưới 5% mỗi tháng, lãi góp từ 60% |

## 6. Trạng thái quyết định

| Nội dung | Trạng thái |
|---|---|
| Không làm năm trụ cột cùng lúc | Chủ dự án đã đặt ra |
| Giáo viên kiểm soát quyết định giáo dục | Chủ dự án đã đặt ra |
| Khách hàng trả tiền đầu tiên: phụ huynh, rồi trung tâm nhỏ | **Giả định tạm, chờ chọn** |
| Địa bàn khởi đầu | **Chờ xác nhận** |
| Ngân sách, nhân sự, giấy phép | **Chưa có thông tin** |
| Giá 1,2 triệu đồng/khóa và 399.000đ/tháng | Chờ thử nghiệm |

## 7. Ba việc cần làm trước

1. Xác nhận giấy phép của GOLDEN FUTURE KIDS và lấy báo giá tư vấn về AI, dữ liệu trẻ em.
2. Đặt lịch với 8 chủ trung tâm, 12 giáo viên và 15 phụ huynh, bắt đầu từ 28/12/2026.
3. Chọn khách hàng trả tiền đầu tiên và mức ngân sách tối đa trước Cổng 1.

## 8. Bản đồ tài liệu

| Nhóm | Đọc trước |
|---|---|
| Business | [02](02_MARKET_RESEARCH.md), [03](03_BUSINESS_ARCHITECTURE.md), [09](09_GO_TO_MARKET.md), [10](10_FINANCIAL_PLAN.md) |
| Product và Design | [04](04_PRODUCT_ARCHITECTURE.md), [07](07_EDUCATION_KNOWLEDGE_BASE.md), [11](11_ROADMAP_2027.md) |
| Engineering | [04](04_PRODUCT_ARCHITECTURE.md), [05](05_AI_ARCHITECTURE.md), [06](06_SYSTEM_ARCHITECTURE.md), [08](08_DATA_SECURITY.md) |
| Quản lý rủi ro | [08](08_DATA_SECURITY.md), [12](12_RISK_MANAGEMENT.md) |
