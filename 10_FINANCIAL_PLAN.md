# 10. Kế hoạch tài chính 2027

**Giai đoạn:** 4/5. **Trạng thái:** mô hình giả định, **không phải dự báo đã kiểm chứng**. Tính lại bằng `python3 tools/financial_model.py`.

## 1. Kết luận

| | Thận trọng | Cơ sở | Tăng trưởng |
|---|---|---|---|
| Lượt học sinh trong năm | 78 | 142 | 226 |
| Trung tâm trả phí cuối năm | 5 | 15 | 30 |
| Doanh thu | 100,0 triệu | 189,6 triệu | 309,9 triệu |
| Dòng tiền vận hành cả năm | **−9,0 triệu** | **+0,6 triệu** | **+18,3 triệu** |
| Mức âm lũy kế thấp nhất cuối quý | −15,6 triệu | −15,2 triệu | −16,7 triệu |
| Sau khi tính 4 tháng công phát triển MVP | −147,0 triệu | −137,4 triệu | −119,7 triệu |

1. Kịch bản cơ sở chỉ **vừa đủ chi phí tiền mặt**, chưa trả công cho người sáng lập.
2. GOLDEN FUTURE KIDS tạo khoảng 90% doanh thu cơ sở. ClassMate năm 2027 là khoản đầu tư để học.
3. Nên chuẩn bị **35–40 triệu đồng tiền mặt**. Khoản này gồm chi cố định Q1 khoảng 23,5 triệu và phần dự phòng do tiền ra trước tiền vào. Chưa gồm lương người sáng lập.

## 2. Phạm vi và giả định chung

**Chưa bao gồm:** lương người sáng lập, thuế, lãi vay, đặt cọc hoặc sửa chữa địa điểm, bảo hiểm, chi phí tuyển dụng, và hồ sơ pháp lý ngoài mức dự trù. Hai máy HP được coi là có sẵn.

| Giả định | Giá trị | Cơ sở |
|---|---|---|
| Học phí | 1,2 triệu đồng/8 buổi | Cần thử; thấp hơn giá tham khảo ở tài liệu 03 |
| Giáo viên và địa điểm | 350.000đ/buổi | Giả định, lấy báo giá địa phương |
| Vật liệu | 60.000đ/em/khóa | Giả định |
| Giá ClassMate | 399.000đ/tháng | Cần thử |
| AI | 80.000đ/trung tâm/tháng | Tính ở tài liệu 05 |
| Hỗ trợ | 50.000đ/trung tâm/tháng | Giả định, chưa gồm công người sáng lập |
| Phí thanh toán | 2% | Giả định |
| Phát triển MVP | 4 tháng công × 34,5 triệu đồng | Khối lượng là giả định; đơn giá là trung vị full-stack 3–4 năm theo ITviec [1] |

Doanh thu khóa được ghi vào quý khai giảng để đơn giản. Khóa Q1 kết thúc trong Q2, nên một phần tiền thu Q1 là nghĩa vụ chưa hoàn thành.

## 3. Giả định theo kịch bản

| | Thận trọng | Cơ sở | Tăng trưởng |
|---|---|---|---|
| Học sinh ở 5 khóa | 12, 14, 20, 16, 16 | 20, 24, 36, 30, 32 | 24, 36, 60, 50, 56 |
| Sĩ số trung bình | 4 | 4, sau đó 6 | 4, 6, sau đó 8 |
| Trung tâm từ tháng 7 đến tháng 12 | 1, 1, 2, 3, 4, 5 | 2, 4, 6, 9, 12, 15 | 4, 8, 13, 18, 24, 30 |
| Đầu tư thiết bị | Không | 14 triệu | 28 triệu |
| Hỗ trợ bán thời gian | Không | Từ Q3 | Từ Q2 |

Sĩ số 6 hoặc 8 cần thêm máy, hoặc phụ huynh cho con mang máy. Tiền thử có phí của trung tâm trong Q2 không được tính vào mô hình.

## 4. Kết quả theo quý

Đơn vị: triệu đồng.

### Cơ sở

| | Q1 | Q2 | Q3 | Q4 | Năm |
|---|---|---|---|---|---|
| Doanh thu khóa học | 24,0 | 72,0 | 36,0 | 38,4 | 170,4 |
| Doanh thu ClassMate | 0 | 0 | 4,8 | 14,4 | 19,2 |
| Lãi góp | 8,3 | 39,0 | 22,6 | 30,2 | 100,1 |
| Chi phí cố định | 23,5 | 34,5 | 20,5 | 21,0 | 99,5 |
| Dòng tiền | −15,2 | 4,5 | 2,1 | 9,2 | 0,6 |
| Lũy kế | −15,2 | −10,7 | −8,6 | 0,6 | |

### Thận trọng

| | Q1 | Q2 | Q3 | Q4 | Năm |
|---|---|---|---|---|---|
| Doanh thu | 14,4 | 40,8 | 20,8 | 24,0 | 100,0 |
| Lãi góp | 5,0 | 14,1 | 7,7 | 9,8 | 36,6 |
| Chi phí cố định | 20,6 | 12,0 | 7,0 | 6,0 | 45,6 |
| Dòng tiền | −15,6 | 2,1 | 0,7 | 3,8 | −9,0 |

### Tăng trưởng

| | Q1 | Q2 | Q3 | Q4 | Năm |
|---|---|---|---|---|---|
| Doanh thu | 28,8 | 115,2 | 70,0 | 95,9 | 309,9 |
| Lãi góp | 10,0 | 69,3 | 44,8 | 61,7 | 185,8 |
| Chi phí cố định | 25,5 | 70,5 | 35,0 | 36,5 | 167,5 |
| Dòng tiền | −15,5 | −1,2 | 9,8 | 25,2 | 18,3 |

## 5. Chi phí cố định cả năm

Đơn vị: triệu đồng.

| Khoản | Thận trọng | Cơ sở | Tăng trưởng |
|---|---|---|---|
| Pháp lý, nhãn hiệu | 20,0 | 25,0 | 25,0 |
| Thiết bị | 0 | 14,0 | 28,0 |
| Marketing | 10,0 | 20,0 | 40,0 |
| Hạ tầng, công cụ | 7,6 | 10,5 | 14,5 |
| Hỗ trợ bán thời gian | 0 | 18,0 | 45,0 |
| Hành chính, dự phòng | 8,0 | 12,0 | 15,0 |
| **Tổng** | **45,6** | **99,5** | **167,5** |

Khoản pháp lý là dự trù, **chưa có báo giá**. Đây là khoản dễ sai nhất trong Q1 vì phạm vi hồ sơ dữ liệu và AI chưa rõ.

## 6. Chi phí MVP

| Hạng mục | Tháng công | Giá trị quy đổi |
|---|---|---|
| Đăng nhập, tổ chức, phân quyền, đồng ý | 1,25 | 43,1 triệu |
| Quan sát, dòng thời gian, quy tắc | 1,0 | 34,5 triệu |
| Nháp AI, kiểm tra, đánh giá | 0,75 | 25,9 triệu |
| Duyệt, chia sẻ báo cáo | 0,5 | 17,3 triệu |
| Kiểm thử, sao lưu, triển khai | 0,5 | 17,3 triệu |
| **Tổng** | **4,0** | **138,0 triệu** |

Nếu chỉ một người làm toàn thời gian, 4 tháng công **không kịp** ngày 22/02/2027. Vì vậy, bản thí điểm ngày 15/3 dùng phạm vi rút gọn nêu ở tài liệu 11. Nếu phải thuê ngoài, không khởi động MVP trước khi có đủ vốn hoặc đặt cọc từ khách hàng.

## 7. Chỉ số đơn vị

| ClassMate | Thận trọng | Cơ sở | Tăng trưởng |
|---|---|---|---|
| Lãi góp mỗi tháng | 261.000đ | 261.000đ | 261.000đ |
| Gross margin | 65% | 65% | 65% |
| Rời bỏ mỗi tháng | 10% | 5% | 3% |
| LTV | 2,6 triệu | 5,2 triệu | 8,7 triệu |
| CAC | 2,5 triệu | 1,5 triệu | 1,2 triệu |
| LTV/CAC | **1,0** | 3,5 | 7,3 |
| Hoàn vốn | 9,6 tháng | 5,7 tháng | 4,6 tháng |

LTV được tính bằng lãi góp chia tỷ lệ rời bỏ. Chưa có dữ liệu giữ chân thật, nên LTV của hai kịch bản sau chỉ để so sánh. CAC chưa gồm thời gian bán hàng của người sáng lập.

## 8. Điểm hòa vốn

- **Theo khóa học:** với lớp 6 em, chi cố định cơ sở 99,5 triệu cần khoảng **154 lượt học sinh/năm** nếu không có ClassMate.
- **Theo ClassMate:** một lập trình viên 34,5 triệu cộng 5 triệu chi khác mỗi tháng cần khoảng **151 trung tâm**.
- **Nếu dùng mô hình AI rẻ hơn:** lãi góp tăng lên 333.000đ, cần khoảng 119 trung tâm.
- **Nếu tăng doanh thu mỗi trung tâm lên 699.000đ** và chi phí biến đổi giữ nguyên, lãi góp khoảng 555.000đ, cần khoảng 71 trung tâm.

Phép tính cuối cho thấy cần tìm gói có giá trị cao hơn, thay vì chỉ giảm chi phí AI.

## 9. Độ nhạy của kịch bản cơ sở

| Thay đổi | Tác động lên dòng tiền năm |
|---|---|
| Giảm 20% học sinh, giữ sĩ số | Khoảng −17,5 triệu |
| Học phí còn 1,0 triệu đồng | Khoảng −27,8 triệu |
| Không có trung tâm nào | Khoảng −12,5 triệu |
| Pháp lý tăng gấp đôi | −25,0 triệu |
| Giáo viên và địa điểm lên 450.000đ/buổi | Khoảng −20,3 triệu |

Học phí, chi phí giáo viên và pháp lý ảnh hưởng nhiều hơn chi phí AI. Đây là ba con số cần xác minh đầu tiên.

## 10. Quy tắc giải ngân

| Cổng | Được chi tối đa, lũy kế | Điều kiện |
|---|---|---|
| Bắt đầu | 5 triệu | Phỏng vấn, tư vấn ban đầu |
| 16/01/2027 | 23,5 triệu | Phỏng vấn đạt ngưỡng; biết hồ sơ pháp lý cần làm |
| 30/4/2027 | 58 triệu | Thí điểm đạt ngưỡng |
| 30/9/2027 | Theo kế hoạch Q4 | Ít nhất 5 trung tâm trả tiền |

Không dùng học phí của buổi chưa dạy để đầu tư phần mềm.

## Nguồn

1. [Lương lập trình viên 2026, dẫn báo cáo ITviec 2025–2026](https://bigocoding.com/bai-viet/muc-luong-lap-trinh-vien-2026-tai-viet-nam/)
