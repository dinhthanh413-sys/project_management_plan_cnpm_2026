# PMP-26 – SIG-UR-05: Yêu cầu người dùng khi từ chối, hết hạn hoặc thu hồi hồ sơ ký

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Mã nhiệm vụ | PMP-26 |
| User Requirement | SIG-UR-05 |
| Business Requirement | SIG-BR-04 |
| Functional Requirement / Main Flow | SIG-FR-05 / SIG-MF-05 |
| Owner luồng (MF-05) | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Nguyễn Quốc Tuấn |
| Phiên bản | v0.2 |
| Ngày cập nhật | 01/01/2027 |
| Trạng thái | Draft – chờ review |
| Baseline chính sách | PMP-56 v0.7 (baseline thống nhất nội bộ nhóm cho phân tích và thiết kế PoC; chưa thay thế phê duyệt chính thức của chủ nghiệp vụ; G0 chưa Passed) |

Tài liệu đặc tả nhu cầu ở góc nhìn người dùng. DEC-01 đến DEC-13 được sử dụng làm baseline phân tích và thiết kế PoC trên cơ sở thống nhất nội bộ nhóm, chưa thay thế phê duyệt chính thức của chủ nghiệp vụ. Chưa có chức năng nào được lập trình hoặc kiểm thử runtime theo tài liệu này.

## 1. Mục tiêu

**SIG-UR-05:** Người ký, người khởi tạo và người quản lý cần dừng được hồ sơ không nên ký tiếp, biết vì sao hồ sơ kết thúc, và vẫn giữ lịch sử các quyết định đã xảy ra.

## 2. Phạm vi và quan hệ với tài liệu khác

**Trong phạm vi:** Reject, Expire, Revoke; quyền; lý do; trạng thái kết thúc; hiệu lực liên kết cũ; lịch sử; hồ sơ thay thế.

**Ngoài phạm vi:** approval workflow; code; kiểm thử runtime; thu hồi hoặc sửa hồ sơ Completed; chữ ký số và xử lý pháp lý sau ký.

| Tài liệu | Nội dung sở hữu |
|---|---|
| PMP-20 (v1.4 tại PR #50, chờ review/merge) | Quy tắc nghiệp vụ SIG-BR-04 |
| PMP-37 (v0.7) | Đặc tả chi tiết: FR, BRR, AF/EX, AC cục bộ |
| PMP-26 (tài liệu này) | Actor, user story, kết quả người dùng thấy, truy vết |

## 3. Actor và quyền (DEC-08)

| Actor | Được làm | Không được làm |
|---|---|---|
| Signer | Từ chối lượt của mình khi đúng lượt, đủ xác minh, có lý do | Thu hồi hồ sơ (nếu không có vai trò quản lý); từ chối thay người khác |
| Requester | Hủy nháp do mình tạo; thu hồi hồ sơ do mình tạo chưa hoàn tất, có lý do; gia hạn; cấp lại lời mời | Thao tác trên hồ sơ ngoài quyền |
| Manager được phân quyền | Hủy nháp, thu hồi, gia hạn và cấp lại lời mời trong phạm vi công ty hoặc được phân công | Ký hoặc từ chối thay |
| Administrator | Quản trị kỹ thuật | Không mặc nhiên được thu hồi; không ký hay từ chối thay |
| Hệ thống | Chuyển Expired khi đến hạn hồ sơ, ghi tác nhân hệ thống | Tự từ chối hoặc thu hồi thay người dùng |

SIG-MF-05 nêu tác nhân là Người ký và Quản lý hồ sơ. Quyền của Requester lấy từ DEC-06 và DEC-08. Mọi quyền được kiểm tra tại máy chủ.

## 4. User story

| Mã | Vai trò | User story | AC chi tiết (PMP-37) |
|---|---|---|---|
| US-05-01 | Signer | Tôi muốn từ chối lượt ký và nêu lý do, để hồ sơ tôi không đồng ý dừng lại. | AC-05-01 đến 08 |
| US-05-02 | Signer | Tôi muốn được báo hồ sơ đã kết thúc khi mở liên kết cũ, để không ký nhầm. | AC-05-16, 27, 28, 33 |
| US-05-03 | Requester | Tôi muốn thu hồi hồ sơ mình tạo, để ngăn ký tiếp khi cần sửa hoặc dừng. | AC-05-20, 24 đến 31 |
| US-05-04 | Manager | Tôi muốn thu hồi hồ sơ trong phạm vi quản lý, để xử lý hồ sơ không còn phù hợp. | AC-05-21 đến 23 |
| US-05-05 | Requester, Manager | Tôi muốn biết hạn và gia hạn hoặc cấp lại lời mời khi còn được phép. | AC-05-09 đến 15, 32, 40 |
| US-05-06 | Requester, Manager | Tôi muốn xem lịch sử và tạo hồ sơ thay thế liên kết hồ sơ gốc. | AC-05-31, 38, 44 |

| Mã | Trigger | Tiền điều kiện | Hậu điều kiện |
|---|---|---|---|
| US-05-01 | Signer chọn Từ chối | Hồ sơ Waiting hoặc Signing; đúng lượt; lời mời còn hạn; đã xác minh | Rejected; không mở lượt mới |
| US-05-02 | Mở hoặc gửi quyết định bằng liên kết cũ | Hồ sơ đã kết thúc, hoặc liên kết đã hết hạn hay bị thay | Không ghi quyết định mới; hiển thị lý do phù hợp, không lộ dữ liệu ngoài quyền |
| US-05-03, 04 | Chọn Thu hồi | Hồ sơ Waiting hoặc Signing, chưa Completed; đủ quyền | Revoked; lượt đã ký còn nguyên |
| US-05-05 | Gia hạn hoặc cấp lại | Hồ sơ chưa hết hạn, chưa kết thúc; đủ quyền | Hạn mới hoặc token mới, có audit; token cũ vô hiệu khi cấp mới |
| US-05-06 | Xem lịch sử, tạo hồ sơ mới | Hồ sơ gốc đã kết thúc; đủ quyền | Hồ sơ mới độc lập, có liên kết gốc; lịch sử cũ không đổi |

## 5. Ba trường hợp kết thúc

| Tiêu chí | Reject – Từ chối | Expire – Hết hạn | Revoke – Thu hồi |
|---|---|---|---|
| Ai khởi phát | Signer đúng lượt | Hệ thống | Requester sở hữu hoặc Manager được phân quyền |
| Lý do | Bắt buộc | Hệ thống ghi nguyên nhân | Bắt buộc |
| Trạng thái kết thúc | Rejected | Expired | Revoked |
| Lượt đã ký | Giữ nguyên | Giữ nguyên | Giữ nguyên |
| Lượt chưa hoàn thành | Chặn | Chặn | Chặn |
| Liên kết cũ | Vô hiệu | Vô hiệu | Vô hiệu |

Người liên quan được thông báo kết quả; mỗi sự kiện thông báo một lần (AC-05-43 của PMP-37).

### 5.1. Reject

1. Signer chọn Từ chối tại đúng lượt ký của mình.
2. Hệ thống kiểm tra quyền, lượt, lời mời, trạng thái và phiên bản.
3. Signer nhập lý do từ chối và xác nhận; hệ thống ghi nhận quyết định, tác nhân và thời điểm, chuyển Rejected, chặn các lượt còn lại.

**Nhánh lỗi:** thiếu lý do thì không ghi nhận; sai lượt, chưa xác minh hoặc hồ sơ đã kết thúc thì chặn; gửi lặp không tạo quyết định thứ hai. Từ chối không yêu cầu trường ký ảnh.

### 5.2. Expire

1. Hệ thống đối chiếu thời điểm hiện tại với hạn hồ sơ hiện hành (mặc định 30 ngày từ phát hành; nếu được gia hạn hợp lệ thì áp dụng hạn mới).
2. Hệ thống ghi nguyên nhân, thời điểm, chuyển Expired và chặn các lượt còn lại.

**Phân biệt ba loại hạn (DEC-02, DEC-04):**

| Hạn | Mặc định | Người dùng thấy khi hết |
|---|---|---|
| Lời mời | 7 ngày, không vượt hạn hồ sơ | Liên kết đó không dùng được; hồ sơ **không** đổi trạng thái; có thể cấp lại |
| Hồ sơ | 30 ngày | Hồ sơ Expired |
| OTP | 5 phút; tối đa 5 lần sai; gửi lại sau ít nhất 60 giây | Phải xác minh lại; hồ sơ không đổi |

Điều kiện chuyển sang Completed tuân theo DEC-07 tại PMP-20; PMP-26 không định nghĩa lại điều kiện hoàn tất hồ sơ.

**Nhánh lỗi:** gia hạn sau khi hết hạn bị từ chối, cần tạo hồ sơ mới; hồ sơ Completed không chuyển Expired.

### 5.3. Revoke

1. Requester hoặc Manager chọn Thu hồi, nhập lý do và xác nhận.
2. Hệ thống kiểm tra lại quyền và trạng thái.
3. Hợp lệ: chuyển Revoked, chặn lượt chưa hoàn thành, vô hiệu lời mời và token, thông báo.

**Nhánh lỗi:** không có quyền, thiếu lý do, hồ sơ Completed hoặc đã kết thúc thì không đổi dữ liệu.

SIG-MF-05 bước 3 ghi “duyệt việc thu hồi nếu cần”. Baseline PoC không có bước duyệt bổ sung (DEC-06).

**Hủy nháp:** hủy hồ sơ Draft là Cancelled, không phải Revoked (theo PMP-20 và quy tắc hủy nháp của DEC-06).

## 6. Đối chiếu thời hạn và sự kiện đồng thời (DEC-09)

Giao dịch hợp lệ commit đầu tiên chi phối. Giao dịch sau phải kiểm tra lại quyền, trạng thái, phiên bản và thời hạn.

| Tình huống | Kết quả người dùng nhận |
|---|---|
| Thu hồi, từ chối hoặc hết hạn commit trước | Yêu cầu ký đến sau bị từ chối với thông báo trạng thái |
| Ký commit trước, còn lượt bắt buộc | Giữ lượt đã ký; thu hồi hợp lệ sau đó vẫn được |
| Lượt cuối commit trước, hồ sơ Completed | Thu hồi bị chặn |
| Gửi lặp cùng yêu cầu | Nhận lại kết quả cũ, không tạo hiệu ứng trùng |
| Cùng idempotency key nhưng nội dung yêu cầu khác nhau | Từ chối do xung đột; không tạo hiệu ứng mới |
| Callback hoặc sự kiện ký đến muộn | Đối chiếu nguồn, hồ sơ, phiên bản và sự kiện; ghi audit; không áp dụng vào hồ sơ đã kết thúc hoặc hồ sơ thay thế |
| Lượt ký đến muộn sau khi đã tạo hồ sơ thay thế | Không áp vào hồ sơ thay thế |

## 7. Sơ đồ

File draw.io: [PMP-26-SIG-UR-05.drawio](diagrams/PMP-26-SIG-UR-05.drawio) (trang 1: luồng ba trường hợp; trang 2: trạng thái).

```mermaid
stateDiagram-v2
    Draft   --> Waiting: Phát hành
    Draft   --> Cancelled: Hủy nháp, có lý do
    Waiting --> Signing: Bắt đầu ký
    Signing --> Completed: Đủ lượt bắt buộc
    Waiting --> Rejected: Từ chối
    Signing --> Rejected: Từ chối
    Waiting --> Expired: Đến hạn hồ sơ
    Signing --> Expired: Đến hạn hồ sơ
    Waiting --> Revoked: Thu hồi
    Signing --> Revoked: Thu hồi
```

`Waiting` là trạng thái nghiệp vụ của hồ sơ. `Sent` là sự kiện gửi lời mời, không phải trạng thái hồ sơ.

## 8. Tiêu chí nghiệm thu

**Tiêu chí gốc SIG-AC-05:** Liên kết cũ không cho ký thêm sau khi hồ sơ bị thu hồi.

| Kịch bản | Kết quả mong đợi | Trạng thái kiểm thử |
|---|---|---|
| Thu hồi hồ sơ đang ký, sau đó Signer dùng liên kết cũ | Không ghi chữ ký mới; lượt đã ký còn nguyên | Chưa chạy |
| Thu hồi và ký đồng thời (SIG-RQ-CORE-05) | Một kết quả cuối nhất quán, giải thích được bằng lịch sử | Chưa chạy |

## 9. Ma trận truy vết

Chuỗi chính: **SIG-BR-04 → SIG-UR-05 → SIG-FR-05 / SIG-MF-05 / SIG-RQ-CORE-05 / SIG-AC-05**.

| User story | BR | UR | FR | MF | RQ | AC nguồn | BRR (PMP-56) | DEC |
|---|---|---|---|---|---|---|---|---|
| US-05-01 | SIG-BR-04 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 | 25, 30 | 06, 08 |
| US-05-02 | SIG-BR-04 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 | 11, 26 | 04, 05, 09 |
| US-05-03 | SIG-BR-04 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 | 25, 26, 27, 29 | 06, 09 |
| US-05-04 | SIG-BR-04 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 | 25, 26, 30 | 06, 08 |
| US-05-05 | SIG-BR-04 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 | 08, 11 | 04, 05 |
| US-05-06 | SIG-BR-04 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 | 27, 28, 31, 32 | 05, 07 |

BRR-xx là viết gọn của SIG-G0-BRR-xx. Mã US-05-xx là mã cục bộ của tài liệu này.

## 10. Điểm còn mở

| Nội dung | Cách ghi ở tài liệu này | Cần ai chốt |
|---|---|---|
| Hủy nháp: PMP-37 (mục 5.3, 7.3) ghi Revoked; PMP-20 ghi Cancelled. REQUIREMENTS mục 4 không nêu Cancelled | Cancelled | Reviewer |
| PMP-37 BRR-05-09, FR-05-09, AC-05-20 ghi Draft/Sent, mục 4.3 và 5.5 gồm cả Signing | Cho thu hồi khi Signing (DEC-06) | Reviewer |
| PMP-37 mục 4.4 gộp hết hạn lời mời vào Expire, mục 7.2 tách riêng | Chỉ hạn hồ sơ tạo Expired | Reviewer |
| PMP-20 v1.4 tại PR #50 sử dụng cách diễn đạt Adopted for PoC; PMP-26 sử dụng PMP-56 v0.7 làm baseline thống nhất nội bộ nhóm cho phân tích và thiết kế PoC | Ghi nhận khác biệt cách diễn đạt, không coi là mâu thuẫn chính sách | Reviewer |
| REQUIREMENTS mục 9 yêu cầu chủ nghiệp vụ phê duyệt; PMP-56 v0.7 ghi nhận thống nhất nội bộ nhóm cho phân tích và thiết kế PoC | Chỉ sử dụng làm baseline phân tích và thiết kế PoC; cần chủ nghiệp vụ xác nhận trước khi triển khai nghiệp vụ chính thức | Leader |
| Phiên bản baseline: đề ghi v0.5 | Dùng v0.7 | Leader |
| Độ dài, danh mục lý do; OTP riêng cho từ chối; nhắc hạn, mức gia hạn tối đa, timezone | Pending | Nhóm, khi thiết kế |
| Lưu chứng cứ pháp lý dài hạn | Deferred | Ngoài PoC |

## 11. Tài liệu tham chiếu

- `Odoo/Sign/REQUIREMENTS.md`: mục 3–6, 8, 9, 12. SHA-256 `8d4c67ab8dafb5f62385b768fa4f2eb9be7f14d68517eeb399818211550f665d` (khớp SRC-01 của PMP-56).
- PMP-56 v0.7: DEC-02, 04–09; BRR-08, 11, 25–31.
- PMP-20 v1.4 tại PR #50.
- PMP-37 v0.7.

## 12. Change Log

| Phiên bản | Ngày | Người thực hiện | Nội dung |
|---|---|---|---|
| v0.1 | 30/12/2026 | Nguyễn Huỳnh Thiên Phúc | Khởi tạo UR theo actor, user story, ba trường hợp kết thúc, RTM, sơ đồ và điểm còn mở |
| v0.2 | 01/01/2027 | Nguyễn Huỳnh Thiên Phúc | Đồng bộ quyền hủy nháp, trạng thái Waiting, hạn hồ sơ, xử lý idempotency/sự kiện đến muộn và RTM theo baseline |
