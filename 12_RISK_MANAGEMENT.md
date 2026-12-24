# 12. Quản trị rủi ro

**Giai đoạn:** 5/5. **Trạng thái:** bản nháp. **Rà soát:** hằng tháng và tại mỗi cổng.

## 1. Thang đánh giá

**Khả năng (K)** và **tác động (T)** từ 1 đến 5. Điểm = K × T. Điểm là nhận định ban đầu của nhóm, không phải xác suất đo được.

- **15–25:** xử lý trước khi đi tiếp.
- **8–14:** có người phụ trách và theo dõi hằng tháng.
- **1–7:** chấp nhận và theo dõi.

Rủi ro có T = 5 liên quan tới an toàn trẻ em luôn cần biện pháp trước khi vận hành, bất kể điểm.

## 2. Sổ rủi ro

| Mã | Rủi ro | K | T | Điểm | Biện pháp phòng ngừa | Dấu hiệu sớm | Phương án khi xảy ra | Phụ trách |
|---|---|---|---|---|---|---|---|---|
| R01 | Trung tâm không trả tiền cho báo cáo tiến bộ | 4 | 5 | **20** | Phỏng vấn, thử có phí trước khi xây đủ MVP | Khen nhưng không đặt lịch thử | Đổi vấn đề hoặc khách hàng tại Cổng 1–3 | Chủ dự án |
| R02 | Giáo viên không ghi quan sát đều | 4 | 5 | **20** | Ghi dưới 15 giây, nhắc theo lớp, đo hằng tuần | Dưới 50% dùng ở tuần thứ hai | Rút còn ghi 5 em mỗi buổi; thử ghi theo nhóm | Sản phẩm |
| R03 | Lộ dữ liệu học sinh | 3 | 5 | **15** | Tối thiểu dữ liệu, phân quyền, RLS, dữ liệu giả lập khi phát triển | Quyền thừa, tệp nằm ngoài hệ thống | Quy trình sự cố ở tài liệu 08 | An toàn dữ liệu |
| R04 | Phân loại rủi ro AI hoặc nghĩa vụ dữ liệu bị hiểu sai | 3 | 5 | **15** | Luật sư xác nhận trước dữ liệu thật; tắt xếp hạng và phân tích hành vi | Các văn bản hướng dẫn mới, câu hỏi của Sở | Tắt AI, dùng mẫu câu; bổ sung hồ sơ | Chủ dự án |
| R05 | Thiếu giấy phép hoặc sai loại hình hoạt động | 3 | 5 | **15** | Xác nhận với Sở trước khi quảng cáo tuyển sinh | Hồ sơ kéo dài, yêu cầu bổ sung | Hoãn khai giảng, hoàn tiền | Chủ dự án |
| R06 | Phụ thuộc vào người sáng lập | 4 | 4 | **16** | Tài liệu hóa; người thứ hai có quyền khôi phục | Hoãn việc quá hai tuần | Giảm phạm vi, giữ lớp học trước | Chủ dự án |
| R07 | Hết tiền mặt | 3 | 4 | 12 | Giải ngân theo cổng; dự phòng 35–40 triệu | Đăng ký dưới 50% trước khai giảng 10 ngày | Dừng chi cố định mới, gộp lớp | Chủ dự án |
| R08 | AI Buddy, vnEdu hoặc SMAS ra tính năng tương tự | 4 | 3 | 12 | Tập trung trung tâm nhỏ, báo cáo có minh chứng | Thông báo tính năng, khách so sánh | Chuyên sâu theo loại trung tâm; tích hợp thay vì đối đầu | Sản phẩm |
| R09 | AI viết sai hoặc gây tổn thương cho trẻ | 3 | 4 | 12 | Trích dẫn, bộ đánh giá, giáo viên duyệt từng bản | Tỷ lệ sửa tăng, phản ánh | Thu hồi báo cáo, xin lỗi, tắt tác vụ | Chuyên môn |
| R10 | Giáo viên duyệt mà không đọc | 3 | 4 | 12 | Không duyệt hàng loạt; hiện minh chứng; kiểm tra mẫu | Duyệt nhiều bản trong vài giây | Tạm khóa gửi, trao đổi, kiểm tra lại | Chuyên môn |
| R11 | Nhà cung cấp LLM đổi điều khoản, giá hoặc ngừng dịch vụ | 3 | 3 | 9 | Gateway, mẫu câu dự phòng, hạn mức | Email thay đổi, lỗi tăng | Chuyển dự phòng đã duyệt | Kỹ thuật |
| R12 | Nội dung sai kiến thức hoặc vi phạm bản quyền | 3 | 4 | 12 | Quy trình duyệt, ghi nguồn và quyền | Báo sai, nguồn trống | Ẩn ngay, thu hồi, sửa | Chuyên môn |
| R13 | Phụ huynh mất niềm tin vào học phí trả trước | 3 | 4 | 12 | Khóa 8 buổi, hoàn phí, tách tiền chưa dạy | Hỏi nhiều về hoàn phí | Trả góp hai lần; hoàn tiền đúng hạn | Chủ dự án |
| R14 | Mất an toàn cho trẻ tại lớp | 2 | 5 | 10 | Hai người lớn khi có thể, quy định đón trả, sơ cứu, lọc web | Vắng người hỗ trợ, đón muộn | Quy trình khẩn cấp, liên hệ phụ huynh | Phụ trách lớp |
| R15 | Trung tâm sợ GOLDEN giành học viên | 3 | 3 | 9 | Điều khoản không lôi kéo; bán ngoài địa bàn trước | Từ chối chia sẻ báo cáo mẫu | Dùng dữ liệu giả lập, ký cam kết | Bán hàng |
| R16 | Tranh chấp tên hoặc nhãn hiệu | 3 | 3 | 9 | Tra cứu trước khi làm nhận diện | Kết quả tra cứu trùng | Dùng tên dự phòng | Chủ dự án |
| R17 | Mẫu thí điểm nhỏ dẫn tới kết luận sai | 4 | 3 | 12 | Ghi ngưỡng trước, báo cả số lượng và tỷ lệ | Chỉ kể trường hợp tốt | Lặp lại ở khóa 2 trước khi mở rộng | Sản phẩm |
| R18 | Phạm vi phình to | 4 | 4 | **16** | Chỉ xây P0; mỗi yêu cầu mới thay một yêu cầu cũ | Trên 3 tính năng dở dang | Đóng băng tính năng hai tuần | Sản phẩm |

## 3. Bảy rủi ro phải xử lý trước

| Rủi ro | Việc làm ngay | Hạn |
|---|---|---|
| R01 | Phỏng vấn 8 trung tâm, hỏi về hành vi đã xảy ra | 16/01/2027 |
| R02 | Cho 2 giáo viên thử ghi trên giấy trong một tuần | 16/01/2027 |
| R03 | Kiểm tra nơi đang lưu dữ liệu học sinh; bỏ dữ liệu thật khỏi môi trường phát triển | 28/12/2026 |
| R04 | Lấy ý kiến luật sư về sáu câu hỏi ở mục 4 | 30/01/2027 |
| R05 | Xác nhận giấy phép và loại hình với Sở | 16/01/2027 |
| R06 | Chỉ định người thứ hai có thể khôi phục hệ thống | 14/03/2027 |
| R18 | Khóa phạm vi bản thí điểm theo tài liệu 11 | 01/02/2027 |

## 4. Câu hỏi dành cho luật sư

1. GOLDEN là bên kiểm soát hay bên xử lý trong từng tình huống ở tài liệu 08?
2. Quan sát học tập có trở thành dữ liệu nhạy cảm hoặc dữ liệu theo dõi hành vi không?
3. GOLDEN có được miễn hồ sơ đánh giá tác động và chuyển dữ liệu ra nước ngoài không?
4. ClassMate, với giáo viên duyệt từng bản, có nằm ngoài danh mục rủi ro cao không? Có phải thông báo phân loại không, và hạn tuân thủ là khi nào?
5. GOLDEN FUTURE KIDS cần loại giấy phép nào nếu dạy Scratch, kỹ năng số và AI cho trẻ tiểu học?
6. Thời hạn lưu báo cáo, bằng chứng đồng ý và nhật ký nên là bao lâu?

## 5. Điều kiện dừng ngay

Bất kỳ ai trong nhóm đều có quyền dừng khi:

- Có dấu hiệu dữ liệu học sinh bị truy cập trái phép.
- Báo cáo chưa duyệt được gửi cho phụ huynh.
- AI đưa ra chẩn đoán, đe dọa hoặc nội dung xúc phạm trẻ.
- Cơ quan có thẩm quyền yêu cầu tạm dừng.
- Lớp học không đủ điều kiện an toàn.

Chỉ chủ dự án và người phụ trách an toàn dữ liệu, cùng đồng ý bằng văn bản, mới được cho chạy lại.

## 6. Nhịp quản trị

| Nhịp | Nội dung |
|---|---|
| Hằng tuần | Dấu hiệu sớm của R01, R02, R07, R18 |
| Hằng tháng | Cập nhật điểm, biện pháp quá hạn, sự cố suýt xảy ra |
| Mỗi quý | Rà soát quyền, thử khôi phục, thay đổi pháp luật và điều khoản LLM |
| Mỗi cổng | Quyết định đi tiếp, sửa hoặc dừng, có lý do bằng văn bản |
