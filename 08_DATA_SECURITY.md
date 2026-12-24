# 08. Dữ liệu và bảo mật

**Giai đoạn:** 3/5. **Trạng thái:** bản nháp để luật sư rà soát, **không phải ý kiến pháp lý**.

## 1. Cam kết thiết kế

1. Không thu thập khi chưa nói được dữ liệu giúp quyết định gì.
2. Không có đồng ý hợp lệ thì không xử lý bằng AI và không gửi báo cáo.
3. Không bán dữ liệu, không quảng cáo nhắm vào trẻ, không dùng dữ liệu học sinh để huấn luyện mô hình.
4. Không nhận diện khuôn mặt, cảm xúc, giọng nói; không suy đoán tâm lý.
5. Không đưa dữ liệu thật vào mã nguồn, bản trình diễn hoặc công cụ AI cá nhân.

## 2. Khung pháp lý cần đối chiếu

| Văn bản | Điểm liên quan |
|---|---|
| Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, hiệu lực 01/01/2026 [1][2] | Người đại diện theo pháp luật thực hiện quyền thay trẻ. Công bố thông tin đời sống riêng tư của trẻ từ đủ 7 tuổi cần đồng ý của cả trẻ và người đại diện. Hồ sơ đánh giá tác động và chuyển dữ liệu ra nước ngoài nộp trong 60 ngày. |
| Nghị định 356/2025/NĐ-CP [3] | Đồng ý phải rõ ràng, kiểm chứng được, không đánh dấu sẵn. Có thời hạn trả lời yêu cầu của chủ thể dữ liệu. |
| Luật Trí tuệ nhân tạo 134/2025/QH15 [4] | AI trong giáo dục phải hợp lứa tuổi và ngừa rủi ro khi đánh giá, phân loại. Có nghĩa vụ minh bạch và phân loại rủi ro. |
| Nghị định 142/2026/NĐ-CP, Quyết định 33/2026/QĐ-TTg [5][6] | Danh mục rủi ro cao và các trường hợp loại trừ. |
| Pháp luật về trẻ em, an ninh mạng, an toàn thông tin | **Chưa nghiên cứu riêng**; luật sư cần bổ sung. |
| Quy định của Sở và nhà trường | Áp dụng theo từng khách hàng. |

Mức phạt trong luật gồm trần 3 tỷ đồng cho nhiều vi phạm, và 5% doanh thu năm trước đối với vi phạm về chuyển dữ liệu xuyên biên giới [1].

## 3. Phân loại dữ liệu

| Mức | Ví dụ | Kiểm soát |
|---|---|---|
| **R3, hạn chế** | Tên, liên hệ, quan sát, báo cáo, đồng ý | Mã hóa, phân quyền theo lớp, nhật ký |
| **R2, nội bộ** | Hợp đồng, hóa đơn, tài khoản giáo viên | Chỉ người có nhiệm vụ |
| **R1, tổng hợp** | Số lớp, tỷ lệ dùng, không nhận ra cá nhân | Nhóm dưới 10 em không hiển thị |
| **R0, công khai** | Trang giới thiệu, học liệu công khai | Duyệt trước khi đăng |

### Dữ liệu được phép thu thập

| Nhóm | Bắt buộc | Tùy chọn | Không thu |
|---|---|---|---|
| Học sinh | Tên hiển thị, năm sinh, lớp | Ghi chú tiếp cận do phụ huynh cung cấp, chỉ khi cần cho lớp học | CCCD, địa chỉ, bệnh án, tôn giáo, hoàn cảnh gia đình, sinh trắc học |
| Giáo viên | Tên, email, đơn vị | Số điện thoại | Mật khẩu hệ thống của trường |
| Phụ huynh | Tên, một liên hệ, quan hệ với trẻ | Kênh nhận tin | Thu nhập, nghề nghiệp |

Ghi chú tiếp cận có thể là dữ liệu sức khỏe, vốn nhạy cảm. MVP không có trường này; trao đổi trực tiếp với giáo viên.

## 4. Vai trò của các bên

| Tình huống | Bên quyết định mục đích | Bên xử lý |
|---|---|---|
| Lớp GOLDEN FUTURE KIDS | GOLDEN | Hạ tầng, LLM |
| Trung tâm dùng ClassMate | Trung tâm | GOLDEN, sau đó hạ tầng và LLM |
| Trang giới thiệu, bán hàng | GOLDEN | Dịch vụ email, Zalo |

Mỗi trung tâm ký thỏa thuận xử lý dữ liệu: mục đích, loại dữ liệu, bên xử lý phụ, thời hạn, xóa, báo sự cố.

**Lưu ý:** vai trò "kinh doanh dịch vụ xử lý dữ liệu" có thể làm GOLDEN không được hưởng miễn trừ cho doanh nghiệp nhỏ [1][3]. Kế hoạch này **giả định không được miễn trừ**.

## 5. Đồng ý của phụ huynh

Ba lựa chọn tách riêng, không đánh dấu sẵn:

| Mục đích | Nếu từ chối |
|---|---|
| Quản lý lớp và liên lạc | Không thể đăng ký khóa học |
| Lưu quan sát và nhận báo cáo qua ClassMate | Con vẫn học; giáo viên trao đổi trực tiếp |
| Dùng AI hỗ trợ soạn báo cáo | Con vẫn học; giáo viên tự viết |

Ảnh và sản phẩm của trẻ dùng cho truyền thông cần **đồng ý riêng cho từng lần**, gồm ý kiến của trẻ từ đủ 7 tuổi. Không đăng họ tên đầy đủ cùng trường và lớp.

**Nội dung dễ hiểu đề xuất:** "Giáo viên ghi lại việc học của con. Nếu anh chị đồng ý, AI sẽ giúp viết bản nháp báo cáo. Tên con không được gửi cho AI. Giáo viên luôn đọc và sửa trước khi gửi. Anh chị có thể rút lại đồng ý bất kỳ lúc nào."

Lưu phiên bản văn bản, thời điểm, người đồng ý, quan hệ với trẻ và cách xác minh. Rút đồng ý phải dễ như khi đồng ý, và hệ thống dừng tác vụ mới ngay.

## 6. Dữ liệu gửi tới LLM

```mermaid
flowchart LR
  O[Quan sát] --> C{Có đồng ý AI?}
  C -- Không --> X[Dừng]
  C -- Có --> D[Thay tên bằng mã]
  D --> S[Quét số, email, tên trong lớp]
  S --> H{Còn nghi ngờ?}
  H -- Có --> G[Giáo viên sửa]
  G --> S
  H -- Không --> L[LLM]
```

| Được gửi | Không được gửi |
|---|---|
| Mã ngẫu nhiên cho từng lần gọi, khối, kỳ, quan sát đã lọc, mục tiêu | Tên, ngày sinh, trường, lớp cụ thể, liên hệ, ảnh, ghi chú sức khỏe hoặc gia đình |

**Giả danh không phải ẩn danh.** Một sự kiện hiếm vẫn có thể giúp nhận ra trẻ, nên vẫn áp dụng đồng ý, hợp đồng và hồ sơ chuyển dữ liệu.

**Điều kiện duyệt nhà cung cấp:** cho phép tình huống sử dụng này; không huấn luyện bằng dữ liệu; chế độ không lưu dữ liệu nếu xử lý dữ liệu trẻ dưới 13 tuổi; biết nơi xử lý; có thỏa thuận xử lý dữ liệu; có thể ngừng dùng.

## 7. Kiểm soát kỹ thuật

| Kiểm soát | Yêu cầu |
|---|---|
| Truyền | TLS cho mọi kết nối ra ngoài |
| Lưu | Mã hóa ổ đĩa và bản sao; tên và liên hệ mã hóa thêm ở ứng dụng |
| Khóa | Trong dịch vụ quản lý bí mật; đổi khóa mỗi năm và khi nghi lộ |
| Truy cập | Quyền tối thiểu, hai lớp cho quản lý, rà soát mỗi quý, thu hồi trong ngày khi nghỉ việc |
| Cách ly | Row-Level Security và kiểm thử chéo tổ chức |
| Thiết bị | Mật khẩu, mã hóa ổ đĩa, tự khóa; không lưu tệp Excel học sinh trên máy dùng chung |
| Máy học của trẻ | Tài khoản không phải quản trị, lọc web, xóa dữ liệu sau buổi học |

**Nhật ký:** ghi đăng nhập, xem và xuất hồ sơ, thay đổi quyền, đồng ý, gọi AI, duyệt, gửi, thu hồi, xóa. Nhật ký chỉ thêm, giữ 24 tháng và không chứa nội dung quan sát.

## 8. Lưu giữ và xóa

Các thời hạn dưới đây là đề xuất, cần luật sư xác nhận.

| Dữ liệu | Thời hạn |
|---|---|
| Quan sát, nháp | 12 tháng sau khi kết thúc khóa |
| Báo cáo đã duyệt | 24 tháng, hoặc theo hợp đồng trung tâm |
| Đầu vào, đầu ra thô của AI | Không lưu; khi gỡ lỗi tối đa 7 ngày, có phê duyệt |
| Khách hàng quan tâm nhưng không đăng ký | 6 tháng |
| Chứng từ kế toán | Theo pháp luật kế toán |
| Bằng chứng đồng ý | Thời gian xử lý dữ liệu và thời hạn cần để chứng minh |
| Hồ sơ vi phạm dữ liệu | Tối thiểu 5 năm sau khi khắc phục, theo tóm tắt của EY [3] |

**Thời hạn xử lý yêu cầu**, theo tóm tắt Nghị định 356 [3]: phản hồi trong 2 ngày làm việc; hoàn thành trong 10 ngày với xem, sửa hoặc cung cấp, 15 ngày với rút đồng ý, và 20 ngày với xóa. Có thể gia hạn theo điều kiện luật định.

**Quy trình xóa:** xác minh người yêu cầu, tạm khóa hồ sơ, xóa ở hệ thống chính và tệp, yêu cầu bên xử lý xóa, ghi biên nhận không chứa nội dung, để bản sao hết hạn sau 30 ngày.

## 9. Ứng phó sự cố

| Mốc | Việc làm |
|---|---|
| 0–1 giờ | Người trực xác nhận, cô lập, thu hồi quyền hoặc khóa |
| 1–24 giờ | Xác định dữ liệu, số người, nguyên nhân; giữ bằng chứng; gọi luật sư |
| Trong 72 giờ | Luật sư xác định và thực hiện thông báo cho cơ quan chức năng, khách hàng, phụ huynh |
| Sau đó | Khắc phục, báo cáo bằng ngôn ngữ dễ hiểu, sửa nguyên nhân, diễn tập lại |

Danh sách liên hệ gồm người trực, chủ dự án, luật sư, nhà cung cấp hạ tầng và từng trung tâm. Diễn tập một lần trước thí điểm.

## 10. Cổng kiểm soát trước dữ liệu thật

- [ ] Luật sư xác nhận vai trò các bên, đồng ý, miễn trừ và chuyển dữ liệu ra nước ngoài.
- [ ] Luật sư xác nhận phân loại rủi ro AI và nghĩa vụ thông báo.
- [ ] Hoàn thành hồ sơ đánh giá tác động nếu phải lập.
- [ ] Ký điều khoản với LLM và hạ tầng; xác nhận chế độ không lưu dữ liệu.
- [ ] Đăng nhập, phân quyền, RLS, nhật ký, sao lưu và khôi phục đã kiểm thử.
- [ ] Bộ đánh giá AI đạt ngưỡng ở tài liệu 05.
- [ ] Văn bản đồng ý được ít nhất 5 phụ huynh đọc thử và hiểu đúng.
- [ ] Mọi người có quyền truy cập đã học quy trình.

**Thiếu bất kỳ mục nào thì khóa học vẫn có thể chạy, nhưng ClassMate chỉ dùng dữ liệu giả lập.**

## Nguồn

1. [Luật 91/2025/QH15, Thư viện Pháp luật](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx?tab=1)
2. [Luật 91/2025/QH15, bản đăng của cổng phổ biến pháp luật Thái Bình](https://pbgdpl.thaibinh.gov.vn/AppFile/data/DEBB0210EA08046F14A50A2A197AEFFE.doc)
3. [Tóm tắt Nghị định 356/2025, EY](https://www.ey.com/vi_vn/technical/tax/tax-and-law-updates/nghi-dinh-so-356-2025-nd-cp-quy-dinh-chi-tiet-mot-so-dieu-va-bien-phap-thi-hanh-luat-bao-ve-du-lieu-ca-nhan)
4. [Luật 134/2025/QH15, Thư viện Pháp luật](https://thuvienphapluat.vn/van-ban/EN/Cong-nghe-thong-tin/Law-134-2025-QH15-Artificial-Intelligence/689735/tieng-anh.aspx)
5. [Nghị định 142/2026/NĐ-CP, bản đăng lại](https://hethongphapluat.com/nghi-dinh-142-2026-nd-cp-huong-dan-luat-tri-tue-nhan-tao.html)
6. [Danh mục AI rủi ro cao, Luật sư Việt Nam](https://lsvn.vn/danh-muc-he-thong-tri-tue-nhan-tao-co-rui-ro-cao-a175291.html)
