# PMP-23 — Đặc tả yêu cầu người dùng SIG-UR-02: Phát hành lời mời và xác minh người ký

## 1. Mô tả công việc

| Mục | Nội dung |
|---|---|
| Dự án / Phân hệ | CNPM 2026 — Odoo 19 Community / Sign |
| Mã nhiệm vụ | PMP-23 |
| Người thực hiện (Owner MF-02) | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Trần Đình Thành |
| Phiên bản / Ngày | v0.2 — 31/12/2026 |
| Trạng thái | Draft for Review |
| Truy vết | SIG-BR-02 → SIG-UR-02 → SIG-FR-02 / SIG-MF-02 / SIG-RQ-CORE-02 / SIG-AC-02 |
| Baseline chính sách | PMP-56 v0.7, bản trên main ngày 30/12/2026 (thống nhất nội bộ nhóm, chưa được chủ nghiệp vụ phê duyệt chính thức; G0 chưa Passed) |
| Pull Request | [PR #51](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/51) |

**Nguồn:** `Odoo/Sign/REQUIREMENTS.md` mục 3–6, 12; [PMP-18](./PMP-18-SIG-BR-02.md) v0.5; [PMP-34](./PMP-34-SIG-UR-02.md) v0.4 ([PR #21](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/21)); [PMP-56](./PMP-56-Business-Policy-G0.md) v0.7, DEC-01–05 và DEC-08.

**Phân vai tài liệu:** PMP-23 mô tả *người dùng cần gì*. PMP-34 đặc tả *hệ thống phải làm gì* (bước S01–S05, FR, luồng ngoại lệ, AC chi tiết). PMP-23 dẫn chiếu, không chép lại.

> Mã `UR-02.x` và `AC-UR-02.x` do nhóm đặt để chia nhỏ SIG-UR-02, không có trong REQUIREMENTS.md.

## 2. Mục tiêu và phạm vi

Requester phát hành được lời mời có hạn cho đúng người; Signer được xác minh và chỉ được thao tác đúng lượt. Người chỉ biết URL không ký thay được.

**Trong phạm vi:** phát hành, gửi, cấp lại và gia hạn lời mời; xác minh danh tính trong phạm vi hồ sơ; cấp quyền xem và thao tác đúng lượt.

| Ngoài phạm vi | Thuộc về |
|---|---|
| Chuẩn bị hồ sơ, tuyến ký | SIG-UR-01 / MF-01 |
| Xem, đồng ý/ký, từ chối; OTP xác nhận hành động ký | SIG-UR-03 / MF-03 |
| Hoàn thành tuyến, lưu chứng cứ | SIG-UR-04 / MF-04 |
| Đóng hồ sơ do từ chối, hết hạn, thu hồi | SIG-UR-05 / MF-05 |
| Chữ ký số, ký song song, thiết kế kỹ thuật, code, test runtime | Ngoài Sprint 2 hoặc ngoài PoC |

## 3. Actor, trigger, điều kiện

| Actor | Vai trò trong UR này |
|---|---|
| Requester | Phát hành, gia hạn, cấp lại cho hồ sơ mình tạo |
| Manager | Làm các việc trên trong phạm vi công ty hoặc phạm vi được phân công |
| Signer (nội bộ hoặc bên ngoài) | Mở lời mời, xác minh, truy cập đúng lượt |
| Administrator | Cấu hình kỹ thuật; không mặc nhiên xem tài liệu hay ký thay |

| Mục | Nội dung |
|---|---|
| Trigger | Requester hoặc Manager được phân quyền yêu cầu phát hành |
| Tiền điều kiện | Hồ sơ hoàn chỉnh, xác định phiên bản/checksum và tuyến ký; phương thức xác minh đã cấu hình |
| Hậu điều kiện thành công | Hồ sơ ở Chờ ký; Signer được xác minh trong phạm vi hồ sơ và được cấp quyền đúng lượt |
| Hậu điều kiện thất bại | Không cấp quyền từ lần thất bại; không phát sinh quyết định ký; không báo thành công sai |

## 4. User Stories

| Mã | User story | Giá trị | FR ở PMP-34 |
|---|---|---|---|
| UR-02.1 | Là **Requester**, tôi muốn phát hành lời mời cho hồ sơ tôi có quyền, để quy trình ký bắt đầu. | Không ai phát hành trái quyền | FR-02-01, 02 |
| UR-02.2 | Là **Requester**, tôi muốn mỗi lời mời gắn đúng hồ sơ, người ký, phiên bản, có hạn và biết kết quả gửi. | Không mời nhầm người, nhầm bản | FR-02-03, 04 |
| UR-02.3 | Là **Requester**, tôi muốn gia hạn hoặc cấp lại lời mời khi còn được phép. | Tiếp tục được mà không tạo người ký trùng | FR-02-09, 10 |
| UR-02.4 | Là **Signer**, tôi muốn xác minh qua đúng kênh đã khai báo. | Người khác khó ký thay tôi | FR-02-05, 06 |
| UR-02.5 | Là **Signer**, khi OTP sai hoặc hết hạn, tôi muốn biết và xin mã mới trong giới hạn. | Tự khắc phục được mà vẫn an toàn | FR-02-07 |
| UR-02.6 | Là **Signer**, tôi muốn được xem và thao tác khi đến lượt của mình. | Đúng thứ tự, đúng trách nhiệm | FR-02-08 |

## 5. Hành vi mong đợi

### 5.1. Sơ đồ góc nhìn người dùng

![SIG-UR-02](./diagrams/PMP-23-SIG-UR-02.svg)

[File draw.io](./diagrams/PMP-23-SIG-UR-02.drawio). Sơ đồ chỉ minh họa hành trình người dùng. Sơ đồ luồng chính thức là SIG-MF-02 tại [PMP-34](./PMP-34-SIG-UR-02.md) mục 10.3.

### 5.2. Phát hành và lời mời

- Chỉ người đủ quyền phát hành được hồ sơ đủ dữ liệu; quyền được kiểm tra tại máy chủ.
- Lời mời gắn đúng hồ sơ, phiên bản và người ký. Mặc định hạn 7 ngày, không vượt hạn hồ sơ (mặc định 30 ngày).
- Tạo lời mời thành công và gửi thành công là hai kết quả riêng; lỗi gửi phải được báo.
- Thời hạn 7 ngày và 30 ngày là mặc định, có thể cấu hình. Chỉ chủ hồ sơ hoặc quản lý có quyền được gia hạn khi hồ sơ đang `Waiting` hoặc `Signing` và chưa đến hạn; ghi thời hạn cũ, mới, người thực hiện, thời điểm. Gia hạn hồ sơ không tự gia hạn lời mời.
- Cấp lại giữ nguyên hồ sơ, phiên bản, người ký, lượt ký; token cũ bị vô hiệu. Hồ sơ đã Expired không được hồi sinh.
- Nội dung tài liệu đã phát hành thay đổi thì thu hồi hồ sơ còn hiệu lực, tạo phiên bản tài liệu mới và hồ sơ thay thế; không dùng lại lời mời cũ.
- `Sent` chỉ cho biết lời mời đã gửi, không phải trạng thái hồ sơ. Gửi lỗi, gửi lại, mở liên kết hoặc xác minh OTP không đổi trạng thái hồ sơ.

### 5.3. Xác minh đúng kênh và OTP

- Người ký nội bộ xem tài liệu khi đã đăng nhập Odoo, có quyền, đúng lượt và phiên bản; xác minh OTP khi ký.
- Người ký bên ngoài chỉ được xem sau khi xác minh OTP thành công với lời mời còn hiệu lực. Kết quả còn hiệu lực được dùng cho một quyết định trên đúng lượt, không nhập lại mã đã dùng.
- Phiên đăng nhập không thay thế OTP khi ký (thực hiện ở MF-03).
- Kênh là SMS **hoặc** Email, không tự chuyển kênh.
- OTP mặc định: hiệu lực 5 phút, tối đa 5 lần sai, gửi lại cách nhau ít nhất 60 giây, dùng một lần; mã mới làm mã cũ mất hiệu lực.
- OTP hết hạn không làm lời mời hay hồ sơ hết hạn.
- Xác minh thất bại thì không cấp quyền.

**Giới hạn SMS:** chưa có SMS gateway được kiểm chứng. Không được coi kênh SMS là đã hoạt động; chỉ demo SMS sau khi test gateway thật. Email OTP cũng chỉ demo khi đã test thực tế và có minh chứng. Mock không chứng minh kênh hoạt động. OTP chỉ chứng minh quyền kiểm soát kênh liên lạc, không phải KYC hay chữ ký số.

### 5.4. Quyền theo lượt

- Ký tuần tự: lượt sau chỉ mở khi lượt trước hoàn tất hợp lệ.
- Biết URL, đã đăng nhập hoặc đã xác minh đều chưa đủ; còn phải đúng người, đúng quyền, đúng lượt, đúng phiên bản và lời mời còn hiệu lực.
- Signer chỉ xem tài liệu khi đến đúng lượt được giao và đúng phiên bản (DEC-08). Chưa đến lượt thì không được xem và không được ký.

## 6. Tiêu chí nghiệm thu UR

Đây là tiêu chí ở mức đặc tả, không yêu cầu test runtime trong Sprint 2.

**Tiêu chí gốc SIG-AC-02:** Biết URL hồ sơ không đủ để thực hiện ký trái danh tính.

| Mã | Given / When / Then | UR |
|---|---|---|
| AC-UR-02.1 | Người không đủ quyền, hoặc hồ sơ thiếu dữ liệu / yêu cầu phát hành / bị từ chối, không có lời mời được tạo. | 02.1 |
| AC-UR-02.2 | Hồ sơ hợp lệ / phát hành / lời mời đúng người, đúng phiên bản, có hạn; lỗi gửi không được báo là thành công. | 02.2 |
| AC-UR-02.3 | Lời mời cũ, hồ sơ còn hạn / cấp lại bởi người đủ quyền / token cũ bị từ chối, không có người ký trùng. | 02.3 |
| AC-UR-02.4 | Người khác có URL nhưng không kiểm soát được cách xác minh / mở và thử ký / không xem được tài liệu, không ký được. | 02.4, 02.6 |
| AC-UR-02.5 | OTP sai, hết hạn hoặc đã dùng / nhập mã / không được cấp quyền; chỉ xin lại theo giới hạn ở mục 5.3. | 02.5 |
| AC-UR-02.6 | Đúng danh tính nhưng chưa đến lượt / yêu cầu ký / máy chủ từ chối. | 02.6 |
| AC-UR-02.7 | Lời mời hết hạn, kể cả sau khi đã xác minh / yêu cầu ký / máy chủ từ chối. | 02.3, 02.6 |

## 7. Đối chiếu SIG-BR-02, PMP-34 và PMP-56

| Mã | Chênh lệch | Cách xử lý trong tài liệu này | Cần cập nhật |
|---|---|---|---|
| C-01 | Phiên bản chính sách: đề PMP-23 nêu v0.5; PMP-34 dẫn v0.6; bản mới nhất là v0.7. | Dùng v0.7 trên main. | PMP-34 |
| C-02 | Trạng thái quyết định: PMP-18 (v0.4), PMP-34 ghi “Adopted for PoC”; PMP-56 mới nhất ghi là thống nhất nội bộ nhóm. | Dùng cách ghi của PMP-56; không coi là Confirmed hay đã test. | PMP-34 |
| C-03 | PMP-34 mục 17.3.1 cho demo bằng Email OTP khi chưa có SMS gateway; DEC-01 v0.7 yêu cầu Email cũng phải được test thật và không tự chuyển kênh. | Theo v0.7. | PMP-34 |
| C-04 | SIG-BR-02 gồm cả ghi nhận quyết định ký (MF-02 và MF-03); SIG-UR-02 chỉ thuộc MF-02. | Phần quyết định ký chuyển SIG-UR-03. Đây là ranh giới, không phải lỗi. | Không |
| C-05 | PMP-34 (AF-02-11, sơ đồ) cho xem khi chưa đến lượt; DEC-08 chỉ cho Signer xem ở đúng lượt được giao. | Theo DEC-08: không cho xem trước lượt. | PMP-34 |
| C-06 | Diễn đạt SIG-BR-02 ở PMP-34 mục 7.1 khác phát biểu tại PMP-18 mục 2. | Dùng PMP-18 làm nguồn của BR. | PMP-34 |
| C-07 | PMP-18 mục 4.3 và 11 ghi PMP-23 chưa có tài liệu; RTM của PMP-18 gắn SIG-UR-02 với PMP-34. | Bổ sung liên kết PMP-23 sau khi nghiệm thu. | PMP-18 |
| C-08 | Trạng thái “Sent”. | Theo DEC-06: `Sent` chỉ là đã gửi lời mời; hồ sơ ở `Waiting` (Chờ ký). | Không |

## 8. Pending / Deferred

| Nội dung | Trạng thái |
|---|---|
| Tách phiên xem tài liệu (tối đa 30 phút) khỏi hiệu lực xác minh quyết định ký | Pending (đề xuất DEC-02) |
| Khóa và đặt lại bộ đếm sau 5 lần sai | Pending |
| Giới hạn số lần gửi lại **lời mời** (khác khoảng 60 giây của OTP) | Pending |
| Quy trình xác nhận thông tin liên hệ của người ký | Pending |
| Giới hạn gửi lại OTP 3 lần trong 15 phút và cộng dồn số lần nhập sai | Pending (đề xuất DEC-04) |
| Kiểm chứng nhà cung cấp SMS và cấu hình Email | Pending (kiểm chứng kỹ thuật) |
| Ký song song, chữ ký số, lưu trữ pháp lý dài hạn | Deferred / ngoài PoC |

## 9. Ma trận truy vết (RTM)

Tất cả các dòng: SIG-BR-02 → SIG-UR-02 → SIG-FR-02 → SIG-MF-02 → SIG-RQ-CORE-02 → SIG-AC-02.

| UR | Bước MF-02 | AC của UR | AC chi tiết PMP-34 | BRR tại PMP-56 | DEC |
|---|---|---|---|---|---|
| UR-02.1 | S01, S02 | AC-UR-02.1 | AC-02-01, 02, 03 | SIG-G0-BRR-07, 30 | 02, 08 |
| UR-02.2 | S03 | AC-UR-02.2 | AC-02-04, 05, 14 | SIG-G0-BRR-07, 08 | 01, 04 |
| UR-02.3 | S03, S04 | AC-UR-02.3, 02.7 | AC-02-07, 15, 16, 17 | SIG-G0-BRR-11, 12 | 04, 05 |
| UR-02.4 | S04 | AC-UR-02.4 | AC-02-06, 09, 12 | SIG-G0-BRR-09 | 01, 02 |
| UR-02.5 | S04 | AC-UR-02.5 | AC-02-08, 10 | SIG-G0-BRR-10, 11 | 02 |
| UR-02.6 | S05 | AC-UR-02.4, 02.6, 02.7 | AC-02-07, 11, 13 | SIG-G0-BRR-09, 13, 30 | 03, 08 |

## 10. Checklist cho Reviewer

- [ ] Đúng actor, trạng thái và ranh giới với UR-01, 03, 05.
- [ ] Đủ truy vết BR → UR → FR / MF / RQ / AC.
- [ ] Không trùng phạm vi PMP-34.
- [ ] Bảng chênh lệch và danh mục Pending được Leader xem xét.
- [ ] Liên kết và sơ đồ mở được sau khi tích hợp.

## 11. Change Log

| Phiên bản | Ngày | Người cập nhật | Nội dung | Trạng thái |
|---|---|---|---|---|
| v0.1 | 29/12/2026 | Nguyễn Huỳnh Thiên Phúc | Khởi tạo UR, user story, AC, đối chiếu, RTM và sơ đồ minh họa | Draft for Review |
| v0.2 | 31/12/2026 | Nguyễn Huỳnh Thiên Phúc | Theo feedback PR #51: đồng bộ OTP, quyền xem theo lượt, thời hạn và gia hạn theo PMP-56 mới nhất; sửa cách ghi trạng thái G0 và `Sent`. | Draft for Review |
