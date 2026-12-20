# PMP-35 – Đặc tả yêu cầu xem hồ sơ và thực hiện quyết định ký

| Thông tin | Nội dung |
|---|---|
| Task / Jira | PMP-35 |
| Dự án | Sign ERP – CNPM 2026 |
| Người thực hiện | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Tài liệu nguồn | SIG-BR-02, SIG-UR-03, SIG-FR-03, SIG-MF-03, SIG-AC-03, SIG-RQ-CORE-03 |
| Phiên bản | v0.1 |
| Trạng thái | Draft |
| Ngày cập nhật | 21/12/2026 |

## 1. Mục tiêu

Đặc tả chi tiết yêu cầu SIG-UR-03 về quyền xem hồ sơ và thực hiện quyết định ký trong hệ thống Sign ERP.

Tài liệu xác định tác nhân, quyền truy cập, điều kiện ký, thứ tự ký, trạng thái hồ sơ và các trường hợp ngoại lệ. Nội dung được sử dụng làm cơ sở thiết kế, triển khai và kiểm thử.

## 2. Phạm vi

### 2.1. Trong phạm vi

- Quyền xem hồ sơ và tài liệu đính kèm.
- Xác định danh tính và quyền của người ký.
- Kiểm tra phiên bản tài liệu trước khi ký.
- Kiểm tra thứ tự và điều kiện thực hiện quyết định ký.
- Ghi nhận quyết định ký hoặc từ chối.
- Xử lý sai quyền, sai lượt, ký lặp và trạng thái không hợp lệ.

### 2.2. Ngoài phạm vi

- Phê duyệt chính sách pháp lý của chữ ký điện tử.
- Tích hợp nhà cung cấp chữ ký số khi chưa có quyết định.
- Tự động xác nhận giá trị pháp lý của chữ ký.
- Các chính sách vẫn đang Pending tại Gate G0.

## 3. Tác nhân

| Mã | Tác nhân | Vai trò và trách nhiệm |
|---|---|---|
| ACT-01 | Người khởi tạo | Chuẩn bị hồ sơ, xác định người ký và phát hành yêu cầu theo quyền được cấp. |
| ACT-02 | Người ký / Người duyệt | Mở yêu cầu, kiểm tra tài liệu đúng phiên bản, thông tin người ký và vị trí cần ký; thực hiện quyết định đồng ý hoặc từ chối. |
| ACT-03 | Quản lý hồ sơ | Theo dõi hồ sơ, thực hiện việc thu hồi theo chính sách được phê duyệt và quản lý chứng cứ. |
| ACT-04 | Hệ thống | Kiểm tra quyền, phiên bản tài liệu, điều kiện và lượt ký; ghi nhận kết quả, trạng thái và chứng cứ. |

### 3.1. Nguyên tắc phân quyền

- Người dùng chỉ được xem và thao tác trong phạm vi hồ sơ được cấp quyền.
- Người ký chỉ được thực hiện quyết định khi đúng danh tính, đúng lượt và đã hoàn tất mức xác minh được cấu hình.
- Quản lý hồ sơ không mặc nhiên có quyền ký thay người ký.
- Mọi thao tác phải được kiểm tra quyền tại máy chủ, bao gồm truy cập trực tiếp URL, tải tệp, xuất dữ liệu và tác vụ nền.
- Việc biết đường dẫn hồ sơ không đồng nghĩa với việc được phép xem hoặc ký.
- AI review chỉ cung cấp thông tin tham khảo; không được tự đưa ra hoặc thực hiện quyết định ký.

Lưu ý: Vai trò và phạm vi quyền chi tiết cần được đối chiếu chính sách G0 trước khi triển khai.

## 4. Business Rules

| Mã | Quy tắc nghiệp vụ | Điều kiện áp dụng | Nguồn tham chiếu |
|---|---|---|---|
| BR-01 | Quyền xem hồ sơ phải được kiểm tra trước khi hiển thị tài liệu. | Người dùng truy cập hồ sơ hoặc tệp đính kèm. | SIG-BR-02, SIG-UR-03 |
| BR-02 | Quyết định ký phải gắn với đúng người ký và đúng phiên bản tài liệu. | Trước khi ghi nhận quyết định ký. | SIG-FR-03, SIG-RQ-CORE-03 |
| BR-03 | Chỉ người đúng lượt và đủ điều kiện xác minh mới được thực hiện quyết định ký. | Khi người ký mở và xử lý yêu cầu. | SIG-MF-03, SIG-RQ-CORE-03 |
| BR-04 | Không cho phép ký khi tài liệu thiếu trường bắt buộc. | Trước khi thực hiện giao dịch ký. | SIG-RQ-CORE-03 |
| BR-05 | Không được thay đổi file gốc của hồ sơ đang trong quy trình ký. | Khi tài liệu đã được phát hành để ký. | SIG-BR-02, SIG-MF-03 |
| BR-06 | Nếu checksum tài liệu thay đổi, hệ thống phải chặn thao tác ký trên phiên bản không còn hợp lệ. | Khi kiểm tra tài liệu trước ký. | SIG-MF-03 |
| BR-07 | Gửi lại cùng quyết định ký không được tạo hai lượt ký cho cùng người và phiên bản tài liệu. | Khi nhận yêu cầu ký lặp hoặc gửi lại request. | SIG-AC-03, SIG-RQ-CORE-03 |
| BR-08 | Nếu chưa rõ kết quả từ nhà cung cấp, hệ thống phải giữ trạng thái chờ xác minh, không tự động gửi lại giao dịch ký. | Khi kết quả giao dịch bên ngoài chưa xác định. | SIG-MF-03 |
| BR-09 | Kết quả AI review chỉ mang tính đề xuất, không có quyền tự thực hiện quyết định ký. | Khi sử dụng kết quả AI trong quá trình xem xét hồ sơ. | SIG-RQ-CORE-03, SIG-AI-01, SIG-AI-02 |
| BR-10 | Loại ký và mức xác minh phải được hiển thị rõ; không mặc nhiên khẳng định mọi hình thức ký có giá trị pháp lý như nhau. | Trước và trong quá trình ký. | SIG-BR-02, SIG-FR-03 |

Các quy tắc về phương thức ký, mức xác minh, thứ tự ký và quyền chi tiết phải tuân theo quyết định G0 đã được phê duyệt. Khi chưa có xác nhận, không tự đặt chính sách mặc định.

## 5. Điều kiện trước và sau

## 6. Main Flow Diagram – SIG-MF-03

## 7. Luồng ngoại lệ

## 8. Functional Requirements – SIG-FR-03

## 9. Input / Output và tham số

## 10. Acceptance Criteria – SIG-AC-03

## 11. Requirements Traceability Matrix

## 12. Giới hạn và lưu ý pháp lý

## 13. Version và Change Log

| Phiên bản | Ngày | Nội dung thay đổi | Trạng thái |
|---|---|---|---|
| v0.1 | 21/12/2026 | Tạo khung tài liệu đặc tả SIG-UR-03 | Draft |
