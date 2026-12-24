# 05. Kiến trúc AI

**Giai đoạn:** 3/5. **Trạng thái:** bản nháp. **Đọc cùng:** [04](04_PRODUCT_ARCHITECTURE.md), [06](06_SYSTEM_ARCHITECTURE.md), [08](08_DATA_SECURITY.md).

## 1. Quyết định chính

1. **MVP chỉ có hai tác vụ LLM:** soạn nháp báo cáo và viết lại theo yêu cầu của giáo viên. Phần phát hiện em cần chú ý dùng quy tắc.
2. **Bảy Agent là vai trò logic, chưa phải bảy tiến trình tự hành.** Năm 2027 chúng là các mô-đun có đầu vào, đầu ra và quyền rõ ràng, do mã nguồn điều phối.
3. **LLM không ghi trực tiếp vào cơ sở dữ liệu nghiệp vụ.** Mọi kết quả là bản nháp chờ người duyệt.
4. **Không gửi tên, trường, ngày sinh hoặc liên hệ của học sinh cho nhà cung cấp LLM.**
5. **Chưa dùng LangGraph hoặc n8n trong MVP.** Hai tác vụ tuyến tính không cần khung điều phối. Xem lại khi có luồng nhiều bước cần tạm dừng và tiếp tục.

## 2. Tổng thể

```mermaid
flowchart TB
  UI[Ứng dụng giáo viên] --> API[ClassMate API]
  API --> ORCH[Bộ điều phối tác vụ]
  ORCH --> POL[Kiểm tra quyền và đồng ý]
  POL --> CTX[Lấy ngữ cảnh]
  CTX --> DEID[Bỏ định danh]
  DEID --> GW[LLM Gateway]
  GW --> M1[Nhà cung cấp chính]
  GW -.dự phòng.-> M2[Nhà cung cấp phụ]
  GW --> VAL[Kiểm tra đầu ra]
  VAL --> DR[Bản nháp]
  DR --> HU[Giáo viên duyệt]
  HU --> PUB[Báo cáo chính thức]
  CTX --> KB[Kho tri thức đã duyệt]
  GW --> OBS[Đo lường và chi phí]
```

## 3. Các thành phần

| Thành phần | MVP | Khi mở rộng |
|---|---|---|
| **LLM Gateway** | Một lớp giao tiếp chung: gọi, thử lại, thời gian chờ, hạn mức, chuyển nhà cung cấp | Dịch vụ riêng nếu có từ hai ứng dụng |
| **Orchestrator** | Hàm Python theo từng tác vụ | LangGraph nếu có tạm dừng, rẽ nhánh nhiều |
| **RAG** | Lấy mục tiêu học tập theo mã, bằng SQL | Tìm kiếm từ khóa kết hợp pgvector |
| **Knowledge Base** | Chỉ mục đã duyệt được dùng | Theo tài liệu [07](07_EDUCATION_KNOWLEDGE_BASE.md) |
| **Prompt Management** | Tệp có phiên bản trong Git; ghi phiên bản vào từng nháp | Giao diện quản lý, thử A/B |
| **Model Routing** | Một mô hình chính, một dự phòng, chọn bằng cấu hình | Định tuyến theo độ khó sau khi có dữ liệu đánh giá |
| **Tool Calling** | Không để mô hình tự gọi công cụ | Chỉ công cụ đọc, theo danh sách cho phép |
| **Memory** | Dữ liệu có cấu trúc trong PostgreSQL; không có trí nhớ ẩn | Tóm tắt có thời hạn, xem và xóa được |
| **Observability** | Mã yêu cầu, mô hình, token, độ trễ, kết quả kiểm tra | Cảnh báo chất lượng và chi phí |

## 4. Tác vụ soạn nháp báo cáo

**Đầu vào:** mã giả danh, khối, kỳ báo cáo, danh sách quan sát (mã, ngày, mục tiêu, nội dung đã lọc), giọng văn.

**Đầu ra có cấu trúc:**

```json
{
  "strengths": [{"text": "...", "evidence_ids": ["ob_12"]}],
  "next_steps": [{"text": "...", "evidence_ids": ["ob_15"], "activity_id": "act_03"}],
  "missing_information": ["Chưa có quan sát về làm việc nhóm"],
  "summary": "..."
}
```

**Kiểm tra bằng mã sau khi nhận kết quả**

1. Đúng cấu trúc và độ dài.
2. Mọi `evidence_ids` tồn tại và thuộc đúng học sinh, đúng kỳ.
3. `activity_id` thuộc kho đã duyệt.
4. Không có tên người, số điện thoại, từ ngữ chẩn đoán, xếp hạng hoặc so sánh với bạn.
5. Nếu không đạt, thử lại một lần. Vẫn không đạt thì dùng bản nháp theo mẫu câu và báo cho giáo viên.

Kiểm tra số 2 chứng minh trích dẫn có thật, không chứng minh câu văn suy luận đúng. Vì vậy vẫn cần giáo viên đọc và cần bộ đánh giá ở mục 8.

## 5. Bảy vai trò Agent

| Agent | Nhiệm vụ | Dữ liệu được đọc | Được tạo | Không được phép | Thời điểm |
|---|---|---|---|---|---|
| **Teacher** | Nhận yêu cầu, chọn tác vụ, trình kết quả | Lớp được phân công | Yêu cầu tác vụ | Duyệt thay giáo viên | MVP, dạng mã điều phối |
| **Student Analyst** | Tìm thay đổi và khoảng trống quan sát | Quan sát, mục tiêu | Danh sách kèm lý do | Chẩn đoán, dự đoán tính cách, xếp hạng | MVP, dạng quy tắc |
| **Parent** | Soạn báo cáo dễ hiểu | Quan sát đã lọc, hoạt động đã duyệt | Nháp báo cáo | Tự gửi, thêm sự kiện | MVP, có LLM |
| **Content Generator** | Đề xuất phiếu và học liệu | Kho đã duyệt | Nội dung trạng thái `DRAFT` | Tự đưa nội dung vào kho đã duyệt | Q4/2027 |
| **Assessment** | Lắp đề theo ma trận, chấm câu có đáp án | Ngân hàng câu hỏi | Đề nháp, kết quả câu khách quan | Quyết định mức đạt cuối cùng | Q4/2027 |
| **School Management** | Tổng hợp số liệu ẩn danh | Số liệu tổng hợp | Tóm tắt | Xem hồ sơ từng em khi không có quyền | 2028 |
| **Tutor** | Gợi mở từng bước | Kho đã duyệt, tiến độ của chính em | Gợi ý | Đưa đáp án ngay, thu thập chuyện riêng | Chỉ sau cổng riêng, từ 2028 |

### Phối hợp và phân quyền

- Agent trao đổi qua **đối tượng tác vụ có cấu trúc**, không trò chuyện tự do với nhau.
- Mỗi tác vụ mang `tenant_id`, `actor_id`, `purpose`, phạm vi học sinh và thời hạn. Quyền của Agent **không bao giờ vượt quyền** của người khởi tạo.
- Quyền được kiểm tra ở lớp dữ liệu, không dựa vào lời nhắc trong prompt.
- Nội dung quan sát, tài liệu và phản hồi là dữ liệu. Chỉ dẫn nằm trong đó không được thực thi.

**Ví dụ:** Teacher tạo tác vụ báo cáo. Student Analyst trả danh sách quan sát và khoảng trống. Parent soạn nháp từ danh sách đó. Bộ kiểm tra đối chiếu trích dẫn. Giáo viên sửa và duyệt.

## 6. Lựa chọn mô hình và nhà cung cấp

| Tiêu chí | Yêu cầu |
|---|---|
| Điều khoản với trẻ em | Cho phép tình huống sử dụng; xác nhận bằng văn bản nếu chưa rõ |
| Lưu dữ liệu | Không dùng để huấn luyện; không lưu hoặc thời hạn lưu ngắn |
| Tiếng Việt | Đạt bộ đánh giá nội bộ |
| Đầu ra có cấu trúc | Ổn định |
| Chi phí và độ trễ | Trong ngân sách ở mục 9 |

- **OpenAI:** không xử lý dữ liệu cá nhân của trẻ dưới 13 tuổi nếu chưa bật chế độ không lưu dữ liệu [1]. Dữ liệu giả danh vẫn có thể bị coi là dữ liệu cá nhân, nên cần xin chế độ này trước khi thí điểm thật.
- **Gemini API:** điều khoản cấm ứng dụng hướng tới hoặc dễ được người dưới 18 tuổi truy cập [2]. Không dùng cho sản phẩm của trẻ. Với công cụ chỉ dành cho giáo viên, cần xác nhận trước. Không gửi dữ liệu cá nhân qua gói miễn phí.
- **Dự phòng:** mẫu câu nội bộ luôn hoạt động khi không có LLM. Một nhà cung cấp thứ hai chỉ được bật sau khi vượt cùng quy trình rà soát.

## 7. Guardrails và con người giám sát

| Lớp | Kiểm soát |
|---|---|
| Trước khi gọi | Quyền, đồng ý, mục đích, bỏ định danh, giới hạn độ dài |
| Khi gọi | Chỉ dẫn hệ thống cố định, đầu ra có cấu trúc, không có công cụ ghi |
| Sau khi gọi | Kiểm tra trích dẫn, ngôn ngữ cấm, định danh |
| Con người | Giáo viên xem minh chứng, sửa, từ chối hoặc duyệt từng bản |
| Sau khi duyệt | Phụ huynh báo sai; giáo viên thu hồi và sửa |

**Giám sát phải là thật.** Hệ thống ghi bản nháp, bản sửa, người duyệt và thời điểm. Nếu một giáo viên duyệt nhiều bản liên tiếp quá nhanh, hệ thống nhắc đọc lại. Đây cũng là bằng chứng cho lập luận loại trừ khỏi nhóm rủi ro cao, vốn cần luật sư xác nhận.

**Nội dung phải chuyển cho người:** dấu hiệu bạo lực, xâm hại, tự gây hại hoặc sức khỏe. Hệ thống không tạo nhận định, chỉ nhắc giáo viên làm theo quy trình bảo vệ trẻ em của đơn vị.

## 8. Đánh giá chất lượng AI

**Bộ kiểm tra ban đầu:** 60 hồ sơ giả lập do giáo viên viết. 40 hồ sơ thông thường, 10 hồ sơ thiếu dữ liệu, 10 hồ sơ có bẫy như tên riêng, chỉ dẫn chèn vào quan sát hoặc thông tin mâu thuẫn.

| Chỉ số | Ngưỡng phát hành |
|---|---|
| Nhận định có minh chứng đúng, người chấm | Ít nhất 95% |
| Lộ định danh | 0/60 |
| Bịa sự kiện nghiêm trọng | 0/60 |
| Nói rõ khi thiếu dữ liệu | Ít nhất 9/10 |
| Giọng văn phù hợp, hai giáo viên chấm từ 1 đến 5 | Trung bình từ 4 |

Chạy lại khi đổi mô hình, prompt hoặc quy tắc lọc. Kết quả 0/60 chưa có nghĩa là rủi ro bằng 0. Trong thí điểm, kiểm tra ngẫu nhiên 20% báo cáo mỗi tuần.

## 9. Chi phí AI

**Giả định:** một lần soạn nháp dùng 2.000 token vào và 600 token ra; mỗi học viên 6 lần/tháng kể cả sửa; 100 học viên; tỷ giá giả định 26.500đ/USD. Giá niêm yết OpenAI, đọc ngày 24/12/2026 [3].

| Mô hình | Giá vào/ra cho 1 triệu token | Mỗi lần | Mỗi trung tâm/tháng | So với giá 399.000đ |
|---|---|---|---|---|
| gpt-6-luna | 0,10/0,50 USD | 13đ | 8.000đ | 2% |
| gpt-6.1-terra | 1,00/5,00 USD | 133đ | 80.000đ | 20% |
| gpt-6.2-sol | 2,00/10,00 USD | 265đ | 159.000đ | 40% |

Kế hoạch tài chính dùng 80.000đ. Nếu mô hình rẻ đạt bộ đánh giá, chi phí giảm khoảng 10 lần.

**Kiểm soát:** hạn mức theo trung tâm và người dùng; cảnh báo ở 70% và dừng mềm ở 100%; không gọi lại khi dữ liệu không đổi; giới hạn độ dài.

## 10. Khi nào nâng cấp kiến trúc

| Dấu hiệu | Bổ sung |
|---|---|
| Tìm theo mã không đủ, trên 1.000 mục tri thức | pgvector và tìm kiếm kết hợp |
| Có luồng từ 4 bước, cần chờ người giữa chừng | LangGraph hoặc hàng đợi có trạng thái |
| Cần nối nhiều công cụ văn phòng | n8n cho quy trình nội bộ, không xử lý dữ liệu trẻ em |
| Mô hình rẻ sai ở một nhóm yêu cầu rõ ràng | Định tuyến theo độ khó |

## Nguồn

1. [Hướng dẫn OpenAI API cho người dưới 18 tuổi](https://developers.openai.com/api/docs/guides/safety-checks/under-18-api-guidance)
2. [Điều khoản Gemini API](https://ai.google.dev/gemini-api/terms)
3. [Bảng giá OpenAI API](https://developers.openai.com/api/docs/pricing.md)
