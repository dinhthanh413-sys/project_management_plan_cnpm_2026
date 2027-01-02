
# PMP-34 — ĐẶC TẢ YÊU CẦU PHÁT HÀNH LỜI MỜI VÀ XÁC MINH NGƯỜI KÝ

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
| --- | --- |
| Dự án | CNPM 2026 — Odoo ERP |
| Phân hệ | Sign |
| Mã nhiệm vụ | PMP-34 |
| Business Requirement | SIG-BR-02 |
| User Requirement | SIG-UR-02 |
| Functional Requirement | SIG-FR-02 |
| Main Flow | SIG-MF-02 |
| Acceptance Criteria | SIG-AC-02 |
| Core Requirement | SIG-RQ-CORE-02 |
| Người thực hiện | Trần Đình Thành |
| Reviewer | Nguyễn Huỳnh Thiên Phúc |
| Sprint | Sprint 2 |
| Deadline | 20/12/2026 |
| Ngày lập bản nháp | 18/12/2026 |
| Phiên bản | v0.5 |
| Ngày cập nhật | 02/01/2027 |
| Trạng thái | Draft |
| Baseline kỹ thuật | Odoo 19.0 Community |
| Gate | Sign Core: Go cho phân tích và thiết kế PoC; AI: Conditional Go cho thiết kế và chuẩn bị dữ liệu, No-Go cho huấn luyện khi chưa đủ điều kiện; triển khai nghiệp vụ chính thức chờ xác nhận; Gate G0 chưa Passed. |
| Phạm vi | Software Requirements |

---

## 2. Mục tiêu

### 2.1. Mục tiêu nghiệp vụ

Phân tích và đặc tả yêu cầu phát hành lời mời ký và xác minh danh tính người ký trong hệ thống Odoo Sign.

Bảo đảm lời mời được phát hành đúng hồ sơ, đúng phiên bản tài liệu, đúng đối tượng và có thời hạn hiệu lực xác định.

Người truy cập đường dẫn lời mời không mặc nhiên được phép ký nếu chưa đáp ứng điều kiện xác minh danh tính, quyền truy cập và thứ tự ký.

### 2.2. Mục tiêu kỹ thuật

- Xác định tác nhân và trách nhiệm.
- Xác định dữ liệu đầu vào và đầu ra.
- Xây dựng Business Rules Register.
- Đặc tả Main Flow và Alternative Flow.
- Bóc tách Functional Requirements.
- Xác định Acceptance Criteria có khả năng kiểm chứng.
- Xây dựng Requirements Traceability Matrix.
- Tách quyết định thiết kế PoC khỏi điều kiện cần xác nhận trước triển khai.
- Cung cấp đầu vào cho thiết kế, lập trình và kiểm thử.

### 2.3. Vấn đề cần giải quyết

Nếu hệ thống chỉ phát hành một đường dẫn và cho phép bất kỳ người nào biết đường dẫn thực hiện ký, các rủi ro sau có thể xảy ra:

- Người khác ký thay người được chỉ định.
- Lời mời hết hạn vẫn được sử dụng.
- Lời mời đã sử dụng bị dùng lại để ký.
- Người ký thực hiện thao tác khi chưa đến lượt.
- Quyết định ký áp dụng sai phiên bản tài liệu.
- Phát hành lại lời mời làm phát sinh người ký trùng.
- Thông tin xác thực bị lộ qua log hoặc dữ liệu xuất.

SIG-UR-02 được phân tích nhằm kiểm soát các rủi ro trên trước khi người ký thực hiện quyết định ký.

---

## 3. Tài liệu nguồn và căn cứ phân tích

### 3.1. Danh sách nguồn

| Mã nguồn | Tài liệu | Phạm vi sử dụng |
| --- | --- | --- |
| SRC-01 | Sign/REQUIREMENTS.md | Nguồn yêu cầu chính của phân hệ Sign |
| SRC-02 | Jira PMP-34 | Phạm vi, sản phẩm bàn giao và điều kiện nghiệm thu |
| SRC-03 | PMP-33 — SIG-UR-01 | Đầu vào hồ sơ và tuyến ký |
| SRC-04 | [PMP-56 — baseline G0 đã merge PR #20, 30/12/2026](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md) | Quyết định phân tích và thiết kế PoC, các đề xuất Pending và giới hạn triển khai |
| SRC-05 | Odoo 18 — Sign Documentation | Nguồn tham khảo được dẫn trong REQUIREMENTS.md |
| SRC-06 | CUSTOMIZATION_GUIDE.md | Hướng dẫn triển khai custom cần đối chiếu ở giai đoạn thiết kế |

### 3.2. Vị trí yêu cầu trong tài liệu nguồn chính

| Mục | Nội dung |
| --- | --- |
| Mục 3 | Tác nhân và phân quyền |
| Mục 4 | Dữ liệu và vòng đời nghiệp vụ |
| Mục 5 | SIG-FR-02 và các quy tắc chung |
| Mục 6 | SIG-MF-02 và SIG-AC-02 |
| Mục 8 | Bảo mật, toàn vẹn, truy vết và nghiệm thu |
| Mục 9 | Giả định, giới hạn và điểm cần chốt |
| Mục 11 | Phần mềm tham khảo và các điểm xác nhận G0 |
| Mục 12 | SIG-RQ-CORE-02 |

### 3.3. Nguyên tắc sử dụng nguồn

- Giữ nguyên các mã FR, MF, AC và RQ từ REQUIREMENTS.md.
- SIG-BR-02 và SIG-UR-02 được sử dụng theo phạm vi quản lý yêu cầu trên Jira.
- Các mã Business Rule, Functional Requirement chi tiết, Alternative Flow và Acceptance Criteria chi tiết trong tài liệu này là mã phân rã phục vụ quản lý yêu cầu.
- Không trình bày mã phân rã như mã có sẵn trong tài liệu nguồn.
- Không tự xác nhận các chính sách chưa được phê duyệt.
- Không suy diễn tính năng Odoo Enterprise thành khả năng có sẵn của Odoo Community.
- Không tuyên bố đã triển khai hoặc kiểm thử runtime khi chưa có minh chứng.

### 3.4. Liên kết tham chiếu

- Jira PMP-34: https://dinhthanh413.atlassian.net/browse/PMP-34
- Jira PMP-33: https://dinhthanh413.atlassian.net/browse/PMP-33
- Jira PMP-56: https://dinhthanh413.atlassian.net/browse/PMP-56
- Jira PMP-35: https://dinhthanh413.atlassian.net/browse/PMP-35
- PMP-33 PR: [https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/19](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/19)
- PMP-56 PR: https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20
- Odoo Sign tham khảo: https://www.odoo.com/documentation/18.0/applications/productivity/sign.html
PMP-33 và PMP-56 được tham chiếu ở trạng thái bản nháp chờ nghiệm thu. Nội dung liên quan phải được cập nhật nếu reviewer yêu cầu thay đổi.

---

## 4. Phạm vi nghiệp vụ

### 4.1. Trong phạm vi

- Kiểm tra điều kiện phát hành hồ sơ.
- Kiểm tra quyền người phát hành.
- Kiểm tra dữ liệu bắt buộc.
- Chuyển hồ sơ sang trạng thái chờ ký.
- Tạo lời mời hoặc liên kết có thời hạn.
- Gửi hoặc cung cấp lời mời qua phương thức được xác nhận.
- Kiểm tra hiệu lực lời mời.
- Xác minh danh tính người ký.
- Kiểm soát quyền xem tài liệu.
- Kiểm soát quyền thực hiện thao tác ký.
- Kiểm tra thứ tự ký.
- Xử lý lời mời hết hạn hoặc không hợp lệ.
- Xử lý phát hành lại lời mời.
- Kiểm soát việc sử dụng lại lời mời đã dùng.
- Ghi nhận các sự kiện nghiệp vụ cần truy vết.

### 4.2. Ngoài phạm vi

- Chuẩn bị hồ sơ và tuyến ký: PMP-33.
- Thực hiện quyết định ký hoặc từ chối: PMP-35.
- Hoàn thành tuyến ký và lưu bộ chứng cứ: PMP-36.
- Xử lý vòng đời từ chối, hết hạn hoặc thu hồi hồ sơ: PMP-37.
- Huấn luyện và tích hợp model AI.
- Triển khai dịch vụ chữ ký số.
- Thiết kế database chi tiết.
- Lập trình Python, XML và Odoo ORM.
- Kiểm thử runtime trên Odoo.

### 4.3. Ranh giới nghiệp vụ

Đầu vào của SIG-MF-02 là hồ sơ đã được chuẩn bị đầy đủ từ SIG-MF-01.

Đầu ra của SIG-MF-02 là người ký được xác minh trong phạm vi hồ sơ và được cấp quyền phù hợp.

SIG-MF-02 không tự ghi nhận quyết định ký hoặc chuyển hồ sơ sang trạng thái hoàn tất.

---

## 5. Thuật ngữ và định nghĩa

| Thuật ngữ | Định nghĩa |
| --- | --- |
| Signing Request | Hồ sơ hoặc yêu cầu ký |
| Signer | Người được chỉ định thực hiện ký |
| Invitation | Lời mời thực hiện ký |
| Invitation Token | Giá trị dùng để nhận diện và kiểm tra lời mời |
| Identity Reference | Tham chiếu đến danh tính người được chỉ định |
| Authentication | Xác thực danh tính |
| Authorization | Kiểm tra quyền truy cập và thực hiện thao tác |
| Authentication Policy | Chính sách xác minh danh tính |
| Expiration | Thời điểm hết hiệu lực |
| Reissue | Phát hành lại lời mời |
| Checksum | Giá trị hỗ trợ kiểm tra tính toàn vẹn tài liệu |
| Replay | Sử dụng lại yêu cầu hoặc thông tin đã sử dụng |
| Idempotency | Xử lý lặp không tạo thêm tác động nghiệp vụ ngoài ý muốn |
| ACL | Cơ chế kiểm soát quyền truy cập |
| Audit Trail | Dữ liệu truy vết thao tác nghiệp vụ |
| RTM | Requirements Traceability Matrix |
| G0 | Gate xác định phạm vi, chính sách và tính khả thi |

Authentication thành công không đồng nghĩa Authorization thành công.

Người dùng có danh tính hợp lệ vẫn phải được kiểm tra quyền đối với hồ sơ, phiên bản tài liệu và lượt ký tương ứng.

---

## 6. Tác nhân và trách nhiệm

### 6.1. Danh sách tác nhân

| Mã | Tác nhân | Trách nhiệm |
| --- | --- | --- |
| ACT-01 | Người khởi tạo | Phát hành lời mời theo quyền được cấp |
| ACT-02 | Người ký | Nội bộ đăng nhập Odoo; bên ngoài truy cập lời mời hợp lệ và xác minh OTP trước khi xem; thực hiện quyết định đúng lượt theo DEC-02/06 |
| ACT-03 | Quản lý hồ sơ | Theo dõi và xử lý nghiệp vụ theo chính sách |
| SYS-01 | Hệ thống Odoo Sign | Kiểm tra điều kiện, phát hành lời mời và kiểm soát quyền |
| EXT-01 | Dịch vụ xác minh hoặc thông báo | Tác nhân hỗ trợ nếu được lựa chọn tại G0 |

EXT-01 là thành phần dự kiến, chưa xác nhận nhà cung cấp hoặc cơ chế tích hợp.

### 6.2. Ma trận trách nhiệm nghiệp vụ

| Thao tác | Người khởi tạo | Người ký | Quản lý hồ sơ | Hệ thống |
| --- | --- | --- | --- | --- |
| Yêu cầu phát hành | Theo quyền | Không | Theo policy | Kiểm tra |
| Tạo lời mời | Yêu cầu | Không | Theo policy | Xử lý |
| Truy cập lời mời | Theo quyền | Theo lời mời | Theo policy | Kiểm tra |
| Xác minh danh tính | Không thay người ký | Thực hiện | Không mặc nhiên thay thế | Xác minh |
| Phát hành lại | Theo quyền | Yêu cầu | Theo policy | Xử lý |
| Cấp quyền thao tác | Không tự cấp trái policy | Không | Theo policy | Kiểm tra và áp dụng |

Đây là ma trận trách nhiệm ở mức phân tích nghiệp vụ, không phải ACL kỹ thuật đã được phê duyệt.

---

## 7. Business Requirement và User Requirement

### 7.1. SIG-BR-02 — Business Requirement

Doanh nghiệp cần quản lý việc phát hành lời mời ký và xác minh người ký nhằm bảo đảm chỉ đối tượng phù hợp mới được thực hiện thao tác trên đúng hồ sơ và đúng phiên bản tài liệu.

Nội dung trên là diễn giải nghiệp vụ phục vụ PMP-34, cần đối chiếu với Business Requirement trên Jira khi hoàn thiện SRS tổng hợp.

### 7.2. SIG-UR-02 — User Requirement

Người khởi tạo cần phát hành lời mời ký cho các đối tượng đã được xác định trong tuyến ký.

Người ký nội bộ đăng nhập Odoo, có quyền trên hồ sơ, đúng lượt và phiên bản để xem; người ký bên ngoài sử dụng lời mời còn hiệu lực và xác minh OTP trước khi xem. Quyết định ký hoặc từ chối phải tuân theo DEC-02/06 và điều kiện tại mục 10.8.

### 7.3. Giá trị nghiệp vụ

- Giảm nguy cơ ký sai danh tính.
- Kiểm soát thời hạn lời mời.
- Bảo đảm đúng hồ sơ và phiên bản tài liệu.
- Kiểm soát thứ tự ký.
- Hạn chế sử dụng lại lời mời trái quy định.
- Hỗ trợ truy vết quá trình phát hành và xác minh.

---

## 8. Business Rules Register

### 8.1. Quy ước mã

Mã quy tắc chi tiết sử dụng định dạng:

`SIG-BRR-02-XX`

Trong đó:

- SIG: Phân hệ Sign.
- BRR: Business Rules Register.
- 02: Phạm vi SIG-UR-02.
- XX: Số thứ tự quy tắc.

Các mã này được tạo để phân rã và truy vết yêu cầu, không thay thế mã nguồn.

### 8.2. Danh sách Business Rules

| Mã | Nội dung quy tắc | Nguồn | Trạng thái |
| --- | --- | --- | --- |
| SIG-BRR-02-01 | Chỉ người có quyền mới được phát hành lời mời ký. | SRC-01, mục 3 và 6 | Specified |
| SIG-BRR-02-02 | Hồ sơ phải hoàn chỉnh và phương thức xác minh đã được cấu hình trước khi phát hành. | SRC-01, mục 6 | Specified |
| SIG-BRR-02-03 | Lời mời phải gắn đúng hồ sơ, phiên bản tài liệu, người ký và lượt ký. | SRC-01, mục 4, 5 và 12; DEC-02/05 | Derived |
| SIG-BRR-02-04 | Hồ sơ được chuyển sang trạng thái chờ ký trong quy trình phát hành. | SRC-01, mục 6 | Specified |
| SIG-BRR-02-05 | Lời mời hoặc liên kết phải có thời hạn hiệu lực. | SRC-01, mục 6 và 12 | Specified |
| SIG-BRR-02-06 | Người ký phải được xác minh theo phương thức đã được xác nhận. | SRC-01, mục 6 và 12 | Specified |
| SIG-BRR-02-07 | Biết URL hoặc token không đủ để được cấp quyền xem hay thực hiện quyết định ký; áp dụng điều kiện theo loại người ký. | SRC-01, SIG-AC-02; DEC-02/08 | Specified |
| SIG-BRR-02-08 | Xác minh thất bại không cấp quyền thao tác từ lần xác minh đó; giới hạn thử theo DEC-04. Người ngoài chưa xác minh thành công không được xem tài liệu. Thời gian khóa và đặt lại bộ đếm là Pending. | SRC-01, mục 6, SIG-MF-02; DEC-02/04 | Specified |
| SIG-BRR-02-09 | Lời mời hết hạn không được cấp quyền xem hoặc thực hiện quyết định từ lời mời, kể cả đã xác minh trước đó. Máy chủ kiểm tra tại thời điểm thao tác; cấp lại theo DEC-04/05/08. | SRC-01, mục 12, SIG-RQ-CORE-02 | Specified |
| SIG-BRR-02-10 | Token đã sử dụng để ký không được sử dụng để ghi nhận quyết định ký lần nữa. | SRC-01, mục 12 | Specified |
| SIG-BRR-02-11 | Việc cấp lại lời mời phải được thực hiện theo quyền. | SRC-01, mục 6 | Specified |
| SIG-BRR-02-12 | Cấp lại chỉ khi hồ sơ còn hiệu lực, đúng lượt đang mở, giữ nguyên hồ sơ, phiên bản, người ký và lượt; vô hiệu token cũ khi cấp mới, không tạo người ký hoặc quyết định trùng. | SRC-01, mục 12, SIG-RQ-CORE-02; DEC-05 | Specified |
| SIG-BRR-02-13 | Không ghi token, mật khẩu hoặc secret vào log. | SRC-01, mục 8 và 12 | Specified |
| SIG-BRR-02-14 | Chỉ người đúng lượt, đúng phiên bản, đủ quyền và đáp ứng mức xác minh theo loại quyết định được ký hoặc từ chối (DEC-02/03/06). | SRC-01, mục 5; DEC-02/03/06 | Specified |
| SIG-BRR-02-15 | Quyền truy cập phải được kiểm tra tại máy chủ, kể cả khi mở URL trực tiếp. | SRC-01, mục 3 và 8 | Specified |
| SIG-BRR-02-16 | Không áp dụng lời mời hoặc quyết định ký của phiên bản cũ cho phiên bản tài liệu mới. | SRC-01, mục 5 và RQ-CORE-01 | Derived |
| SIG-BRR-02-17 | Gửi lại cùng yêu cầu không được tạo thêm tác động nghiệp vụ ngoài ý muốn. | SRC-01, mục 8 | Specified |
| SIG-BRR-02-18 | Các thao tác nhạy cảm phải truy vết được người thao tác, thời điểm, trạng thái trước/sau và lý do theo SIG-G0-BRR-31/DEC-07; gồm phát hành, cấp lại/vô hiệu lời mời, xác minh thành công/thất bại và thay đổi quyền liên quan; không ghi OTP rõ, token hoặc secret. | SRC-01, mục 8; SRC-04, SIG-G0-BRR-31/DEC-07 | Specified |
| SIG-BRR-02-19 | Không tự khẳng định mọi phương thức ký và xác minh có giá trị pháp lý tương đương. | SRC-01, mục 5 và 9 | Specified |

### 8.3. Giải thích trạng thái

| Trạng thái | Ý nghĩa |
| --- | --- |
| Specified | Quy tắc được nêu trực tiếp trong nguồn |
| Derived | Quy tắc được phân tích từ các yêu cầu liên quan |
| Proposed | Nội dung đề xuất cần được xác nhận |
| Pending | Chính sách hoặc quyết định chưa được xác nhận |
| Confirmed | Đã được người có thẩm quyền xác nhận và có minh chứng |

Specified không đồng nghĩa với việc mọi tham số chính sách liên quan đã được Confirmed.

### 8.4. Đối chiếu với PMP-56

| Nhóm quy tắc PMP-34 | Nội dung liên quan tại PMP-56 |
| --- | --- |
| BRR-02-01, 11, 15 | Quyền phát hành, phát hành lại và kiểm soát truy cập |
| BRR-02-03, 16 | Phiên bản và tính toàn vẹn tài liệu |
| BRR-02-05, 09, 10 | Thời hạn và chống sử dụng lại lời mời |
| BRR-02-06, 07, 08 | Xác minh danh tính |
| BRR-02-12, 17 | Không tạo dữ liệu trùng khi gửi lại |
| BRR-02-13 | Bảo mật secret |
| BRR-02-14 | Thứ tự ký |
| BRR-02-18 | SIG-G0-BRR-31 (DEC-07) → BRR-02-18 → FR-02-11 → AC-02-19; truy vết hành động nhạy cảm |
| BRR-02-19 | Giới hạn pháp lý |

Đối chiếu mã BRR cụ thể theo SRC-04: BRR-07–15 (phát hành, xác minh, thời hạn và quyết định), BRR-25–28 (vòng đời, cấp lại và hồ sơ thay thế), BRR-30–35 (quyền, bảo mật). Các đề xuất Pending không được coi là quy tắc đã chốt.

---

## 9. Phân tích dữ liệu nghiệp vụ

### 9.1. Dữ liệu đầu vào

| Mã | Dữ liệu | Ý nghĩa | Ràng buộc |
| --- | --- | --- | --- |
| IN-01 | Signing Request Reference | Tham chiếu hồ sơ | Hồ sơ tồn tại và đủ điều kiện |
| IN-02 | Document Version | Phiên bản tài liệu | Gắn đúng hồ sơ |
| IN-03 | Document Checksum | Giá trị kiểm tra toàn vẹn | Phù hợp phiên bản |
| IN-04 | Signer Reference | Tham chiếu người ký | Thuộc tuyến ký |
| IN-05 | Signer Role | Vai trò người ký | Theo cấu hình hồ sơ |
| IN-06 | Signing Order | Thứ tự ký | Theo chính sách được duyệt |
| IN-07 | Issuer Identity | Danh tính người phát hành | Có quyền phát hành |
| IN-08 | Authentication Policy | Chính sách xác minh | Đã được cấu hình |
| IN-09 | Expiration Policy | Chính sách thời hạn | Theo quyết định G0 |
| IN-10 | Invitation Token | Giá trị nhận diện lời mời | Có thời hạn và được bảo vệ |
| IN-11 | Recipient Identity Reference | Tham chiếu danh tính người nhận | Gắn đúng người ký |
| IN-12 | Verification Input | Dữ liệu phục vụ xác minh | Theo phương thức đã chốt |

### 9.2. Dữ liệu đầu ra

| Mã | Dữ liệu | Ý nghĩa |
| --- | --- | --- |
| OUT-01 | Issuance Result | Kết quả kiểm tra và phát hành |
| OUT-02 | Signing Request Status | Trạng thái hồ sơ sau phát hành |
| OUT-03 | Invitation Reference | Tham chiếu lời mời |
| OUT-04 | Invitation Expiration | Thời điểm hết hiệu lực |
| OUT-05 | Notification Result | Kết quả gửi hoặc cung cấp lời mời |
| OUT-06 | Verification Result | Kết quả xác minh gắn đúng người, hồ sơ, phiên bản, lượt; hiệu lực không vượt hạn OTP tương ứng |
| OUT-07 | Access Decision | Kết quả kiểm tra quyền truy cập |
| OUT-08 | Reissue Result | Kết quả phát hành lại |
| OUT-09 | Audit Information | Thông tin truy vết theo chính sách |

### 9.3. Lưu ý về dữ liệu

Các tên dữ liệu trên là tên logic phục vụ đặc tả yêu cầu.

Chưa xác định tên field Python, tên bảng PostgreSQL, kiểu dữ liệu vật lý hoặc cấu trúc model Odoo.

Việc lựa chọn cấu trúc lưu trữ token và cơ chế xác minh thuộc giai đoạn thiết kế bảo mật.

---

## 10. Main Flow — SIG-MF-02

### 10.1. Thông tin luồng

| Thuộc tính | Nội dung |
| --- | --- |
| Mã | SIG-MF-02 |
| Tên | Phát hành lời mời và xác minh người ký |
| Tác nhân chính | Người khởi tạo, Người ký |
| Kích hoạt | Người khởi tạo phát hành |
| Tiền điều kiện | Hồ sơ hoàn chỉnh và phương thức xác minh đã cấu hình |
| Yêu cầu liên quan | SIG-FR-02 |
| Hậu điều kiện | Người ký được xác minh trong phạm vi hồ sơ |
| Acceptance Criteria | SIG-AC-02 |
| Core Requirement | SIG-RQ-CORE-02 |

### 10.2. Main Flow gốc

Theo mục 6 của Sign/REQUIREMENTS.md:

1. Kiểm tra quyền phát hành và dữ liệu bắt buộc.
2. Chuyển hồ sơ sang chờ ký.
3. Tạo lời mời hoặc liên kết có thời hạn.
4. Người ký xác minh bằng phương thức đã chốt.
5. Cấp quyền xem và thao tác đúng lượt.

### 10.3. Main Flow Diagram

![SIG-MF-02 — Phát hành lời mời và xác minh người ký](diagrams/PMP-34-SIG-MF-02.svg)

*Hình 1. Main Flow Diagram — SIG-MF-02.*

[File Draw.io gốc](diagrams/PMP-34-SIG-MF-02.drawio)

Sơ đồ Swimlane mô tả nhánh truy cập bằng lời mời (người ký bên ngoài) với ba tác nhân: Người khởi tạo, Hệ thống Odoo Sign và Người ký. Nhánh nội bộ đăng nhập Odoo áp dụng S04–S05 theo DEC-02 và không cần OTP để xem. Nhánh “Chỉ xem/Không cho ký” chỉ áp dụng nếu có quyền xem độc lập hợp lệ theo DEC-08; không cấp quyền xem cho Signer chưa đến lượt chỉ vì có lời mời. Điều kiện chi tiết tại mục 10.7–10.8 có giá trị áp dụng.

Sơ đồ thể hiện:

- Năm bước nghiệp vụ chính S01–S05.
- Kiểm tra điều kiện phát hành hồ sơ.
- Tạo và cung cấp lời mời có thời hạn.
- Kiểm tra hiệu lực lời mời.
- Xác minh danh tính người ký.
- Kiểm soát quyền xem và thứ tự ký.
- Xử lý các nhánh ngoại lệ.
- Kiểm soát việc thử lại xác minh theo chính sách.

Các luồng ngoại lệ được đặc tả chi tiết tại Mục 11.

Theo DEC-01–05 và DEC-08, chỉ mở lượt tuần tự khi đủ quyền, đúng phiên bản. Người nội bộ xác minh OTP khi ký; người ngoài có thể dùng kết quả OTP đã xác minh khi xem cho một quyết định đúng lượt nếu còn hiệu lực, không nhập lại mã đã dùng. Xem mục 17 và SIG-MF-03.

### 10.4. Đặc tả bước S01

**Mã:** SIG-MF-02-S01

**Tên:** Kiểm tra quyền phát hành và dữ liệu bắt buộc.

**Tác nhân:** Người khởi tạo, hệ thống.

**Input:**

- Tham chiếu hồ sơ.
- Danh tính người phát hành.
- Phiên bản và checksum.
- Tuyến ký.
- Chính sách xác minh.
- Chính sách thời hạn.

**Xử lý:**

1. Kiểm tra hồ sơ tồn tại.
2. Kiểm tra quyền phát hành.
3. Kiểm tra hồ sơ đủ dữ liệu bắt buộc.
4. Kiểm tra phiên bản tài liệu.
5. Kiểm tra cấu hình xác minh và thời hạn.
6. Xác định hồ sơ đủ điều kiện phát hành.

**Output:** Kết quả kiểm tra điều kiện phát hành.

**Ngoại lệ:**

- Không có quyền phát hành.
- Hồ sơ thiếu dữ liệu.
- Phiên bản không phù hợp.
- Chưa có cấu hình xác minh hợp lệ.

**Kết quả:** Chỉ tiếp tục S02 khi đáp ứng điều kiện phát hành.

### 10.5. Đặc tả bước S02

**Mã:** SIG-MF-02-S02

**Tên:** Chuyển hồ sơ sang chờ ký.

**Tác nhân:** Hệ thống.

**Input:**

- Hồ sơ đã vượt qua S01.
- Trạng thái hiện tại.
- Phiên bản hồ sơ.

**Xử lý:**

1. Kiểm tra lại trạng thái và phiên bản.
2. Chuyển Draft sang Waiting khi phát hành hợp lệ, mở lượt đầu theo DEC-03.
3. Bảo đảm quá trình phát hành không áp dụng sai phiên bản.
4. Kiểm soát lỗi giữa bước chuyển trạng thái và tạo lời mời; gửi thông báo lỗi là sự kiện riêng, không tự thay đổi trạng thái, có thể cấp lại theo DEC-05.

**Output:** Hồ sơ được chuyển sang trạng thái Waiting trong quy trình phát hành thành công.

**Ngoại lệ:**

- Hồ sơ đã bị thay đổi.
- Trạng thái không cho phép phát hành.
- Phát sinh lỗi trong quá trình xử lý.

**Kết quả:** Không báo phát hành thành công nếu trạng thái hồ sơ và kết quả tạo lời mời không nhất quán.

Cơ chế transaction, rollback và xử lý lỗi chi tiết được xác định tại Software Design.

### 10.6. Đặc tả bước S03

**Mã:** SIG-MF-02-S03

**Tên:** Tạo lời mời hoặc liên kết có thời hạn.

**Tác nhân:** Hệ thống.

**Input:**

- Tham chiếu hồ sơ.
- Phiên bản tài liệu.
- Người ký.
- Tham chiếu danh tính người nhận.
- Chính sách thời hạn.
- Chính sách gửi lời mời.

**Xử lý:**

1. Xác định đối tượng nhận lời mời.
2. Tạo lời mời hoặc liên kết gắn đúng hồ sơ.
3. Gắn lời mời với phiên bản tài liệu, người ký và đúng lượt; chỉ cấp quyền thao tác cho lượt đang mở.
4. Xác định hạn lời mời mặc định 7 ngày từ phát hành lời mời, không vượt hạn hồ sơ (mặc định 30 ngày từ phát hành hồ sơ).
5. Gửi hoặc cung cấp lời mời qua phương thức được duyệt.
6. Ghi nhận kết quả phát hành và thông báo; Sent chỉ là sự kiện gửi, không phải trạng thái hồ sơ. Gửi lỗi không tự thay đổi trạng thái.
7. Bảo vệ token và thông tin xác thực.

**Output:**

- Tham chiếu lời mời.
- Thời hạn hiệu lực.
- Kết quả gửi hoặc cung cấp lời mời.

**Ngoại lệ:**

- Không tạo được lời mời.
- Không gửi được thông báo.
- Phát hiện yêu cầu phát hành trùng.

**Kết quả:** Lời mời được tạo đúng đối tượng, có thời hạn và không làm phát sinh người ký trùng.

### 10.7. Đặc tả bước S04

**Mã:** SIG-MF-02-S04

**Tên:** Người ký xác minh bằng phương thức đã chốt.

**Tác nhân:** Người ký, hệ thống.

**Input:**

- Phiên đăng nhập Odoo (nội bộ) hoặc Invitation Token (bên ngoài).
- Recipient Identity Reference.
- Authentication Policy.
- Dữ liệu xác minh.

**Xử lý:**

1. Phân loại người ký: nội bộ đăng nhập Odoo; bên ngoài truy cập qua lời mời.
2. Nội bộ: kiểm tra phiên đăng nhập và quyền trên hồ sơ. Bên ngoài: kiểm tra lời mời tại máy chủ.
3. Kiểm tra đúng người, hồ sơ, phiên bản và lượt ký; người ngoài phải có lời mời gắn với các thông tin này.
4. Kiểm tra hồ sơ còn hiệu lực, đúng lượt đang mở; với lời mời, kiểm tra thời hạn, trạng thái đã dùng hoặc bị vô hiệu.
5. Nếu không hợp lệ, chuyển luồng ngoại lệ tương ứng và không cấp quyền từ yêu cầu đó.
6. Nội bộ: đăng nhập và kiểm tra quyền đủ cho điều kiện xác minh khi xem; OTP chỉ bắt buộc khi ký. Bên ngoài: xác minh OTP theo kênh khai báo trước khi xem.
7. Đối chiếu danh tính với người được chỉ định; OTP và kết quả xác minh phải gắn đúng người, hồ sơ, phiên bản, lượt ký.
8. Ghi nhận kết quả xác minh, không ghi OTP rõ hoặc token vào log; kết quả OTP không vượt thời hạn mã tương ứng.
9. Nếu xác minh thất bại, chuyển SIG-AF-02-09; không cấp quyền từ lần xác minh thất bại.
10. Khi đáp ứng điều kiện xác minh theo loại người ký, chuyển S05 để kiểm tra cấp quyền.

**Output:** Kết quả kiểm tra đăng nhập hoặc kết quả xác minh OTP theo loại người ký, gắn phạm vi hồ sơ và lượt.

**Ngoại lệ:**

- Lời mời không hợp lệ.
- Lời mời hết hạn.
- Token đã được sử dụng để ký.
- Xác minh thất bại.
- Danh tính không phù hợp.
- Dịch vụ xác minh không khả dụng.

**Kết quả:** Không cấp quyền dựa trên URL hoặc token đơn thuần khi chưa đáp ứng yêu cầu xác minh.

### 10.8. Đặc tả bước S05

**Mã:** SIG-MF-02-S05

**Tên:** Cấp quyền xem và thao tác đúng lượt.

**Tác nhân:** Hệ thống, người ký.

**Input:**

- Kết quả xác minh.
- Tham chiếu người ký.
- Trạng thái hồ sơ.
- Phiên bản tài liệu.
- Thứ tự ký.
- Chính sách phân quyền.

**Xử lý:**

1. Kiểm tra loại người ký, quyền trên hồ sơ, phiên bản, trạng thái còn hiệu lực và đúng lượt đang mở.
2. Nội bộ: kiểm tra đăng nhập Odoo; bên ngoài: kiểm tra lời mời còn hiệu lực, đúng người, hồ sơ, phiên bản, lượt và OTP đã xác minh thành công trước khi cấp quyền xem.
3. Kiểm tra quyền tại máy chủ, kể cả truy cập URL trực tiếp hoặc API.
4. Cấp quyền xem theo DEC-02/08; không mặc nhiên cấp quyền quyết định từ quyền xem.
5. Khi ký, nội bộ phải xác minh OTP thành công; bên ngoài phải có kết quả OTP còn hiệu lực cho đúng lượt. Kết quả OTP khi xem có thể dùng cho một quyết định đúng lượt nếu còn hiệu lực; không nhập lại mã đã dùng.
6. Khi từ chối, nội bộ đăng nhập đủ quyền, đúng lượt và phiên bản, không cần OTP bổ sung; bên ngoài cần lời mời hợp lệ và kết quả OTP còn hiệu lực đúng lượt. Bắt buộc lý do, không yêu cầu điền trường dành riêng cho đồng ý ký.
7. Khi ký hoặc khi người bên ngoài từ chối, xác minh lại nếu kết quả OTP hết hiệu lực hoặc thông tin gắn với kết quả đã thay đổi. Không vượt thời hạn hiệu lực của mã OTP tương ứng.
8. Chặn thao tác nếu thiếu quyền, sai lượt, sai phiên bản, hồ sơ hết hạn hoặc đã kết thúc; khi ký, chặn thêm nếu thiếu trường bắt buộc, checksum thay đổi hoặc xác minh thất bại.
9. Máy chủ kiểm tra lại điều kiện tại thời điểm ghi quyết định theo MF-03/DEC-06. Sau khi ghi quyết định, đóng lượt, vô hiệu liên kết và quyền xác minh tương ứng; không ghi trùng quyết định.

**Output:** Kết quả cấp quyền xem và thao tác theo phạm vi được phép.

**Ngoại lệ:**

- Người dùng không có quyền.
- Người ký chưa đến lượt.
- Hồ sơ đã thay đổi hoặc không còn cho phép thao tác.
- Kết quả xác minh không còn hiệu lực theo policy.

**Kết quả:** Người ký được xác minh trong phạm vi hồ sơ và chỉ được thực hiện thao tác phù hợp.

Kiểm tra riêng quyền xem và quyết định tại máy chủ. Đề xuất Pending về phiên xem tối đa 30 phút không phải chính sách đã chốt; xem mục 17.3.2. Theo DEC-03/08, mặc định từ chối nếu thiếu quyền trên hồ sơ hoặc lượt được giao.

---

## 11. Alternative Flow và Exception Flow

### 11.1. Danh sách luồng ngoại lệ

| Mã | Tình huống | Bước liên quan | Kết quả mong đợi |
| --- | --- | --- | --- |
| SIG-AF-02-01 | Không có quyền phát hành | S01 | Từ chối phát hành |
| SIG-AF-02-02 | Hồ sơ thiếu dữ liệu hoặc cấu hình | S01 | Yêu cầu hoàn thiện dữ liệu |
| SIG-AF-02-03 | Trạng thái hoặc phiên bản không phù hợp | S01, S02 | Không phát hành trên dữ liệu sai |
| SIG-AF-02-04 | Lỗi tạo lời mời | S03 | Không báo thành công sai |
| SIG-AF-02-05 | Lỗi gửi thông báo | S03 | Ghi nhận lỗi, xử lý theo policy |
| SIG-AF-02-06 | Lời mời không hợp lệ | S04 | Từ chối quyền truy cập từ lời mời |
| SIG-AF-02-07 | Lời mời hết hạn | S04 | Yêu cầu cấp lại theo quyền |
| SIG-AF-02-08 | Token đã sử dụng để ký | S04 | Không cho phép ký lại |
| SIG-AF-02-09 | Xác minh thất bại | S04 | Giới hạn thử, không cấp quyền |
| SIG-AF-02-10 | Danh tính không phù hợp | S04 | Không cấp quyền trái danh tính |
| SIG-AF-02-11 | Người ký chưa đến lượt | S05 | Không cấp quyền xem hoặc quyết định theo vai trò Signer của lượt chưa mở; quyền xem độc lập phải được kiểm tra riêng |
| SIG-AF-02-12 | Không có quyền truy cập | S05 | Từ chối thao tác |
| SIG-AF-02-13 | Phiên bản tài liệu thay đổi | S04, S05 | Không áp dụng lời mời cũ cho bản mới |
| SIG-AF-02-14 | Gửi lại yêu cầu hoặc phát hành lại | S03, S04 | Không tạo người ký trùng |
| SIG-AF-02-15 | Dịch vụ xác minh không khả dụng | S04 | Không tự xác nhận thành công |

Các ngoại lệ ngoài hai nhánh gốc của SIG-MF-02 được phân tích bổ sung từ Jira, quy tắc chung và RQ-CORE.

### 11.2. Luồng lời mời hết hạn

**Mã:** SIG-AF-02-07

**Điều kiện:** Người ký truy cập hoặc sử dụng lời mời đã hết thời hạn hiệu lực.

**Xử lý:**

1. Hệ thống kiểm tra thời hạn hiệu lực của lời mời tại máy chủ.
2. Xác định lời mời đã hết hiệu lực.
3. Từ chối cấp quyền xem hoặc thực hiện quyết định từ lời mời đó.
4. Không ghi nhận quyết định ký từ yêu cầu không hợp lệ.
5. Thông báo tình trạng hết hạn.
6. Hướng dẫn yêu cầu cấp lại theo quy trình và quyền được xác nhận.
7. Nếu có yêu cầu cấp lại hợp lệ, chuyển sang SIG-AF-02-14.

**Hậu điều kiện:** Lời mời hết hạn không được dùng để xem hoặc thực hiện quyết định, kể cả đã xác minh thành công trước đó.

Việc lời mời hết hạn không mặc nhiên làm thay đổi trạng thái toàn bộ hồ sơ ký.

Theo DEC-04, lời mời mặc định 7 ngày từ khi phát hành lời mời, không vượt hạn hồ sơ (mặc định 30 ngày từ phát hành hồ sơ). Chỉ cấp lại khi hồ sơ còn hiệu lực, đúng lượt đang mở và đủ quyền. Hồ sơ Waiting/Signing hết hạn chuyển Expired; chặn thao tác ngay tại hoặc sau mốc hết hạn, kể cả tác vụ cập nhật trạng thái chưa chạy.

### 11.3. Luồng xác minh thất bại

**Mã:** SIG-AF-02-09

**Điều kiện:** Kết quả xác minh không đáp ứng chính sách hoặc danh tính xác minh không phù hợp với người được chỉ định.

**Xử lý:**

1. Ghi nhận kết quả xác minh thất bại.
2. Không cấp quyền thao tác từ lần xác minh thất bại; bên ngoài chưa xác minh thành công không được xem tài liệu.
3. Kiểm tra hồ sơ, lượt ký và (đối với bên ngoài) hiệu lực hiện tại của lời mời.
4. Kiểm tra số lần thử và điều kiện hạn chế theo chính sách.
5. Nếu hồ sơ còn hiệu lực, đúng lượt, lời mời còn hiệu lực khi áp dụng và chính sách cho phép, quay về bước xác minh OTP tương ứng.
6. Nếu lời mời đã hết hạn, chuyển SIG-AF-02-07.
7. Nếu không còn được phép thử lại, từ chối yêu cầu hoặc áp dụng biện pháp hạn chế theo chính sách.
8. Ghi nhận kết quả xử lý phục vụ truy vết, không lưu thông tin xác minh nhạy cảm trái quy định.

**Hậu điều kiện:** Không phát sinh quyết định từ lần xác minh thất bại; người ngoài chưa xác minh thành công không được cấp quyền xem.

Theo DEC-04, OTP hiệu lực 5 phút, tối đa 5 lần sai (chặn mã đó), gửi lại cách lần gửi trước ít nhất 60 giây; mã mới vô hiệu mã cũ. Đề xuất Pending về 3 lần gửi lại/15 phút, cộng dồn 5 lần sai/15 phút, khóa và đặt lại bộ đếm được nêu tại mục 17.3.2; không coi là chính sách đã chốt.

### 11.4. Luồng phát hành lại lời mời

**Mã:** SIG-AF-02-14

**Điều kiện:** Có yêu cầu phát hành lại lời mời.

**Xử lý:**

1. Kiểm tra quyền của người yêu cầu tại máy chủ.
2. Kiểm tra hồ sơ còn hiệu lực ở Waiting/Signing, đúng phiên bản và đúng lượt đang mở.
3. Xác định đúng người ký hiện có và lời mời cần cấp lại.
4. Kiểm tra quyền và điều kiện phát hành lại theo DEC-04/05/08.
5. Nếu không đáp ứng điều kiện, từ chối yêu cầu và không làm thay đổi dữ liệu nghiệp vụ ngoài phạm vi cho phép.
6. Nếu hợp lệ, chủ hồ sơ hoặc quản lý có quyền cấp lại lời mời cho cùng người ký và lượt.
7. Vô hiệu token cũ khi cấp token mới, giới hạn hạn lời mời mới không vượt hạn hồ sơ.
8. Bảo đảm không tạo người ký trùng, không làm thay đổi trái phép tuyến ký và không phát sinh quyết định ký trùng.
9. Kiểm soát các yêu cầu phát hành lại được gửi lặp để tránh tác động nghiệp vụ ngoài ý muốn.
10. Ghi nhận kết quả xử lý và thông tin truy vết.

**Hậu điều kiện:** Lời mời mới hợp lệ, giữ nguyên hồ sơ, phiên bản, người ký và lượt đang mở.

Việc phát hành lại lời mời không được sử dụng để bỏ qua yêu cầu xác minh danh tính, điều kiện phân quyền hoặc thứ tự ký.

Theo DEC-04/05, giữ nguyên hồ sơ, phiên bản, người ký và lượt khi cấp lại. Hạn mới không vượt hạn hồ sơ, token cũ bị vô hiệu ngay khi cấp mới. Nếu đổi nội dung sau phát hành, thu hồi hồ sơ còn hiệu lực, tạo phiên bản mới và hồ sơ thay thế liên kết bản gốc, thiết lập lại tuyến ký và lời mời. Hồ sơ đã kết thúc không được cấp lại; cần ký lại thì lập hồ sơ mới liên kết bản gốc.

---

## 12. Functional Requirements

### 12.1. Yêu cầu chức năng gốc

**SIG-FR-02**

Hệ thống phải hỗ trợ phát hành lời mời và xác minh người ký. Người ký được xác minh trong phạm vi hồ sơ.

Nguồn: Sign/REQUIREMENTS.md, mục 5.

### 12.2. Phân rã yêu cầu chức năng

| Mã | Tên chức năng | Bước liên quan |
| --- | --- | --- |
| SIG-FR-02-01 | Kiểm tra điều kiện phát hành | S01 |
| SIG-FR-02-02 | Chuyển trạng thái hồ sơ | S02 |
| SIG-FR-02-03 | Tạo lời mời có thời hạn | S03 |
| SIG-FR-02-04 | Gửi hoặc cung cấp lời mời | S03 |
| SIG-FR-02-05 | Kiểm tra hiệu lực lời mời | S04 |
| SIG-FR-02-06 | Xác minh danh tính người ký | S04 |
| SIG-FR-02-07 | Kiểm soát xác minh thất bại | S04 |
| SIG-FR-02-08 | Kiểm soát quyền xem và thao tác | S05 |
| SIG-FR-02-09 | Phát hành lại lời mời | AF-02-07, AF-02-14 |
| SIG-FR-02-10 | Kiểm soát sử dụng lại và xử lý trùng | S03, S04 |
| SIG-FR-02-11 | Ghi nhận thông tin truy vết | S01–S05 |

### 12.3. Bảng đặc tả chức năng chi tiết

| Mã FR | Input | Tham số logic | Xử lý và ràng buộc | Output | AC |
| --- | --- | --- | --- | --- | --- |
| FR-02-01 | Hồ sơ, người phát hành | request_ref, issuer_ref, version_ref | Kiểm tra quyền, dữ liệu và cấu hình | Kết quả kiểm tra | AC-02-01, 02 |
| FR-02-02 | Hồ sơ hợp lệ | request_ref, state, version_ref | Chuyển trạng thái nhất quán, không ghi đè sai phiên bản | Trạng thái hồ sơ | AC-02-03, 14 |
| FR-02-03 | Hồ sơ, người ký, policy | signer_ref, expiry_policy, version_ref, turn_ref | Tạo lời mời đúng người, hồ sơ, bản, lượt; hạn lời mời không vượt hạn hồ sơ | Tham chiếu lời mời | AC-02-04 |
| FR-02-04 | Lời mời, người nhận | invitation_ref, recipient_ref, channel_policy | Gửi hoặc cung cấp theo phương thức được duyệt | Kết quả thông báo | AC-02-05 |
| FR-02-05 | Token, hồ sơ | invitation_token, request_ref, version_ref, signer_ref, current_time | Kiểm tra tại máy chủ về hiệu lực, thời hạn, trạng thái sử dụng và phạm vi lời mời; từ chối lời mời không hợp lệ hoặc hết hạn | Kết quả hiệu lực | AC-02-06, 07, 08, 14 |
| FR-02-06 | Phiên đăng nhập hoặc dữ liệu OTP | identity_ref, auth_policy, verification_input, turn_ref | Nội bộ kiểm tra đăng nhập để xem, OTP khi ký; bên ngoài OTP trước khi xem, kết quả gắn đúng người, hồ sơ, phiên bản, lượt và không vượt hạn OTP | Kết quả xác minh | AC-02-09, 13, 20 |
| FR-02-07 | Kết quả xác minh lỗi | attempt_state, retry_policy, invitation_ref | Không cấp quyền từ lần xác minh thất bại; người ngoài chưa xác minh không được xem; thử lại theo DEC-04 và hiệu lực lời mời nếu áp dụng | Kết quả hạn chế hoặc cho phép thử lại | AC-02-07, 10 |
| FR-02-08 | Danh tính, hồ sơ, lượt, lời mời nếu áp dụng | actor_ref, invitation_ref, verification_result, order, state, version_ref | Kiểm tra quyền xem, ký và từ chối theo DEC-02/06/08 và mục 10.8; kiểm tra lại tại máy chủ, chặn kết quả hết hiệu lực và vô hiệu sau quyết định | Quyết định cấp quyền hoặc từ chối thao tác | AC-02-07, 10, 11, 12, 13, 14, 20 |
| FR-02-09 | Yêu cầu cấp lại | invitation_ref, issuer_ref, request_ref, signer_ref, version_ref, turn_ref, reissue_policy | Chỉ chủ hồ sơ hoặc quản lý có quyền, hồ sơ còn hiệu lực, đúng lượt đang mở; giữ nguyên người ký, hồ sơ, phiên bản, lượt; vô hiệu token cũ, hạn mới không vượt hạn hồ sơ, không tạo dữ liệu trùng | Kết quả cấp lại hoặc từ chối | AC-02-15, 16, 17 |
| FR-02-10 | Yêu cầu lặp hoặc token đã dùng | request_key, token_state, invitation_ref, signer_ref | Kiểm soát yêu cầu phát hành và phát hành lại được gửi lặp; ngăn tạo người ký trùng, quyết định ký trùng và sử dụng lại token trái quy định | Kết quả xử lý nhất quán, không phát sinh tác động nghiệp vụ trùng | AC-02-08, 16, 17 |
| FR-02-11 | Sự kiện nghiệp vụ nhạy cảm | actor_ref, event_time, state_before, state_after, reason, result | Ghi nối tiếp người thao tác, thời điểm, trạng thái trước/sau, lý do, kết quả theo SIG-G0-BRR-31/DEC-07; không ghi secret | Audit Information | AC-02-18, 19 |

Các mã FR và AC rút gọn trong bảng thuộc namespace SIG.

Tên tham số chỉ là định danh logic phục vụ phân tích, không phải tên field hoặc API đã được thiết kế.

---

## 13. Vòng đời và trạng thái

### 13.1. Trạng thái hồ sơ ký

| Trạng thái | Ý nghĩa |
| --- | --- |
| Draft | Hồ sơ nháp |
| Waiting | Hồ sơ chờ ký |
| Signing | Đã ghi nhận chữ ký đầu tiên, chưa hoàn tất |
| Completed | Hồ sơ hoàn tất |
| Rejected | Hồ sơ bị từ chối |
| Expired | Hồ sơ hết hạn |
| Revoked | Hồ sơ bị thu hồi |
| Cancelled | Hồ sơ nháp bị hủy có lý do |

PMP-34 tập trung vào quá trình phát hành hồ sơ từ Draft sang Waiting.

Signing, Completed, Rejected, Expired, Revoked và Cancelled dùng để xác định điều kiện truy cập; xử lý vòng đời chi tiết thuộc PMP-37. Sent chỉ là sự kiện gửi lời mời, không phải trạng thái hồ sơ. Gửi lỗi, gửi lại, mở liên kết hoặc xác minh OTP không làm đổi trạng thái hồ sơ.

### 13.2. Trạng thái lượt ký

| Trạng thái | Ý nghĩa |
| --- | --- |
| Not Ready | Chưa đến lượt |
| Ready | Sẵn sàng thực hiện |
| Signed | Đã ký |
| Rejected | Đã từ chối |

Việc xác định Ready phải tuân theo thứ tự ký và chính sách được xác nhận.

### 13.3. Tình trạng lời mời

| Tình trạng logic | Ý nghĩa |
| --- | --- |
| Valid | Lời mời còn hiệu lực |
| Expired | Lời mời đã hết hạn |
| Used | Token đã sử dụng để ghi nhận quyết định trên lượt |
| Invalid | Lời mời không đáp ứng điều kiện hợp lệ |

Đây là các tình trạng logic phục vụ phân tích.

Chưa xác định chúng sẽ được lưu thành field trạng thái riêng hay được suy ra từ dữ liệu và điều kiện kiểm tra.

### 13.4. Phân biệt các loại trạng thái

Lời mời hết hạn không mặc nhiên đồng nghĩa toàn bộ hồ sơ ký đã hết hạn.

Xác minh thành công không đồng nghĩa người ký đã thực hiện ký.

Người ký truy cập tài liệu không mặc nhiên đồng nghĩa token đã được sử dụng để ghi nhận quyết định ký.

Việc thay đổi trạng thái phải tuân theo chính sách vòng đời được xác nhận.

---

## 14. Yêu cầu bảo mật và toàn vẹn

| Mã | Yêu cầu | Nguồn |
| --- | --- | --- |
| SIG-SEC-02-01 | Kiểm tra quyền tại máy chủ | SRC-01, mục 3 |
| SIG-SEC-02-02 | Không dùng URL đơn thuần làm căn cứ cho phép ký | SIG-AC-02 |
| SIG-SEC-02-03 | Token có thời hạn | SIG-RQ-CORE-02 |
| SIG-SEC-02-04 | Không ghi secret vào log | SIG-RQ-CORE-02 |
| SIG-SEC-02-05 | Kiểm soát truy cập trực tiếp qua URL | SRC-01, mục 8 |
| SIG-SEC-02-06 | HTTPS/TLS khi triển khai | SRC-01, mục 8 |
| SIG-SEC-02-07 | Kiểm soát xác minh thất bại | SIG-MF-02 |
| SIG-SEC-02-08 | Không cho phép ký lại bằng token hết hạn hoặc đã dùng | SIG-RQ-CORE-02 |
| SIG-SEC-02-09 | Kiểm tra phiên bản tài liệu | SRC-01, mục 5 và 12 |
| SIG-SEC-02-10 | Không tạo tác động nghiệp vụ trùng | SRC-01, mục 8 |
| SIG-SEC-02-11 | Không đưa secret vào dữ liệu xuất | SRC-01, mục 8 |

Cơ chế tạo token, lưu token, quản lý session, transaction và ACL kỹ thuật sẽ được xác định trong Software Design.

Tài liệu này không tuyên bố các biện pháp bảo mật đã được triển khai thành công.

---

## 15. Acceptance Criteria

### 15.1. Acceptance Criteria gốc

**SIG-AC-02**

Biết URL hồ sơ không đủ để thực hiện ký trái danh tính.

Nguồn: Sign/REQUIREMENTS.md, mục 6.

### 15.2. Acceptance Criteria chi tiết

| Mã | Điều kiện kiểm tra | Kết quả mong đợi |
| --- | --- | --- |
| SIG-AC-02-01 | Người không có quyền yêu cầu phát hành | Hệ thống từ chối |
| SIG-AC-02-02 | Hồ sơ thiếu dữ liệu hoặc cấu hình xác minh | Không phát hành thành công |
| SIG-AC-02-03 | Hồ sơ hợp lệ được phát hành | Chuyển sang chờ ký nhất quán với kết quả phát hành |
| SIG-AC-02-04 | Tạo lời mời hợp lệ | Gắn đúng hồ sơ, phiên bản, người ký, lượt; hạn lời mời mặc định 7 ngày từ phát hành, không vượt hạn hồ sơ mặc định 30 ngày |
| SIG-AC-02-05 | Gửi hoặc cung cấp lời mời | Kết quả được ghi nhận đúng, không báo thành công giả |
| SIG-AC-02-06 | Truy cập lời mời không hợp lệ | Không cấp quyền từ lời mời |
| SIG-AC-02-07 | Dùng lời mời hết hạn, kể cả đã xác minh trước đó | Không cấp quyền xem hoặc thực hiện quyết định từ lời mời hết hạn; không chuyển hồ sơ sang Expired chỉ vì lời mời hoặc OTP hết hạn |
| SIG-AC-02-08 | Sử dụng token đã dùng để ký | Không ghi nhận thêm quyết định ký |
| SIG-AC-02-09 | Người khác có URL nhưng sai danh tính hoặc chưa xác minh OTP nếu là người ngoài | Không được xem hoặc thực hiện quyết định trái quyền |
| SIG-AC-02-10 | Xác minh OTP thất bại hoặc sai danh tính | Không cấp quyền từ lần xác minh thất bại; người ngoài chưa xác minh không được xem; thử lại theo giới hạn DEC-04, chặn mã sau 5 lần sai |
| SIG-AC-02-11 | Người đúng danh tính nhưng chưa đến lượt | Không được cấp quyền xem theo vai trò Signer của lượt chưa mở hoặc thực hiện quyết định |
| SIG-AC-02-12 | Truy cập trực tiếp khi không có quyền | Máy chủ từ chối thao tác |
| SIG-AC-02-13 | Người ký yêu cầu xem, ký hoặc từ chối | Áp dụng đúng điều kiện theo loại người ký và loại quyết định tại mục 10.8; kiểm tra lại hiệu lực, quyền, lượt, phiên bản tại máy chủ; không tái sử dụng kết quả sau quyết định |
| SIG-AC-02-14 | Phiên bản thay đổi hoặc xử lý phát hành bị lỗi | Không áp dụng lời mời sai bản hoặc báo thành công sai |
| SIG-AC-02-15 | Người không có quyền hoặc yêu cầu cấp lại không đáp ứng điều kiện nghiệp vụ | Máy chủ từ chối phát hành lại và không làm thay đổi dữ liệu nghiệp vụ ngoài phạm vi cho phép |
| SIG-AC-02-16 | Phát hành lại lời mời hợp lệ | Giữ nguyên hồ sơ, phiên bản, người ký và lượt đang mở; vô hiệu token cũ, hạn mới không vượt hạn hồ sơ, không tạo người ký hoặc quyết định trùng |
| SIG-AC-02-17 | Gửi lặp cùng yêu cầu phát hành hoặc phát hành lại lời mời | Không tạo người ký trùng, không ghi nhận quyết định ký trùng và không phát sinh tác động nghiệp vụ ngoài ý muốn |
| SIG-AC-02-18 | Kiểm tra log và dữ liệu xuất | Không có secret bị lộ |
| SIG-AC-02-19 | Thao tác nhạy cảm như phát hành, cấp lại/vô hiệu lời mời hoặc xác minh | Truy vết được người thao tác, thời điểm, trạng thái trước/sau, lý do và kết quả theo SIG-G0-BRR-31/DEC-07; không ghi secret |
| SIG-AC-02-20 | Hiển thị phương thức ký và mức xác minh | Không tuyên bố giá trị pháp lý vượt quá căn cứ |

### 15.3. Tình huống nghiệm thu trọng tâm

**Tình huống 1 — Phát hành hợp lệ**

Given: Người khởi tạo có quyền, hồ sơ hoàn chỉnh và cấu hình xác minh hợp lệ.

When: Người khởi tạo yêu cầu phát hành.

Then: Hồ sơ chuyển Draft sang Waiting, mở lượt đầu và tạo lời mời có thời hạn đúng đối tượng; Sent chỉ là sự kiện gửi.

**Tình huống 2 — Truy cập sai danh tính**

Given: Một người không thuộc đối tượng được chỉ định có đường dẫn lời mời.

When: Người đó truy cập và yêu cầu thực hiện ký.

Then: Hệ thống không cấp quyền xem hoặc quyết định trái danh tính; người ngoài phải xác minh OTP trước khi xem.

**Tình huống 3 — Lời mời hết hạn**

Given: Người ký có lời mời đã hết thời hạn hiệu lực hoặc lời mời hết hạn sau khi người ký đã xác minh thành công.

When: Người ký truy cập hoặc gửi yêu cầu thực hiện thao tác ký.

Then: Máy chủ từ chối quyền xem hoặc thực hiện quyết định từ lời mời hết hạn, không ghi nhận quyết định và hướng dẫn cấp lại theo quyền.

Acceptance Criteria liên quan: SIG-AC-02-07, SIG-AC-02-13.

**Tình huống 4 — Token đã sử dụng**

Given: Token đã được sử dụng để ghi nhận quyết định ký.

When: Có yêu cầu sử dụng lại token để ký.

Then: Không phát sinh quyết định ký mới trái quy định.

**Tình huống 5 — Xác minh thất bại**

Given: Người ký có lời mời hợp lệ nhưng kết quả xác minh không đáp ứng chính sách hoặc không đúng danh tính được chỉ định.

When: Người ký thực hiện xác minh danh tính.

Then: Hệ thống không cấp quyền thao tác từ lần xác minh thất bại; người ngoài chưa xác minh không được xem; chỉ cho thử lại nếu đủ điều kiện và chưa vượt giới hạn.

Sau 5 lần sai, chặn xác minh bằng mã đó, không cấp quyền ký. Việc khóa cộng dồn và đặt lại bộ đếm theo đề xuất Pending tại mục 17.3.2.

Acceptance Criteria liên quan: SIG-AC-02-09, SIG-AC-02-10.

**Tình huống 6 — Chưa đến lượt ký**

Given: Người ký có danh tính hợp lệ nhưng chưa đến lượt.

When: Người ký yêu cầu thực hiện thao tác ký.

Then: Không cấp quyền xem theo vai trò Signer của lượt chưa mở và không cho thực hiện quyết định.

**Tình huống 7 — Phát hành lại lời mời**

Given: Hồ sơ ký có người ký hiện hữu và phát sinh yêu cầu phát hành lại lời mời.

When: Hệ thống tiếp nhận và xử lý yêu cầu phát hành lại.

Then:

- Nếu người yêu cầu không có quyền hoặc không đáp ứng điều kiện nghiệp vụ, hệ thống từ chối.
- Nếu yêu cầu hợp lệ, lời mời được cấp lại cho đúng người ký, hồ sơ, phiên bản và lượt đang mở.
- Không tạo người ký trùng hoặc làm thay đổi trái phép tuyến ký.
- Thử token cũ sau cấp lại phải bị từ chối. Lời mời mới không vượt hạn hồ sơ và không tạo thêm người ký.
- Nếu cùng yêu cầu được gửi lặp, không phát sinh tác động nghiệp vụ trùng.

Acceptance Criteria liên quan: SIG-AC-02-15, SIG-AC-02-16, SIG-AC-02-17.

**Tình huống 8 — Người ký nội bộ và bên ngoài (AC-02-09, 10, 11, 12, 13)**

- Nội bộ: đăng nhập Odoo, đúng quyền, phiên bản và lượt thì được xem; ký phải có OTP thành công; từ chối phải có lý do nhưng không cần OTP bổ sung.
- Bên ngoài: lời mời hợp lệ nhưng chưa OTP thì không được xem; đã xác minh được xem đúng lượt. Khi ký hoặc từ chối, kết quả OTP còn hiệu lực có thể dùng cho một quyết định đúng lượt; không nhập lại mã đã dùng. Nếu hết hiệu lực hoặc thông tin gắn với kết quả thay đổi, xác minh lại và kiểm tra đầy đủ điều kiện.
- Khi từ chối, cả hai loại người ký phải nêu lý do, không yêu cầu điền trường dành riêng cho đồng ý ký. Sau quyết định, vô hiệu liên kết và quyền xác minh tương ứng.

**Tình huống 9 — Thời hạn và giới hạn OTP (AC-02-04, 07, 10, 13, 15, 16)**

- OTP có hạn 5 phút; kết quả xác minh không vượt hạn OTP; 5 lần sai chặn mã đó; gửi lại trước 60 giây bị từ chối, mã mới vô hiệu mã cũ.
- Lời mời mặc định 7 ngày từ phát hành, hồ sơ mặc định 30 ngày từ phát hành; lời mời không vượt hạn hồ sơ, hết hạn OTP/lời mời không tự làm hồ sơ Expired.
- Chỉ chủ hồ sơ hoặc quản lý đủ quyền gia hạn trước hạn khi Waiting/Signing; không tự gia hạn lời mời. Tại hoặc sau hạn hồ sơ, chặn thao tác ngay và chuyển Expired theo DEC-06.
- Kiểm tra các đề xuất phiên xem, giới hạn cộng dồn và khóa riêng sau khi được xác nhận; không coi chúng là AC chính thức đã chốt.

**Lưu ý về điều kiện nghiệm thu:**

Các Acceptance Criteria và tình huống nghiệm thu trên mô tả hành vi hệ thống cần đáp ứng, không phải kết quả kiểm thử thực tế.

Kiểm tra ngưỡng mặc định tại DEC-02/04 và việc vô hiệu token tại DEC-05. Tách các đề xuất Pending về phiên xem, giới hạn gửi lại OTP, số lần sai cộng dồn, khóa và đặt lại bộ đếm tại mục 17.3.2. Khoảng 60 giây chỉ áp dụng cho gửi lại OTP.

Sau khi chính sách được xác nhận, các điều kiện nghiệm thu phải được cập nhật đồng bộ với Business Rules, Functional Requirements, Main Flow, Alternative Flow và Requirements Traceability Matrix.

---


## 16. Requirements Traceability Matrix

### 16.1. Quy ước

Các mã BRR, FR, MF, AF và AC trong bảng được rút gọn để dễ đọc.

Ví dụ:

- BRR-02-01 tương ứng SIG-BRR-02-01.
- FR-02-01 tương ứng SIG-FR-02-01.
- S01 tương ứng SIG-MF-02-S01.
- AC-02-01 tương ứng SIG-AC-02-01.

Tất cả các dòng thuộc phạm vi SIG-BR-02 và SIG-UR-02.

### 16.2. Ma trận truy vết

| Business Rule | Functional Requirement | Main Flow / Alternative Flow | Căn cứ nguồn | Acceptance Criteria |
|---|---|---|---|---|
| BRR-02-01 | FR-02-01 | S01, AF-02-01 | Mục 3, MF-02 | AC-02-01 |
| BRR-02-02 | FR-02-01 | S01, AF-02-02 | MF-02 | AC-02-02 |
| BRR-02-03 | FR-02-03, 05, 08 | S03–S05 | Mục 4, CORE-01, 02 | AC-02-04, 14 |
| BRR-02-04 | FR-02-02 | S02 | MF-02 | AC-02-03 |
| BRR-02-05 | FR-02-03, 05, 08 | S03–S05, AF-02-07 | CORE-02 | AC-02-04, 07, 13 |
| BRR-02-06 | FR-02-06, 08 | S04, S05 | MF-02, CORE-02 | AC-02-09, 13 |
| BRR-02-07 | FR-02-06, 08 | S04, S05 | AC-02 | AC-02-09, 12 |
| BRR-02-08 | FR-02-07, 08 | S04, S05, AF-02-09 | MF-02 | AC-02-10, 13 |
| BRR-02-09 | FR-02-05, 07, 08 | S04, S05, AF-02-07 | CORE-02 | AC-02-07, 13 |
| BRR-02-10 | FR-02-05, 10 | S04, AF-02-08 | CORE-02 | AC-02-08 |
| BRR-02-11 | FR-02-09 | AF-02-07, AF-02-14 | MF-02 | AC-02-15 |
| BRR-02-12 | FR-02-09, 10 | AF-02-14 | CORE-02 | AC-02-16, 17 |
| BRR-02-13 | FR-02-03, 06, 11 | S03, S04 | CORE-02, mục 8 | AC-02-18 |
| BRR-02-14 | FR-02-08 | S05, AF-02-11 | Mục 5 | AC-02-11, 13 |
| BRR-02-15 | FR-02-01, 08 | S01, S05 | Mục 3, 8 | AC-02-01, 12 |
| BRR-02-16 | FR-02-02, 03, 05, 08, 09 | S02–S05, AF-02-14 | CORE-01 | AC-02-14, 16 |
| BRR-02-17 | FR-02-04, 10 | S03, AF-02-14 | Mục 8 | AC-02-05, 17 |
| BRR-02-18 | FR-02-11 | S01–S05, AF-02-07, AF-02-09, AF-02-14 | SRC-01 mục 8; SRC-04 SIG-G0-BRR-31/DEC-07 | AC-02-19 |
| BRR-02-19 | FR-02-06, 08 | S04, S05 | Mục 5, 9 | AC-02-20 |

### 16.3. Đánh giá độ bao phủ

| Thành phần | Số lượng trong bản Draft |
| --- | --- |
| Business Rules | 19 |
| Main Flow Steps | 5 |
| Alternative/Exception Flows | 15 |
| Functional Requirements chi tiết | 11 |
| Acceptance Criteria chi tiết | 20 |
| Dòng RTM | 19 |

Số lượng trên là kết quả phân rã yêu cầu trong tài liệu này, không phải định mức bắt buộc từ giảng viên.

Ma trận đã liên kết các Business Rule với FR, MF và AC ở mức bản nháp. Reviewer cần kiểm tra tính chính xác và đầy đủ của từng liên kết.
### 16.4. Đối chiếu truy vết theo feedback review

Căn cứ feedback review PMP-34 ngày 19/12/2026, tài liệu tập trung rà soát tính nhất quán của ba nhóm yêu cầu nghiệp vụ sau:

| Nội dung rà soát | Business Rules | Functional Requirements | Luồng nghiệp vụ | Acceptance Criteria | Chính sách liên quan |
|---|---|---|---|---|---|
| Phát hành lại lời mời | BRR-02-11, 12, 16, 17 | FR-02-09, 10 | AF-02-14 | AC-02-15, 16, 17 | Quyền cấp lại, hiệu lực lời mời cũ, thời hạn lời mời mới và kiểm soát trùng lặp |
| Xác minh danh tính thất bại | BRR-02-06, 07, 08 | FR-02-06, 07, 08 | S04, S05, AF-02-09 | AC-02-09, 10, 13 | Phương thức xác minh, giới hạn thử, thời gian hạn chế |
| Kiểm soát lời mời hết hạn | BRR-02-05, 09 | FR-02-05, 07, 08 | S04, S05, AF-02-07 | AC-02-07, 13 | Thời hạn lời mời, điều kiện cấp lại |

**Kết quả rà soát tài liệu:**

- Các Business Rules liên quan đã được làm rõ điều kiện kiểm soát nghiệp vụ.
- Các Functional Requirements đã được cập nhật để phản ánh các quy tắc tương ứng.
- Main Flow và Alternative Flow đã được bổ sung điều kiện xử lý và hậu điều kiện.
- Các Acceptance Criteria đã được cập nhật để mô tả hành vi hệ thống cần đáp ứng.
- Ma trận truy vết đã được cập nhật theo các nội dung chỉnh sửa.
- Giữ nguyên mã định danh của các yêu cầu hiện có để bảo đảm tính liên tục của truy vết.

**Giới hạn của kết quả rà soát:**

Việc cập nhật ma trận truy vết nhằm bảo đảm tính nhất quán ở mức đặc tả yêu cầu, không đồng nghĩa với việc hệ thống đã được triển khai hoặc kiểm thử thành công.

Truy vết chính sách theo mục 17. Quyết định thiết kế đã chọn cho PoC vẫn cần xác nhận trước triển khai.

Kết quả chỉnh sửa cần được reviewer kiểm tra lại trước khi nghiệm thu PMP-34.



## 17. Chính sách và quyết định G0 áp dụng cho PoC

### 17.1. Căn cứ cập nhật

Căn cứ là PMP-56 tại commit merge PR #20 ngày 30/12/2026 (SRC-04). 13 quyết định DEC-01–13 được sử dụng làm baseline phân tích, thiết kế PoC trên cơ sở thống nhất nội bộ nhóm. Sign Core: Go cho phân tích và thiết kế PoC; AI: Conditional Go cho thiết kế và chuẩn bị dữ liệu, No-Go cho huấn luyện khi chưa đủ điều kiện. Triển khai nghiệp vụ chính thức còn chờ xác nhận; Gate G0 toàn dự án chưa Passed.

Các quyết định này áp dụng cho thiết kế PoC. Các ngưỡng chưa được nêu rõ phải tiếp tục theo dõi riêng.

Việc thống nhất nội bộ baseline không thay thế phê duyệt chính thức của chủ nghiệp vụ, xác nhận pháp lý, phê duyệt của giảng viên hoặc kết quả kiểm chứng runtime. Đề xuất bổ sung chưa thống nhất giữ Pending.

### 17.2. Bảng đối chiếu chính sách

| Mã | Nội dung chính sách | Quyết định PMP-56 | Trạng thái áp dụng |
|---|---|---|---|
| SIG-P34-P01 | Phương thức ký | DEC-01 | Baseline phân tích/thiết kế PoC |
| SIG-P34-P02 | Phương thức và mức xác minh danh tính | DEC-02 | Baseline phân tích/thiết kế PoC |
| SIG-P34-P03 | Thứ tự ký | DEC-03 | Baseline phân tích/thiết kế PoC |
| SIG-P34-P04 | Thời hạn lời mời và hồ sơ | DEC-04 | Baseline phân tích/thiết kế PoC |
| SIG-P34-P05 | Điều kiện phát hành lại lời mời | DEC-05 | Baseline phân tích/thiết kế PoC |
| SIG-P34-P06 | Hiệu lực lời mời cũ sau khi cấp lại | DEC-05 | Baseline phân tích/thiết kế PoC |
| SIG-P34-P07 | Số lần sai và khoảng cách gửi lại OTP | DEC-02 | Baseline phân tích/thiết kế PoC |
| SIG-P34-P08 | Quyền xem theo đúng lượt, loại người ký và quyền độc lập được cấp | DEC-02, DEC-08 | Baseline phân tích/thiết kế PoC |
| SIG-P34-P09 | Phạm vi quyền phát hành, xem và thao tác | DEC-08 | Baseline phân tích/thiết kế PoC |
| SIG-P34-P10 | Phương thức gửi và cung cấp lời mời | DEC-01, DEC-02 | Baseline về nguyên tắc; kiểm chứng từng kênh riêng |
| SIG-P34-P11 | Nhà cung cấp xác minh hoặc chữ ký số | DEC-10 | Không thuộc phạm vi tích hợp chữ ký số của PoC |
| SIG-P34-P12 | Baseline addon, lưu file nội bộ và tích hợp nguồn | DEC-11 | Baseline phân tích/thiết kế PoC |
| SIG-P34-P13 | Phạm vi dữ liệu audit và thời gian lưu | DEC-07 | Baseline phân tích/thiết kế PoC; lưu trữ pháp lý dài hạn ngoài phạm vi |

### 17.3. Chi tiết chính sách áp dụng

**17.3.1. Phương thức ký – DEC-01**

PoC sử dụng phương thức ký ảnh có xác thực OTP qua SMS hoặc Email.

Người khởi tạo lựa chọn kênh theo thông tin liên hệ của người ký. Hai kênh phải được kiểm thử riêng và không tự động chuyển đổi kênh.

Chỉ trình diễn giao dịch thật qua từng kênh SMS hoặc Email sau khi chính kênh đó đã được kiểm thử thành công và có minh chứng. Không tự động đổi kênh; chưa có minh chứng thì ghi rõ giới hạn.

Phương thức này không được tuyên bố là chữ ký số.

**17.3.2. Xác minh danh tính – DEC-02**

Người ký nội bộ đăng nhập Odoo, có quyền trên hồ sơ, đúng lượt và phiên bản để xem. Khi đồng ý ký ảnh tại MF-03 phải xác minh OTP thành công; khi từ chối áp dụng DEC-06, không cần OTP bổ sung.

Người ký bên ngoài phải có lời mời còn hiệu lực, đúng người, hồ sơ, phiên bản, lượt và xác minh OTP thành công trước khi xem. Kết quả xác minh có thể sử dụng cho một quyết định đúng lượt nếu còn hiệu lực; không yêu cầu nhập lại cùng mã đã dùng.

OTP có các tham số mặc định cho PoC:

- Thời hạn hiệu lực: 5 phút.
- Số lần nhập sai tối đa: 5 lần.
- Thời gian chờ tối thiểu giữa hai lần gửi lại: 60 giây.

OTP dùng một lần; cấp mã mới vô hiệu mã cũ. Kết quả xác minh không vượt quá hạn OTP tương ứng. Nếu hết hiệu lực hoặc thông tin gắn với kết quả thay đổi, phải xác minh lại trước khi ký hoặc khi người ngoài từ chối. Các giá trị mặc định có thể cấu hình.

OTP và kết quả xác minh phải gắn đúng người ký, hồ sơ, phiên bản và lượt ký. Sau khi ghi quyết định, đóng lượt, vô hiệu liên kết và quyền xác minh tương ứng.

**Đề xuất chờ xác nhận (Pending), không phải chính sách đã chốt:**

- Tách phiên xem tài liệu khỏi hiệu lực xác minh quyết định: tối đa 30 phút từ xác minh thành công, không vượt hạn lời mời hoặc hồ sơ. Khi ký hoặc người ngoài từ chối, kết quả OTP hết hiệu lực thì xác minh lại. Phiên xem vô hiệu khi quyền bị thu hồi, phiên bản thay đổi hoặc lượt kết thúc.
- Tối đa 3 lần gửi lại OTP trong 15 phút, mỗi lần cách ít nhất 60 giây; tối đa 5 lần sai cộng dồn trong 15 phút trên cùng người ký, hồ sơ, phiên bản, lượt. Mã hoặc liên kết mới không đặt lại bộ đếm; vượt giới hạn thì tạm khóa đến khi đủ điều kiện thử lại. Cần xác nhận điều kiện khóa/mở trước khi triển khai.

OTP chỉ chứng minh quyền kiểm soát kênh liên lạc tại thời điểm xác minh, không thay thế KYC hoặc xác nhận danh tính pháp lý.

**17.3.3. Thứ tự ký – DEC-03**

PoC chỉ hỗ trợ ký tuần tự theo thứ tự đã cấu hình.

Lượt ký tiếp theo chỉ được mở sau khi lượt trước hoàn thành hợp lệ.

Ký song song và tuyến ký kết hợp được hoãn ngoài phạm vi PoC. Hệ thống không tự bỏ qua người ký bắt buộc.

**17.3.4. Thời hạn lời mời và hồ sơ – DEC-04**

Thời hạn mặc định cho PoC:

- Lời mời: 7 ngày kể từ khi phát hành lời mời, tối đa đến hạn hồ sơ.
- Hồ sơ ký: 30 ngày kể từ khi phát hành.
- OTP: 5 phút theo DEC-02.

Các giá trị phải cấu hình được.

Chỉ chủ hồ sơ hoặc quản lý có quyền được gia hạn hồ sơ khi đang ở Waiting hoặc Signing và chưa đến hạn. Ghi hạn cũ, mới, người thực hiện và thời điểm. Gia hạn hồ sơ không tự gia hạn lời mời. Tại hoặc sau hạn hồ sơ, chặn thao tác ngay cả khi tác vụ cập nhật trạng thái chưa chạy; chỉ hồ sơ Waiting/Signing hết hạn mới chuyển Expired. Hết hạn OTP hoặc lời mời không tự làm hồ sơ hết hạn.

**17.3.5. Phát hành lại lời mời – DEC-05**

Chỉ chủ hồ sơ hoặc quản lý có quyền cấp lại lời mời khi hồ sơ còn hiệu lực và đúng lượt đang mở; giữ nguyên hồ sơ, phiên bản, người ký và lượt, không tạo người ký hoặc quyết định mới.

Khi cấp token mới, token cũ phải bị vô hiệu hóa.

Nếu nội dung thay đổi sau phát hành, chặn ký khi checksum sai; thu hồi hồ sơ còn hiệu lực theo DEC-06, tạo phiên bản mới và hồ sơ thay thế liên kết bản gốc, thiết lập lại tuyến ký và phát hành lời mời mới.

Không chuyển chữ ký hoặc chứng cứ cũ để xác nhận bản mới. Hồ sơ đã kết thúc không được cấp lại lời mời; cần ký lại thì lập hồ sơ mới có liên kết bản gốc, giữ lịch sử.

Kiểm tra quyền và ghi nhận lịch sử khi phát hành lại.

**Tác động của DEC-06 đến lời mời**

Khi từ chối, nội bộ đăng nhập Odoo, đủ quyền, đúng lượt, đúng phiên bản, không cần OTP bổ sung; bên ngoài có lời mời hợp lệ và kết quả OTP còn hiệu lực đúng lượt. Cả hai phải nêu lý do, không cần điền trường dành riêng cho đồng ý ký. Khi từ chối hoặc thu hồi hợp lệ, vô hiệu liên kết, chặn lượt còn lại, thông báo và giữ chứng cứ đã ghi. Không thu hồi hồ sơ Completed để sửa lịch sử.

Theo DEC-08, mặc định từ chối khi thiếu quyền. Kiểm tra phía máy chủ kể cả khi truy cập trực tiếp qua URL hoặc API.

**17.3.6. Phân quyền – DEC-08**

PoC áp dụng bốn vai trò:

- Requester: quản lý hồ sơ do mình tạo.
- Signer: chỉ xem và thao tác trên lượt ký được giao.
- Manager: quản lý trong phạm vi công ty hoặc phạm vi được phân công.
- Administrator: quản trị cấu hình kỹ thuật, không mặc nhiên có quyền ký thay.

Mọi quyền phải được kiểm tra tại máy chủ, gồm vai trò, công ty, hồ sơ, phiên bản, lượt và phạm vi ủy quyền; ACL, Record Rules và kiểm tra nghiệp vụ là cơ chế thiết kế cần kiểm chứng.

Không chỉ dựa vào việc ẩn nút trên giao diện để bảo vệ dữ liệu.

**17.3.7. Lời mời và tích hợp – DEC-01, DEC-02, DEC-10**

Lời mời phải gắn đúng hồ sơ, phiên bản, người ký và lượt.

Kênh OTP thực hiện theo chính sách DEC-01 và DEC-02. Việc gửi thông báo thành công phải được phân biệt với việc tạo lời mời thành công.

PoC không tích hợp nhà cung cấp chữ ký số bên ngoài.

Không tuyên bố chữ ký có chứng thư số, giá trị pháp lý hoặc chứng nhận tuân thủ khi chưa có căn cứ xác nhận.

**17.3.8. Phạm vi triển khai – DEC-11**

Baseline triển khai:

- Odoo 19.0 Community.
- Addon custom: `erp_sign_student`.
- Dependencies định hướng: `base`, `mail`.

Có thể lưu file nội bộ qua `ir.attachment`, kiểm tra toàn vẹn bằng SHA-256 riêng. Lưu nội bộ không tự xác nhận tích hợp Documents hoặc phân hệ nguồn. Không đưa OCA `sign_oca` vào dependency baseline; đánh giá phương án thay thế thuộc Fit-Gap.

Việc phân loại Native, Custom và Integration phải phù hợp với kết quả Fit-Gap tại PMP-40.

**17.3.9. Audit và lưu trữ chứng cứ – DEC-07**

Bộ chứng cứ PoC được lưu theo hồ sơ và phiên bản, theo cơ chế append-only ở tầng nghiệp vụ.

Thông tin cần ghi nhận:

- Người thao tác và vai trò.
- Sự kiện nghiệp vụ.
- Thời điểm UTC.
- Phiên bản tài liệu.
- SHA-256 của file nguồn và file kết quả.
- Phương thức và kết quả OTP.

Không ghi OTP dạng rõ vào log.

Thời hạn lưu trữ pháp lý dài hạn nằm ngoài phạm vi PoC. Dữ liệu thử nghiệm được lưu trong thời gian thực hiện đồ án và dọn dẹp theo quy trình bàn giao.

### 17.4. Giới hạn và nguyên tắc áp dụng

1. Các quyết định trên là baseline nghiệp vụ cho PoC, không phải bằng chứng hệ thống đã triển khai hoặc kiểm thử thành công.
2. Các yêu cầu kỹ thuật về OTP, phân quyền, transaction, idempotency, audit và xử lý token phải được kiểm chứng trong các nhiệm vụ triển khai và kiểm thử tương ứng.
3. Không tự tuyên bố chữ ký ảnh OTP có giá trị tương đương chữ ký số.
4. Không coi việc tạo lời mời hoặc gửi thông báo thành công là bằng chứng người ký đã xác minh thành công.
5. Không cho phép người ký thực hiện thao tác trái thứ tự, sai hồ sơ hoặc sai phiên bản.
6. Những nội dung ngoài phạm vi PoC hoặc cần căn cứ pháp lý tiếp tục được quản lý như phạm vi mở rộng, không tự suy diễn thành chức năng đã được phê duyệt.

### 17.5. Truy vết và cập nhật yêu cầu

Sau khi cập nhật chính sách từ PMP-56, các thành phần liên quan của PMP-34 phải được đồng bộ:

- Business Rules Register.
- Main Flow và Alternative Flow.
- Functional Requirements.
- Input/Output và các tham số.
- Acceptance Criteria.
- Requirements Traceability Matrix.
- Main Flow Diagram.
- Checklist nghiệm thu và Change Log.

Việc đồng bộ phải giữ nguyên mã định danh các yêu cầu hiện có để bảo đảm khả năng truy vết giữa các tài liệu.

Baseline phân tích và thiết kế PoC không đồng nghĩa các Acceptance Criteria đã được kiểm thử đạt, chủ nghiệp vụ đã phê duyệt hoặc Gate G0 đã Passed.

## 18. Phụ thuộc và liên kết nhiệm vụ

| Task | Nội dung | Quan hệ với PMP-34 |
| --- | --- | --- |
| PMP-33 | Chuẩn bị hồ sơ và tuyến ký | Cung cấp đầu vào |
| PMP-56 | Chính sách nghiệp vụ G0 | Cung cấp căn cứ chính sách |
| PMP-35 | Thực hiện quyết định ký | Tiếp nhận kết quả xác minh và phân quyền |
| PMP-36 | Hoàn thành tuyến ký và lưu chứng cứ | Sử dụng thông tin nghiệp vụ liên quan |
| PMP-37 | Từ chối, hết hạn, thu hồi | Cung cấp điều kiện vòng đời liên quan |
| PMP-40 | Khảo sát Fit-Gap Odoo Community | Cung cấp căn cứ lựa chọn Native/Custom |
| PMP-50 | Docker Compose dùng chung | Cung cấp môi trường triển khai sau này |
| PMP-44 | Phân quyền và kiểm soát truy cập | Hiện thực các yêu cầu phân quyền liên quan |

Các quan hệ trên phục vụ phối hợp và truy vết yêu cầu, không tự xác lập quan hệ phụ thuộc cứng trên Jira.

---

## 19. Rủi ro và biện pháp kiểm soát

| Mã | Rủi ro | Ảnh hưởng | Biện pháp đề xuất |
| --- | --- | --- | --- |
| RISK-02-01 | Lộ đường dẫn lời mời | Ký sai danh tính | Xác minh danh tính và kiểm tra quyền |
| RISK-02-02 | Lời mời hết hạn vẫn sử dụng được | Vi phạm policy | Kiểm tra hiệu lực tại máy chủ |
| RISK-02-03 | Token đã dùng bị sử dụng lại | Quyết định ký trùng | Kiểm soát token và idempotency |
| RISK-02-04 | Xác minh bị thử nhiều lần | Rủi ro bảo mật | Giới hạn thử theo policy |
| RISK-02-05 | Phát hành lại tạo người ký trùng | Sai tuyến ký | Kiểm tra đối tượng và yêu cầu lặp |
| RISK-02-06 | Tài liệu thay đổi sau phát hành | Ký sai phiên bản | Kiểm tra version và checksum |
| RISK-02-07 | Lỗi giữa chuyển trạng thái và tạo lời mời | Hồ sơ không nhất quán | Thiết kế xử lý lỗi và transaction |
| RISK-02-08 | Gửi thông báo thất bại | Người ký không nhận lời mời | Ghi nhận kết quả và quy trình xử lý |
| RISK-02-09 | Chính sách G0 chưa xác nhận | Phải sửa yêu cầu và thiết kế | Quản lý Pending và RTM |
| RISK-02-10 | Secret xuất hiện trong log | Lộ thông tin xác thực | Kiểm soát logging và dữ liệu xuất |
| RISK-02-11 | Nhầm xác minh với giá trị pháp lý | Sai phạm vi sản phẩm | Phân biệt phương thức ký và mức xác minh |

Các biện pháp trên là yêu cầu hoặc đề xuất kiểm soát, chưa phải kết quả kiểm chứng kỹ thuật.

---

## 20. Phân loại triển khai dự kiến

| Thành phần | Phân loại dự kiến | Ghi chú |
| --- | --- | --- |
| Người dùng và quyền nền tảng | Native/Custom | Cần khảo sát khả năng đáp ứng |
| Hồ sơ và lượt ký | Custom | Theo phạm vi addon Sign |
| Phát hành lời mời | Custom/Integration | Phụ thuộc Fit-Gap |
| Gửi thông báo | Native/Custom/Integration | Phụ thuộc phương thức được chọn |
| Xác minh danh tính | Native/Custom/Integration | DEC-02, chờ kiểm chứng tích hợp |
| Kiểm tra thời hạn | Custom dự kiến | Cần thiết kế |
| Kiểm soát token | Custom dự kiến | Cần thiết kế bảo mật |
| Kiểm tra thứ tự ký | Custom dự kiến | Tuần tự theo DEC-03 |
| AI | Ngoài phạm vi trực tiếp | Không có quyền tự ký hoặc xác minh thay người dùng |

Baseline: Odoo 19.0 Community.

Addon đề xuất từ nguồn: erp_sign_student.

Dependencies public được nêu trong nguồn: base, mail.

Chưa xác nhận khả năng triển khai đầy đủ của từng thành phần. Kết quả phân loại phải được đối chiếu với PMP-40.

---

## 21. Checklist nghiệm thu tài liệu

| Nội dung | Trạng thái |
| --- | --- |
| Xác định mục tiêu và phạm vi | Hoàn thành bản Draft |
| Xác định tác nhân và trách nhiệm | Hoàn thành bản Draft |
| Business Rules Register | Đã cập nhật theo feedback review |
| Đặc tả SIG-MF-02 | Đã cập nhật theo feedback review |
| Alternative Flow | Đã cập nhật theo feedback review |
| Functional Requirements | Đã cập nhật theo feedback review |
| Input, Output và tham số | Đã cập nhật bản Draft |
| Acceptance Criteria | Đã cập nhật theo feedback review |
| Requirements Traceability Matrix | Đã cập nhật theo feedback review |
| Chính sách thiết kế | Baseline phân tích/thiết kế PoC theo mục 17; các đề xuất bổ sung Pending, triển khai chính thức chờ xác nhận. |
| Main Flow Diagram Draw.io | Đã hiệu chỉnh bản Draft |
| Main Flow Diagram SVG | Đã xuất lại từ sơ đồ hiệu chỉnh |
| Liên kết sơ đồ trong Markdown | Đã bổ sung |
| Kiểm soát phát hành lại lời mời | Đã rà soát và cập nhật |
| Kiểm soát xác minh danh tính thất bại | Đã rà soát và cập nhật |
| Kiểm soát lời mời hết hạn | Đã rà soát và cập nhật |
| Đối chiếu mã chi tiết PMP-56 | DEC-01–11 (gồm DEC-07 audit, DEC-09 chống trùng, DEC-11 tích hợp) và BRR-31 theo bản merge PR #20; chờ reviewer xác nhận |
| Người thực hiện tự rà soát | Đang thực hiện |
| Reviewer xác nhận bản v0.5 | Pending |
| Rà soát liên kết FR-02-09 và Acceptance Criteria | Đã cập nhật |
| Runtime Odoo | Ngoài phạm vi |
| Gate G0 Passed | Chưa xác nhận |

Tài liệu Draft v0.5, cập nhật ngày 02/01/2027, đồng bộ chính sách từ PMP-56 đã merge; chưa được nghiệm thu cuối cùng và Gate G0 chưa Passed.

Chưa có nghiệm thu cuối cùng cho bản v0.5. Thống nhất nội bộ chính sách PoC không thay thế xác nhận của chủ nghiệp vụ.

---

## 22. Kết luận

Tài liệu SIG-UR-02 đặc tả yêu cầu phát hành lời mời và xác minh danh tính người ký trong phân hệ Sign.

Phạm vi tài liệu bao gồm:

- 19 Business Rules.
- 5 bước Main Flow.
- 15 Alternative Flow và Exception Flow.
- 11 Functional Requirements.
- 20 Acceptance Criteria.
- 19 dòng Requirements Traceability Matrix.

Bản Draft v0.5 kế thừa các chỉnh sửa review trước và cập nhật đồng bộ điều kiện xem, ký, từ chối, OTP, phát hành lại, thời hạn và truy vết theo baseline G0 hiện hành.

Main Flow Diagram được lưu dưới hai định dạng Draw.io và SVG, liên kết tại Mục 10.3.

Bản v0.5 đối chiếu PMP-56 đã merge PR #20, giữ đề xuất bổ sung ở Pending và giữ nguyên mã yêu cầu. Đây là đặc tả phân tích/thiết kế, chưa có kết luận kiểm thử runtime.

Tài liệu Draft v0.5 chờ reviewer nghiệm thu. Chưa xác nhận Gate G0 Passed, triển khai runtime, kết quả kiểm thử, hiệu lực pháp lý hoặc khả năng tích hợp nhà cung cấp.

## 23. Change Log

| Phiên bản | Ngày | Người cập nhật | Nội dung | Trạng thái |
| --- | --- | --- | --- | --- |
| v0.1 | 18/12/2026 | Trần Đình Thành | Khởi tạo bản Draft phân tích SIG-UR-02 | Draft |
| v0.1 | 18/12/2026 | Trần Đình Thành | Bổ sung Main Flow Diagram, Draw.io, SVG và liên kết sơ đồ trong Markdown | Draft |
| v0.1 | 18/12/2026 | Trần Đình Thành | Đồng bộ FR và AC, cập nhật checklist nghiệm thu và kết luận | Draft |
| v0.2 | 19/12/2026 | Trần Đình Thành | Cập nhật Business Rules, Main Flow và Alternative Flow theo feedback về phát hành lại lời mời, xác minh thất bại và lời mời hết hạn | Draft |
| v0.2 | 19/12/2026 | Trần Đình Thành | Đồng bộ Functional Requirements, Acceptance Criteria và Requirements Traceability Matrix | Draft |
| v0.2 | 19/12/2026 | Trần Đình Thành | Hiệu chỉnh Main Flow Diagram, cập nhật Draw.io và SVG | Draft |
| v0.2 | 19/12/2026 | Trần Đình Thành | Cập nhật phiên bản, checklist nghiệm thu và kết luận; giữ Pending G0 và chuẩn bị nghiệm thu lại | Draft |
| v0.3 | 20/12/2026 | Trần Đình Thành | Hiệu chỉnh liên kết FR-02-09, Acceptance Criteria và RTM theo feedback review lần 2; giữ nguyên Pending G0 | Draft |
| v0.3 | 21/12/2026 | Trần Đình Thành | Đồng bộ Mục 21 và Mục 22 theo feedback review lần 3; hoàn thiện kết luận phiên bản v0.3, giữ Pending G0 | Draft - Pending Review |
| v0.4 | 28/12/2026 | Bản đề xuất để Thành rà soát | Đồng bộ PMP-56 v0.6 theo góp ý PR #21. Giữ nguyên sơ đồ và mã yêu cầu. | Draft |
| v0.5 | 01/01/2027 | Bản đề xuất để Thành rà soát | Đồng bộ baseline PMP-56 đã merge PR #20; phân biệt người ký nội bộ/bên ngoài, OTP khi ký/từ chối, thời hạn và cấp lại; giữ mã truy vết và các đề xuất Pending. | Draft |
| v0.5 | 02/01/2027 | Bản đề xuất để Thành rà soát | Bổ sung truy vết SIG-G0-BRR-31/DEC-07 và đồng bộ BRR-02-18, FR-02-11, AC-02-19, RTM, checklist DEC-07/09/11; giữ nguyên mã yêu cầu. | Draft |

