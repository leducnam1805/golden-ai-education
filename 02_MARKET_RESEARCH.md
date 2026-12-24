# 02. Nghiên cứu thị trường và chiến lược thâm nhập

**Đề án:** GOLDEN AI EDUCATION. **Giai đoạn:** 1/5. **Ngày:** 24/12/2026. **Trạng thái:** bản nháp để chủ dự án duyệt.

## 1. Kết luận chính

1. **Không nên mở đầu bằng "AI viết nhận xét" hay "AI soạn giáo án" bán cho từng giáo viên.** Đã có công cụ viết nhận xét tiểu học giá 30.000đ/năm [18], và trợ giảng AI của NXB Giáo dục Việt Nam cùng Viettel được cung cấp miễn phí toàn quốc [17].
2. **Khoảng trống đáng kiểm chứng là vòng theo dõi tiến bộ:** ghi lại bằng chứng học tập, phát hiện em nào cần hỗ trợ, gợi ý việc làm tiếp theo, giáo viên duyệt, rồi báo cho phụ huynh. AI ClassMate nên đi theo hướng này.
3. **Đề xuất khách hàng trả tiền đầu tiên:** phụ huynh học sinh 7–11 tuổi tại lớp GOLDEN FUTURE KIDS, sau đó là các trung tâm STEM, lập trình và ngoại ngữ quy mô nhỏ. Giáo viên tiểu học công lập là nhóm đồng thiết kế, chưa phải nguồn thu chính.
4. **Chưa cho trẻ trò chuyện trực tiếp với AI trong MVP.** Điều khoản Gemini API cấm dùng cho ứng dụng hướng tới người dưới 18 tuổi [24]. Luật Trí tuệ nhân tạo và luật dữ liệu cá nhân cũng đặt thêm nghĩa vụ.
5. **Chưa đầu tư xây nền tảng lớn.** Cần khoảng bốn tháng kiểm chứng với ngưỡng đạt và ngưỡng dừng rõ ràng (mục 10).

## 2. Cách đọc tài liệu

| Nhãn | Ý nghĩa |
|---|---|
| **Dữ liệu** | Có nguồn đã đọc, kèm số tham chiếu. Số do doanh nghiệp tự công bố được ghi rõ. |
| **Nhận định** | Suy luận của nhóm tư vấn từ dữ liệu. |
| **Giả định** | Chưa có bằng chứng, phải kiểm chứng trước khi dùng để đầu tư. |

Phần lớn văn bản pháp luật được đọc qua trang đăng lại hoặc bài tóm tắt, chưa đối chiếu với Công báo. Phần pháp lý dưới đây dùng để định hướng thiết kế và không thay cho ý kiến luật sư.

## 3. Quy mô và xu hướng

### 3.1. Quy mô người dùng

| Chỉ số | Giá trị | Nguồn và lưu ý |
|---|---|---|
| Học sinh tiểu học, 2025-2026 | 8,64 triệu, giảm 1,0% | Dữ liệu, ước tính đến 30/6/2026 [1] |
| Giáo viên tiểu học, 2025-2026 | 392,2 nghìn, giảm 0,6% | Dữ liệu [1] |
| Trường tiểu học, 2025-2026 | 11.678 | Dữ liệu [1]. Mạng lưới trường đang được sắp xếp lại trong năm 2026 [3] |
| Giáo viên tiểu học còn thiếu | 30.949 | Dữ liệu, so với định mức [2] |
| Chi giáo dục bình quân một người đi học | Hơn 9,5 triệu đồng/năm (2024), tăng 36,3% so với 2022 | Dữ liệu, mọi cấp học [5] |
| Phần chi cho học thêm | 21,4%, tương đương khoảng 2 triệu đồng/năm | Dữ liệu [5], phép nhân của nhóm |

Số của năm học 2024-2025 theo một nguồn khác là 8,88 triệu học sinh và 408.875 giáo viên [4]. Hai bộ số không khớp hoàn toàn với tỷ lệ giảm nêu trên, có thể do khác cách thống kê. Chỉ nên dùng chúng ở mức độ lớn.

**Nhận định:** số học sinh tiểu học đang giảm nhẹ. Tăng trưởng phải đến từ mức chi và thị phần, không đến từ dân số.

### 3.2. Quy mô EdTech

Theo Sách trắng Công nghệ Giáo dục Việt Nam 2025 của EdTech Agency, được VnEconomy dẫn lại [6]:

- Doanh thu ngành khoảng 360 triệu USD năm 2024.
- Khoảng 750 doanh nghiệp; khoảng 60% sản phẩm đã tích hợp AI.
- Tăng trưởng dự báo 11–13%/năm cho 2025–2026.

Bài báo cũng nêu "quy mô thị trường" khoảng 5 tỷ USD. Con số này gấp gần 14 lần doanh thu ngành và không kèm định nghĩa, nên **không dùng để tính cơ hội của GOLDEN**.

### 3.3. Cơ hội tính từ dưới lên

Đây là phép tính minh họa, không phải dự báo doanh thu.

| Kịch bản | Phép tính | Doanh thu/năm |
|---|---|---|
| Toàn bộ giáo viên tiểu học mua ở giá 30.000đ/năm | 392.200 × 30.000đ | 11,8 tỷ đồng |
| 1% giáo viên tiểu học mua ở giá 990.000đ/năm | 3.922 × 990.000đ | 3,9 tỷ đồng |
| 30 trung tâm trả 399.000đ/tháng | 30 × 399.000đ × 12 | 144 triệu đồng |
| Một chu kỳ GOLDEN FUTURE KIDS với hai máy | 24 em × 1,2 triệu đồng | 28,8 triệu đồng |

Dòng cuối giả định mỗi máy hai em, sáu ca mỗi tuần, mỗi em học một buổi mỗi tuần trong tám tuần và lớp kín chỗ.

**Nhận định:** nếu công cụ nhận xét bị kéo về mức giá thấp nhất, cả thị trường cũng quá nhỏ. GOLDEN FUTURE KIDS với hai máy là nơi kiểm chứng và tạo dòng tiền nhỏ, chưa phải động cơ tăng trưởng.

### 3.4. Bốn thay đổi quan trọng trong năm 2026

| Thay đổi | Tác động với GOLDEN |
|---|---|
| Khung giáo dục AI theo Quyết định 2422/QĐ-BGDĐT: 12 tiết bắt buộc mỗi lớp mỗi năm, không phụ thuộc nền tảng cụ thể [7] | Nhận thức của phụ huynh tăng. Khóa "làm quen AI" cơ bản mất lợi thế vì trường đã dạy. |
| Công văn 5588: trường phải rà soát công cụ và không được buộc phụ huynh mua tài khoản hay dịch vụ cho hoạt động bắt buộc [8] | Không thể dựa vào việc trường công thu tiền phụ huynh. |
| Thông tư 89/2026 áp dụng từ 01/12/2026: giáo viên ký số trên Học bạ số [10] | Sản phẩm phải bổ trợ hệ thống chính thức, không tạo học bạ song song. |
| Công văn 5922: không được tự đặt thêm hồ sơ, sổ sách không có căn cứ pháp lý [11] | ClassMate không được trở thành một cuốn sổ mới. Nó phải tiết kiệm thời gian ngay từ tuần đầu. |

Tại Hà Nội, mọi công cụ AI phải qua tám tiêu chí của Sở. Thành phố cũng cấm đưa dữ liệu cá nhân lên nền tảng chưa rà soát [9].

## 4. Nhu cầu theo nhóm người dùng

### 4.1. Giáo viên

**Dữ liệu**
- Khảo sát 34.571 giáo viên phổ thông tháng 6/2025, trong đó 36,08% dạy tiểu học: 76,09% đã dùng AI. Mục đích gồm thiết kế hoạt động (61,93%), soạn giáo án (46,13%), ra đề (38,73%) và viết nhận xét học sinh (23,43%) [12].
- Gần 61% tự học cách đưa AI vào bài dạy [12].
- TALIS 2024 khảo sát giáo viên THCS: 64,45% dùng AI trong 12 tháng, so với khoảng 36% ở OECD. Gần 44% có nhu cầu cao về bồi dưỡng AI [13].

**Nhận định:** giáo viên đã biết dùng AI để tạo nội dung. Bài toán còn lại là biến quan sát hằng ngày thành hành động cho từng em.

**Giả định:** giáo viên chủ nhiệm tiểu học mất nhiều giờ mỗi tháng để tổng hợp tiến bộ và trao đổi với phụ huynh. Nhóm không tìm được số liệu tin cậy về số giờ này, nên phải đo trực tiếp.

### 4.2. Học sinh

**Dữ liệu:** trong PISA với gần 7.500 học sinh từ 194 trường THCS, 94% dùng chatbot AI để hỗ trợ học tập và 88% dùng AI soạn văn bản cho bài tập [14].

**Nhận định:** thêm một chatbot giải bài không tạo khác biệt. Tài liệu tổng quan của Brookings cũng nhấn mạnh vai trò theo dõi của giáo viên và thiết kế sư phạm [15].

**Khoảng trống:** chưa có số liệu tương đương cho học sinh tiểu học Việt Nam.

### 4.3. Phụ huynh

**Dữ liệu:** báo chí ghi nhận nỗi lo con lệ thuộc AI, nhưng bài đã đọc chỉ nêu trường hợp cá nhân, không có tỷ lệ khảo sát [14].

**Dữ liệu:** tháng 12/2026, hệ thống Anh ngữ AMES được đưa tin đã đóng hoặc sắp đóng 17 cơ sở. Nhiều phụ huynh đã trả trước cho các khóa dài hạn [16].

**Nhận định:** niềm tin là yếu tố mua hàng quan trọng lúc này. Khóa ngắn, thu tiền từng chặng và chính sách hoàn phí bằng văn bản là lợi thế mà một đơn vị nhỏ có thể làm ngay.

**Giả định:** phụ huynh sẵn sàng trả nhiều hơn khi nhận được bằng chứng tiến bộ cụ thể.

### 4.4. Nhà trường và trung tâm

| | Trường công lập | Trung tâm nhỏ |
|---|---|---|
| Người quyết định | Hiệu trưởng, Sở và địa phương | Chủ trung tâm |
| Rào cản | Rà soát công cụ, dữ liệu, ngân sách | Thói quen dùng Excel và Zalo, ngân sách nhỏ |
| Động lực mua | Tuân thủ, giảm việc trùng lặp | Giữ học viên, tạo niềm tin với phụ huynh |
| Tốc độ bán | Chậm (nhận định) | Nhanh hơn (giả định) |

## 5. Vấn đề chưa được giải quyết tốt

| Vấn đề | Hiện trạng | Mức độ chắc chắn |
|---|---|---|
| Nhận xét không gắn với bằng chứng | Các công cụ đã xem chủ yếu chọn hoặc sinh câu theo mức đánh giá | Nhận định từ mô tả sản phẩm |
| Có dữ liệu nhưng không có bước tiếp theo | Sổ và phần mềm lưu kết quả, ít gợi ý can thiệp cho từng em | Giả định |
| Phụ huynh không biết giúp con thế nào | Báo cáo nói con "đạt" nhưng thiếu hoạt động cụ thể ở nhà | Giả định |
| Trung tâm nhỏ khó chứng minh tiến bộ | Easyklass mô tả rõ học phí và điểm danh, nhưng không mô tả báo cáo tiến độ học tập [22] | Dữ liệu từ một sản phẩm, cần khảo sát thêm |
| Nhập liệu trùng lặp | Tiện ích trình duyệt điền nhận xét vào vnEdu hoặc cơ sở dữ liệu ngành đã xuất hiện [18][19] | Nhận định |

## 6. Đối thủ và giá

### 6.1. Công cụ cho giáo viên

| Sản phẩm | Điểm mạnh | Giá công bố | Ý nghĩa |
|---|---|---|---|
| AI Buddy (NXBGDVN và Viettel) [17] | Học liệu chính thống, soạn bài, tạo câu hỏi, có phân tích dữ liệu học tập | Miễn phí cho giáo viên | Đối thủ nguy hiểm nhất |
| TT27 [18] | Chuyên nhận xét tiểu học, điền thẳng vào cơ sở dữ liệu ngành | 30.000đ/năm | Neo giá rất thấp |
| Sổ nhận xét AI [19] | Làm việc trong vnEdu; 848 người dùng | Không nêu | Xử lý trên trình duyệt |
| AppSoanDe [20] | 55 công cụ, có nhận xét theo Thông tư 27 | 99.000đ/tháng, 990.000đ/năm | Rộng, giá phổ thông |
| Giáo Viên Tốt [21] | Giáo án, phiếu, slide, đề | 99.000đ/tháng, 790.000đ/năm | Cạnh tranh soạn bài |
| VieQuizz [23] | Quiz, chấm bài, phân tích hiểu nhầm cả lớp | 49.000–149.000đ/tháng; 399.000đ/tháng cho 5 giáo viên | Thư viện lý thuyết chỉ có lớp 6–12 |

vnEdu (VNPT) và SMAS (Viettel) là hệ thống quản lý trường học, có lợi thế về dữ liệu và quan hệ với nhà trường. Nhóm chưa xác minh được tính năng AI và giá của hai hệ thống này.

### 6.2. Học sinh và phụ huynh

| Sản phẩm | Giá công bố |
|---|---|
| Monkey Math [25] | 499.000đ/năm |
| Monkey Junior, Monkey Stories [25] | 799.000đ/năm mỗi sản phẩm |
| VioEdu (FPT) [26] | 24,99–119,99 USD mỗi gói trên App Store Hoa Kỳ; giá tại Việt Nam có thể khác |

**Nhận định:** nhóm này cần kho nội dung lớn và ngân sách quảng cáo. GOLDEN không nên đối đầu trực tiếp trong năm 2027.

### 6.3. Đào tạo công nghệ và quản lý trung tâm

| Đơn vị | Giá công bố | Ghi chú |
|---|---|---|
| MindX, khóa AI ngắn hạn [27] | 1–2 triệu đồng cho 4–6 buổi | Khoảng 170.000–500.000đ/buổi |
| MindX, khóa AI tại trung tâm [27] | 3–6,5 triệu đồng/khóa | Trang không nêu ngày cập nhật |
| Teky, công nghệ mầm non [28] | 16 triệu đồng/48 buổi | Nguồn thứ cấp; khoảng 333.000đ/buổi |
| Easy Edu [29] | Khoảng 2.000đ/người dùng/ngày | Tự công bố hơn 1.400 trường và trung tâm |
| Easyklass [22] | Miễn phí đến 100 học sinh; gia hạn gói cơ bản 4 triệu đồng/năm | AI dùng để hỏi dữ liệu trung tâm |

**Đối thủ gián tiếp:** ChatGPT và Gemini, bảng tính, mẫu nhận xét miễn phí, nhóm Zalo và gia sư.

## 7. Ràng buộc pháp lý và nền tảng ảnh hưởng đến lựa chọn thị trường

| Quy định | Nội dung | Quyết định thiết kế |
|---|---|---|
| Quyết định 33/2026/QĐ-TTg [30] | Danh mục AI rủi ro cao trong giáo dục gồm: nội dung tự học từ nguồn dữ liệu không kiểm soát; tự động kiểm tra, đánh giá, xếp hạng người học; giám sát, phân tích hành vi người học | Không chấm mức, xếp hạng hoặc suy đoán tâm lý tự động |
| Nghị định 142/2026, Điều 8 khoản 2 [31] | Có thể loại trừ khi con người giám sát thực chất, hoặc kết quả chỉ để tham khảo và không phải căn cứ duy nhất | Giáo viên xem bằng chứng, sửa và duyệt từng kết luận; hệ thống lưu lại quyết định |
| Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 [32][33] | Hiệu lực 01/01/2026. Người đại diện theo pháp luật thực hiện quyền dữ liệu thay trẻ; có nghĩa vụ riêng khi chuyển dữ liệu ra nước ngoài | Có đồng ý của phụ huynh; bỏ tên, trường và ngày sinh trước khi gọi LLM |
| Điều khoản Gemini API [24] | Không dùng trong ứng dụng hướng tới hoặc có khả năng được người dưới 18 tuổi truy cập | Không dùng Gemini API cho AI Tutor. Chỉ xem xét cho công cụ tách biệt, dành riêng cho giáo viên |
| Hướng dẫn OpenAI API [34] | Không xử lý dữ liệu cá nhân của trẻ dưới 13 tuổi nếu chưa bật chế độ không lưu dữ liệu (zero data retention) | Phải được cấp chế độ này trước, hoặc không gửi dữ liệu cá nhân |
| Thông tư 29/2024, sửa bởi Thông tư 19/2026 [35][36] | Không dạy thêm cho học sinh tiểu học, trừ nghệ thuật, thể thao, kỹ năng sống. STEM, năng lực số, AI nằm ngoài phạm vi nếu không thuộc nội dung môn học | GOLDEN FUTURE KIDS dạy dự án công nghệ, không dạy trước Toán hoặc Tiếng Việt |
| Nghị định 125/2024 [37] | Trung tâm ngoại ngữ, tin học cần quyết định cho phép thành lập của Sở | Xác nhận loại hình và giấy phép trước khi tuyển sinh công khai |

**Điểm cần luật sư xác nhận**

1. ClassMate có thuộc trường hợp loại trừ khỏi nhóm rủi ro cao hay không, và có phải thông báo phân loại với Bộ Khoa học và Công nghệ hay không.
2. Miễn trừ năm năm cho doanh nghiệp nhỏ và khởi nghiệp có áp dụng khi xử lý dữ liệu trẻ em và chuyển dữ liệu ra nước ngoài hay không. Các bản tóm tắt đã đọc mô tả phạm vi miễn trừ khác nhau.
3. Thời hạn tuân thủ đối với hệ thống mới. Một nguồn cho biết hệ thống vận hành trong sáu tháng kể từ 15/8/2026 phải tuân thủ trước 01/3/2027 [38].

## 8. SWOT

| Điểm mạnh | Điểm yếu |
|---|---|
| Có cả lớp học thật và năng lực phần mềm, nên thử nghiệm nhanh | Hai máy tính giới hạn khoảng bốn em mỗi ca |
| Đã có bản mẫu AI ClassMate chạy được (Next.js, FastAPI, PostgreSQL) và quy trình thật của một lớp 2 | Bản mẫu sinh nhận xét bằng mẫu câu, chưa gọi LLM, chưa có đăng nhập và phân quyền |
| Quy mô nhỏ, dễ điều chỉnh theo phản hồi | Thương hiệu và quan hệ với nhà trường chưa được chứng minh |

| Cơ hội | Thách thức |
|---|---|
| Giáo dục AI bắt buộc làm tăng quan tâm của phụ huynh | AI Buddy miễn phí và có kênh phân phối lớn |
| Trung tâm nhỏ cần giữ niềm tin của phụ huynh | Giá công cụ nhận xét đã xuống rất thấp |
| Nhu cầu bồi dưỡng AI của giáo viên cao | Nghĩa vụ mới về AI và dữ liệu trẻ em |
| Khoảng trống về bằng chứng tiến bộ | vnEdu, SMAS hoặc AI Buddy có thể thêm tính năng tương tự |

## 9. Lựa chọn thị trường ngách và chiến lược thâm nhập

### 9.1. So sánh sáu hướng vào

Đánh giá dưới đây là **nhận định**.

| Hướng vào | Khả năng trả tiền | Tốc độ kiểm chứng | Cạnh tranh | Rủi ro pháp lý | Kết luận |
|---|---|---|---|---|---|
| Lớp công nghệ 7–11 tuổi, GOLDEN FUTURE KIDS | Khá | Nhanh | Trung bình tại địa phương | Trung bình, cần giấy phép | **Làm đầu tiên** |
| Theo dõi tiến bộ cho trung tâm nhỏ | Trung bình, cần thử | Khá nhanh | Trung bình | Trung bình | **Làm song song, thương mại hóa ở Q2** |
| ClassMate cho giáo viên công lập | Thấp | Nhanh nếu có quen biết | Rất cao | Trung bình đến cao | Đồng thiết kế, chưa đặt mục tiêu doanh thu |
| Soạn giáo án và đề kiểm tra | Thấp đến trung bình | Nhanh | Rất cao | Thấp | Không làm sản phẩm riêng |
| Gia sư AI cho trẻ tiểu học | Trung bình | Chậm | Rất cao | Cao | Hoãn |
| Nền tảng quản trị cho trường công | Khá | Chậm | Rất cao | Cao | Hoãn |

### 9.2. Phát biểu định vị

> Dành cho giáo viên và trung tâm nhỏ dạy trẻ 6–11 tuổi, GOLDEN giúp biến quan sát trên lớp thành kế hoạch hỗ trợ từng em và báo cáo rõ ràng cho phụ huynh. Mỗi nhận định đều có bằng chứng và được giáo viên duyệt.

### 9.3. Lợi thế khác biệt đề xuất

1. **Bằng chứng trước, lời văn sau.** Mỗi nhận xét dẫn về bài làm hoặc quan sát có ngày tháng.
2. **Khép kín đến hành động.** Đầu ra gồm việc giáo viên làm tuần tới và một hoạt động 10 phút ở nhà.
3. **Giáo viên giữ quyền quyết định.** AI không xếp loại và không gửi trực tiếp cho phụ huynh.
4. **Ít dữ liệu nhất có thể.** Tên học sinh được thay bằng mã trước khi gọi LLM.
5. **Lớp học thật làm phòng thí nghiệm.** GOLDEN FUTURE KIDS kiểm chứng trước khi bán cho nơi khác.

Các điểm 1, 2 và 4 có thể bị sao chép. Lợi thế bền hơn chỉ hình thành khi có dữ liệu về can thiệp nào hiệu quả, thu thập hợp pháp và có đồng ý.

### 9.4. Trình tự thâm nhập

| Bước | Khách hàng | Đề nghị bán | Điều kiện đi tiếp |
|---|---|---|---|
| 1. Kiểm chứng | 24 em và phụ huynh tại một địa bàn | Khóa dự án 8 buổi, 1,2 triệu đồng (giá giả định) | Đạt ngưỡng ở mục 10 |
| 2. Bán lặp lại | 5–10 trung tâm nhỏ | ClassMate, thử ba mức 199.000, 399.000 và 699.000đ/tháng | Ít nhất 5 trung tâm trả tiền ba tháng liên tiếp |
| 3. Mở rộng | 30 trung tâm và cộng đồng giáo viên | Gói trung tâm; bản giáo viên miễn phí có giới hạn | Tỷ lệ rời bỏ và chi phí có được khách hàng chấp nhận được |
| 4. Nhà trường | Trường tư, sau đó trường công | Gói trường kèm hồ sơ pháp lý và an toàn dữ liệu | Có bằng chứng hiệu quả và hồ sơ rà soát |

### 9.5. AI ClassMate: phạm vi MVP đề xuất

**Có:** ghi quan sát nhanh, gắn mục tiêu học tập, dòng thời gian tiến bộ, danh sách em cần chú ý kèm lý do, bản nháp nhận xét và báo cáo, bước duyệt của giáo viên.

**Chưa có:** chat với trẻ, tự động xếp loại, nhận diện cảm xúc hoặc khuôn mặt, bảng xếp hạng học sinh, quản lý học phí, ứng dụng phụ huynh riêng.

**Hiện trạng bản mẫu:** đã có bảng thi đua, tám quy tắc rà soát dữ liệu, bản nháp nhận xét và nhật ký thay đổi. Bản mẫu đang theo dõi điểm cộng, trừ về nề nếp. Trước khi thương mại hóa cần chuyển trọng tâm sang bằng chứng học tập, vì phân tích hành vi người học nằm trong danh mục AI rủi ro cao.

**Phần cần AI:** tóm tắt quan sát rời rạc, viết nháp theo giọng phù hợp, gợi ý hoạt động từ kho đã duyệt. **Phần chỉ cần quy tắc:** nhắc em lâu chưa có quan sát, dòng thời gian và thống kê.

**Tên gọi:** khi tìm kiếm, nhóm thấy "ClassMate" đã được dùng cho nhiều sản phẩm giáo dục, gồm một ứng dụng trên Google Workspace Marketplace và ClassMate của WorldBook. Nên coi đây là tên dự án và tra cứu nhãn hiệu trước khi chọn tên bán hàng.

## 10. Kế hoạch kiểm chứng

Các ngưỡng dưới đây do nhóm đề xuất, không phải chuẩn ngành.

| Thời gian | Công việc | Ngưỡng đạt | Ngưỡng dừng hoặc đổi hướng |
|---|---|---|---|
| 28/12/2026–16/01/2027 | Phỏng vấn 12 giáo viên tiểu học, 15 phụ huynh, 8 chủ trung tâm | Ít nhất 5/8 chủ trung tâm coi báo cáo tiến bộ là một trong ba vấn đề lớn nhất | Dưới 3/8 |
| 18/01–30/01/2027 | Bản mẫu với dữ liệu giả; mời đặt cọc | Ít nhất 3 trung tâm đồng ý chạy thử có trả phí | Không trung tâm nào |
| Sau Tết, 22/02–18/04/2027 | Khóa 8 tuần với tối đa 24 em; đo cách làm hiện tại trong 3 tuần đầu, sau đó 5 giáo viên dùng ClassMate từ 15/3 | 70% giáo viên dùng hằng tuần; giảm ít nhất 30% thời gian làm báo cáo so với đo ban đầu | Dưới 40% dùng hằng tuần |
| 19/04–30/04/2027 | Đánh giá và quyết định đầu tư tiếp | Ít nhất 50% phụ huynh đăng ký khóa kế tiếp | Dưới 30% |

Dùng mẫu nhỏ này để tìm tín hiệu, không để kết luận cho cả thị trường. Trước khi dùng dữ liệu học sinh thật cần có đồng ý của phụ huynh và ý kiến pháp lý ở mục 7.

**Câu hỏi phỏng vấn cốt lõi**

- Giáo viên: "Lần gần nhất thầy cô phát hiện một em tụt lại là khi nào? Thầy cô biết bằng cách nào và đã làm gì?"
- Phụ huynh: "Báo cáo gần nhất từ lớp học của con có khiến anh chị làm điều gì khác đi không?"
- Chủ trung tâm: "Trong ba tháng qua, vì sao học viên nghỉ? Anh chị đã chi bao nhiêu để giữ họ?"

## 11. Tổng kết Giai đoạn 1

### Quyết định

| Nội dung | Trạng thái |
|---|---|
| Không triển khai năm trụ cột cùng lúc | Đã có trong yêu cầu của chủ dự án |
| Giáo viên duyệt mọi kết luận giáo dục | Đã có trong yêu cầu của chủ dự án |
| Khách hàng trả tiền đầu tiên | **Chờ chủ dự án chọn** |
| Hoãn AI Tutor cho trẻ và nền tảng trường công trong MVP | Đề xuất |

### Giả định quan trọng nhất, xếp theo rủi ro

1. Trung tâm nhỏ chịu trả tiền cho báo cáo tiến bộ, ngoài phần mềm quản lý đang dùng.
2. Giáo viên chịu ghi quan sát đều đặn. Nếu không, AI không có dữ liệu để phân tích.
3. ClassMate có thể nằm ngoài nhóm AI rủi ro cao nhờ cơ chế giáo viên duyệt.
4. Phụ huynh tại địa bàn chấp nhận khoảng 150.000đ/buổi.
5. AI Buddy và vnEdu chưa giải quyết tốt vòng theo dõi tiến bộ ở tiểu học.

### Còn thiếu

- Từ chủ dự án: tình trạng giấy phép và học viên của GOLDEN FUTURE KIDS; ngân sách và số người tham gia. Địa bàn khởi đầu cũng cần xác nhận.
- Từ thị trường: số trung tâm nhỏ theo địa bàn, thời gian giáo viên dành cho báo cáo, giá và tính năng AI của vnEdu và SMAS, trải nghiệm thực tế AI Buddy.

### Bước tiếp theo

Giai đoạn 2 thiết kế mô hình kinh doanh và bản đồ sản phẩm theo khách hàng đầu tiên được chọn. Kết quả là `03_BUSINESS_ARCHITECTURE.md` và `04_PRODUCT_ARCHITECTURE.md`. Phỏng vấn có thể bắt đầu song song từ 28/12/2026.

## 12. Nguồn

1. [Thống kê giáo dục năm học 2025-2026, Thư viện Pháp luật](https://thuvienphapluat.vn/chinh-sach-phap-luat-moi/vn/ho-tro-phap-luat/thong-tin-huu-ich/116698/thong-ke-tinh-hinh-giao-duc-va-dao-tao-nam-hoc-2025-2026)
2. [Số giáo viên cả nước, Giáo dục Việt Nam, 04/9/2026](https://giaoduc.net.vn/ca-nuoc-co-bao-nhieu-giao-vien-mam-non-pho-thong-post262522.gd)
3. [Sắp xếp cơ sở giáo dục, Giáo dục Việt Nam](https://giaoduc.net.vn/bo-giao-duc-va-dao-tao-ca-nuoc-du-kien-giam-505-so-co-so-giao-duc-sau-sap-xep-post262421.gd)
4. [Quy mô giáo dục phổ thông 2024-2025, Giáo dục Việt Nam](https://giaoduc.net.vn/quy-mo-giao-vien-hoc-sinh-truong-lop-cua-giao-duc-pho-thong-post253231.gd)
5. [Khảo sát mức sống dân cư 2024, Cục Thống kê](https://www.nso.gov.vn/tin-tuc-thong-ke/2025/05/thong-cao-bao-chi-ket-qua-khao-sat-muc-song-dan-cu-nam-2024/)
6. [Thị trường EdTech Việt Nam, VnEconomy, 17/8/2025](https://vneconomy.vn/techconnect/viet-nam-nam-trong-top-10-thi-truong-edtech-the-gioi-top-3-thi-truong-dong-nam-a.htm)
7. [Khung giáo dục AI, Quyết định 2422, Giáo dục Việt Nam](https://giaoduc.net.vn/bo-gd-dt-ban-hanh-khung-noi-dung-giao-duc-tri-tue-nhan-tao-cho-hoc-sinh-pho-thong-post262262.gd)
8. [Công văn 5588/BGDĐT-GDPT, bản đăng lại](https://hethongphapluat.com/cong-van-5588-bgddt-gdpt-nam-2026-huong-dan-thuc-hien-noi-dung-giao-duc-tri-tue-nhan-tao-cho-hoc-sinh-pho-thong-tu-nam-hoc-2026-2027-do-bo-giao-duc-va-dao-tao-ban-hanh.html)
9. [Hà Nội triển khai giáo dục AI, CafeF, 11/9/2026](https://cafef.vn/ha-noi-dua-giao-duc-ai-den-100-hoc-sinh-tu-lop-1-den-lop-12-188260911142002279.chn)
10. [Điểm mới của Thông tư 89/2026, LuatVietnam](https://luatvietnam.vn/linh-vuc-khac/diem-moi-tai-thong-tu-89-2026-tt-bgddt-ve-danh-gia-hoc-sinh-cac-cap-tu-01-12-2026-883-114371-article.html)
11. [Công văn 5922, LuatVietnam](https://luatvietnam.vn/tin-van-ban-moi/khong-duoc-yeu-cau-giao-vien-lam-them-ho-so-so-sach-khong-co-can-cu-phap-ly-186-112102-article.html)
12. [Thực trạng sử dụng AI của giáo viên phổ thông, Tạp chí Giáo dục, 2025](https://tcgd.tapchigiaoduc.edu.vn/index.php/tapchi/article/download/4379/1273/2584)
13. [Kết quả TALIS 2024, Tiền Phong, 08/12/2026](https://tienphong.vn/hon-64-giao-vien-su-dung-tri-tue-nhan-tao-ho-tro-day-hoc-post1901266.tpo)
14. [Học sinh dùng AI và lo ngại của phụ huynh, Tiền Phong](https://tienphong.vn/con-om-may-tinh-ca-toi-phu-huynh-lo-qua-le-thuoc-ai-post1890191.tpo)
15. [Nghiên cứu về AI tạo sinh trong gia sư, Brookings](https://brookings.edu/articles/what-the-research-shows-about-generative-ai-in-tutoring)
16. [Toàn cảnh vụ AMES, CafeF, 12/2026](https://cafef.vn/toan-canh-vu-he-thong-anh-ngu-ames-dong-cua-hang-loat-co-so-phu-huynh-lo-mat-trang-hoc-phi-188261210063550033.chn)
17. [AI Buddy miễn phí cho giáo viên, Nhân Dân, 07/4/2026](https://nhandan.vn/ocop/ai-buddy-tro-giang-so-mien-phi-tiep-suc-giup-giao-vien-doi-moi-post953846.html)
18. [TT27](https://tt27.io.vn/)
19. [Sổ nhận xét AI, Chrome Web Store](https://chromewebstore.google.com/detail/s%E1%BB%95-nh%E1%BA%ADn-x%C3%A9t-ai/hhiipgifeplegcejhpdmdbnbabjikllh)
20. [AppSoanDe](https://soande.vn/)
21. [Giáo Viên Tốt](https://giaovientot.io.vn/)
22. [Easyklass](https://easyklass.com/)
23. [VieQuizz](https://viequizz.com/)
24. [Điều khoản bổ sung Gemini API, hiệu lực 23/3/2026](https://ai.google.dev/gemini-api/terms)
25. [Bảng giá Monkey](https://monkey.edu.vn/dang-ky-hoc)
26. [VioEdu, App Store](https://apps.apple.com/us/app/vioedu-h%E1%BB%8Dc-sinh/id1504040583)
27. [Học phí lớp AI cho trẻ, MindX](https://mindx.edu.vn/blog/hoc-phi-lop-ai-cho-tre-em)
28. [Bài viết về Teky, Brief Vietnam](https://briefvietnam.net/uncategorized/teky-hoc-vien-cong-nghe-uy-tin/)
29. [Easy Edu](https://easyedu.vn/)
30. [Danh mục AI rủi ro cao, Luật sư Việt Nam](https://lsvn.vn/danh-muc-he-thong-tri-tue-nhan-tao-co-rui-ro-cao-a175291.html)
31. [Nghị định 142/2026/NĐ-CP, bản đăng lại](https://hethongphapluat.com/nghi-dinh-142-2026-nd-cp-huong-dan-luat-tri-tue-nhan-tao.html)
32. [Luật 91/2025/QH15, Thư viện Pháp luật](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx?tab=1)
33. [Tóm tắt Nghị định 356/2025, EY](https://www.ey.com/vi_vn/technical/tax/tax-and-law-updates/nghi-dinh-so-356-2025-nd-cp-quy-dinh-chi-tiet-mot-so-dieu-va-bien-phap-thi-hanh-luat-bao-ve-du-lieu-ca-nhan)
34. [Hướng dẫn OpenAI API cho người dưới 18 tuổi](https://developers.openai.com/api/docs/guides/safety-checks/under-18-api-guidance)
35. [Các trường hợp không được dạy thêm, Giáo dục Việt Nam](https://giaoduc.net.vn/tong-hop-cac-truong-hop-khong-duoc-day-them-hieu-truong-va-giao-vien-can-nam-ro-post264341.gd)
36. [Thông tư 19/2026/TT-BGDĐT, bản đăng lại](https://thpt-ngogiatu-daklak.edu.vn/wp-content/uploads/2026/05/2026_245_19_2026_TT-BGDDT.pdf)
37. [Giấy phép trung tâm ngoại ngữ, tin học, Lawgical](https://lawgical.vn/vi-du/mo-trung-tam-ngoai-ngu-tin-hoc-can-giay-phep-gi-checklist-2026)
38. [Quyết định 33/2026/QĐ-TTg, Phúc Gia](https://phucgia.com.vn/quyet-dinh-33-2026-qd-ttg)
