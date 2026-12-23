# PMP-24 – Báo cáo nghiệm thu Story UR-03

## 1. Thông tin nhiệm vụ

| Trường | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-24 |
| Tên nhiệm vụ | Nghiệm thu Story UR-03 – Xem đúng phiên bản và thực hiện quyết định ký |
| Dự án | Odoo 19 – Sign ERP – CNPM 2026 |
| Sprint | Sprint 2 |
| Người thực hiện | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Story | SIG-UR-03 |
| Business Requirement | SIG-BR-02 |
| Functional Requirement | SIG-FR-03 |
| Main Flow | SIG-MF-03 |
| Acceptance Criteria | SIG-AC-03 |
| Detailed Requirements | SIG-RQ-CORE-03 |
| Tài liệu đối chiếu | PMP-35 – Đặc tả yêu cầu xem hồ sơ và thực hiện quyết định ký |
| Trạng thái báo cáo | Prepared for Review |

## 2. Mục tiêu

Mục tiêu của PMP-24 là đối chiếu Story SIG-UR-03 với tài liệu đặc tả chi tiết PMP-35, xác định mức độ đáp ứng của các yêu cầu nghiệp vụ và làm căn cứ để reviewer xem xét nghiệm thu.

Story đặt ra nhu cầu cho người ký:

- Xem đúng tài liệu và đúng phiên bản được gửi đến mình.
- Chỉ truy cập khi đáp ứng điều kiện xác thực và phân quyền.
- Chỉ thực hiện quyết định khi đến đúng lượt ký.
- Có thể lựa chọn ký hoặc từ chối theo quy tắc nghiệp vụ.
- Đảm bảo quyết định được ghi nhận chính xác, không bị thực hiện trùng lặp.

PMP-24 tập trung vào việc đối chiếu và nghiệm thu tài liệu yêu cầu. Báo cáo này không thay thế kiểm thử chức năng hoặc xác nhận addon đã triển khai hoàn chỉnh.

## 3. Phạm vi nghiệm thu

### 3.1. Trong phạm vi

1. Đối chiếu yêu cầu nghiệp vụ SIG-BR-02.
2. Kiểm tra sự liên kết giữa SIG-UR-03, SIG-FR-03 và SIG-MF-03.
3. Đối chiếu các yêu cầu chi tiết trong SIG-RQ-CORE-03.
4. Xem xét các điều kiện truy cập, xác minh, lượt ký và phiên bản tài liệu.
5. Xem xét khả năng xử lý ký, từ chối, gửi yêu cầu trùng và lưu vết quyết định.
6. Tổng hợp các điểm cần kiểm thử hoặc cần quyết định chính sách.

### 3.2. Ngoài phạm vi

- Triển khai addon hoặc viết mã nguồn xử lý ký.
- Thay thế nhiệm vụ đặc tả chi tiết PMP-35.
- Nghiệm thu các luồng mời người ký, theo dõi tiến độ, nhắc hạn, hết hạn hoặc thu hồi thuộc các Story khác.
- Xác nhận chính sách pháp lý hoặc phương thức ký số khi chưa có quyết định G0.
- Khẳng định chức năng đã hoạt động thực tế khi chưa có kết quả kiểm thử tương ứng.

## 4. Cơ sở đối chiếu

PMP-35 là tài liệu đặc tả chi tiết được sử dụng làm căn cứ đối chiếu cho Story UR-03. Theo thông tin bàn giao của nhóm, PMP-35 đã được reviewer Trần Đình Thành nghiệm thu và chuyển trạng thái Done.

Việc PMP-35 được nghiệm thu xác nhận tài liệu đặc tả đã được chấp thuận; không đồng nghĩa toàn bộ chức năng đã được triển khai hoặc kiểm thử thành công trên Odoo.

## 5. Đối chiếu yêu cầu nghiệp vụ

| Mã yêu cầu | Nội dung cần đáp ứng | Nội dung đối chiếu trong PMP-35 |
|---|---|---|
| SIG-BR-02 | Người ký xem đúng tài liệu và thực hiện quyết định khi đến lượt | Quy tắc truy cập, kiểm tra lượt ký, phiên bản tài liệu và quyết định ký/từ chối |
| SIG-FR-03 | Hệ thống hỗ trợ người ký xem và quyết định trên tài liệu được phân công | Điều kiện xem tài liệu, xác minh, phân quyền và xử lý quyết định |
| SIG-MF-03 | Mô tả luồng chính của người ký | Kiểm tra lời mời, xác minh, kiểm tra tài liệu, lượt ký, thực hiện quyết định và lưu kết quả |
| SIG-AC-03 | Điều kiện chấp nhận Story | Dùng làm căn cứ đối chiếu với các tiêu chí và yêu cầu chi tiết trong tài liệu nguồn |
| SIG-RQ-CORE-03 | Các yêu cầu chi tiết của luồng xem và quyết định ký | Kiểm tra phiên bản, điều kiện ký, từ chối, tính toàn vẹn và lưu vết |

Lưu ý: Cần đối chiếu nguyên văn Acceptance Criteria SIG-AC-03 trên Jira khi reviewer kiểm tra. Không tự xem các tiêu chí mở rộng trong tài liệu PMP-35 là nội dung nguyên bản của SIG-AC-03 nếu chưa có xác nhận từ nguồn.

## 6. Đối chiếu luồng chính SIG-MF-03

| Bước | Hành vi mong đợi | Nội dung đặc tả cần đối chiếu |
|---|---|---|
| 1 | Người ký mở lời mời hoặc liên kết truy cập | Kiểm tra tính hợp lệ của lời mời/token |
| 2 | Người ký thực hiện xác minh | Kiểm tra danh tính và mức xác minh được yêu cầu |
| 3 | Hệ thống kiểm tra quyền truy cập | Chỉ cho phép đúng người ký truy cập phạm vi được phân công |
| 4 | Hệ thống kiểm tra trạng thái hồ sơ và lượt ký | Chỉ cho phép quyết định khi lượt ký hợp lệ và đến lượt |
| 5 | Người ký xem tài liệu | Hiển thị đúng tài liệu, phiên bản và thông tin liên quan |
| 6 | Người ký chọn ký hoặc từ chối | Xử lý theo lựa chọn và quy tắc nghiệp vụ |
| 7 | Hệ thống kiểm tra lại điều kiện trước khi xử lý | Kiểm tra quyền, token, phiên bản, checksum và trạng thái lượt ký |
| 8 | Hệ thống lưu kết quả | Ghi nhận quyết định, thời gian, người ký và bằng chứng liên quan |
| 9 | Hệ thống phản hồi kết quả | Trả về kết quả phù hợp, không báo thành công khi giao dịch chưa được xác nhận |

## 7. Các quy tắc quan trọng cần nghiệm thu

### 7.1. Đúng người ký và đúng lượt

- Người ký chỉ được xem và quyết định trên lượt ký được phân công cho mình.
- Không cho phép người khác quyết định thay người ký.
- Không cho phép thực hiện quyết định khi chưa đến lượt hoặc lượt ký không còn hợp lệ.
- Quyền truy cập phải được kiểm tra phía máy chủ, không chỉ dựa vào việc ẩn nút trên giao diện.

### 7.2. Đúng phiên bản tài liệu

- Tài liệu hiển thị phải đúng phiên bản đã được gửi cho người ký.
- Quyết định ký phải gắn với phiên bản tài liệu tương ứng.
- Hệ thống cần kiểm tra tính toàn vẹn của tài liệu trước khi thực hiện quyết định.
- Nếu phiên bản hoặc checksum thay đổi, hệ thống phải chặn việc ký trên dữ liệu không còn khớp.

### 7.3. Quyết định ký hoặc từ chối

- Chỉ cho phép ký khi đáp ứng đầy đủ điều kiện xác minh và điều kiện của lượt ký.
- Nếu thiếu trường ký bắt buộc, hệ thống phải chặn thao tác ký.
- Từ chối phải được xử lý theo chính sách về lý do từ chối đã được thống nhất.
- Không được tự động xem hành động từ chối là hành động ký.

### 7.4. Tính toàn vẹn và chống xử lý trùng

- Một lượt ký không được ghi nhận nhiều quyết định hợp lệ.
- Yêu cầu gửi lặp phải được xử lý theo cơ chế chống trùng.
- Hai yêu cầu đồng thời không được tạo ra hai quyết định cho cùng một lượt ký.
- Nếu kết quả giao dịch chưa xác định, hệ thống cần xác minh trạng thái trước khi thử lại.
- Mọi quyết định cần có thông tin lưu vết phục vụ kiểm tra.

### 7.5. Giới hạn quyền của AI

AI không có quyền tự quyết định ký hoặc từ chối thay người ký. Mọi quyết định cuối cùng phải do chủ thể có thẩm quyền thực hiện.

## 8. Ma trận kiểm tra đề xuất

Các trường hợp dưới đây là danh sách kiểm tra đề xuất cho việc nghiệm thu. Trạng thái mặc định là chưa kiểm thử, không được hiểu là đã Pass.

| Mã | Nội dung kiểm tra | Kết quả hiện tại |
|---|---|---|
| TC-24-01 | Người ký hợp lệ truy cập được tài liệu được phân công | Chưa kiểm thử |
| TC-24-02 | Người không có quyền không truy cập được tài liệu | Chưa kiểm thử |
| TC-24-03 | Người ký không thể quyết định thay người khác | Chưa kiểm thử |
| TC-24-04 | Người ký chưa đến lượt không thể thực hiện quyết định | Chưa kiểm thử |
| TC-24-05 | Người ký xem được đúng phiên bản tài liệu | Chưa kiểm thử |
| TC-24-06 | Hệ thống chặn ký khi checksum hoặc phiên bản thay đổi | Chưa kiểm thử |
| TC-24-07 | Người ký đáp ứng điều kiện xác minh có thể ký | Chưa kiểm thử |
| TC-24-08 | Hệ thống chặn ký khi thiếu trường bắt buộc | Chưa kiểm thử |
| TC-24-09 | Người ký có thể từ chối theo quy tắc được duyệt | Chưa kiểm thử |
| TC-24-10 | Yêu cầu quyết định gửi lặp không tạo quyết định trùng | Chưa kiểm thử |
| TC-24-11 | Hai yêu cầu đồng thời không tạo hai quyết định | Chưa kiểm thử |
| TC-24-12 | Hệ thống lưu thông tin quyết định và bằng chứng | Chưa kiểm thử |
| TC-24-13 | Hệ thống xử lý đúng khi giao dịch có kết quả chưa xác định | Chưa kiểm thử |
| TC-24-14 | AI không thể tự thực hiện quyết định ký | Chưa kiểm thử |
| TC-24-15 | Người ký không thể quyết định trên hồ sơ đã kết thúc hoặc không hợp lệ | Chưa kiểm thử |

**Lưu ý:** Các trường hợp TC-24 là mã kiểm tra nội bộ của báo cáo PMP-24, không thay thế mã Acceptance Criteria gốc trên Jira.

## 9. Đánh giá trên môi trường Odoo

Môi trường Odoo 19 Community đã được sử dụng trong các nhiệm vụ khảo sát và POC liên quan.

Các quan sát từ PMP-40/PMP-50 chỉ được dùng làm bối cảnh môi trường, không được dùng làm bằng chứng rằng toàn bộ Story UR-03 đã đạt yêu cầu.

| Nội dung | Đánh giá |
|---|---|
| Odoo 19 Community | Đã được xác minh trong các nhiệm vụ môi trường trước đó |
| Module Sign | Đã khảo sát khả năng sử dụng module OCA Sign |
| Giao diện Requests/Templates | Đã quan sát trong quá trình POC |
| Luồng người ký xem đúng phiên bản | Chưa có kết quả kiểm thử độc lập trong PMP-24 |
| Luồng ký và từ chối hoàn chỉnh | Chưa có kết quả kiểm thử độc lập trong PMP-24 |
| Kiểm tra đồng thời và chống ký trùng | Chưa có kết quả kiểm thử độc lập trong PMP-24 |
| Bằng chứng audit cho quyết định | Cần kiểm thử theo phạm vi triển khai thực tế |

Không sử dụng bản ghi thử nghiệm PMP-40 hoặc PMP-50 để kết luận các tiêu chí kiểm thử của PMP-24 đã Pass.

## 10. Các điểm cần xác nhận chính sách

Một số nội dung trong đặc tả phụ thuộc quyết định G0 và cần được xác nhận trước khi kiểm thử nghiệm thu chức năng:

| Nội dung | Trạng thái |
|---|---|
| Thời điểm chuyển hồ sơ từ Waiting sang Signing | Chờ quyết định |
| Chính sách bắt buộc lý do khi từ chối | Chờ quyết định |
| Phương thức ký được hỗ trợ | Chờ quyết định |
| Mức xác minh danh tính | Chờ quyết định |
| Quy tắc ký tuần tự hoặc song song | Chờ quyết định |
| Phương án sử dụng OCA Sign hay custom | Chờ quyết định |
| Thời hạn và việc cấp lại lời mời | Chờ quyết định |
| Quy trình đối soát khi kết quả giao dịch chưa xác định | Chờ quyết định |
| Xử lý xung đột giữa ký và thu hồi | Chờ quyết định |

Không tự kết luận các nội dung trên đã được phê duyệt khi chưa có quyết định chính thức.

## 11. Kết quả đối chiếu

Dựa trên tài liệu PMP-35 đã được reviewer nghiệm thu, có thể sử dụng tài liệu này làm cơ sở đặc tả cho Story SIG-UR-03.

| Hạng mục | Kết quả |
|---|---|
| Có tài liệu đặc tả chi tiết đối chiếu | Đạt về mặt tài liệu |
| Có nội dung về đúng người ký và đúng lượt | Đã được đặc tả |
| Có nội dung về phiên bản và tính toàn vẹn tài liệu | Đã được đặc tả |
| Có nội dung về ký và từ chối | Đã được đặc tả |
| Có nội dung về chống xử lý trùng và lưu vết | Đã được đặc tả |
| Kiểm thử chức năng trên Odoo | Chưa xác nhận |
| Kiểm thử đồng thời và các tình huống lỗi | Chưa xác nhận |
| Xác nhận toàn bộ chính sách G0 | Chưa xác nhận |

## 12. Kết luận và kiến nghị

PMP-35 cung cấp cơ sở đặc tả chi tiết để đối chiếu Story SIG-UR-03, bao gồm các nội dung quan trọng: xác minh người ký, phân quyền, kiểm tra lượt ký, xác định đúng phiên bản tài liệu, xử lý ký hoặc từ chối và lưu vết quyết định.

Về mặt tài liệu, PMP-24 có cơ sở để chuyển reviewer xem xét nghiệm thu dựa trên PMP-35 đã được nghiệm thu trước đó.

Tuy nhiên, báo cáo không khẳng định chức năng đã được triển khai hoặc toàn bộ kiểm thử đã thành công. Các trường hợp kiểm thử thực tế và chính sách G0 còn chờ xác nhận cần được thực hiện hoặc giải quyết trong phạm vi nhiệm vụ triển khai tương ứng.

**Đề nghị:** Reviewer kiểm tra tính đầy đủ của việc ánh xạ SIG-BR-02, SIG-FR-03, SIG-MF-03, SIG-AC-03 và SIG-RQ-CORE-03 với PMP-35 trước khi xác nhận nghiệm thu PMP-24.

## 13. Lịch sử cập nhật

| Phiên bản | Ngày | Người cập nhật | Nội dung |
|---|---|---|---|
| v0.1 | 23/12/2026 | Nguyễn Quốc Tuấn | Tạo báo cáo đối chiếu và nghiệm thu Story SIG-UR-03 dựa trên tài liệu PMP-35 |
