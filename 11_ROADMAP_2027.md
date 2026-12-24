# 11. Lộ trình triển khai 2027

**Giai đoạn:** 5/5. **Trạng thái:** bản nháp. **Ngân sách:** kịch bản cơ sở ở [10](10_FINANCIAL_PLAN.md), chưa gồm công người sáng lập.

## 1. Toàn cảnh

```mermaid
gantt
  dateFormat YYYY-MM-DD
  axisFormat %d/%m
  section Khách hàng
  Phỏng vấn                :2026-12-28, 2027-01-16
  Khóa 1                   :2027-02-22, 2027-04-18
  Khóa 2                   :2027-04-26, 2027-06-20
  Khóa hè                  :2027-06-28, 2027-08-22
  Khóa 4                   :2027-09-06, 2027-10-31
  Khóa 5                   :2027-11-08, 2028-01-02
  section Sản phẩm
  Bản mẫu, dữ liệu giả lập :2027-01-18, 2027-01-30
  Bản thí điểm             :2027-02-01, 2027-03-14
  Dùng với dữ liệu thật    :2027-03-15, 2027-04-18
  Hoàn thiện MVP           :2027-05-03, 2027-06-30
  Bán thuê bao             :2027-07-01, 2027-12-31
  section Cổng
  Cổng 1                   :milestone, 2027-01-16, 0d
  Cổng 2                   :milestone, 2027-04-30, 0d
  Cổng 3                   :milestone, 2027-06-30, 0d
  Cổng 4                   :milestone, 2027-09-30, 0d
  Cổng 5                   :milestone, 2027-12-31, 0d
```

Tết Nguyên đán 2027 rơi vào ngày 06/02. Kế hoạch không đặt mốc bàn giao trong hai tuần quanh Tết.

## 2. Q1: Nghiên cứu, thiết kế, MVP thí điểm

| Mục | Nội dung |
|---|---|
| **Mục tiêu** | Xác nhận có người trả tiền; khai giảng khóa 1; ClassMate sẵn sàng với phạm vi hẹp |
| **Công việc** | 35 phỏng vấn; tư vấn pháp lý; giấy phép; chương trình Scratch 8 buổi; bản mẫu; bản thí điểm; đo thời gian làm báo cáo hiện tại |
| **Deliverables** | Báo cáo phỏng vấn; hồ sơ dữ liệu và AI; giáo trình; bản mẫu; bộ đánh giá 60 hồ sơ; bản thí điểm |
| **Nhân lực** | Chủ dự án (sản phẩm, bán hàng); 1 lập trình viên; 1 giáo viên; luật sư theo việc |
| **Ngân sách** | Chi cố định 23,5 triệu đồng |
| **KPI** | 12 giáo viên, 15 phụ huynh, 8 trung tâm được phỏng vấn; 20 em đăng ký; 3 trung tâm đồng ý thử có phí |
| **Rủi ro** | Giấy phép chậm; thiếu thời gian phát triển; Tết làm chậm tuyển sinh |

**Bản thí điểm chỉ gồm:** đăng nhập, phân quyền theo lớp, đồng ý, ghi quan sát, dòng thời gian, nháp báo cáo, duyệt, xuất PDF. Mã nguồn đã có `tenant_id` và RLS, nhưng chưa có tự đăng ký, liên kết phụ huynh hoặc gói cước.

**Trình tự dữ liệu trong khóa 1**

1. **22/02–14/3:** giáo viên làm báo cáo theo cách hiện tại để đo thời gian; tập ClassMate bằng dữ liệu giả lập.
2. **15/3–18/4:** dùng dữ liệu thật **chỉ khi** qua toàn bộ cổng ở tài liệu 08.
3. Giáo viên trường ngoài chỉ dùng dữ liệu giả lập, trừ khi nhà trường và phụ huynh đồng ý bằng văn bản.

**Cổng 1, 16/01:** ít nhất 5/8 chủ trung tâm coi báo cáo tiến bộ là một trong ba vấn đề lớn nhất. Dưới 3/8 thì dừng hướng trung tâm và phỏng vấn lại. Kết quả 3–4 thì phỏng vấn thêm 5 nơi.

## 3. Q2: Thử nghiệm thật và thương mại bước đầu

| Mục | Nội dung |
|---|---|
| **Mục tiêu** | Chứng minh giáo viên dùng đều và phụ huynh học tiếp; có trung tâm trả tiền thử |
| **Công việc** | Kết thúc khóa 1; đánh giá; khóa 2; 3 trung tâm chạy thử; hoàn thiện MVP; chuẩn bị khóa hè |
| **Deliverables** | Báo cáo thí điểm; bản R2 có tổ chức, nhập Excel, liên kết phụ huynh; hướng dẫn cài đặt; hợp đồng mẫu |
| **Nhân lực** | Chủ dự án; 1 lập trình viên; 1–2 giáo viên |
| **Ngân sách** | Chi cố định 34,5 triệu đồng, gồm thiết bị 14 triệu |
| **KPI** | 70% giáo viên dùng hằng tuần; giảm 30% thời gian báo cáo; 50% phụ huynh học tiếp; 3 trung tâm thử có phí |
| **Rủi ro** | Ghi quan sát không đều; mẫu nhỏ gây hiểu sai; phụ huynh nghỉ hè |

**Cổng 2, 30/4:** chỉ đầu tư hoàn thiện MVP khi đạt ít nhất 3 trong 4 điều kiện: 70% dùng hằng tuần, giảm 30% thời gian, 50% học tiếp, không có sự cố dữ liệu nghiêm trọng. Điều kiện an toàn là bắt buộc. Nếu dưới 40% dùng hằng tuần hoặc dưới 30% học tiếp thì dừng và đổi hướng.

**Cổng 3, 30/6:** ít nhất 2 trong 3 trung tâm thử đồng ý trả 399.000đ/tháng; cài đặt dưới 60 phút.

## 4. Q3: Mở rộng sản phẩm, khách hàng, chương trình

| Mục | Nội dung |
|---|---|
| **Mục tiêu** | Bán lặp lại; khóa hè đạt sĩ số; giảm công hỗ trợ |
| **Công việc** | Bán trực tiếp; bảng tổng hợp cho trung tâm; hoạt động ở nhà; thử giá; soạn mục tiêu Toán lớp 2 |
| **Deliverables** | R3; 30 hoạt động đã duyệt; tài liệu bán hàng; một tình huống khách hàng có đồng ý công bố |
| **Nhân lực** | Thêm 1 hỗ trợ bán thời gian; 2 giáo viên |
| **Ngân sách** | Chi cố định 20,5 triệu đồng |
| **KPI** | 6 trung tâm trả phí cuối tháng 9; rời bỏ tối đa 5% mỗi tháng; khóa hè 36 em |
| **Rủi ro** | Mỗi trung tâm đòi tính năng riêng; hỗ trợ quá tải; đối thủ miễn phí |

**Cổng 4, 30/9:** ít nhất 5 trung tâm đang trả tiền; ít nhất 80% trong số đó dùng hằng tuần; hỗ trợ dưới 2 giờ mỗi trung tâm mỗi tháng. Nếu dưới 3 trung tâm thì ngừng thêm tính năng và xem lại khách hàng hoặc giá.

## 5. Q4: Chuẩn hóa và quyết định bước tiếp

| Mục | Nội dung |
|---|---|
| **Mục tiêu** | Nền tảng ổn định; quyết định mở rộng 2028 bằng dữ liệu |
| **Công việc** | Tự động hóa cài đặt; diễn tập khôi phục; Worksheet và Quiz từ kho đã duyệt; tập huấn giáo viên; thử gói 699.000đ |
| **Deliverables** | R4; 300 câu hỏi đã duyệt; báo cáo bảo mật; kế hoạch 2028 |
| **Nhân lực** | Như Q3; chuyên gia rà soát bảo mật theo việc |
| **Ngân sách** | Chi cố định 21,0 triệu đồng |
| **KPI** | 15 trung tâm; lãi góp ClassMate từ 60%; khôi phục dưới 4 giờ |
| **Rủi ro** | Mở rộng quá sớm; mất chất lượng nội dung; phụ thuộc người sáng lập |

**Cổng 5, 31/12:** xem xét Learning Path hoặc gói trường khi có 15 trung tâm trả phí, rời bỏ dưới 5% mỗi tháng trong ba tháng, và lãi góp từ 60%. AI Tutor cần thêm cổng pháp lý và an toàn riêng.

## 6. Phân công theo vai trò

| Việc | Chịu trách nhiệm | Thực hiện | Góp ý |
|---|---|---|---|
| Chọn khách hàng, giá, ngân sách | Chủ dự án | Chủ dự án | Giáo viên, trung tâm |
| Chất lượng giáo dục | Phụ trách chuyên môn | Giáo viên | Phụ huynh |
| Sản phẩm và kỹ thuật | Phụ trách sản phẩm | Lập trình viên | Giáo viên |
| Dữ liệu và an toàn | **Một người được chỉ định bằng văn bản** | Kỹ thuật, vận hành | Luật sư |
| Bán hàng và chăm sóc | Chủ dự án | Hỗ trợ từ Q3 | Sản phẩm |

Một người có thể giữ nhiều vai trò. Tuy nhiên, người duyệt nội dung không được là tác giả, và người rà soát bảo mật không được là người viết phần đó.

## 7. Bốn tuần đầu tiên

| Tuần | Việc | Kết quả |
|---|---|---|
| 28/12–02/01 | Lập danh sách 40 người; hẹn phỏng vấn; hỏi báo giá 2 luật sư; xác nhận giấy phép | 15 lịch hẹn |
| 04/01–09/01 | 18 phỏng vấn; quan sát 2 giáo viên làm báo cáo thật | Bản ghi, số đo thời gian |
| 11/01–16/01 | 17 phỏng vấn; tổng hợp; họp Cổng 1 | Quyết định đi tiếp hoặc đổi |
| 18/01–23/01 | Bản mẫu; giáo án 8 buổi; mời đặt chỗ | Trình diễn cho 3 trung tâm |
