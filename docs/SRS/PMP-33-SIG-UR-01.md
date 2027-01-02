# PMP-33 – Phân tích yêu cầu chuẩn bị hồ sơ và tuyến ký

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Mã nhiệm vụ | PMP-33 |
| Sprint | Sprint 2 |
| Người thực hiện | Trần Đình Thành |
| Reviewer | Nguyễn Quốc Tuấn |
| Phiên bản | v0.5 · 02/01/2027 |
| Trạng thái | Revised for Review – chưa nghiệm thu |
| Baseline kỹ thuật | Odoo 19.0 Community |
| Chính sách G0 | [PMP-56 đã merge PR #20, commit 9297bb8, 30/12/2026](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md) · Sign Core Go cho phân tích và thiết kế PoC; AI-01/02 Conditional Go cho thiết kế và chuẩn bị dữ liệu, No-Go cho huấn luyện khi chưa đủ điều kiện; triển khai nghiệp vụ chính thức chờ xác nhận; Gate G0 chưa Passed. |

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

Phân tích và đặc tả yêu cầu nghiệp vụ chuẩn bị hồ sơ và tuyến ký, bảo đảm hồ sơ được thiết lập đầy đủ thông tin tài liệu, phiên bản, checksum, người ký, vai trò, thứ tự ký, vị trí ký, phương thức xác minh và hạn ký trước khi phát hành lời mời.

Giải quyết vấn đề thiếu nhất quán giữa tài liệu cần ký, phiên bản tài liệu và trách nhiệm của từng người tham gia tuyến ký.

Xây dựng cơ sở cho thiết kế, lập trình và kiểm thử chức năng SIG-FR-01, đồng thời bảo đảm khả năng truy vết giữa Business Requirements, Business Rules, User Requirements, Main Flow, Functional Requirements và Acceptance Criteria.

### 2.2. Phạm vi thực hiện (In Scope)

| STT | Nội dung |
|---|---|
| 1 | Phân tích tác nhân, vai trò và quyền chuẩn bị hồ sơ ký. |
| 2 | Xác định dữ liệu đầu vào và đầu ra của hồ sơ ký. |
| 3 | Lựa chọn tài liệu, xác định phiên bản và checksum. |
| 4 | Thiết lập người ký, vai trò và thứ tự ký. |
| 5 | Xác định vị trí hoặc phần cần xác nhận. |
| 6 | Lựa chọn phương thức xác minh và hạn ký theo chính sách. |
| 7 | Kiểm tra và lưu hồ sơ ở trạng thái Draft. |
| 8 | Phân tích luồng chính, luồng thay thế và ngoại lệ. |
| 9 | Phân rã yêu cầu chức năng và xây dựng tiêu chí chấp nhận. |
| 10 | Xây dựng ma trận truy vết yêu cầu. |

### 2.3. Ngoài phạm vi (Out of Scope)

| STT | Nội dung | Yêu cầu liên quan |
|---|---|---|
| 1 | Phát hành lời mời và thực hiện xác minh người ký. | SIG-FR-02 |
| 2 | Xem tài liệu và thực hiện quyết định ký. | SIG-FR-03 |
| 3 | Hoàn thành tuyến ký và lưu bộ chứng cứ. | SIG-FR-04 |
| 4 | Từ chối, hết hạn hoặc thu hồi hồ sơ ký. | SIG-FR-05 |
| 5 | Trích xuất điều khoản bằng AI. | SIG-FR-06 |
| 6 | Đánh giá sai khác điều khoản bằng AI. | SIG-FR-07 |
| 7 | Thiết kế cơ sở dữ liệu, lập trình và triển khai Custom Addon. | Giai đoạn thiết kế và lập trình |
| 8 | Xác nhận giá trị pháp lý của chữ ký điện tử hoặc chữ ký số. | Chính sách G0 |

Các ràng buộc về bảo toàn file gốc và tuyến sau phát hành được ghi nhận để bảo đảm nhất quán DEC-03/05/06. Không thực hiện phát hành, thu hồi hoặc lập hồ sơ thay thế trong PMP-33.

## 3. Tác nhân, vai trò, Input và Output

### 3.1. Tác nhân và vai trò

| Tác nhân | Phân loại | Vai trò và trách nhiệm |
|---|---|---|
| Người khởi tạo | Chính | Chuẩn bị hồ sơ và thiết lập tuyến ký theo quyền. |
| Signer | Liên quan | Chỉ xem và quyết định khi đúng lượt, phiên bản, đủ quyền và xác minh ở luồng sau; không có quyền tạo/sửa Draft theo vai trò Signer. |
| Manager | Liên quan | Tạo/sửa Draft trong phạm vi phân công và quyền trên hồ sơ, tài liệu nguồn, công ty. |
| Administrator | Hỗ trợ | Quản trị cấu hình kỹ thuật, không mặc định có quyền đọc hợp đồng, tạo/sửa nháp, ký thay hoặc sửa chứng cứ. |

Người khởi tạo (Requester) tạo/sửa hồ sơ mình sở hữu, có quyền trên tài liệu nguồn. Theo DEC-08, máy chủ mặc định từ chối khi thiếu quyền; kiểm tra vai trò, công ty, hồ sơ, phiên bản, lượt và ủy quyền tương ứng trên mọi đường truy cập, kể cả URL/API, tải file, export và tác vụ nền.

### 3.2. Dữ liệu đầu vào (Input)

| STT | Dữ liệu | Mô tả | Ràng buộc |
|---|---|---|---|
| 1 | Tài liệu gốc | Tài liệu cần ký | Không thay đổi file gốc đang ký. |
| 2 | Phiên bản tài liệu | Bản tài liệu được lựa chọn | Phải xác định đúng phiên bản. |
| 3 | Checksum | SHA-256 riêng của file gốc do hệ thống xác định | Gắn đúng phiên bản; không chỉ dựa vào SHA-1 của tệp đính kèm. |
| 4 | Mục đích ký | Lý do chuẩn bị hồ sơ | Chi tiết chưa được quy định. |
| 5 | Người khởi tạo | Người chuẩn bị hồ sơ | Có quyền sử dụng đúng phiên bản tài liệu. |
| 6 | Người ký | Người được chỉ định ký | Người ký không hợp lệ phải sửa. |
| 7 | Vai trò | Trách nhiệm của người ký | Phải được xác định trong tuyến ký. |
| 8 | Thứ tự ký | Tuyến tuần tự | Mỗi lượt có thứ tự rõ ràng. Nếu trùng, yêu cầu sửa. |
| 9 | Vị trí ký | Vị trí hoặc phần cần xác nhận | Phải xác định trong quá trình chuẩn bị. |
| 10 | Kênh OTP | Email hoặc SMS | Phải có liên hệ phù hợp. Không tự đổi kênh. |
| 11 | Cấu hình hạn | Hạn hồ sơ và lời mời | Dùng giá trị hợp lệ theo DEC-04. Chưa tính thời điểm hết hạn khi lưu nháp. |
| 12 | Email người ký | Địa chỉ nhận mã | Bắt buộc nếu chọn Email OTP. |
| 13 | Số điện thoại người ký | Số nhận mã | Bắt buộc nếu chọn SMS OTP. |

**Điều kiện lưu Draft tại S05.** Cần có tài liệu, phiên bản và checksum tương ứng, mục đích ký, người tạo đủ quyền, người ký hợp lệ, vai trò, thứ tự, vị trí hoặc phần cần xác nhận, kênh cùng liên hệ phù hợp và cấu hình hạn hợp lệ. Hệ thống xác định checksum từ tài liệu. Chỉ yêu cầu thông tin liên hệ tương ứng kênh đã chọn. Không phát sinh OTP hoặc lời mời ở bước này.

### 3.3. Dữ liệu đầu ra (Output)

| STT | Dữ liệu | Mô tả |
|---|---|---|
| 1 | Hồ sơ ký Draft | Hồ sơ đã được kiểm tra và lưu nháp; trạng thái hồ sơ là `Draft`. |
| 2 | Tuyến ký | Thông tin người ký, vai trò, thứ tự và vị trí ký đã thiết lập. |
| 3 | Phiên bản và checksum | Thông tin liên kết tuyến ký với bản tài liệu xác định. |
| 4 | Trạng thái lượt ký | Ở giai đoạn hồ sơ Draft, lượt ký ở trạng thái `Chưa đến lượt`; chưa được mở để người ký thực hiện. |

### 3.4. Điều kiện trước (Preconditions)

- Kích hoạt: Có tài liệu cần ký.
- Tiền điều kiện: Có quyền dùng đúng phiên bản tài liệu.

### 3.5. Điều kiện sau (Postconditions)

- Hồ sơ ghi rõ nội dung và trách nhiệm ký.
- Hồ sơ được kiểm tra và lưu ở trạng thái `Draft`.
- Tuyến ký gắn với phiên bản và checksum xác định.
- Theo vòng đời tại `REQUIREMENTS.md` mục 4, lượt ký ở trạng thái ban đầu `Chưa đến lượt`; chưa được chuyển sang `Sẵn sàng`.
- Chưa chuyển hồ sơ sang `Chờ ký`, chưa phát hành lời mời và chưa phát sinh quyết định ký.

**Nguồn tham chiếu:** `REQUIREMENTS.md` – Phân hệ Sign (chuyển thể ngày 16/12/2026), mục 3, 4, 5, SIG-MF-01, SIG-AC-01 và SIG-RQ-CORE-01; Jira PMP-17 (SIG-BR-01) và PMP-22 (SIG-UR-01).

## 4. Business Requirements và Business Rules

### 4.1. Business Requirement – SIG-BR-01

**Tên yêu cầu:** Quản lý việc chuẩn bị hồ sơ và tuyến ký.

**Mô tả đề xuất:**

Hệ thống cần hỗ trợ người có thẩm quyền chuẩn bị hồ sơ ký trên một phiên bản tài liệu xác định, thiết lập đầy đủ người tham gia, trách nhiệm, thứ tự ký, vị trí xác nhận, phương thức xác minh và hạn ký trước khi phát hành.

**Mục tiêu nghiệp vụ:**

- Chuẩn hóa quá trình chuẩn bị hồ sơ ký.
- Bảo đảm xác định được tài liệu và phiên bản cần ký.
- Xác định rõ trách nhiệm của từng người tham gia tuyến ký.
- Hạn chế sai sót trong quá trình chuẩn bị hồ sơ.
- Tạo cơ sở kiểm tra tính toàn vẹn của tài liệu trong các giai đoạn tiếp theo.

**Truy vết:** SIG-BR-01 → SIG-UR-01 → SIG-FR-01 / SIG-MF-01 → SIG-RQ-CORE-01 / SIG-AC-01.

PMP-17 xác định mục tiêu nghiệp vụ SIG-BR-01. PMP-33 phân rã thành luồng, chức năng và tiêu chí kiểm tra cho SIG-UR-01.

### 4.2. Business Rules Register

Quy ước trạng thái theo PMP-56:

- `Specified`: Quy tắc đã được nêu trong tài liệu nguồn; không đồng nghĩa đã được người có thẩm quyền phê duyệt.
- `Pending G0`: Quyết định hoặc tham số chính sách liên quan chưa được xác nhận.
- `Confirmed`: Đã được người có thẩm quyền xác nhận và có minh chứng.

| Mã Business Rule | Nội dung quy tắc | Nguồn PMP-56 / REQUIREMENTS | Decision liên quan | Trạng thái quy tắc |
|---|---|---|---|---|
| SIG-G0-BRR-01 | Người khởi tạo phải có quyền sử dụng tài liệu và phiên bản được chọn. | PMP-56 BRR-01; REQUIREMENTS mục 3 | SIG-G0-DEC-08 | Specified |
| SIG-G0-BRR-02 | Hồ sơ ký phải gắn với phiên bản và checksum xác định. | PMP-56 BRR-02; REQUIREMENTS mục 4, RQ-CORE-01 | SIG-G0-DEC-05 | Specified |
| SIG-G0-BRR-03 | Không thay đổi file gốc của hồ sơ đang ký; đổi nội dung sau phát hành phải tạo cả phiên bản mới và hồ sơ thay thế, không chuyển chữ ký cũ. | PMP-56 BRR-03; REQUIREMENTS mục 5, RQ-CORE-01 | SIG-G0-DEC-05 | Specified |
| SIG-G0-BRR-04 | Tuyến ký phải xác định người ký, vai trò, thứ tự và vị trí hoặc phần cần xác nhận. | PMP-56 BRR-04; REQUIREMENTS mục 4, MF-01 | SIG-G0-DEC-03 | Specified |
| SIG-G0-BRR-05 | Người ký không hợp lệ phải được yêu cầu chỉnh sửa trước khi lưu hồ sơ hợp lệ. | PMP-56 BRR-05; REQUIREMENTS MF-01 | SIG-G0-DEC-02, SIG-G0-DEC-08 | Specified |
| SIG-G0-BRR-06 | Hồ sơ phải có phương thức xác minh và hạn ký theo chính sách được chốt. | PMP-56 BRR-06; REQUIREMENTS MF-01, mục 9 | SIG-G0-DEC-02, SIG-G0-DEC-04 | Specified |
| SIG-G0-BRR-30 | Mọi thao tác phải được kiểm tra quyền tại máy chủ, bao gồm URL trực tiếp, tải file, export và tác vụ nền. | PMP-56 BRR-30; REQUIREMENTS mục 3, 8 | SIG-G0-DEC-08 | Specified |
| SIG-G0-BRR-34 | Không tuyên bố quy trình review hoặc ảnh chữ ký là chữ ký số có chứng thư khi chưa có căn cứ xác nhận. | PMP-56 BRR-34; REQUIREMENTS mục 9, 11 | SIG-G0-DEC-01, SIG-G0-DEC-10 | Specified |
| SIG-G0-BRR-40 | AI chỉ tạo đề nghị; không tự ký, tự thêm người ký, tự từ chối hợp đồng hoặc kết luận pháp lý. | PMP-56 BRR-40; REQUIREMENTS RQ-CORE-01, RQ-CORE-03, AI-RQ-08 | SIG-G0-DEC-12, SIG-G0-DEC-13 | Specified |

Các mã cũ trong bản nháp PMP-33 được chuẩn hóa theo bảng ánh xạ tại Mục 4.3. Yêu cầu lưu hồ sơ Draft là điều kiện luồng và yêu cầu chức năng tại SIG-MF-01/S05, SIG-FR-01-06; không tạo một Business Rule G0 riêng khi PMP-56 không có quy tắc tương ứng.

### 4.3. Bảng ánh xạ mã BRR và quyết định G0

| Mã cũ trong PMP-33 | Mã chuẩn hóa / nơi truy vết | Nội dung | Nguồn tham chiếu |
|---|---|---|---|
| SIG-BRR-01-01 | SIG-G0-BRR-01; SIG-G0-BRR-30 | Quyền sử dụng tài liệu và kiểm tra quyền trên mọi đường truy cập. | PMP-56 BRR-01, BRR-30; REQUIREMENTS mục 3 |
| SIG-BRR-01-02 | SIG-G0-BRR-02 | Phiên bản và checksum của tài liệu. | PMP-56 BRR-02; REQUIREMENTS mục 4, RQ-CORE-01 |
| SIG-BRR-01-03 | SIG-G0-BRR-03 | Bảo toàn file gốc; đổi nội dung sau phát hành tạo phiên bản mới và hồ sơ thay thế liên kết bản gốc. | PMP-56 BRR-03; REQUIREMENTS mục 5, RQ-CORE-01 |
| SIG-BRR-01-04 | SIG-G0-BRR-05 | Điều kiện người ký hợp lệ; tham số cụ thể phụ thuộc DEC-02. | PMP-56 BRR-05; DEC-02, DEC-08 |
| SIG-BRR-01-05 | SIG-G0-BRR-04 | Người ký, vai trò, thứ tự và vị trí xác nhận. | PMP-56 BRR-04; DEC-03 |
| SIG-BRR-01-06 | SIG-G0-BRR-04 | Vị trí hoặc phần tài liệu cần xác nhận thuộc cấu hình tuyến ký. | PMP-56 BRR-04; REQUIREMENTS MF-01 |
| SIG-BRR-01-07 | SIG-G0-BRR-06 | Phương thức và mức xác minh người ký. | PMP-56 BRR-06; DEC-02 |
| SIG-BRR-01-08 | SIG-G0-BRR-06 | Hạn ký theo chính sách được xác nhận. | PMP-56 BRR-06; DEC-04 |
| SIG-BRR-01-09 | SIG-MF-01/S05 và SIG-FR-01-06 | Kiểm tra và lưu hồ sơ Draft; không có BRR G0 độc lập tương ứng trong PMP-56. | REQUIREMENTS mục 4, MF-01, FR-01 |
| SIG-BRR-01-10 | SIG-G0-BRR-40 | AI không tự động bổ sung người ký hoặc thực hiện quyết định thay người dùng. | PMP-56 BRR-40; RQ-CORE-01, AI-RQ-08 |

### 4.4. Quyết định chính sách G0 liên quan

Đối chiếu [PMP-56 đã merge PR #20, commit `9297bb8`, ngày 30/12/2026](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md). 13 DEC là baseline thống nhất nội bộ nhóm cho phân tích và thiết kế PoC, không thay thế phê duyệt chính thức của chủ nghiệp vụ. Sign Core: Go cho phân tích và thiết kế PoC; AI-01/02: Conditional Go cho thiết kế và chuẩn bị dữ liệu; No-Go cho huấn luyện khi chưa đủ điều kiện. Triển khai nghiệp vụ chính thức chờ xác nhận, Gate G0 chưa Passed. Trạng thái Specified không đồng nghĩa đã được phê duyệt chính thức.

| Mã cũ | Mã Decision chuẩn | Nội dung chính sách liên quan | Trạng thái |
|---|---|---|---|
| G0-SIG-01 | SIG-G0-DEC-02 | Nội bộ đăng nhập Odoo, đúng quyền, lượt và phiên bản để xem; OTP khi ký. Người ngoài có lời mời hợp lệ, đúng người/hồ sơ/phiên bản/lượt và OTP trước khi xem; khi ký cần kết quả OTP còn hiệu lực, không nhập lại mã đã dùng. | Baseline PoC |
| G0-SIG-02 | SIG-G0-DEC-03 | Tuyến tuần tự; chỉ mở lượt đầu khi phát hành hợp lệ, tối đa một lượt sẵn sàng; chỉ mở lượt sau khi lượt trước ký hợp lệ, không bỏ qua lượt bắt buộc, không đổi tuyến đã phát hành. | Baseline PoC |
| G0-SIG-03 | SIG-G0-DEC-01/02/04 | OTP Email hoặc SMS, hiệu lực 5 phút, tối đa 5 lần sai (chặn mã đó), gửi lại cách ít nhất 60 giây. Mã dùng một lần, mã mới vô hiệu mã cũ. Kết quả xác minh không vượt hạn OTP. MF-01 chỉ cấu hình. | Baseline PoC |
| G0-SIG-04 | SIG-G0-DEC-04 | Lời mời mặc định 7 ngày từ phát hành lời mời, hồ sơ 30 ngày từ phát hành hồ sơ; có thể cấu hình, hạn mời không vượt hạn hồ sơ. Không tính hạn khi Draft. Chỉ chủ hồ sơ hoặc quản lý đủ quyền gia hạn trước hạn khi Waiting/Signing; ghi audit, không tự gia hạn lời mời. | Baseline PoC |
| G0-SIG-05 | SIG-G0-DEC-05/06 | Cấp lại chỉ đúng lượt đang mở khi hồ sơ còn hiệu lực, giữ hồ sơ, phiên bản, người ký và lượt, vô hiệu token cũ. Đổi nội dung sau phát hành: thu hồi hồ sơ còn hiệu lực, tạo phiên bản mới và hồ sơ thay thế liên kết bản gốc, thiết lập tuyến và phát hành lời mời mới; không chuyển chữ ký/chứng cứ cũ để xác nhận bản mới. | Baseline PoC |
| G0-SIG-06 | SIG-G0-DEC-01/10 | Ký ảnh có OTP, không tuyên bố chữ ký số có chứng thư hay chứng nhận tuân thủ. Chỉ trình diễn giao dịch thật qua kênh đã kiểm thử thành công và có minh chứng. | Baseline PoC |

DEC-08 quy định bốn vai trò ở mục 3.1. DEC-12/13 được truy vết qua BRR-40; AI không tự thêm người ký. Chọn kênh tại MF-01 chưa chứng minh tích hợp gửi OTP. Các đề xuất phiên xem tối đa 30 phút, giới hạn gửi lại 3 lần/15 phút, bộ đếm 5 lần sai/15 phút và điều kiện khóa/reset vẫn Pending theo PMP-56; thuộc phạm vi MF-02/03, không đưa vào AC của MF-01.

## 5. User Requirements

### 5.1. SIG-UR-01 – Chuẩn bị hồ sơ và tuyến ký

| Thuộc tính | Nội dung |
|---|---|
| Mã yêu cầu | SIG-UR-01 |
| Tên yêu cầu | Chuẩn bị hồ sơ và tuyến ký |
| Business Requirement | SIG-BR-01 |
| Tác nhân chính | Người khởi tạo |
| Main Flow | SIG-MF-01 |
| Functional Requirement | SIG-FR-01 |
| Acceptance Criteria | SIG-AC-01 |
| Yêu cầu bổ sung | SIG-RQ-CORE-01 |
| Trạng thái | Draft |

### 5.2. User Story

Là người khởi tạo có quyền sử dụng tài liệu, tôi muốn chuẩn bị hồ sơ ký và thiết lập tuyến ký trên một phiên bản tài liệu xác định để bảo đảm nội dung cần ký, trách nhiệm của từng người ký và các điều kiện ký được xác định trước khi phát hành lời mời.

### 5.3. Nhu cầu người dùng

Người khởi tạo cần có khả năng:

- Lựa chọn tài liệu và phiên bản cần ký.
- Xác định checksum tương ứng với tài liệu.
- Thiết lập danh sách người ký, vai trò và thứ tự ký.
- Đánh dấu vị trí hoặc phần cần xác nhận.
- Lựa chọn phương thức xác minh và hạn ký.
- Kiểm tra thông tin và lưu hồ sơ nháp.
- Nhận thông báo khi tài liệu hoặc người ký không hợp lệ.

### 5.4. Kết quả mong đợi

Hồ sơ ký được chuẩn bị đầy đủ, có thể truy vết đến phiên bản tài liệu xác định và thể hiện rõ trách nhiệm của từng người tham gia tuyến ký.

User Story trên được giữ theo Jira PMP-22 – SIG-UR-01. Các chi tiết phân rã trong PMP-33 phải truy vết về Story này và `REQUIREMENTS.md`.

## 6. Main Flow và Alternative Flow

### 6.1. Main Flow – SIG-MF-01

| Thuộc tính | Nội dung |
|---|---|
| Mã luồng | SIG-MF-01 |
| Tên luồng | Chuẩn bị hồ sơ và tuyến ký |
| Tác nhân chính | Người khởi tạo |
| Kích hoạt | Có tài liệu cần ký |
| Tiền điều kiện | Có quyền dùng đúng phiên bản tài liệu |
| Yêu cầu liên quan | SIG-FR-01 |
| Hậu điều kiện | Hồ sơ ghi rõ nội dung và trách nhiệm ký |

### 6.2. Chi tiết luồng chính

| Bước | Nội dung theo REQUIREMENTS.md | Thao tác người dùng | Phản hồi hệ thống |
|---|---|---|---|
| S01 | Chọn tài liệu và chụp checksum. | Lựa chọn tài liệu và phiên bản cần ký. | Kiểm tra quyền, xác định phiên bản và SHA-256 của file gốc. |
| S02 | Xác định người ký, vai trò và thứ tự. | Lựa chọn người ký và thiết lập vai trò, thứ tự. | Kiểm tra tính hợp lệ của thông tin tuyến ký. |
| S03 | Đánh dấu vị trí hoặc phần cần xác nhận. | Xác định vị trí, nội dung cần xác nhận và các trường bắt buộc của từng lượt. | Ghi nhận trên đúng phiên bản và đúng lượt. |
| S04 | Cấu hình xác minh và hạn. | Chọn Email hoặc SMS, kiểm tra liên hệ và hạn. | Kiểm tra kênh, liên hệ tương ứng và hạn theo DEC-04. Chưa gửi mã. |
| S05 | Kiểm tra và lưu Draft. | Xem lại hồ sơ rồi lưu. | Kiểm tra mục 3.2, quyền và xung đột phiên bản. Chỉ lưu cấu hình hợp lệ, không nhân đôi lượt ký. |

### 6.3. Alternative Flow

#### SIG-AF-01-01 – Người ký không hợp lệ

| Thuộc tính | Nội dung |
|---|---|
| Bước phát sinh | S02 |
| Điều kiện | Người ký được lựa chọn không hợp lệ theo chính sách nghiệp vụ. |
| Xử lý hệ thống | Thông báo và yêu cầu chỉnh sửa thông tin người ký. |
| Xử lý người dùng | Lựa chọn hoặc điều chỉnh người ký. |
| Điểm quay lại | S02 |
| Kết quả | Chỉ tiếp tục khi thông tin người ký đáp ứng điều kiện hợp lệ. |
| Business Rule | SIG-G0-BRR-05 |

#### SIG-AF-01-02 – File đang thay đổi

| Thuộc tính | Nội dung |
|---|---|
| Bước phát sinh | S01 hoặc khi kiểm tra lại tại S05 |
| Điều kiện | File đang thay đổi hoặc không còn khớp với phiên bản/checksum đã xác định. |
| Xử lý hệ thống | Yêu cầu lựa chọn phiên bản ổn định trước khi tiếp tục. |
| Xử lý người dùng | Lựa chọn lại phiên bản tài liệu ổn định. |
| Điểm quay lại | S01 |
| Kết quả | Tuyến ký được liên kết với phiên bản và checksum xác định. |
| Business Rule | SIG-G0-BRR-02, SIG-G0-BRR-03 |


### 6.4. Ngoại lệ bổ sung

| Mã | Điều kiện | Xử lý đề xuất | Nguồn |
|---|---|---|---|
| SIG-EX-01-01 | Người khởi tạo không có quyền sử dụng tài liệu hoặc phiên bản được chọn. | Từ chối thao tác tại máy chủ; thông báo người dùng không có quyền truy cập tài liệu. Không tạo hồ sơ ký. | SIG-G0-BRR-01, SIG-G0-BRR-30, SIG-FR-01-01, SIG-AC-01-02 |
| SIG-EX-01-02 | Một hoặc nhiều trường dữ liệu bắt buộc còn thiếu. | Thông báo chính xác trường thiếu; không lưu cấu hình không hợp lệ, không chuyển hồ sơ sang Chờ ký và không tạo lời mời. | SIG-MF-01/S05, SIG-FR-01-06, SIG-AC-01-09 |
| SIG-EX-01-03 | Người ký thiếu vai trò hoặc thứ tự ký không đầy đủ, không hợp lệ theo chính sách đã xác nhận. | Yêu cầu người khởi tạo chỉnh sửa thông tin người ký, vai trò và thứ tự. Không lưu cấu hình tuyến ký không hợp lệ. | SIG-MF-01/S02, SIG-G0-BRR-04, SIG-G0-BRR-05, SIG-AC-01-10 |
| SIG-EX-01-04 | Vị trí hoặc phần cần xác nhận nằm ngoài trang, ngoài vùng tài liệu hoặc không đáp ứng điều kiện cấu hình. | Từ chối vị trí không hợp lệ; thông báo vị trí cần điều chỉnh và yêu cầu người khởi tạo chọn lại. | SIG-MF-01/S03, SIG-G0-BRR-04, SIG-AC-01-11 |
| SIG-EX-01-05 | Kênh ngoài phạm vi PoC hoặc thiếu liên hệ tương ứng. | Báo lỗi theo người ký và kênh. Không tự thay kênh. | SIG-MF-01/S04, SIG-G0-BRR-06, SIG-AC-01-12 |
| SIG-EX-01-06 | Hạn nhập sai, hạn mời vượt hạn hồ sơ hoặc thiếu cả cấu hình riêng lẫn mặc định hợp lệ. | Chỉ rõ lỗi. Không dùng mặc định để che giá trị sai. | SIG-MF-01/S04, SIG-G0-BRR-06, SIG-AC-01-13 |

Sử dụng cấu hình mặc định hợp lệ khi người tạo để trống tùy chỉnh theo DEC-04. Trường hợp này thuộc luồng lưu thành công, xem AC-14 đề xuất.

## 7. Main Flow Diagram

Sơ đồ thể hiện năm bước chính của SIG-MF-01 và các nhánh xử lý khi không có quyền sử dụng tài liệu, người ký không hợp lệ hoặc file đang thay đổi.

![Main Flow Diagram - SIG-MF-01](diagrams/PMP-33-SIG-MF-01.svg)

**Hình 1. Main Flow Diagram – SIG-MF-01: Chuẩn bị hồ sơ và tuyến ký.**

Sơ đồ kết thúc khi hồ sơ được lưu ở trạng thái Draft, không bao gồm phát hành lời mời hoặc thực hiện quyết định ký.

Các điểm kiểm tra quyền, kiểm tra lại checksum và điều chỉnh dữ liệu là chi tiết phân tích bổ sung từ các ràng buộc của tài liệu nguồn.

## 8. Functional Requirements

### 8.1. Yêu cầu chức năng tổng quát

**SIG-FR-01:** Hệ thống phải hỗ trợ chuẩn bị hồ sơ và tuyến ký. Hồ sơ ghi rõ nội dung và trách nhiệm ký.

Nguồn: REQUIREMENTS.md, mục 5.

### 8.2. Phân rã Functional Requirements

| Mã FR | Tên chức năng | Main Flow | Business Rules |
|---|---|---|---|
| SIG-FR-01-01 | Lựa chọn tài liệu và phiên bản | S01 | SIG-G0-BRR-01, SIG-G0-BRR-30 |
| SIG-FR-01-02 | Xác định checksum tài liệu | S01 | SIG-G0-BRR-02, SIG-G0-BRR-03 |
| SIG-FR-01-03 | Thiết lập người ký, vai trò và thứ tự | S02 | SIG-G0-BRR-04, SIG-G0-BRR-05, SIG-G0-BRR-40 |
| SIG-FR-01-04 | Xác định vị trí hoặc phần cần xác nhận | S03 | SIG-G0-BRR-04 |
| SIG-FR-01-05 | Thiết lập phương thức xác minh và hạn ký | S04 | SIG-G0-BRR-06 |
| SIG-FR-01-06 | Kiểm tra và lưu hồ sơ nháp | S05 | SIG-G0-BRR-01, SIG-G0-BRR-02, SIG-G0-BRR-03, SIG-G0-BRR-04, SIG-G0-BRR-05, SIG-G0-BRR-06, SIG-G0-BRR-30 |

### 8.3. SIG-FR-01-01 – Lựa chọn tài liệu và phiên bản

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Cho phép người khởi tạo lựa chọn đúng tài liệu và phiên bản được phép sử dụng. |
| Tác nhân | Người khởi tạo |
| Input | Tài liệu, phiên bản, thông tin người khởi tạo. |
| Output | Tài liệu và phiên bản đã được lựa chọn hợp lệ. |
| Tham số nghiệp vụ | Mã tài liệu, mã phiên bản, mã người khởi tạo. |
| Tiền điều kiện | Có tài liệu cần ký và người khởi tạo có quyền sử dụng. |
| Quy tắc xử lý | Kiểm tra quyền tại máy chủ, xác định phiên bản và kiểm tra tính ổn định của tài liệu. |
| Hậu điều kiện | Xác định được phiên bản tài liệu phục vụ việc tạo hồ sơ ký. |
| Ngoại lệ | Không có quyền hoặc tài liệu đang thay đổi. |
| Xử lý ngoại lệ | Từ chối thao tác không có quyền hoặc yêu cầu lựa chọn phiên bản ổn định. |
| Acceptance Criteria | SIG-AC-01-01, SIG-AC-01-02, SIG-AC-01-03 |
| Nguồn | Mục 3, SIG-MF-01, SIG-RQ-CORE-01 |

### 8.4. SIG-FR-01-02 – Xác định checksum tài liệu

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Xác định giá trị kiểm tra tính toàn vẹn của phiên bản tài liệu cần ký. |
| Tác nhân | Người khởi tạo; hệ thống thực hiện xử lý checksum. |
| Input | Nội dung file và phiên bản tài liệu đã lựa chọn. |
| Output | Checksum tương ứng với phiên bản tài liệu. |
| Tham số nghiệp vụ | Mã tài liệu, mã phiên bản, nội dung file, checksum. |
| Tiền điều kiện | Tài liệu được phép sử dụng và phiên bản ổn định. |
| Quy tắc xử lý | Xác định SHA-256 riêng từ nội dung file gốc và liên kết checksum với đúng phiên bản. |
| Hậu điều kiện | Hồ sơ có thông tin phục vụ kiểm tra tính toàn vẹn của tài liệu. |
| Ngoại lệ | File thay đổi hoặc checksum không còn khớp với nội dung. |
| Xử lý ngoại lệ | Yêu cầu lựa chọn phiên bản ổn định và xác định lại checksum. |
| Acceptance Criteria | SIG-AC-01-03, SIG-AC-01-06, SIG-AC-01-07 |
| Nguồn | SIG-MF-01, SIG-AC-01, SIG-RQ-CORE-01 |

Việc gắn hồ sơ với phiên bản và checksum xác định được truy vết theo SIG-G0-BRR-02 và DEC-05. SHA-256 của file gốc được nêu tại DEC-03 (chuẩn bị hồ sơ và tuyến ký); DEC-11 bổ sung căn cứ kiểm tra toàn vẹn khi lưu trữ file, không chỉ dựa vào SHA-1 của tệp đính kèm. DEC-05 là căn cứ chính cho mapping phiên bản/checksum. Cơ chế triển khai và lưu trữ cụ thể thuộc giai đoạn thiết kế, chưa được kiểm chứng runtime.

### 8.5. SIG-FR-01-03 – Thiết lập người ký, vai trò và thứ tự

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Xác định rõ người tham gia và trách nhiệm của từng người trong tuyến ký. |
| Tác nhân | Người khởi tạo |
| Input | Danh sách người ký, vai trò và thứ tự ký. |
| Output | Tuyến ký đã được thiết lập. |
| Tham số nghiệp vụ | Mã người ký, vai trò, thứ tự ký. |
| Tiền điều kiện | Đã xác định tài liệu và phiên bản cần ký. |
| Quy tắc xử lý | Kiểm tra người ký theo chính sách, ghi nhận vai trò và thứ tự; không cho model AI tự bổ sung người ký. |
| Hậu điều kiện | Tuyến ký xác định được người tham gia, trách nhiệm và thứ tự tương ứng. |
| Ngoại lệ | Người ký không hợp lệ hoặc thông tin tuyến ký không đáp ứng chính sách. |
| Xử lý ngoại lệ | Thông báo và yêu cầu người khởi tạo chỉnh sửa. |
| Acceptance Criteria | SIG-AC-01-04, SIG-AC-01-05, SIG-AC-01-08, SIG-AC-01-10 |
| Nguồn | Mục 4, SIG-MF-01, SIG-RQ-CORE-01 |

Theo DEC-03, ký tuần tự. Khi hai người cùng được gán lượt 1, yêu cầu người tạo sửa trước khi lưu. Hệ thống không tự sắp thứ tự.

### 8.6. SIG-FR-01-04 – Xác định vị trí hoặc phần cần xác nhận

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Xác định nội dung hoặc vị trí mà người tham gia tuyến ký cần xác nhận. |
| Tác nhân | Người khởi tạo |
| Input | Phiên bản tài liệu, thông tin tuyến ký và vị trí hoặc phần cần xác nhận. |
| Output | Thông tin vị trí hoặc phần cần xác nhận đã được ghi nhận. |
| Tham số nghiệp vụ | Mã phiên bản, tham chiếu lượt ký, thông tin vị trí hoặc nội dung xác nhận. |
| Tiền điều kiện | Đã lựa chọn tài liệu và thiết lập người tham gia tuyến ký. |
| Quy tắc xử lý | Gắn thông tin xác nhận với phiên bản tài liệu và lượt ký tương ứng. |
| Hậu điều kiện | Xác định được phần nội dung cần xác nhận trong hồ sơ. |
| Ngoại lệ | Thông tin vị trí hoặc phần cần xác nhận không hợp lệ. |
| Xử lý ngoại lệ | Yêu cầu chỉnh sửa thông tin trước khi hoàn thành việc chuẩn bị hồ sơ. |
| Acceptance Criteria | SIG-AC-01-05, SIG-AC-01-06, SIG-AC-01-11 |
| Nguồn | Mục 4, SIG-MF-01, SIG-RQ-CORE-01 |

Cấu trúc tọa độ, loại trường ký và định dạng lưu trữ thuộc giai đoạn thiết kế.

### 8.7. SIG-FR-01-05 – Thiết lập phương thức xác minh và hạn ký

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Xác định điều kiện xác minh và thời hạn thực hiện ký. |
| Tác nhân | Người khởi tạo |
| Input | Kênh theo từng người ký, email hoặc số điện thoại tương ứng, cấu hình hạn mặc định và giá trị tùy chỉnh nếu có. |
| Output | Thông tin xác minh và hạn ký được ghi nhận trong hồ sơ. |
| Tham số nghiệp vụ | Phương thức xác minh, hạn ký, tham chiếu hồ sơ hoặc lượt ký. |
| Tiền điều kiện | Đã xác định tài liệu và người tham gia tuyến ký. |
| Quy tắc xử lý | Kiểm tra kênh và liên hệ tương ứng từng người. Nếu bỏ trống tùy chỉnh, dùng mặc định hợp lệ. Nếu đã nhập, kiểm tra giá trị hợp lệ và hạn mời không vượt hạn hồ sơ; không tự dùng mặc định để che lỗi. Hạn hồ sơ tính từ phát hành hồ sơ, hạn lời mời từ phát hành lời mời; chưa tính khi lưu Draft. |
| Hậu điều kiện | Hồ sơ xác định được phương thức xác minh và hạn ký. |
| Ngoại lệ | Phương thức xác minh hoặc hạn ký không đáp ứng chính sách. |
| Xử lý ngoại lệ | Yêu cầu chỉnh sửa thông tin theo chính sách đã xác nhận. |
| Acceptance Criteria | SIG-AC-01-05, SIG-AC-01-12, SIG-AC-01-13, SIG-AC-01-14 |
| Nguồn | SIG-MF-01, SIG-RQ-CORE-01, Mục 11 |

Không thực hiện xác minh danh tính hoặc xử lý hồ sơ hết hạn trong chức năng này.

### 8.8. SIG-FR-01-06 – Kiểm tra và lưu hồ sơ nháp

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Kiểm tra tính đầy đủ và nhất quán của hồ sơ trước khi hoàn thành bước chuẩn bị. |
| Tác nhân | Người khởi tạo |
| Input | Thông tin tài liệu, phiên bản, checksum, mục đích ký, người khởi tạo, tuyến ký, vị trí xác nhận, phương thức xác minh, liên hệ tương ứng và cấu hình hạn. |
| Output | Hồ sơ ký ở trạng thái Draft. |
| Tham số nghiệp vụ | Mã hồ sơ, thông tin tài liệu, tuyến ký, checksum, trạng thái. |
| Tiền điều kiện | Đã thực hiện các bước chuẩn bị từ S01 đến S04. |
| Quy tắc xử lý | Kiểm tra mục 3.2, quyền, phiên bản và SHA-256 file đã chọn, trạng thái Draft. Yêu cầu lưu lặp không tạo thêm bản ghi hoặc lượt; cùng định danh yêu cầu khác nội dung báo xung đột. Khi bản nháp đã được sửa từ phiên khác, báo xung đột, giữ bản hợp lệ mới nhất và yêu cầu tải lại. Kiểm tra và ghi nhất quán theo DEC-09, không ghi đè dữ liệu. |
| Hậu điều kiện | Hồ sơ được lưu ở trạng thái Draft, ghi rõ nội dung, trách nhiệm ký; mọi lượt Chưa đến lượt, chưa mở lượt, phát hành lời mời, gửi OTP hoặc ghi nhận quyết định ký. |
| Ngoại lệ | Thiếu dữ liệu, người ký không hợp lệ hoặc phiên bản tài liệu thay đổi. |
| Xử lý ngoại lệ | Thông báo và yêu cầu chỉnh sửa; không xác nhận hoàn thành bước chuẩn bị khi dữ liệu chưa hợp lệ. |
| Acceptance Criteria | SIG-AC-01-02, SIG-AC-01-03, SIG-AC-01-04, SIG-AC-01-05, SIG-AC-01-06, SIG-AC-01-09, SIG-AC-01-10, SIG-AC-01-11, SIG-AC-01-12, SIG-AC-01-13, SIG-AC-01-14, SIG-AC-01-15, SIG-AC-01-16, SIG-AC-01-17 |
| Nguồn | SIG-FR-01, SIG-MF-01, SIG-AC-01, SIG-RQ-CORE-01 |

### 8.9. Ràng buộc triển khai

- Kiểm tra quyền tại máy chủ, kể cả URL/API, tải file, export và tác vụ nền; không chỉ giới hạn thao tác trên giao diện.
- Tuyến ký liên kết với phiên bản và SHA-256 riêng của file gốc.
- Không áp dụng yêu cầu ký, chữ ký hoặc chứng cứ cũ để xác nhận phiên bản mới. Không đổi file gốc hoặc tuyến sau phát hành; khi cần đổi nội dung áp dụng DEC-05/06.
- Model AI không có quyền tự bổ sung người ký.
- Không tự xác nhận giá trị pháp lý của chữ ký.
- Chính sách triển khai nghiệp vụ chính thức và các đề xuất Pending phải được xác nhận trước khi triển khai.
- Khi Sign hoặc phân hệ phụ thuộc bị tắt, chặn thao tác mới bị ảnh hưởng và giữ trạng thái có thể truy vết (BRR-35, DEC-11). Đây là ràng buộc xuyên suốt, không tự tạo thêm mã AC cho MF-01.

Các tham số trong mục 8 là tham số nghiệp vụ ở mức phân tích yêu cầu, không phải tên trường hoặc kiểu dữ liệu Odoo đã được thiết kế chính thức.

## 9. Acceptance Criteria

### 9.1. Tiêu chí chấp nhận tổng quát

**SIG-AC-01:** Tuyến ký luôn gắn với một phiên bản/checksum xác định.

Nguồn: REQUIREMENTS.md, SIG-MF-01.

### 9.2. Tiêu chí chấp nhận chi tiết

| Mã AC | Given – Điều kiện | When – Thao tác | Then – Kết quả mong đợi |
|---|---|---|---|
| SIG-AC-01-01 | Người khởi tạo có quyền và tài liệu có phiên bản ổn định. | Người khởi tạo lựa chọn tài liệu. | Hệ thống xác định đúng tài liệu, phiên bản và SHA-256 tương ứng. |
| SIG-AC-01-02 | Người khởi tạo không có quyền sử dụng tài liệu. | Người khởi tạo yêu cầu chuẩn bị hồ sơ đối với tài liệu đó. | Hệ thống từ chối thao tác tại máy chủ. |
| SIG-AC-01-03 | File đang thay đổi hoặc không còn khớp với phiên bản đã xác định. | Người khởi tạo lựa chọn hoặc kiểm tra hồ sơ. | Hệ thống yêu cầu lựa chọn phiên bản ổn định trước khi tiếp tục. |
| SIG-AC-01-04 | Tuyến ký có người ký không hợp lệ theo chính sách được xác nhận. | Người khởi tạo thiết lập hoặc kiểm tra tuyến ký. | Hệ thống thông báo và yêu cầu chỉnh sửa người ký. |
| SIG-AC-01-05 | Hồ sơ có đầy đủ thông tin hợp lệ theo chính sách nghiệp vụ. | Người khởi tạo kiểm tra và lưu hồ sơ. | Hồ sơ được lưu ở trạng thái Draft, ghi rõ nội dung và trách nhiệm ký. |
| SIG-AC-01-06 | Hồ sơ ở trạng thái `Draft` đã được lưu. | Kiểm tra hồ sơ, tài liệu/phiên bản, SHA-256, người ký, vai trò, thứ tự, vị trí, kênh/liên hệ và cấu hình hạn. | Truy được các thông tin; checksum gắn đúng phiên bản; mọi lượt `Chưa đến lượt`; hồ sơ vẫn `Draft`, chưa gửi lời mời, OTP hoặc ghi nhận quyết định ký. |
| SIG-AC-01-07 | File gốc thay đổi sau phát hành. | Kiểm tra yêu cầu đổi nội dung. | Không áp dụng yêu cầu ký, chữ ký hoặc chứng cứ cũ cho bản mới. Chặn ký khi hash sai; nếu cần đổi nội dung, thu hồi hồ sơ còn hiệu lực và tạo phiên bản mới, hồ sơ thay thế liên kết bản gốc theo DEC-05/06. |
| SIG-AC-01-08 | Hồ sơ có sử dụng kết quả hỗ trợ từ model AI. | Model đưa ra thông tin hoặc đề xuất liên quan đến người ký. | Model không tự động bổ sung người ký vào tuyến ký. |
| SIG-AC-01-09 | Người khởi tạo thiếu một hoặc nhiều trường bắt buộc theo đặc tả. | Người khởi tạo yêu cầu lưu hồ sơ tại S05. | Hệ thống chỉ rõ trường thiếu; không lưu cấu hình không hợp lệ, không chuyển hồ sơ sang `Chờ ký`, không phát hành lời mời và không ghi nhận quyết định ký. |
| SIG-AC-01-10 | Một người ký thiếu vai trò hoặc cấu hình thứ tự không hợp lệ/không đầy đủ. | Người khởi tạo lưu cấu hình tuyến ký. | Hệ thống từ chối lưu cấu hình; chỉ rõ người ký/vai trò/thứ tự cần sửa; hồ sơ không chuyển sang `Chờ ký` và không tạo lời mời. |
| SIG-AC-01-11 | Vị trí xác nhận nằm ngoài trang/vùng tài liệu hoặc không đáp ứng ràng buộc cấu hình. | Người khởi tạo kiểm tra và lưu vị trí xác nhận. | Hệ thống từ chối vị trí không hợp lệ, chỉ rõ vị trí cần chỉnh; không ghi nhận cấu hình đó là hợp lệ và không phát hành lời mời. |
| SIG-AC-01-12 | Kênh không hỗ trợ, thiếu email khi chọn Email hoặc thiếu số điện thoại khi chọn SMS. | Lưu cấu hình. | Chỉ rõ lỗi theo người ký, không đổi kênh và không gửi OTP. |
| SIG-AC-01-13 | Hạn nhập sai, hạn mời vượt hạn hồ sơ hoặc không có cấu hình hợp lệ. | Lưu Draft. | Báo lỗi, không thay giá trị sai bằng mặc định, giữ nguyên bản đã lưu. |
| SIG-AC-01-14 | Không nhập hạn riêng, có mặc định PoC hợp lệ. | Lưu và mở lại Draft. | Hiển thị cấu hình lời mời 7 ngày, hồ sơ 30 ngày. Chưa bắt đầu tính hạn. |
| SIG-AC-01-15 | Hồ sơ hợp lệ. | Gửi hai lần cùng yêu cầu lưu. | Chỉ có một bản nháp và một bộ lượt ký tương ứng; cùng định danh yêu cầu nhưng khác nội dung báo xung đột, không ghi đè. |
| SIG-AC-01-16 | A và B mở cùng phiên bản Draft, A lưu trước. | B gửi thay đổi từ bản đã cũ. | Báo xung đột, yêu cầu tải lại. Dữ liệu A vừa lưu được giữ nguyên. |
| SIG-AC-01-17 | Hồ sơ vừa lưu Draft. | Xem trạng thái và mô tả phương thức ký. | Hiển thị bản nháp, không ghi đã ký, đã chứng thực hoặc có chữ ký số. |

### 9.3. Phạm vi nghiệm thu

SIG-AC-01-01 đến SIG-AC-01-06 và SIG-AC-01-09 đến SIG-AC-01-13 là các tiêu chí phân rã phục vụ kiểm thử chức năng chuẩn bị hồ sơ và tuyến ký.

SIG-AC-01-07 và SIG-AC-01-08 được ghi nhận từ SIG-RQ-CORE-01 để bảo đảm truy vết xuyên suốt các giai đoạn triển khai, không đồng nghĩa PMP-33 phải thực hiện chức năng phát hành lời mời hoặc tích hợp AI.

AC-14 đến AC-17 là mã phân rã đề xuất theo PMP-22, cần nhóm duyệt trước khi tổng hợp PMP-51. AC-15/16 dựa trên kiểm soát gửi lặp và phiên bản ở REQUIREMENTS.md mục 4 và 8. AC-17 kiểm tra cách thể hiện BRR-34. Chưa có kết quả chạy thử.

### 9.4. Trạng thái kiểm thử

| Nội dung | Trạng thái |
|---|---|
| Phân tích tiêu chí chấp nhận | Draft |
| Chính sách G0 | Sign Core Go cho phân tích/thiết kế PoC; AI Conditional Go thiết kế/chuẩn bị dữ liệu, No-Go huấn luyện chưa đủ điều kiện; triển khai chính thức chờ xác nhận; G0 chưa Passed |
| Thiết kế test case | Chưa thực hiện |
| Kiểm thử trên Odoo | Chưa thực hiện |
| Kết quả nghiệm thu thực tế | Chưa có |

PMP-33 thuộc giai đoạn phân tích yêu cầu. Các kết quả mong đợi trên không phải kết quả kiểm thử thực tế.

## 10. Requirements Traceability Matrix

### 10.1. Ma trận truy vết tổng quát

| BR | UR | MF | FR | RQ | AC |
|---|---|---|---|---|---|
| SIG-BR-01 | SIG-UR-01 | SIG-MF-01 | SIG-FR-01 | SIG-RQ-CORE-01 | SIG-AC-01 |

### 10.2. Ma trận truy vết chi tiết

| Business Rule / Điều kiện | User Requirement | Main Flow/Step | Functional Requirement | Acceptance Criteria |
|---|---|---|---|---|
| SIG-G0-BRR-01 | SIG-UR-01 | SIG-MF-01/S01, S05 | SIG-FR-01-01, SIG-FR-01-06 | SIG-AC-01-01, SIG-AC-01-02 |
| SIG-G0-BRR-02 | SIG-UR-01 | SIG-MF-01/S01, S05 | SIG-FR-01-02, SIG-FR-01-06 | SIG-AC-01-03, SIG-AC-01-06 |
| SIG-G0-BRR-03 | SIG-UR-01 | SIG-MF-01/S01, S05 | SIG-FR-01-02, SIG-FR-01-06 | SIG-AC-01-03, SIG-AC-01-07 |
| SIG-G0-BRR-05 | SIG-UR-01 | SIG-MF-01/S02 | SIG-FR-01-03 | SIG-AC-01-04 |
| SIG-G0-BRR-04 | SIG-UR-01 | SIG-MF-01/S02 | SIG-FR-01-03 | SIG-AC-01-05, SIG-AC-01-10 |
| SIG-G0-BRR-04 | SIG-UR-01 | SIG-MF-01/S03 | SIG-FR-01-04 | SIG-AC-01-05, SIG-AC-01-06, SIG-AC-01-11 |
| SIG-G0-BRR-06 | SIG-UR-01 | SIG-MF-01/S04 | SIG-FR-01-05 | SIG-AC-01-05, SIG-AC-01-12, SIG-AC-01-13, SIG-AC-01-14 |
| SIG-MF-01/S05 và kiểm soát lưu lặp, phiên bản | SIG-UR-01 | SIG-MF-01/S05 | SIG-FR-01-06 | SIG-AC-01-05, SIG-AC-01-06, SIG-AC-01-09, SIG-AC-01-15, SIG-AC-01-16 |
| SIG-G0-BRR-30 | SIG-UR-01 | SIG-MF-01/S01, S05 và các đường truy cập | SIG-FR-01-01, SIG-FR-01-06 | SIG-AC-01-02 |
| SIG-G0-BRR-34 | SIG-UR-01 | SIG-MF-01/S05 | SIG-FR-01-06 (hiển thị kết quả lưu) | SIG-AC-01-17 |
| SIG-G0-BRR-40 | SIG-UR-01 | SIG-MF-01/S02 | SIG-FR-01-03 | SIG-AC-01-08 |
Toàn bộ các dòng trong ma trận thuộc phạm vi phân rã SIG-BR-01 và được đối chiếu với SIG-FR-01, SIG-MF-01, SIG-AC-01 và SIG-RQ-CORE-01.
**Lưu ý về SIG-G0-BRR-34:**

Đây là quy tắc giới hạn tuyên bố pháp lý của phân hệ Sign. Quy tắc được ghi nhận như một ràng buộc xuyên suốt phạm vi SIG-BR-01, không phải một chức năng độc lập của SIG-FR-01-06.

Việc chuẩn bị hồ sơ, lưu checksum hoặc ghi nhận lịch sử không đồng nghĩa hệ thống đã được xác nhận đáp ứng đầy đủ điều kiện pháp lý của chữ ký số.

BRR-34 ở trạng thái Specified. DEC-01 và DEC-10 đã được chọn cho PoC. Nghiệm thu đặc tả không xác lập hiệu lực pháp lý.


### 10.3. Truy vết Alternative Flow và ngoại lệ

| Mã luồng | Main Flow | Functional Requirement | Acceptance Criteria |
|---|---|---|---|
| SIG-AF-01-01 | SIG-MF-01/S02 | SIG-FR-01-03 | SIG-AC-01-04 |
| SIG-AF-01-02 | SIG-MF-01/S01, S05 | SIG-FR-01-01, SIG-FR-01-02, SIG-FR-01-06 | SIG-AC-01-03 |
| SIG-EX-01-01 | SIG-MF-01/S01 | SIG-FR-01-01 | SIG-AC-01-02 |
| SIG-EX-01-02 | SIG-MF-01/S05 | SIG-FR-01-06 | SIG-AC-01-09 |
| SIG-EX-01-03 | SIG-MF-01/S02, S05 | SIG-FR-01-03 | SIG-AC-01-10 |
| SIG-EX-01-04 | SIG-MF-01/S03, S05 | SIG-FR-01-04 | SIG-AC-01-11 |
| SIG-EX-01-05 | SIG-MF-01/S04, S05 | SIG-FR-01-05 | SIG-AC-01-12 |
| SIG-EX-01-06 | SIG-MF-01/S04, S05 | SIG-FR-01-05 | SIG-AC-01-13 |

### 10.4. Thống kê yêu cầu

| Thành phần | Số lượng |
|---|---:|
| Business Requirement | 1 |
| Business Rules được truy vết trong PMP-33 | 9 mã |
| User Requirement | 1 |
| Main Flow | 1 |
| Bước trong Main Flow | 5 |
| Alternative Flow | 2 |
| Ngoại lệ bổ sung | 6 |
| Functional Requirement tổng quát | 1 |
| Functional Requirements phân rã | 6 |
| Acceptance Criteria tổng quát | 1 |
| Acceptance Criteria phân rã | 17, gồm 4 mã đề xuất |
| Nhóm chính sách tại mục 4.4 | 6 nhóm đối chiếu |

Số lượng 9 mã là số Business Rules được sử dụng
trong phạm vi truy vết của PMP-33, không phải tổng số
Business Rules của toàn phân hệ Sign.

PMP-56 bản đã merge là nguồn chính sách hiện hành.
Các quy tắc được lựa chọn trong PMP-33 đối chiếu
với Business Rules Register và các DEC tương ứng
của PMP-56.

### 10.5. Đánh giá khả năng truy vết

Ma trận được xây dựng nhằm bảo đảm mỗi Business Rule có liên kết với User Requirement, bước nghiệp vụ, Functional Requirement và Acceptance Criteria tương ứng.

Các yêu cầu phụ thuộc chính sách G0 cần được cập nhật sau khi chính sách được xác nhận. Các mã phân rã cần được đồng bộ với Software Requirements Specification chung của dự án.

Khả năng truy vết ở giai đoạn này mới được thể hiện trong tài liệu phân tích, chưa xác nhận truy vết đến thiết kế, mã nguồn hoặc kết quả kiểm thử.

## 11. Tài liệu tham chiếu

| STT | Tài liệu | Nội dung tham chiếu |
|---|---|---|
| 1 | REQUIREMENTS.md – Phân hệ Sign, ngày 16/12/2026 | Nguồn chính cho yêu cầu nghiệp vụ và chức năng. |
| 2 | REQUIREMENTS.md – Mục 3 | Tác nhân và phân quyền. |
| 3 | REQUIREMENTS.md – Mục 4 | Dữ liệu và vòng đời nghiệp vụ. |
| 4 | REQUIREMENTS.md – Mục 5 | SIG-FR-01 và các quy tắc nghiệp vụ. |
| 5 | REQUIREMENTS.md – Mục 6 | SIG-MF-01, Main Flow, Alternative Flow và SIG-AC-01. |
| 6 | REQUIREMENTS.md – Mục 11 | Căn cứ phần mềm và các chính sách cần xác nhận G0. |
| 7 | REQUIREMENTS.md – Mục 12 | SIG-RQ-CORE-01 và ràng buộc triển khai. |
| 8 | Jira PMP-17 – SIG-BR-01 | Mục tiêu nghiệp vụ quản lý quy trình hồ sơ ký. |
| 9 | Jira PMP-22 – SIG-UR-01 | Nhu cầu người dùng về tài liệu, người ký, vai trò và thứ tự ký. |
| 10 | PMP-33 | Phạm vi nhiệm vụ phân tích và đặc tả yêu cầu. |
| 11 | PMP-56 đã merge PR #20, `9297bb8` | Business Rules Register và chính sách baseline PoC. |
| 12 | Odoo 18 – Sign Documentation | Nguồn tham khảo hành vi nghiệp vụ được dẫn trong REQUIREMENTS.md. |

### Liên kết tham chiếu

- Jira PMP-17: https://dinhthanh413.atlassian.net/browse/PMP-17
- Jira PMP-22: https://dinhthanh413.atlassian.net/browse/PMP-22
- Jira PMP-33: https://dinhthanh413.atlassian.net/browse/PMP-33
- Jira PMP-56: https://dinhthanh413.atlassian.net/browse/PMP-56
- GitHub: https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026
- Odoo Sign Documentation: https://www.odoo.com/documentation/18.0/applications/productivity/sign.html
- [PMP-17 v0.4, commit f500fb4](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/f500fb477d082436eee5b1b82947cd0312c478c3/docs/SRS/PMP-17-SIG-BR-01.md) · [PR #40](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/40) chưa merge; [PMP-22 – PR #45](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/45) đang review; [PMP-56 bản đã merge](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md).


Tài liệu Odoo 18 được sử dụng làm nguồn tham khảo hành vi theo REQUIREMENTS.md, không phải bằng chứng xác nhận chức năng Sign có sẵn hoặc đã chạy thành công trên Odoo 19 Community.

## 12. Change Log

| Phiên bản | Ngày | Người thực hiện | Nội dung thay đổi | Trạng thái |
|---|---|---|---|---|
| v0.1 | 18/12/2026 | Trần Đình Thành | Khởi tạo tài liệu và xây dựng bản nháp phân tích yêu cầu chuẩn bị hồ sơ và tuyến ký. | Draft |
| v0.2 | 21/12/2026 | Trần Đình Thành | Sửa lỗi Markdown; đồng bộ Business Rules/Decision với PMP-56; tách trạng thái Specified và Pending G0; bổ sung AC ngoại lệ; làm rõ vòng đời Draft; bổ sung kiểm soát truy cập và giới hạn tuyên bố pháp lý; cập nhật truy vết PMP-17/PMP-22. | Draft |
| v0.3 | 24/12/2026 | Trần Đình Thành | Hoàn thiện ánh xạ BRR-40 vào RTM; làm rõ ràng buộc BRR-34; rà soát thống kê và đồng bộ truy vết với PMP-56 v0.3. | Draft |
| v0.4 | 28/12/2026 | Trần Đình Thành (phụ trách) | Đối chiếu PMP-17, PMP-22 và PMP-56 v0.6. Đồng bộ DEC, dữ liệu liên hệ, thời điểm tính hạn, FR và RTM. Đề xuất AC-14 đến AC-17. | Draft – chờ review |
| v0.5 | 01/01/2027 | Bản đề xuất để Thành rà soát | Đồng bộ PMP-56 đã merge, dẫn chiếu PMP-17 v0.4, SHA-256, quyền, thời hạn và ràng buộc sau phát hành; đồng bộ BRR/DEC, FR, AC/RTM; giữ mã hiện có và AC-14–17 đề xuất. | Revised for Review |
| v0.5 | 02/01/2027 | Bản đề xuất để Thành rà soát | Xác nhận và làm rõ mapping BRR-02/DEC-05 cho phiên bản/checksum, DEC-03 và DEC-11 là căn cứ bổ sung; giữ AC-14–17 đề xuất. | Revised for Review |

### 12.1. Nội dung cần xác nhận trước khi phát hành

- Đối chiếu SIG-BR-01 với PMP-17.
- Đối chiếu SIG-UR-01 với PMP-22.
- Đồng bộ Business Rules Register với PMP-56.
- Xác nhận quy ước mã yêu cầu phân rã của nhóm.
- Kiểm tra tính nhất quán giữa Main Flow Diagram, Functional Requirements và Acceptance Criteria.
- Tiếp nhận nhận xét của Reviewer và cập nhật Change Log theo thay đổi thực tế.


