# PMP-20 – SIG-BR-04: Quy tắc nghiệp vụ đóng hồ sơ ký (Từ chối, Hết hạn, Thu hồi)

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Mã nhiệm vụ | PMP-20 |
| Mã yêu cầu | SIG-BR-04 |
| Sprint | Sprint 2 |
| Owner luồng (MF-05) | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Nguyễn Quốc Tuấn |
| Tích hợp | Leader |
| Phiên bản | v1.3 |
| Ngày cập nhật | 01/01/2027 |
| Trạng thái | Draft – chờ review |
| Baseline chính sách | PMP-56 v0.7 (cập nhật 31/12/2026, PR #20 đã merge). Đề bài ghi v0.5 |

Tài liệu ở cấp nghiệp vụ. Các DEC được ghi nhận là **Adopted for PoC** trong PMP-56 v0.7 đã merge. Trạng thái merge không đồng nghĩa G0 Passed hay xác nhận phê duyệt chính thức của chủ nghiệp vụ. Chưa có nội dung nào được kiểm thử runtime.

## 1. Mục tiêu

**SIG-BR-04:** Doanh nghiệp cần đóng đúng các hồ sơ không còn có thể tiếp tục ký mà không mất lịch sử, chứng cứ và trách nhiệm.

## 2. Phạm vi

**Trong phạm vi:** Reject, Expire, Revoke; quyền; lý do; lịch sử; hiệu lực lời mời; xử lý xung đột và sự kiện muộn. Hủy hồ sơ nháp (Cancelled) được nêu để phân biệt với thu hồi.

**Ngoài phạm vi:** viết code cron, transaction, giao diện; phê duyệt thu hồi nhiều cấp; đảo ngược lượt ký đã hoàn tất; xử lý pháp lý sau ký; chữ ký số (DEC-10).

**Ranh giới:** phát hành, xác minh và ký thuộc SIG-BR-02/SIG-MF-02, 03; hoàn tất tuyến và bộ chứng cứ thuộc SIG-MF-04; đặc tả SIG-UR-05 thuộc PMP-37.

## 3. Stakeholder

| Stakeholder | Trách nhiệm khi đóng hồ sơ |
|---|---|
| Requester sở hữu | Hủy nháp, thu hồi hồ sơ của mình, có lý do; cấp lại lời mời, gia hạn |
| Manager được phân quyền | Như trên, trong phạm vi công ty hoặc được phân công |
| Signer | Từ chối lượt của mình, có lý do |
| Administrator | Quản trị kỹ thuật; không mặc nhiên được thu hồi, không ký hay từ chối thay |
| Hệ thống | Chuyển Expired khi đến hạn hồ sơ, ghi tác nhân hệ thống |
| Chủ nghiệp vụ | Xác nhận quyền, lý do, tham số |

## 4. Ba tình huống đóng hồ sơ

| Tiêu chí | Reject | Expire | Revoke |
|---|---|---|---|
| Bản chất | Người ký bác bỏ | Đến hạn hồ sơ | Người có quyền rút hồ sơ chưa hoàn tất |
| Tác nhân | Signer đúng lượt, đủ xác minh | Hệ thống | Requester sở hữu hoặc Manager được phân quyền |
| Trạng thái nguồn | Waiting, Signing | Waiting, Signing | Waiting, Signing |
| Điều kiện | Đúng lượt, đúng phiên bản, lời mời còn hiệu lực | Đến hạn hồ sơ (mặc định 30 ngày từ phát hành, tính cả gia hạn hợp lệ) | Hồ sơ đang Waiting hoặc Signing, chưa Completed |
| Lý do | Bắt buộc | Hệ thống ghi nguyên nhân hết hạn | Bắt buộc |
| Lượt đã ký | Giữ nguyên | Giữ nguyên | Giữ nguyên |
| Lượt chưa hoàn thành | Chặn | Chặn | Chặn |
| Lời mời, token | Vô hiệu | Vô hiệu | Vô hiệu, thông báo người liên quan |
| Trạng thái đích | Rejected | Expired | Revoked |

- **Draft:** Requester sở hữu hoặc Manager hủy nháp với lý do, thành **Cancelled**, không phải Revoked.
- **Completed:** không thu hồi, không sửa hay xóa lịch sử. Cần thay đổi thì tạo hồ sơ mới.
- **Rejected, Expired, Revoked, Cancelled** là trạng thái kết thúc, không mở lại.
- Không có bước phê duyệt thu hồi bổ sung trong baseline PoC. Bước “duyệt nếu cần” ở SIG-MF-05 không được triển khai thành luồng mặc định (DEC-06).
- Tên trạng thái là trạng thái nghiệp vụ, chưa khẳng định Odoo có field tương ứng.

File nguồn sơ đồ: [PMP-20-SIG-BR-04-Diagram.drawio](diagrams/PMP-20-SIG-BR-04-Diagram.drawio)

```mermaid
stateDiagram-v2
    Draft --> Waiting: Phát hành
    Draft --> Cancelled: Hủy nháp, có lý do
    Waiting --> Signing: Có chữ ký hợp lệ đầu tiên
    Signing --> Completed: Đủ lượt bắt buộc
    Waiting --> Rejected: Signer đúng lượt từ chối
    Signing --> Rejected: Signer đúng lượt từ chối
    Waiting --> Expired: Đến hạn hồ sơ
    Signing --> Expired: Đến hạn hồ sơ
    Waiting --> Revoked: Thu hồi, có lý do
    Signing --> Revoked: Thu hồi, có lý do
```

## 5. Thời hạn, cấp lại và hồ sơ thay thế

| Loại hạn | Mặc định | Khi hết hạn |
|---|---|---|
| Lời mời | 7 ngày, không vượt hạn hồ sơ | Không ký được bằng lời mời đó; hồ sơ **không** đổi trạng thái; cấp lại được nếu hồ sơ còn hạn |
| Hồ sơ | 30 ngày từ phát hành | Chuyển Expired |
| OTP | 5 phút (tối đa 5 lần sai, gửi lại cách ít nhất 60 giây) | Chỉ mã đó hết hiệu lực |

- Các giá trị cấu hình được (DEC-04, DEC-02).
- Requester sở hữu hoặc Manager được gia hạn **trước khi** hồ sơ hết hạn, có audit.
- Cấp lại giữ nguyên hồ sơ, phiên bản, người ký, lượt; token cũ bị vô hiệu (DEC-05).
- Nội dung thay đổi hoặc cần ký lại sau trạng thái kết thúc: tạo hồ sơ mới **liên kết hồ sơ gốc**, tuyến và lời mời mới. Chữ ký cũ không chuyển sang hồ sơ mới.

## 6. Xung đột và sự kiện muộn (DEC-09)

Giao dịch hợp lệ commit đầu tiên chi phối; giao dịch sau phải kiểm tra lại quyền, trạng thái, phiên bản.

| Tình huống | Kết quả mong đợi |
|---|---|
| Thu hồi, từ chối hoặc hết hạn commit trước | Không ghi quyết định ký mới; trả lỗi trạng thái truy vết được |
| Ký commit trước, còn lượt bắt buộc | Giữ lượt đã ký; thu hồi hợp lệ sau đó vẫn được |
| Lượt cuối commit trước, hồ sơ Completed | Chặn thu hồi |
| Cùng idempotency key, cùng nội dung | Trả kết quả cũ, không lặp hiệu ứng |
| Cùng key, khác nội dung | Từ chối do xung đột |
| Callback hoặc lượt ký đến muộn | Đối chiếu nguồn, phiên bản, sự kiện; ghi audit; không áp cho hồ sơ đã kết thúc hoặc hồ sơ thay thế |

Đây là quy tắc thiết kế, chưa phải kết quả kiểm thử race.

## 7. Business Rules

`BRR-xx` là viết gọn của `SIG-G0-BRR-xx` trong PMP-56. Cột tiêu chí là kết quả mong đợi, chưa chạy.

| Mã | Quy tắc | DEC | Tiêu chí kiểm tra cấp nghiệp vụ |
|---|---|---|---|
| BRR-25 | Hủy nháp, từ chối, hết hạn và thu hồi phải ghi nhận lý do hoặc nguyên nhân, tác nhân, trạng thái; không mở lượt mới sau trạng thái kết thúc | 06 | Mỗi lần đóng có thông tin truy vết phù hợp; lượt kế không được mở |
| BRR-26 | Thu hồi có hiệu lực thì lượt chưa hoàn thành không được ký | 06 | Dùng liên kết cũ sau thu hồi không ký được |
| BRR-27 | Thu hồi không làm mất quyết định đã xảy ra, không sửa lịch sử hồ sơ hoàn tất | 06, 07 | Lượt đã ký còn nguyên; thu hồi hồ sơ Completed bị chặn |
| BRR-28 | Hồ sơ thay thế liên kết hồ sơ gốc; lượt ký muộn không áp sang hồ sơ thay thế | 05, 06 | Truy được hồ sơ gốc; yêu cầu từ lời mời cũ bị từ chối |
| BRR-29 | Xung đột ký và thu hồi xử lý nguyên tử, một kết quả cuối | 09 | Thao tác đồng thời không để lại kết quả mâu thuẫn |
| BRR-30 | Kiểm quyền tại máy chủ, kể cả URL trực tiếp, tải file, export, tác vụ nền | 08 | Gọi trực tiếp khi không có quyền bị từ chối |
| BRR-31 | Hành động nhạy cảm truy vết được người, thời điểm, trạng thái trước/sau, lý do | 07 | Audit append-only có đủ các trường |
| BRR-32 | Trao đổi liên phân hệ có mã nguồn, mã yêu cầu/sự kiện, phiên bản, chống trùng | 11 | Sự kiện gửi lặp chỉ tạo một hiệu ứng |

Áp dụng thêm: BRR-08 và BRR-11 (hạn lời mời, token hết hạn; DEC-04, 05).

## 8. Ngoại lệ

| Mã | Ngoại lệ | Xử lý | BRR |
|---|---|---|---|
| RJ-01 | Người từ chối không đúng người/đúng lượt hoặc không đáp ứng điều kiện xác minh | Chặn quyết định; ghi nhận nguyên nhân | 05, 06, 30 |
| RJ-02 | Từ chối thiếu lý do | Không ghi nhận | 25 |
| EP-01 | Lời mời hết hạn, hồ sơ còn hạn | Chặn lời mời đó; cấp lại | 08, 11 |
| EP-02 | Gia hạn sau khi hồ sơ đã Expired | Từ chối; tạo hồ sơ mới | 25, 28 |
| RV-01 | Thu hồi hồ sơ Completed | Chặn | 27 |
| RV-02 | Người không có quyền thu hồi | Chặn tại máy chủ | 30 |
| CM-01 | Liên kết cũ sau khi hồ sơ kết thúc | Không ký được | 26 |
| CM-02 | Sự kiện muộn hoặc lặp | Audit, không đổi trạng thái kết thúc | 28, 32 |

## 9. Ma trận truy vết (RTM)

Bảng dưới đây thể hiện truy vết ở cấp nhóm yêu cầu. Ánh xạ chi tiết giữa BRR, FR và AC được trình bày tại mục 9.1 theo baseline PMP-56 và PMP-37 v0.7.

| BR | BRR | DEC | UR | FR | MF | CORE | AC |
|---|---|---|---|---|---|---|---|
| SIG-BR-04 | BRR-25 | 06 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 |
| SIG-BR-04 | BRR-26 | 06 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 |
| SIG-BR-04 | BRR-27 | 06, 07 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 |
| SIG-BR-04 | BRR-28 | 05, 06 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 |
| SIG-BR-04 | BRR-29 | 09 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 |
| SIG-BR-04 | BRR-30 | 08 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 |
| SIG-BR-04 | BRR-31 | 07 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 |
| SIG-BR-04 | BRR-32 | 11 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 |
| SIG-BR-04 | BRR-08, 11 | 04, 05 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 |

### 9.1. Đối chiếu với PMP-37 v0.7

Mã `05-xx` là mã cục bộ của PMP-37, tương ứng với các mã đầy đủ `SIG-BRR-05-xx`, `SIG-FR-05-xx` và `SIG-AC-05-xx`.

PMP-20 và PMP-37 v0.7 cùng sử dụng `Waiting` cho hồ sơ đã phát hành nhưng chưa có chữ ký hợp lệ đầu tiên. `Signing` chỉ bắt đầu khi ghi nhận chữ ký hợp lệ đầu tiên. `Sent` là sự kiện gửi lời mời, không phải trạng thái hồ sơ riêng.

| Nội dung | BRR PMP-56 | BRR PMP-37 | FR PMP-37 | AC PMP-37 |
|---|---|---|---|---|
| Từ chối đúng lượt | 05, 25, 30 | 05-01, 02 | 05-01, 02 | 05-01 đến 08 |
| Hạn lời mời, hồ sơ | 08, 11 | 05-03, 04 | 05-03, 04 | 05-09, 10, 14 đến 18 |
| OTP | — | 05-05, 06 | 05-05, 06 | 05-11 đến 14 |
| Vô hiệu token | 11, 26 | 05-07 | 05-07, 15 | 05-28, 32, 33 |
| Quyền, trạng thái, lý do thu hồi | 25, 26, 30 | 05-08 đến 10 | 05-08 đến 10 | 05-20 đến 25, 29, 30 |
| Giữ lượt đã ký, hồ sơ thay thế | 27, 28 | 05-11, 12 | 05-11 đến 13, 21 | 05-26, 27, 31, 44 |
| Ký tuần tự | — | 05-13 | 05-19 | 05-19 |
| Quyền tại máy chủ | 30 | 05-14 | 05-18 | 05-34, 35 |
| Xung đột, chống trùng | 29, 32 | 05-15, 16 | 05-16, 17 | 05-36, 37, 39 |
| Lịch sử | 31 | 05-17 | 05-14 | 05-38 |
| Ký ảnh, không gọi chữ ký số | — | 05-18, 19 | 05-22 | 05-41 |
| Không cho AI đổi trạng thái | — | 05-20 | 05-24 | 05-42 |
| Gia hạn | 08 | 05-21 | 05-23 | 05-40 |
| Lý do đóng hồ sơ | 25 | 05-22 | 05-02, 05-10 | 05-05, 18, 24, 29 |
| Thông báo | — | 05-23 | 05-20 | 05-43 |

**Thông báo:** sau từ chối, hết hạn, thu hồi, các bên liên quan được thông báo đúng một lần cho mỗi sự kiện.


## 10. Pending và Deferred

- **Lifecycle đã đồng bộ:** Theo PMP-37 v0.7 và các quyết định PoC được ghi nhận trong PMP-56, hủy hồ sơ Draft chuyển sang `Cancelled`; thu hồi hồ sơ đã phát hành chỉ áp dụng với `Waiting` hoặc `Signing` khi chưa `Completed`.
- **Phân biệt trạng thái và sự kiện:** `Waiting` là trạng thái hồ sơ sau phát hành; `Signing` bắt đầu khi có chữ ký hợp lệ đầu tiên. `Sent` chỉ mô tả sự kiện gửi lời mời, không phải trạng thái hồ sơ riêng.
- **Phân biệt thời hạn:** Lời mời hết hạn chỉ làm lời mời/token tương ứng mất hiệu lực; hồ sơ chỉ chuyển `Expired` khi hết thời hạn hồ sơ.
- **PMP-26:** Chưa được đối chiếu đầy đủ trong phạm vi PMP-20; không kết luận trạng thái hoàn thành hoặc Pending khi chưa kiểm tra tài liệu và Jira nguồn.
- **Tham số còn mở:** Giới hạn gửi lại lời mời/OTP bổ sung, danh mục và độ dài lý do từ chối, OTP riêng cho từ chối, nhắc hạn, mức gia hạn tối đa và timezone tiếp tục chờ quyết định chi tiết nếu chưa có xác nhận trong baseline.
- **Kỹ thuật triển khai:** Retry, transaction, khóa bản ghi/version check, idempotency, đối soát callback và kiểm thử race/rollback chưa được xác nhận bằng kiểm thử runtime.
- **Deferred:** Chính sách lưu chứng cứ pháp lý dài hạn và tích hợp nhà cung cấp chữ ký số nằm ngoài phạm vi PoC.

## 11. Tài liệu tham chiếu

- PMP-56 v0.7 – Business Policy G0: tham chiếu DEC-02, DEC-04 đến DEC-09, DEC-11 và BRR-08, BRR-11, BRR-25 đến BRR-32; PR #20 đã merge tại thời điểm đối chiếu.
- PMP-37 v0.7 – SIG-UR-05: mục 4–7, 9–13 và 17; phiên bản cập nhật ngày 31/12/2026.
- PMP-34 v0.4: xác định từ chối, hết hạn, thu hồi thuộc PMP-37.

## 12. Change Log

| Phiên bản | Ngày | Người thực hiện | Nội dung |
|---|---|---|---|
| v0.1 | 20/12/2026 | Nguyễn Huỳnh Thiên Phúc | Khởi tạo quy tắc đóng hồ sơ |
| v0.5 | 25/12/2026 | Nguyễn Huỳnh Thiên Phúc | Cập nhật thời hạn, DEC-08, DEC-09 |
| v1.0 | 29/12/2026 | Nguyễn Huỳnh Thiên Phúc | Bổ sung RTM và sơ đồ |
| v1.1 | 29/12/2026 | Nguyễn Huỳnh Thiên Phúc | Sửa luồng Revoke, hạn lời mời, mã BRR, lượt đã ký khi Reject; thêm Cancelled, hồ sơ thay thế, sự kiện muộn; chuyển trạng thái về Draft |
| v1.2 | 29/12/2026 | Nguyễn Huỳnh Thiên Phúc | Đối chiếu PMP-37 v0.6, bổ sung mã truy vết, thông báo và các điểm khác biệt |
| v1.3 | 01/01/2027 | Nguyễn Huỳnh Thiên Phúc | Đồng bộ baseline PMP-56 v0.7 và PMP-37 v0.7; rà soát BRR-25, ánh xạ quyền/xác minh, RTM và trạng thái G0 |
