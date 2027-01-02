# PMP-37 – SIG-UR-05: Đặc tả yêu cầu từ chối, hết hạn và thu hồi hồ sơ ký

| Thuộc tính | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-37 |
| Tên nhiệm vụ | Đặc tả yêu cầu từ chối, hết hạn và thu hồi hồ sơ ký |
| Dự án | Odoo 19 – Sign ERP – CNPM 2026 |
| Sprint | Sprint 2 |
| Người thực hiện | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Jira | https://dinhthanh413.atlassian.net/browse/PMP-37 |
| User Requirement | SIG-UR-05 |
| Business Requirement | SIG-BR-04 |
| Functional Requirement | SIG-FR-05 |
| Main Flow | SIG-MF-05 |
| Detailed Requirements | SIG-RQ-CORE-05 |
| Acceptance Criteria | SIG-AC-05 |
| Baseline nghiệp vụ | PMP-56 hiện hành trên main – DEC-01 đến DEC-13 (đối chiếu 31/12/2026) |
| Nền tảng kỹ thuật | Odoo 19 Community |
| Add-on dự kiến | `erp_sign_student` |
| Phiên bản tài liệu | v0.8 – Final review revisions |
| Ngày cập nhật | 01/01/2027 |
| Trạng thái | Draft for Review |
| Phạm vi | Đặc tả yêu cầu; không xác nhận chức năng đã triển khai hoặc kiểm thử runtime |

---

## 1. Mục tiêu

Tài liệu mô tả các yêu cầu nghiệp vụ và chức năng liên quan đến ba tình huống kết thúc hoặc dừng luồng ký:

- **Reject – Từ chối:** Người ký thực hiện quyền từ chối hồ sơ hoặc lượt ký được giao.
- **Expire – Hết hạn:** Lời mời hoặc hồ sơ ký hết thời hạn hiệu lực theo chính sách.
- **Revoke – Thu hồi:** Người có quyền chủ động hủy hồ sơ ký chưa hoàn tất.

Mục tiêu là bảo đảm hệ thống xử lý nhất quán ba tình huống trên, bảo toàn lịch sử, ngăn các lượt ký không còn hợp lệ và duy trì khả năng truy vết.

Tài liệu được cập nhật theo file PMP-56 hiện hành trên nhánh `main` (DEC-01 đến DEC-13). Đây là baseline phân tích và thiết kế PoC trên cơ sở thống nhất nội bộ nhóm, chưa thay thế phê duyệt chính thức của chủ nghiệp vụ. Các đề xuất bổ sung chưa được thống nhất tiếp tục giữ Pending; Gate G0 toàn dự án chưa Passed.

## 2. Phạm vi và ranh giới

### 2.1. Trong phạm vi

1. Xử lý từ chối của người ký.
2. Xử lý hết hạn lời mời và hết hạn hồ sơ ký.
3. Xử lý hủy hồ sơ Draft và thu hồi hồ sơ đã phát hành ở Waiting/Signing chưa hoàn tất.
4. Kiểm tra quyền của Requester, Signer, Manager và Administrator.
5. Bảo toàn các lượt đã ký và chặn các lượt chưa hoàn thành khi thu hồi.
6. Quản lý token, lời mời, phiên bản và snapshot tài liệu.
7. Ghi nhận lý do, tác nhân, thời điểm và sự kiện nghiệp vụ.
8. Xử lý yêu cầu đồng thời giữa ký, từ chối, hết hạn và thu hồi.
9. Xác định các điều kiện để hồ sơ được chuyển trạng thái kết thúc.
10. Xây dựng Acceptance Criteria và RTM phục vụ kiểm thử ở giai đoạn triển khai.

### 2.2. Ngoài phạm vi

- Chỉnh sửa hoặc xóa hồ sơ đã Completed.
- Thu hồi hồ sơ Completed.
- Quy trình phê duyệt Revoke nhiều cấp như một bước mặc định.
- Ký song song trong PoC.
- Tích hợp thực tế nhà cung cấp chữ ký số hoặc xác nhận giá trị pháp lý.
- Kiểm thử runtime Odoo trong nhiệm vụ đặc tả này.
- Chính sách lưu trữ chứng cứ dài hạn theo pháp luật.
- Tự động đưa ra quyết định nghiệp vụ bằng AI.

### 2.3. Quan hệ với các luồng khác

| Mã | Nội dung | Quan hệ |
|---|---|---|
| SIG-UR-01 | Chuẩn bị hồ sơ và tuyến ký | Cung cấp hồ sơ, phiên bản và tuyến ký |
| SIG-UR-02 | Phát hành lời mời và xác minh | Cung cấp lời mời, token và kết quả xác minh |
| SIG-UR-03 | Xem và thực hiện quyết định ký | Phát sinh quyết định ký hoặc từ chối |
| SIG-UR-04 | Hoàn thành tuyến và lưu chứng cứ | Nhận kết quả khi tuyến ký kết thúc |
| SIG-UR-05 | Từ chối, hết hạn và thu hồi | Phạm vi của tài liệu này |

## 3. Tác nhân và quyền hạn

### 3.1. Tác nhân

| Tác nhân | Vai trò |
|---|---|
| Requester | Người tạo hồ sơ, quản lý hồ sơ do mình tạo |
| Signer | Người được phân công một lượt ký cụ thể |
| Manager | Người quản lý trong phạm vi công ty hoặc hồ sơ được phân công |
| Administrator | Quản trị cấu hình kỹ thuật và hệ thống |
| System | Xử lý hết hạn, vô hiệu token, cập nhật trạng thái và ghi sự kiện |

PoC không có bước phê duyệt Revoke mặc định.

### 3.2. Ma trận quyền theo DEC-08

| Hành động | Requester | Signer | Manager | Administrator |
|---|---|---|---|---|
| Xem hồ sơ do mình tạo | Có | Không mặc nhiên | Trong phạm vi công ty hoặc được phân công | Theo quyền quản trị kỹ thuật; không mặc nhiên có quyền nghiệp vụ |
| Xem lượt ký được giao | Theo quyền quản lý hồ sơ | Có | Trong phạm vi công ty hoặc được phân công | Không mặc nhiên có quyền ký |
| Từ chối lượt ký của mình | Không | Có | Không ký thay người khác | Không |
| Hủy Draft hoặc Revoke Waiting/Signing | Có, nếu là người sở hữu | Không | Có, nếu được phân quyền | Không mặc nhiên |
| Xem lịch sử hồ sơ | Theo quyền quản lý | Phạm vi được giao | Trong phạm vi công ty hoặc được phân công | Theo quyền quản trị được cấp |
| Sửa cấu hình kỹ thuật | Không | Không | Theo phân quyền riêng | Có |
| Ký thay người khác | Không | Không | Không | Không |

Mọi quyền truy cập phải được kiểm tra phía máy chủ thông qua ACL, record rules và kiểm tra nghiệp vụ. Việc ẩn nút trên giao diện không thay thế kiểm soát quyền.

### 3.3. Nguyên tắc quyền

- Requester chỉ quản lý hồ sơ do mình tạo trong phạm vi được cấp quyền.
- Signer chỉ xem và thao tác lượt ký được giao.
- Manager chỉ quản lý hồ sơ trong phạm vi công ty hoặc được phân công.
- Administrator quản trị kỹ thuật nhưng không mặc nhiên có quyền ký thay.
- Không tác nhân nào được phép sửa hoặc xóa lịch sử quyết định đã ghi nhận.
- Không được sử dụng quyền quản trị kỹ thuật để vượt qua điều kiện ký thay người ký.

## 4. Điều kiện nghiệp vụ và quy tắc nền

### 4.1. Điều kiện chung

Một hồ sơ được xử lý từ chối, hết hạn hoặc thu hồi phải xác định được:

- Mã hồ sơ.
- Người khởi tạo.
- Danh sách người ký và thứ tự ký.
- Trạng thái hồ sơ.
- Trạng thái từng lượt ký.
- Phiên bản và checksum tài liệu.
- Thời hạn lời mời.
- Thời hạn hồ sơ ký.
- Token và trạng thái hiệu lực.
- Lịch sử quyết định đã phát sinh.

### 4.2. Thời hạn theo DEC-04

PoC áp dụng các giá trị mặc định:

| Loại thời hạn | Giá trị mặc định | Ý nghĩa |
|---|---:|---|
| Lời mời ký | 7 ngày, tối đa đến hạn hồ sơ | Thời gian hiệu lực của lời mời gửi cho người ký |
| Hồ sơ ký | 30 ngày kể từ khi phát hành | Thời gian hiệu lực của toàn bộ hồ sơ ký |
| OTP | 5 phút | Thời gian hiệu lực của một mã OTP |

Lời mời có hiệu lực tối đa đến hạn hồ sơ. Các giá trị cấu hình và việc gia hạn phải tuân thủ baseline PMP-56. Không tự ý kéo dài thời hạn vượt chính sách.

Ba loại thời hạn phải được quản lý độc lập:

- Lời mời hết hạn không đồng nghĩa hồ sơ đã hết hạn.
- OTP hết hạn không đồng nghĩa lời mời hoặc hồ sơ đã hết hạn.
- Hồ sơ hết hạn là điều kiện kết thúc hiệu lực của hồ sơ theo chính sách.
- Việc gia hạn chỉ thực hiện bởi tác nhân có quyền và phải ghi nhận lịch sử.

### 4.3. Quy tắc Revoke theo DEC-06

Requester sở hữu hồ sơ hoặc Manager được phân quyền có thể thực hiện hai thao tác riêng theo DEC-06:

- **Hủy nháp:** hồ sơ `Draft` được chuyển sang `Cancelled`; bắt buộc có lý do.
- **Thu hồi:** hồ sơ đã phát hành ở `Waiting` hoặc `Signing` được chuyển sang `Revoked`; bắt buộc có lý do. Các lượt đã ký được bảo toàn, các lượt còn lại bị chặn và người liên quan được thông báo.

Điều kiện chung:

1. Người thực hiện là Requester sở hữu hồ sơ hoặc Manager có quyền trong phạm vi được giao.
2. Hệ thống kiểm tra lại quyền, trạng thái và phiên bản trong cùng giao dịch trước khi ghi.
3. Người thực hiện phải nhập lý do.
4. Hủy nháp chỉ áp dụng với `Draft`; thu hồi áp dụng với `Waiting`/`Signing`.
5. Hồ sơ `Completed` không được thu hồi, sửa hoặc xóa. Nếu cần thay đổi, phải tạo hồ sơ mới và duy trì liên kết tham chiếu tới hồ sơ cũ.

### 4.4. Phân biệt Reject, Expire và Revoke

| Tình huống | Nguyên nhân | Tác nhân khởi phát | Kết quả |
|---|---|---|---|
| Reject | Người ký chủ động từ chối | Signer | Ghi nhận từ chối và kết thúc theo chính sách |
| Expire | Hết thời hạn lời mời hoặc hồ sơ | System | Chặn thao tác không còn hiệu lực và ghi nhận hết hạn |
| Revoke | Người có quyền chủ động hủy hồ sơ chưa hoàn tất | Requester hoặc Manager được phân quyền | Bảo toàn lượt đã ký, chặn lượt chưa hoàn thành |

Không được sử dụng ba trạng thái này thay thế cho nhau.

## 5. Mô hình trạng thái

### 5.1. Trạng thái hồ sơ

| Trạng thái | Ý nghĩa |
|---|---|
| Draft | Hồ sơ đang được chuẩn bị |
| Waiting | Hồ sơ đã phát hành và đang chờ xử lý |
| Signing | Hồ sơ đang trong quá trình ký |
| Completed | Tất cả lượt ký bắt buộc đã hoàn thành |
| Rejected | Có quyết định từ chối làm kết thúc luồng theo quy tắc |
| Expired | Hồ sơ hết thời hạn hiệu lực |
| Cancelled | Hồ sơ Draft được người có quyền hủy trước khi phát hành |
| Revoked | Hồ sơ đã phát hành được người có quyền thu hồi khi chưa hoàn tất |

Tên trạng thái là mô hình nghiệp vụ đề xuất cho PoC. Tên kỹ thuật cuối cùng cần được đối chiếu khi triển khai addon.

### 5.2. Trạng thái lượt ký

| Trạng thái | Ý nghĩa |
|---|---|
| Waiting | Chưa đến lượt xử lý |
| Ready | Đã đến lượt và đủ điều kiện thực hiện |
| Signed | Người ký đã hoàn thành lượt |
| Rejected | Người ký từ chối |
| Expired | Lượt ký hết hiệu lực |
| Revoked | Lượt chưa hoàn thành bị chặn do hồ sơ thu hồi |

PoC chỉ hỗ trợ tuyến ký tuần tự theo DEC-03. Không sử dụng nhánh song song hoặc nhiều người ký cùng lượt trong phạm vi PoC.

### 5.3. Quy tắc chuyển trạng thái

| Trạng thái hiện tại | Sự kiện | Điều kiện | Trạng thái đích |
|---|---|---|---|
| Draft | Phát hành | Hồ sơ hợp lệ | Waiting |
| Waiting | Ghi nhận chữ ký hợp lệ đầu tiên | Người ký đúng lượt, đã xác minh | Signing |
| Signing | Ký thành công | Lượt hợp lệ, đủ xác minh; chỉ khi tất cả lượt bắt buộc đã ký, file kết quả mới được lưu thành công và bộ chứng cứ liên kết đầy đủ | Signing hoặc Completed |
| Waiting/Signing | Từ chối | Người ký đúng lượt | Rejected |
| Waiting/Signing | Hết hạn hồ sơ | Đã đến/vượt thời điểm hết hạn hiệu lực thực tế hiện tại (`expires_at`), sau khi áp dụng gia hạn hợp lệ; chỉ kiểm tra khi hồ sơ còn Waiting/Signing | Expired |
| Draft | Hủy nháp | Requester sở hữu hoặc Manager được phân quyền, có lý do | Cancelled |
| Waiting/Signing | Thu hồi | Requester sở hữu hoặc Manager được phân quyền, có lý do, chưa Completed | Revoked |
| Completed | Yêu cầu Revoke | Không hợp lệ | Giữ nguyên Completed |
| Rejected/Expired/Revoked | Yêu cầu ký tiếp | Không hợp lệ | Giữ nguyên trạng thái kết thúc |

Khi thu hồi, trạng thái các lượt đã Signed không bị thay đổi. Các lượt Waiting hoặc Ready chưa hoàn thành được chuyển sang trạng thái không còn khả năng thực hiện theo mô hình triển khai.

### 5.4. Sơ đồ trạng thái hồ sơ

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Waiting: Phát hành
    Waiting --> Signing: Ghi nhận chữ ký hợp lệ đầu tiên
    Signing --> Completed: Đủ lượt bắt buộc + lưu file kết quả + lưu đủ chứng cứ
    Waiting --> Rejected: Từ chối
    Signing --> Rejected: Từ chối
    Waiting --> Expired: Đến hạn hiệu lực thực tế
    Signing --> Expired: Đến hạn hiệu lực thực tế
    Draft --> Cancelled: Hủy nháp
    Waiting --> Revoked: Thu hồi
    Signing --> Revoked: Thu hồi
    Completed --> [*]
    Rejected --> [*]
    Expired --> [*]
    Revoked --> [*]
```

Hồ sơ chỉ rời Draft, Waiting, Signing sang trạng thái kết thúc. `Completed` chỉ được ghi khi đủ lượt bắt buộc, file kết quả và bộ chứng cứ đã lưu thành công; nếu thiếu file/chứng cứ hoặc lưu thất bại, giữ `Signing`, không mở thêm lượt và không yêu cầu ký lại. `Expired` chỉ áp dụng cho `Waiting`/`Signing` khi đến hạn hiệu lực thực tế sau gia hạn hợp lệ. `Completed`, `Rejected`, `Expired`, `Revoked` và `Cancelled` không chuyển tiếp.

### 5.5. Chuẩn hóa tên trạng thái

Để đồng bộ với PMP-56 hiện hành, PMP-37 sử dụng `Waiting` cho hồ sơ đã phát hành và đang chờ quyết định đầu tiên; không dùng `Sent` như một trạng thái hồ sơ. Việc gửi lời mời là sự kiện phát hành, không tự làm đổi trạng thái ngoài quy tắc tại DEC-06. `Signing` chỉ bắt đầu khi ghi nhận chữ ký hợp lệ đầu tiên.
## 6. Business Rules

| Mã | Quy tắc |
|---|---|
| SIG-BRR-05-01 | Chỉ người ký được phân công mới có quyền từ chối lượt ký của mình. |
| SIG-BRR-05-02 | Quyết định từ chối phải gắn với hồ sơ, lượt ký, người thực hiện và thời điểm. |
| SIG-BRR-05-03 | Lời mời mặc định có hiệu lực 7 ngày theo DEC-04. |
| SIG-BRR-05-04 | Hồ sơ ký mặc định có hiệu lực 30 ngày kể từ khi phát hành theo DEC-04. |
| SIG-BRR-05-05 | OTP có hiệu lực 5 phút, tối đa 5 lần nhập sai và gửi lại cách nhau tối thiểu 60 giây. |
| SIG-BRR-05-06 | Lời mời, hồ sơ và OTP phải có thời hạn độc lập. |
| SIG-BRR-05-07 | Token cũ bị vô hiệu khi cấp token mới theo DEC-05. |
| SIG-BRR-05-08 | Chỉ Requester sở hữu hồ sơ hoặc Manager được phân quyền mới được hủy nháp hoặc thu hồi hồ sơ trong phạm vi DEC-06. |
| SIG-BRR-05-09 | Hủy nháp chỉ áp dụng với Draft; Revoke áp dụng với hồ sơ đã phát hành ở Waiting/Signing (PMP-37: Waiting/Signing), chưa Completed. |
| SIG-BRR-05-10 | Người thực hiện Revoke bắt buộc nhập lý do. |
| SIG-BRR-05-11 | Revoke phải bảo toàn các lượt đã ký, chặn các lượt còn lại và thông báo người liên quan. |
| SIG-BRR-05-12 | Hồ sơ Completed không được sửa hoặc xóa; thay đổi phải tạo hồ sơ mới. |
| SIG-BRR-05-13 | PoC chỉ hỗ trợ tuyến ký tuần tự theo DEC-03. |
| SIG-BRR-05-14 | Mọi thao tác phải kiểm tra quyền ở máy chủ theo DEC-08. |
| SIG-BRR-05-15 | Giao dịch hợp lệ commit đầu tiên quyết định trạng thái cuối cùng theo DEC-09. |
| SIG-BRR-05-16 | Hệ thống phải sử dụng transaction, khóa bản ghi hoặc version check và idempotency để bảo đảm nhất quán. |
| SIG-BRR-05-17 | Sự kiện Reject, Expire và Revoke phải được ghi nối tiếp vào lịch sử theo DEC-07. |
| SIG-BRR-05-18 | Ký ảnh OTP SMS/Email không được mô tả là chữ ký số theo DEC-01 và DEC-10. |
| SIG-BRR-05-19 | Thời hạn lưu chứng cứ pháp lý dài hạn nằm ngoài phạm vi PoC. |
| SIG-BRR-05-20 | AI không được tự thực hiện Reject, Expire hoặc Revoke thay người có thẩm quyền. |
| SIG-BRR-05-21 | Gia hạn chỉ do Requester hoặc Manager được phân quyền thực hiện trước khi hết hạn và phải ghi audit (DEC-04). |
| SIG-BRR-05-22 | Từ chối, hết hạn, thu hồi phải ghi nhận lý do; hết hạn do System ghi nguyên nhân (PMP-56 BRR-25). |
| SIG-BRR-05-23 | Kết quả từ chối, hết hạn, thu hồi phải được thông báo cho các bên liên quan. |

## 7. Main Flow – SIG-MF-05

### 7.1. Luồng chính Reject

**Tiền điều kiện**

- Hồ sơ ở trạng thái Waiting hoặc Signing.
- Người ký nội bộ: phải đăng nhập Odoo, có quyền thực hiện, đúng người được giao, đúng lượt `Ready` và đúng phiên bản tài liệu; khi Từ chối không yêu cầu OTP bổ sung.
- Người ký bên ngoài: phải sử dụng lời mời hợp lệ gắn đúng người, hồ sơ và phiên bản; kết quả xác minh OTP phải còn hiệu lực tại thời điểm Từ chối.
- Hồ sơ ở `Waiting` hoặc `Signing`; lượt ký đang được giao cho người thực hiện. Không cho phép thao tác nếu hồ sơ đã ở trạng thái kết thúc (`Completed`, `Rejected`, `Expired`, `Revoked` hoặc `Cancelled`).

**Luồng xử lý**

1. Signer mở hồ sơ được giao.
2. Hệ thống xác minh danh tính và quyền truy cập.
3. Hệ thống kiểm tra trạng thái hồ sơ và lượt ký.
4. Hệ thống hiển thị đúng tài liệu và phiên bản đã phát hành.
5. Signer chọn hành động từ chối.
6. Hệ thống bắt buộc người ký nhập lý do từ chối.
7. Signer xác nhận từ chối.
8. Hệ thống khóa hoặc kiểm tra lại bản ghi để tránh xung đột.
9. Hệ thống kiểm tra lại quyền, trạng thái, đúng người ký, đúng lượt và đúng phiên bản.
10. Với người ký bên ngoài, hệ thống kiểm tra lời mời và OTP còn hiệu lực; với người ký nội bộ, xác thực phiên đăng nhập Odoo và quyền nghiệp vụ, không yêu cầu OTP bổ sung.
11. Hệ thống ghi nhận quyết định Reject, người thực hiện, thời điểm và thông tin liên quan.
12. Hệ thống cập nhật trạng thái hồ sơ/lượt ký theo quy tắc.
13. Hệ thống vô hiệu token không còn hợp lệ và ghi lịch sử.
14. Hệ thống thông báo kết quả.

**Hậu điều kiện**

- Quyết định từ chối được ghi nhận.
- Lịch sử không bị ghi đè.
- Không cho phép gửi lại quyết định để tạo kết quả trùng.
- Các lượt tiếp theo không được tự động thực hiện khi hồ sơ đã kết thúc do từ chối.

### 7.2. Luồng chính Expire

**Tiền điều kiện**

- Lời mời hoặc hồ sơ đã được phát hành.
- Có thời điểm hết hạn được xác định theo baseline.
- Hệ thống có cơ chế kiểm tra thời hạn.

**Luồng xử lý**

1. System kiểm tra thời hạn lời mời và thời hạn hồ sơ.
2. System phân biệt thời hạn lời mời 7 ngày với thời hạn hồ sơ 30 ngày.
3. Nếu chỉ lời mời hết hạn, hệ thống chặn token/lời mời đó; hồ sơ vẫn ở trạng thái hiện tại nếu chưa đến hạn hồ sơ.
4. Nếu hồ sơ chưa hết hạn, việc hết hạn lời mời không tự động làm hồ sơ chuyển Expired.
5. Hệ thống lấy thời điểm hết hạn hiệu lực thực tế hiện tại (`expires_at`) sau khi áp dụng mọi gia hạn hợp lệ đã được ghi audit; không mặc định kết luận hết hạn chỉ vì đã qua 30 ngày tính từ ngày phát hành ban đầu nếu hồ sơ đã được gia hạn hợp lệ.
6. Chỉ khi thời điểm hiện tại đã đến/vượt `expires_at` và trạng thái hiện tại vẫn là `Waiting` hoặc `Signing`, hệ thống mới được chuyển hồ sơ sang `Expired`.
7. Các trạng thái terminal (`Completed`, `Rejected`, `Expired`, `Revoked`, `Cancelled`) không được chuyển tiếp hoặc ghi đè bởi tác vụ hết hạn.
8. Hệ thống ghi nhận sự kiện hết hạn và nguyên nhân.
9. Trong cùng giao dịch, hệ thống cập nhật `Expired`, vô hiệu lời mời/token liên quan và chặn các lượt chưa hoàn thành.
10. Chỉ sau khi giao dịch hợp lệ commit thành công, hệ thống xác nhận kết quả, ghi/hoàn tất thông báo cho các bên liên quan theo cơ chế idempotent.

**Hậu điều kiện**

- Lời mời hết hạn không thể tiếp tục được sử dụng.
- Hồ sơ hết hạn không thể tiếp tục ký.
- Các quyết định đã ghi nhận trước đó được bảo toàn.
- Hệ thống không tự chuyển hồ sơ Completed sang Expired.

### 7.3. Luồng chính Revoke

**Tiền điều kiện**

- Hồ sơ ở trạng thái Waiting hoặc Signing (tương ứng Waiting hoặc Signing trong PMP-56) và chưa Completed.
- Người thực hiện là Requester sở hữu hồ sơ hoặc Manager được phân quyền.
- Người thực hiện có lý do thu hồi.

**Luồng xử lý**

1. Requester sở hữu hồ sơ hoặc Manager được phân quyền mở hồ sơ cần thu hồi.
2. Hệ thống kiểm tra quyền quản lý hồ sơ theo DEC-08.
3. Hệ thống kiểm tra trạng thái hồ sơ.
4. Hệ thống chỉ cho phép Revoke nếu hồ sơ đã phát hành và đang ở Waiting/Signing (Waiting/Signing theo PMP-56), chưa Completed. Draft được xử lý bằng thao tác Hủy nháp riêng.
5. Người thực hiện chọn Revoke.
6. Hệ thống yêu cầu nhập lý do thu hồi.
7. Người thực hiện xác nhận thao tác.
8. Hệ thống khóa hoặc kiểm tra lại bản ghi để tránh xung đột.
9. Hệ thống kiểm tra lại quyền, trạng thái hiện tại, phiên bản và điều kiện cạnh tranh ngay trước khi commit.
10. Trong cùng transaction, hệ thống chuẩn bị ghi tác nhân, lý do, thời điểm thu hồi; bảo toàn lượt đã `Signed`; chặn lượt chưa hoàn thành; vô hiệu lời mời/token liên quan và ghi nối tiếp sự kiện.
11. Chỉ khi transaction hợp lệ commit thành công, trạng thái `Revoked` mới có hiệu lực; sau commit hệ thống mới xác nhận thành công và thông báo các bên liên quan đúng một lần.
12. Nếu transaction rollback hoặc chưa xác định kết quả commit, không thông báo thành công, không hiển thị `Revoked`; phải đối soát trạng thái trước khi thử lại để tránh sự kiện trùng.

**Hậu điều kiện**

- Chỉ sau commit thành công, hồ sơ mới được xem là `Revoked`.
- Lượt đã ký được giữ nguyên; các lượt còn lại bị chặn.
- Người liên quan được thông báo sau commit.
- Nếu rollback hoặc kết quả commit chưa xác định, không xác nhận thành công/`Revoked` trước khi đối soát.
- Hồ sơ Completed không bị sửa hoặc xóa.

### 7.4. Hủy hồ sơ nháp

**Tiền điều kiện:** Hồ sơ ở `Draft`; người thực hiện là Requester sở hữu hồ sơ hoặc Manager được phân quyền; có lý do hủy.

**Luồng xử lý:** Hệ thống kiểm tra quyền và trạng thái; yêu cầu nhập lý do; ghi nhận tác nhân, lý do và thời điểm trong lịch sử; chuyển hồ sơ sang `Cancelled`; thông báo người liên quan theo chính sách.

**Hậu điều kiện:** Hồ sơ `Cancelled`, không thể phát hành hoặc tiếp tục ký. Lịch sử hủy được bảo toàn.

### 7.5. Activity Diagram (swimlane)

```mermaid
flowchart TD
    S([Bắt đầu]) --> E{Sự kiện nào?}
    E -->|Reject| R1["Signer đúng lượt Ready, đã xác minh"]
    E -->|Expire| X1["System kiểm tra hạn lời mời và hạn hồ sơ riêng"]
    E -->|Revoke| V1["Requester sở hữu hoặc Manager được phân quyền"]
    E -->|Hủy nháp| D1["Requester sở hữu hoặc Manager được phân quyền"]
    D1 --> D2{"Draft và có lý do?"}
    D2 -->|Có| T["Ghi sự kiện và cập nhật trạng thái trong transaction"]
    D2 -->|Không| B["Chặn thao tác; không đổi dữ liệu"]
    R1 --> R2["Bắt buộc lý do; kiểm tra lại quyền, lượt, token và phiên bản"]
    X1 --> X2{"Đối tượng hết hạn?"}
    X2 -->|Chỉ lời mời| X3["Vô hiệu lời mời/token; giữ trạng thái hồ sơ"]
    X2 -->|Hồ sơ ký| X4["Kiểm tra Waiting/Signing và chưa kết thúc"]
    V1 --> V2["Bắt buộc lý do; chỉ Waiting/Signing chưa Completed"]
    R2 --> T
    X4 --> T
    V2 --> T
    X3 --> A["Ghi sự kiện hết hạn lời mời"]
    T --> C{"Commit thành công?"}
    C -->|Không| RB["Rollback; không báo thành công"]
    C -->|Có| N["Commit; ghi lịch sử; thông báo đúng một lần"]
    A --> N
    RB --> F([Kết thúc không thay đổi dữ liệu])
    B --> F
    N --> Z([Kết thúc])
```

Người dùng gửi yêu cầu; hệ thống khóa hồ sơ, kiểm tra quyền, trạng thái, phiên bản rồi ghi quyết định, lịch sử và vô hiệu token trong một giao dịch. Lỗi ghi thì rollback. Thông báo chỉ gửi sau khi commit. Hết hạn riêng lời mời không đổi trạng thái hồ sơ.

![Activity PMP-37](diagrams/PMP-37-SIG-UR-05.svg)

[File draw.io](diagrams/PMP-37-SIG-UR-05.drawio)

## 8. Alternative Flow và Exception Flow

### 8.1. Alternative Flow

| Mã | Tình huống | Xử lý |
|---|---|---|
| AF-05-01 | Người ký từ chối nhưng không nhập lý do | Yêu cầu bổ sung lý do; không ghi nhận quyết định |
| AF-05-02 | Lời mời hết hạn nhưng hồ sơ vẫn còn thời hạn | Chặn lời mời cũ; không tự động chuyển hồ sơ Expired |
| AF-05-03 | Requester hoặc Manager hủy hồ sơ nháp chưa phát hành | Chuyển Draft sang Cancelled nếu đúng quyền và có lý do; không gọi đây là Revoke. |
| AF-05-04 | Manager thu hồi hồ sơ đã phát hành trong phạm vi được phân công | Cho phép nếu hồ sơ ở Waiting/Signing (PMP-37: Waiting/Signing), chưa Completed và có lý do. |
| AF-05-05 | Hồ sơ có lượt đã ký trước khi Revoke | Giữ nguyên lượt đã ký, chặn lượt chưa hoàn thành |
| AF-05-06 | Cần thay đổi hồ sơ đã Completed | Không cho sửa; yêu cầu tạo hồ sơ mới và liên kết hồ sơ cũ |
| AF-05-07 | Cấp lại lời mời cho người ký | Vô hiệu token cũ và phát hành token mới theo DEC-05 |
| AF-05-08 | Người ký gửi lại cùng yêu cầu | Trả kết quả đã ghi nhận, không tạo quyết định mới |
| AF-05-09 | Gia hạn trước khi hết hạn | Kiểm tra quyền, cập nhật hạn, ghi audit; đã hết hạn thì từ chối gia hạn |

### 8.2. Exception Flow

| Mã | Tình huống | Xử lý |
|---|---|---|
| EX-05-01 | Người không có quyền yêu cầu Revoke | Từ chối thao tác và ghi nhận sự kiện truy cập không hợp lệ |
| EX-05-02 | Hồ sơ đã Completed | Chặn Revoke; giữ nguyên hồ sơ |
| EX-05-03 | Token không hợp lệ hoặc đã bị vô hiệu | Chặn thao tác |
| EX-05-04 | Hồ sơ đã hết hạn | Không cho tiếp tục ký hoặc Revoke như hồ sơ còn hiệu lực; xử lý theo trạng thái hiện tại |
| EX-05-05 | Hồ sơ đã Rejected hoặc Revoked | Không cho thực hiện quyết định mới |
| EX-05-06 | Hai yêu cầu ký và Revoke xảy ra đồng thời | Giao dịch hợp lệ commit đầu tiên quyết định trạng thái |
| EX-05-07 | Lỗi khi ghi lịch sử | Rollback giao dịch nghiệp vụ liên quan; không báo thành công |
| EX-05-08 | Không xác định được kết quả giao dịch | Giữ trạng thái chờ đối soát; không tự ý thực hiện lại gây trùng |
| EX-05-09 | Người dùng không cung cấp lý do Revoke | Không cho xác nhận thao tác |
| EX-05-10 | Token cũ được sử dụng sau khi cấp token mới | Chặn token cũ |
| EX-05-11 | Callback hoặc yêu cầu lặp | Xử lý idempotency, không tạo sự kiện nghiệp vụ trùng |
| EX-05-12 | Hồ sơ thay đổi phiên bản trong khi đang xử lý | Kiểm tra version/checksum và chặn thao tác không còn khớp |
| EX-05-13 | Nhập OTP sai đủ 5 lần hoặc OTP quá 5 phút | Không ghi nhận quyết định; yêu cầu xác minh lại theo chính sách |
| EX-05-14 | Yêu cầu gửi lại OTP trước 60 giây | Từ chối gửi lại, không tạo OTP mới |

Không đưa quy trình phê duyệt Revoke hoặc nhánh Revoke Completed vào luồng ngoại lệ của PoC. Hủy Draft và Revoke Waiting/Signing là hai thao tác riêng theo DEC-06.

## 9. Functional Requirements

| Mã | Functional Requirement | Mô tả |
|---|---|---|
| SIG-FR-05-01 | Xử lý Reject | Cho phép người ký đúng lượt thực hiện từ chối |
| SIG-FR-05-02 | Ghi nhận lý do | Lưu lý do từ chối hoặc thu hồi theo chính sách |
| SIG-FR-05-03 | Kiểm tra thời hạn lời mời | Xác định lời mời còn hiệu lực trong 7 ngày mặc định |
| SIG-FR-05-04 | Kiểm tra thời hạn hồ sơ | Xác định hồ sơ còn hiệu lực trong 30 ngày mặc định |
| SIG-FR-05-05 | Kiểm tra thời hạn OTP | OTP có hiệu lực 5 phút |
| SIG-FR-05-06 | Giới hạn thử OTP | Tối đa 5 lần nhập sai; gửi lại cách nhau tối thiểu 60 giây |
| SIG-FR-05-07 | Vô hiệu token cũ | Token cũ không còn sử dụng được khi cấp token mới |
| SIG-FR-05-08 | Kiểm tra quyền Revoke | Chỉ Requester hoặc Manager được phân quyền mới được thu hồi |
| SIG-FR-05-09 | Kiểm tra trạng thái Revoke | Chỉ cho phép thu hồi hồ sơ đã phát hành ở Waiting/Signing (PMP-37: Waiting/Signing) chưa Completed |
| SIG-FR-05-10 | Bắt buộc lý do Revoke | Yêu cầu lý do trước khi xác nhận |
| SIG-FR-05-11 | Bảo toàn lượt đã ký | Không sửa hoặc xóa lượt Signed |
| SIG-FR-05-12 | Chặn lượt chưa hoàn thành | Không cho các lượt chưa hoàn thành tiếp tục ký sau Revoke |
| SIG-FR-05-13 | Bảo vệ hồ sơ Completed | Không cho sửa hoặc xóa hồ sơ Completed |
| SIG-FR-05-14 | Ghi lịch sử | Lưu tác nhân, hành động, lý do và thời điểm |
| SIG-FR-05-15 | Vô hiệu lời mời và token | Chặn sử dụng lời mời/token sau khi hồ sơ kết thúc hoặc bị thu hồi |
| SIG-FR-05-16 | Xử lý đồng thời | Giao dịch commit đầu tiên hợp lệ quyết định trạng thái |
| SIG-FR-05-17 | Idempotency | Ngăn yêu cầu hoặc callback lặp tạo kết quả trùng |
| SIG-FR-05-18 | Kiểm soát quyền server-side | Kiểm tra ACL, record rules và quyền nghiệp vụ |
| SIG-FR-05-19 | Hỗ trợ ký tuần tự | Chỉ mở lượt kế tiếp khi lượt trước hoàn thành hợp lệ |
| SIG-FR-05-20 | Thông báo kết quả | Thông báo Reject, Expire và Revoke cho các bên liên quan |
| SIG-FR-05-21 | Liên kết hồ sơ thay thế | Hồ sơ mới có thể tham chiếu hồ sơ cũ nhưng không ghi đè lịch sử |
| SIG-FR-05-22 | Phân biệt phương thức ký | Hiển thị rõ ký ảnh OTP, không gọi là chữ ký số |
| SIG-FR-05-23 | Gia hạn | Người có quyền gia hạn lời mời hoặc hồ sơ trước khi hết hạn, có audit |
| SIG-FR-05-24 | Chặn AI quyết định | Tác vụ AI không được từ chối, thu hồi, làm hết hạn hoặc đổi trạng thái |

## 10. Lời mời, token và OTP

### 10.1. Thời hạn lời mời

- Lời mời mặc định có hiệu lực 7 ngày và không kéo dài quá thời hạn hồ sơ.
- Thời điểm hết hạn được tính từ thời điểm phát hành lời mời.
- Lời mời hết hạn không được dùng để tiếp tục xác minh hoặc ký.
- Việc cấp lại lời mời phải kiểm tra quyền và ghi lịch sử.
- Khi cấp token mới, token cũ phải bị vô hiệu.

### 10.2. Quy tắc token

Mỗi token phải gắn với đúng hồ sơ, người ký và lời mời tương ứng.

Token phải được kiểm tra:

- Tính hợp lệ.
- Thời hạn.
- Trạng thái sử dụng.
- Trạng thái vô hiệu.
- Quan hệ với người ký.
- Quan hệ với hồ sơ và phiên bản.

Không ghi giá trị secret của token vào log hoặc bộ chứng cứ hiển thị cho người dùng.

### 10.3. Chính sách OTP theo DEC-02 và DEC-04

| Thuộc tính | Chính sách PoC |
|---|---|
| Phương thức | OTP qua SMS hoặc Email |
| Thời hạn OTP | 5 phút |
| Số lần nhập sai tối đa | 5 lần |
| Khoảng cách gửi lại | Tối thiểu 60 giây |
| Khi vượt số lần sai | Khóa hoặc yêu cầu quy trình xác minh lại theo chính sách triển khai |
| Khi gửi OTP mới | Mã OTP cũ không còn được sử dụng theo cơ chế triển khai |

OTP SMS và OTP Email phải được kiểm thử riêng ở giai đoạn triển khai. Không gộp hai kênh thành một trường hợp kiểm thử duy nhất.

PMP-56 hiện hành còn nêu đề xuất bổ sung giới hạn gửi lại tối đa 3 lần trong 15 phút và giới hạn nhập sai cộng dồn 5 lần trong 15 phút. Đây là đề xuất chưa được thống nhất, tiếp tục Pending; không coi là ngưỡng đã chốt hoặc đưa vào AC hiện tại.

### 10.4. Phân biệt thời hạn

| Loại | Giá trị | Phạm vi |
|---|---:|---|
| Lời mời | 7 ngày, tối đa đến hạn hồ sơ | Liên kết mời người ký |
| Hồ sơ | 30 ngày | Toàn bộ hồ sơ kể từ khi phát hành |
| OTP | 5 phút | Một mã xác minh |

Không dùng thời hạn OTP để kết luận lời mời hoặc hồ sơ đã hết hạn.

## 11. Phương thức ký và ranh giới pháp lý

### 11.1. Phương thức PoC

Theo DEC-01 và DEC-10 của PMP-56 hiện hành trên `main`, PoC sử dụng phương thức ký ảnh có xác thực OTP qua:

- SMS OTP.
- Email OTP.

Hai kênh phải được kiểm thử riêng trong giai đoạn triển khai.

### 11.2. Phân biệt với chữ ký số

Ký ảnh có xác thực OTP không được gọi là chữ ký số nếu không có căn cứ về chứng thư số và quy trình ký số tương ứng.

Tài liệu không tuyên bố:

- Chữ ký ảnh OTP là chữ ký số.
- Hệ thống đã được chứng nhận.
- Chữ ký có giá trị pháp lý trong mọi trường hợp.
- Hệ thống đã tích hợp nhà cung cấp chữ ký số.

Việc xác nhận giá trị pháp lý, loại hồ sơ được phép sử dụng và trách nhiệm của nhà cung cấp nằm ngoài phạm vi PoC.

### 11.3. Ranh giới xử lý

- Người ký chịu trách nhiệm quyết định ký hoặc từ chối.
- Hệ thống ghi nhận quyết định và thông tin xác minh.
- AI không tự ký hoặc từ chối.
- Administrator không mặc nhiên ký thay.
- Nhà cung cấp bên ngoài chỉ được tích hợp khi có quyết định và căn cứ phù hợp.

## 12. Phiên bản, snapshot và quyền truy cập

### 12.1. Phiên bản và snapshot

Hồ sơ ký phải gắn với phiên bản tài liệu tại thời điểm phát hành.

Thông tin cần quản lý:

- Mã hồ sơ.
- Mã tài liệu nguồn.
- Phiên bản tài liệu.
- Snapshot phát hành.
- Checksum.
- Danh sách người ký.
- Thời điểm phát hành.
- Thời điểm hết hạn.
- Lịch sử thay đổi trạng thái.

Không thay thế file gốc hoặc ghi đè phiên bản đã phát hành.

Nếu cần thay đổi tài liệu sau khi phát hành, phải thực hiện theo quy tắc tạo hồ sơ mới và duy trì liên kết với hồ sơ trước.

### 12.2. Quyền Requester và Signer

- Requester quản lý hồ sơ do mình tạo trong phạm vi được cấp.
- Signer chỉ xem tài liệu và thao tác lượt được giao.
- Signer không được xem hoặc thao tác lượt của người khác nếu không có quyền riêng.
- Người ký không thể ký thay hoặc từ chối thay người khác.

### 12.3. Quyền Manager và Administrator

- Manager được quản lý hồ sơ trong phạm vi công ty hoặc được phân công.
- Manager được hủy Draft hoặc Revoke hồ sơ Waiting/Signing trong phạm vi được phân quyền và có lý do.
- Administrator quản trị cấu hình kỹ thuật.
- Administrator không mặc nhiên có quyền ký thay, từ chối thay hoặc thu hồi hồ sơ ngoài phạm vi được cấp.

### 12.4. Kiểm soát ở máy chủ

Các thao tác truy cập và thay đổi phải được kiểm tra ở server-side, bao gồm:

- Giao diện.
- API/RPC.
- URL trực tiếp.
- Tải xuống và xuất dữ liệu.
- Tác vụ nền.
- Callback tích hợp.

Yêu cầu kiểm thử ACL/record rules là điều kiện kỹ thuật ở nhiệm vụ triển khai, không phải kết quả đã được kiểm chứng trong tài liệu này.

## 13. Lịch sử và xử lý đồng thời

### 13.1. Lịch sử nghiệp vụ

Các sự kiện cần ghi nhận:

| Sự kiện | Thông tin tối thiểu |
|---|---|
| Reject | Người từ chối, lượt ký, lý do, thời điểm |
| Expire | Đối tượng hết hạn, thời điểm hết hạn, thời điểm xử lý |
| Revoke | Người thu hồi, lý do, thời điểm, trạng thái trước và sau |
| Token Reissue | Người yêu cầu, thời điểm, token cũ bị vô hiệu và token mới |
| OTP | Kênh gửi, thời điểm, kết quả xác minh; không ghi mã OTP rõ |
| Conflict | Các giao dịch liên quan và kết quả xử lý |

Lịch sử phải ghi nối tiếp, không sửa hoặc xóa sự kiện đã ghi nhận.

### 13.2. Quy tắc đồng thời theo DEC-09

Giao dịch hợp lệ commit đầu tiên quyết định trạng thái cuối cùng.

Ví dụ:

- Nếu một lượt ký commit trước và hồ sơ vẫn ở Signing, yêu cầu Revoke đến sau vẫn có thể hợp lệ theo DEC-06; giữ nguyên lượt đã ký và chặn các lượt còn lại.
- Nếu lượt ký làm hồ sơ Completed, yêu cầu Revoke đến sau bị chặn.
- Nếu Revoke hợp lệ commit trước, yêu cầu ký đến sau bị chặn; mọi dữ liệu và lịch sử đã ghi nhận trước đó được bảo toàn.
- Nếu Expire được ghi nhận trước, thao tác ký không còn hợp lệ phải bị từ chối.
- Hai yêu cầu Reject giống nhau không được tạo hai quyết định độc lập.

### 13.3. Yêu cầu thiết kế kỹ thuật

Thiết kế triển khai phải xem xét:

- Database transaction.
- Khóa bản ghi hoặc cơ chế version check.
- Kiểm tra trạng thái trước khi ghi.
- Idempotency key.
- Ràng buộc duy nhất cho quyết định trên một lượt ký.
- Cơ chế đối soát khi kết quả giao dịch chưa xác định.

Chính sách xử lý đồng thời thuộc baseline phân tích/thiết kế PoC theo thống nhất nội bộ nhóm. Tuy nhiên, race condition thực tế chưa được kiểm chứng trong tài liệu đặc tả này và phải được kiểm thử ở giai đoạn triển khai.

## 14. Lưu trữ chứng cứ và ranh giới Native/Custom/AI

### 14.1. Bộ chứng cứ

Bộ chứng cứ PoC cần có khả năng truy vết:

- Hồ sơ và phiên bản tài liệu.
- Snapshot/checksum.
- Người khởi tạo và người ký.
- Lượt ký.
- Phương thức ký.
- Kênh xác minh OTP.
- Kết quả xác minh.
- Quyết định Reject, Expire hoặc Revoke.
- Lý do và thời điểm.
- Lịch sử thay đổi trạng thái.

Theo DEC-07, chứng cứ được ghi nối tiếp. Không ghi đè hoặc xóa các sự kiện đã phát sinh.

Checksum tài liệu dùng SHA-256 và thời điểm ghi theo UTC (DEC-07, DEC-11).

### 14.2. Thời hạn lưu trữ

Thời hạn lưu trữ pháp lý dài hạn nằm ngoài phạm vi PoC. Tài liệu không tự đặt thời hạn lưu pháp lý khi chưa có căn cứ.

Trong PoC, cần bảo đảm dữ liệu và lịch sử đủ phục vụ kiểm tra, truy vết và kiểm thử trong phạm vi đồ án.

### 14.3. Phân loại Native/Custom/AI

| Thành phần | Phân loại | Ghi chú |
|---|---|---|
| Odoo ORM, transaction | Native framework | Tận dụng nền tảng Odoo |
| User, group, ACL, record rules | Native framework | Phải cấu hình và kiểm thử |
| Attachment | Native framework | Cần kiểm tra quyền và liên kết file |
| Hồ sơ ký | Custom | Dự kiến trong `erp_sign_student` |
| Trạng thái Reject/Expire/Revoke | Custom | Quy tắc nghiệp vụ riêng |
| Quản lý lượt ký tuần tự | Custom | Theo DEC-03 |
| Token và lời mời | Custom/tích hợp | Theo DEC-02, DEC-04, DEC-05 |
| OTP SMS/Email | Tích hợp hoặc mô phỏng theo phạm vi PoC | Phải phân biệt hai kênh |
| Bộ chứng cứ nghiệp vụ | Custom | Ghi nối tiếp |
| AI | Không có quyền quyết định | Chỉ hỗ trợ trong ranh giới AI đã được duyệt |

Không kết luận một chức năng Native đã có sẵn trong Odoo 19 Community nếu chưa có bằng chứng Fit-Gap tương ứng.

## 15. Đối chiếu chính sách G0 theo PMP-56 hiện hành

### 15.1. Nguyên tắc trạng thái

PMP-56 hiện hành trên `main` sử dụng DEC-01 đến DEC-13 làm baseline phân tích và thiết kế PoC trên cơ sở thống nhất nội bộ nhóm. Baseline này chưa thay thế phê duyệt chính thức của chủ nghiệp vụ; Gate G0 toàn dự án chưa Passed.

Cần phân biệt:

- **Baseline nội bộ cho phân tích/thiết kế PoC:** dùng làm căn cứ thống nhất trong phạm vi đồ án, không đồng nghĩa đã được chủ nghiệp vụ/pháp lý phê duyệt.
- **Đề xuất Pending:** các đề xuất bổ sung sau review chưa được thống nhất, tiếp tục giữ Pending.
- **Kiểm chứng kỹ thuật chưa thực hiện:** các điều kiện runtime, ACL/record rules, OTP, transaction và race condition phải được kiểm thử ở nhiệm vụ triển khai; không được suy ra kết quả Pass từ tài liệu đặc tả.

### 15.2. Đối chiếu DEC-01 đến DEC-13

| DEC | Nội dung theo PMP-56 hiện hành | Áp dụng trong PMP-37 | Trạng thái |
|---|---|---|---|
| DEC-01 | Phương thức ký ảnh có xác thực OTP SMS hoặc Email; phân biệt với chữ ký số | Reject/Expire/Revoke không làm thay đổi bản chất phương thức ký; ghi rõ phương thức trong lịch sử | Baseline nội bộ PoC |
| DEC-02 | Mức xác minh người ký theo chính sách PoC | Chỉ người ký đủ điều kiện xác minh mới được thao tác lượt ký; OTP có giới hạn | Baseline nội bộ PoC |
| DEC-03 | PoC chỉ hỗ trợ ký tuần tự | Loại bỏ nhánh ký song song và giả định nhiều người ký cùng lượt | Baseline nội bộ PoC |
| DEC-04 | Hồ sơ ký 30 ngày từ lúc phát hành; lời mời 7 ngày tối đa đến hạn hồ sơ; OTP 5 phút; tối đa 5 lần nhập sai và gửi lại cách nhau ít nhất 60 giây | Phân biệt ba thời hạn; giữ riêng các đề xuất giới hạn bổ sung chưa được thống nhất ở trạng thái Pending | Baseline nội bộ PoC |
| DEC-05 | Cấp lại lời mời/token phải vô hiệu token cũ; hồ sơ thay đổi phải theo quy tắc phiên bản mới | Không cho token cũ tiếp tục sử dụng; không ghi đè hồ sơ gốc | Baseline nội bộ PoC |
| DEC-06 | Hủy Draft thành Cancelled; thu hồi Waiting/Signing thành Revoked bởi người khởi tạo sở hữu hoặc Manager được phân quyền, có lý do; bảo toàn lượt đã ký, chặn lượt còn lại và thông báo; Completed không được thu hồi | Tách Hủy nháp khỏi Revoke; cho phép Revoke khi Signing còn hiệu lực, không Revoke Completed | Baseline nội bộ PoC |
| DEC-07 | Bộ chứng cứ ghi nối tiếp; thời hạn lưu pháp lý dài hạn ngoài PoC | Ghi sự kiện Reject/Expire/Revoke và bảo toàn lịch sử | Baseline nội bộ PoC |
| DEC-08 | Ma trận quyền Requester, Signer, Manager, Administrator | Thay owner-only bằng ma trận quyền tại Mục 3 và Mục 12 | Baseline nội bộ PoC |
| DEC-09 | Giao dịch hợp lệ commit đầu tiên quyết định trạng thái; thiết kế transaction/lock/version check/idempotency | Đồng bộ xử lý race giữa ký, Reject, Expire và Revoke | Baseline nội bộ PoC |
| DEC-10 | Giới hạn pháp lý và nhà cung cấp; không tuyên bố chứng nhận khi chưa có căn cứ | Không gọi ký ảnh OTP là chữ ký số; không tuyên bố giá trị pháp lý | Baseline nội bộ PoC |
| DEC-11 | Phạm vi Odoo Community và phân loại Native/Custom theo Fit-Gap | Giữ ranh giới đặc tả và triển khai; không khẳng định module hoặc chức năng runtime chưa kiểm chứng | Baseline nội bộ PoC |
| DEC-12 | Chính sách AI-01 | AI không tự thực hiện quyết định nghiệp vụ trong luồng UR-05 | Baseline nội bộ PoC |
| DEC-13 | Chính sách AI-02 và playbook | AI không tự từ chối, thu hồi hoặc thay đổi trạng thái hồ sơ | Baseline nội bộ PoC |

Lưu ý: DEC-11 chọn custom addon, không dùng OCA sign_oca làm dependency baseline. DEC-12 và DEC-13 hiện No-Go cho huấn luyện model.

### 15.3. Điều kiện chưa được xem là hoàn tất

Dù DEC-01 đến DEC-13 được dùng làm baseline nội bộ cho phân tích/thiết kế PoC, những nội dung sau vẫn cần thực hiện ở nhiệm vụ triển khai:

- Kiểm thử OTP SMS và Email riêng.
- Kiểm thử thời hạn lời mời, hồ sơ và OTP.
- Kiểm thử vô hiệu token cũ.
- Kiểm thử ACL/record rules ở máy chủ.
- Kiểm thử giao dịch ký và Revoke đồng thời.
- Kiểm thử idempotency và callback lặp.
- Kiểm thử bảo toàn lịch sử và chứng cứ.
- Kiểm thử các chuyển trạng thái thực tế trên Odoo.

Các nội dung này là điều kiện kiểm chứng kỹ thuật, không phải kết quả đã kiểm chứng. Các đề xuất bổ sung chưa được thống nhất trong PMP-56 vẫn phải giữ Pending; Gate G0 toàn dự án chưa Passed.

## 16. Acceptance Criteria – SIG-AC-05

Các tiêu chí dưới đây là nội dung chấp nhận nghiệp vụ cho UR-05. Việc có tiêu chí không đồng nghĩa đã thực hiện kiểm thử.

### 16.1. Reject

| Mã | Tiêu chí chấp nhận |
|---|---|
| AC-05-01 | Chỉ Signer được phân công mới được từ chối lượt ký của mình. |
| AC-05-02 | Người không có quyền không thể từ chối thay người ký. |
| AC-05-03 | Người ký chỉ được từ chối khi hồ sơ và lượt ký còn hợp lệ. |
| AC-05-04 | Hệ thống ghi nhận người từ chối và thời điểm từ chối. |
| AC-05-05 | Không có lý do thì không ghi nhận từ chối; có lý do thì lý do được lưu. |
| AC-05-06 | Hồ sơ được cập nhật trạng thái phù hợp sau khi từ chối. |
| AC-05-07 | Các lượt ký tiếp theo không được tiếp tục khi luồng đã kết thúc do từ chối. |
| AC-05-08 | Yêu cầu từ chối lặp không tạo nhiều quyết định nghiệp vụ. |

### 16.2. Expire

| Mã | Tiêu chí chấp nhận |
|---|---|
| AC-05-09 | Lời mời có thời hạn mặc định 7 ngày, không vượt quá hạn hồ sơ theo DEC-04. |
| AC-05-10 | Hồ sơ ký có thời hạn mặc định 30 ngày kể từ khi phát hành. |
| AC-05-11 | OTP có hiệu lực 5 phút. |
| AC-05-12 | Hệ thống giới hạn tối đa 5 lần nhập OTP sai. |
| AC-05-13 | Hệ thống giới hạn gửi lại OTP tối thiểu 60 giây giữa hai lần gửi. |
| AC-05-14 | Hệ thống phân biệt thời hạn lời mời, hồ sơ và OTP. |
| AC-05-15 | Lời mời hết hạn không tự động làm hồ sơ hết hạn nếu hồ sơ còn hiệu lực. |
| AC-05-16 | Hồ sơ hết hạn không thể tiếp tục ký. |
| AC-05-17 | Hồ sơ Completed không bị chuyển thành Expired. |
| AC-05-18 | Hệ thống ghi nhận thời điểm và nguyên nhân hết hạn. |

### 16.3. Tuyến ký tuần tự

| Mã | Tiêu chí chấp nhận |
|---|---|
| AC-05-19 | PoC chỉ hỗ trợ tuyến ký tuần tự; lượt tiếp theo chỉ được mở khi lượt trước hoàn thành hợp lệ. |

### 16.4. Revoke

| Mã | Tiêu chí chấp nhận |
|---|---|
| AC-05-20 | Requester sở hữu hồ sơ được hủy Draft hoặc Revoke hồ sơ đã phát hành ở Waiting/Signing (Waiting/Signing theo PMP-56) khi chưa Completed và có lý do. |
| AC-05-21 | Manager được hủy Draft hoặc Revoke hồ sơ Waiting/Signing chưa Completed trong phạm vi công ty hoặc được phân công khi có quyền và có lý do. |
| AC-05-22 | Signer không được tự thu hồi hồ sơ nếu không có quyền quản lý tương ứng. |
| AC-05-23 | Administrator không mặc nhiên có quyền Revoke thay Requester hoặc Manager. |
| AC-05-24 | Hệ thống yêu cầu nhập lý do trước khi xác nhận Revoke. |
| AC-05-25 | Hệ thống chặn Revoke nếu hồ sơ đã Completed; không áp dụng thao tác Revoke để thay thế hủy nháp Draft. |
| AC-05-26 | Khi Revoke, các lượt đã Signed được bảo toàn. |
| AC-05-27 | Khi Revoke, các lượt chưa hoàn thành bị chặn và không thể tiếp tục ký. |
| AC-05-28 | Token và lời mời liên quan bị vô hiệu theo chính sách. |
| AC-05-29 | Hệ thống ghi nhận tác nhân, lý do và thời điểm Revoke. |
| AC-05-30 | Revoke chỉ có hiệu lực sau khi giao dịch hợp lệ đã commit thành công; trước commit không thông báo thành công hoặc hiển thị trạng thái Revoked. |
| AC-05-31 | Hồ sơ Completed không được sửa hoặc xóa; thay đổi phải tạo hồ sơ mới. |

### 16.5. Token, phiên bản và quyền

| Mã | Tiêu chí chấp nhận |
|---|---|
| AC-05-32 | Token cũ bị vô hiệu khi cấp token mới. |
| AC-05-33 | Token hết hạn hoặc bị vô hiệu không thể thực hiện thao tác. |
| AC-05-34 | Quyết định phải gắn với đúng hồ sơ và phiên bản tài liệu. |
| AC-05-35 | Người dùng không có quyền bị chặn ở server-side, kể cả khi truy cập trực tiếp URL/API. |

### 16.6. Đồng thời, lịch sử và chứng cứ

| Mã | Tiêu chí chấp nhận |
|---|---|
| AC-05-36 | Khi ký và Revoke xảy ra đồng thời, giao dịch hợp lệ commit đầu tiên quyết định trạng thái; nếu ký commit trước nhưng hồ sơ vẫn Signing, Revoke hợp lệ vẫn bảo toàn lượt đã ký và chặn lượt còn lại; nếu hồ sơ Completed thì Revoke bị chặn. |
| AC-05-37 | Yêu cầu lặp không tạo quyết định hoặc sự kiện nghiệp vụ trùng. |
| AC-05-38 | Sự kiện Reject, Expire và Revoke được ghi nối tiếp và không bị ghi đè. |
| AC-05-39 | Khi giao dịch lỗi hoặc chưa xác định kết quả, hệ thống không báo thành công khi chưa có căn cứ xác nhận. |

### 16.7. Gia hạn, ranh giới và thông báo

| Mã | Tiêu chí chấp nhận |
|---|---|
| AC-05-40 | Người có quyền gia hạn trước hạn thì hạn mới được lưu kèm audit; sau hạn hoặc không có quyền thì bị chặn. |
| AC-05-41 | Giao diện, lịch sử và bộ chứng cứ ghi là ký ảnh có xác thực OTP, không ghi là chữ ký số. |
| AC-05-42 | Yêu cầu từ tác vụ AI để từ chối, thu hồi hoặc đổi trạng thái bị chặn; hồ sơ không đổi. |
| AC-05-43 | Sau từ chối, hết hạn, thu hồi, các bên liên quan được thông báo đúng một lần cho mỗi sự kiện. |
| AC-05-44 | Hồ sơ thay thế liên kết tới hồ sơ cũ và không ghi đè lịch sử hồ sơ cũ. |

**Lưu ý về kiểm thử:** AC-05-01 đến AC-05-44 chưa được kiểm thử. Không đánh dấu Pass chỉ dựa trên đặc tả.

---

## 17. Requirements Traceability Matrix – RTM

| Business Rule | FR | MF/AF/EX (mục) | AC | DEC | Kiểm soát |
|---|---|---|---|---|---|
| BRR-05-01, 02 | FR-05-01, 02 | 7.1, AF-05-01, AF-05-08, EX-05-05 | AC-05-01, 02, 03, 04, 05, 06, 07, 08 | DEC-02, DEC-07 | SEC-05-01 |
| BRR-05-03, 04 | FR-05-03, 04 | 7.2, AF-05-02, EX-05-04 | AC-05-09, 10, 14, 15, 16, 17, 18 | DEC-04 | SEC-05-02 |
| BRR-05-05, 06 | FR-05-05, 06 | 10.3, EX-05-13, EX-05-14 | AC-05-11, 12, 13, 14 | DEC-02, DEC-04 | SEC-05-03 |
| BRR-05-07 | FR-05-07, 15 | AF-05-07, EX-05-03, EX-05-10 | AC-05-28, 32, 33 | DEC-05 | SEC-05-04 |
| BRR-05-08, 09 | FR-05-08, 09 | 7.3, AF-05-03, AF-05-04, EX-05-01, EX-05-02 | AC-05-20, 21, 22, 23, 25, 30 | DEC-06, DEC-08 | SEC-05-05 |
| BRR-05-10 | FR-05-10 | 7.3, EX-05-09 | AC-05-24, 29 | DEC-06 | SEC-05-06 |
| BRR-05-11, 12 | FR-05-11, 12, 13, 21 | AF-05-05, AF-05-06 | AC-05-26, 27, 31, 44 | DEC-06, DEC-07 | SEC-05-07 |
| BRR-05-13 | FR-05-19 | 5.3 | AC-05-19 | DEC-03 | SEC-05-08 |
| BRR-05-14 | FR-05-18 | EX-05-01 | AC-05-34, 35 | DEC-08 | SEC-05-09 |
| BRR-05-15, 16 | FR-05-16, 17 | EX-05-06, EX-05-08, EX-05-11, EX-05-12 | AC-05-36, 37, 39 | DEC-09 | SEC-05-10 |
| BRR-05-17 | FR-05-14 | EX-05-07 | AC-05-38 | DEC-07 | SEC-05-11 |
| BRR-05-18, 19 | FR-05-22 | 11.2 | AC-05-41 | DEC-01, DEC-07, DEC-10 | SEC-05-12 |
| BRR-05-20 | FR-05-24 | 11.3 | AC-05-42 | DEC-12, DEC-13 | SEC-05-13 |
| BRR-05-21 | FR-05-23 | AF-05-09 | AC-05-40 | DEC-04 | SEC-05-14 |
| BRR-05-22 | FR-05-02 | 7.1, 7.2, 7.3 | AC-05-05, 18, 29 | DEC-06 | SEC-05-06 |
| BRR-05-23 | FR-05-20 | 7.1, 7.2, 7.3 | AC-05-43 | DEC-06 | SEC-05-07 |

### 17.2. Quy tắc RTM

Mỗi BRR truy vết được đến FR; mỗi FR có luồng và AC tương ứng. Quyết định PoC liên quan được dẫn bằng DEC; kiểm soát bảo mật truy vết tới yêu cầu kiểm thử server-side. RTM không dùng để khẳng định đã kiểm thử runtime.

### 17.3. Danh mục kiểm soát

| Mã | Kiểm soát (yêu cầu, chưa kiểm thử) |
|---|---|
| SEC-05-01 | Chỉ người ký được giao từ chối lượt của mình |
| SEC-05-02 | Máy chủ kiểm tra hạn lời mời và hạn hồ sơ |
| SEC-05-03 | OTP: hạn 5 phút, tối đa 5 lần sai, gửi lại sau 60 giây, không lưu dạng rõ |
| SEC-05-04 | Vô hiệu token cũ; không ghi secret vào log |
| SEC-05-05 | Kiểm tra quyền thu hồi và trạng thái ở máy chủ |
| SEC-05-06 | Bắt buộc có lý do trước khi ghi nhận |
| SEC-05-07 | Không sửa, xóa lượt đã ký và hồ sơ Completed |
| SEC-05-08 | Chỉ mở lượt kế tiếp khi lượt trước hợp lệ |
| SEC-05-09 | ACL, record rules cho giao diện, RPC, URL, tải file, export, tác vụ nền |
| SEC-05-10 | Transaction, khóa bản ghi hoặc version check, idempotency |
| SEC-05-11 | Lịch sử chỉ ghi nối tiếp; ghi lỗi thì rollback |
| SEC-05-12 | Không gọi ký ảnh OTP là chữ ký số |
| SEC-05-13 | Chặn tác vụ AI ghi quyết định hoặc đổi trạng thái |
| SEC-05-14 | Chỉ người có quyền gia hạn, trước khi hết hạn, có audit |

---

## 18. Rủi ro, hạn chế và điều kiện triển khai

| Mã | Rủi ro/hạn chế | Ảnh hưởng | Hướng xử lý |
|---|---|---|---|
| RSK-05-01 | Sai lệch thời gian hệ thống | Hết hạn sai thời điểm | Thống nhất timezone và nguồn thời gian |
| RSK-05-02 | Token cũ vẫn còn hiệu lực | Người dùng truy cập không hợp lệ | Vô hiệu token cũ và kiểm thử |
| RSK-05-03 | Quyền Manager cấu hình sai | Thu hồi trái phép | Kiểm thử ACL/record rules |
| RSK-05-04 | Race condition giữa ký và Revoke | Trạng thái không nhất quán | Transaction, lock/version check và idempotency |
| RSK-05-05 | Callback gửi lặp | Ghi nhận sự kiện trùng | Idempotency và ràng buộc duy nhất |
| RSK-05-06 | Lịch sử bị sửa hoặc xóa | Mất khả năng truy vết | Ghi nối tiếp và kiểm soát quyền |
| RSK-05-07 | Nhầm ký ảnh OTP với chữ ký số | Tuyên bố sai bản chất phương thức | Ghi rõ loại ký và giới hạn pháp lý |
| RSK-05-08 | Chưa có xác nhận thời hạn lưu pháp lý dài hạn | Rủi ro tuân thủ | Để ngoài phạm vi PoC, chờ chủ thể có thẩm quyền |
| RSK-05-09 | Odoo Community thiếu chức năng Sign native tương ứng | Cần custom | Đối chiếu PMP-29/PMP-40 và triển khai addon |
| RSK-05-10 | Chưa kiểm thử runtime | Chưa có bằng chứng hoạt động thực tế | Kiểm thử tại nhiệm vụ triển khai |

### 18.1. Giới hạn của tài liệu

- Đây là tài liệu đặc tả, không phải báo cáo kiểm thử.
- Chưa xác nhận addon đã triển khai đầy đủ.
- Chưa xác nhận OTP SMS/Email hoạt động thực tế.
- Chưa kiểm thử race condition.
- Chưa kiểm thử ACL/record rules.
- Chưa xác nhận giá trị pháp lý của phương thức ký.
- Chưa xác nhận thời hạn lưu chứng cứ pháp lý dài hạn.

### 18.2. Điều kiện chuyển sang triển khai

Trước khi nghiệm thu chức năng, nhiệm vụ triển khai cần có:

1. Model và trạng thái thực tế.
2. ACL và record rules.
3. Xử lý token và OTP.
4. Cơ chế transaction/version check/idempotency.
5. Kiểm thử riêng Reject, Expire, Revoke.
6. Kiểm thử SMS OTP và Email OTP riêng.
7. Kiểm thử các trường hợp đồng thời.
8. Kiểm tra tính toàn vẹn lịch sử và chứng cứ.

## 19. Change Log

| Phiên bản | Ngày | Người cập nhật | Nội dung | Trạng thái |
|---|---|---|---|---|
| v0.1 | 20/12/2026 | Nguyễn Quốc Tuấn | Xây dựng đặc tả ban đầu SIG-UR-05 | Bản nháp nội bộ |
| v0.2 | 21/12/2026 | Nguyễn Quốc Tuấn | Bổ sung Business Rules, trạng thái, Main Flow, AF/EX và FR | Bản nháp nội bộ |
| v0.3 | 22/12/2026 | Nguyễn Quốc Tuấn | Bổ sung Acceptance Criteria, RTM, bảo mật và sơ đồ | Bản nháp nội bộ |
| v0.4 | 23/12/2026 | Nguyễn Quốc Tuấn | Hoàn thiện bản gửi review lần đầu | Bản gửi review |
| v0.5 | 25/12/2026 | Nguyễn Quốc Tuấn | Cập nhật theo feedback review và baseline PMP-56 v0.5: thời hạn 7/30 ngày, OTP, Revoke Draft/Sent, bỏ ACT-05 và Revoke Completed, ký tuần tự, ma trận quyền DEC-08, xử lý đồng thời DEC-09, phương thức ký ảnh OTP, chứng cứ và RTM | Bản nháp nội bộ |
| v0.6 | 25/12/2026 | Nguyễn Quốc Tuấn | Sửa RTM và danh mục SEC; làm rõ Revoke khi Signing; bắt buộc lý do từ chối; bổ sung gia hạn, AC-05-40 đến AC-05-44; bổ sung sơ đồ và ánh xạ trạng thái | Bản cập nhật sau feedback review |
| v0.7 | 31/12/2026 | Nguyễn Quốc Tuấn | Đối chiếu lại PMP-56 hiện hành trên main; tách hủy Draft sang Cancelled khỏi Revoke Waiting/Signing sang Revoked; đồng bộ quyền, thời hạn, OTP, xử lý đồng thời, RTM và sơ đồ theo baseline hiện hành và feedback reviewer | Draft for Review |
| v0.8 | 01/01/2027 | Nguyễn Quốc Tuấn | Hoàn thiện final review: Completed chỉ sau khi đủ lượt bắt buộc, lưu file kết quả và toàn bộ chứng cứ; Expired dựa trên `expires_at` thực tế sau gia hạn và chỉ từ Waiting/Signing; làm rõ điều kiện Reject nội bộ/bên ngoài; Revoke chỉ có hiệu lực sau commit thành công; đồng bộ hai sơ đồ | Draft for Review |

---

## Kết luận

Phiên bản v0.8 hoàn thiện bốn điểm final review của SIG-UR-05 theo PMP-56 v0.6 hiện hành trên `main`, giữ nguyên các nội dung đã đạt ở v0.7 và không khẳng định chức năng đã triển khai hoặc kiểm thử runtime.

Các thay đổi trọng yếu gồm:

- Phân biệt thời hạn lời mời 7 ngày, hồ sơ 30 ngày và OTP 5 phút.
- Tách hủy hồ sơ Draft sang Cancelled khỏi Revoke hồ sơ Waiting/Signing sang Revoked bởi Requester sở hữu hoặc Manager được phân quyền.
- Bắt buộc nhập lý do Revoke.
- Bảo toàn lượt đã ký và chặn lượt chưa hoàn thành.
- Không Revoke, sửa hoặc xóa hồ sơ Completed.
- Bỏ quy trình phê duyệt Revoke mặc định.
- PoC chỉ hỗ trợ ký tuần tự.
- Áp dụng ma trận quyền DEC-08 thay cho owner-only.
- Áp dụng nguyên tắc giao dịch hợp lệ commit đầu tiên theo DEC-09.
- Ghi nối tiếp bộ chứng cứ, không tuyên bố ký ảnh OTP là chữ ký số.
- Phân biệt baseline PoC với xác nhận pháp lý và kiểm chứng kỹ thuật.

Tài liệu v0.8 được cập nhật theo bốn điểm final review để reviewer kiểm tra lại. Việc chấp thuận tài liệu không đồng nghĩa chức năng đã được triển khai hoặc kiểm thử thành công trên Odoo. Việc chấp thuận tài liệu không đồng nghĩa chức năng đã được triển khai hoặc kiểm thử thành công trên Odoo.
