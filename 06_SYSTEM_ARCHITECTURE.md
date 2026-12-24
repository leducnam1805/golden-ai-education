# 06. Kiến trúc hệ thống

**Giai đoạn:** 3/5. **Trạng thái:** bản nháp. **Đọc cùng:** [05](05_AI_ARCHITECTURE.md), [08](08_DATA_SECURITY.md).

## 1. Quyết định công nghệ

| Lớp | Chọn | Lý do |
|---|---|---|
| Frontend | Next.js, React, TypeScript | Bản mẫu đã dùng; làm web chạy tốt trên điện thoại trước |
| Backend | **Python FastAPI** | Bản mẫu đã dùng; thuận cho AI. Không viết lại bằng Spring Boot khi chưa có lý do về đội ngũ |
| Cơ sở dữ liệu | PostgreSQL 16 | Giao dịch, phân quyền theo dòng, một nơi sao lưu |
| Vector | pgvector, bật khi cần | Không thêm hệ thống thứ hai |
| Tác vụ nền | Bảng hàng đợi trong PostgreSQL và một worker | Đủ cho dưới 100 trung tâm (nhận định) |
| Tệp | Lưu trữ tương thích S3 | Báo cáo PDF, tệp nhập |
| Triển khai | Docker Compose trên một máy chủ | Rẻ, dễ khôi phục |
| Kiến trúc | **Modular monolith** | Một đội nhỏ, một lần triển khai |

## 2. Kiến trúc tổng thể

```mermaid
flowchart LR
  T[Giáo viên, quản lý] --> CDN[HTTPS, tường lửa ứng dụng]
  P[Phụ huynh] --> CDN
  CDN --> WEB[Next.js]
  WEB --> API[FastAPI]
  API --> DB[(PostgreSQL)]
  API --> S3[(Lưu trữ tệp)]
  WK[Worker] --> DB
  WK --> S3
  WK --> LLM[Nhà cung cấp LLM]
  WK --> MSG[Email hoặc Zalo]
  API --> LOG[Log và giám sát]
  WK --> LOG
```

Chỉ `worker` được phép gọi ra nhà cung cấp LLM, qua danh sách máy chủ cho phép.

## 3. Kiến trúc miền

| Mô-đun | Sở hữu | Được gọi bởi |
|---|---|---|
| `identity` | Người dùng, phiên, thành viên | Tất cả |
| `tenancy` | Tổ chức, lớp, phân công | Tất cả |
| `consent` | Phiên bản văn bản, đồng ý, rút lại | `learning`, `reports`, `ai` |
| `learning` | Học viên, mục tiêu, quan sát | `insights`, `reports` |
| `insights` | Quy tắc cần chú ý | Giao diện |
| `reports` | Nháp, duyệt, chia sẻ | Phụ huynh |
| `knowledge` | Học liệu, câu hỏi, kiểm duyệt | `ai`, `reports` |
| `ai` | Prompt, tác vụ, chi phí | `reports` |
| `audit` | Nhật ký chỉ thêm | Tất cả |
| `billing` | Gói, hạn mức | Quản trị |

**Quy tắc:** mô-đun chỉ gọi qua lớp dịch vụ của nhau, không truy vấn thẳng bảng của mô-đun khác. Kiểm tra bằng công cụ phân tích import trong CI.

Chỉ tách dịch vụ khi một mô-đun có nhu cầu mở rộng hoặc yêu cầu bảo mật khác hẳn, có người chịu trách nhiệm riêng, và số đo cho thấy cần tách.

## 4. Kiến trúc dữ liệu

```mermaid
erDiagram
  TENANT ||--o{ MEMBERSHIP : has
  USER ||--o{ MEMBERSHIP : joins
  TENANT ||--o{ CLASSROOM : owns
  CLASSROOM ||--o{ ENROLLMENT : has
  STUDENT ||--o{ ENROLLMENT : joins
  STUDENT ||--o{ CONSENT : requires
  STUDENT ||--o{ OBSERVATION : receives
  OBJECTIVE ||--o{ OBSERVATION : tags
  STUDENT ||--o{ REPORT : has
  REPORT ||--o{ REPORT_VERSION : versions
  REPORT_VERSION }o--o{ OBSERVATION : cites
  REPORT ||--o{ SHARE_LINK : shared_by
  REPORT_VERSION ||--o| AI_RUN : created_by
```

| Bảng | Trường quan trọng | Ghi chú |
|---|---|---|
| `students` | `id`, `tenant_id`, `pseudonym`, `display_name_enc`, `birth_year` | Chỉ lưu năm sinh; tên được mã hóa ở lớp ứng dụng |
| `guardians` | `student_id`, `contact_enc`, `relationship` | Chỉ quản lý xem được liên hệ |
| `consents` | `purpose`, `document_version`, `granted_at`, `withdrawn_at`, `evidence` | Tách mục đích lớp học, báo cáo và AI |
| `observations` | `student_id`, `author_id`, `occurred_at`, `objective_id`, `text`, `source` | Sửa thì tạo phiên bản |
| `reports` | `period_start`, `period_end`, `status` | `DRAFT`, `APPROVED`, `SENT`, `RETRACTED` |
| `report_versions` | `content_json`, `origin`, `approved_by`, `approved_at` | Không sửa bản đã duyệt |
| `ai_runs` | `prompt_version`, `model`, `tokens`, `latency_ms`, `validation` | Không lưu nguyên văn đầu vào theo mặc định |
| `audit_events` | `actor_id`, `action`, `object`, `at` | Không chứa nội dung nhạy cảm |

**Chuyển từ bản mẫu:** `behavior_events` thành `observations` có loại; `monthly_summaries` thành kỳ báo cáo linh hoạt; `ai_comments` thành `report_versions`; thêm `tenant_id` cho mọi bảng nghiệp vụ. Dùng Alembic thay cho việc tạo bảng khi khởi động.

## 5. API

- REST, tiền tố `/api/v1`, mô tả bằng OpenAPI; frontend sinh kiểu dữ liệu từ đó.
- `tenant_id` lấy từ phiên và tư cách thành viên, **không nhận từ client**.
- Lỗi theo một khuôn chung, có mã yêu cầu, không lộ chi tiết nội bộ.
- Tác vụ AI trả `202` và mã tác vụ. Yêu cầu tạo có `Idempotency-Key`.
- Phân trang bằng con trỏ; giới hạn tần suất theo người dùng và tổ chức.

| Phương thức | Đường dẫn | Mục đích |
|---|---|---|
| `POST` | `/classes/{id}/observations` | Ghi quan sát |
| `GET` | `/classes/{id}/attention` | Danh sách cần chú ý kèm lý do |
| `POST` | `/students/{id}/reports` | Tạo báo cáo cho một kỳ |
| `POST` | `/reports/{id}/drafts` | Yêu cầu nháp AI |
| `POST` | `/reports/{id}/versions/{v}/approve` | Duyệt một phiên bản |
| `POST` | `/reports/{id}/share-links` | Tạo liên kết cho phụ huynh |
| `POST` | `/students/{id}/consents` | Ghi hoặc rút đồng ý |
| `POST` | `/privacy-requests` | Xem, sửa, xuất, xóa |

Không có API duyệt hàng loạt.

## 6. Xác thực và phân quyền

- **Nhân viên:** dịch vụ định danh có sẵn hỗ trợ OIDC; bắt buộc xác thực hai lớp cho quản lý. Phiên trong cookie `HttpOnly`, `Secure`, `SameSite`.
- **Phụ huynh:** liên kết ngẫu nhiên có hạn 14 ngày, kèm mã một lần gửi tới liên hệ đã đăng ký.
- **Trẻ em:** không có tài khoản trong 2027.

| Hành động | Giáo viên | Quản lý trung tâm | Phụ huynh | Vận hành GOLDEN |
|---|---|---|---|---|
| Ghi quan sát lớp mình | Có | Có | Không | Không |
| Xem hồ sơ học sinh | Lớp được phân công | Trong tổ chức | Báo cáo của con | Không, trừ hỗ trợ có phê duyệt |
| Duyệt báo cáo | Lớp mình | Có | Không | Không |
| Xem liên hệ phụ huynh | Không | Có | Của mình | Không |
| Xuất dữ liệu | Không | Có, được ghi nhật ký | Yêu cầu | Không |
| Quản lý gói | Không | Có | Không | Có |

Quyền hỗ trợ của GOLDEN có thời hạn tối đa 2 giờ, cần quản lý trung tâm đồng ý, và luôn được ghi lại.

## 7. Multi-tenancy

Dùng chung cơ sở dữ liệu, mỗi dòng có `tenant_id`, kết hợp **Row-Level Security** của PostgreSQL. Tài khoản ứng dụng không phải chủ bảng và không có quyền bỏ qua RLS.

Kiểm thử bắt buộc trong CI: tạo hai tổ chức, thử mọi API đọc và ghi chéo, và yêu cầu bị từ chối. Khách hàng yêu cầu cách ly riêng có thể dùng cơ sở dữ liệu riêng, tính phí riêng.

## 8. Log và giám sát

- Log dạng JSON có `request_id`, `tenant_id`, mã người dùng. **Không ghi** tên học sinh, nội dung quan sát, prompt hoặc mã xác thực.
- Theo dõi: tỷ lệ lỗi, độ trễ p95, hàng đợi, dung lượng, sao lưu gần nhất, chi phí AI, số lần từ chối quyền.
- Mục tiêu nội bộ: sẵn sàng 99,5% mỗi tháng; API thông thường p95 dưới 500 ms; nháp AI p95 dưới 30 giây.

## 9. CI/CD và môi trường

| Môi trường | Dữ liệu | Ai truy cập |
|---|---|---|
| `local` | Giả lập | Lập trình viên |
| `staging` | Giả lập | Nhóm sản phẩm |
| `production` | Thật | Hạn chế |

**Trên mỗi thay đổi:** kiểm tra định dạng và kiểu, kiểm thử đơn vị, kiểm thử cách ly tổ chức, quét thư viện, quét mật khẩu lộ, dựng Docker, chạy migration trên cơ sở dữ liệu trống.

**Phát hành:** tự động lên `staging`; lên `production` cần người bấm; sao lưu trước migration; mỗi migration có cách quay lại hoặc tiến tiếp.

Không đưa dữ liệu học sinh thật vào mã nguồn, dữ liệu mẫu, ảnh chụp màn hình hoặc kiểm thử. CI chặn tệp Excel và cơ sở dữ liệu ngoài thư mục cho phép.

## 10. Sao lưu và khôi phục

| Nội dung | Mục tiêu |
|---|---|
| Mất dữ liệu tối đa (RPO) | 24 giờ ở MVP; 1 giờ khi có trên 15 trung tâm |
| Thời gian khôi phục (RTO) | 8 giờ ở MVP; 4 giờ khi có trên 15 trung tâm |
| Bản sao | Hằng ngày, mã hóa, khác tài khoản hạ tầng, giữ 30 ngày |
| Thử khôi phục | Trước khi có dữ liệu thật, sau đó mỗi quý |

Dữ liệu đã xóa còn trong bản sao tối đa 30 ngày. Khi khôi phục, phải chạy lại danh sách yêu cầu xóa.

## 11. Việc kỹ thuật bắt buộc trước dữ liệu thật

1. Đăng nhập, phân quyền và RLS.
2. Thay dữ liệu mẫu bằng dữ liệu giả lập.
3. CORS chỉ cho phép tên miền chính thức; mật khẩu nằm ngoài mã nguồn.
4. Đồng ý, nhật ký, sao lưu và thử khôi phục.
5. Kiểm tra cách ly hai tổ chức.
6. Người không viết mã đó rà soát bảo mật.
