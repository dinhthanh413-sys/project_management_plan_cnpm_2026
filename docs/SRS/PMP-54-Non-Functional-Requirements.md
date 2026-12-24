
# PMP-54 – NON-FUNCTIONAL REQUIREMENTS
## Odoo 19 Community – Sign Module

| Attribute | Value |
|---|---|
| Jira ID | PMP-54 |
| Project | CNPM 2026 – Odoo ERP |
| Module | Sign |
| Document ID | SIG-NFR |
| Version | v0.1 – Draft |
| Author | Trần Đình Thành |
| Reviewer | Nguyễn Quốc Tuấn |
| Platform | Odoo 19 Community |
| Database | PostgreSQL 15 |
| Sprint | Sprint 3 |
| Status | Draft – In Progress |
| Last Updated | 24/12/2026 |

---

# 1. MỤC TIÊU

Tài liệu này phân tích và đặc tả các yêu cầu phi chức năng (Non-Functional Requirements – NFR) của phân hệ quản lý quy trình ký tài liệu Sign được phát triển trên nền tảng Odoo 19 Community.

Mục tiêu là xác định các thuộc tính chất lượng và điều kiện kỹ thuật mà hệ thống phải đáp ứng, bao gồm:

- Security và Access Control.
- Data Integrity và Transaction Management.
- Performance và Concurrency.
- Reliability và Background Processing.
- Auditability và Traceability.
- Usability.
- Platform Compatibility và Maintainability.
- AI Security và Local Deployment.

Các yêu cầu phải có mã định danh, nguồn tham chiếu, phạm vi áp dụng, tiêu chí kiểm chứng và phương pháp kiểm thử.

Tài liệu không thay thế yêu cầu chức năng, Business Rules Register hoặc các quyết định nghiệp vụ cần xác nhận tại Gate G0.

# 2. PHẠM VI

## 2.1. Phạm vi áp dụng

Các yêu cầu NFR áp dụng cho:

1. Odoo 19 Community và custom add-on Sign.
2. PostgreSQL 15.
3. Hệ thống xác thực và phân quyền người dùng.
4. Quản lý hồ sơ, phiên bản tài liệu và quy trình ký.
5. Quản lý lượt ký, chứng cứ và lịch sử nghiệp vụ.
6. Background Jobs và Scheduled Actions.
7. Tích hợp liên phân hệ Odoo.
8. Các chức năng AI hỗ trợ phân tích tài liệu và điều khoản.
9. Môi trường triển khai Docker và các dịch vụ nội bộ.

## 2.2. Ngoài phạm vi

Tài liệu không tự xác nhận:

- Hiệu lực pháp lý của phương thức ký.
- Chứng nhận chữ ký số của nhà cung cấp.
- Chính sách thời hạn lưu trữ chứng cứ.
- SLA hiệu năng chưa được phê duyệt.
- Ngưỡng tài nguyên AI chưa được xác định.
- Các chính sách nghiệp vụ còn Pending tại G0.

# 3. CĂN CỨ VÀ TÀI LIỆU THAM CHIẾU

| ID | Tài liệu | Phạm vi tham chiếu |
|---|---|---|
| REF-01 | REQUIREMENTS.md | Mục 3 – Tác nhân và phân quyền |
| REF-02 | REQUIREMENTS.md | Mục 4 – Dữ liệu và vòng đời nghiệp vụ |
| REF-03 | REQUIREMENTS.md | Mục 8 – Yêu cầu phi chức năng và nghiệm thu |
| REF-04 | REQUIREMENTS.md | Mục 9 – Giả định, giới hạn và điểm cần chốt |
| REF-05 | REQUIREMENTS.md | Mục 14 – Ánh xạ triển khai Odoo bắt buộc |
| REF-06 | AI_REQUIREMENTS_STANDARD.md | SYS-01 đến SYS-05 |
| REF-07 | AI_REQUIREMENTS_STANDARD.md | LOCAL-01 đến LOCAL-03 |
| REF-08 | CUSTOMIZATION_GUIDE.md | Mục 4 – Quyền và khác biệt phiên bản |
| REF-09 | CUSTOMIZATION_GUIDE.md | Mục 5 – Transaction, snapshot và queue |
| REF-10 | CUSTOMIZATION_GUIDE.md | Mục 6 – AI tự build và không gọi API bên thứ ba |
| REF-11 | CUSTOMIZATION_GUIDE.md | Mục 7 – Demo, test và upgrade |

Nguồn tài liệu nội bộ:

- `../REQUIREMENTS.md`
- `../AI_REQUIREMENTS_STANDARD.md`
- `../../CUSTOMIZATION_GUIDE.md`
- `../CUSTOMIZATION.md`
- `../REFERENCE_SOURCES.md`

Các tài liệu nguồn phải được đối chiếu khi cập nhật hoặc thay đổi NFR.

# 4. PHÂN LOẠI YÊU CẦU

Mỗi NFR được phân loại theo ba trạng thái:

| Classification | Ý nghĩa |
|---|---|
| Mandatory | Yêu cầu bắt buộc được quy định trong tài liệu nguồn |
| Proposed | Mục tiêu hoặc yêu cầu đề xuất, cần review và phê duyệt |
| Pending | Nội dung chưa đủ căn cứ hoặc cần xác nhận nghiệp vụ/kỹ thuật |

Quy tắc:

1. Mandatory không đồng nghĩa đã được triển khai hoặc kiểm thử thành công.
2. Proposed không được tự động chuyển thành chính sách chính thức.
3. Pending không được tự ý quyết định thay chủ nghiệp vụ.
4. Mọi kết quả kiểm thử phải có test case, môi trường và minh chứng thực tế.
5. Không khai Pass nếu chưa có kết quả kiểm chứng.

# 5. SECURITY AND ACCESS CONTROL

## SIG-NFR-SEC-01 – Server-side Authorization

**Classification:** Mandatory  
**Source:** REF-01, REF-08

**Requirement:**

Mọi thao tác nghiệp vụ phải được kiểm tra quyền tại Odoo Server.

Việc kiểm tra quyền phải áp dụng cho:

- Tạo và chỉnh sửa hồ sơ.
- Xem tài liệu.
- Tải tệp đính kèm.
- Xuất báo cáo.
- Thực hiện quyết định ký.
- Thu hồi hồ sơ.
- Các thao tác thông qua RPC/API.
- Background Jobs.

Không được chỉ dựa vào việc ẩn nút hoặc giới hạn giao diện để bảo vệ dữ liệu.

**Scope:** Odoo Models, Controllers, ORM, Views, Attachments và Background Jobs.

**Verification Criteria:**

- Người không có quyền không thể thực hiện thao tác trái phép.
- Truy cập trực tiếp URL không vượt qua kiểm tra quyền.
- Người dùng không thể truy cập hồ sơ ngoài phạm vi được cấp.
- Quyền được kiểm tra lại ở phía server.

**Verification Method:**

- Kiểm thử với các nhóm người dùng khác nhau.
- Kiểm thử truy cập trực tiếp URL.
- Kiểm thử RPC/API.
- Kiểm thử tải tệp và xuất dữ liệu.
- Kiểm thử Background Job bằng tài khoản không có quyền.

## SIG-NFR-SEC-02 – Access Control and Record Isolation

**Classification:** Mandatory  
**Source:** REF-01, REF-08, REF-05

**Requirement:**

Hệ thống phải sử dụng cơ chế phân quyền phù hợp của Odoo, bao gồm:

- Security Groups.
- Access Control Lists (ACL).
- Record Rules.
- Company-level Access Control.
- Kiểm tra quyền trên các phương thức nghiệp vụ.

Phải duy trì phạm vi dữ liệu theo người dùng và đơn vị được cấp quyền.

**Verification Criteria:**

- Người dùng không thể đọc hoặc sửa dữ liệu ngoài phạm vi.
- Record Rules được áp dụng đúng với model tương ứng.
- Quyền không bị mở rộng ngoài ý muốn khi kết hợp nhiều groups.
- Thay đổi quyền phải được phản ánh trong các thao tác tiếp theo.

**Verification Method:**

- Kiểm thử hai người dùng thuộc hai nhóm khác nhau.
- Kiểm thử hai company.
- Kiểm thử người dùng bị thu hồi group.
- Kiểm thử CRUD và RPC.
- Kiểm tra ACL và Record Rules thực tế.

## SIG-NFR-SEC-03 – Credential and Secret Protection

**Classification:** Mandatory  
**Source:** REF-03, REF-10

**Requirement:**

Mật khẩu, token và khóa tích hợp không được hiển thị trong giao diện người dùng hoặc bản xuất dữ liệu.

Các thông tin bí mật phải được quản lý ngoài mã nguồn công khai và không được hard-code vào add-on.

**Verification Criteria:**

- Không có secret trong giao diện.
- Không có secret trong báo cáo xuất.
- Không hard-code credential trong source code.
- Không commit file cấu hình chứa secret thật.

**Verification Method:**

- Kiểm tra source code.
- Kiểm tra cấu hình triển khai.
- Kiểm tra giao diện và file export.
- Kiểm tra repository và Git history khi cần.

## SIG-NFR-SEC-04 – Secure Communication

**Classification:** Mandatory  
**Source:** REF-03

**Requirement:**

Khi triển khai hệ thống qua mạng, các kết nối truy cập ứng dụng phải sử dụng HTTPS/TLS.

Không truyền thông tin xác thực qua kết nối không được bảo vệ.

**Verification Criteria:**

- HTTPS/TLS được cấu hình tại môi trường triển khai.
- Truy cập không an toàn được xử lý theo cấu hình bảo mật.
- Thông tin xác thực không bị gửi qua kết nối không được bảo vệ.

**Verification Method:**

- Kiểm tra cấu hình reverse proxy.
- Kiểm tra chứng chỉ TLS.
- Kiểm tra kết nối bằng công cụ kiểm tra HTTP/TLS.

# 6. DATA INTEGRITY AND TRANSACTION MANAGEMENT

## SIG-NFR-DATA-01 – Document Version Integrity

**Classification:** Mandatory  
**Source:** REF-02

**Requirement:**

Mỗi hồ sơ ký phải liên kết với phiên bản tài liệu xác định và checksum tương ứng.

Thay đổi nội dung tài liệu không được làm thay đổi ngầm phiên bản đang được sử dụng trong quy trình ký.

**Verification Criteria:**

- Hồ sơ xác định được tài liệu và phiên bản.
- Checksum được lưu và có thể đối chiếu.
- Khi nội dung nguồn thay đổi, yêu cầu ký cũ không được áp dụng nhầm cho phiên bản mới.
- Có thể truy xuất tài liệu gốc và tài liệu kết quả.

**Verification Method:**

- Kiểm thử thay đổi file sau khi phát hành.
- Đối chiếu checksum trước và sau.
- Kiểm thử ký trên phiên bản không còn hợp lệ.
- Kiểm tra liên kết hồ sơ và tài liệu kết quả.

## SIG-NFR-DATA-02 – Evidence Integrity

**Classification:** Mandatory  
**Source:** REF-02

**Requirement:**

Bộ chứng cứ phải lưu được các thông tin liên quan:

- Phiên bản tài liệu.
- Quyết định của người ký.
- Thời điểm.
- Kết quả xác minh.
- File kết quả.
- Liên kết đến hồ sơ nguồn.

Lịch sử chứng cứ phải được ghi nối tiếp và bảo toàn theo chính sách đã xác nhận.

**Verification Criteria:**

- Không mất quyết định đã phát sinh.
- Có thể truy xuất chứng cứ theo hồ sơ.
- Các nhánh từ chối, thu hồi và điều chỉnh giữ được lý do.
- Chứng cứ không bị ghi đè ngầm.

**Verification Method:**

- Kiểm thử các luồng ký, từ chối và thu hồi.
- Kiểm tra dữ liệu lưu trữ.
- Đối chiếu hồ sơ gốc và chứng cứ.
- Kiểm thử truy xuất lịch sử.

## SIG-NFR-DATA-03 – Concurrent Modification Control

**Classification:** Mandatory  
**Source:** REF-02

**Requirement:**

Khi chuyển trạng thái hồ sơ đã xác nhận, hệ thống phải kiểm tra phiên bản hồ sơ để tránh ghi đè thay đổi đồng thời.

**Verification Criteria:**

- Không áp dụng quyết định trên phiên bản đã thay đổi.
- Các thao tác đồng thời được xử lý nhất quán.
- Xung đột được phát hiện và trả về trạng thái có thể xử lý.

**Verification Method:**

- Hai người dùng đồng thời chỉnh sửa cùng hồ sơ.
- Hai request đồng thời thực hiện chuyển trạng thái.
- Kiểm tra kết quả dữ liệu sau khi giao dịch hoàn tất.

## SIG-NFR-DATA-04 – Idempotency

**Classification:** Mandatory  
**Source:** REF-03, REF-09

**Requirement:**

Việc gửi lại cùng mã yêu cầu hoặc cùng sự kiện không được tạo thêm hiệu ứng nghiệp vụ trùng lặp.

Cơ chế chống trùng phải được thiết kế phù hợp với business key và ràng buộc dữ liệu.

**Verification Criteria:**

- Callback lặp không tạo thêm lượt ký.
- Retry không tạo thêm chứng cứ trùng.
- Một quyết định không được áp dụng nhiều lần ngoài chủ đích.
- Dữ liệu duy trì tính nhất quán sau retry.

**Verification Method:**

- Gửi lặp cùng request.
- Gửi callback nhiều lần.
- Kiểm thử retry sau timeout.
- Kiểm tra unique constraints và dữ liệu PostgreSQL.

## SIG-NFR-DATA-05 – Transaction Consistency

**Classification:** Mandatory  
**Source:** REF-05, REF-09

**Requirement:**

Các thao tác dữ liệu phải sử dụng transaction theo cơ chế ORM của Odoo.

Không tự ý commit giữa quy trình nghiệp vụ để lưu tạm trạng thái không nhất quán.

Các thao tác tạo dữ liệu, thay đổi trạng thái và enqueue công việc liên quan phải có cơ chế xử lý rollback phù hợp.

**Verification Criteria:**

- Giao dịch thất bại không để lại dữ liệu nghiệp vụ dở dang.
- Job enqueue được xử lý nhất quán với transaction.
- Rollback không để lại tác vụ nền không hợp lệ.
- Dữ liệu sau lỗi vẫn có thể đối soát.

**Verification Method:**

- Kiểm thử lỗi giữa transaction.
- Kiểm thử rollback.
- Kiểm tra dữ liệu trước và sau lỗi.
- Kiểm thử enqueue job rồi rollback.

# 7. PERFORMANCE AND CONCURRENCY

## SIG-NFR-PERF-01 – API Response Time

**Classification:** Proposed  
**Source:** REF-03

**Requirement:**

Tài liệu nguồn đưa ra mục tiêu tham khảo:

- Ít nhất 90% API thông thường hoàn tất trong 5 giây.
- Điều kiện tham chiếu là 100 người dùng đồng thời.
- Phải sử dụng cấu hình Odoo, database và bộ dữ liệu được xác định.

Đây chưa phải SLA đã phê duyệt hoặc kết quả đo thực tế.

**Scope:** Các API nghiệp vụ thông thường của Sign.

**Verification Criteria:**

Báo cáo phải thể hiện:

- Cấu hình máy chủ.
- Phiên bản Odoo và PostgreSQL.
- Quy mô dữ liệu kiểm thử.
- Số lượng người dùng đồng thời.
- Thời gian phản hồi.
- Tỷ lệ request hoàn tất trong ngưỡng tham chiếu.
- Các request lỗi và timeout.

**Verification Method:**

- Load testing.
- Đo response time.
- Kiểm tra log ứng dụng.
- Phân tích bottleneck.

Không tuyên bố đạt mục tiêu trước khi benchmark được thực hiện và ngưỡng được phê duyệt.

## SIG-NFR-PERF-02 – AI Resource Monitoring

**Classification:** Mandatory  
**Source:** REF-06 – SYS-04

**Requirement:**

Hệ thống AI phải đo và ghi nhận các thông số vận hành:

- p50/p95 queue wait time.
- p50/p95 inference time.
- RAM/VRAM/CPU.
- Model size.
- Throughput.

Các thông số phải gắn với cấu hình môi trường đo.

**Verification Criteria:**

- Có kết quả đo riêng cho queue wait và inference.
- Có thông tin phần cứng.
- Có thông tin model/checkpoint.
- Có thể đối chiếu kết quả giữa các lần chạy.

**Verification Method:**

- Chạy inference benchmark.
- Kiểm tra metrics.
- Kiểm tra tài nguyên khi chạy job.
- Đối chiếu log và cấu hình môi trường.

Không tự đặt budget tài nguyên trước khi được xác nhận tại G0.

# 8. RELIABILITY AND BACKGROUND PROCESSING

## SIG-NFR-REL-01 – Background Job Lifecycle

**Classification:** Mandatory  
**Source:** REF-03, REF-06 – SYS-01, SYS-04

**Requirement:**

Các tác vụ dài như xử lý tài liệu, nhập/xuất hàng loạt, báo cáo và AI phải được xử lý nền khi vượt thời gian phản hồi thông thường.

Người dùng phải có khả năng theo dõi trạng thái tác vụ.

Đối với AI, vòng đời tác vụ được xác định:

`requested → queued → running → proposed / abstained / failed → accepted / rejected / expired`

**Verification Criteria:**

- Có mã tác vụ.
- Có trạng thái chờ, đang chạy, hoàn tất hoặc thất bại.
- Có thể truy xuất kết quả tác vụ.
- Không nhầm kết quả AI đề xuất với trạng thái chứng từ gốc.

**Verification Method:**

- Tạo tác vụ xử lý nền.
- Theo dõi chuyển trạng thái.
- Kiểm thử tác vụ thành công và thất bại.
- Kiểm tra trạng thái sau khi worker khởi động lại.

## SIG-NFR-REL-02 – Timeout and Retry

**Classification:** Mandatory  
**Source:** REF-06 – SYS-04, REF-09

**Requirement:**

Tác vụ dài phải có cơ chế timeout, trạng thái failed và retry chống trùng.

Job phải kiểm tra lại quyền, company và phiên bản nguồn trước khi công bố kết quả.

**Verification Criteria:**

- Job timeout được nhận diện.
- Job lỗi có trạng thái thất bại.
- Retry không tạo hiệu ứng nghiệp vụ trùng.
- Worker restart không làm mất khả năng đối soát.
- Kết quả cũ không được công bố khi quyền hoặc nguồn dữ liệu đã thay đổi.

**Verification Method:**

- Giả lập model timeout.
- Khởi động lại worker giữa quá trình.
- Kiểm thử retry.
- Thay đổi quyền hoặc phiên bản nguồn khi job đang chạy.

## SIG-NFR-REL-03 – Core Business Availability

**Classification:** Mandatory  
**Source:** REF-06 – SYS-04, REF-10

**Requirement:**

Các nghiệp vụ gốc của hệ thống không được phụ thuộc tuyệt đối vào khả năng hoạt động của chức năng AI hỗ trợ.

Khi AI không khả dụng, nghiệp vụ gốc phải có khả năng tiếp tục theo quy trình không sử dụng AI, trong phạm vi quyền và điều kiện nghiệp vụ đã được xác nhận.

**Verification Criteria:**

- Model down không làm mất dữ liệu hồ sơ.
- AI timeout không tự thay đổi trạng thái hồ sơ.
- Người dùng nhận biết được AI không khả dụng.
- Có thể tiếp tục nghiệp vụ gốc mà không sử dụng kết quả AI.

**Verification Method:**

- Tắt model server.
- Giả lập timeout.
- Kiểm tra luồng nghiệp vụ Sign.
- Đối chiếu dữ liệu trước và sau lỗi AI.

# 9. AUDITABILITY AND TRACEABILITY

## SIG-NFR-AUDIT-01 – Business Action Audit

**Classification:** Proposed  
**Source:** REF-03, REF-05

**Requirement:**

Đề xuất ghi nhận lịch sử các hành động nhạy cảm:

- Người thực hiện.
- Thời điểm.
- Trạng thái trước.
- Trạng thái sau.
- Lý do thay đổi.
- Hồ sơ và phiên bản liên quan.

Yêu cầu này được đánh dấu Proposed vì tài liệu nguồn xác định đây là đề xuất audit cho ERP, cần được review trước khi trở thành chính sách chính thức.

**Verification Criteria:**

- Có thể truy xuất lịch sử hành động.
- Có người thực hiện và thời điểm.
- Có trạng thái trước/sau.
- Có lý do đối với thao tác yêu cầu giải trình.

**Verification Method:**

- Thực hiện các thao tác nghiệp vụ mẫu.
- Kiểm tra lịch sử lưu trữ.
- Đối chiếu với hồ sơ và người thực hiện.

## SIG-NFR-AUDIT-02 – AI Provenance

**Classification:** Mandatory  
**Source:** REF-06 – SYS-01, SYS-03

**Requirement:**

Kết quả AI phải có thông tin nguồn gốc và khả năng truy vết:

- Input snapshot/hash.
- Model/checkpoint version.
- Tokenizer/schema version khi áp dụng.
- Người yêu cầu.
- Quyền tại thời điểm xử lý.
- Output.
- Nguồn tham chiếu.
- Confidence/uncertainty khi phù hợp.
- Thời gian xử lý.

Kết quả đề xuất AI không được ghi đè lịch sử hoặc trạng thái chứng từ gốc.

**Verification Criteria:**

- Truy xuất được nguồn và phiên bản model.
- Có liên kết với input snapshot.
- Có thể phân biệt đề xuất và quyết định của người dùng.
- Có thể đối chiếu kết quả sau khi model được cập nhật.

**Verification Method:**

- Kiểm tra dữ liệu AI job.
- Đối chiếu snapshot và model version.
- Kiểm tra lịch sử chấp nhận/từ chối.

# 10. USABILITY

## SIG-NFR-UX-01 – Clear Status and Feedback

**Classification:** Mandatory  
**Source:** REF-03

**Requirement:**

Giao diện phải hiển thị rõ:

- Đơn vị dữ liệu.
- Múi giờ.
- Điều kiện lọc.
- Trạng thái hồ sơ.
- Trạng thái lượt ký.
- Trạng thái tác vụ.

Thông báo lỗi phải giúp người dùng nhận biết vấn đề và hành động tiếp theo.

**Verification Criteria:**

- Trạng thái không gây nhầm lẫn.
- Đơn vị và múi giờ được thể hiện rõ.
- Bộ lọc có thể nhận biết.
- Thông báo lỗi có thông tin cần thiết.

**Verification Method:**

- Kiểm thử giao diện.
- Kiểm thử các trạng thái nghiệp vụ.
- Kiểm thử tình huống lỗi.
- Đánh giá khả năng sử dụng với người dùng thử nghiệm.

# 11. PLATFORM COMPATIBILITY AND MAINTAINABILITY

## SIG-NFR-PLAT-01 – Odoo 19 Compatibility

**Classification:** Mandatory  
**Source:** REF-05, REF-08

**Requirement:**

Custom add-on phải tuân theo kiến trúc và API phù hợp với Odoo 19.0.

Các phần mở rộng phải sử dụng cơ chế model/view inheritance, groups, ACL, Record Rules và ORM phù hợp.

Không áp dụng máy móc schema hoặc migration của framework khác vào PostgreSQL của Odoo.

**Verification Criteria:**

- Add-on khai báo dependencies phù hợp.
- Model và view được nạp đúng.
- Quyền được khai báo đầy đủ.
- Không sử dụng API không tương thích phiên bản.
- Có thể kiểm tra trạng thái cài đặt và nâng cấp.

**Verification Method:**

- Kiểm tra manifest và dependencies.
- Kiểm tra source code.
- Thử cài add-on trên môi trường Odoo 19.
- Thử upgrade trên database kiểm thử.
- Kiểm tra log và dữ liệu sau upgrade.

## SIG-NFR-PLAT-02 – PostgreSQL and Company Consistency

**Classification:** Mandatory  
**Source:** REF-05

**Requirement:**

Các model và dữ liệu custom phải tương thích với PostgreSQL và cơ chế ORM của Odoo.

Hệ thống phải kiểm tra các trường hợp liên quan đến company và currency.

**Verification Criteria:**

- Không vi phạm ràng buộc dữ liệu.
- Dữ liệu company được truy cập đúng phạm vi.
- Currency và cách làm tròn sử dụng theo cấu hình/chính sách của Odoo.
- Không phát sinh lỗi dữ liệu khi thao tác nhiều company.

**Verification Method:**

- Kiểm thử ORM.
- Kiểm thử hai company.
- Kiểm thử dữ liệu tiền tệ.
- Kiểm tra transaction và database constraints.

## SIG-NFR-PLAT-03 – Installation and Upgrade

**Classification:** Mandatory  
**Source:** REF-05, REF-11

**Requirement:**

Add-on phải được kiểm tra qua quy trình cài đặt mới và nâng cấp trên môi trường kiểm thử.

**Verification Criteria:**

- Có kết quả cài đặt mới.
- Có kết quả upgrade.
- Không phát sinh lỗi module loading.
- Các model, view và dữ liệu khai báo được nạp đúng.
- Các chức năng liên quan được kiểm tra lại sau upgrade.

**Verification Method:**

- Install test.
- Upgrade test.
- Kiểm tra log.
- Kiểm tra database và giao diện sau nâng cấp.

Chưa được khai báo thành công khi chưa có kết quả chạy thực tế.

# 12. AI SECURITY AND LOCAL DEPLOYMENT

Các yêu cầu trong phần này áp dụng bắt buộc theo AI_REQUIREMENTS_STANDARD.md.

## SIG-NFR-AI-01 – AI Prediction Lifecycle

**Classification:** Mandatory  
**Source:** REF-06 – SYS-01

**Requirement:**

Mỗi tác vụ AI phải quản lý vòng đời rõ ràng:

`requested → queued → running → proposed / abstained / failed → accepted / rejected / expired`

Hệ thống phải lưu snapshot đầu vào, hash, model version, người yêu cầu, quyền, output, nguồn và thời gian.

**Verification Criteria:**

- Mỗi tác vụ có trạng thái xác định.
- Kết quả AI có thể truy xuất.
- Đề xuất không thay đổi chứng từ gốc.
- Các trường hợp abstained và failed được phân biệt.

**Verification Method:**

- Kiểm thử từng trạng thái.
- Kiểm thử tác vụ không có kết quả.
- Kiểm tra dữ liệu provenance.
- Kiểm thử người dùng chấp nhận và từ chối.

## SIG-NFR-AI-02 – AI Authorization and Concurrency

**Classification:** Mandatory  
**Source:** REF-06 – SYS-02

**Requirement:**

Phải kiểm tra quyền tại ba thời điểm:

1. Khi tạo AI job.
2. Khi AI job thực thi.
3. Trước khi trả hoặc áp dụng kết quả.

Nếu ACL hoặc phiên bản nguồn thay đổi, kết quả cũ phải được xem xét hết hiệu lực.

Phải kiểm soát IDOR, truy cập chéo company, cache, export, nguồn bị thu hồi, xử lý đồng thời và retry sau timeout.

**Verification Criteria:**

- Không truy cập dữ liệu ngoài quyền.
- Job không công bố kết quả nếu quyền đã bị thu hồi.
- Không chấp nhận hai lần cùng một kết quả ngoài chủ đích.
- Không áp kết quả vào phiên bản nguồn khác.

**Verification Method:**

- Kiểm thử IDOR.
- Kiểm thử thay đổi quyền khi job đang chạy.
- Kiểm thử hai người cùng chấp nhận kết quả.
- Kiểm thử retry và nguồn đổi version.

## SIG-NFR-AI-03 – Explainability and Human Approval

**Classification:** Mandatory  
**Source:** REF-06 – SYS-03

**Requirement:**

Giao diện AI phải phân biệt dữ liệu gốc và nội dung đề xuất.

Kết quả phải thể hiện nguồn, thông tin confidence/uncertainty khi phù hợp, thông tin thiếu và khả năng chấp nhận hoặc từ chối.

AI không được tự thực hiện các hành động có tính quyết định nghiệp vụ như:

- Ký hợp đồng.
- Thay đổi quyền.
- Ghi sổ.
- Trả tiền.
- Công bố tài liệu.
- Thực hiện quyết định nghiệp vụ thay người có thẩm quyền.

**Verification Criteria:**

- Người dùng xem được dữ liệu nguồn.
- Người dùng phân biệt được nội dung gốc và đề xuất.
- Có thao tác chấp nhận/từ chối.
- Có khả năng lưu lý do override.
- AI không tự thực hiện các hành động bị cấm.

**Verification Method:**

- Kiểm thử UI.
- Kiểm thử quyền thực thi.
- Kiểm thử các trường hợp người dùng từ chối.
- Kiểm tra log và dữ liệu sau thao tác.

## SIG-NFR-AI-04 – AI Runtime Operations

**Classification:** Mandatory  
**Source:** REF-06 – SYS-04

**Requirement:**

Tách biệt đóng gói train và inference.

Model registry phải quản lý version và checksum.

Tác vụ dài phải sử dụng queue phù hợp, có timeout, trạng thái failed và retry chống trùng.

Phải đo queue wait, inference time, tài nguyên và throughput.

**Verification Criteria:**

- Có model version và checksum.
- Có cấu hình train/inference riêng.
- Có timeout và retry.
- Có failed state.
- Có kết quả đo tài nguyên.
- Có thể rollback checkpoint theo quy trình.

**Verification Method:**

- Kiểm thử 1 và 5 job đồng thời.
- Kiểm thử model server down.
- Kiểm thử timeout.
- Restart worker giữa quá trình.
- Kiểm thử OOM có kiểm soát.
- Kiểm thử rollback checkpoint.

## SIG-NFR-AI-05 – AI Integrated Test Coverage

**Classification:** Mandatory  
**Source:** REF-06 – SYS-05

**Requirement:**

Mỗi chức năng AI phải có ít nhất 30 tình huống kiểm tra nghiệp vụ tích hợp.

Bộ kiểm thử phải bao gồm:

- Happy path.
- Thiếu dữ liệu.
- Out-of-distribution/cold-start.
- Dữ liệu mâu thuẫn.
- Confidence thấp hoặc abstain.
- Người dùng không có quyền.
- Nguồn thay đổi version.
- Retry trùng.
- Model lỗi.
- Người dùng từ chối.

Hai tình huống khó riêng trong mô tả chức năng phải có test data và kết quả mong đợi.

**Verification Criteria:**

- Có tối thiểu 30 test case cho mỗi chức năng AI.
- Có dữ liệu đầu vào và expected result.
- Có kết quả thực thi.
- Có minh chứng và trạng thái từng test case.
- Có test riêng cho hai tình huống khó.

**Verification Method:**

- Kiểm tra test matrix.
- Thực thi test tích hợp.
- Đối chiếu expected và actual result.
- Kiểm tra báo cáo lỗi.

## SIG-NFR-AI-06 – Local-only AI Execution

**Classification:** Mandatory  
**Source:** REF-07 – LOCAL-01, REF-10

**Requirement:**

Toàn bộ thành phần AI của module phải được nhóm tự vận hành trên máy, Docker hoặc hạ tầng nội bộ được xác định.

Bao gồm:

- Inference models.
- Embedding.
- Reranking.
- OCR.
- Verifier.
- Model-based labeling.
- Training.
- Evaluation.

Không được sử dụng:

- Hosted AI APIs.
- Proxy đến vendor.
- Cloud fallback.
- Remote model judge.
- Telemetry gửi prompt/tài liệu.
- Tool hoặc web search từ luồng xử lý AI.

Việc tải model hoặc dependency chỉ được thực hiện ở bước chuẩn bị có kiểm soát, có license và checksum. Runtime không được âm thầm tải model hoặc dependency từ bên ngoài.

**Verification Criteria:**

- Có danh sách service AI nội bộ.
- Có chủ vận hành.
- Có image/model checksum.
- Có danh sách network được phép.
- Không gọi hosted AI API trong runtime.

**Verification Method:**

- Kiểm tra cấu hình service.
- Kiểm tra source code và dependencies.
- Kiểm tra endpoint thực tế.
- Kiểm tra network trace.

## SIG-NFR-AI-07 – Network Allowlist and Deny-Egress

**Classification:** Mandatory  
**Source:** REF-07 – LOCAL-02

**Requirement:**

Môi trường AI phải có:

1. HTTP destination allowlist theo service và port nội bộ.
2. Kiểm tra URL và redirect.
3. Runtime network deny-egress ra Internet.
4. Kiểm soát DNS, IPv4, IPv6 và proxy bên ngoài.
5. Tắt cloud mode và telemetry không được phép.
6. Kiểm soát remote-code và plugin chưa review.
7. Chặn truyền dữ liệu tài liệu qua dịch vụ bên ngoài.

Cấu hình `OLLAMA_NO_CLOUD` chỉ là một lớp bảo vệ, không thay thế firewall hoặc allowlist.

Tài liệu và prompt phải được coi là dữ liệu không tin cậy, không phải lệnh thực thi.

**Verification Criteria:**

- Endpoint ngoài allowlist bị chặn.
- Redirect từ nội bộ ra ngoài bị chặn.
- Runtime không thể truy cập Internet.
- Các service nội bộ được phép vẫn hoạt động.
- Container training/evaluation cũng không sử dụng API ngoài.

**Verification Method:**

- Kiểm tra network configuration.
- Kiểm tra firewall.
- Kiểm thử DNS và IP ngoài.
- Kiểm thử redirect.
- Kiểm tra proxy.
- Kiểm thử runtime khi Internet bị chặn.

## SIG-NFR-AI-08 – Local-only Verification Evidence

**Classification:** Mandatory  
**Source:** REF-07 – LOCAL-03

**Requirement:**

Phải có bằng chứng thực tế chứng minh hệ thống AI hoạt động trong môi trường không có Internet và không gọi API bên thứ ba.

**Verification Criteria:**

Các tình huống cần kiểm tra:

1. Runtime hoạt động khi Internet bị chặn và model đã chuẩn bị.
2. Endpoint vendor bị chặn.
3. Domain giả bị chặn.
4. IP bên ngoài bị chặn.
5. Redirect nội bộ ra ngoài bị chặn.
6. Timeout/retry/error không kích hoạt cloud fallback.
7. Có cấu hình allowlist, endpoint registry và dependency audit.
8. Có network trace và deny logs.
9. Log/metrics không chứa prompt, tài liệu hoặc secret ngoài phạm vi cho phép.

Unit test sử dụng HTTP fake không đủ để chứng minh network isolation.

**Verification Method:**

- Chạy runtime trong môi trường deny-egress.
- Thử các endpoint bị cấm.
- Thu thập network trace.
- Kiểm tra deny logs.
- Kiểm tra dependency và endpoint registry.
- Kiểm tra log và metrics.

# 13. OPEN ISSUES AND PENDING POLICIES

Các nội dung dưới đây chưa được tự động xác nhận trong phạm vi PMP-54.

| ID | Nội dung cần xác nhận | Trạng thái |
|---|---|---|
| OPEN-01 | Phương thức xác minh người ký | Pending |
| OPEN-02 | Chính sách thời hạn lời mời ký | Pending |
| OPEN-03 | Chính sách thu hồi và xử lý lượt ký đang chạy | Pending |
| OPEN-04 | Thời hạn lưu trữ chứng cứ | Pending |
| OPEN-05 | Yêu cầu pháp lý và nhà cung cấp chữ ký số | Pending |
| OPEN-06 | SLA và workload benchmark chính thức | Pending |
| OPEN-07 | Budget RAM/VRAM/CPU cho AI | Pending |
| OPEN-08 | Danh sách endpoint nội bộ được phép | Pending |
| OPEN-09 | Chính sách audit và quyền truy xuất lịch sử | Pending |
| OPEN-10 | Chính sách backup và phục hồi dữ liệu | Pending |

Các nội dung này phải được xác nhận bởi người có thẩm quyền hoặc thông qua quy trình G0 phù hợp.

Không sử dụng PMP-54 để tự quyết định các chính sách thuộc phạm vi G0.

# 14. NFR VERIFICATION MATRIX

| NFR ID | Requirement | Classification | Verification |
|---|---|---|---|
| SEC-01 | Server-side authorization | Mandatory | Security/RPC Test |
| SEC-02 | Access control and isolation | Mandatory | ACL/Record Rule Test |
| SEC-03 | Secret protection | Mandatory | Source/Config Audit |
| SEC-04 | HTTPS/TLS | Mandatory | TLS Test |
| DATA-01 | Document version integrity | Mandatory | Version/Checksum Test |
| DATA-02 | Evidence integrity | Mandatory | Data Integrity Test |
| DATA-03 | Concurrent modification | Mandatory | Concurrency Test |
| DATA-04 | Idempotency | Mandatory | Duplicate Request Test |
| DATA-05 | Transaction consistency | Mandatory | Rollback Test |
| PERF-01 | API response time | Proposed | Load Test |
| PERF-02 | AI resource monitoring | Mandatory | Benchmark/Metrics |
| REL-01 | Background job lifecycle | Mandatory | Job Lifecycle Test |
| REL-02 | Timeout and retry | Mandatory | Failure/Retry Test |
| REL-03 | Core business availability | Mandatory | AI Failure Test |
| AUDIT-01 | Business action audit | Proposed | Audit Test |
| AUDIT-02 | AI provenance | Mandatory | Provenance Test |
| UX-01 | Clear status and feedback | Mandatory | UI Test |
| PLAT-01 | Odoo 19 compatibility | Mandatory | Compatibility Test |
| PLAT-02 | PostgreSQL/company consistency | Mandatory | Database Test |
| PLAT-03 | Installation and upgrade | Mandatory | Install/Upgrade Test |
| AI-01 | AI lifecycle | Mandatory | Lifecycle Test |
| AI-02 | AI authorization/concurrency | Mandatory | Security Test |
| AI-03 | Human approval | Mandatory | UI/Workflow Test |
| AI-04 | AI runtime operations | Mandatory | Runtime Test |
| AI-05 | Integrated test coverage | Mandatory | Test Matrix |
| AI-06 | Local-only execution | Mandatory | Source/Network Audit |
| AI-07 | Allowlist/deny-egress | Mandatory | Network Test |
| AI-08 | Local-only evidence | Mandatory | Offline Integration Test |

Ghi chú: Các mã trong bảng rút gọn tương ứng với tiền tố `SIG-NFR-` ở từng yêu cầu.

# 15. REQUIREMENT TRACEABILITY MATRIX

| NFR Group | Source Requirement | Related Area | Verification |
|---|---|---|---|
| SEC | REQUIREMENTS.md §3, §8 | Actors, ACL, server authorization | Security Test |
| DATA | REQUIREMENTS.md §4, §8 | Version, checksum, evidence | Integrity Test |
| PERF | REQUIREMENTS.md §8 | API performance | Load Test |
| REL | REQUIREMENTS.md §8, AI_STANDARD SYS-04 | Background Jobs | Failure Test |
| AUDIT | REQUIREMENTS.md §8 | Business traceability | Audit Test |
| UX | REQUIREMENTS.md §8 | UI, timezone, filters, feedback | Usability Test |
| PLAT | REQUIREMENTS.md §14 | Odoo, PostgreSQL, ORM | Compatibility Test |
| AI | AI_REQUIREMENTS_STANDARD SYS-01..05 | Lifecycle, security, operations | Integration Test |
| AI-LOCAL | AI_REQUIREMENTS_STANDARD LOCAL-01..03 | Local deployment and network | Offline Network Test |

# 16. ACCEPTANCE CONDITIONS

Tài liệu PMP-54 chỉ được xem là hoàn thiện khi:

1. Các NFR có mã định danh rõ ràng.
2. Mỗi NFR có nguồn tham chiếu.
3. Mỗi NFR có phạm vi áp dụng.
4. Mỗi NFR có tiêu chí kiểm chứng.
5. Mỗi NFR có phương pháp kiểm thử.
6. Mandatory, Proposed và Pending được phân biệt.
7. Không có ngưỡng tự đặt hoặc SLA chưa được phê duyệt.
8. Có ma trận truy vết đến tài liệu nguồn.
9. Có reviewer kiểm tra và xác nhận.
10. Có liên kết Pull Request và Jira.

Việc hoàn thành tài liệu không đồng nghĩa hệ thống đã triển khai hoặc đã vượt qua các bài kiểm thử NFR.

# 17. CURRENT VERIFICATION STATUS

| Item | Status |
|---|---|
| NFR documentation | Draft |
| Source traceability | To be reviewed |
| Requirement classification | To be reviewed |
| NFR implementation | Not verified |
| Performance benchmark | Not measured |
| Security testing | Not executed |
| AI offline testing | Not executed |
| Reviewer approval | Pending |

Không khai báo bất kỳ bài kiểm thử nào là Passed khi chưa có kết quả thực tế.

# 18. CONCLUSION

Tài liệu này xác định các yêu cầu phi chức năng cho phân hệ Odoo Sign, bao gồm bảo mật, toàn vẹn dữ liệu, transaction, hiệu năng, xử lý nền, truy vết, khả năng sử dụng, tương thích nền tảng và bảo mật AI.

Các yêu cầu được xây dựng dựa trên tài liệu nguồn của dự án và tiêu chuẩn kỹ thuật chung.

Những nội dung chưa được phê duyệt tiếp tục được quản lý dưới dạng Proposed hoặc Pending.

Tài liệu sẽ được cập nhật theo feedback của reviewer và các quyết định được xác nhận trong quá trình phát triển.

---

# CHANGE LOG

| Version | Date | Author | Description |
|---|---|---|---|
| v0.1 | 24/12/2026 | Trần Đình Thành | Initial draft. Defined NFR groups, source traceability, verification criteria, AI security, local deployment and pending policies. |
