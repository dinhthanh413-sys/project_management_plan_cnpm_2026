# PMP-36 - Đặc tả yêu cầu SIG-UR-04

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
| --- | --- |
| Dự án | CNPM 2026 - Odoo ERP |
| Phân hệ | Sign |
| Mã nhiệm vụ | PMP-36 |
| Story | PMP-25 |
| Sprint | Sprint 2 |
| Người thực hiện | Trần Đình Thành |
| Reviewer | Nguyễn Huỳnh Thiên Phúc |
| Phiên bản | v0.1 |
| Ngày tạo | 20/12/2026 |
| Ngày cập nhật | 20/12/2026 |
| Ngày bắt đầu theo kế hoạch | 21/12/2026 |
| Deadline | 22/12/2026 |
| Trạng thái | Draft |
| Gate G0 | Pending |
| Business Requirement | SIG-BR-03 |
| User Requirement | SIG-UR-04 |
| Functional Requirement | SIG-FR-04 |
| Main Flow | SIG-MF-04 |
| Acceptance Criteria | SIG-AC-04 |
| Core Requirement | SIG-RQ-CORE-04 |

---

## 2. Mục tiêu tài liệu

### 2.1. Mục tiêu tổng quát

Đặc tả yêu cầu nghiệp vụ hoàn thành tuyến ký và lưu bộ chứng cứ của hệ thống Odoo Sign.

Tài liệu xác định các điều kiện để hồ sơ ký được hoàn tất, cách tổng hợp kết quả ký, thành phần bộ chứng cứ, yêu cầu kiểm tra tính toàn vẹn và quyền truy cập dữ liệu.

### 2.2. Mục tiêu cụ thể

- Xác định điều kiện hoàn thành tuyến ký.
- Kiểm tra tính hợp lệ của các quyết định ký.
- Kiểm soát các lượt ký bắt buộc và lượt ký còn lại.
- Xác định dữ liệu cần thiết để tạo file kết quả.
- Xác định thành phần bộ chứng cứ.
- Kiểm soát tính toàn vẹn của tài liệu và chứng cứ.
- Kiểm soát callback lặp và thao tác xử lý trùng.
- Xác định quyền tra cứu và tải bộ chứng cứ.
- Đặc tả các trường hợp ngoại lệ.
- Xây dựng khả năng truy vết giữa Business Rules, Main Flow, Functional Requirements và Acceptance Criteria.

### 2.3. Đầu ra mong đợi

- Business Rules Register.
- Main Flow Diagram của SIG-MF-04.
- Đặc tả Main Flow và Alternative Flow.
- Danh sách thành phần bộ chứng cứ.
- Đặc tả Input, Output và tham số.
- Functional Requirements.
- Acceptance Criteria.
- Requirements Traceability Matrix.
- Danh sách chính sách Pending G0.

---

## 3. Căn cứ và nguồn tham chiếu

### 3.1. Danh sách nguồn

| Mã nguồn | Tài liệu | Phạm vi sử dụng |
| --- | --- | --- |
| SRC-01 | REQUIREMENTS.md - Phân hệ Sign | Yêu cầu nghiệp vụ, dữ liệu, Main Flow, FR, AC và CORE |
| SRC-02 | CUSTOMIZATION_GUIDE.md | Nguyên tắc phát triển addon, phân quyền, transaction và kiểm thử |
| SRC-03 | REFERENCE_SOURCES.md | Nguồn tham khảo và giới hạn áp dụng |
| SRC-04 | Jira PMP-36 | Phạm vi nhiệm vụ và điều kiện nghiệm thu |
| SRC-05 | PMP-56-Business-Policy-G0.md | Business Rules và chính sách Pending G0 |
| SRC-06 | PMP-33-SIG-UR-01.md | Hồ sơ ký, phiên bản tài liệu và tuyến ký |
| SRC-07 | PMP-34-SIG-UR-02.md | Lời mời và xác minh danh tính |
| SRC-08 | PMP-35 - SIG-UR-03 | Quyết định ký và kết quả lượt ký |
| SRC-09 | PMP-37 - SIG-UR-05 | Từ chối, hết hạn và thu hồi |
| SRC-10 | PMP-40-Fit-Gap.md | Khả năng đáp ứng kỹ thuật của Odoo Community |

### 3.2. Các yêu cầu nguồn bắt buộc

| Mã yêu cầu | Nội dung phân tích |
| --- | --- |
| SIG-BR-03 | Business Requirement liên quan đến kết quả ký và chứng cứ |
| SIG-UR-04 | Hoàn thành tuyến ký và lưu bộ chứng cứ |
| SIG-FR-04 | Hỗ trợ hoàn thành tuyến và truy vết quyết định ký |
| SIG-MF-04 | Luồng hoàn thành tuyến và lưu bộ chứng cứ |
| SIG-AC-04 | Chỉ hồ sơ đủ các lượt bắt buộc mới được coi hoàn tất |
| SIG-RQ-CORE-04 | Kiểm soát quyết định ký, hash tài liệu kết quả và audit evidence |

### 3.3. Nguyên tắc sử dụng nguồn

REQUIREMENTS.md của phân hệ Sign là căn cứ nghiệp vụ chính.

Các tài liệu kỹ thuật và phần mềm tham khảo được sử dụng để đánh giá khả năng triển khai, không thay thế yêu cầu nghiệp vụ.

Các tài liệu nhiệm vụ liên quan chưa được nghiệm thu chỉ được sử dụng làm căn cứ tham khảo hoặc đầu vào dự kiến.

Các chính sách chưa được xác nhận phải giữ trạng thái Pending G0.

Không sử dụng tài liệu tham khảo để tự tuyên bố hệ thống có giá trị pháp lý hoặc đáp ứng tiêu chuẩn chứng thư số.

---

## 4. Phạm vi phân tích

### 4.1. Trong phạm vi

- Tiếp nhận kết quả lượt ký đã xác nhận.
- Kiểm tra tính hợp lệ của kết quả lượt ký.
- Kiểm tra người ký, hồ sơ và phiên bản tài liệu.
- Kiểm tra các lượt ký bắt buộc.
- Xác định điều kiện mở lượt ký tiếp theo.
- Xử lý trường hợp chờ các lượt ký song song.
- Tổng hợp quyết định ký.
- Tạo tài liệu kết quả.
- Tạo và lưu bộ chứng cứ.
- Kiểm tra tính toàn vẹn của dữ liệu.
- Kiểm soát callback lặp.
- Cập nhật trạng thái hồ sơ ký và hồ sơ nguồn.
- Tra cứu và tải bộ chứng cứ theo quyền.
- Xử lý ngoại lệ liên quan đến hoàn thành tuyến ký.

### 4.2. Ngoài phạm vi

- Chuẩn bị tài liệu và tuyến ký thuộc SIG-MF-01.
- Phát hành lời mời và xác minh danh tính thuộc SIG-MF-02.
- Thực hiện quyết định ký thuộc SIG-MF-03.
- Quy trình từ chối, hết hạn và thu hồi thuộc SIG-MF-05.
- Hai chức năng AI thuộc SIG-MF-06 và SIG-MF-07.
- Thiết kế chi tiết cơ sở dữ liệu và Python model.
- Triển khai addon và kiểm thử runtime.
- Tích hợp nhà cung cấp chữ ký số thực tế.
- Chứng nhận giá trị pháp lý của tài liệu kết quả.

### 4.3. Giới hạn phân tích

Tài liệu đặc tả yêu cầu nghiệp vụ, không xác nhận chức năng đã được lập trình hoặc kiểm thử thành công.

Phương án lưu trữ Documents, thuật toán kiểm tra tính toàn vẹn, thời hạn lưu trữ và cơ chế bảo vệ chứng cứ cần được đối chiếu với các yêu cầu kỹ thuật và chính sách đã xác nhận.

Các nội dung chưa có đủ căn cứ tiếp tục giữ Pending G0.

---

## 5. Thuật ngữ và định nghĩa

| Thuật ngữ | Định nghĩa |
| --- | --- |
| Signing Request | Hồ sơ chứa tài liệu, phiên bản và tuyến ký |
| Signing Route | Tuyến ký gồm các lượt ký được xác định |
| Signing Step | Một lượt ký trong tuyến |
| Required Signing Step | Lượt ký bắt buộc phải hoàn thành theo chính sách |
| Signer Decision | Quyết định của người ký trên phiên bản tài liệu xác định |
| Sequential Signing | Ký theo thứ tự tuần tự |
| Parallel Signing | Các lượt ký được phép thực hiện song song theo chính sách |
| Final Document | Tài liệu kết quả được tạo từ hồ sơ ký |
| Evidence Package | Bộ dữ liệu và tài liệu phục vụ truy vết quá trình ký |
| Audit Trail | Lịch sử sự kiện và thao tác liên quan đến hồ sơ |
| Document Hash | Giá trị băm dùng để kiểm tra tính toàn vẹn của tài liệu |
| Callback | Thông báo kết quả từ thành phần xử lý liên quan |
| Idempotency | Khả năng xử lý yêu cầu lặp mà không tạo hiệu ứng nghiệp vụ trùng |
| Completed | Trạng thái hồ sơ đã đáp ứng điều kiện hoàn thành |
| Source Record | Hồ sơ nghiệp vụ nguồn liên kết với hồ sơ ký |
| Pending G0 | Chính sách hoặc quyết định chưa được xác nhận |

---

## 6. Tác nhân và trách nhiệm

### 6.1. Danh sách tác nhân

| Mã tác nhân | Tác nhân | Vai trò |
| --- | --- | --- |
| ACT-04-01 | Hệ thống | Kiểm tra kết quả ký, điều kiện hoàn thành, tạo và lưu chứng cứ |
| ACT-04-02 | Quản lý hồ sơ | Theo dõi trạng thái, quản lý và tra cứu chứng cứ theo quyền |
| ACT-04-03 | Người khởi tạo | Theo dõi kết quả hồ sơ ký trong phạm vi được cấp quyền |
| ACT-04-04 | Người ký hoặc người duyệt | Cung cấp quyết định ký thông qua SIG-MF-03 |
| ACT-04-05 | Hồ sơ nguồn hoặc phân hệ liên quan | Tiếp nhận trạng thái và tham chiếu kết quả theo hợp đồng tích hợp |

### 6.2. Trách nhiệm của hệ thống

- Kiểm tra kết quả lượt ký tại máy chủ.
- Kiểm tra hồ sơ, phiên bản và trạng thái hiện tại.
- Xác định các lượt ký bắt buộc còn lại.
- Mở lượt tiếp theo hoặc chờ theo chính sách tuyến ký.
- Ngăn hoàn tất khi chưa đủ điều kiện.
- Tổng hợp tài liệu kết quả và chứng cứ.
- Kiểm soát thao tác xử lý trùng.
- Cập nhật trạng thái và liên kết hồ sơ nguồn.
- Kiểm tra quyền tra cứu và tải dữ liệu.

### 6.3. Nguyên tắc phân quyền

Mọi thao tác truy cập, tải tài liệu, xuất bộ chứng cứ hoặc xử lý nền phải được kiểm tra quyền tại máy chủ.

Việc biết mã hồ sơ, mã chứng cứ hoặc đường dẫn tải file không đồng nghĩa với việc được cấp quyền truy cập.

Phạm vi quyền cụ thể của từng nhóm người dùng phải được xác nhận theo chính sách nghiệp vụ và thiết kế phân quyền.

---

## 7. Business Requirement và User Requirement

### 7.1. Business Requirement - SIG-BR-03

Hệ thống cần hỗ trợ quản lý kết quả ký và lưu trữ chứng cứ để phục vụ theo dõi, tra cứu và kiểm tra quá trình xử lý hồ sơ.

Đối với phạm vi PMP-36, yêu cầu nghiệp vụ được phân tích thành các mục tiêu:

- Hoàn thành hồ sơ đúng điều kiện nghiệp vụ.
- Truy vết được các quyết định ký.
- Kiểm tra được tính toàn vẹn của tài liệu kết quả.
- Lưu trữ và tra cứu chứng cứ theo quyền.
- Duy trì liên kết giữa hồ sơ ký và hồ sơ nguồn.

Nội dung trên là diễn giải phạm vi SIG-BR-03 phục vụ PMP-36, không thay thế nguyên văn yêu cầu nghiệp vụ nguồn.

### 7.2. User Requirement - SIG-UR-04

Với vai trò quản lý hồ sơ, người dùng cần hệ thống xác định chính xác thời điểm hoàn thành tuyến ký, tổng hợp kết quả và lưu bộ chứng cứ để có thể tra cứu quá trình ký theo quyền được cấp.

### 7.3. Functional Requirement nguồn - SIG-FR-04

Hệ thống phải hỗ trợ hoàn thành tuyến và lưu bộ chứng cứ. Hồ sơ hoàn tất truy được toàn bộ quyết định ký.

### 7.4. Kết quả nghiệp vụ mong đợi

- Hồ sơ chỉ hoàn tất khi đáp ứng đầy đủ điều kiện.
- Các lượt ký và quyết định ký được truy vết.
- Tài liệu kết quả gắn đúng hồ sơ và phiên bản.
- Bộ chứng cứ được lưu trữ và liên kết đúng đối tượng.
- Không tạo chứng cứ trùng do callback lặp.
- Người có quyền có thể tra cứu và tải bộ chứng cứ.
- Có khả năng kiểm tra hash tài liệu kết quả.
- Hồ sơ nguồn nhận được trạng thái tương ứng.
- Các trường hợp không đủ điều kiện được xử lý và ghi nhận rõ ràng.

## 8. Business Rules Register

### 8.1. Mục đích

Business Rules Register xác định các quy tắc nghiệp vụ cần tuân thủ trong quá trình kiểm tra kết quả lượt ký, hoàn thành tuyến ký, tạo tài liệu kết quả và lưu bộ chứng cứ.

Các quy tắc được xây dựng dựa trên SIG-FR-04, SIG-MF-04, SIG-AC-04, SIG-RQ-CORE-04 và các yêu cầu liên quan trong tài liệu REQUIREMENTS.md.

Mỗi Business Rule có mã định danh riêng để phục vụ truy vết đến Main Flow, Alternative Flow, Functional Requirements và Acceptance Criteria.

### 8.2. Quy ước trạng thái

| Trạng thái | Ý nghĩa |
| --- | --- |
| Specified | Quy tắc đã được đặc tả dựa trên yêu cầu nguồn |
| Pending G0 | Quy tắc hoặc tham số chính sách cần được xác nhận tại Gate G0 |

Trạng thái Specified không đồng nghĩa với việc quy tắc đã được lập trình, kiểm thử hoặc nghiệm thu.

### 8.3. Danh sách Business Rules

| Mã Business Rule | Nội dung quy tắc nghiệp vụ | Căn cứ nguồn | Trạng thái |
| --- | --- | --- | --- |
| SIG-BRR-04-01 | Hệ thống chỉ tiếp nhận kết quả lượt ký đã được xác nhận để xử lý hoàn thành tuyến ký. Kết quả chưa xác nhận không được coi là quyết định ký thành công. | SRC-01, mục 6, SIG-MF-03, SIG-MF-04 | Specified |
| SIG-BRR-04-02 | Kết quả lượt ký phải gắn đúng hồ sơ, người ký, lượt ký và phiên bản tài liệu tương ứng. | SRC-01, mục 4, SIG-FR-03 | Specified |
| SIG-BRR-04-03 | Hệ thống phải kiểm tra tính hợp lệ của kết quả lượt ký tại máy chủ trước khi sử dụng kết quả đó để cập nhật tiến độ tuyến ký. | SRC-01, mục 3, SIG-MF-04 | Specified |
| SIG-BRR-04-04 | Kết quả ký của phiên bản tài liệu cũ không được áp dụng cho phiên bản mới hoặc hồ sơ thay thế. | SRC-01, mục 5, SIG-MF-05 | Specified |
| SIG-BRR-04-05 | Hệ thống phải xác định các lượt ký bắt buộc còn lại dựa trên tuyến ký và chính sách nghiệp vụ đã được xác nhận. | SRC-01, SIG-MF-04, SIG-AC-04 | Specified |
| SIG-BRR-04-06 | Hồ sơ chưa hoàn thành đầy đủ các lượt ký bắt buộc không được chuyển sang trạng thái Completed. | SRC-01, SIG-AC-04, SIG-RQ-CORE-04 | Specified |
| SIG-BRR-04-07 | Khi còn lượt ký tuần tự, hệ thống chỉ được mở lượt tiếp theo phù hợp với thứ tự và điều kiện của tuyến ký. | SRC-01, SIG-MF-04, mục 12 | Specified |
| SIG-BRR-04-08 | Khi có các lượt ký song song, hệ thống phải chờ các lượt bắt buộc liên quan hoàn thành theo chính sách trước khi chuyển sang giai đoạn tiếp theo. | SRC-01, SIG-MF-04 | Specified |
| SIG-BRR-04-09 | Khi có người ký từ chối, hồ sơ không được chuyển sang Completed. Các quyết định đã xảy ra phải được bảo toàn và xử lý theo SIG-MF-05. | SRC-01, SIG-MF-05, SIG-RQ-CORE-04 | Specified |
| SIG-BRR-04-10 | Hệ thống chỉ được tạo tài liệu kết quả phục vụ hoàn tất hồ sơ khi tuyến ký đáp ứng đầy đủ điều kiện nghiệp vụ. | SRC-01, SIG-MF-04, SIG-RQ-CORE-04 | Specified |
| SIG-BRR-04-11 | Tài liệu kết quả phải được lưu thành file kết quả mới, không ghi đè hoặc làm thay đổi file gốc của hồ sơ đang ký. | SRC-01, mục 5, mục 7 | Specified |
| SIG-BRR-04-12 | Bộ chứng cứ phải lưu được phiên bản tài liệu, các quyết định ký, thời điểm, kết quả xác minh và tham chiếu file kết quả. | SRC-01, mục 4, SIG-RQ-CORE-04 | Specified |
| SIG-BRR-04-13 | Tài liệu kết quả phải có giá trị hash để phục vụ kiểm tra tính toàn vẹn. Hash phải gắn đúng file kết quả và có khả năng kiểm tra lại. | SRC-01, SIG-RQ-CORE-04 | Specified |
| SIG-BRR-04-14 | Hồ sơ chỉ được chuyển sang Completed khi đủ các lượt ký bắt buộc, có tài liệu kết quả và bộ chứng cứ đáp ứng yêu cầu. | SRC-01, SIG-FR-04, SIG-AC-04, SIG-RQ-CORE-04 | Specified |
| SIG-BRR-04-15 | Callback hoặc yêu cầu xử lý lặp không được tạo thêm quyết định ký, nhân đôi chứng cứ hoặc gửi lại lượt ký tiếp theo. | SRC-01, SIG-MF-04, mục 8 | Specified |
| SIG-BRR-04-16 | Khi nhiều tác vụ cùng xử lý một hồ sơ, hệ thống phải kiểm tra phiên bản và trạng thái hiện tại để tránh ghi đè thay đổi đồng thời hoặc tạo kết quả nghiệp vụ trùng. | SRC-01, mục 4, mục 8; CUSTOMIZATION.md, mục 3 | Specified |
| SIG-BRR-04-17 | Khi quá trình tạo hoặc lưu tài liệu kết quả và bộ chứng cứ thất bại, hệ thống không được đánh dấu Completed khi điều kiện hoàn thành chưa được đáp ứng. | SRC-01, SIG-RQ-CORE-04, mục 8 | Specified |
| SIG-BRR-04-18 | Các lỗi xử lý, xung đột trạng thái và kết quả tích hợp chưa xác nhận phải được ghi nhận để phục vụ đối soát. Không được tự coi kết quả chưa xác nhận là thành công. | SRC-01, mục 7, mục 8 | Specified |
| SIG-BRR-04-19 | Tài liệu kết quả và bộ chứng cứ phải được lưu trữ với liên kết truy vết đến hồ sơ ký và phiên bản tương ứng. Đích lưu trữ theo yêu cầu nguồn là Documents; phương án triển khai thực tế cần được xác nhận tại G0. | SRC-01, SIG-MF-04, mục 7 | Specified |
| SIG-BRR-04-20 | Trạng thái và kết quả trả về hồ sơ nguồn phải gắn đúng mã hồ sơ nguồn, mã yêu cầu hoặc sự kiện và phiên bản dữ liệu. Bên nhận phải kiểm soát xử lý trùng. | SRC-01, mục 7 | Specified |
| SIG-BRR-04-21 | Mọi thao tác tra cứu, tải hoặc xuất tài liệu kết quả và bộ chứng cứ phải được kiểm tra quyền tại máy chủ, kể cả truy cập qua URL trực tiếp, RPC và tác vụ nền. | SRC-01, mục 3, mục 8, SIG-RQ-CORE-04 | Specified |
| SIG-BRR-04-22 | Các thao tác nhạy cảm phải lưu được người thực hiện, thời điểm, trạng thái trước và sau, lý do thay đổi và liên kết đến hồ sơ tương ứng. | SRC-01, mục 4, mục 8 | Specified |
| SIG-BRR-04-23 | Hệ thống không được tự tuyên bố tài liệu kết quả hoặc bộ chứng cứ đáp ứng chứng thư số, chữ ký số pháp lý hoặc có giá trị pháp lý tương đương khi chưa có cơ chế và căn cứ xác minh phù hợp. | SRC-01, mục 5, SIG-RQ-CORE-04 | Specified |
| SIG-BRR-04-24 | Chính sách lưu trữ, thời hạn lưu giữ, cơ chế ghi nối tiếp, bảo vệ tính bất biến, quyền khai thác chứng cứ và xử lý lỗi tích hợp phải được xác nhận trước khi triển khai theo phạm vi tương ứng. | SRC-01, mục 4, mục 7, mục 8; SRC-05 | Pending G0 |

### 8.4. Phân nhóm Business Rules

| Nhóm | Phạm vi | Business Rules |
| --- | --- | --- |
| GRP-04-01 | Kiểm tra kết quả lượt ký | SIG-BRR-04-01 đến SIG-BRR-04-04 |
| GRP-04-02 | Điều kiện hoàn thành tuyến ký | SIG-BRR-04-05 đến SIG-BRR-04-09 |
| GRP-04-03 | Tài liệu kết quả và bộ chứng cứ | SIG-BRR-04-10 đến SIG-BRR-04-14 |
| GRP-04-04 | Kiểm soát xử lý trùng và lỗi | SIG-BRR-04-15 đến SIG-BRR-04-18 |
| GRP-04-05 | Lưu trữ, tích hợp và phân quyền | SIG-BRR-04-19 đến SIG-BRR-04-22 |
| GRP-04-06 | Giới hạn nghiệp vụ và chính sách | SIG-BRR-04-23 đến SIG-BRR-04-24 |

### 8.5. Các điều kiện nghiệp vụ trọng tâm

#### 8.5.1. Điều kiện hoàn thành tuyến ký

Hồ sơ chỉ được chuyển sang Completed khi đồng thời đáp ứng các điều kiện sau:

- Hồ sơ và phiên bản tài liệu còn hợp lệ.
- Trạng thái hồ sơ cho phép hoàn thành.
- Các quyết định ký được xác nhận và gắn đúng người ký, lượt ký và phiên bản.
- Tất cả lượt ký bắt buộc đã hoàn thành.
- Không tồn tại quyết định từ chối làm mất điều kiện hoàn thành.
- Tài liệu kết quả đã được tạo và lưu thành công.
- Bộ chứng cứ đáp ứng các thành phần bắt buộc.
- Hash tài liệu kết quả có thể được kiểm tra.
- Không có xung đột trạng thái làm mất hiệu lực của quá trình hoàn thành.

Business Rules liên quan: SIG-BRR-04-01 đến SIG-BRR-04-14, SIG-BRR-04-16 và SIG-BRR-04-17.

#### 8.5.2. Điều kiện kiểm soát xử lý trùng

Khi tiếp nhận lại cùng một kết quả lượt ký hoặc sự kiện nghiệp vụ, hệ thống phải bảo đảm:

- Không tạo thêm quyết định ký cho cùng một lượt.
- Không gửi lại lượt ký tiếp theo do sự kiện lặp.
- Không tạo thêm tài liệu kết quả trùng cho cùng lần hoàn thành.
- Không nhân đôi bộ chứng cứ của cùng sự kiện nghiệp vụ.
- Không chuyển trạng thái hồ sơ trái với trạng thái hiện tại.
- Không tạo hiệu ứng tích hợp trùng tại hồ sơ nguồn.

Business Rules liên quan: SIG-BRR-04-15, SIG-BRR-04-16 và SIG-BRR-04-20.

#### 8.5.3. Điều kiện bảo toàn tài liệu và chứng cứ

- File gốc phải được bảo toàn.
- File kết quả phải được liên kết với đúng hồ sơ và phiên bản.
- Các quyết định ký đã xác nhận phải có khả năng truy vết.
- Hash tài liệu kết quả phải có khả năng kiểm tra lại.
- Các thay đổi và thao tác nhạy cảm phải được ghi nhận.
- Cơ chế bảo vệ tính bất biến phải tuân thủ chính sách đã xác nhận.
- Không đưa mật khẩu, token hoặc khóa tích hợp vào bộ chứng cứ xuất cho người dùng.

Business Rules liên quan: SIG-BRR-04-11, SIG-BRR-04-12, SIG-BRR-04-13, SIG-BRR-04-21, SIG-BRR-04-22 và SIG-BRR-04-24.

### 8.6. Đối chiếu chính sách PMP-56

| Nhóm chính sách | Business Rules liên quan | Trạng thái xác nhận |
| --- | --- | --- |
| Thứ tự ký tuần tự và song song | SIG-BRR-04-05, 07, 08 | Pending G0 |
| Điều kiện hoàn thành hồ sơ | SIG-BRR-04-06, 09, 14 | Quy tắc nguồn đã xác định; chi tiết chính sách cần đối chiếu |
| Thành phần và thời hạn lưu chứng cứ | SIG-BRR-04-12, 19, 24 | Pending G0 |
| Kiểm tra hash và bảo vệ tính toàn vẹn | SIG-BRR-04-11, 13, 24 | Pending G0 đối với phương án kỹ thuật |
| Xử lý đồng thời và chống trùng | SIG-BRR-04-15, 16, 20 | Pending G0 đối với phương án kỹ thuật |
| Xử lý lỗi và đối soát tích hợp | SIG-BRR-04-17, 18, 20 | Pending G0 |
| Quyền tra cứu và tải chứng cứ | SIG-BRR-04-21, 24 | Pending G0 đối với ma trận quyền cụ thể |
| Loại ký và giới hạn pháp lý | SIG-BRR-04-23 | Pending G0 đối với phương thức ký và căn cứ xác minh |
| Phương án Native hoặc Custom | SIG-BRR-04-19, 24 | Pending G0 |

Các mã Decision Log và Business Rules cấp dự án
được đối chiếu chi tiết tại mục 16.

Trạng thái chính sách tiếp tục giữ Pending G0
cho đến khi có căn cứ xác nhận.

Không tự gán mã chính sách hoặc chuyển trạng thái Pending thành Confirmed khi chưa có căn cứ xác nhận.

### 8.7. Tổng hợp Business Rules Register

| Nội dung | Số lượng |
| --- | --- |
| Tổng số Business Rules | 24 |
| Số nhóm Business Rules | 6 |
| Business Rules có trạng thái Specified | 23 |
| Business Rules có trạng thái Pending G0 | 1 |

Các Business Rules có trạng thái Specified vẫn có thể phụ thuộc vào tham số hoặc phương án triển khai chưa được xác nhận tại G0.

Business Rules Register là căn cứ để xây dựng Main Flow, Alternative Flow, Functional Requirements, Acceptance Criteria và Requirements Traceability Matrix tại các mục tiếp theo.

## 9. Đặc tả dữ liệu nghiệp vụ

### 9.1. Các đối tượng dữ liệu

| Mã | Đối tượng | Nội dung quản lý |
| --- | --- | --- |
| DAT-04-01 | Signing Request | Hồ sơ ký, phiên bản, trạng thái và hồ sơ nguồn |
| DAT-04-02 | Original Document | Tài liệu gốc, phiên bản và checksum |
| DAT-04-03 | Signing Step | Người ký, vai trò, thứ tự và trạng thái lượt ký |
| DAT-04-04 | Signer Decision | Quyết định ký, thời điểm và kết quả xác minh |
| DAT-04-05 | Final Document | File kết quả, phiên bản và hash |
| DAT-04-06 | Evidence Package | Bộ chứng cứ liên kết với hồ sơ ký |
| DAT-04-07 | Audit Event | Lịch sử sự kiện và thao tác nghiệp vụ |
| DAT-04-08 | Integration Event | Sự kiện trao đổi kết quả với phân hệ liên quan |

Các đối tượng trên được xác định ở mức yêu cầu nghiệp vụ, không phải tên model hoặc bảng cơ sở dữ liệu chính thức của Odoo.

### 9.2. Dữ liệu đầu vào - Input

| Mã | Tham số đề xuất | Kiểu logic | Bắt buộc | Mô tả |
| --- | --- | --- | --- | --- |
| IN-04-01 | request_id | Identifier | Có | Mã hồ sơ ký |
| IN-04-02 | request_version | Version | Có | Phiên bản hồ sơ dùng để kiểm tra thay đổi đồng thời |
| IN-04-03 | document_id | Identifier | Có | Tham chiếu tài liệu gốc |
| IN-04-04 | document_version | Version | Có | Phiên bản tài liệu được gửi ký |
| IN-04-05 | original_checksum | String | Có | Checksum tài liệu gốc |
| IN-04-06 | signing_step_id | Identifier | Có | Mã lượt ký vừa hoàn thành |
| IN-04-07 | signer_id | Identifier | Có | Tham chiếu danh tính người ký |
| IN-04-08 | signer_decision | Enumeration | Có | Quyết định ký đã được ghi nhận |
| IN-04-09 | decision_time | Datetime | Có | Thời điểm quyết định ký |
| IN-04-10 | verification_result | Object | Có | Kết quả xác minh của lượt ký |
| IN-04-11 | event_id | Identifier | Có | Mã sự kiện dùng để kiểm soát xử lý trùng |
| IN-04-12 | signing_route | Collection | Có | Danh sách lượt ký và điều kiện hoàn thành |
| IN-04-13 | source_record_ref | Reference | Có điều kiện | Tham chiếu hồ sơ nguồn khi có tích hợp |
| IN-04-14 | actor_context | Object | Có | Ngữ cảnh tác nhân và phạm vi quyền xử lý |
| IN-04-15 | company_context | Reference | Có điều kiện | Phạm vi công ty theo mô hình phân quyền |

Dữ liệu đầu vào phải được kiểm tra với dữ liệu có thẩm quyền tại máy chủ.

Không sử dụng trực tiếp trạng thái hoặc kết quả xác minh do phía giao diện gửi lên để quyết định hoàn thành hồ sơ.

### 9.3. Dữ liệu đầu ra - Output

| Mã | Tham số đề xuất | Kiểu logic | Điều kiện xuất hiện |
| --- | --- | --- | --- |
| OUT-04-01 | request_id | Identifier | Mọi kết quả xử lý |
| OUT-04-02 | request_state | Enumeration | Mọi kết quả xử lý |
| OUT-04-03 | processing_result | Enumeration | Mọi kết quả xử lý |
| OUT-04-04 | remaining_required_steps | Collection | Khi đánh giá tuyến ký |
| OUT-04-05 | next_step_refs | Collection | Khi có lượt tiếp theo được mở |
| OUT-04-06 | final_document_ref | Reference | Khi đã tạo file kết quả hợp lệ |
| OUT-04-07 | final_document_hash | String | Khi đã tạo file kết quả hợp lệ |
| OUT-04-08 | evidence_package_ref | Reference | Khi đã lưu bộ chứng cứ |
| OUT-04-09 | audit_event_ref | Reference | Khi có sự kiện cần ghi nhận |
| OUT-04-10 | integration_status | Enumeration | Khi có tích hợp hồ sơ nguồn |
| OUT-04-11 | error_code | String | Khi phát sinh lỗi |
| OUT-04-12 | error_message | String | Khi phát sinh lỗi hoặc cần đối soát |

Các tên tham số và kiểu dữ liệu trên là đặc tả logic đề xuất.

Thiết kế field, model, constraint và API cụ thể sẽ được xác định trong giai đoạn Software Design.

### 9.4. Ràng buộc dữ liệu

- Hồ sơ ký phải tham chiếu đúng tài liệu và phiên bản được gửi ký.
- Quyết định ký phải liên kết đúng lượt ký và người ký.
- Kết quả xác minh phải tương ứng với quyết định ký.
- File gốc không được ghi đè bởi file kết quả.
- Hash phải được tính từ nội dung file tương ứng.
- Mã sự kiện phải hỗ trợ nhận diện xử lý lặp.
- Không tạo thêm hiệu ứng nghiệp vụ cho cùng sự kiện đã xử lý thành công.
- Các cập nhật trạng thái phải kiểm tra phiên bản hồ sơ hiện tại.
- Các dữ liệu nhạy cảm phải được kiểm soát quyền truy cập.
- Không lưu mật khẩu, token hoặc khóa tích hợp trong bộ chứng cứ xuất cho người dùng.

### 9.5. Trạng thái hồ sơ ký

| Trạng thái | Ý nghĩa |
| --- | --- |
| Draft | Hồ sơ đang được chuẩn bị |
| Waiting | Hồ sơ đang chờ thực hiện lượt ký |
| Signing | Hồ sơ đang trong quá trình ký |
| Completed | Hồ sơ đã đáp ứng đầy đủ điều kiện hoàn thành |
| Rejected | Hồ sơ kết thúc do quyết định từ chối |
| Expired | Hồ sơ kết thúc do hết hạn |
| Revoked | Hồ sơ đã bị thu hồi |

SIG-MF-04 không tự thay đổi hồ sơ Rejected, Expired hoặc Revoked thành Completed.

Việc xử lý các trạng thái kết thúc bất thường thuộc phạm vi SIG-MF-05.

### 9.6. Trạng thái xử lý sự kiện đề xuất

| Trạng thái logic | Ý nghĩa |
| --- | --- |
| Processed | Sự kiện đã được xử lý thành công |
| Duplicate | Sự kiện đã được xử lý trước đó |
| Pending | Chưa đủ điều kiện xử lý hoặc đang chờ xác nhận |
| Failed | Xử lý thất bại |
| Conflict | Có xung đột phiên bản hoặc trạng thái |

Các trạng thái xử lý sự kiện không phải trạng thái vòng đời của hồ sơ ký.

Tên và cơ chế lưu trạng thái xử lý sẽ được xác định trong thiết kế kỹ thuật.

## 10. Main Flow - SIG-MF-04

### 10.1. Thông tin Main Flow

| Thuộc tính | Nội dung |
| --- | --- |
| Mã Main Flow | SIG-MF-04 |
| Tên Main Flow | Hoàn thành tuyến và lưu bộ chứng cứ |
| Business Requirement | SIG-BR-03 |
| User Requirement | SIG-UR-04 |
| Functional Requirement | SIG-FR-04 |
| Acceptance Criteria | SIG-AC-04 |
| Core Requirement | SIG-RQ-CORE-04 |
| Tác nhân chính | Hệ thống, Quản lý hồ sơ |
| Kích hoạt | Một lượt ký hoàn tất |
| Luồng đầu vào | SIG-MF-03 |
| Luồng ngoại lệ liên quan | SIG-MF-05 |
| Nguồn | REQUIREMENTS.md, mục 6 |

### 10.2. Tiền điều kiện - Preconditions

| Mã | Điều kiện |
| --- | --- |
| PRE-04-01 | Có lượt ký đã xác nhận theo SIG-MF-03 |
| PRE-04-02 | Hồ sơ ký và phiên bản tài liệu tương ứng tồn tại |
| PRE-04-03 | Tuyến ký và các lượt bắt buộc đã được xác định |
| PRE-04-04 | Hệ thống có ngữ cảnh quyền phù hợp để xử lý kết quả |

Các điều kiện PRE-04-02 đến PRE-04-04 là nội dung phân rã bổ sung nhằm bảo đảm việc xử lý đáp ứng các yêu cầu nguồn.

### 10.3. Main Flow Diagram

![SIG-MF-04 - Hoàn thành tuyến và lưu bộ chứng cứ](diagrams/PMP-36-SIG-MF-04.svg)

File nguồn sơ đồ:

[Draw.io - SIG-MF-04](diagrams/PMP-36-SIG-MF-04.drawio)

Sơ đồ SIG-MF-04 đã được xây dựng bằng Draw.io và xuất SVG. Các bước S01–S05 và các nhánh xử lý được mô tả chi tiết tại Mục 10 và Mục 11. Sơ đồ đang chờ reviewer xác nhận tính nhất quán với đặc tả.

### 10.4. Đặc tả Main Flow

| Bước | Tác nhân | Hoạt động | Kết quả mong đợi | BRR liên quan |
| --- | --- | --- | --- | --- |
| S01 | Hệ thống | Xác minh kết quả lượt vừa nhận | Kết quả hợp lệ được sử dụng để đánh giá tuyến ký; kết quả lỗi, trùng hoặc xung đột được xử lý riêng | BRR-04-01 đến 04, 15, 16 |
| S02 | Hệ thống | Kiểm tra các lượt còn bắt buộc | Xác định các lượt chưa hoàn thành và điều kiện tiếp tục | BRR-04-05, 06, 09 |
| S03 | Hệ thống | Mở lượt tiếp theo hoặc chờ các nhánh song song | Lượt tiếp theo được mở đúng điều kiện hoặc hồ sơ tiếp tục chờ | BRR-04-07, 08, 15 |
| S04 | Hệ thống | Khi đủ điều kiện, tạo file kết quả và bộ chứng cứ | Tài liệu kết quả, hash và bộ chứng cứ được tổng hợp | BRR-04-10 đến 18 |
| S05 | Hệ thống | Lưu tại Documents và trả trạng thái cho hồ sơ nguồn | Kết quả được lưu, trạng thái được cập nhật đúng điều kiện và có khả năng đối soát | BRR-04-14, 17 đến 24 |

Trong các bảng truy vết, BRR-04-XX là dạng viết tắt của SIG-BRR-04-XX.

### 10.5. Mô tả chi tiết từng bước

#### 10.5.1. S01 - Xác minh kết quả lượt vừa nhận

Input:

- Mã hồ sơ ký.
- Phiên bản hồ sơ và tài liệu.
- Mã lượt ký.
- Danh tính người ký.
- Quyết định ký.
- Thời điểm quyết định.
- Kết quả xác minh.
- Mã sự kiện.

Xử lý:

1. Xác định hồ sơ và lượt ký tương ứng.
2. Kiểm tra ngữ cảnh quyền xử lý.
3. Kiểm tra kết quả quyết định ký đã xác nhận.
4. Đối chiếu người ký, lượt ký và phiên bản tài liệu.
5. Kiểm tra mã sự kiện và kết quả xử lý trước đó.
6. Kiểm tra trạng thái và phiên bản hiện tại của hồ sơ.
7. Phân loại kết quả hợp lệ, trùng, lỗi hoặc xung đột.

Output:

- Kết quả xác minh lượt ký.
- Tham chiếu quyết định ký hợp lệ.
- Trạng thái xử lý sự kiện.

Điều hướng:

- Kết quả ký hợp lệ: chuyển S02.
- Kết quả không hợp lệ: xử lý AF-04-01.
- Phiên bản không phù hợp: xử lý AF-04-02.
- Callback lặp: xử lý AF-04-03.
- Có quyết định từ chối: xử lý AF-04-06.
- Xung đột trạng thái: xử lý AF-04-07.
- Không đủ quyền: xử lý AF-04-11.

#### 10.5.2. S02 - Kiểm tra các lượt còn bắt buộc

Input:

- Hồ sơ ký hợp lệ.
- Tuyến ký.
- Danh sách lượt ký.
- Các quyết định đã xác nhận.
- Chính sách hoàn thành tuyến ký.

Xử lý:

1. Xác định các lượt ký bắt buộc.
2. Đối chiếu trạng thái của từng lượt ký.
3. Kiểm tra có quyết định từ chối hay không.
4. Xác định các lượt còn thiếu.
5. Kiểm tra điều kiện thứ tự và nhóm ký.
6. Đánh giá điều kiện hoàn thành tuyến.

Output:

- Danh sách lượt ký còn bắt buộc.
- Kết quả đánh giá điều kiện hoàn thành.

Điều hướng:

- Còn lượt ký bắt buộc: chuyển S03.
- Đã đủ lượt ký và đáp ứng điều kiện: chuyển S04.
- Có quyết định từ chối: xử lý AF-04-06.
- Hồ sơ không còn hiệu lực: xử lý AF-04-07.

#### 10.5.3. S03 - Mở lượt tiếp theo hoặc chờ các nhánh song song

Input:

- Danh sách lượt ký còn lại.
- Thứ tự ký.
- Nhóm ký song song.
- Chính sách mở lượt.

Xử lý:

1. Xác định các lượt đủ điều kiện được mở.
2. Kiểm tra các lượt đã được mở trước đó.
3. Mở lượt tiếp theo theo chính sách đã xác nhận.
4. Nếu chưa đủ điều kiện mở lượt, tiếp tục chờ.
5. Kiểm soát việc phát sinh lời mời hoặc sự kiện mở lượt trùng.

Output:

- Danh sách lượt ký được mở.
- Trạng thái chờ hoặc đang ký.
- Thông tin sự kiện liên quan.

Điều hướng:

- Ký tuần tự: xử lý AF-04-04.
- Ký song song: xử lý AF-04-05.
- Kết thúc lần xử lý hiện tại mà không chuyển Completed.
- Khi có kết quả lượt ký mới, kích hoạt lại S01.

S03 không tự thực hiện xác minh danh tính hoặc phát hành lời mời thay cho SIG-MF-02.

#### 10.5.4. S04 - Tạo file kết quả và bộ chứng cứ

Input:

- Hồ sơ đủ điều kiện hoàn thành tuyến.
- Tài liệu gốc và phiên bản.
- Danh sách quyết định ký.
- Kết quả xác minh.
- Lịch sử sự kiện nghiệp vụ.

Xử lý:

1. Kiểm tra lại trạng thái và phiên bản hồ sơ.
2. Kiểm tra đầy đủ các lượt ký bắt buộc.
3. Kiểm tra tính toàn vẹn của tài liệu gốc.
4. Tổng hợp các quyết định ký đã xác nhận.
5. Tạo file kết quả theo phương thức ký đã được xác nhận.
6. Tính hash từ nội dung file kết quả.
7. Tổng hợp các thành phần bộ chứng cứ.
8. Kiểm tra tính đầy đủ và liên kết của bộ chứng cứ.
9. Kiểm tra việc tạo kết quả trùng.

Output:

- File kết quả.
- Hash tài liệu kết quả.
- Bộ chứng cứ.
- Kết quả kiểm tra tính đầy đủ và toàn vẹn.

Điều hướng:

- Kết quả hợp lệ: chuyển S05.
- Tạo file thất bại: xử lý AF-04-08.
- Chứng cứ thiếu hoặc hash không hợp lệ: xử lý AF-04-09.
- Xung đột trạng thái: xử lý AF-04-07.

Việc tạo file kết quả không được làm thay đổi file gốc.

Không coi file kết quả là tài liệu có chữ ký số pháp lý nếu chưa có căn cứ xác minh.

#### 10.5.5. S05 - Lưu và trả trạng thái cho hồ sơ nguồn

Input:

- File kết quả hợp lệ.
- Hash tài liệu kết quả.
- Bộ chứng cứ đầy đủ.
- Tham chiếu hồ sơ nguồn khi có tích hợp.
- Mã sự kiện và phiên bản hồ sơ.

Xử lý:

1. Kiểm tra lại điều kiện hoàn thành và trạng thái hiện tại.
2. Lưu file kết quả và bộ chứng cứ.
3. Liên kết kết quả với hồ sơ ký và phiên bản tương ứng.
4. Kiểm tra khả năng truy vết các quyết định ký.
5. Cập nhật Completed khi các điều kiện bắt buộc đã được đáp ứng.
6. Ghi nhận sự kiện hoàn thành và lịch sử thay đổi.
7. Trả trạng thái và tham chiếu kết quả cho hồ sơ nguồn khi có tích hợp.
8. Kiểm soát việc gửi hoặc tiếp nhận kết quả trùng.

Output:

- Trạng thái hồ sơ ký.
- Tham chiếu file kết quả.
- Hash tài liệu kết quả.
- Tham chiếu bộ chứng cứ.
- Trạng thái tích hợp.

Điều hướng:

- Lưu và cập nhật thành công: kết thúc luồng.
- Lưu thất bại: xử lý AF-04-10.
- Tích hợp lỗi hoặc chưa xác nhận: xử lý AF-04-12.
- Xung đột trạng thái: xử lý AF-04-07.

Việc lưu kết quả phải tuân thủ yêu cầu nguồn về Documents.

Phương án lưu trữ cụ thể trên Odoo 19 Community tiếp tục chờ kết quả Fit-Gap và xác nhận G0.

Trạng thái hoàn thành nghiệp vụ và trạng thái đồng bộ với hồ sơ nguồn phải được phân biệt.

Không tự coi tích hợp thành công khi chưa có xác nhận từ bên nhận.

### 10.6. Hậu điều kiện - Postconditions

| Mã | Trường hợp | Kết quả |
| --- | --- | --- |
| POST-04-01 | Hoàn thành thành công | Hồ sơ ở trạng thái Completed và truy vết được toàn bộ quyết định ký |
| POST-04-02 | Còn lượt ký bắt buộc | Hồ sơ chưa Completed; tiếp tục chờ hoặc mở lượt theo chính sách |
| POST-04-03 | Callback lặp | Không tạo thêm hiệu ứng nghiệp vụ |
| POST-04-04 | Có quyết định từ chối | Hồ sơ không Completed; chuyển xử lý theo SIG-MF-05 |
| POST-04-05 | Tạo hoặc lưu chứng cứ thất bại | Không Completed khi chưa đủ điều kiện; lỗi được ghi nhận |
| POST-04-06 | Xung đột trạng thái | Không ghi đè trạng thái trái phép; kết quả có thể đối soát |
| POST-04-07 | Tích hợp chưa xác nhận | Trạng thái đồng bộ được ghi nhận riêng và có thể đối soát |

POST-04-01 là hậu điều kiện thành công của Main Flow nguồn.

Các hậu điều kiện còn lại là nội dung phân rã cho những trường hợp chưa hoàn thành hoặc phát sinh ngoại lệ.

## 11. Alternative Flow và Exception Flow

### 11.1. Danh sách luồng thay thế và ngoại lệ

| Mã | Bước phát sinh | Tình huống | Kết quả mong đợi |
| --- | --- | --- | --- |
| SIG-AF-04-01 | S01 | Kết quả lượt ký không hợp lệ | Từ chối sử dụng kết quả |
| SIG-AF-04-02 | S01 | Sai phiên bản tài liệu | Không áp dụng quyết định sang phiên bản khác |
| SIG-AF-04-03 | S01, S03, S04, S05 | Callback hoặc sự kiện lặp | Không tạo hiệu ứng nghiệp vụ trùng |
| SIG-AF-04-04 | S02, S03 | Còn lượt ký tuần tự | Mở lượt tiếp theo đúng điều kiện |
| SIG-AF-04-05 | S02, S03 | Còn lượt ký song song | Tiếp tục chờ theo chính sách |
| SIG-AF-04-06 | S01, S02 | Có người ký từ chối | Không Completed; xử lý theo MF-05 |
| SIG-AF-04-07 | S01 đến S05 | Xung đột phiên bản hoặc trạng thái | Không ghi đè trái phép |
| SIG-AF-04-08 | S04 | Tạo file kết quả thất bại | Không hoàn thành hồ sơ |
| SIG-AF-04-09 | S04 | Chứng cứ thiếu hoặc hash không hợp lệ | Không hoàn thành hồ sơ |
| SIG-AF-04-10 | S05 | Lưu file hoặc bộ chứng cứ thất bại | Không Completed khi chưa đủ điều kiện |
| SIG-AF-04-11 | S01, S05 hoặc khi tra cứu | Không đủ quyền | Từ chối thao tác hoặc truy cập |
| SIG-AF-04-12 | S05 | Tích hợp hồ sơ nguồn thất bại hoặc chưa xác nhận | Ghi nhận trạng thái đồng bộ và đối soát |

### 11.2. Đặc tả chi tiết

#### SIG-AF-04-01 - Kết quả lượt ký không hợp lệ

Điều kiện:

Kết quả lượt ký chưa xác nhận, không khớp người ký, lượt ký hoặc dữ liệu xác minh.

Xử lý:

1. Không sử dụng kết quả để cập nhật tiến độ tuyến ký.
2. Ghi nhận lý do từ chối xử lý.
3. Không mở lượt ký tiếp theo dựa trên kết quả không hợp lệ.
4. Không chuyển hồ sơ sang Completed.

BRR liên quan: SIG-BRR-04-01, 02, 03.

#### SIG-AF-04-02 - Sai phiên bản tài liệu

Điều kiện:

Quyết định ký thuộc phiên bản tài liệu khác với phiên bản được phép xử lý.

Xử lý:

1. Từ chối áp dụng quyết định vào phiên bản hiện tại.
2. Bảo toàn dữ liệu quyết định đã được ghi nhận hợp lệ.
3. Ghi nhận thông tin phiên bản không phù hợp.
4. Không tự chuyển quyết định sang hồ sơ hoặc phiên bản thay thế.

BRR liên quan: SIG-BRR-04-02, 04, 11.

#### SIG-AF-04-03 - Callback hoặc sự kiện lặp

Điều kiện:

Hệ thống tiếp nhận lại sự kiện có cùng mã hoặc business key đã được xử lý.

Xử lý:

1. Kiểm tra kết quả xử lý trước đó.
2. Nếu sự kiện đã hoàn tất, không thực hiện lại hiệu ứng nghiệp vụ.
3. Không tạo thêm quyết định ký hoặc chứng cứ trùng.
4. Không mở hoặc gửi lại lượt ký tiếp theo.
5. Trả kết quả đã xử lý hoặc trạng thái phù hợp.
6. Nếu cùng mã nhưng dữ liệu khác nhau, ghi nhận xung đột để đối soát.

BRR liên quan: SIG-BRR-04-15, 16, 20.

#### SIG-AF-04-04 - Còn lượt ký tuần tự

Điều kiện:

Lượt ký hiện tại đã hoàn thành nhưng còn lượt ký bắt buộc theo thứ tự.

Xử lý:

1. Xác định lượt tiếp theo đủ điều kiện.
2. Kiểm tra lượt đó chưa được mở trước đây.
3. Mở lượt theo chính sách tuyến ký.
4. Giữ hồ sơ ở trạng thái chưa hoàn thành.
5. Chờ kết quả lượt ký mới.

BRR liên quan: SIG-BRR-04-05, 06, 07, 15.

#### SIG-AF-04-05 - Còn lượt ký song song

Điều kiện:

Nhóm ký song song vẫn còn lượt bắt buộc chưa hoàn thành.

Xử lý:

1. Kiểm tra trạng thái các lượt trong nhóm.
2. Tiếp tục chờ hoặc mở lượt đủ điều kiện theo chính sách.
3. Không mở giai đoạn tiếp theo khi chưa đủ điều kiện.
4. Không chuyển hồ sơ sang Completed.
5. Đánh giá lại tuyến khi có kết quả mới.

BRR liên quan: SIG-BRR-04-05, 06, 08.

Chính sách chi tiết về nhóm ký song song tiếp tục giữ Pending G0.

#### SIG-AF-04-06 - Có người ký từ chối

Điều kiện:

Hồ sơ có quyết định từ chối đã được xác nhận.

Xử lý:

1. Không chuyển hồ sơ sang Completed.
2. Không tiếp tục mở lượt ký dựa trên điều kiện hoàn thành thành công.
3. Bảo toàn các quyết định đã xảy ra.
4. Chuyển xử lý trạng thái và lý do theo SIG-MF-05.
5. Ghi nhận sự kiện liên quan.

BRR liên quan: SIG-BRR-04-09, 14, 22.

#### SIG-AF-04-07 - Xung đột phiên bản hoặc trạng thái

Điều kiện:

Hồ sơ thay đổi phiên bản, hết hạn, bị thu hồi hoặc được xử lý đồng thời trong quá trình hoàn thành tuyến.

Xử lý:

1. Kiểm tra trạng thái và phiên bản mới nhất.
2. Không ghi đè kết quả xử lý hợp lệ của tác vụ khác.
3. Không chuyển hồ sơ đã kết thúc bất thường thành Completed.
4. Ngăn phát sinh file kết quả hoặc chứng cứ trùng.
5. Ghi nhận xung đột và thực hiện đối soát.
6. Áp dụng chính sách xử lý đồng thời đã được xác nhận.

BRR liên quan: SIG-BRR-04-04, 09, 16, 17, 18.

#### SIG-AF-04-08 - Tạo file kết quả thất bại

Điều kiện:

Không thể tạo file kết quả theo phương thức ký đã xác định.

Xử lý:

1. Không đánh dấu hồ sơ Completed.
2. Bảo toàn tài liệu gốc.
3. Ghi nhận nguyên nhân thất bại.
4. Không công bố file chưa hoàn chỉnh là kết quả chính thức.
5. Chỉ xử lý lại khi đủ điều kiện và theo chính sách retry.

BRR liên quan: SIG-BRR-04-10, 11, 17, 18.

#### SIG-AF-04-09 - Chứng cứ thiếu hoặc hash không hợp lệ

Điều kiện:

Bộ chứng cứ thiếu dữ liệu bắt buộc, hash không khớp hoặc không thể xác minh tính toàn vẹn của file kết quả.

Xử lý:

1. Không chuyển hồ sơ sang Completed.
2. Xác định thành phần chứng cứ thiếu hoặc không hợp lệ.
3. Ghi nhận lỗi kiểm tra.
4. Không thay thế hash đã ghi nhận chỉ để làm kết quả kiểm tra thành công.
5. Đối soát và xử lý theo chính sách được xác nhận.

BRR liên quan: SIG-BRR-04-12, 13, 14, 17.

#### SIG-AF-04-10 - Lưu file hoặc bộ chứng cứ thất bại

Điều kiện:

Quá trình lưu file kết quả, bộ chứng cứ hoặc liên kết hồ sơ không thành công.

Xử lý:

1. Không chuyển Completed khi dữ liệu bắt buộc chưa được lưu hợp lệ.
2. Không để kết quả hoàn thành thiếu thành phần chứng cứ.
3. Bảo toàn các quyết định ký đã xác nhận trước đó.
4. Ghi nhận lỗi lưu trữ và trạng thái có thể đối soát.
5. Xử lý rollback hoặc phục hồi theo thiết kế transaction.
6. Kiểm tra chống trùng trước khi thực hiện lại.

BRR liên quan: SIG-BRR-04-14 đến 19.

#### SIG-AF-04-11 - Không đủ quyền

Điều kiện:

Tác nhân không có quyền xử lý, tra cứu, tải hoặc xuất bộ chứng cứ.

Xử lý:

1. Kiểm tra quyền tại máy chủ.
2. Từ chối thao tác không được cấp quyền.
3. Không trả nội dung tài liệu hoặc dữ liệu nhạy cảm.
4. Không thay đổi trạng thái hồ sơ trái quyền.
5. Ghi nhận sự kiện bảo mật theo chính sách.

BRR liên quan: SIG-BRR-04-03, 21, 22.

#### SIG-AF-04-12 - Tích hợp hồ sơ nguồn thất bại

Điều kiện:

Phân hệ liên quan bị tắt, không phản hồi, trả lỗi hoặc chưa xác nhận kết quả.

Xử lý:

1. Ghi nhận trạng thái tích hợp chưa thành công.
2. Lưu mã hồ sơ nguồn, mã sự kiện và phiên bản dữ liệu.
3. Không tự coi bên nhận đã cập nhật thành công.
4. Giữ kết quả nghiệp vụ đã xác nhận ở trạng thái có thể đối soát.
5. Thực hiện gửi lại hoặc đối soát theo chính sách tích hợp.
6. Bảo đảm bên nhận không tạo hiệu ứng nghiệp vụ trùng.

BRR liên quan: SIG-BRR-04-15, 18, 20.

Việc hồ sơ ký có được chuyển Completed trước khi hồ sơ nguồn xác nhận đồng bộ hay không phải được xác định trong hợp đồng tích hợp và chính sách G0.

### 11.3. Nguyên tắc xử lý lỗi chung

- Không tự coi kết quả chưa xác nhận là thành công.
- Không bỏ qua lỗi để chuyển hồ sơ sang Completed.
- Không làm mất các quyết định ký đã xác nhận.
- Không làm thay đổi file gốc.
- Không tạo hiệu ứng nghiệp vụ trùng khi retry.
- Không ghi đè trạng thái đã thay đổi bởi tác vụ khác.
- Không tiết lộ dữ liệu nhạy cảm trong thông báo lỗi.
- Lỗi phải có thông tin phục vụ truy vết và đối soát.

### 11.4. Tổng hợp luồng nghiệp vụ

| Nội dung | Số lượng |
| --- | --- |
| Main Flow | 1 |
| Bước Main Flow | 5 |
| Preconditions | 4 |
| Postconditions | 7 |
| Alternative Flow và Exception Flow | 12 |

Hai nhánh ngoại lệ được nêu trực tiếp trong Main Flow nguồn là thiếu lượt bắt buộc và callback lặp.

Các luồng còn lại được phân rã từ những yêu cầu về phiên bản, phân quyền, tính toàn vẹn, tích hợp và SIG-RQ-CORE-04.

## 12. Evidence Package Specification

### 12.1. Mục đích

Bộ chứng cứ (Evidence Package) là tập hợp dữ liệu, tài liệu và lịch sử sự kiện liên quan đến quá trình xử lý hồ sơ ký.

Bộ chứng cứ phải hỗ trợ:

- Truy vết hồ sơ và phiên bản tài liệu được gửi ký.
- Truy vết toàn bộ quyết định ký đã xác nhận.
- Kiểm tra người ký, lượt ký và thời điểm thực hiện.
- Truy vết kết quả xác minh.
- Kiểm tra điều kiện hoàn thành tuyến ký.
- Kiểm tra tính toàn vẹn của tài liệu kết quả.
- Tra cứu và tải dữ liệu theo quyền.
- Đối soát khi xảy ra lỗi hoặc xung đột nghiệp vụ.

Căn cứ chính:

- REQUIREMENTS.md, mục 4 - Dữ liệu và trạng thái.
- SIG-FR-04.
- SIG-MF-04.
- SIG-AC-04.
- SIG-RQ-CORE-04.
- SIG-BRR-04-10 đến SIG-BRR-04-24.

Bộ chứng cứ phục vụ truy vết và kiểm tra nghiệp vụ. Việc tồn tại bộ chứng cứ không đồng nghĩa với việc hệ thống đã đáp ứng các tiêu chuẩn chữ ký số hoặc chứng thư số pháp lý.

### 12.2. Thành phần bộ chứng cứ

| Mã thành phần | Thành phần | Dữ liệu cần quản lý | Mức yêu cầu |
| --- | --- | --- | --- |
| EV-04-01 | Signing Request Information | Mã hồ sơ, phiên bản, trạng thái, thời điểm hoàn thành | Bắt buộc |
| EV-04-02 | Original Document Information | Tham chiếu tài liệu gốc, phiên bản và checksum | Bắt buộc |
| EV-04-03 | Signing Route Information | Danh sách người ký, vai trò, thứ tự và lượt bắt buộc | Bắt buộc |
| EV-04-04 | Signer Decisions | Toàn bộ quyết định ký đã xác nhận, người ký, lượt ký và thời điểm | Bắt buộc |
| EV-04-05 | Verification Evidence | Kết quả xác minh tương ứng với các quyết định ký | Bắt buộc |
| EV-04-06 | Final Document | File kết quả, tham chiếu file, phiên bản và hash | Bắt buộc đối với hồ sơ Completed |
| EV-04-07 | Audit Evidence | Lịch sử sự kiện và các thao tác nhạy cảm liên quan | Bắt buộc |
| EV-04-08 | Integration Evidence | Hồ sơ nguồn, mã sự kiện, phiên bản dữ liệu và kết quả đồng bộ | Bắt buộc khi có tích hợp |

Các mã EV-04-XX là mã thành phần do nhóm đề xuất để phục vụ truy vết.

Không mặc định mỗi thành phần phải được triển khai thành một model, bảng cơ sở dữ liệu hoặc file độc lập.

### 12.3. Đặc tả chi tiết các thành phần

#### 12.3.1. EV-04-01 - Signing Request Information

| Tham số đề xuất | Kiểu logic | Mô tả |
| --- | --- | --- |
| request_id | Identifier | Mã hồ sơ ký |
| request_version | Version | Phiên bản hồ sơ |
| request_state | Enumeration | Trạng thái hồ sơ |
| created_at | Datetime | Thời điểm tạo hồ sơ |
| completed_at | Datetime | Thời điểm hoàn thành nếu đủ điều kiện |
| source_record_ref | Reference | Tham chiếu hồ sơ nguồn nếu có |

Yêu cầu:

- Thông tin phải gắn đúng hồ sơ ký.
- Không sử dụng dữ liệu của hồ sơ khác.
- Thời điểm hoàn thành chỉ được ghi nhận khi đáp ứng điều kiện Completed.

#### 12.3.2. EV-04-02 - Original Document Information

| Tham số đề xuất | Kiểu logic | Mô tả |
| --- | --- | --- |
| document_id | Identifier | Mã tài liệu gốc |
| document_version | Version | Phiên bản được gửi ký |
| original_document_ref | Reference | Tham chiếu file gốc |
| original_checksum | String | Giá trị checksum của file gốc |
| checksum_algorithm | String | Thuật toán được sử dụng |

Yêu cầu:

- Bảo toàn file gốc.
- Không ghi đè file gốc bằng file kết quả.
- Không áp dụng quyết định ký của phiên bản cũ cho phiên bản mới.
- Có khả năng đối chiếu checksum với nội dung tài liệu tương ứng.

#### 12.3.3. EV-04-03 - Signing Route Information

| Tham số đề xuất | Kiểu logic | Mô tả |
| --- | --- | --- |
| route_ref | Reference | Tham chiếu tuyến ký |
| signing_step_id | Identifier | Mã lượt ký |
| signer_id | Identifier | Tham chiếu người ký |
| signer_role | Enumeration | Vai trò trong tuyến ký |
| signing_order | Integer | Thứ tự ký |
| parallel_group | Identifier | Nhóm ký song song nếu áp dụng |
| is_required | Boolean | Xác định lượt ký bắt buộc |
| step_state | Enumeration | Trạng thái lượt ký |

Yêu cầu:

- Truy vết được tuyến ký áp dụng cho phiên bản hồ sơ.
- Xác định được các lượt bắt buộc.
- Không tự thay đổi người ký hoặc thứ tự ký để làm hồ sơ đủ điều kiện hoàn thành.
- Chính sách ký tuần tự và song song phải được xác nhận tại G0.

#### 12.3.4. EV-04-04 - Signer Decisions

| Tham số đề xuất | Kiểu logic | Mô tả |
| --- | --- | --- |
| decision_id | Identifier | Mã quyết định ký |
| signing_step_id | Identifier | Mã lượt ký tương ứng |
| signer_id | Identifier | Người thực hiện quyết định |
| document_version | Version | Phiên bản tài liệu |
| decision_type | Enumeration | Loại quyết định theo nghiệp vụ |
| decision_time | Datetime | Thời điểm thực hiện |
| verification_ref | Reference | Tham chiếu kết quả xác minh |
| decision_reason | String | Lý do khi nghiệp vụ yêu cầu |

Yêu cầu:

- Truy vết được toàn bộ quyết định ký đã xác nhận.
- Không nhân đôi quyết định do callback lặp.
- Không ghi đè quyết định đã xác nhận bằng kết quả không hợp lệ.
- Bảo toàn quyết định từ chối và lý do tương ứng.
- Hồ sơ có người ký từ chối không được chuyển Completed.

#### 12.3.5. EV-04-05 - Verification Evidence

| Tham số đề xuất | Kiểu logic | Mô tả |
| --- | --- | --- |
| verification_id | Identifier | Mã kết quả xác minh |
| signer_id | Identifier | Người ký được xác minh |
| verification_method | Enumeration | Phương thức xác minh |
| verification_result | Enumeration | Kết quả xác minh |
| verified_at | Datetime | Thời điểm xác minh |
| decision_ref | Reference | Quyết định ký liên quan |

Yêu cầu:

- Kết quả xác minh phải liên kết đúng người ký và quyết định.
- Không sử dụng kết quả xác minh không hợp lệ.
- Không lưu hoặc xuất mật khẩu, OTP, token bí mật hoặc khóa tích hợp trong bộ chứng cứ.
- Phương thức xác minh cụ thể tiếp tục giữ Pending G0.

#### 12.3.6. EV-04-06 - Final Document

| Tham số đề xuất | Kiểu logic | Mô tả |
| --- | --- | --- |
| final_document_id | Identifier | Mã tài liệu kết quả |
| final_document_ref | Reference | Tham chiếu file kết quả |
| request_id | Identifier | Hồ sơ ký tương ứng |
| document_version | Version | Phiên bản tài liệu được xử lý |
| final_document_hash | String | Giá trị hash của file kết quả |
| hash_algorithm | String | Thuật toán tính hash |
| generated_at | Datetime | Thời điểm tạo file |
| file_format | String | Định dạng file kết quả |

Yêu cầu:

- File kết quả phải được tạo riêng với file gốc.
- Hash phải được tính từ nội dung file kết quả thực tế.
- File kết quả phải liên kết đúng hồ sơ và phiên bản.
- Có khả năng kiểm tra lại hash.
- Không công bố file chưa hoàn chỉnh là kết quả chính thức.
- Không tự tuyên bố file kết quả đạt chữ ký số pháp lý.

#### 12.3.7. EV-04-07 - Audit Evidence

| Tham số đề xuất | Kiểu logic | Mô tả |
| --- | --- | --- |
| audit_event_id | Identifier | Mã sự kiện audit |
| request_id | Identifier | Hồ sơ ký liên quan |
| actor_ref | Reference | Người dùng hoặc tác nhân thực hiện |
| event_type | Enumeration | Loại sự kiện |
| event_time | Datetime | Thời điểm xảy ra |
| previous_state | Enumeration | Trạng thái trước thao tác |
| new_state | Enumeration | Trạng thái sau thao tác |
| reason | String | Lý do thay đổi khi áp dụng |
| correlation_id | Identifier | Mã liên kết các sự kiện liên quan |
| processing_result | Enumeration | Kết quả xử lý |

Yêu cầu:

- Truy vết được các thao tác nhạy cảm.
- Ghi nhận tác nhân, thời điểm và kết quả.
- Ghi nhận trạng thái trước và sau khi có thay đổi trạng thái.
- Ghi nhận lý do thay đổi theo yêu cầu nghiệp vụ.
- Hỗ trợ ghi nối tiếp và bảo vệ chứng cứ theo chính sách được xác nhận.
- Không tự tuyên bố Audit Trail bất biến tuyệt đối khi chưa có cơ chế bảo vệ và kết quả kiểm chứng.

#### 12.3.8. EV-04-08 - Integration Evidence

| Tham số đề xuất | Kiểu logic | Mô tả |
| --- | --- | --- |
| integration_event_id | Identifier | Mã sự kiện tích hợp |
| source_record_ref | Reference | Hồ sơ nguồn |
| request_id | Identifier | Hồ sơ ký |
| payload_version | Version | Phiên bản dữ liệu trao đổi |
| integration_status | Enumeration | Trạng thái đồng bộ |
| sent_at | Datetime | Thời điểm gửi nếu có |
| acknowledged_at | Datetime | Thời điểm xác nhận nếu có |
| error_code | String | Mã lỗi nếu có |

Yêu cầu:

- Truy vết được kết quả trả về hồ sơ nguồn.
- Kiểm soát việc gửi và xử lý sự kiện trùng.
- Phân biệt trạng thái nghiệp vụ với trạng thái tích hợp.
- Không tự coi đồng bộ thành công khi chưa được xác nhận.
- Chính sách retry và đối soát phải được xác nhận trước khi triển khai.

### 12.4. Kiểm tra tính đầy đủ của bộ chứng cứ

| Mã kiểm tra | Điều kiện | Kết quả khi không đáp ứng |
| --- | --- | --- |
| EVC-04-01 | Bộ chứng cứ liên kết đúng hồ sơ và phiên bản | Không công nhận bộ chứng cứ hợp lệ |
| EVC-04-02 | Tài liệu gốc và checksum có thể truy vết | Ghi nhận lỗi dữ liệu |
| EVC-04-03 | Các lượt ký bắt buộc được xác định đầy đủ | Không Completed |
| EVC-04-04 | Toàn bộ quyết định ký đã xác nhận có thể truy vết | Không Completed |
| EVC-04-05 | Kết quả xác minh tương ứng với quyết định ký | Không sử dụng quyết định không hợp lệ |
| EVC-04-06 | File kết quả tồn tại và liên kết đúng hồ sơ | Không Completed |
| EVC-04-07 | Hash file kết quả có thể kiểm tra | Không Completed nếu phát hiện trước khi hoàn tất |
| EVC-04-08 | Audit Evidence đáp ứng yêu cầu truy vết | Không công nhận bộ chứng cứ đầy đủ |
| EVC-04-09 | Không có thành phần kết quả trùng trái quy tắc nghiệp vụ | Đối soát và ngăn hiệu ứng trùng |
| EVC-04-10 | Thông tin tích hợp có thể đối soát khi áp dụng | Ghi nhận trạng thái tích hợp chưa xác nhận |

Các kiểm tra phải được thực hiện tại máy chủ.

Trường hợp phát hiện lỗi tính toàn vẹn sau khi hồ sơ đã Completed, hệ thống phải ghi nhận sự cố và xử lý theo chính sách được xác nhận.

Không tự ý sửa hash hoặc thay đổi trạng thái lịch sử để che giấu lỗi.

### 12.5. Kiểm tra tính toàn vẹn tài liệu

#### 12.5.1. Kiểm tra tài liệu gốc

Hệ thống phải có khả năng:

1. Xác định phiên bản tài liệu được gửi ký.
2. Đọc nội dung file gốc tương ứng.
3. Tính lại checksum bằng thuật toán đã xác định.
4. So sánh với checksum được ghi nhận.
5. Phát hiện trường hợp nội dung không còn phù hợp.

Nếu tài liệu gốc không hợp lệ, không tiếp tục hoàn thành hồ sơ dựa trên phiên bản đó.

#### 12.5.2. Kiểm tra tài liệu kết quả

Hệ thống phải có khả năng:

1. Xác định file kết quả cần kiểm tra.
2. Xác định thuật toán hash đã sử dụng.
3. Tính lại hash từ nội dung file thực tế.
4. So sánh với hash được ghi nhận trong bộ chứng cứ.
5. Trả kết quả kiểm tra và ghi nhận lỗi nếu có.

| Kết quả logic | Ý nghĩa |
| --- | --- |
| Match | Hash tính lại khớp với hash được ghi nhận |
| Mismatch | Hash tính lại không khớp |
| Unavailable | Không thể thực hiện kiểm tra do thiếu dữ liệu hoặc lỗi xử lý |

Các trạng thái trên là kết quả kiểm tra logic đề xuất, không phải trạng thái vòng đời hồ sơ ký.

#### 12.5.3. Giới hạn của cơ chế hash

Hash được sử dụng để hỗ trợ kiểm tra tính toàn vẹn của dữ liệu.

Hash khớp không tự chứng minh:

- Danh tính pháp lý của người ký.
- Tính hợp pháp của chữ ký.
- Hiệu lực của chứng thư số.
- Thời điểm ký được xác nhận bởi tổ chức cung cấp dịch vụ tin cậy.
- Tính bất biến tuyệt đối của toàn bộ hệ thống lưu trữ.

Thuật toán hash và cơ chế bảo vệ giá trị hash phải được đối chiếu với yêu cầu kỹ thuật của dự án trước khi triển khai.

### 12.6. Lưu trữ và bảo vệ bộ chứng cứ

Hệ thống phải đáp ứng các yêu cầu sau:

- Lưu bộ chứng cứ gắn với hồ sơ ký và phiên bản tương ứng.
- Bảo toàn tài liệu gốc và các quyết định đã xác nhận.
- Kiểm soát quyền tạo, đọc, sửa, xóa và tải dữ liệu.
- Hỗ trợ ghi nối tiếp lịch sử theo chính sách được xác nhận.
- Ngăn thay đổi hoặc xóa chứng cứ trái quyền.
- Ghi nhận các thao tác nhạy cảm.
- Không tạo bộ chứng cứ trùng do callback hoặc retry.
- Không công nhận hồ sơ Completed khi bộ chứng cứ bắt buộc chưa được lưu hợp lệ.

Đích lưu trữ theo SIG-MF-04 là Documents.

Phương án sử dụng Documents, Attachment hoặc model lưu trữ tùy chỉnh trên Odoo 19 Community phải được xác nhận thông qua Fit-Gap và Gate G0.

Không mặc định cơ chế Attachment hoặc Mail Tracking có sẵn đã đáp ứng toàn bộ yêu cầu bảo vệ chứng cứ.

### 12.7. Tra cứu và tải bộ chứng cứ

#### 12.7.1. Yêu cầu truy cập

Người dùng có quyền phải có khả năng:

- Tra cứu hồ sơ ký.
- Xem thông tin phiên bản tài liệu.
- Xem các quyết định ký trong phạm vi được phép.
- Tra cứu tài liệu kết quả.
- Tải bộ chứng cứ theo quyền.
- Kiểm tra hash tài liệu kết quả.

#### 12.7.2. Kiểm soát phân quyền

| Thao tác | Điều kiện bắt buộc |
| --- | --- |
| Xem thông tin hồ sơ | Có quyền truy cập hồ sơ tương ứng |
| Xem quyết định ký | Có quyền đối với dữ liệu quyết định |
| Tải file kết quả | Có quyền truy cập file và hồ sơ |
| Tải bộ chứng cứ | Có quyền khai thác bộ chứng cứ |
| Kiểm tra hash | Có quyền thực hiện thao tác kiểm tra |
| Thay đổi hoặc xóa chứng cứ | Chỉ theo chính sách được xác nhận và quyền hợp lệ |

Mọi thao tác phải được kiểm tra quyền tại máy chủ.

Không cho phép vượt quyền thông qua:

- URL tải file trực tiếp.
- Thay đổi mã hồ sơ hoặc mã attachment.
- RPC hoặc API.
- Export dữ liệu.
- Tác vụ nền.
- Truy cập hồ sơ thuộc phạm vi công ty không được phép.

Ma trận quyền cụ thể của từng nhóm người dùng tiếp tục giữ Pending G0.

### 12.8. Chính sách cần xác nhận

| Mã | Nội dung chính sách | Trạng thái |
| --- | --- | --- |
| EPP-04-01 | Định dạng và cấu trúc bộ chứng cứ xuất ra | Pending G0 |
| EPP-04-02 | Phương án lưu trữ trên Odoo 19 Community | Pending G0 |
| EPP-04-03 | Thuật toán hash và cơ chế bảo vệ hash | Pending G0 |
| EPP-04-04 | Thời hạn lưu giữ và xử lý hết hạn lưu trữ | Pending G0 |
| EPP-04-05 | Cơ chế ghi nối tiếp và bảo vệ tính bất biến | Pending G0 |
| EPP-04-06 | Ma trận quyền khai thác bộ chứng cứ | Pending G0 |
| EPP-04-07 | Xử lý sự cố toàn vẹn sau khi hồ sơ Completed | Pending G0 |
| EPP-04-08 | Retry, đối soát và xác nhận đồng bộ hồ sơ nguồn | Pending G0 |

Các chính sách trên phải được đối chiếu với PMP-56 và yêu cầu kỹ thuật liên quan.

Không tự xác nhận chính sách chưa được nhóm thống nhất.

### 12.9. Truy vết thành phần bộ chứng cứ

| Thành phần | Business Rules | Main Flow | Yêu cầu nguồn |
| --- | --- | --- | --- |
| EV-04-01 | BRR-04-02, 14, 19 | S01, S05 | SIG-MF-04 |
| EV-04-02 | BRR-04-04, 11 | S01, S04 | SIG-RQ-CORE-01 |
| EV-04-03 | BRR-04-05 đến 09 | S02, S03 | SIG-AC-04 |
| EV-04-04 | BRR-04-01, 02, 09, 12, 15 | S01, S04 | SIG-FR-04, SIG-RQ-CORE-04 |
| EV-04-05 | BRR-04-01, 03, 12 | S01, S04 | SIG-MF-03 |
| EV-04-06 | BRR-04-10, 11, 13, 14 | S04, S05 | SIG-RQ-CORE-04 |
| EV-04-07 | BRR-04-12, 18, 22, 24 | S01 đến S05 | SIG-RQ-CORE-04 |
| EV-04-08 | BRR-04-15, 18, 20 | S05 | REQUIREMENTS.md, mục 7 |

### 12.10. Tổng hợp Evidence Package Specification

| Nội dung | Số lượng |
| --- | --- |
| Nhóm thành phần bộ chứng cứ | 8 |
| Điều kiện kiểm tra | 10 |
| Chính sách đề xuất cần xác nhận | 8 |

Các thành phần và tham số trong mục này là đặc tả dữ liệu logic.

Thiết kế model, field, API, cấu trúc file xuất, transaction và cơ chế lưu trữ vật lý sẽ được thực hiện trong giai đoạn Software Design.

## 13. Functional Requirements Specification

### 13.1. Mục đích

Phân rã SIG-FR-04 thành các yêu cầu chức năng chi tiết phục vụ thiết kế, lập trình, tích hợp và kiểm thử hệ thống.

Mỗi Functional Requirement phải có mã định danh, Input, Output, tham số, ràng buộc nghiệp vụ và Acceptance Criteria tương ứng.

Các yêu cầu chức năng được xây dựng dựa trên:

- SIG-BR-03.
- SIG-UR-04.
- SIG-FR-04.
- SIG-MF-04.
- SIG-AC-04.
- SIG-RQ-CORE-04.
- Business Rules Register tại mục 8.
- Đặc tả dữ liệu nghiệp vụ tại mục 9.
- Main Flow và Alternative Flow tại mục 10 và 11.
- Evidence Package Specification tại mục 12.

### 13.2. Danh sách Functional Requirements

| Mã Functional Requirement | Tên chức năng | Main Flow | Mức ưu tiên |
| --- | --- | --- | --- |
| SIG-FR-04-01 | Tiếp nhận và xác minh kết quả lượt ký | S01 | Must |
| SIG-FR-04-02 | Kiểm tra điều kiện hoàn thành tuyến | S02 | Must |
| SIG-FR-04-03 | Điều phối lượt ký tiếp theo | S03 | Must |
| SIG-FR-04-04 | Tạo tài liệu kết quả | S04 | Must |
| SIG-FR-04-05 | Tổng hợp bộ chứng cứ | S04 | Must |
| SIG-FR-04-06 | Kiểm tra tính toàn vẹn | S04, S05 | Must |
| SIG-FR-04-07 | Lưu chứng cứ và hoàn thành hồ sơ | S05 | Must |
| SIG-FR-04-08 | Kiểm soát xử lý trùng | S01 đến S05 | Must |
| SIG-FR-04-09 | Kiểm soát xung đột và lỗi | S01 đến S05 | Must |
| SIG-FR-04-10 | Đồng bộ kết quả với hồ sơ nguồn | S05 | Must |
| SIG-FR-04-11 | Tra cứu và tải bộ chứng cứ | Sau S05 | Must |
| SIG-FR-04-12 | Ghi nhận Audit Trail | S01 đến S05 | Must |

Mức ưu tiên Must được đề xuất do các chức năng trên liên quan trực tiếp đến điều kiện hoàn thành, tính toàn vẹn, phân quyền và khả năng truy vết của hồ sơ ký.

### 13.3. Đặc tả chi tiết Functional Requirements

#### 13.3.1. SIG-FR-04-01 - Tiếp nhận và xác minh kết quả lượt ký

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-01 |
| Tác nhân | Hệ thống |
| Kích hoạt | Tiếp nhận kết quả lượt ký từ SIG-MF-03 |
| Input | Hồ sơ ký, quyết định ký, phiên bản tài liệu, kết quả xác minh |
| Tham số | request_id, request_version, document_version, signing_step_id, signer_id, signer_decision, decision_time, verification_result, event_id, actor_context |
| Xử lý | Kiểm tra hồ sơ, người ký, lượt ký, phiên bản, quyền xử lý và kết quả xác minh |
| Output | Kết quả xác minh và tham chiếu quyết định ký hợp lệ |
| Ràng buộc | Không sử dụng quyết định chưa xác nhận, sai người ký hoặc sai phiên bản |
| Main Flow | S01 |
| Alternative Flow | AF-04-01, 02, 03, 06, 07, 11 |
| Business Rules | BRR-04-01, 02, 03, 04 |
| Acceptance Criteria | AC-04-01, 02, 03, 19 |

#### 13.3.2. SIG-FR-04-02 - Kiểm tra điều kiện hoàn thành tuyến

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-02 |
| Tác nhân | Hệ thống |
| Kích hoạt | Kết quả lượt ký đã được xác minh |
| Input | Hồ sơ ký, tuyến ký, các lượt bắt buộc và quyết định ký |
| Tham số | request_id, signing_route, signing_step_id, is_required, step_state, signer_decision |
| Xử lý | Xác định lượt bắt buộc còn thiếu, kiểm tra quyết định từ chối và trạng thái hồ sơ |
| Output | remaining_required_steps và kết quả đánh giá điều kiện hoàn thành tuyến |
| Ràng buộc | Thiếu lượt bắt buộc hoặc có quyết định từ chối thì không đủ điều kiện hoàn thành |
| Main Flow | S02 |
| Alternative Flow | AF-04-04, 05, 06, 07 |
| Business Rules | BRR-04-05, 06, 09, 14 |
| Acceptance Criteria | AC-04-04, 07 |

#### 13.3.3. SIG-FR-04-03 - Điều phối lượt ký tiếp theo

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-03 |
| Tác nhân | Hệ thống |
| Kích hoạt | Hồ sơ còn lượt ký bắt buộc |
| Input | Tuyến ký, lượt còn lại và chính sách mở lượt |
| Tham số | signing_route, signing_order, parallel_group, step_state, event_id |
| Xử lý | Xác định và mở lượt đủ điều kiện hoặc tiếp tục chờ nhóm ký song song |
| Output | next_step_refs và trạng thái hồ sơ chưa hoàn thành |
| Ràng buộc | Không mở sai thứ tự, không mở trùng lượt, không vượt qua lượt bắt buộc |
| Main Flow | S03 |
| Alternative Flow | AF-04-03, 04, 05 |
| Business Rules | BRR-04-05, 06, 07, 08, 15 |
| Acceptance Criteria | AC-04-04, 05, 06, 14 |

Chính sách chi tiết về thứ tự ký, nhóm ký song song và điều kiện mở lượt phải được xác nhận tại G0.

#### 13.3.4. SIG-FR-04-04 - Tạo tài liệu kết quả

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-04 |
| Tác nhân | Hệ thống |
| Kích hoạt | Tuyến ký đáp ứng đầy đủ điều kiện |
| Input | Tài liệu gốc, phiên bản và các quyết định ký đã xác nhận |
| Tham số | request_id, request_version, document_id, document_version, original_checksum, signer_decision |
| Xử lý | Kiểm tra dữ liệu nguồn và tạo file kết quả theo phương thức ký đã xác nhận |
| Output | final_document_ref và thông tin file kết quả |
| Ràng buộc | Không ghi đè file gốc, không công bố file chưa hoàn chỉnh, không tạo kết quả trùng |
| Main Flow | S04 |
| Alternative Flow | AF-04-03, 07, 08 |
| Business Rules | BRR-04-10, 11, 15, 16, 17, 23 |
| Acceptance Criteria | AC-04-08, 09, 14, 15, 21 |

Phương thức tạo file kết quả phải phù hợp với phương thức ký được xác nhận tại G0.

Không mặc định việc tạo file PDF có hình ảnh chữ ký đồng nghĩa với việc tạo chữ ký số pháp lý.

#### 13.3.5. SIG-FR-04-05 - Tổng hợp bộ chứng cứ

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-05 |
| Tác nhân | Hệ thống |
| Kích hoạt | Hồ sơ đủ điều kiện tổng hợp kết quả |
| Input | Hồ sơ, tài liệu, tuyến ký, quyết định ký, xác minh và lịch sử sự kiện |
| Tham số | request_id, document_version, decision_id, verification_ref, final_document_ref, final_document_hash, audit_event_id |
| Xử lý | Tổng hợp và kiểm tra các thành phần EV-04-01 đến EV-04-08 theo điều kiện áp dụng |
| Output | Bộ chứng cứ và kết quả kiểm tra tính đầy đủ |
| Ràng buộc | Truy vết được toàn bộ quyết định ký; không thiếu thành phần bắt buộc; không chứa secret |
| Main Flow | S04 |
| Alternative Flow | AF-04-03, 09 |
| Business Rules | BRR-04-12, 14, 15, 22, 24 |
| Acceptance Criteria | AC-04-10, 12, 14, 20, 22 |

#### 13.3.6. SIG-FR-04-06 - Kiểm tra tính toàn vẹn

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-06 |
| Tác nhân | Hệ thống, người dùng có quyền |
| Kích hoạt | Tạo kết quả, hoàn thành hồ sơ hoặc yêu cầu kiểm tra hash |
| Input | File gốc hoặc file kết quả và giá trị hash đã ghi nhận |
| Tham số | document_version, original_checksum, checksum_algorithm, final_document_ref, final_document_hash, hash_algorithm |
| Xử lý | Tính lại hash từ nội dung file thực tế và so sánh với giá trị đã ghi nhận |
| Output | Match, Mismatch hoặc Unavailable |
| Ràng buộc | Không tự sửa hash để che giấu thay đổi; không hoàn tất nếu kiểm tra bắt buộc thất bại |
| Main Flow | S04, S05 và thao tác tra cứu sau hoàn thành |
| Alternative Flow | AF-04-02, 09, 11 |
| Business Rules | BRR-04-04, 11, 13, 14, 21, 23 |
| Acceptance Criteria | AC-04-03, 08, 11, 12, 18, 21, 23 |

#### 13.3.7. SIG-FR-04-07 - Lưu chứng cứ và hoàn thành hồ sơ

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-07 |
| Tác nhân | Hệ thống |
| Kích hoạt | File kết quả và bộ chứng cứ đã đáp ứng điều kiện |
| Input | File kết quả, hash, bộ chứng cứ và trạng thái hồ sơ |
| Tham số | request_id, request_version, final_document_ref, final_document_hash, evidence_package_ref |
| Xử lý | Lưu kết quả, liên kết đúng hồ sơ, kiểm tra điều kiện cuối cùng và cập nhật Completed |
| Output | request_state, final_document_ref, evidence_package_ref |
| Ràng buộc | Không Completed khi chưa đủ tuyến, thiếu chứng cứ hoặc lưu trữ thất bại |
| Main Flow | S05 |
| Alternative Flow | AF-04-06, 07, 09, 10 |
| Business Rules | BRR-04-06, 09, 14, 16, 17, 19 |
| Acceptance Criteria | AC-04-04, 07, 10, 12, 13, 15, 16 |

Phương án lưu trữ trên Odoo 19 Community cần được xác nhận tại G0.

Điều kiện phụ thuộc vào xác nhận đồng bộ hồ sơ nguồn phải tuân thủ hợp đồng tích hợp được phê duyệt.

#### 13.3.8. SIG-FR-04-08 - Kiểm soát xử lý trùng

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-08 |
| Tác nhân | Hệ thống |
| Kích hoạt | Tiếp nhận sự kiện, callback hoặc yêu cầu retry |
| Input | Mã sự kiện, dữ liệu nghiệp vụ và kết quả xử lý trước đó |
| Tham số | event_id, request_id, request_version, signing_step_id, decision_id, integration_event_id |
| Xử lý | Nhận diện sự kiện lặp và kiểm tra business key, trạng thái xử lý |
| Output | Kết quả đã xử lý, Duplicate hoặc Conflict |
| Ràng buộc | Không nhân đôi quyết định, chứng cứ, file kết quả hoặc gửi lại lượt ký do sự kiện lặp |
| Main Flow | S01 đến S05 |
| Alternative Flow | AF-04-03, 07, 10, 12 |
| Business Rules | BRR-04-15, 16, 20 |
| Acceptance Criteria | AC-04-14, 15, 17 |

Cơ chế business key, unique constraint và transaction cụ thể sẽ được xác định trong Software Design.

#### 13.3.9. SIG-FR-04-09 - Kiểm soát xung đột và lỗi

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-09 |
| Tác nhân | Hệ thống |
| Kích hoạt | Phát hiện lỗi, thay đổi phiên bản hoặc xung đột trạng thái |
| Input | Hồ sơ, phiên bản, trạng thái hiện tại và thông tin lỗi |
| Tham số | request_id, request_version, request_state, event_id, error_code, error_message |
| Xử lý | Kiểm tra dữ liệu hiện tại, ngăn cập nhật trái phép và ghi nhận lỗi |
| Output | Failed, Conflict hoặc trạng thái chờ đối soát phù hợp |
| Ràng buộc | Không ghi đè trạng thái kết thúc bất thường; không công nhận kết quả chưa đầy đủ |
| Main Flow | S01 đến S05 |
| Alternative Flow | AF-04-02, 07, 08, 09, 10, 12 |
| Business Rules | BRR-04-04, 09, 16, 17, 18 |
| Acceptance Criteria | AC-04-03, 07, 09, 12, 15, 16, 17, 23 |

Chính sách xử lý đồng thời, retry và phục hồi phải được xác nhận trước khi triển khai.

#### 13.3.10. SIG-FR-04-10 - Đồng bộ kết quả với hồ sơ nguồn

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-10 |
| Tác nhân | Hệ thống, phân hệ liên quan |
| Kích hoạt | Có kết quả nghiệp vụ cần trả về hồ sơ nguồn |
| Input | Hồ sơ ký, trạng thái, file kết quả và tham chiếu hồ sơ nguồn |
| Tham số | request_id, request_version, source_record_ref, integration_event_id, payload_version, integration_status |
| Xử lý | Trả kết quả đúng hồ sơ nguồn, kiểm tra phản hồi và kiểm soát xử lý trùng |
| Output | integration_status và tham chiếu kết quả đồng bộ |
| Ràng buộc | Không tự đánh dấu đồng bộ thành công khi chưa xác nhận; không tạo hiệu ứng trùng |
| Main Flow | S05 |
| Alternative Flow | AF-04-03, 12 |
| Business Rules | BRR-04-15, 18, 20 |
| Acceptance Criteria | AC-04-14, 17 |

Chức năng được áp dụng khi hồ sơ ký có liên kết với hồ sơ nguồn.

Nếu chưa có tích hợp thực tế, phải ghi nhận Pending và không sử dụng mock để tuyên bố hoàn thành end-to-end.

#### 13.3.11. SIG-FR-04-11 - Tra cứu và tải bộ chứng cứ

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-11 |
| Tác nhân | Quản lý hồ sơ, người dùng được cấp quyền |
| Kích hoạt | Người dùng yêu cầu xem hoặc tải dữ liệu |
| Input | Hồ sơ ký, bộ chứng cứ và ngữ cảnh quyền truy cập |
| Tham số | request_id, evidence_package_ref, final_document_ref, actor_context, company_context |
| Xử lý | Kiểm tra quyền tại máy chủ và cung cấp dữ liệu trong phạm vi được phép |
| Output | Dữ liệu tra cứu, file tải hoặc kết quả từ chối truy cập |
| Ràng buộc | Không cho phép vượt quyền qua URL trực tiếp, RPC, export hoặc tác vụ nền |
| Main Flow | Sau S05 |
| Alternative Flow | AF-04-11 |
| Business Rules | BRR-04-19, 21, 24 |
| Acceptance Criteria | AC-04-18, 19, 22 |

#### 13.3.12. SIG-FR-04-12 - Ghi nhận Audit Trail

| Thuộc tính | Đặc tả |
| --- | --- |
| Mã | SIG-FR-04-12 |
| Tác nhân | Hệ thống |
| Kích hoạt | Phát sinh thao tác nhạy cảm hoặc sự kiện nghiệp vụ |
| Input | Hồ sơ, tác nhân, sự kiện, trạng thái và kết quả xử lý |
| Tham số | request_id, actor_ref, event_type, event_time, previous_state, new_state, reason, correlation_id, processing_result |
| Xử lý | Ghi nhận lịch sử và liên kết với hồ sơ tương ứng |
| Output | audit_event_ref và dữ liệu phục vụ truy vết |
| Ràng buộc | Không ghi secret; không cho phép thay đổi trái quyền; không tự tuyên bố audit bất biến |
| Main Flow | S01 đến S05 |
| Alternative Flow | Các luồng ngoại lệ có sự kiện cần ghi nhận |
| Business Rules | BRR-04-12, 18, 21, 22, 23, 24 |
| Acceptance Criteria | AC-04-20, 21, 22, 23 |

### 13.4. Nguyên tắc triển khai

- Kiểm tra điều kiện nghiệp vụ tại máy chủ.
- Kiểm tra quyền trên mọi đường truy cập dữ liệu.
- Kiểm tra phiên bản và trạng thái trước khi cập nhật.
- Bảo đảm tính nhất quán giữa trạng thái Completed và dữ liệu chứng cứ.
- Kiểm soát callback lặp và xử lý đồng thời.
- Bảo toàn file gốc và quyết định ký đã xác nhận.
- Không sử dụng kết quả mock để tuyên bố tích hợp thực tế thành công.
- Không tự xác nhận giá trị pháp lý của chữ ký hoặc chứng cứ.
- Không coi việc tạo, sửa, xóa dữ liệu đơn thuần là hoàn thành yêu cầu nghiệp vụ.

### 13.5. Tổng hợp Functional Requirements

| Nội dung | Số lượng |
| --- | --- |
| Functional Requirement nguồn | 1 |
| Functional Requirements chi tiết | 12 |
| Functional Requirements ưu tiên Must | 12 |

Các mã SIG-FR-04-01 đến SIG-FR-04-12 là mã phân rã đề xuất của PMP-36.

Tên model, field, API, transaction và phương án lưu trữ cụ thể sẽ được xác định trong Software Design.

## 14. Acceptance Criteria

### 14.1. Tiêu chí chấp nhận nguồn

SIG-AC-04: Chỉ hồ sơ đủ các lượt bắt buộc mới được coi hoàn tất.

SIG-RQ-CORE-04 bổ sung các điều kiện:

- Chỉ hoàn thành khi đủ tuyến ký và chứng cứ.
- Một người ký từ chối thì hồ sơ không được hoàn thành.
- Tải bộ chứng cứ theo quyền.
- Hash tài liệu kết quả có thể kiểm tra.
- Không tự tuyên bố đạt chứng thư hoặc chữ ký số pháp lý.

### 14.2. Quy ước đặc tả

Các Acceptance Criteria chi tiết được mô tả theo cấu trúc Given - When - Then.

- Given: Điều kiện và dữ liệu ban đầu.
- When: Hành động hoặc sự kiện kích hoạt.
- Then: Kết quả mong đợi có thể kiểm tra.

Acceptance Criteria là căn cứ nghiệm thu chức năng, không phải kết quả kiểm thử thực tế.

### 14.3. Danh sách Acceptance Criteria

| Mã AC | Given - Điều kiện ban đầu | When - Hành động | Then - Kết quả mong đợi | FR liên quan |
| --- | --- | --- | --- | --- |
| SIG-AC-04-01 | Có kết quả lượt ký đã xác nhận, đúng hồ sơ, người ký và phiên bản | Hệ thống tiếp nhận kết quả | Kết quả được xác minh hợp lệ và chuyển sang đánh giá tuyến ký | FR-04-01 |
| SIG-AC-04-02 | Kết quả lượt ký chưa xác nhận hoặc không khớp người ký, lượt ký hay kết quả xác minh | Hệ thống tiếp nhận kết quả | Từ chối sử dụng kết quả; không mở lượt tiếp theo hoặc hoàn thành hồ sơ dựa trên kết quả đó | FR-04-01 |
| SIG-AC-04-03 | Quyết định ký thuộc phiên bản tài liệu cũ hoặc không phù hợp | Hệ thống xử lý quyết định trên phiên bản hiện tại | Không áp dụng quyết định sang phiên bản khác; ghi nhận sai lệch | FR-04-01, 06, 09 |
| SIG-AC-04-04 | Hồ sơ còn ít nhất một lượt ký bắt buộc chưa hoàn thành | Hệ thống đánh giá điều kiện hoàn thành | Hồ sơ không được chuyển Completed | FR-04-02, 03, 07 |
| SIG-AC-04-05 | Tuyến ký tuần tự còn lượt tiếp theo đủ điều kiện | Lượt ký hiện tại hoàn thành hợp lệ | Chỉ mở lượt tiếp theo theo thứ tự đã xác nhận; không mở vượt lượt | FR-04-03 |
| SIG-AC-04-06 | Nhóm ký song song còn lượt bắt buộc chưa hoàn thành | Một lượt trong nhóm hoàn thành | Hệ thống tiếp tục chờ hoặc mở lượt theo chính sách; không hoàn thành hồ sơ | FR-04-03 |
| SIG-AC-04-07 | Có ít nhất một quyết định từ chối đã xác nhận | Hệ thống đánh giá hoặc xử lý hoàn thành tuyến | Hồ sơ không Completed; chuyển xử lý theo SIG-MF-05 và bảo toàn quyết định đã xảy ra | FR-04-02, 07, 09 |
| SIG-AC-04-08 | Hồ sơ đủ điều kiện tạo tài liệu kết quả | Hệ thống tạo file kết quả | File kết quả được tạo riêng; nội dung và checksum file gốc không bị thay đổi | FR-04-04, 06 |
| SIG-AC-04-09 | Quá trình tạo file kết quả gặp lỗi | Hệ thống xử lý hoàn thành tuyến | Không Completed; không công bố file chưa hoàn chỉnh; ghi nhận lỗi | FR-04-04, 09 |
| SIG-AC-04-10 | Hồ sơ có đầy đủ dữ liệu ký và file kết quả | Hệ thống tổng hợp bộ chứng cứ | Các thành phần bắt buộc đầy đủ và truy vết được toàn bộ quyết định ký | FR-04-05, 07 |
| SIG-AC-04-11 | File kết quả và hash đã được ghi nhận | Người có quyền yêu cầu kiểm tra hash của file không bị thay đổi | Hash tính lại khớp với hash đã ghi nhận; trả Match | FR-04-06 |
| SIG-AC-04-12 | Bộ chứng cứ thiếu thành phần bắt buộc hoặc hash không khớp trước khi hoàn thành | Hệ thống kiểm tra điều kiện cuối cùng | Không Completed; ghi nhận lỗi; không tự sửa hash để bỏ qua sai lệch | FR-04-05, 06, 07, 09 |
| SIG-AC-04-13 | Tất cả lượt bắt buộc đã hoàn thành, không có quyết định từ chối, file kết quả và chứng cứ hợp lệ, các điều kiện lưu trữ và tích hợp bắt buộc đã được đáp ứng | Hệ thống thực hiện hoàn thành hồ sơ | Hồ sơ chuyển Completed; lưu được file kết quả, hash và bộ chứng cứ liên kết đúng phiên bản | FR-04-07 |
| SIG-AC-04-14 | Một sự kiện hoặc callback đã được xử lý thành công | Hệ thống nhận lại cùng sự kiện | Không tạo thêm quyết định, chứng cứ, file kết quả hoặc gửi lại lượt ký; không tạo hiệu ứng tích hợp trùng | FR-04-03, 04, 05, 08, 10 |
| SIG-AC-04-15 | Có hai tác vụ cùng xử lý hoàn thành hoặc hồ sơ thay đổi trạng thái đồng thời | Các tác vụ thực hiện cập nhật | Chỉ có kết quả nghiệp vụ hợp lệ theo chính sách; không tạo chứng cứ trùng hoặc ghi đè trạng thái trái phép | FR-04-04, 07, 08, 09 |
| SIG-AC-04-16 | Lưu file kết quả hoặc bộ chứng cứ thất bại | Hệ thống thực hiện S05 | Không Completed khi dữ liệu bắt buộc chưa được lưu hợp lệ; lỗi có thể đối soát | FR-04-07, 09 |
| SIG-AC-04-17 | Hồ sơ nguồn chưa phản hồi hoặc tích hợp gặp lỗi | Hệ thống gửi kết quả hoặc thực hiện retry | Không tự ghi nhận đồng bộ thành công; lưu thông tin đối soát và không tạo hiệu ứng trùng | FR-04-08, 09, 10 |
| SIG-AC-04-18 | Người dùng có quyền khai thác hồ sơ và bộ chứng cứ | Người dùng tra cứu, tải hoặc kiểm tra hash | Hệ thống cung cấp đúng dữ liệu trong phạm vi quyền được cấp | FR-04-06, 11 |
| SIG-AC-04-19 | Người dùng không có quyền đối với hồ sơ hoặc chứng cứ | Người dùng truy cập qua giao diện, URL trực tiếp, RPC hoặc export | Hệ thống từ chối tại máy chủ; không tiết lộ dữ liệu trái quyền | FR-04-01, 06, 11 |
| SIG-AC-04-20 | Phát sinh thao tác nhạy cảm hoặc thay đổi trạng thái | Hệ thống thực hiện thao tác | Ghi nhận được tác nhân, thời điểm, sự kiện, kết quả, trạng thái trước và sau, lý do khi áp dụng | FR-04-05, 12 |
| SIG-AC-04-21 | Hệ thống chưa có căn cứ xác minh chữ ký số pháp lý hoặc tính bất biến tuyệt đối | Người dùng xem kết quả, bộ chứng cứ hoặc tài liệu mô tả hệ thống | Không xuất hiện tuyên bố không có căn cứ về giá trị pháp lý, chứng thư số hoặc tính bất biến | FR-04-04, 06, 12 |
| SIG-AC-04-22 | Quá trình xử lý sử dụng token, OTP, mật khẩu hoặc khóa tích hợp | Hệ thống tạo audit hoặc xuất bộ chứng cứ | Không để lộ các giá trị bí mật trong dữ liệu xuất hoặc log không được phép | FR-04-05, 11, 12 |
| SIG-AC-04-23 | Hồ sơ đã Completed nhưng file kết quả bị thay đổi hoặc không thể kiểm tra | Người có quyền hoặc hệ thống thực hiện kiểm tra toàn vẹn | Phát hiện Mismatch hoặc Unavailable, ghi nhận sự cố, không tự sửa hash hoặc che giấu sai lệch | FR-04-06, 09, 12 |

Trong các bảng, FR-04-XX là dạng viết tắt của SIG-FR-04-XX và AC-04-XX là dạng viết tắt của SIG-AC-04-XX.

### 14.4. Phân nhóm Acceptance Criteria

| Nhóm kiểm thử | Acceptance Criteria |
| --- | --- |
| Xác minh kết quả và phiên bản | AC-04-01 đến 03 |
| Điều kiện hoàn thành và điều phối tuyến ký | AC-04-04 đến 07 |
| Tài liệu kết quả và bộ chứng cứ | AC-04-08 đến 13 |
| Idempotency, concurrency và lưu trữ | AC-04-14 đến 16 |
| Tích hợp hồ sơ nguồn | AC-04-17 |
| Phân quyền và truy cập | AC-04-18, 19 |
| Audit, giới hạn pháp lý và bảo mật | AC-04-20 đến 22 |
| Sự cố toàn vẹn sau hoàn thành | AC-04-23 |

### 14.5. Dữ liệu kiểm thử nghiệp vụ đề xuất

| Mã dữ liệu | Dữ liệu kiểm thử | Acceptance Criteria liên quan |
| --- | --- | --- |
| TD-04-01 | Hồ sơ có hai lượt ký bắt buộc, một lượt chưa hoàn thành | AC-04-04 |
| TD-04-02 | Hồ sơ có hai lượt ký tuần tự A và B | AC-04-05 |
| TD-04-03 | Hồ sơ có nhóm ký song song còn lượt chưa hoàn thành | AC-04-06 |
| TD-04-04 | Hồ sơ có một người ký từ chối | AC-04-07 |
| TD-04-05 | Hồ sơ đủ tuyến ký và bộ chứng cứ hợp lệ | AC-04-08, 10, 11, 13 |
| TD-04-06 | Hồ sơ có bộ chứng cứ thiếu dữ liệu bắt buộc | AC-04-12 |
| TD-04-07 | File kết quả bị thay đổi trước hoặc sau khi hoàn thành | AC-04-12, 23 |
| TD-04-08 | Cùng một callback được gửi nhiều lần | AC-04-14 |
| TD-04-09 | Hai tác vụ đồng thời xử lý hoàn thành hoặc thu hồi hồ sơ | AC-04-15 |
| TD-04-10 | Lỗi khi tạo hoặc lưu file kết quả | AC-04-09, 16 |
| TD-04-11 | Hồ sơ nguồn không phản hồi | AC-04-17 |
| TD-04-12 | Người dùng có quyền và người dùng không có quyền | AC-04-18, 19 |
| TD-04-13 | Quyết định ký thuộc phiên bản tài liệu cũ | AC-04-03 |
| TD-04-14 | Sự kiện có dữ liệu xác minh hoặc thông tin tích hợp nhạy cảm | AC-04-20, 22 |
| TD-04-15 | Kết quả lượt ký chưa xác nhận hoặc không khớp người ký | AC-04-01, 02 |
| TD-04-16 | Hệ thống chưa có chứng nhận hoặc cơ chế xác minh pháp lý tương ứng | AC-04-21 |

Các dữ liệu trên là kịch bản kiểm thử đề xuất, chưa phải dữ liệu thực nghiệm.

### 14.6. Điều kiện nghiệm thu chức năng

Chức năng SIG-FR-04 chỉ được coi đáp ứng yêu cầu khi:

- Các điều kiện hoàn thành tuyến ký được kiểm tra tại máy chủ.
- Hồ sơ thiếu lượt bắt buộc hoặc có người ký từ chối không được Completed.
- Tài liệu kết quả và bộ chứng cứ được tạo, lưu và truy vết đúng.
- Hash tài liệu kết quả có thể kiểm tra lại.
- Callback lặp không tạo hiệu ứng nghiệp vụ trùng.
- Xung đột và lỗi xử lý không làm sai trạng thái hồ sơ.
- Quyền tra cứu và tải chứng cứ được kiểm tra thực tế.
- Các yêu cầu tích hợp được kiểm chứng với hồ sơ nguồn thực tế khi thuộc phạm vi triển khai.
- Các chính sách Pending G0 được xác nhận trước khi kiểm thử theo phương án tương ứng.

Không sử dụng kết quả tạo, sửa, xóa dữ liệu đơn thuần để tuyên bố hoàn thành nghiệp vụ.

Mock chỉ được sử dụng để kiểm thử hợp đồng tích hợp, không được sử dụng để tuyên bố tích hợp end-to-end thành công.

### 14.7. Trạng thái kiểm thử

| Nội dung | Số lượng hoặc trạng thái |
| --- | --- |
| Acceptance Criteria nguồn | SIG-AC-04 |
| Acceptance Criteria chi tiết | 23 |
| Kịch bản dữ liệu kiểm thử đề xuất | 16 |
| Acceptance Criteria đã kiểm thử thực tế | 0 |
| Trạng thái kiểm thử | Not Executed |
| Gate G0 | Pending |

PMP-36 là nhiệm vụ phân tích và đặc tả yêu cầu.

Việc nghiệm thu tài liệu PMP-36 không đồng nghĩa với việc chức năng SIG-FR-04 đã được lập trình hoặc kiểm thử thành công.

Kết quả kiểm thử thực tế sẽ được cập nhật trong giai đoạn Software Testing.

## 15. Requirements Traceability Matrix

### 15.1. Mục đích

Requirements Traceability Matrix (RTM) được xây dựng nhằm bảo đảm khả năng truy vết giữa yêu cầu nguồn, Business Rules, Main Flow, Alternative Flow, Functional Requirements và Acceptance Criteria.

RTM hỗ trợ:

- Kiểm tra độ bao phủ yêu cầu.
- Phát hiện yêu cầu chưa được đặc tả.
- Phát hiện quy tắc nghiệp vụ chưa có tiêu chí kiểm tra.
- Đánh giá ảnh hưởng khi thay đổi yêu cầu.
- Hỗ trợ Software Design, Software Programming và Software Testing.
- Hỗ trợ reviewer kiểm tra tính nhất quán của tài liệu.

### 15.2. Quy ước mã định danh

| Mã viết tắt | Mã đầy đủ |
| --- | --- |
| BRR-04-XX | SIG-BRR-04-XX |
| FR-04-XX | SIG-FR-04-XX |
| AF-04-XX | SIG-AF-04-XX |
| AC-04-XX | SIG-AC-04-XX |
| CORE-XX | SIG-RQ-CORE-XX |
| G0-BRR-XX | SIG-G0-BRR-XX |
| DEC-XX | SIG-G0-DEC-XX |
| S01 đến S05 | Các bước thuộc SIG-MF-04 |

Các mã viết tắt chỉ được sử dụng để giảm độ dài của bảng truy vết.

### 15.3. Truy vết yêu cầu nguồn

| Yêu cầu nguồn | Nội dung liên quan | Functional Requirements chi tiết | Acceptance Criteria chi tiết |
| --- | --- | --- | --- |
| SIG-BR-03 | Quản lý kết quả ký và chứng cứ | FR-04-01 đến 12 | AC-04-01 đến 23 |
| SIG-UR-04 | Hoàn thành tuyến và lưu bộ chứng cứ | FR-04-01 đến 12 | AC-04-01 đến 23 |
| SIG-FR-04 | Hoàn thành tuyến và truy vết quyết định ký | FR-04-01 đến 12 | AC-04-01 đến 23 |
| SIG-MF-04 | Luồng hoàn thành tuyến và lưu chứng cứ | FR-04-01 đến 10, 12 | AC-04-01 đến 17, 20 |
| SIG-AC-04 | Chỉ hoàn thành khi đủ lượt bắt buộc | FR-04-02, 03, 07 | AC-04-04, 05, 06, 13 |
| SIG-RQ-CORE-04 | Quyết định ký, hash tài liệu kết quả và audit evidence | FR-04-02, 04, 05, 06, 07, 11, 12 | AC-04-07 đến 13, 18 đến 23 |

Các yêu cầu chi tiết bổ sung được truy vết đến những yêu cầu nguồn liên quan về phân quyền, phiên bản, tích hợp và xử lý đồng thời.

### 15.4. Business Rules Traceability Matrix

| Business Rule | Main Flow hoặc Alternative Flow | Functional Requirements | Acceptance Criteria |
| --- | --- | --- | --- |
| BRR-04-01 | S01, AF-04-01 | FR-04-01 | AC-04-01, 02 |
| BRR-04-02 | S01, AF-04-01, 02 | FR-04-01 | AC-04-01, 02, 03 |
| BRR-04-03 | S01, AF-04-01, 11 | FR-04-01 | AC-04-01, 02 |
| BRR-04-04 | S01, S04, AF-04-02, 07 | FR-04-01, 06, 09 | AC-04-03 |
| BRR-04-05 | S02, S03, AF-04-04, 05 | FR-04-02, 03 | AC-04-04, 05, 06 |
| BRR-04-06 | S02, S03, S05 | FR-04-02, 03, 07 | AC-04-04, 13 |
| BRR-04-07 | S03, AF-04-04 | FR-04-03 | AC-04-05 |
| BRR-04-08 | S03, AF-04-05 | FR-04-03 | AC-04-06 |
| BRR-04-09 | S01, S02, AF-04-06, 07 | FR-04-02, 07, 09 | AC-04-07, 15 |
| BRR-04-10 | S04, AF-04-08 | FR-04-04 | AC-04-08, 09 |
| BRR-04-11 | S04, AF-04-02, 08 | FR-04-04, 06 | AC-04-08 |
| BRR-04-12 | S04, AF-04-09 | FR-04-05, 12 | AC-04-10, 12, 20 |
| BRR-04-13 | S04, S05, AF-04-09 | FR-04-06 | AC-04-11, 12, 23 |
| BRR-04-14 | S02, S04, S05, AF-04-09, 10 | FR-04-02, 05, 06, 07 | AC-04-04, 07, 10, 12, 13, 16 |
| BRR-04-15 | S01 đến S05, AF-04-03 | FR-04-03, 04, 05, 08, 10 | AC-04-14 |
| BRR-04-16 | S01 đến S05, AF-04-07 | FR-04-04, 07, 08, 09 | AC-04-15 |
| BRR-04-17 | S04, S05, AF-04-08, 09, 10 | FR-04-04, 07, 09 | AC-04-09, 12, 16 |
| BRR-04-18 | S01 đến S05, AF-04-07, 12 | FR-04-09, 10, 12 | AC-04-15, 16, 17, 20, 23 |
| BRR-04-19 | S05, AF-04-10 | FR-04-07, 11 | AC-04-13, 16, 18 |
| BRR-04-20 | S05, AF-04-03, 12 | FR-04-08, 10 | AC-04-14, 17 |
| BRR-04-21 | S01, S05, sau S05, AF-04-11 | FR-04-06, 11, 12 | AC-04-18, 19, 22 |
| BRR-04-22 | S01 đến S05 | FR-04-05, 12 | AC-04-20 |
| BRR-04-23 | S04, S05, sau S05 | FR-04-04, 06, 12 | AC-04-21 |
| BRR-04-24 | S04, S05, sau S05 | FR-04-05, 11, 12 | AC-04-20, 22; tiêu chí chính sách bổ sung Pending G0 |

BRR-04-24 có các nội dung chính sách chưa được xác nhận.

Các Acceptance Criteria hiện tại chỉ bao phủ phần yêu cầu đã xác định. Tiêu chí kiểm thử cụ thể về thời hạn lưu trữ, cơ chế bảo toàn tính bất biến và các tham số chính sách sẽ được bổ sung sau G0.

### 15.5. Main Flow Traceability Matrix

| Main Flow | Business Rules trọng tâm | Functional Requirements | Acceptance Criteria |
| --- | --- | --- | --- |
| S01 | BRR-04-01 đến 04, 15, 16, 21 | FR-04-01, 08, 09, 12 | AC-04-01, 02, 03, 07, 14, 15, 20 |
| S02 | BRR-04-05, 06, 09, 14 | FR-04-02, 08, 09, 12 | AC-04-04, 07, 14, 15, 20 |
| S03 | BRR-04-07, 08, 15 | FR-04-03, 08, 09, 12 | AC-04-04, 05, 06, 14, 15, 20 |
| S04 | BRR-04-10 đến 18, 23, 24 | FR-04-04, 05, 06, 08, 09, 12 | AC-04-08 đến 12, 14, 15, 20, 21, 22 |
| S05 | BRR-04-14, 17 đến 24 | FR-04-06, 07, 08, 09, 10, 12 | AC-04-12 đến 17, 20, 21, 22 |
| Sau S05 | BRR-04-13, 19, 21 đến 24 | FR-04-06, 11, 12 | AC-04-11, 18 đến 23 |

### 15.6. Alternative Flow Traceability Matrix

| Alternative Flow | Functional Requirements | Acceptance Criteria |
| --- | --- | --- |
| AF-04-01 | FR-04-01 | AC-04-02 |
| AF-04-02 | FR-04-01, 06, 09 | AC-04-03 |
| AF-04-03 | FR-04-03, 04, 05, 08, 10 | AC-04-14 |
| AF-04-04 | FR-04-02, 03 | AC-04-04, 05 |
| AF-04-05 | FR-04-02, 03 | AC-04-04, 06 |
| AF-04-06 | FR-04-02, 07, 09 | AC-04-07 |
| AF-04-07 | FR-04-08, 09 | AC-04-15 |
| AF-04-08 | FR-04-04, 09 | AC-04-09 |
| AF-04-09 | FR-04-05, 06, 07, 09 | AC-04-12 |
| AF-04-10 | FR-04-07, 08, 09 | AC-04-16 |
| AF-04-11 | FR-04-01, 06, 11 | AC-04-19 |
| AF-04-12 | FR-04-08, 09, 10 | AC-04-17 |

FR-04-12 được áp dụng bổ sung đối với các luồng phát sinh sự kiện cần ghi nhận theo AC-04-20.

### 15.7. Evidence Package Traceability Matrix

| Thành phần chứng cứ | Functional Requirements | Acceptance Criteria |
| --- | --- | --- |
| EV-04-01 | FR-04-05, 07 | AC-04-10, 13 |
| EV-04-02 | FR-04-04, 05, 06 | AC-04-08, 10, 12 |
| EV-04-03 | FR-04-02, 03, 05 | AC-04-04, 05, 06, 10 |
| EV-04-04 | FR-04-01, 05, 08 | AC-04-01, 02, 07, 10, 14 |
| EV-04-05 | FR-04-01, 05 | AC-04-01, 02, 10, 22 |
| EV-04-06 | FR-04-04, 06, 07 | AC-04-08, 09, 11, 12, 13, 16, 23 |
| EV-04-07 | FR-04-05, 12 | AC-04-10, 20, 21, 22 |
| EV-04-08 | FR-04-08, 10 | AC-04-14, 17 |

FR-04-11 áp dụng đối với việc khai thác các thành phần bộ chứng cứ theo quyền, tương ứng AC-04-18 và AC-04-19.

### 15.8. Tổng hợp độ bao phủ yêu cầu

| Đối tượng | Tổng số | Có liên kết truy vết | Tỷ lệ liên kết |
| --- | --- | --- | --- |
| Business Rules | 24 | 24 | 100% |
| Main Flow Steps | 5 | 5 | 100% |
| Alternative Flows | 12 | 12 | 100% |
| Functional Requirements | 12 | 12 | 100% |
| Acceptance Criteria | 23 | 23 | 100% |
| Evidence Components | 8 | 8 | 100% |

Công thức:

Tỷ lệ liên kết = Số đối tượng có liên kết truy vết / Tổng số đối tượng x 100%.

Tỷ lệ trên chỉ phản ánh sự tồn tại của liên kết truy vết trong tài liệu.

Không đồng nghĩa với việc toàn bộ chính sách đã được xác nhận, chức năng đã được triển khai hoặc kiểm thử đạt yêu cầu.

### 15.9. Truy vết đến Software Testing

Các Acceptance Criteria tại mục 14 sẽ được sử dụng làm căn cứ xây dựng Test Case trong giai đoạn Software Testing.

Mỗi Test Case cần xác định:

- Mã Test Case.
- Functional Requirement liên quan.
- Acceptance Criteria liên quan.
- Business Rule liên quan.
- Dữ liệu kiểm thử.
- Tiền điều kiện.
- Các bước thực hiện.
- Kết quả mong đợi.
- Kết quả thực tế.
- Minh chứng.
- Trạng thái kiểm thử.

Trạng thái hiện tại: Not Executed.

## 16. Chính sách nghiệp vụ và Gate G0

### 16.1. Căn cứ đối chiếu

Tài liệu PMP-56-Business-Policy-G0.md được sử dụng để đối chiếu Business Rules cấp dự án, Decision Log và các chính sách cần xác nhận.

Nguồn tham chiếu:

- Jira: https://dinhthanh413.atlassian.net/browse/PMP-56
- Pull Request: https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20
- Branch: PMP-56-business-policy-g0
- Phiên bản tham chiếu: v0.2.

Các nội dung đối chiếu được sử dụng làm căn cứ phân tích yêu cầu.

Không coi các chính sách trong tài liệu đang review là chính sách đã được phê duyệt.

### 16.2. Đối chiếu Business Rules cấp dự án

| Business Rule PMP-56 | Nội dung | Business Rules PMP-36 | Decision |
| --- | --- | --- | --- |
| SIG-G0-BRR-19 | Xác minh kết quả lượt ký | BRR-04-01, 02, 03 | DEC-03 |
| SIG-G0-BRR-20 | Điều kiện hoàn thành tuyến và chứng cứ | BRR-04-05, 06, 09, 14 | DEC-03, 06 |
| SIG-G0-BRR-21 | Truy vết phiên bản, quyết định, thời điểm, xác minh và file kết quả | BRR-04-02, 12, 13, 19 | DEC-07 |
| SIG-G0-BRR-22 | Ghi nối tiếp và bảo toàn chứng cứ | BRR-04-22, 24 | DEC-07 |
| SIG-G0-BRR-23 | Callback lặp không tạo hiệu ứng trùng | BRR-04-15, 16 | DEC-09 |
| SIG-G0-BRR-24 | Truy vết hồ sơ nguồn và xác nhận tích hợp | BRR-04-18, 19, 20 | DEC-11 |
| SIG-G0-BRR-03 | Không thay đổi file gốc | BRR-04-04, 11 | DEC-05 |
| SIG-G0-BRR-13, 14 | Đúng người ký, lượt ký và phiên bản | BRR-04-01, 02, 03 | DEC-01, 02, 03 |
| SIG-G0-BRR-27 | Bảo toàn quyết định đã xảy ra | BRR-04-09, 22 | DEC-06, 07 |
| SIG-G0-BRR-29 | Xử lý xung đột nguyên tử | BRR-04-16, 17 | DEC-09 |
| SIG-G0-BRR-30 | Kiểm tra quyền tại máy chủ | BRR-04-03, 21 | DEC-08 |
| SIG-G0-BRR-31 | Truy vết thao tác nhạy cảm | BRR-04-22 | DEC-07 |
| SIG-G0-BRR-32 | Hợp đồng tích hợp và chống trùng | BRR-04-15, 20 | DEC-11 |
| SIG-G0-BRR-33 | Không tiết lộ secret | BRR-04-21, 22 | DEC-08, 10 |
| SIG-G0-BRR-34 | Giới hạn tuyên bố pháp lý | BRR-04-23 | DEC-01, 10 |
| SIG-G0-BRR-35 | Xử lý khi phân hệ phụ thuộc bị tắt | BRR-04-17, 18, 20 | DEC-11 |

Các liên kết giữa BRR cấp dự án và BRR chi tiết là kết quả phân tích truy vết của PMP-36.

### 16.3. Decision Traceability Matrix

| Decision | Nội dung | Ảnh hưởng đến PMP-36 | Trạng thái |
| --- | --- | --- | --- |
| SIG-G0-DEC-01 | Phương thức ký | Cách tạo file kết quả và biểu diễn quyết định ký | Pending |
| SIG-G0-DEC-02 | Mức xác minh người ký | Dữ liệu xác minh và điều kiện chấp nhận kết quả lượt ký | Pending |
| SIG-G0-DEC-03 | Thứ tự ký và ký song song | Điều kiện mở lượt và hoàn thành tuyến | Pending |
| SIG-G0-DEC-04 | Thời hạn ký và lời mời | Kiểm tra hiệu lực hồ sơ và kết quả đến muộn | Pending |
| SIG-G0-DEC-05 | Phát hành lại lời mời và hồ sơ | Kiểm soát phiên bản và hồ sơ thay thế | Pending |
| SIG-G0-DEC-06 | Thu hồi hồ sơ | Ngăn hoàn thành hồ sơ đã kết thúc bất thường | Pending |
| SIG-G0-DEC-07 | Lưu trữ bộ chứng cứ | Thành phần, thời hạn lưu và bảo toàn chứng cứ | Pending |
| SIG-G0-DEC-08 | Phân quyền và truy cập | Quyền tra cứu, tải và khai thác chứng cứ | Pending |
| SIG-G0-DEC-09 | Xung đột ký và thu hồi | Concurrency, idempotency và cập nhật trạng thái | Pending |
| SIG-G0-DEC-10 | Giới hạn pháp lý và nhà cung cấp | Phạm vi công nhận tài liệu kết quả và chứng cứ | Pending |
| SIG-G0-DEC-11 | Native/Custom Odoo | Phương án lưu trữ, tích hợp và xử lý phân hệ phụ thuộc | Pending |

DEC-12 và DEC-13 thuộc phạm vi AI-01 và AI-02.

Hai quyết định AI không được sử dụng để thay thế điều kiện hoàn thành tuyến ký hoặc tự tạo quyết định ký.

### 16.4. Danh sách Pending G0 của PMP-36

| Mã Pending | Nội dung cần xác nhận | Decision liên quan | Yêu cầu bị ảnh hưởng |
| --- | --- | --- | --- |
| PEN-04-01 | Phương thức tạo tài liệu kết quả | DEC-01, 10 | FR-04-04 |
| PEN-04-02 | Mức xác minh và dữ liệu xác minh cần lưu | DEC-02 | FR-04-01, 05 |
| PEN-04-03 | Điều kiện hoàn thành nhóm ký tuần tự hoặc song song | DEC-03 | FR-04-02, 03 |
| PEN-04-04 | Xử lý kết quả đến muộn hoặc sai phiên bản | DEC-04, 05, 06, 09 | FR-04-01, 09 |
| PEN-04-05 | Định dạng bộ chứng cứ xuất ra | DEC-07 | FR-04-05, 11 |
| PEN-04-06 | Thời hạn lưu giữ và cơ chế bảo toàn chứng cứ | DEC-07 | FR-04-05, 07, 12 |
| PEN-04-07 | Ma trận quyền khai thác chứng cứ | DEC-08 | FR-04-06, 11 |
| PEN-04-08 | Thuật toán hash và cơ chế bảo vệ hash | DEC-07, 11 | FR-04-06 |
| PEN-04-09 | Cơ chế xử lý đồng thời và chống trùng | DEC-09 | FR-04-08, 09 |
| PEN-04-10 | Phương án lưu trữ trên Odoo Community | DEC-07, 11 | FR-04-05, 07 |
| PEN-04-11 | Hợp đồng tích hợp, retry và đối soát | DEC-09, 11 | FR-04-08, 09, 10 |
| PEN-04-12 | Xử lý sự cố toàn vẹn sau khi Completed | DEC-07, 09 | FR-04-06, 09, 12 |

Các mã PEN-04-XX là danh sách theo dõi chi tiết của PMP-36, không thay thế Pending Register cấp dự án của PMP-56.

Một số nội dung là vấn đề kỹ thuật phát sinh từ phân tích yêu cầu, chưa phải quyết định độc lập trong PMP-56.

### 16.5. Đối chiếu Evidence Package Policy

| Evidence Policy | Pending tương ứng | Decision liên quan |
| --- | --- | --- |
| EPP-04-01 | PEN-04-05 | DEC-07 |
| EPP-04-02 | PEN-04-10 | DEC-07, 11 |
| EPP-04-03 | PEN-04-08 | DEC-07, 11 |
| EPP-04-04 | PEN-04-06 | DEC-07 |
| EPP-04-05 | PEN-04-06 | DEC-07 |
| EPP-04-06 | PEN-04-07 | DEC-08 |
| EPP-04-07 | PEN-04-12 | DEC-07, 09 |
| EPP-04-08 | PEN-04-11 | DEC-09, 11 |

### 16.6. Điều kiện xác nhận G0

Trước khi triển khai các nội dung phụ thuộc chính sách, nhóm cần:

1. Hoàn thiện đối chiếu yêu cầu nghiệp vụ.
2. Đối chiếu kết quả Fit-Gap Odoo 19 Community.
3. Xác định phạm vi Native và Custom.
4. Xác định người có thẩm quyền xác nhận chính sách.
5. Ghi nhận quyết định và căn cứ xác nhận.
6. Cập nhật Decision Log và Pending Register.
7. Cập nhật các FR, BRR và AC bị ảnh hưởng.
8. Rà soát lại Requirements Traceability Matrix.

Không tự chuyển trạng thái Pending thành Confirmed khi chưa có căn cứ.

### 16.7. Trạng thái hiện tại

| Nội dung | Trạng thái |
| --- | --- |
| Business Rules cấp dự án | Đã đối chiếu |
| Decision Log liên quan | Đã xác định mã tham chiếu |
| Chính sách nghiệp vụ | Pending |
| Phương án Native/Custom | Pending |
| Gate G0 | Pending |
| Triển khai chức năng | Chưa thuộc phạm vi PMP-36 |
| Kiểm thử chức năng | Not Executed |

## 17. Dependencies và Risk Register

### 17.1. Phụ thuộc nghiệp vụ và kỹ thuật

| Nhiệm vụ | Nội dung phụ thuộc | Ảnh hưởng đến PMP-36 |
| --- | --- | --- |
| PMP-56 | Business Policy và Gate G0 | Xác nhận các chính sách nghiệp vụ |
| PMP-33 | SIG-UR-01 | Hồ sơ ký, phiên bản tài liệu và tuyến ký |
| PMP-34 | SIG-UR-02 | Lời mời và kết quả xác minh danh tính |
| PMP-35 | SIG-UR-03 | Quyết định ký và dữ liệu đầu vào của MF-04 |
| PMP-37 | SIG-UR-05 | Xử lý từ chối, hết hạn, thu hồi và xung đột |
| PMP-29, PMP-40 | Fit-Gap Odoo 19 Community | Khả năng lưu trữ, phân quyền, audit và tích hợp |
| PMP-42 | Thiết kế model | Cấu trúc dữ liệu và liên kết chứng cứ |
| PMP-43 | Workflow | Điều kiện chuyển trạng thái hồ sơ |
| PMP-44 | ACL và Record Rules | Kiểm soát quyền khai thác chứng cứ |
| PMP-45 | Checksum và kiểm soát phiên bản | Kiểm tra tính toàn vẹn tài liệu |
| PMP-46 | Audit Evidence | Ghi nhận và bảo toàn lịch sử |
| PMP-51 | Tổng hợp SRS | Đồng bộ yêu cầu và RTM cấp hệ thống |
| PMP-52 | Kiểm thử tích hợp PoC | Kiểm chứng các luồng nghiệp vụ liên quan |
| PMP-55 | Tích hợp | Hợp đồng trao đổi dữ liệu với hồ sơ nguồn |

Các phụ thuộc trên bao gồm nhiệm vụ cung cấp đầu vào và nhiệm vụ sử dụng kết quả đặc tả PMP-36 ở giai đoạn tiếp theo.

Không mặc định tất cả nhiệm vụ phụ thuộc phải Done trước khi có thể nghiệm thu tài liệu PMP-36.

Các nội dung chưa được xác nhận phải được ghi nhận rõ ràng và cập nhật khi có kết quả chính thức.

### 17.2. Risk Register

| Mã rủi ro | Nội dung rủi ro | Mức ảnh hưởng đề xuất | Biện pháp kiểm soát |
| --- | --- | --- | --- |
| RISK-04-01 | Hoàn thành hồ sơ khi thiếu lượt ký bắt buộc | High | Kiểm tra điều kiện hoàn thành tại máy chủ |
| RISK-04-02 | Quyết định ký gắn sai phiên bản tài liệu | High | Kiểm tra phiên bản và checksum |
| RISK-04-03 | Callback lặp tạo chứng cứ hoặc file kết quả trùng | High | Kiểm soát idempotency và business key |
| RISK-04-04 | Xung đột giữa hoàn thành và thu hồi hồ sơ | High | Kiểm tra trạng thái, phiên bản và transaction |
| RISK-04-05 | File kết quả hoặc chứng cứ chưa được lưu nhưng hồ sơ đã Completed | High | Kiểm tra điều kiện lưu trữ và tính nhất quán |
| RISK-04-06 | Người không có quyền tải được bộ chứng cứ | High | Kiểm tra ACL, Record Rules và quyền tại máy chủ |
| RISK-04-07 | File kết quả bị thay đổi sau hoàn thành | High | Kiểm tra hash và ghi nhận sự cố |
| RISK-04-08 | Odoo Community không có đầy đủ chức năng Documents hoặc Sign theo yêu cầu | High | Fit-Gap và xác nhận phạm vi Native/Custom |
| RISK-04-09 | Hồ sơ nguồn không nhận được kết quả | Medium | Trạng thái đồng bộ, retry và đối soát |
| RISK-04-10 | Bộ chứng cứ chứa dữ liệu xác minh nhạy cảm | High | Giới hạn dữ liệu, kiểm soát quyền và loại bỏ secret |
| RISK-04-11 | Tuyên bố sai về giá trị pháp lý hoặc tính bất biến | High | Thể hiện giới hạn hệ thống và yêu cầu xác minh |
| RISK-04-12 | Chính sách G0 thay đổi làm sai lệch đặc tả | Medium | Quản lý version, Change Log và RTM |

Mức ảnh hưởng là đánh giá sơ bộ phục vụ phân tích yêu cầu, chưa phải kết quả đánh giá rủi ro đã được phê duyệt.

### 17.3. Truy vết rủi ro

| Rủi ro | Functional Requirements | Acceptance Criteria |
| --- | --- | --- |
| RISK-04-01 | FR-04-02, 07 | AC-04-04, 13 |
| RISK-04-02 | FR-04-01, 06, 09 | AC-04-03 |
| RISK-04-03 | FR-04-08 | AC-04-14 |
| RISK-04-04 | FR-04-08, 09 | AC-04-15 |
| RISK-04-05 | FR-04-07, 09 | AC-04-12, 16 |
| RISK-04-06 | FR-04-11 | AC-04-19 |
| RISK-04-07 | FR-04-06, 09, 12 | AC-04-23 |
| RISK-04-08 | FR-04-05, 07, 10 | AC-04-13, 16, 17; phụ thuộc Fit-Gap |
| RISK-04-09 | FR-04-10 | AC-04-17 |
| RISK-04-10 | FR-04-05, 11, 12 | AC-04-22 |
| RISK-04-11 | FR-04-04, 06, 12 | AC-04-21 |
| RISK-04-12 | FR-04-01 đến 12 | Rà soát AC bị ảnh hưởng sau khi thay đổi chính sách |

### 17.4. Nguyên tắc quản lý thay đổi

Khi có thay đổi từ PMP-56, PMP-40 hoặc các yêu cầu nghiệp vụ liên quan, người phụ trách PMP-36 phải:

1. Xác định nội dung thay đổi và nguồn thay đổi.
2. Xác định các BRR, FR, AF và AC bị ảnh hưởng.
3. Cập nhật đặc tả và sơ đồ nếu cần.
4. Cập nhật Requirements Traceability Matrix.
5. Cập nhật phiên bản và Change Log.
6. Gửi reviewer kiểm tra lại nội dung thay đổi.

Không tự thay đổi yêu cầu nguồn hoặc xác nhận chính sách khi chưa có căn cứ.

## 18. Main Flow Diagram

### 18.1. Thông tin sơ đồ

| Thuộc tính | Nội dung |
| --- | --- |
| Mã sơ đồ | SIG-MF-04 |
| Tên sơ đồ | Signing Completion and Evidence |
| Loại sơ đồ | Business Process Flowchart |
| Công cụ | Draw.io |
| Nhiệm vụ | PMP-36 |
| File nguồn | PMP-36-SIG-MF-04.drawio |
| File hiển thị | PMP-36-SIG-MF-04.svg |

### 18.2. Sơ đồ luồng nghiệp vụ

![SIG-MF-04 - Signing Completion and Evidence](./diagrams/PMP-36-SIG-MF-04.svg)

*Hình 1. Luồng hoàn thành tuyến ký và lưu bộ chứng cứ.*

[File nguồn Draw.io](./diagrams/PMP-36-SIG-MF-04.drawio)

### 18.3. Giải thích sơ đồ

Sơ đồ mô tả quá trình xử lý sau khi hệ thống
tiếp nhận kết quả của một lượt ký.

- S01: Xác minh kết quả lượt ký.
- S02: Kiểm tra các lượt ký bắt buộc còn lại.
- S03: Mở lượt tiếp theo hoặc chờ nhóm ký song song.
- S04: Tạo tài liệu kết quả và bộ chứng cứ.
- S05: Lưu kết quả và cập nhật trạng thái hồ sơ.

Hồ sơ chỉ được chuyển Completed khi đáp ứng
đầy đủ điều kiện nghiệp vụ và chứng cứ bắt buộc.

Nếu hồ sơ còn lượt ký bắt buộc, hệ thống tiếp tục
điều phối hoặc chờ sự kiện mới.

Các trường hợp từ chối, mất hiệu lực, sai phiên bản,
lỗi tạo file, thiếu chứng cứ hoặc lỗi lưu trữ
không được dẫn đến Completed trái điều kiện.

### 18.4. Đối chiếu sơ đồ với đặc tả

| Thành phần sơ đồ | Nội dung tham chiếu |
| --- | --- |
| S01 đến S05 | Mục 10 - Main Flow |
| Các nhánh ngoại lệ | Mục 11 - Alternative Flow |
| Bộ chứng cứ | Mục 12 - Evidence Package |
| Điều kiện xử lý | Mục 13 - Functional Requirements |
| Điều kiện chấp nhận | Mục 14 - Acceptance Criteria |
| Liên kết truy vết | Mục 15 - RTM |
| Chính sách chưa xác nhận | Mục 16 - Gate G0 |

### 18.5. Giới hạn sơ đồ

Sơ đồ thể hiện luồng nghiệp vụ ở mức yêu cầu.

Các cơ chế kiểm tra quyền, idempotency,
concurrency, audit và kiểm soát phiên bản
được áp dụng xuyên suốt quá trình xử lý.

Chi tiết transaction, model, API, retry,
lưu trữ vật lý và tích hợp sẽ được xác định
trong Software Design.

Các chính sách chưa được xác nhận tiếp tục
giữ trạng thái Pending G0.

## 19. Deliverables

### 19.1. Danh sách sản phẩm bàn giao

| STT | Sản phẩm bàn giao | Đường dẫn |
| --- | --- | --- |
| 1 | Tài liệu đặc tả SIG-UR-04 | docs/SRS/PMP-36-SIG-UR-04.md |
| 2 | Sơ đồ luồng nghiệp vụ có thể chỉnh sửa | docs/SRS/diagrams/PMP-36-SIG-MF-04.drawio |
| 3 | Sơ đồ luồng nghiệp vụ dạng SVG | docs/SRS/diagrams/PMP-36-SIG-MF-04.svg |

### 19.2. Nội dung bàn giao

Tài liệu đặc tả bao gồm:

- Phân tích yêu cầu nguồn và phạm vi nghiệp vụ.
- Danh sách tác nhân và thuật ngữ.
- 24 Business Rules.
- 5 Main Flow Steps.
- 12 Alternative Flows.
- 8 thành phần bộ chứng cứ.
- 10 tiêu chí kiểm tra bộ chứng cứ.
- 12 Functional Requirements.
- 23 Acceptance Criteria.
- 16 kịch bản dữ liệu kiểm thử đề xuất.
- Requirements Traceability Matrix.
- 12 nội dung Pending G0.
- 12 rủi ro nghiệp vụ và kỹ thuật.
- Main Flow Diagram.
- Review Checklist.
- Version Control và Change Log.

### 19.3. Phạm vi nghiệm thu

PMP-36 bàn giao tài liệu phân tích và đặc tả yêu cầu
cho nghiệp vụ hoàn thành tuyến ký và lưu bộ chứng cứ.

Nhiệm vụ không bao gồm:

- Lập trình chức năng SIG-FR-04.
- Triển khai model hoặc cơ sở dữ liệu.
- Kiểm thử chức năng thực tế.
- Xác nhận giá trị pháp lý của chữ ký.
- Phê duyệt toàn bộ chính sách Gate G0.

Các nội dung trên sẽ được thực hiện trong các nhiệm vụ
và giai đoạn tương ứng của dự án.

## 20. Self-Review Checklist

### 20.1. Kiểm tra yêu cầu nguồn

- [x] Đã đối chiếu SIG-BR-03.
- [x] Đã đối chiếu SIG-UR-04.
- [x] Đã đối chiếu SIG-FR-04.
- [x] Đã đối chiếu SIG-MF-04.
- [x] Đã đối chiếu SIG-AC-04.
- [x] Đã đối chiếu SIG-RQ-CORE-04.

### 20.2. Kiểm tra nội dung nghiệp vụ

- [x] Xác định đầy đủ phạm vi và tác nhân.
- [x] Business Rules có mã định danh và nguồn tham chiếu.
- [x] Không hoàn thành hồ sơ khi thiếu lượt ký bắt buộc.
- [x] Không hoàn thành hồ sơ khi có người ký từ chối.
- [x] Kiểm soát đúng người ký, lượt ký và phiên bản.
- [x] Phân biệt ký tuần tự và ký song song.
- [x] Không thay đổi tài liệu gốc.
- [x] Kiểm soát callback lặp.
- [x] Kiểm soát xung đột và lỗi xử lý.

### 20.3. Kiểm tra bộ chứng cứ

- [x] Xác định đầy đủ thành phần chứng cứ bắt buộc.
- [x] Truy vết được toàn bộ quyết định ký.
- [x] Có thông tin người ký, thời điểm và kết quả xác minh.
- [x] Có tham chiếu phiên bản tài liệu.
- [x] Có hash tài liệu kết quả và điều kiện kiểm tra.
- [x] Có yêu cầu ghi nhận Audit Trail.
- [x] Có yêu cầu phân quyền tra cứu và tải chứng cứ.
- [x] Không tự tuyên bố tính bất biến tuyệt đối.
- [x] Không tự tuyên bố giá trị pháp lý chưa được xác minh.

### 20.4. Kiểm tra đặc tả chức năng

- [x] Functional Requirements có mã định danh.
- [x] Functional Requirements có Input và Output.
- [x] Functional Requirements có tham số và ràng buộc.
- [x] Acceptance Criteria có kết quả mong đợi rõ ràng.
- [x] Acceptance Criteria bao phủ các trường hợp ngoại lệ chính.
- [x] Không ghi nhận kết quả kiểm thử chưa thực hiện.

### 20.5. Kiểm tra Requirements Traceability Matrix

- [x] Các Business Rules có liên kết truy vết.
- [x] Các Functional Requirements có Acceptance Criteria.
- [x] Main Flow và Alternative Flow có liên kết truy vết.
- [x] Các thành phần chứng cứ có liên kết truy vết.
- [ ] Các mã tham chiếu tồn tại trong tài liệu.
- [ ] Các liên kết FR và AC nhất quán hai chiều.
- [x] Đã đối chiếu Business Rules và Decision Log của PMP-56.

### 20.6. Kiểm tra Main Flow Diagram

- [x] Sơ đồ có đầy đủ S01 đến S05.
- [x] Các điều kiện rẽ nhánh rõ ràng.
- [x] Thiếu lượt ký bắt buộc không dẫn đến Completed.
- [x] Từ chối hoặc mất hiệu lực không dẫn đến Completed.
- [x] Lỗi tạo file hoặc lưu chứng cứ được xử lý.
- [x] Có nhánh xử lý lỗi tích hợp.
- [x] File Draw.io có cấu trúc hợp lệ.
- [x] File SVG hiển thị đúng trong Markdown.

### 20.7. Kiểm tra quản lý tài liệu

- [x] Tên file và đường dẫn tham chiếu đúng quy định.
- [x] Các chính sách chưa xác nhận giữ Pending G0.
- [x] Có danh sách sản phẩm bàn giao.
- [ ] Có Reviewer Checklist.
- [ ] Có Version Control.
- [ ] Có Change Log.
- [ ] Không chứa mật khẩu, token hoặc dữ liệu nhạy cảm.

## 21. Reviewer Checklist

### 21.1. Thông tin review

| Thuộc tính | Nội dung |
| --- | --- |
| Nhiệm vụ | PMP-36 |
| Người thực hiện | Trần Đình Thành |
| Reviewer | Nguyễn Huỳnh Thiên Phúc |
| Phiên bản review | v0.1 |
| Ngày review | Pending |
| Kết quả review | Pending |

### 21.2. Nội dung nghiệm thu

| STT | Tiêu chí nghiệm thu | Kết quả |
| --- | --- | --- |
| 1 | Đối chiếu đúng các yêu cầu nguồn | Pending |
| 2 | Phạm vi và tác nhân được xác định rõ | Pending |
| 3 | Business Rules đầy đủ và có nguồn tham chiếu | Pending |
| 4 | Main Flow đúng nghiệp vụ SIG-MF-04 | Pending |
| 5 | Alternative Flow xử lý các ngoại lệ cần thiết | Pending |
| 6 | Điều kiện hoàn thành tuyến ký rõ ràng | Pending |
| 7 | Thành phần bộ chứng cứ đầy đủ | Pending |
| 8 | Yêu cầu hash và tính toàn vẹn rõ ràng | Pending |
| 9 | Yêu cầu phân quyền và Audit Trail phù hợp | Pending |
| 10 | Functional Requirements có Input, Output và ràng buộc | Pending |
| 11 | Acceptance Criteria có thể sử dụng để xây dựng Test Case | Pending |
| 12 | Requirements Traceability Matrix nhất quán | Pending |
| 13 | Sơ đồ Draw.io phù hợp với đặc tả | Pending |
| 14 | Các chính sách chưa xác nhận được ghi nhận Pending G0 | Pending |
| 15 | Không có tuyên bố pháp lý hoặc kết quả kiểm thử thiếu căn cứ | Pending |
| 16 | Sản phẩm bàn giao, phiên bản và Change Log đầy đủ | Pending |

### 21.3. Review Feedback

| Mã Feedback | Nội dung | Mục liên quan | Hướng xử lý | Trạng thái |
| --- | --- | --- | --- | --- |
| FB-04-01 | Reviewer yêu cầu rà soát 7 nhóm nội dung: sơ đồ, FR, bộ chứng cứ, AF, AC, RTM và Change Log | Mục 10–15, 18, 22–23 | Đối chiếu các mục đã có, đồng bộ thông tin bàn giao và yêu cầu reviewer xác nhận nội dung còn thiếu cụ thể | In Progress |

### 21.4. Kết luận review

Kết quả review: Pending.

Reviewer thực hiện đối chiếu tài liệu với yêu cầu Jira,
tài liệu nguồn và sản phẩm bàn giao trên Pull Request.

Nếu đạt yêu cầu, reviewer thực hiện Approve.

Nếu chưa đạt yêu cầu, reviewer ghi nhận nội dung cần
chỉnh sửa và thực hiện Request Changes.

Việc nghiệm thu tài liệu không đồng nghĩa với xác nhận
Gate G0 hoặc nghiệm thu chức năng đã triển khai.

## 22. Version Control

### 22.1. Thông tin quản lý phiên bản

| Thuộc tính | Nội dung |
| --- | --- |
| Document ID | PMP-36-SIG-UR-04 |
| Document Type | Software Requirements Specification |
| Current Version | v0.1 |
| Author | Trần Đình Thành |
| Reviewer | Nguyễn Huỳnh Thiên Phúc |
| Created Date | 2026-12-20 |
| Last Updated | 2026-12-20 |
| Document Status | Draft |
| Review Status | Pending |
| Gate G0 | Pending |
| Testing Status | Not Executed |

### 22.2. Quản lý mã nguồn và tài liệu

| Thuộc tính | Nội dung |
| --- | --- |
| Jira Issue | PMP-36 |
| Repository | project_management_plan_cnpm_2026 |
| Branch | PMP-36-signing-completion-final |
| Target Branch | main |
| Pull Request | https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/26 |
| Merge Status | Not Merged |

Jira:

https://dinhthanh413.atlassian.net/browse/PMP-36

GitHub Repository:

https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026

### 22.3. Quy tắc quản lý thay đổi

- Mọi thay đổi tài liệu phải được quản lý bằng Git.
- Commit message phải chứa mã nhiệm vụ PMP-36.
- Không chỉnh sửa trực tiếp trên nhánh main.
- Thay đổi nội dung nghiệp vụ phải cập nhật RTM.
- Thay đổi Main Flow phải cập nhật sơ đồ tương ứng.
- Các nội dung chỉnh sửa theo feedback phải cập nhật Change Log.
- Tài liệu chỉ được xác nhận Approved sau khi reviewer nghiệm thu.

### 22.4. Quy ước phiên bản

| Phiên bản | Ý nghĩa |
| --- | --- |
| v0.1 | Bản đặc tả đầu tiên gửi review |
| v0.2 | Bản chỉnh sửa sau feedback lần thứ nhất |
| v0.3 | Bản chỉnh sửa tiếp theo nếu cần |
| v1.0 | Phiên bản baseline chính thức khi được xác nhận |

Không tự nâng phiên bản hoặc thay đổi trạng thái phê duyệt
khi chưa có nội dung thay đổi hoặc căn cứ tương ứng.

## 23. Change Log

| Version | Date | Author | Description | Review Status |
| --- | --- | --- | --- | --- |
| v0.1 | 2026-12-20 | Trần Đình Thành | Initial specification of SIG-UR-04, including business rules, main flow, alternative flows, evidence package, functional requirements, acceptance criteria, RTM, G0 policy mapping and business process diagram. | Pending |

### 23.1. Nội dung phiên bản v0.1

Phiên bản v0.1 bao gồm:

- Phân tích yêu cầu SIG-UR-04.
- Xây dựng Business Rules Register.
- Đặc tả Main Flow và Alternative Flow.
- Xác định dữ liệu nghiệp vụ và bộ chứng cứ.
- Đặc tả Functional Requirements và Acceptance Criteria.
- Xây dựng Requirements Traceability Matrix.
- Đối chiếu Business Policy và Decision Log của PMP-56.
- Xác định các nội dung Pending G0.
- Phân tích phụ thuộc và rủi ro.
- Xây dựng sơ đồ SIG-MF-04 bằng Draw.io.
- Hoàn thiện các nội dung phục vụ review và quản lý phiên bản.

### 23.2. Trạng thái phiên bản

Phiên bản v0.1 là bản đặc tả yêu cầu đầu tiên
được chuẩn bị để gửi reviewer nghiệm thu.

Các chính sách chưa được xác nhận tiếp tục giữ Pending G0.

Kết quả triển khai và kiểm thử thực tế sẽ được ghi nhận
trong các nhiệm vụ tương ứng của dự án.

---
