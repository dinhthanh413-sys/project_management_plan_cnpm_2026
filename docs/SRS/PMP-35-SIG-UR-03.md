# PMP-35 – Đặc tả yêu cầu xem hồ sơ và thực hiện quyết định ký

| Thông tin | Nội dung |
|---|---|
| Task / Jira | PMP-35 |
| Dự án | Sign ERP – CNPM 2026 |
| Người thực hiện | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Yêu cầu nghiệp vụ | SIG-UR-03 |
| Yêu cầu chức năng | SIG-FR-03 |
| Luồng nghiệp vụ | SIG-MF-03 |
| Tiêu chí chấp nhận nguồn | SIG-AC-03 |
| Yêu cầu dữ liệu | SIG-RQ-CORE-03 |
| Nền tảng tham chiếu | Odoo 19 Community |
| Phiên bản tài liệu | v0.2 |
| Trạng thái | Draft – Chờ review |
| Ngày cập nhật | 21/12/2026 |

---

## 1. Mục tiêu

Tài liệu này đặc tả yêu cầu nghiệp vụ cho chức năng xem hồ sơ và thực hiện quyết định ký trong hệ thống Sign ERP, thuộc yêu cầu SIG-UR-03 và SIG-FR-03.

Mục tiêu là xác định rõ cách người ký truy cập hồ sơ, kiểm tra nội dung tài liệu, xác nhận thông tin người ký, kiểm tra điều kiện trước khi ký và thực hiện quyết định đồng ý hoặc từ chối.

Hệ thống phải bảo đảm quyết định được ghi nhận đúng người, đúng lượt ký và đúng phiên bản tài liệu. Các trường hợp không đủ quyền, sai người ký, sai thứ tự, tài liệu thay đổi hoặc dữ liệu chưa hoàn chỉnh phải được xử lý an toàn, không cho phép tiếp tục ký trái điều kiện.

Tài liệu cũng xác định các yêu cầu đầu vào, đầu ra, quy tắc nghiệp vụ, luồng chính, luồng ngoại lệ và tiêu chí nghiệm thu để làm cơ sở cho nhóm phát triển và kiểm thử ở các giai đoạn tiếp theo.

## 2. Phạm vi

### 2.1. Phạm vi thực hiện

PMP-35 tập trung vào chức năng xem và thực hiện quyết định ký, bao gồm:

- Kiểm tra quyền truy cập hồ sơ trước khi hiển thị tài liệu.
- Xác định danh tính người ký và vị trí của người ký trong hồ sơ.
- Kiểm tra người ký có đúng lượt được phép thực hiện hay không.
- Kiểm tra điều kiện xác minh người ký.
- Hiển thị tài liệu và loại ký được yêu cầu.
- Kiểm tra phiên bản và checksum của tài liệu.
- Kiểm tra các trường thông tin bắt buộc.
- Cho phép người ký lựa chọn đồng ý hoặc từ chối.
- Ghi nhận quyết định và liên kết với đúng người ký, phiên bản tài liệu.
- Ngăn chặn việc ghi nhận quyết định trùng.
- Xử lý trường hợp kết quả từ nhà cung cấp chưa được xác định.

### 2.2. Ngoài phạm vi

PMP-35 không đặc tả chi tiết các nghiệp vụ sau:

- Chuẩn bị hồ sơ và thiết lập toàn bộ tuyến ký.
- Phát hành lời mời và xác minh người ký ban đầu.
- Hoàn thành toàn bộ tuyến ký và xuất bộ chứng cứ cuối cùng.
- Từ chối, hết hạn hoặc thu hồi toàn bộ hồ sơ ở cấp quy trình.
- Xây dựng mô hình AI trích xuất điều khoản.
- Xây dựng mô hình AI đánh giá sai khác điều khoản.
- Triển khai addon hoặc lập trình giao diện Odoo.

Các nghiệp vụ trên thuộc các yêu cầu và luồng khác trong bộ tài liệu Sign ERP.

### 2.3. Đối tượng sử dụng

- Người khởi tạo hồ sơ.
- Người ký.
- Người duyệt.
- Quản lý hồ sơ.
- Hệ thống xử lý nghiệp vụ.

## 3. Căn cứ và tài liệu tham chiếu

| Mã nguồn | Nội dung sử dụng trong PMP-35 |
|---|---|
| SIG-BR-02 | Quy tắc nghiệp vụ về quyền truy cập, xác minh và điều kiện thực hiện ký. |
| SIG-UR-03 | Yêu cầu người dùng xem hồ sơ và thực hiện quyết định ký. |
| SIG-FR-03 | Yêu cầu hệ thống hỗ trợ xem và thực hiện quyết định ký. |
| SIG-MF-03 | Luồng chính xem và thực hiện quyết định ký. |
| SIG-AC-03 | Tiêu chí không tạo hai lượt ký khi gửi lại cùng quyết định. |
| SIG-RQ-CORE-03 | Đầu vào, điều kiện bắt buộc và tình huống nghiệm thu liên quan đến quyết định ký. |
| REQUIREMENTS.md | Bộ yêu cầu nghiệp vụ Sign ERP. |
| CUSTOMIZATION.md | Định hướng phân biệt native và custom trong Odoo. |
| EXAMPLES.md | Các ví dụ tham khảo về dữ liệu, quyền, kiểm tra phiên bản và chống xử lý trùng. |

**Nguyên tắc truy vết:** Các mã SIG là mã yêu cầu nguồn. Những mã BR-xx, FR-03-xx, AC-03-xx trong tài liệu này là mã phân rã nội bộ để mô tả chi tiết và kiểm tra yêu cầu PMP-35.

## 4. Tác nhân và trách nhiệm

| Mã | Tác nhân | Trách nhiệm |
|---|---|---|
| ACT-01 | Người khởi tạo | Chuẩn bị hồ sơ, xác định người ký và phát hành yêu cầu trong phạm vi quyền được cấp. |
| ACT-02 | Người ký | Truy cập hồ sơ, kiểm tra tài liệu, thông tin người ký và thực hiện quyết định đồng ý hoặc từ chối. |
| ACT-03 | Người duyệt | Kiểm tra và đưa ra quyết định theo vai trò, quyền hạn và thứ tự được cấu hình. |
| ACT-04 | Quản lý hồ sơ | Theo dõi tình trạng hồ sơ, quản lý chứng cứ và thực hiện các thao tác quản lý được cho phép. |
| ACT-05 | Hệ thống | Kiểm tra quyền, danh tính, lượt ký, phiên bản tài liệu, điều kiện ký và ghi nhận kết quả. |
| ACT-06 | Nhà cung cấp dịch vụ ký | Xử lý giao dịch ký bên ngoài khi hồ sơ sử dụng phương thức tích hợp với nhà cung cấp. |

### 4.1. Nguyên tắc phân quyền

1. Người dùng chỉ được xem hồ sơ thuộc phạm vi quyền được cấp.
2. Người ký chỉ được thực hiện quyết định khi đúng danh tính và đúng lượt.
3. Việc biết đường dẫn hoặc URL hồ sơ không đồng nghĩa với việc có quyền xem hoặc ký.
4. Quyền truy cập phải được kiểm tra tại máy chủ, không chỉ kiểm tra trên giao diện.
5. Kiểm tra quyền phải áp dụng cho cả truy cập trực tiếp, tải tệp, xuất dữ liệu và tác vụ nền.
6. Quản lý hồ sơ không mặc nhiên có quyền ký thay người ký.
7. AI review chỉ cung cấp đề xuất tham khảo, không có quyền tự quyết định hoặc thực hiện ký.

Phạm vi quyền cụ thể, nhóm người dùng và quyền ký thay phải được xác nhận theo chính sách G0 trước khi triển khai.

## 5. Business Rules – Quy tắc nghiệp vụ

| Mã | Quy tắc nghiệp vụ | Điều kiện áp dụng | Nguồn |
|---|---|---|---|
| BR-01 | Hệ thống phải kiểm tra quyền trước khi hiển thị hồ sơ và tài liệu. | Khi người dùng mở hồ sơ hoặc tệp đính kèm. | SIG-BR-02, SIG-UR-03 |
| BR-02 | Quyết định ký phải được liên kết với đúng người ký và đúng phiên bản tài liệu. | Trước khi lưu quyết định. | SIG-FR-03, SIG-RQ-CORE-03 |
| BR-03 | Chỉ người đúng lượt và đủ điều kiện xác minh mới được thực hiện quyết định ký. | Khi người ký mở yêu cầu và thực hiện thao tác. | SIG-MF-03 |
| BR-04 | Không cho phép ký khi thiếu trường thông tin bắt buộc. | Trước khi thực hiện giao dịch ký. | SIG-RQ-CORE-03 |
| BR-05 | Không được thay đổi trực tiếp file gốc đang trong quy trình ký. | Khi tài liệu đã được phát hành để ký. | SIG-BR-02 |
| BR-06 | Nếu checksum tài liệu thay đổi, hệ thống phải chặn việc ký trên phiên bản không còn hợp lệ. | Khi kiểm tra tài liệu trước khi ký. | SIG-MF-03 |
| BR-07 | Gửi lại cùng một quyết định không được tạo thêm lượt ký trùng cho cùng người và phiên bản. | Khi nhận yêu cầu ký lặp. | SIG-AC-03 |
| BR-08 | Khi kết quả từ nhà cung cấp chưa rõ, hệ thống phải giữ trạng thái chờ xác minh, không tự động gửi lại giao dịch ký. | Khi chưa xác định được kết quả giao dịch bên ngoài. | SIG-MF-03 |
| BR-09 | Kết quả AI review chỉ mang tính tham khảo, không có quyền tự thực hiện quyết định ký. | Khi sử dụng kết quả AI trong quá trình xem xét hồ sơ. | SIG-RQ-CORE-03 |
| BR-10 | Hệ thống phải hiển thị rõ loại ký và mức xác minh, không mặc nhiên khẳng định mọi hình thức ký có giá trị pháp lý như nhau. | Trước và trong quá trình ký. | SIG-BR-02 |

### 5.1. Nguyên tắc áp dụng quy tắc

- Các quy tắc phải được kiểm tra trước khi ghi nhận quyết định.
- Không được bỏ qua bước kiểm tra quyền, danh tính và lượt ký.
- Không được tự động chuyển trạng thái thành đã ký nếu chưa có kết quả xác nhận.
- Không được ghi đè nội dung tài liệu gốc.
- Nếu chính sách nghiệp vụ chưa được xác nhận, hệ thống không được tự đặt giá trị mặc định để thay thế.

## 6. Điều kiện trước và sau khi thực hiện

### 6.1. Tiền điều kiện – Pre-condition

| Mã | Điều kiện | Mô tả |
|---|---|---|
| PRE-01 | Đăng nhập | Người dùng đã xác thực và có phiên làm việc hợp lệ. |
| PRE-02 | Quyền truy cập | Người dùng có quyền xem hồ sơ tương ứng. |
| PRE-03 | Đúng danh tính | Người thực hiện trùng với người ký được xác định trong hồ sơ. |
| PRE-04 | Đúng lượt ký | Người ký đang ở lượt được phép thực hiện. |
| PRE-05 | Hoàn tất xác minh | Người ký đã đạt mức xác minh được cấu hình. |
| PRE-06 | Phiên bản hợp lệ | Tài liệu đang sử dụng đúng phiên bản được phát hành để ký. |
| PRE-07 | Checksum hợp lệ | Checksum hiện tại không thay đổi so với giá trị được ghi nhận khi phát hành. |
| PRE-08 | Đủ dữ liệu | Các trường bắt buộc phục vụ việc ký đã được hoàn thiện. |
| PRE-09 | Chưa có quyết định trùng | Chưa có quyết định được ghi nhận cho cùng lượt ký và khóa nghiệp vụ tương ứng. |

### 6.2. Hậu điều kiện – Post-condition

| Mã | Điều kiện | Mô tả |
|---|---|---|
| POST-01 | Gắn đúng người ký | Quyết định được liên kết với người thực hiện hợp lệ. |
| POST-02 | Gắn đúng phiên bản | Quyết định tham chiếu đúng phiên bản tài liệu đã kiểm tra. |
| POST-03 | Lưu kết quả | Hệ thống ghi nhận quyết định đồng ý hoặc từ chối. |
| POST-04 | Lưu chứng cứ | Thông tin kết quả và chứng cứ liên quan được lưu theo chính sách. |
| POST-05 | Cập nhật trạng thái | Trạng thái lượt ký được cập nhật theo kết quả đã xác định. |
| POST-06 | Chống ghi nhận trùng | Gửi lại yêu cầu không tạo thêm quyết định cho cùng lượt. |
| POST-07 | Chờ xác minh khi chưa rõ | Nếu kết quả từ nhà cung cấp chưa rõ, hồ sơ giữ trạng thái chờ xác minh. |

## 7. Main Flow Diagram – SIG-MF-03

### 7.1. Mô tả luồng chính

**Tên luồng:** Xem và thực hiện quyết định ký.

**Tác nhân chính:** Người ký.

**Kích hoạt:** Người ký mở yêu cầu ký.

**Tiền điều kiện:** Người ký đúng lượt và đã hoàn tất mức xác minh cần thiết.

**Luồng xử lý:**

1. Người ký mở yêu cầu ký.
2. Hệ thống kiểm tra quyền xem hồ sơ.
3. Hệ thống kiểm tra danh tính và vị trí người ký.
4. Hệ thống kiểm tra người ký có đúng lượt được phép thực hiện không.
5. Hệ thống hiển thị tài liệu và loại ký được yêu cầu.
6. Hệ thống kiểm tra phiên bản và checksum tài liệu.
7. Hệ thống kiểm tra các trường thông tin bắt buộc.
8. Người ký lựa chọn đồng ý hoặc từ chối.
9. Hệ thống kiểm tra yêu cầu có bị gửi trùng hay không.
10. Nếu đồng ý, hệ thống thực hiện giao dịch ký theo phương thức đã được xác nhận.
11. Hệ thống lưu kết quả và chứng cứ của lượt.
12. Hệ thống cập nhật trạng thái tương ứng.

### 7.2. Sơ đồ hoạt động

```mermaid
flowchart TD
    A([Bắt đầu: Người ký mở yêu cầu]) --> B{Có quyền xem hồ sơ?}

    B -- Không --> X1[Chặn truy cập]
    B -- Có --> C{Đúng danh tính và đúng lượt?}

    C -- Không --> X2[Chặn thao tác ký]
    C -- Có --> D{Đã đủ xác minh?}

    D -- Không --> X3[Không cho phép tiếp tục]
    D -- Có --> E[Hiển thị tài liệu và loại ký]

    E --> F{Phiên bản và checksum hợp lệ?}
    F -- Không --> X4[Chặn ký trên phiên bản không hợp lệ]
    F -- Có --> G{Đủ trường bắt buộc?}

    G -- Không --> X5[Thông báo dữ liệu còn thiếu]
    G -- Có --> H{Người ký lựa chọn}

    H -- Từ chối --> I[Lưu quyết định từ chối]
    H -- Đồng ý --> J{Đã có quyết định trước đó?}

    J -- Có --> X6[Trả lại kết quả đã ghi nhận]
    J -- Không --> K[Thực hiện giao dịch ký theo phương thức đã chốt]

    K --> L{Kết quả giao dịch xác định?}
    L -- Chưa rõ --> X7[Chờ xác minh, không gửi lại mù]
    L -- Có --> M[Lưu kết quả và chứng cứ]

    I --> N([Kết thúc])
    M --> N

    X1 --> N
    X2 --> N
    X3 --> N
    X4 --> N
    X5 --> N
    X6 --> N
    X7 --> N
```

**Lưu ý:** Sơ đồ trên là sơ đồ phân rã chi tiết cho PMP-35. Các bước kiểm tra quyền, lượt ký, trường bắt buộc và chống trùng được làm rõ từ yêu cầu nguồn để phục vụ thiết kế và nghiệm thu; không có nghĩa toàn bộ chức năng đã được lập trình.

### 7.3. Bảng mô tả từng bước

| Bước | Tác nhân | Hoạt động | Kết quả mong đợi |
|---|---|---|---|
| 1 | Người ký | Mở yêu cầu ký. | Hệ thống nhận yêu cầu truy cập hồ sơ. |
| 2 | Hệ thống | Kiểm tra quyền truy cập. | Chỉ người đủ quyền được xem hồ sơ. |
| 3 | Hệ thống | Kiểm tra danh tính người ký. | Xác định đúng người được yêu cầu ký. |
| 4 | Hệ thống | Kiểm tra vị trí và lượt ký. | Chỉ lượt hợp lệ được tiếp tục. |
| 5 | Hệ thống | Hiển thị tài liệu và loại ký. | Người ký xem được đúng tài liệu cần xử lý. |
| 6 | Hệ thống | Kiểm tra phiên bản và checksum. | Xác nhận tài liệu chưa bị thay đổi. |
| 7 | Hệ thống | Kiểm tra trường bắt buộc. | Không cho ký khi dữ liệu còn thiếu. |
| 8 | Người ký | Chọn đồng ý hoặc từ chối. | Ghi nhận lựa chọn của người ký. |
| 9 | Hệ thống | Kiểm tra quyết định trùng. | Không tạo quyết định lặp. |
| 10 | Hệ thống / Nhà cung cấp | Thực hiện giao dịch ký theo phương thức đã chốt. | Nhận kết quả giao dịch hoặc trạng thái chờ xác minh. |
| 11 | Hệ thống | Lưu kết quả và chứng cứ. | Có thông tin phục vụ truy vết. |
| 12 | Hệ thống | Cập nhật trạng thái lượt ký. | Trạng thái phản ánh đúng kết quả đã xác định. |

## 8. Exception Flow – Luồng ngoại lệ

| Mã | Tình huống | Nguyên nhân | Cách xử lý |
|---|---|---|---|
| EX-01 | Không có quyền xem | Người dùng không thuộc phạm vi được cấp quyền. | Chặn truy cập và không hiển thị nội dung tài liệu. |
| EX-02 | Sai danh tính người ký | Người đăng nhập không trùng người được yêu cầu ký. | Không cho phép thực hiện quyết định. |
| EX-03 | Sai lượt ký | Người ký chưa đến lượt hoặc không thuộc lượt hiện tại. | Chặn thao tác và giữ nguyên trạng thái hồ sơ. |
| EX-04 | Chưa đủ xác minh | Người ký chưa hoàn tất phương thức xác minh được yêu cầu. | Không cho phép tiếp tục ký. |
| EX-05 | Checksum thay đổi | Nội dung tài liệu khác với phiên bản đã phát hành. | Chặn ký và yêu cầu kiểm tra lại hồ sơ. |
| EX-06 | Thiếu trường bắt buộc | Tài liệu hoặc thông tin cần thiết chưa hoàn thiện. | Hiển thị thông tin còn thiếu và không thực hiện ký. |
| EX-07 | Quyết định bị gửi trùng | Người dùng gửi lại cùng yêu cầu hoặc hệ thống nhận request lặp. | Trả lại kết quả đã ghi nhận, không tạo quyết định thứ hai. |
| EX-08 | Nhà cung cấp trả kết quả chưa rõ | Giao dịch bên ngoài chưa xác định thành công hay thất bại. | Giữ trạng thái chờ xác minh, không tự động gửi lại giao dịch. |
| EX-09 | Lỗi khi lưu kết quả | Giao dịch hoặc quá trình ghi nhận gặp lỗi. | Không thông báo thành công khi chưa lưu được kết quả; cần có khả năng đối soát. |

### 8.1. Nguyên tắc xử lý ngoại lệ

- Không bỏ qua kiểm tra quyền và danh tính.
- Không cho phép người ký thực hiện sai lượt.
- Không sử dụng phiên bản tài liệu đã thay đổi để tiếp tục ký.
- Không ghi nhận thành công khi chưa có kết quả xác định.
- Không tạo thêm quyết định khi nhận yêu cầu lặp.
- Không xóa hoặc ghi đè lịch sử quyết định đã phát sinh.
- Những trường hợp chưa có chính sách G0 phải được giữ ở trạng thái chờ xác nhận, không tự suy đoán cách xử lý.

## 9. Functional Requirements – Yêu cầu chức năng

Các mã FR-03-01 đến FR-03-10 là mã phân rã nội bộ của PMP-35, dùng để làm rõ yêu cầu SIG-FR-03.

| Mã | Tên yêu cầu | Mô tả chức năng | Mức độ |
|---|---|---|---|
| FR-03-01 | Xem hồ sơ | Hệ thống cho phép người dùng có quyền mở và xem hồ sơ ký. | Bắt buộc |
| FR-03-02 | Kiểm tra danh tính | Hệ thống xác định người đang thao tác có đúng là người ký được chỉ định. | Bắt buộc |
| FR-03-03 | Kiểm tra lượt ký | Hệ thống xác định người ký có đúng lượt và đủ điều kiện xác minh. | Bắt buộc |
| FR-03-04 | Thực hiện quyết định | Hệ thống hỗ trợ người ký lựa chọn đồng ý hoặc từ chối. | Bắt buộc |
| FR-03-05 | Kiểm tra phiên bản | Hệ thống kiểm tra phiên bản và checksum trước khi thực hiện ký. | Bắt buộc |
| FR-03-06 | Kiểm tra dữ liệu | Hệ thống kiểm tra các trường bắt buộc trước khi cho phép ký. | Bắt buộc |
| FR-03-07 | Thực hiện giao dịch ký | Hệ thống xử lý giao dịch theo phương thức ký đã được xác nhận. | Bắt buộc |
| FR-03-08 | Lưu kết quả | Hệ thống lưu quyết định, người ký, phiên bản và chứng cứ liên quan. | Bắt buộc |
| FR-03-09 | Chống quyết định trùng | Hệ thống ngăn việc tạo nhiều quyết định cho cùng người và phiên bản. | Bắt buộc |
| FR-03-10 | Xử lý kết quả chưa rõ | Hệ thống giữ trạng thái chờ xác minh khi chưa xác định kết quả giao dịch. | Bắt buộc |

### 9.1. Đặc tả chi tiết từng yêu cầu

**FR-03-01 – Xem hồ sơ**

- Đầu vào: Mã hồ sơ, tài khoản người dùng và thông tin xác thực.
- Xử lý: Kiểm tra quyền truy cập hồ sơ tại máy chủ.
- Đầu ra: Nội dung hồ sơ được hiển thị hoặc thông báo từ chối truy cập.
- Ràng buộc: Không hiển thị nội dung cho người không có quyền.

**FR-03-02 – Kiểm tra danh tính**

- Đầu vào: ID người dùng, thông tin người ký được chỉ định.
- Xử lý: Đối chiếu người dùng hiện tại với người ký của lượt.
- Đầu ra: Kết quả hợp lệ hoặc không hợp lệ.
- Ràng buộc: Không cho phép người dùng khác ký thay khi chưa có chính sách được phê duyệt.

**FR-03-03 – Kiểm tra lượt ký**

- Đầu vào: Mã hồ sơ, người ký, thứ tự và trạng thái lượt.
- Xử lý: Kiểm tra người ký có được phép thực hiện tại thời điểm hiện tại.
- Đầu ra: Cho phép tiếp tục hoặc chặn thao tác.
- Ràng buộc: Không được bỏ qua thứ tự ký đã được xác nhận.

**FR-03-04 – Thực hiện quyết định**

- Đầu vào: Lựa chọn đồng ý hoặc từ chối.
- Xử lý: Tiếp nhận lựa chọn và kiểm tra điều kiện hợp lệ.
- Đầu ra: Quyết định được ghi nhận hoặc thông báo không thể thực hiện.
- Ràng buộc: Quyết định phải gắn với đúng người và hồ sơ.

**FR-03-05 – Kiểm tra phiên bản**

- Đầu vào: Mã phiên bản tài liệu và checksum.
- Xử lý: So sánh thông tin hiện tại với snapshot được ghi nhận.
- Đầu ra: Xác nhận hợp lệ hoặc chặn ký.
- Ràng buộc: Không áp dụng quyết định lên phiên bản tài liệu khác.

**FR-03-06 – Kiểm tra dữ liệu**

- Đầu vào: Các trường bắt buộc của hồ sơ.
- Xử lý: Kiểm tra dữ liệu đã đầy đủ hay chưa.
- Đầu ra: Cho phép tiếp tục hoặc thông báo trường còn thiếu.
- Ràng buộc: Không cho phép ký khi thiếu trường bắt buộc.

**FR-03-07 – Thực hiện giao dịch ký**

- Đầu vào: Quyết định, phiên bản tài liệu và phương thức ký đã được xác nhận.
- Xử lý: Thực hiện giao dịch theo phương thức đã chốt.
- Đầu ra: Kết quả giao dịch hoặc trạng thái chờ xác minh.
- Ràng buộc: Không tự tuyên bố giao dịch thành công khi chưa có kết quả xác nhận.

**FR-03-08 – Lưu kết quả**

- Đầu vào: Người ký, quyết định, phiên bản, thời điểm và kết quả giao dịch.
- Xử lý: Lưu thông tin kết quả và chứng cứ liên quan.
- Đầu ra: Bản ghi quyết định có thể truy vết.
- Ràng buộc: Không được làm mất liên kết giữa quyết định và phiên bản tài liệu.

**FR-03-09 – Chống quyết định trùng**

- Đầu vào: Mã yêu cầu, mã lượt ký, người ký và khóa chống trùng.
- Xử lý: Kiểm tra quyết định đã được ghi nhận hay chưa.
- Đầu ra: Tạo quyết định mới khi hợp lệ hoặc trả lại kết quả đã có.
- Ràng buộc: Một yêu cầu lặp không được tạo thêm hiệu ứng nghiệp vụ.

**FR-03-10 – Xử lý kết quả chưa rõ**

- Đầu vào: Mã giao dịch và phản hồi từ nhà cung cấp.
- Xử lý: Xác định giao dịch đã hoàn thành hay chưa.
- Đầu ra: Kết quả xác định hoặc trạng thái chờ xác minh.
- Ràng buộc: Không tự động gửi lại giao dịch khi chưa xác định kết quả trước đó.

## 10. Input, Output và tham số

### 10.1. Dữ liệu đầu vào

| STT | Dữ liệu | Mô tả | Bắt buộc |
|---|---|---|---|
| 1 | Request ID | Mã yêu cầu ký. | Có |
| 2 | Document ID | Mã hồ sơ hoặc tài liệu cần ký. | Có |
| 3 | Document Version ID | Mã phiên bản tài liệu được phát hành. | Có |
| 4 | Document Checksum | Giá trị kiểm tra tính toàn vẹn của tài liệu. | Có |
| 5 | Signer ID | Mã người ký được chỉ định. | Có |
| 6 | Signing Turn ID | Mã lượt ký của người thực hiện. | Có |
| 7 | Decision | Quyết định đồng ý hoặc từ chối. | Có khi thực hiện quyết định |
| 8 | Required Fields | Các trường dữ liệu bắt buộc phục vụ ký. | Có |
| 9 | Decision Time | Thời điểm thực hiện quyết định. | Có |
| 10 | Signing Method | Phương thức ký được yêu cầu. | Theo cấu hình |
| 11 | Verification Level | Mức xác minh người ký. | Theo cấu hình |
| 12 | Idempotency Key | Khóa nhận diện yêu cầu để chống xử lý trùng. | Có đối với yêu cầu cần chống lặp |

Các tên tham số trên là tên logic phục vụ đặc tả, không khẳng định đó là tên field hoặc model đã tồn tại trong Odoo.

### 10.2. Dữ liệu đầu ra

| STT | Dữ liệu | Mô tả |
|---|---|---|
| 1 | Access Result | Kết quả kiểm tra quyền truy cập. |
| 2 | Validation Result | Kết quả kiểm tra điều kiện ký. |
| 3 | Decision Result | Kết quả đồng ý hoặc từ chối. |
| 4 | Signer Reference | Tham chiếu người thực hiện quyết định. |
| 5 | Document Version Reference | Tham chiếu phiên bản tài liệu. |
| 6 | Transaction Reference | Mã giao dịch bên ngoài nếu có. |
| 7 | Evidence Reference | Tham chiếu chứng cứ được lưu. |
| 8 | Processing Status | Trạng thái xử lý của lượt ký. |
| 9 | Error Information | Thông tin lỗi hoặc lý do không thể tiếp tục. |

### 10.3. Trạng thái xử lý đề xuất

Các trạng thái dưới đây là cách mô tả logic phục vụ tài liệu, chưa phải danh sách trạng thái thực tế đã được xác nhận trong Odoo.

| Trạng thái logic | Ý nghĩa |
|---|---|
| READY | Đủ điều kiện để người ký thực hiện quyết định. |
| BLOCKED | Không đủ điều kiện hoặc không đủ quyền. |
| ACCEPTED | Quyết định đồng ý đã được ghi nhận. |
| REJECTED | Quyết định từ chối đã được ghi nhận. |
| PENDING_VERIFICATION | Đang chờ xác minh kết quả giao dịch. |
| FAILED | Xử lý thất bại và chưa ghi nhận thành công. |

### 10.4. Trình tự kiểm tra dữ liệu

1. Kiểm tra quyền truy cập.
2. Kiểm tra danh tính người ký.
3. Kiểm tra lượt ký và điều kiện xác minh.
4. Kiểm tra phiên bản tài liệu.
5. Kiểm tra checksum.
6. Kiểm tra các trường bắt buộc.
7. Kiểm tra yêu cầu đã được xử lý trước đó hay chưa.
8. Tiếp nhận quyết định.
9. Thực hiện giao dịch theo phương thức đã xác nhận.
10. Lưu kết quả và chứng cứ.

## 11. Acceptance Criteria – Tiêu chí chấp nhận

Các tiêu chí dưới đây phân rã yêu cầu SIG-AC-03 và các điều kiện của SIG-RQ-CORE-03 thành các tình huống có thể kiểm thử.

| Mã | Tình huống kiểm thử | Kết quả mong đợi | Trạng thái |
|---|---|---|---|
| AC-03-01 | Người dùng không có quyền mở hồ sơ. | Hệ thống từ chối truy cập và không hiển thị nội dung tài liệu. | Chưa kiểm thử |
| AC-03-02 | Người ký đúng danh tính, đúng lượt và đủ xác minh. | Hệ thống cho phép tiếp tục quy trình. | Chưa kiểm thử |
| AC-03-03 | Người dùng khác hoặc người ký sai lượt thực hiện thao tác. | Hệ thống chặn quyết định ký. | Chưa kiểm thử |
| AC-03-04 | Checksum tài liệu thay đổi trước khi ký. | Hệ thống chặn ký trên phiên bản không hợp lệ. | Chưa kiểm thử |
| AC-03-05 | Hồ sơ thiếu trường bắt buộc. | Hệ thống thông báo dữ liệu thiếu và không thực hiện ký. | Chưa kiểm thử |
| AC-03-06 | Người ký lựa chọn đồng ý và giao dịch được xác nhận. | Quyết định được lưu với đúng người ký và phiên bản. | Chưa kiểm thử |
| AC-03-07 | Người ký lựa chọn từ chối. | Quyết định từ chối được ghi nhận và liên kết với đúng người ký, hồ sơ. | Chưa kiểm thử |
| AC-03-08 | Gửi lại cùng quyết định cho cùng token/lượt ký. | Chỉ ghi nhận một quyết định, không tạo bản ghi trùng. | Chưa kiểm thử |
| AC-03-09 | Nhà cung cấp trả kết quả chưa rõ. | Hệ thống giữ trạng thái chờ xác minh và không gửi lại giao dịch một cách mù quáng. | Chưa kiểm thử |
| AC-03-10 | Người dùng cố áp dụng quyết định lên phiên bản tài liệu khác. | Hệ thống từ chối thao tác. | Chưa kiểm thử |
| AC-03-11 | Người ký xem thông tin phương thức ký và mức xác minh. | Giao diện hiển thị rõ loại ký và mức xác minh, không tuyên bố sai về hiệu lực pháp lý. | Chưa kiểm thử |

### 11.1. Nguyên tắc đánh giá

Một tiêu chí chỉ được đánh dấu Pass khi có kết quả kiểm thử và bằng chứng tương ứng.

- Pass: Kết quả thực tế đáp ứng đầy đủ kết quả mong đợi.
- Fail: Kết quả thực tế không đáp ứng yêu cầu.
- Blocked: Chưa thể kiểm thử do thiếu điều kiện hoặc phụ thuộc.
- Not Run: Chưa thực hiện kiểm thử.

Việc mô tả một tiêu chí trong tài liệu không đồng nghĩa với việc chức năng đã được triển khai hoặc kiểm thử thành công.

## 12. Requirements Traceability Matrix – Ma trận truy vết yêu cầu

| Yêu cầu nguồn | Nội dung | Business Rule | Functional Requirement | Acceptance Criteria |
|---|---|---|---|---|
| SIG-BR-02 | Quyền truy cập hồ sơ | BR-01 | FR-03-01 | AC-03-01 |
| SIG-UR-03 | Người dùng xem hồ sơ và thực hiện quyết định | BR-01, BR-10 | FR-03-01, FR-03-04 | AC-03-01, AC-03-06, AC-03-07 |
| SIG-FR-03 | Xem và thực hiện quyết định ký | BR-02, BR-03 | FR-03-01 đến FR-03-08 | AC-03-02 đến AC-03-07 |
| SIG-MF-03 | Luồng xem và quyết định ký | BR-03, BR-04, BR-05, BR-06, BR-08 | FR-03-02 đến FR-03-10 | AC-03-02 đến AC-03-11 |
| SIG-AC-03 | Chống tạo hai lượt ký trùng | BR-07 | FR-03-09 | AC-03-08 |
| SIG-RQ-CORE-03 | Phiên bản, quyết định, trường bắt buộc và thời điểm | BR-02, BR-04, BR-06, BR-07, BR-09 | FR-03-04 đến FR-03-10 | AC-03-04 đến AC-03-10 |

### 12.1. Đánh giá mức độ bao phủ

- Các yêu cầu về quyền xem được liên kết với FR-03-01 và AC-03-01.
- Các yêu cầu về danh tính, lượt ký và xác minh được liên kết với FR-03-02, FR-03-03 và AC-03-02, AC-03-03.
- Các yêu cầu về tính toàn vẹn tài liệu được liên kết với FR-03-05 và AC-03-04, AC-03-10.
- Các yêu cầu về trường bắt buộc được liên kết với FR-03-06 và AC-03-05.
- Các yêu cầu về quyết định và lưu kết quả được liên kết với FR-03-04, FR-03-08 và AC-03-06, AC-03-07.
- Các yêu cầu về chống xử lý trùng được liên kết với FR-03-09 và AC-03-08.
- Các yêu cầu về kết quả nhà cung cấp chưa rõ được liên kết với FR-03-10 và AC-03-09.

Ma trận này giúp kiểm tra rằng mỗi yêu cầu nghiệp vụ quan trọng đều có chức năng tương ứng và tiêu chí nghiệm thu để đánh giá.

## 13. Giới hạn, giả định và lưu ý pháp lý

### 13.1. Giới hạn nền tảng

Tài liệu được xây dựng trên baseline Odoo 19 Community.

Theo bộ tài liệu dự án, ứng dụng Sign không có trong kho Odoo Community public đã kiểm tra. Nhóm có định hướng sử dụng ứng dụng Sign nếu edition cài đặt có hỗ trợ hoặc xây dựng phần custom riêng.

Model `erp.sign.review` là phương án được đề xuất trong tài liệu định hướng custom, chưa được xác nhận là model hoàn chỉnh đã triển khai.

Vì vậy, PMP-35 chỉ mô tả yêu cầu nghiệp vụ và logic xử lý. Tài liệu không khẳng định chức năng đã có sẵn hoặc đã chạy thành công trên Odoo.

### 13.2. Giới hạn về chính sách nghiệp vụ

Các nội dung sau cần được chủ nghiệp vụ xác nhận trước khi triển khai:

- Phương thức xác minh danh tính người ký.
- Mức xác minh tối thiểu.
- Thứ tự ký và điều kiện chuyển lượt.
- Thời hạn thực hiện quyết định.
- Điều kiện từ chối và thông tin lý do từ chối.
- Chính sách thu hồi và xử lý giao dịch đang diễn ra.
- Thời gian lưu trữ chứng cứ.
- Quyền của người khởi tạo, người ký và quản lý hồ sơ.
- Nhà cung cấp dịch vụ chữ ký số được sử dụng.

Không tự đặt các chính sách trên thành quy tắc mặc định khi chưa có phê duyệt G0.

### 13.3. Phân biệt hình thức ký

Cần phân biệt rõ quy trình ký điện tử nội bộ, thao tác xác nhận hoặc hình ảnh chữ ký với chữ ký số có chứng thư.

Một hình ảnh chữ ký hoặc thao tác xác nhận trên giao diện không mặc nhiên chứng minh đó là chữ ký số có chứng thư hoặc có hiệu lực pháp lý trong mọi trường hợp.

Hiệu lực pháp lý, phương thức xác minh, chứng thư và trách nhiệm của nhà cung cấp cần được xác nhận riêng theo yêu cầu của đơn vị và quy định áp dụng.

### 13.4. Nguyên tắc an toàn dữ liệu

- Không thay đổi file gốc khi hồ sơ đang trong quy trình ký.
- Nếu nội dung thay đổi, phải tạo hồ sơ hoặc phiên bản mới theo quy trình được phê duyệt.
- Không cho phép quyết định ký áp dụng nhầm sang phiên bản khác.
- Không lưu thông tin bí mật như mật khẩu, token hoặc khóa tích hợp trong nội dung báo cáo hay dữ liệu xuất.
- Kết quả AI chỉ hỗ trợ xem xét, không thay thế quyết định của người có thẩm quyền.

## 14. Kết luận

PMP-35 đã phân tích và đặc tả yêu cầu SIG-UR-03, tập trung vào chức năng xem hồ sơ và thực hiện quyết định ký SIG-FR-03.

Tài liệu đã xác định các tác nhân, quy tắc nghiệp vụ, điều kiện trước và sau, luồng xử lý chính, luồng ngoại lệ, yêu cầu chức năng, dữ liệu đầu vào và đầu ra, tiêu chí chấp nhận và ma trận truy vết yêu cầu.

Các nội dung được xây dựng nhằm bảo đảm quyết định ký được thực hiện đúng người, đúng lượt, đúng phiên bản tài liệu và có khả năng truy vết. Những tình huống sai quyền, sai lượt, thay đổi tài liệu, thiếu dữ liệu, gửi yêu cầu trùng hoặc chưa xác định được kết quả giao dịch đều có hướng xử lý rõ ràng.

Đây là tài liệu đặc tả phục vụ phân tích, thiết kế và kiểm thử. Việc triển khai chức năng, xác nhận chính sách G0 và kiểm thử thực tế thuộc các công việc tiếp theo của dự án.

## 15. Version và Change Log

| Phiên bản | Ngày | Người thực hiện | Nội dung thay đổi | Trạng thái |
|---|---|---|---|---|
| v0.1 | 21/12/2026 | Nguyễn Quốc Tuấn | Tạo cấu trúc tài liệu và xác định phạm vi SIG-UR-03. | Draft |
| v0.2 | 21/12/2026 | Nguyễn Quốc Tuấn | Bổ sung tác nhân, Business Rules, Main Flow, Exception Flow, Functional Requirements, Input/Output, AC, RTM và giới hạn nghiệp vụ. | Chờ review |

## 16. Checklist trước khi gửi Pull Request

- [ ] Đã kiểm tra tên task PMP-35 và mã yêu cầu SIG-UR-03.
- [ ] Đã có đầy đủ các phần từ mục 1 đến mục 16.
- [ ] Đã phân biệt mã nguồn SIG với mã phân rã nội bộ của PMP-35.
- [ ] Đã có bảng tác nhân và trách nhiệm.
- [ ] Đã có Business Rules và nguồn tham chiếu.
- [ ] Đã có Pre-condition và Post-condition.
- [ ] Đã có sơ đồ Mermaid SIG-MF-03.
- [ ] Đã có luồng ngoại lệ cho các trường hợp quan trọng.
- [ ] Đã có bảng Functional Requirements.
- [ ] Đã có Input, Output và tham số.
- [ ] Đã có Acceptance Criteria có kết quả mong đợi.
- [ ] Đã có Requirements Traceability Matrix.
- [ ] Đã ghi rõ các chính sách G0 chưa được xác nhận.
- [ ] Không tuyên bố đã lập trình hoặc kiểm thử thành công khi chưa thực hiện.
- [ ] Đã kiểm tra định dạng Markdown và các bảng.
- [ ] Đã cập nhật Version và Change Log.
- [ ] Đã tạo Pull Request để reviewer kiểm tra trước khi hoàn thành nhiệm vụ.

---

**Kết thúc tài liệu PMP-35 – Signing Decision.**
