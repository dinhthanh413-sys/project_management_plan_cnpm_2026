# PMP-33 – Phân tích yêu cầu chuẩn bị hồ sơ và tuyến ký

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Mã nhiệm vụ | PMP-33 |
| Sprint | Sprint 2 |
| Người thực hiện | Trần Đình Thành |
| Reviewer | Nguyễn Quốc Tuấn |
| Phiên bản | v0.1 |
| Trạng thái | Draft |
| Baseline kỹ thuật | Odoo 19.0 Community |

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

Các ràng buộc liên quan đến tính toàn vẹn của tài liệu sau khi phát hành vẫn được ghi nhận để bảo đảm tính nhất quán giữa các yêu cầu, nhưng không thực hiện nghiệp vụ phát hành trong phạm vi PMP-33.

## 3. Tác nhân, vai trò, Input và Output

### 3.1. Tác nhân và vai trò

| Tác nhân | Phân loại | Vai trò và trách nhiệm |
|---|---|---|
| Người khởi tạo | Chính | Chuẩn bị hồ sơ và thiết lập tuyến ký theo quyền. |
| Người ký/Người duyệt | Liên quan | Kiểm tra và quyết định trên đúng phiên bản tài liệu. |
| Quản lý hồ sơ | Liên quan | Theo dõi, thu hồi và lưu chứng cứ theo chính sách. |

### 3.2. Dữ liệu đầu vào (Input)

| STT | Dữ liệu | Mô tả | Ràng buộc |
|---|---|---|---|
| 1 | Tài liệu gốc | Tài liệu cần ký | Không thay đổi file gốc đang ký. |
| 2 | Phiên bản tài liệu | Bản tài liệu được lựa chọn | Phải xác định đúng phiên bản. |
| 3 | Checksum | Giá trị kiểm tra tính toàn vẹn do hệ thống xác định từ tài liệu | Gắn với phiên bản tài liệu. |
| 4 | Mục đích ký | Lý do chuẩn bị hồ sơ | Chi tiết chưa được quy định. |
| 5 | Người khởi tạo | Người chuẩn bị hồ sơ | Có quyền sử dụng đúng phiên bản tài liệu. |
| 6 | Người ký | Người được chỉ định ký | Người ký không hợp lệ phải sửa. |
| 7 | Vai trò | Trách nhiệm của người ký | Phải được xác định trong tuyến ký. |
| 8 | Thứ tự ký | Trình tự thực hiện ký | Chính sách chi tiết chờ xác nhận G0. |
| 9 | Vị trí ký | Vị trí hoặc phần cần xác nhận | Phải xác định trong quá trình chuẩn bị. |
| 10 | Phương thức xác minh | Cách xác minh người ký | Chờ xác nhận G0. |
| 11 | Hạn ký | Thời hạn thực hiện ký | Chờ xác nhận G0. |

Checksum là dữ liệu được tạo trong quá trình xử lý tài liệu, không phải giá trị do người khởi tạo tự nhập.

### 3.3. Dữ liệu đầu ra (Output)

| STT | Dữ liệu | Mô tả |
|---|---|---|
| 1 | Hồ sơ ký Draft | Hồ sơ đã được kiểm tra và lưu nháp. |
| 2 | Tuyến ký | Thông tin người ký, vai trò, thứ tự và vị trí ký đã thiết lập. |
| 3 | Phiên bản và checksum | Thông tin liên kết tuyến ký với bản tài liệu xác định. |

### 3.4. Điều kiện trước (Preconditions)

- Kích hoạt: Có tài liệu cần ký.
- Tiền điều kiện: Có quyền dùng đúng phiên bản tài liệu.

### 3.5. Điều kiện sau (Postconditions)

- Hồ sơ ghi rõ nội dung và trách nhiệm ký.
- Hồ sơ được kiểm tra và lưu ở trạng thái Draft.
- Tuyến ký gắn với phiên bản và checksum xác định.
- Chưa phát hành lời mời và chưa phát sinh quyết định ký.

**Nguồn tham chiếu:** REQUIREMENTS.md – Phân hệ Sign, bản chuyển thể ngày 16/12/2026, mục 3, mục 4, SIG-MF-01, SIG-AC-01 và SIG-RQ-CORE-01.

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

**Truy vết:** SIG-BR-01 → SIG-UR-01 → SIG-MF-01 → SIG-FR-01 → SIG-AC-01.

Nội dung SIG-BR-01 được diễn giải từ yêu cầu nguồn và cần đối chiếu với Business Requirement tại PMP-17 trước khi xác nhận.

### 4.2. Business Rules Register

Quy ước trạng thái:

- Specified: Quy tắc đã được nêu trong tài liệu nguồn.
- Pending G0: Nội dung hoặc chính sách chi tiết chưa được xác nhận.
- Confirmed: Quy tắc đã được người có thẩm quyền xác nhận.

| Mã BRR | Tên quy tắc | Nội dung quy tắc | Nguồn tham chiếu | Trạng thái xác nhận |
|---|---|---|---|---|
| SIG-BRR-01-01 | Quyền chuẩn bị hồ sơ | Người khởi tạo phải có quyền sử dụng đúng phiên bản tài liệu. Việc kiểm tra quyền phải được thực hiện tại máy chủ. | Mục 3, SIG-MF-01 | Specified |
| SIG-BRR-01-02 | Phiên bản và checksum | Tuyến ký phải gắn với một phiên bản tài liệu và checksum xác định. | SIG-MF-01, SIG-AC-01 | Specified |
| SIG-BRR-01-03 | Tính toàn vẹn tài liệu | Không thay đổi file gốc của hồ sơ đang ký. Khi thay đổi nội dung phải tạo hồ sơ hoặc phiên bản mới. Yêu cầu ký cũ không áp dụng cho phiên bản mới. | Mục 5, SIG-RQ-CORE-01 | Specified |
| SIG-BRR-01-04 | Người ký hợp lệ | Người ký không hợp lệ phải được yêu cầu chỉnh sửa trước khi hoàn tất việc chuẩn bị hồ sơ. Tiêu chí hợp lệ cụ thể cần xác nhận. | SIG-MF-01 | Pending G0 |
| SIG-BRR-01-05 | Vai trò và thứ tự ký | Tuyến ký phải xác định người ký, vai trò và thứ tự ký. Chính sách tuần tự hoặc song song cần xác nhận. | Mục 4, SIG-MF-01 | Pending G0 |
| SIG-BRR-01-06 | Vị trí xác nhận | Hồ sơ phải xác định vị trí hoặc phần tài liệu cần xác nhận. | SIG-MF-01, SIG-RQ-CORE-01 | Specified |
| SIG-BRR-01-07 | Phương thức xác minh | Phương thức và mức xác minh phải được lựa chọn theo chính sách nghiệp vụ được xác nhận. | SIG-MF-01, Mục 11 | Pending G0 |
| SIG-BRR-01-08 | Hạn ký | Hồ sơ phải xác định hạn ký. Giá trị và chính sách thời hạn cụ thể cần được xác nhận. | SIG-MF-01, SIG-RQ-CORE-01 | Pending G0 |
| SIG-BRR-01-09 | Kiểm tra và lưu nháp | Hồ sơ phải được kiểm tra trước khi hoàn thành bước chuẩn bị và lưu ở trạng thái Draft. | SIG-MF-01 | Specified |
| SIG-BRR-01-10 | Kiểm soát AI | Model AI không được tự động bổ sung người ký vào tuyến ký. | SIG-RQ-CORE-01 | Specified |

Các mã SIG-BRR-01-01 đến SIG-BRR-01-10 là mã phân rã đề xuất, cần đồng bộ với Business Rules Register chung của dự án.

### 4.3. Chính sách nghiệp vụ cần xác nhận tại G0

| Mã | Chính sách | Nội dung cần xác nhận | Trạng thái |
|---|---|---|---|
| G0-SIG-01 | Người ký hợp lệ | Điều kiện lựa chọn người ký, người duyệt và phạm vi quyền. | Pending |
| G0-SIG-02 | Thứ tự ký | Cho phép ký tuần tự, song song hoặc kết hợp. | Pending |
| G0-SIG-03 | Phương thức xác minh | Các phương thức được phép sử dụng và mức xác minh tương ứng. | Pending |
| G0-SIG-04 | Hạn ký | Quy định thời hạn, giá trị mặc định và điều kiện hết hạn. | Pending |
| G0-SIG-05 | Thay đổi tài liệu | Quy trình tạo phiên bản mới và phát hành lại khi thay đổi nội dung. | Pending |
| G0-SIG-06 | Loại ký và pháp lý | Phạm vi ký nội bộ, ký điện tử, chữ ký số và yêu cầu nhà cung cấp. | Pending |

Các chính sách trên cần được đối chiếu và thống nhất với PMP-56. Không tự đặt giá trị mặc định hoặc xem các chính sách đề xuất là đã được phê duyệt.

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

User Story và nội dung SIG-UR-01 là bản diễn giải đề xuất, cần đối chiếu với PMP-22.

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
| S01 | Chọn tài liệu và chụp checksum. | Lựa chọn tài liệu và phiên bản cần ký. | Kiểm tra quyền, xác định phiên bản và checksum. |
| S02 | Xác định người ký, vai trò và thứ tự. | Lựa chọn người ký và thiết lập vai trò, thứ tự. | Kiểm tra tính hợp lệ của thông tin tuyến ký. |
| S03 | Đánh dấu vị trí hoặc phần cần xác nhận. | Xác định vị trí hoặc nội dung cần xác nhận. | Ghi nhận vị trí hoặc phần cần xác nhận trên phiên bản đã chọn. |
| S04 | Chọn phương thức xác minh và hạn ký. | Lựa chọn phương thức xác minh và hạn ký. | Ghi nhận và kiểm tra theo chính sách được xác nhận. |
| S05 | Kiểm tra rồi lưu hồ sơ nháp. | Kiểm tra thông tin và yêu cầu lưu. | Kiểm tra dữ liệu và lưu hồ sơ ở trạng thái Draft nếu hợp lệ. |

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
| Business Rule | SIG-BRR-01-04 |

#### SIG-AF-01-02 – File đang thay đổi

| Thuộc tính | Nội dung |
|---|---|
| Bước phát sinh | S01 hoặc khi kiểm tra lại tại S05 |
| Điều kiện | File đang thay đổi hoặc không còn khớp với phiên bản/checksum đã xác định. |
| Xử lý hệ thống | Yêu cầu lựa chọn phiên bản ổn định trước khi tiếp tục. |
| Xử lý người dùng | Lựa chọn lại phiên bản tài liệu ổn định. |
| Điểm quay lại | S01 |
| Kết quả | Tuyến ký được liên kết với phiên bản và checksum xác định. |
| Business Rule | SIG-BRR-01-02, SIG-BRR-01-03 |

### 6.4. Ngoại lệ bổ sung

| Mã | Điều kiện | Xử lý đề xuất | Nguồn |
|---|---|---|---|
| SIG-EX-01-01 | Người khởi tạo không có quyền sử dụng tài liệu. | Từ chối thao tác chuẩn bị hồ sơ đối với tài liệu đó. | Mục 3, tiền điều kiện SIG-MF-01 |
| SIG-EX-01-02 | Dữ liệu cần thiết chưa đầy đủ hoặc không hợp lệ. | Thông báo nội dung cần chỉnh sửa, không xác nhận hoàn thành bước chuẩn bị. | Bước S05, SIG-FR-01 |

Các mã AF và EX là mã phân rã đề xuất. Hai nhánh người ký không hợp lệ và file đang thay đổi được lấy trực tiếp từ SIG-MF-01.

## 7. Main Flow Diagram

Sơ đồ thể hiện năm bước chính của SIG-MF-01 và các nhánh xử lý khi không có quyền sử dụng tài liệu, người ký không hợp lệ hoặc file đang thay đổi.

![Main Flow Diagram - SIG-MF-01](diagrams/PMP-33-SIG-MF-01.svg)

**Hình 1. Main Flow Diagram – SIG-MF-01: Chuẩn bị hồ sơ và tuyến ký.**
```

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
| SIG-FR-01-01 | Lựa chọn tài liệu và phiên bản | S01 | SIG-BRR-01-01, 01-02 |
| SIG-FR-01-02 | Xác định checksum tài liệu | S01 | SIG-BRR-01-02, 01-03 |
| SIG-FR-01-03 | Thiết lập người ký, vai trò và thứ tự | S02 | SIG-BRR-01-04, 01-05, 01-10 |
| SIG-FR-01-04 | Xác định vị trí hoặc phần cần xác nhận | S03 | SIG-BRR-01-06 |
| SIG-FR-01-05 | Thiết lập phương thức xác minh và hạn ký | S04 | SIG-BRR-01-07, 01-08 |
| SIG-FR-01-06 | Kiểm tra và lưu hồ sơ nháp | S05 | SIG-BRR-01-01 đến SIG-BRR-01-10 |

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
| Quy tắc xử lý | Xác định checksum từ nội dung file và liên kết checksum với đúng phiên bản. |
| Hậu điều kiện | Hồ sơ có thông tin phục vụ kiểm tra tính toàn vẹn của tài liệu. |
| Ngoại lệ | File thay đổi hoặc checksum không còn khớp với nội dung. |
| Xử lý ngoại lệ | Yêu cầu lựa chọn phiên bản ổn định và xác định lại checksum. |
| Acceptance Criteria | SIG-AC-01-03, SIG-AC-01-06, SIG-AC-01-07 |
| Nguồn | SIG-MF-01, SIG-AC-01, SIG-RQ-CORE-01 |

Thuật toán checksum và phương thức lưu trữ được xác định trong giai đoạn thiết kế kỹ thuật, không tự đặt thành yêu cầu nghiệp vụ đã được phê duyệt.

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
| Acceptance Criteria | SIG-AC-01-04, SIG-AC-01-05, SIG-AC-01-08 |
| Nguồn | Mục 4, SIG-MF-01, SIG-RQ-CORE-01 |

Chính sách người ký hợp lệ và ký tuần tự/song song đang ở trạng thái Pending G0.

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
| Acceptance Criteria | SIG-AC-01-05, SIG-AC-01-06 |
| Nguồn | Mục 4, SIG-MF-01, SIG-RQ-CORE-01 |

Cấu trúc tọa độ, loại trường ký và định dạng lưu trữ thuộc giai đoạn thiết kế.

### 8.7. SIG-FR-01-05 – Thiết lập phương thức xác minh và hạn ký

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Xác định điều kiện xác minh và thời hạn thực hiện ký. |
| Tác nhân | Người khởi tạo |
| Input | Phương thức xác minh, hạn ký và thông tin tuyến ký. |
| Output | Thông tin xác minh và hạn ký được ghi nhận trong hồ sơ. |
| Tham số nghiệp vụ | Phương thức xác minh, hạn ký, tham chiếu hồ sơ hoặc lượt ký. |
| Tiền điều kiện | Đã xác định tài liệu và người tham gia tuyến ký. |
| Quy tắc xử lý | Kiểm tra phương thức xác minh và hạn ký theo chính sách được xác nhận tại G0. |
| Hậu điều kiện | Hồ sơ xác định được phương thức xác minh và hạn ký. |
| Ngoại lệ | Phương thức xác minh hoặc hạn ký không đáp ứng chính sách. |
| Xử lý ngoại lệ | Yêu cầu chỉnh sửa thông tin theo chính sách đã xác nhận. |
| Acceptance Criteria | SIG-AC-01-05 |
| Nguồn | SIG-MF-01, SIG-RQ-CORE-01, Mục 11 |

Không thực hiện xác minh danh tính hoặc xử lý hồ sơ hết hạn trong chức năng này.

### 8.8. SIG-FR-01-06 – Kiểm tra và lưu hồ sơ nháp

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Kiểm tra tính đầy đủ và nhất quán của hồ sơ trước khi hoàn thành bước chuẩn bị. |
| Tác nhân | Người khởi tạo |
| Input | Thông tin tài liệu, phiên bản, checksum, mục đích ký, người khởi tạo, tuyến ký, vị trí xác nhận, phương thức xác minh và hạn ký. |
| Output | Hồ sơ ký ở trạng thái Draft. |
| Tham số nghiệp vụ | Mã hồ sơ, thông tin tài liệu, tuyến ký, checksum, trạng thái. |
| Tiền điều kiện | Đã thực hiện các bước chuẩn bị từ S01 đến S04. |
| Quy tắc xử lý | Kiểm tra quyền, tính đầy đủ của dữ liệu, tính hợp lệ của tuyến ký và sự nhất quán giữa phiên bản với checksum. |
| Hậu điều kiện | Hồ sơ được lưu ở trạng thái Draft và ghi rõ nội dung, trách nhiệm ký. |
| Ngoại lệ | Thiếu dữ liệu, người ký không hợp lệ hoặc phiên bản tài liệu thay đổi. |
| Xử lý ngoại lệ | Thông báo và yêu cầu chỉnh sửa; không xác nhận hoàn thành bước chuẩn bị khi dữ liệu chưa hợp lệ. |
| Acceptance Criteria | SIG-AC-01-02, SIG-AC-01-03, SIG-AC-01-04, SIG-AC-01-05, SIG-AC-01-06 |
| Nguồn | SIG-FR-01, SIG-MF-01, SIG-AC-01, SIG-RQ-CORE-01 |

### 8.9. Ràng buộc triển khai

- Kiểm tra quyền tại máy chủ, không chỉ giới hạn thao tác trên giao diện.
- Tuyến ký phải liên kết với phiên bản và checksum xác định.
- Không áp dụng yêu cầu ký của phiên bản cũ cho phiên bản tài liệu mới.
- Model AI không có quyền tự bổ sung người ký.
- Không tự xác nhận giá trị pháp lý của chữ ký.
- Không tự triển khai chính sách nghiệp vụ chưa được xác nhận tại G0.

Các tham số trong mục 8 là tham số nghiệp vụ ở mức phân tích yêu cầu, không phải tên trường hoặc kiểu dữ liệu Odoo đã được thiết kế chính thức.

## 9. Acceptance Criteria

### 9.1. Tiêu chí chấp nhận tổng quát

**SIG-AC-01:** Tuyến ký luôn gắn với một phiên bản/checksum xác định.

Nguồn: REQUIREMENTS.md, SIG-MF-01.

### 9.2. Tiêu chí chấp nhận chi tiết

| Mã AC | Given – Điều kiện | When – Thao tác | Then – Kết quả mong đợi |
|---|---|---|---|
| SIG-AC-01-01 | Người khởi tạo có quyền và tài liệu có phiên bản ổn định. | Người khởi tạo lựa chọn tài liệu. | Hệ thống xác định được tài liệu, phiên bản và checksum tương ứng. |
| SIG-AC-01-02 | Người khởi tạo không có quyền sử dụng tài liệu. | Người khởi tạo yêu cầu chuẩn bị hồ sơ đối với tài liệu đó. | Hệ thống từ chối thao tác tại máy chủ. |
| SIG-AC-01-03 | File đang thay đổi hoặc không còn khớp với phiên bản đã xác định. | Người khởi tạo lựa chọn hoặc kiểm tra hồ sơ. | Hệ thống yêu cầu lựa chọn phiên bản ổn định trước khi tiếp tục. |
| SIG-AC-01-04 | Tuyến ký có người ký không hợp lệ theo chính sách được xác nhận. | Người khởi tạo thiết lập hoặc kiểm tra tuyến ký. | Hệ thống thông báo và yêu cầu chỉnh sửa người ký. |
| SIG-AC-01-05 | Hồ sơ có đầy đủ thông tin hợp lệ theo chính sách nghiệp vụ. | Người khởi tạo kiểm tra và lưu hồ sơ. | Hồ sơ được lưu ở trạng thái Draft, ghi rõ nội dung và trách nhiệm ký. |
| SIG-AC-01-06 | Hồ sơ Draft đã được chuẩn bị. | Kiểm tra thông tin hồ sơ và tuyến ký. | Truy vết được phiên bản tài liệu và checksum xác định; thông tin xác nhận gắn với phiên bản tương ứng. |
| SIG-AC-01-07 | Tài liệu đã được phát hành lời mời ký trên một phiên bản xác định. | Nội dung tài liệu được thay đổi và hình thành phiên bản mới. | Yêu cầu ký cũ không còn áp dụng cho phiên bản mới. |
| SIG-AC-01-08 | Hồ sơ có sử dụng kết quả hỗ trợ từ model AI. | Model đưa ra thông tin hoặc đề xuất liên quan đến người ký. | Model không tự động bổ sung người ký vào tuyến ký. |

### 9.3. Phạm vi nghiệm thu

SIG-AC-01-01 đến SIG-AC-01-06 là các tiêu chí phân rã phục vụ kiểm thử chức năng chuẩn bị hồ sơ và tuyến ký.

SIG-AC-01-07 và SIG-AC-01-08 được ghi nhận từ SIG-RQ-CORE-01 để bảo đảm truy vết xuyên suốt các giai đoạn triển khai, không đồng nghĩa PMP-33 phải thực hiện chức năng phát hành lời mời hoặc tích hợp AI.

Các tiêu chí phụ thuộc chính sách G0 chỉ có thể được hoàn thiện thành test case cụ thể sau khi chính sách tương ứng được xác nhận.

### 9.4. Trạng thái kiểm thử

| Nội dung | Trạng thái |
|---|---|
| Phân tích tiêu chí chấp nhận | Draft |
| Xác nhận chính sách G0 | Pending |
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

| Business Rule | User Requirement | Main Flow/Step | Functional Requirement | Acceptance Criteria |
|---|---|---|---|---|
| SIG-BRR-01-01 | SIG-UR-01 | SIG-MF-01/S01, S05 | SIG-FR-01-01, SIG-FR-01-06 | SIG-AC-01-01, SIG-AC-01-02 |
| SIG-BRR-01-02 | SIG-UR-01 | SIG-MF-01/S01, S05 | SIG-FR-01-01, SIG-FR-01-02, SIG-FR-01-06 | SIG-AC-01-03, SIG-AC-01-06 |
| SIG-BRR-01-03 | SIG-UR-01 | SIG-MF-01/S01, S05 | SIG-FR-01-02, SIG-FR-01-06 | SIG-AC-01-03, SIG-AC-01-07 |
| SIG-BRR-01-04 | SIG-UR-01 | SIG-MF-01/S02 | SIG-FR-01-03 | SIG-AC-01-04 |
| SIG-BRR-01-05 | SIG-UR-01 | SIG-MF-01/S02 | SIG-FR-01-03 | SIG-AC-01-05 |
| SIG-BRR-01-06 | SIG-UR-01 | SIG-MF-01/S03 | SIG-FR-01-04 | SIG-AC-01-05, SIG-AC-01-06 |
| SIG-BRR-01-07 | SIG-UR-01 | SIG-MF-01/S04 | SIG-FR-01-05 | SIG-AC-01-05 |
| SIG-BRR-01-08 | SIG-UR-01 | SIG-MF-01/S04 | SIG-FR-01-05 | SIG-AC-01-05 |
| SIG-BRR-01-09 | SIG-UR-01 | SIG-MF-01/S05 | SIG-FR-01-06 | SIG-AC-01-05, SIG-AC-01-06 |
| SIG-BRR-01-10 | SIG-UR-01 | SIG-MF-01/S02 | SIG-FR-01-03 | SIG-AC-01-08 |

Toàn bộ các dòng trong ma trận thuộc phạm vi phân rã SIG-BR-01 và được đối chiếu với SIG-FR-01, SIG-MF-01, SIG-AC-01 và SIG-RQ-CORE-01.

### 10.3. Truy vết Alternative Flow và ngoại lệ

| Mã luồng | Main Flow | Functional Requirement | Acceptance Criteria |
|---|---|---|---|
| SIG-AF-01-01 | SIG-MF-01/S02 | SIG-FR-01-03 | SIG-AC-01-04 |
| SIG-AF-01-02 | SIG-MF-01/S01, S05 | SIG-FR-01-01, SIG-FR-01-02, SIG-FR-01-06 | SIG-AC-01-03 |
| SIG-EX-01-01 | SIG-MF-01/S01 | SIG-FR-01-01 | SIG-AC-01-02 |
| SIG-EX-01-02 | SIG-MF-01/S05 | SIG-FR-01-06 | SIG-AC-01-05 |

### 10.4. Thống kê yêu cầu

| Thành phần | Số lượng |
|---|---:|
| Business Requirement | 1 |
| Business Rules phân rã | 10 |
| User Requirement | 1 |
| Main Flow | 1 |
| Bước trong Main Flow | 5 |
| Alternative Flow | 2 |
| Ngoại lệ bổ sung | 2 |
| Functional Requirement tổng quát | 1 |
| Functional Requirements phân rã | 6 |
| Acceptance Criteria tổng quát | 1 |
| Acceptance Criteria phân rã | 8 |
| Chính sách cần xác nhận G0 | 6 |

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
| 8 | PMP-17 | Business Requirement SIG-BR-01, cần đối chiếu. |
| 9 | PMP-22 | User Requirement SIG-UR-01, cần đối chiếu. |
| 10 | PMP-33 | Phạm vi nhiệm vụ phân tích và đặc tả yêu cầu. |
| 11 | PMP-56 | Business Rules Register và chính sách G0, cần đồng bộ. |
| 12 | Odoo 18 – Sign Documentation | Nguồn tham khảo hành vi nghiệp vụ được dẫn trong REQUIREMENTS.md. |

### Liên kết tham chiếu

- Jira PMP-17: https://dinhthanh413.atlassian.net/browse/PMP-17
- Jira PMP-22: https://dinhthanh413.atlassian.net/browse/PMP-22
- Jira PMP-33: https://dinhthanh413.atlassian.net/browse/PMP-33
- Jira PMP-56: https://dinhthanh413.atlassian.net/browse/PMP-56
- GitHub: https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026
- Odoo Sign Documentation: https://www.odoo.com/documentation/18.0/applications/productivity/sign.html

Tài liệu Odoo 18 được sử dụng làm nguồn tham khảo hành vi theo REQUIREMENTS.md, không phải bằng chứng xác nhận chức năng Sign có sẵn hoặc đã chạy thành công trên Odoo 19 Community.

## 12. Change Log

| Phiên bản | Ngày | Người thực hiện | Nội dung thay đổi | Trạng thái |
|---|---|---|---|---|
| v0.1 | 18/12/2026 | Trần Đình Thành | Khởi tạo tài liệu và xây dựng bản nháp phân tích yêu cầu chuẩn bị hồ sơ và tuyến ký với sự hỗ trợ của AI. | Draft |

### 12.1. Nội dung cần xác nhận trước khi phát hành

- Đối chiếu SIG-BR-01 với PMP-17.
- Đối chiếu SIG-UR-01 với PMP-22.
- Đồng bộ Business Rules Register với PMP-56.
- Xác nhận quy ước mã yêu cầu phân rã của nhóm.
- Kiểm tra tính nhất quán giữa Main Flow Diagram, Functional Requirements và Acceptance Criteria.
- Tiếp nhận nhận xét của Reviewer và cập nhật Change Log theo thay đổi thực tế.
