# PMP-37 – Đặc tả yêu cầu từ chối, hết hạn và thu hồi hồ sơ ký

| Trường | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-37 |
| Dự án | Odoo 19 – Sign ERP – CNPM 2026 |
| User Requirement | SIG-UR-05 (Jira PMP-26) |
| Business Requirement nguồn | SIG-BR-04 (Jira PMP-20) |
| Functional Requirement nguồn | SIG-FR-05 |
| Main Flow nguồn | SIG-MF-05 |
| Requirement Contract nguồn | SIG-RQ-CORE-05 |
| Acceptance Criteria nguồn | SIG-AC-05 |
| Người thực hiện | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Tài liệu | `docs/SRS/PMP-37-SIG-UR-05.md` |
| Sơ đồ Draw.io | `docs/SRS/diagrams/PMP-37-SIG-MF-05.drawio` |
| Sơ đồ SVG | `docs/SRS/diagrams/PMP-37-SIG-MF-05.svg` |
| Nền tảng tham chiếu | Odoo 19.0 Community |
| Add-on dự kiến | `erp_sign_student` |
| Dependencies public | `base`, `mail` |
| Phân loại | Đặc tả nghiệp vụ – chưa triển khai code |
| Phiên bản | v0.4 – Revised Draft for Review |
| Ngày cập nhật | 21/12/2026 |
| Trạng thái | Draft – chờ review và xác nhận chính sách G0 (PMP-56) |

---

## 1. Mục tiêu và phạm vi

### 1.1. Mục tiêu

Đặc tả `SIG-UR-05` xác định cách hệ thống xử lý ba tình huống kết thúc hoặc chấm dứt quá trình ký hồ sơ:

- **Reject:** người ký đúng lượt từ chối ký.
- **Expire:** hồ sơ hết hạn theo hạn ký được xác định từ luồng chuẩn bị hồ sơ (`SIG-MF-01`).
- **Revoke:** hồ sơ đang trong quá trình ký bị thu hồi theo yêu cầu của chủ thể có thẩm quyền và chính sách được duyệt.

Hồ sơ kết thúc phải có lý do/căn cứ, ghi nhận chủ thể thực hiện, bảo toàn các quyết định đã xảy ra, chặn các lượt ký và lời mời không còn hợp lệ, và giữ liên kết với hồ sơ nguồn.

### 1.2. Phạm vi thực hiện

1. Phân biệt Reject, Expire và Revoke.
2. Tác nhân, quyền và điều kiện thực hiện từng sự kiện.
3. Trạng thái hồ sơ, trạng thái lượt ký và bảng chuyển trạng thái.
4. Hiệu lực lời mời/token và xử lý lời mời cũ khi hồ sơ kết thúc.
5. Chặn các lượt ký chưa hoàn thành; bảo toàn quyết định đã xảy ra.
6. Lịch sử, bộ chứng cứ, snapshot, version và checksum.
7. Hồ sơ/phiên bản thay thế và lượt ký đến muộn.
8. Xung đột đồng thời giữa Sign, Expire và Revoke.
9. Liên kết hồ sơ nguồn và xử lý lỗi liên phân hệ.
10. Business Rule chi tiết, Main Flow, Alternative/Exception Flow, FR, AC, RTM.

### 1.3. Ngoài phạm vi

- Cơ chế ký số có chứng thư số, dấu thời gian tin cậy hoặc hiệu lực pháp lý.
- Tích hợp nhà cung cấp chữ ký số bên thứ ba.
- Đặc tả và huấn luyện AI (`SIG-MF-06`, `SIG-MF-07`); PMP-37 chỉ ghi nhận điểm giao (mục 18.2).
- Quyết định thay Leader các chính sách G0 chưa được phê duyệt.
- Khẳng định model, field, state, XML ID hoặc action cụ thể của Odoo khi chưa xác minh trên bản cài thực tế.

---

## 2. Nguồn tham chiếu và nguyên tắc

| Nguồn | Nội dung sử dụng |
|---|---|
| `REQUIREMENTS.md` | `SIG-FR-05`, `SIG-MF-05`, `SIG-AC-05`, `SIG-RQ-CORE-05`, mục 4 (dữ liệu, vòng đời), mục 5 (quy tắc), mục 7 (liên phân hệ), mục 8 (phi chức năng), mục 11 (điểm G0) |
| `CUSTOMIZATION.md` | Native/Custom, manifest, khai báo trước code, bằng chứng Leader review |
| `EXAMPLES.md` | Fixture, snapshot v1/v2, quyền, đồng thời, business key |
| `README.md` | Add-on `erp_sign_student`, đích native/dự kiến, giới hạn tài liệu |
| Jira PMP-37 | Phạm vi, cách thực hiện, bàn giao: bảng chuyển trạng thái và AC cho từng ngoại lệ |
| PMP-33, PMP-34 | Đối chiếu hạn ký, hồ sơ/phiên bản, lời mời, token và cấp lại lời mời |
| PMP-56 | Nơi xác nhận chính sách G0 |

**Nguyên tắc:**

1. Giữ nguyên mã nguồn `SIG-BR-04`, `SIG-UR-05`, `SIG-FR-05`, `SIG-MF-05`, `SIG-RQ-CORE-05`, `SIG-AC-05`. `REQUIREMENTS.md` không chứa mã `SIG-UR`/`SIG-BR`; hai mã này đối chiếu theo Jira.
2. Các mã `BRR-05-xx`, `FR-05-xx`, `AF-05-xx`, `EX-05-xx`, `AC-05-xx`, `SEC-37-xx`, `G0-37-xx`, `RISK-37-xx`, `ACT-xx` là mã phân rã của nhóm cho PMP-37, không thay thế mã nguồn. `G0-37-xx` là mã đề xuất; mã chính thức do PMP-56 quyết định.
3. Không biến nội dung Pending G0 thành quy tắc đã duyệt.
4. Không giả định model, field, state hoặc XML ID chỉ dựa trên tên hiển thị.
5. Quyền kiểm tra tại máy chủ, không chỉ ẩn nút trên giao diện.
6. Không khẳng định chữ ký số hợp lệ, chứng thư số hoặc giá trị chứng cứ pháp lý.

---

## 3. Tác nhân và điều kiện

### 3.1. Tác nhân

| Mã | Tác nhân | Trách nhiệm | Giới hạn |
|---|---|---|---|
| ACT-01 | Người khởi tạo | Chuẩn bị hồ sơ, mời người ký; có thể gửi yêu cầu thu hồi hoặc yêu cầu sửa nội dung khi chính sách cho phép | Không mặc nhiên có quyền thu hồi; mở rộng này chờ G0-37-04 |
| ACT-02 | Người ký/Người duyệt | Xem và quyết định ký hoặc từ chối trong lượt được giao | Chỉ đúng người, đúng lượt, đủ xác minh |
| ACT-03 | Quản lý hồ sơ | Theo dõi, thu hồi và lưu chứng cứ theo chính sách | Quyền thu hồi theo G0-37-04 |
| ACT-04 | Hệ thống | Kiểm tra hạn ký, trạng thái, tính nhất quán; kích hoạt Expire (job/tác vụ nền) | Không tự suy diễn quyền; không bỏ qua chính sách |
| ACT-05 | Người phê duyệt thu hồi (đề xuất) | Phê duyệt yêu cầu thu hồi nếu chính sách yêu cầu | Không có trong `REQUIREMENTS.md` (mục 3 chỉ có ba tác nhân); chỉ áp dụng khi G0-37-05 xác nhận |

Việc ánh xạ sang nhóm quyền Odoo phải được xác minh trước khi triển khai (mục 12).

### 3.2. Điều kiện đầu vào

- Hồ sơ tồn tại; tác nhân được xác thực và đủ quyền cho hành động.
- Trạng thái, version và snapshot của hồ sơ được kiểm tra lại tại máy chủ.
- Xác định được các lượt ký đã ký, chưa hoàn thành, và các lời mời/token liên quan.
- Lý do/căn cứ được ghi nhận theo chính sách (G0-37-02).

### 3.3. Nguồn xác định hạn ký

Hạn ký được chọn tại `SIG-MF-01` bước 4 và là một trường đầu vào của `SIG-RQ-CORE-01`. PMP-37 **không** tạo nguồn thời hạn khác.

Pending G0-37-03: cách tính hạn, múi giờ, thời điểm biên, thời điểm và cơ chế job kiểm tra, xử lý khi job chạy chậm/thất bại, và áp dụng hạn cho hồ sơ Draft.

### 3.4. Phân biệt hai loại hết hạn

| Loại | Phạm vi | Hệ quả |
|---|---|---|
| Hết hạn lời mời/token | Một lời mời hoặc token của một người ký | Lời mời không còn hiệu lực; cấp lại theo quyền và chính sách PMP-34; hồ sơ **không** tự động Expired |
| Hết hạn hồ sơ | Toàn bộ hồ sơ ký | Hồ sơ chuyển Expired; lượt ký chưa hoàn thành và lời mời chưa dùng bị chặn/vô hiệu |

---

## 4. Định nghĩa và so sánh ba tình huống

| Tiêu chí | Reject | Expire | Revoke |
|---|---|---|---|
| Bản chất | Người ký từ chối ký | Hồ sơ vượt hạn ký | Chấm dứt hồ sơ đang xử lý |
| Chủ thể khởi phát | Người ký đúng lượt, đúng người, đủ xác minh | Hệ thống (job) hoặc tác nhân được chính sách cho phép | Người có thẩm quyền theo chính sách (ACT-03; ACT-01 chỉ gửi yêu cầu nếu được phép) |
| Điều kiện | Có lượt ký `Ready` thuộc người thực hiện | Vượt hạn ký lấy từ MF-01 và hồ sơ chưa kết thúc/hoàn tất | Hồ sơ chưa hoàn tất hoặc thuộc trường hợp được phép thu hồi |
| Lý do/căn cứ | Lý do từ chối | Căn cứ hết hạn (hạn ký, thời điểm kiểm tra) | Lý do và người yêu cầu |
| Phê duyệt | Không | Không | Nếu chính sách yêu cầu (G0-37-05) |
| Trạng thái kết quả | Rejected | Expired | Revoked |
| Lượt ký chưa hoàn thành | Bị chặn | Bị chặn | Bị chặn |
| Lời mời/token chưa dùng | Vô hiệu | Vô hiệu | Vô hiệu |
| Quyết định đã ký | Bảo toàn | Bảo toàn | Bảo toàn |
| Hồ sơ thay thế | Không tự động tạo (G0-37-08) | Không tự động tạo (G0-37-08) | Có thể tạo hồ sơ/phiên bản mới, giữ liên kết hồ sơ gốc |
| Chính sách chờ xác nhận | G0-37-01, 02 | G0-37-02, 03, 07 | G0-37-04, 05, 06, 07, 09 |

Reject và Revoke là hai sự kiện nghiệp vụ khác nhau; không dùng thao tác này thay cho thao tác kia.

### 4.1. Reject

- Xác định đúng hồ sơ và lượt ký; kiểm tra đúng người, đúng lượt, đủ xác minh (`REQUIREMENTS.md` mục 5, quy tắc 2).
- Ghi nhận quyết định từ chối, chủ thể, thời điểm và lý do.
- Không làm mất quyết định đã phát sinh; hồ sơ kết thúc, các lượt chưa hoàn thành không được tiếp tục.

### 4.2. Expire

- Căn cứ hạn ký từ MF-01; kiểm tra trạng thái và version trước khi kết thúc.
- Không áp dụng lên hồ sơ đã Completed; không mất quyết định đã phát sinh.
- Không tự đặt thời hạn, múi giờ khi chưa có G0-37-03.
- Nếu xử lý bằng job nền: kiểm tra lại trạng thái, version và quyền hiện hành trước khi công bố kết quả.

### 4.3. Revoke

- Xác định hồ sơ, kiểm tra quyền, trạng thái và version; ghi người yêu cầu và lý do.
- Kiểm tra trạng thái các lượt đã ký; phê duyệt nếu chính sách yêu cầu.
- Dừng lượt chưa hoàn thành; bảo toàn quyết định đã xảy ra.
- Khi cần sửa nội dung: không sửa bản đang ký; tạo hồ sơ/phiên bản mới và liên kết hồ sơ gốc.
- Revoke không được sửa hoặc xóa lịch sử đã xảy ra. Việc Revoke hồ sơ Completed hay không là Pending G0-37-09.

---

## 5. Trạng thái và chuyển trạng thái

### 5.1. Trạng thái hồ sơ (theo `REQUIREMENTS.md` mục 4)

| Trạng thái | Ý nghĩa |
|---|---|
| Draft | Nháp |
| Waiting for signature | Chờ ký |
| Signing | Đang ký |
| Completed | Hoàn tất |
| Rejected | Kết thúc do từ chối |
| Expired | Kết thúc do hết hạn |
| Revoked | Kết thúc do thu hồi |

### 5.2. Trạng thái lượt ký

| Trạng thái | Ý nghĩa | Nguồn |
|---|---|---|
| Not yet turn | Chưa đến lượt | REQUIREMENTS |
| Ready | Sẵn sàng | REQUIREMENTS |
| Signed | Đã ký | REQUIREMENTS |
| Rejected | Từ chối | REQUIREMENTS |
| Cancelled | Lượt chưa hoàn thành bị hủy do hồ sơ kết thúc | **Đề xuất**, Pending thiết kế |
| Blocked | Lượt bị chặn không cho quyết định | **Đề xuất**, Pending thiết kế |

`Cancelled`/`Blocked` chỉ là trạng thái nghiệp vụ đề xuất, chưa phải state Odoo đã xác minh. Khi hồ sơ kết thúc: lượt `Signed`/`Rejected` giữ nguyên; lượt `Not yet turn`/`Ready` bị chặn.

### 5.3. Bảng chuyển trạng thái hồ sơ

| Trạng thái hiện tại | Sự kiện | Điều kiện | Kết quả | Ghi chú |
|---|---|---|---|---|
| Draft | Reject | Không có lượt ký chờ quyết định | Không đổi | Không hợp lệ |
| Waiting for signature | Reject | Người ký đúng lượt, đủ xác minh | Rejected | Lưu lý do |
| Signing | Reject | Người ký đúng lượt, đủ xác minh | Rejected | Bảo toàn quyết định trước đó |
| Draft | Expire | Hạn chưa áp dụng cho hồ sơ chưa phát hành | Không đổi | Pending G0-37-03 |
| Waiting for signature | Expire | Vượt hạn ký | Expired | Căn cứ MF-01 |
| Signing | Expire | Vượt hạn ký và thắng kiểm tra đồng thời | Expired | Theo G0-37-07 |
| Draft | Revoke | Chính sách cho phép | Pending | G0-37-04 |
| Waiting for signature | Revoke | Đúng quyền, điều kiện, phê duyệt nếu cần | Revoked | Dừng lượt chưa hoàn thành |
| Signing | Revoke | Như trên; hồ sơ có một phần chữ ký theo G0-37-06 | Revoked | Bảo toàn lượt đã ký |
| Completed | Revoke | Chỉ khi chính sách cho phép | Pending | G0-37-09; lịch sử Completed không bị sửa |
| Completed | Reject / Expire | Hồ sơ đã hoàn tất | Không đổi | Không áp dụng |
| Rejected | Revoke | Trạng thái kết thúc | Không đổi | Ngoại lệ theo G0-37-15 |
| Expired | Revoke | Trạng thái kết thúc | Không đổi | Ngoại lệ theo G0-37-15 |
| Revoked | Revoke | Đã thu hồi | Không đổi | Không thu hồi lần hai |
| Rejected / Expired / Revoked | Reject / Expire | Trạng thái kết thúc | Không đổi | Không ghi đè kết quả kết thúc |
| Rejected / Expired / Revoked | Sign | Hồ sơ đã kết thúc | Không đổi | Từ chối thao tác |

`Rejected`, `Expired`, `Revoked` là trạng thái kết thúc: không tự ý chuyển giữa chúng hoặc mở lại, trừ ngoại lệ được G0-37-15 xác nhận. Bảng này là mô hình nghiệp vụ dự kiến, không phải danh sách transition đã cấu hình trong Odoo.

---

## 6. Business Rules chi tiết (thuộc SIG-BR-04)

| Mã | Quy tắc | Nguồn truy vết | Trạng thái |
|---|---|---|---|
| BRR-05-01 | Chỉ thực hiện Reject/Expire/Revoke khi trạng thái hồ sơ và quyền tác nhân đáp ứng điều kiện; hồ sơ ở trạng thái kết thúc không bị đổi sang kết quả kết thúc khác. | SIG-BR-04, SIG-MF-05 | Bắt buộc |
| BRR-05-02 | Mọi sự kiện kết thúc lưu tác nhân, thời điểm, trạng thái trước/sau và lý do/căn cứ. | SIG-FR-05, SIG-MF-05 | Bắt buộc |
| BRR-05-03 | Sau khi hồ sơ kết thúc hợp lệ, lượt ký chưa hoàn thành không được tạo quyết định; lượt đã ký không bị xóa hoặc ghi đè. | SIG-MF-05, SIG-AC-05 | Bắt buộc |
| BRR-05-04 | Hồ sơ kết thúc phải vô hiệu lời mời/token chưa dùng gắn với hồ sơ đó. | SIG-MF-05, PMP-34 | Bắt buộc; chi tiết Pending G0-37-10 |
| BRR-05-05 | Revoke không được sửa hoặc xóa lịch sử đã xảy ra; Revoke hồ sơ Completed phụ thuộc G0-37-09. | REQUIREMENTS mục 6 (MF-05), mục 4 | Bắt buộc; một phần Pending |
| BRR-05-06 | Khi Sign, Expire, Revoke cạnh tranh, xử lý nguyên tử và chỉ ghi nhận một kết quả cuối duy nhất, nhất quán; không cùng tồn tại `signed` và `revoked` không giải thích được. | SIG-RQ-CORE-05 | Bắt buộc; ưu tiên Pending G0-37-07 |
| BRR-05-07 | Reject chỉ được thực hiện bởi người ký đúng người, đúng lượt và đủ xác minh. | REQUIREMENTS mục 5 (quy tắc 2), SIG-FR-03 | Bắt buộc |
| BRR-05-08 | Mọi hành động kiểm tra quyền tại máy chủ: giao diện, URL trực tiếp, RPC, attachment, export, tác vụ nền. | REQUIREMENTS mục 3, 8; CUSTOMIZATION mục 3 | Bắt buộc |
| BRR-05-09 | Hết hạn lời mời và hết hạn hồ sơ là hai sự kiện khác nhau; cấp lại lời mời chỉ theo quyền và chính sách. | SIG-MF-01/02, PMP-34 | Pending G0-37-10 |
| BRR-05-10 | Bộ chứng cứ ghi nối tiếp, giữ bất biến, không mất khi hồ sơ kết thúc. | REQUIREMENTS mục 4 | Bắt buộc |
| BRR-05-11 | Thay đổi nội dung phải tạo hồ sơ/phiên bản mới và liên kết hồ sơ gốc; lượt ký đến muộn của hồ sơ/phiên bản cũ không áp lên hồ sơ thay thế. | REQUIREMENTS mục 5 (quy tắc 1), MF-05 nhánh ngoại lệ | Bắt buộc |
| BRR-05-12 | Sự kiện kết thúc giữ mã hồ sơ nguồn và trả trạng thái về hồ sơ nguồn; lỗi đồng bộ không được báo là thành công và phải đối soát được. | REQUIREMENTS mục 7 | Bắt buộc; chi tiết Pending G0-37-13 |
| BRR-05-13 | Gửi lại cùng business key không tạo tác động nghiệp vụ trùng; lỗi giữa các bước rollback theo transaction. | REQUIREMENTS mục 8; EXAMPLES mục 3 | Bắt buộc |
| BRR-05-14 | Kết quả của snapshot/version cũ không được áp lên version mới; checksum không khớp thì không coi là cùng nội dung. | SIG-RQ-CORE-01/05; EXAMPLES mục 3 | Bắt buộc |

---

## 7. Main Flow – SIG-MF-05

### 7.1. Trigger

- Người ký từ chối ký.
- Hồ sơ vượt hạn ký (MF-01).
- Có yêu cầu thu hồi hồ sơ.
- Cần sửa nội dung hồ sơ: thu hồi bản đang ký, tạo hồ sơ/phiên bản mới liên kết hồ sơ gốc.

### 7.2. Tiền điều kiện

Hồ sơ chưa hoàn tất hoặc được phép thu hồi theo chính sách; tác nhân xác thực; quyền, snapshot/version xác định được; có hạn ký nếu xử lý Expire; xác định được lượt ký, lời mời/token liên quan.

### 7.3. Luồng chính

| Bước | Tác nhân | Xử lý | FR |
|---|---|---|---|
| 1 | ACT-02/03/04 | Tiếp nhận sự kiện Reject, Expire hoặc yêu cầu Revoke | FR-05-01 |
| 2 | Hệ thống | Kiểm tra hồ sơ: trạng thái, snapshot/version/checksum; trạng thái các lượt đã ký và chưa hoàn thành (không sửa quyết định đã ghi) | FR-05-03, 13 |
| 3 | Hệ thống | Kiểm tra tác nhân và quyền tại máy chủ | FR-05-02 |
| 4 | Hệ thống | Kiểm tra điều kiện theo loại: Reject (đúng người, đúng lượt, lý do); Expire (hạn ký MF-01); Revoke (quyền, điều kiện, Completed/một phần chữ ký theo G0) | FR-05-04, 05, 06 |
| 5 | Hệ thống / ACT-05 | Nếu Revoke cần phê duyệt: tạo yêu cầu chờ phê duyệt; hồ sơ chưa đổi trạng thái | FR-05-06 |
| 6 | ACT-05 | Phê duyệt hoặc từ chối; nếu từ chối: giữ hồ sơ, ghi kết quả phê duyệt | FR-05-06 |
| 7 | Hệ thống | Kiểm tra lại trạng thái, quyền, version, xung đột Sign/Expire/Revoke trong cùng transaction; phân xử theo chính sách | FR-05-12, 18 |
| 8 | Hệ thống | Ghi sự kiện: tác nhân, thời điểm, trạng thái trước/sau, lý do/căn cứ | FR-05-07 |
| 9 | Hệ thống | Bảo toàn quyết định đã ký; chặn lượt ký chưa hoàn thành | FR-05-08, 10 |
| 10 | Hệ thống | Vô hiệu lời mời/token chưa dùng | FR-05-09 |
| 11 | Hệ thống | Lưu bộ chứng cứ (ghi nối tiếp, bất biến) | FR-05-10 |
| 12 | Hệ thống | Nếu cần: tạo hồ sơ/phiên bản mới, liên kết hồ sơ gốc | FR-05-11 |
| 13 | Hệ thống | Đồng bộ trạng thái về hồ sơ nguồn qua `source_document_ref` | FR-05-14 |
| 14 | Hệ thống | Trả kết quả rõ ràng; không báo thành công khi transaction thất bại | FR-05-16, 17 |

**Hậu điều kiện:** hồ sơ kết thúc có lý do, không mất quyết định đã xảy ra, lượt/lời mời cũ không còn dùng được, kết quả có thể đối soát.

### 7.4. Sơ đồ luồng chính

Bản vẽ chính thức: [`diagrams/PMP-37-SIG-MF-05.drawio`](diagrams/PMP-37-SIG-MF-05.drawio) và [`diagrams/PMP-37-SIG-MF-05.svg`](diagrams/PMP-37-SIG-MF-05.svg).

![SIG-MF-05](diagrams/PMP-37-SIG-MF-05.svg)

Bản Mermaid dưới đây tương đương nội dung sơ đồ:

```mermaid
flowchart TD
    A(["Bắt đầu"]) --> B["Tiếp nhận Reject / Expire / Revoke"]
    B --> C["Kiểm tra hồ sơ, snapshot, version, checksum<br/>và các lượt đã ký / chưa hoàn thành"]
    C --> D{"Hồ sơ đã Rejected,<br/>Expired hoặc Revoked?"}
    D -- "Có" --> E["AF-05-02..04: từ chối xử lý,<br/>không đổi trạng thái"]
    E --> Z(["Kết thúc"])
    D -- "Không" --> F["Kiểm tra tác nhân và quyền<br/>tại máy chủ"]
    F --> G{"Đủ quyền?"}
    G -- "Không" --> ERR["Trả lỗi nghiệp vụ,<br/>không đổi dữ liệu"]
    ERR --> Z
    G -- "Có" --> H{"Loại sự kiện?"}

    H -- "Reject" --> J{"Đúng người, đúng lượt,<br/>đủ xác minh, có lý do?<br/>Hồ sơ chưa Completed?"}
    H -- "Expire" --> K{"Vượt hạn ký MF-01,<br/>có căn cứ,<br/>chưa Completed?"}
    H -- "Revoke" --> L{"Hồ sơ Completed?"}

    J -- "Không" --> ERR
    K -- "Không" --> ERR
    J -- "Có" --> M
    K -- "Có" --> M

    L -- "Có" --> L3{"G0-37-09 cho phép<br/>Revoke Completed?"}
    L3 -- "Không / chưa xác nhận" --> ERR
    L3 -- "Có" --> L4
    L -- "Không" --> L4{"Cần phê duyệt?<br/>G0-37-05"}
    L4 -- "Không" --> M
    L4 -- "Có" --> L5["Tạo yêu cầu,<br/>chờ phê duyệt"]
    L5 --> L6{"Được phê duyệt?"}
    L6 -- "Không" --> L7["Từ chối yêu cầu, giữ hồ sơ,<br/>ghi kết quả phê duyệt"]
    L7 --> Z
    L6 -- "Có" --> M

    M{"Version còn hiện hành,<br/>quyền còn hiệu lực?"}
    M -- "Không" --> ERR
    M -- "Có" --> O{"Có xung đột<br/>Sign / Expire / Revoke?"}
    O -- "Có" --> P["Phân xử theo G0-37-07<br/>trong transaction"]
    P --> Q{"Kết quả nhất quán?"}
    Q -- "Không" --> ERR
    Q -- "Có" --> R
    O -- "Không" --> R["Ghi sự kiện: tác nhân, thời điểm,<br/>trạng thái trước/sau, lý do"]
    R --> S["Bảo toàn quyết định đã ký;<br/>chặn lượt chưa hoàn thành"]
    S --> T["Vô hiệu lời mời/token chưa dùng"]
    T --> U["Lưu bộ chứng cứ<br/>append-only, bất biến"]
    U --> V{"Cần hồ sơ/phiên bản<br/>thay thế?"}
    V -- "Có" --> W["Tạo hồ sơ/phiên bản mới,<br/>liên kết hồ sơ gốc"]
    V -- "Không" --> X
    W --> X["Đồng bộ trạng thái<br/>về hồ sơ nguồn"]
    X --> Y{"Đồng bộ thành công?"}
    Y -- "Có" --> OK["Trả kết quả thành công"]
    Y -- "Không" --> FAIL["Lưu lỗi và trạng thái đối soát;<br/>không báo đồng bộ thành công"]
    OK --> Z
    FAIL --> Z
```

---

## 8. Alternative Flow và Exception Flow

### 8.1. Alternative Flow

| Mã | Tình huống | Xử lý mong đợi | AC |
|---|---|---|---|
| AF-05-01 | Hồ sơ Completed nhận Reject/Expire/Revoke | Không sửa lịch sử Completed; Revoke theo G0-37-09 | AC-05-07, 14 |
| AF-05-02 | Hồ sơ đã Rejected | Không chuyển sang kết quả kết thúc khác; không cho ký | AC-05-15, 16 |
| AF-05-03 | Hồ sơ đã Expired | Như trên | AC-05-15, 16 |
| AF-05-04 | Hồ sơ đã Revoked; liên kết cũ được mở lại | Không thu hồi lần hai; không cho ký thêm | AC-05-15, 17 |
| AF-05-05 | Lời mời hết hạn, hồ sơ còn hiệu lực | Chỉ lời mời hết hiệu lực; cấp lại theo quyền và PMP-34 | AC-05-22 |
| AF-05-06 | Token cũ dùng sau khi hồ sơ kết thúc, kể cả mở trước và gửi quyết định sau | Từ chối; không ghi chữ ký | AC-05-20, 21 |
| AF-05-07 | Version/snapshot không còn hiện hành | Từ chối hoặc đánh dấu `superseded`; không ghi lên version mới | AC-05-25, 26 |
| AF-05-08 | Revoke cần phê duyệt, chưa duyệt | Giữ ở trạng thái chờ; hồ sơ chưa Revoked | AC-05-10 |
| AF-05-09 | Phê duyệt Revoke bị từ chối | Giữ hồ sơ hiện tại; ghi kết quả phê duyệt | AC-05-11 |
| AF-05-10 | Revoke hồ sơ đã có một phần chữ ký | Theo G0-37-06; quyết định đã ký được bảo toàn | AC-05-13 |
| AF-05-11 | Lượt ký đến muộn thuộc hồ sơ cũ khi đã có hồ sơ thay thế | Không áp lên hồ sơ thay thế | AC-05-23 |
| AF-05-12 | Cần sửa nội dung | Không sửa bản đang ký; tạo hồ sơ/phiên bản mới liên kết gốc | AC-05-24 |
| AF-05-13 | Hồ sơ nguồn/phân hệ phụ thuộc lỗi | Lưu lỗi, giữ trạng thái đối soát; không báo thành công | AC-05-37 |
| AF-05-14 | Quyền bị thu hồi khi job đang xử lý | Kiểm tra lại quyền trước khi công bố kết quả | AC-05-33 |
| AF-05-15 | Job Expire/queue giao lặp | Một tác động nghiệp vụ duy nhất | AC-05-31 |
| AF-05-16 | Sign/Revoke, Sign/Expire, Expire/Revoke đồng thời | Một kết quả cuối nhất quán | AC-05-27, 28, 29 |

### 8.2. Exception Flow

| Mã | Điều kiện lỗi | Kết quả | AC |
|---|---|---|---|
| EX-05-01 | Revoke hồ sơ Completed khi G0-37-09 chưa xác nhận | Không tự cho phép/cấm; giữ nguyên lịch sử và trạng thái | AC-05-14 |
| EX-05-02 | Không đủ quyền (UI, URL, RPC) | Từ chối, không đổi dữ liệu | AC-05-03, 09, 34 |
| EX-05-03 | Sai người hoặc sai lượt ký | Từ chối, không ghi quyết định | AC-05-02 |
| EX-05-04 | Thiếu lý do/căn cứ khi chính sách bắt buộc | Không ghi nhận sự kiện kết thúc | AC-05-04, 12 |
| EX-05-05 | Không có căn cứ hạn hoặc chưa đến hạn | Không tự ý kết thúc hồ sơ | AC-05-06 |
| EX-05-06 | Snapshot/version/checksum đổi trong lúc xử lý | Từ chối ghi lên version không còn hiện hành | AC-05-25, 26 |
| EX-05-07 | Lưu bộ chứng cứ hoặc transaction thất bại | Rollback; không báo hoàn tất giả | AC-05-32, 35 |
| EX-05-08 | Gửi lặp cùng business key | Không tạo tác động trùng | AC-05-30 |
| EX-05-09 | Đồng bộ hồ sơ nguồn thất bại | Lưu lỗi, giữ tham chiếu đối soát | AC-05-37 |
| EX-05-10 | Xung đột đồng thời không phân xử được nhất quán | Rollback; không ghi hai kết quả mâu thuẫn | AC-05-27, 28, 29 |

---

## 9. Functional Requirements chi tiết (thuộc SIG-FR-05)

| Mã | Yêu cầu | Input | Output | Điều kiện kiểm tra | Ưu tiên |
|---|---|---|---|---|---|
| FR-05-01 | Tiếp nhận sự kiện Reject, Expire hoặc yêu cầu Revoke | `document_id`, `event_type`, `actor_id` | Sự kiện được tiếp nhận hoặc lỗi | Loại sự kiện hợp lệ, hồ sơ tồn tại | Must |
| FR-05-02 | Kiểm tra quyền tác nhân tại máy chủ | Tác nhân, hồ sơ, hành động | Cho phép hoặc từ chối | Kiểm tra cả URL, RPC, job | Must |
| FR-05-03 | Kiểm tra trạng thái hồ sơ trước khi kết thúc | Hồ sơ, trạng thái | Hợp lệ hoặc lỗi | Không đổi lịch sử Completed; không ghi đè trạng thái kết thúc | Must |
| FR-05-04 | Kiểm tra điều kiện Reject | Hồ sơ, `signing_turn_id`, người ký, lý do | Reject hoặc lỗi | Đúng người, đúng lượt, đủ xác minh | Must |
| FR-05-05 | Xác định điều kiện hết hạn theo hạn ký MF-01 | Hạn ký, thời điểm kiểm tra | Expire hoặc lỗi | Có căn cứ hạn; chính sách G0-37-03 | Must |
| FR-05-06 | Kiểm tra quyền, điều kiện, phê duyệt Revoke | Hồ sơ, tác nhân, lý do, `approval_reference` | Revoke, chờ phê duyệt hoặc từ chối | Đúng quyền; G0-37-04, 05, 06, 09 | Must |
| FR-05-07 | Ghi nhận lý do, tác nhân, thời điểm, trạng thái trước/sau | Sự kiện, lý do, tác nhân | Lịch sử sự kiện | Không làm mất lịch sử trước đó | Must |
| FR-05-08 | Chặn lượt ký chưa hoàn thành khi hồ sơ kết thúc | Hồ sơ đã kết thúc, lượt ký | Lượt bị chặn; từ chối ký tiếp | Kiểm tra cả truy cập trực tiếp | Must |
| FR-05-09 | Vô hiệu lời mời/token chưa dùng khi hồ sơ kết thúc | Hồ sơ, `invitation_ref`, `token_ref` | Lời mời/token mất hiệu lực | Kiểm tra tại máy chủ; chi tiết G0-37-10 | Must |
| FR-05-10 | Bảo toàn quyết định và lưu bộ chứng cứ | Lịch sử lượt ký, sự kiện, snapshot | Bộ chứng cứ append-only | Không xóa/ghi đè quyết định | Must |
| FR-05-11 | Tạo hồ sơ/phiên bản thay thế và chặn lượt ký cũ | Hồ sơ gốc, version, lượt ký | `replacement_reference`; lượt cũ bị từ chối | Kiểm tra liên kết và version | Must |
| FR-05-12 | Xử lý nhất quán Sign/Expire/Revoke đồng thời | Sự kiện đồng thời, version | Một kết quả cuối nhất quán | Transaction, kiểm tra version; ưu tiên G0-37-07 | Must |
| FR-05-13 | Kiểm tra snapshot, version, checksum | `document_version`, `document_sha256`, `snapshot_ref` | Hợp lệ hoặc `superseded`/lỗi | Checksum khớp snapshot | Must |
| FR-05-14 | Giữ liên kết và đồng bộ hồ sơ nguồn | `source_document_ref`, kết quả | Trạng thái nguồn hoặc lỗi đối soát | Không báo thành công khi chưa xác nhận | Must |
| FR-05-15 | Phân biệt hết hạn lời mời với hết hạn hồ sơ; hỗ trợ cấp lại lời mời khi được phép | Lời mời, thời hạn, quyền | Lời mời hết hạn hoặc lời mời mới | Theo PMP-34 và G0-37-10 | Should |
| FR-05-16 | Chống xử lý trùng và rollback khi lỗi | `business_key`, transaction | Một tác động duy nhất; rollback khi lỗi | Cùng key không tạo hiệu ứng trùng | Must |
| FR-05-17 | Trả kết quả rõ ràng cho người dùng/tác vụ gọi | Sự kiện, kết quả | Thông báo thành công/lỗi kèm hành động tiếp theo | Không hiển thị thành công khi thất bại | Should |
| FR-05-18 | Job nền Expire kiểm tra lại quyền/version trước khi công bố | Job, hồ sơ, version | Kết quả công bố hoặc hủy | Job và snapshot cùng transaction; không job mồ côi | Must |

### 9.1. Input chung

| Trường | Mô tả | Bắt buộc |
|---|---|---|
| `document_id` | Mã hồ sơ ký | Có |
| `source_document_ref` | Mã hồ sơ nguồn (Documents/Sales/Purchase/Employees) | Có |
| `event_type` | Reject / Expire / Revoke | Có |
| `actor_id` | Lấy từ phiên xác thực phía máy chủ; hệ thống khi Expire tự động | Có |
| `reason` | Lý do/căn cứ | Theo G0-37-02 |
| `event_time` | Thời điểm ghi nhận | Có |
| `document_version` | Version được xử lý | Có |
| `document_sha256` | Hash snapshot nội dung (kiểm tra nhất quán, không phải bằng chứng chữ ký) | Có khi kiểm tra snapshot |
| `snapshot_ref` | Tham chiếu snapshot | Có khi xử lý theo snapshot |
| `signing_turn_id` | Lượt ký liên quan | Theo trường hợp |
| `invitation_ref`, `token_ref` | Tham chiếu lời mời/token; không ghi token bí mật vào log | Theo trường hợp |
| `approval_reference` | Tham chiếu phê duyệt Revoke | Pending G0-37-05 |
| `business_key` | Khóa chống gửi lặp | Có |

### 9.2. Output chung

`result`, `final_status`, `previous_status`, `event_reference`, `actor_reference`, `reason_record`, `processed_at`, `document_version`, `document_sha256`, `snapshot_ref`, `affected_turns`, `invalidated_invitations`, `replacement_reference`, `source_sync_status`, `error_code`.

### 9.3. Liên phân hệ (theo `REQUIREMENTS.md` mục 7)

Khi hồ sơ ký kết thúc, hệ thống trả kết quả về phân hệ nguồn theo `source_document_ref` kèm mã sự kiện và version. Bên nhận chống xử lý trùng; kết quả chưa xác nhận không được xem là thành công. Khi phân hệ lỗi: hiển thị lý do, giữ hồ sơ ở trạng thái đối soát, không xóa lịch sử/bộ chứng cứ, không tạo bản ghi trùng khi retry. Cơ chế retry/queue phải kiểm chứng trong thiết kế kỹ thuật; không mặc định Odoo đã có sẵn.

---

## 10. Hiệu lực lời mời và token

### 10.1. Nguyên tắc

- Khi hồ sơ chuyển `Rejected`, `Expired` hoặc `Revoked`: lời mời/token chưa dùng mất hiệu lực; token cũ không tạo quyết định ký.
- Lời mời của phiên bản cũ không tự có hiệu lực cho phiên bản mới.
- Máy chủ kiểm tra lại trạng thái và version khi nhận quyết định, kể cả khi người ký đã mở lời mời trước khi hồ sơ kết thúc.
- Không ghi token bí mật vào log hoặc bộ chứng cứ.

### 10.2. Bảng hiệu lực

| Tình huống | Xử lý |
|---|---|
| Lời mời hết hạn, hồ sơ còn hiệu lực | Chỉ lời mời mất hiệu lực; cấp lại theo quyền và PMP-34 |
| Hồ sơ Expired / Rejected / Revoked | Lời mời chưa dùng bị vô hiệu |
| Tạo phiên bản mới | Lời mời phiên bản cũ không áp dụng cho phiên bản mới |
| Token cũ gửi lại | Máy chủ từ chối nếu không còn hiện hành |

### 10.3. Phối hợp PMP-34

PMP-37 xác định hậu quả đối với lời mời/token khi hồ sơ kết thúc; PMP-34 giữ quy tắc tạo, gửi, hết hạn, cấp lại lời mời. Cần đối chiếu: cách xác định lời mời hết hạn, quyền cấp lại, cấp lại có tạo token mới không, cách vô hiệu token cũ, thời điểm kiểm tra khi mở lời mời, xử lý quyết định gửi sau khi hồ sơ kết thúc. Chính sách chưa xác nhận giữ Pending G0-37-10.

---

## 11. Snapshot, version, lịch sử và bộ chứng cứ

### 11.1. Snapshot/version

- Mỗi thao tác xác định `document_version`, `document_sha256`, `snapshot_ref`.
- Không sửa nội dung hồ sơ đang ký; thay nội dung tạo hồ sơ/phiên bản mới liên kết gốc.
- Kết quả phiên bản cũ đánh dấu `superseded`; không dùng `expired`/`rejected` thay cho `superseded` vì đó là các sự kiện nghiệp vụ khác.
- `document_sha256` chỉ kiểm tra nhất quán nội dung, không thay thế ký số hay xác nhận pháp lý.

### 11.2. Thông tin lịch sử cần ghi

Document ID, version, SHA-256, snapshot reference, source document reference, event type, actor, event time, previous status, resulting status, reason/căn cứ, related signing turn, approval reference, invitation/token reference (không chứa secret), business key, replacement reference.

### 11.3. Bộ chứng cứ

1. Ghi nối tiếp (append-only), bất biến sau khi ghi.
2. Không sửa, xóa quyết định đã xảy ra; Revoke không sửa lịch sử.
3. Liên kết được với hồ sơ, lượt ký, snapshot/version, hồ sơ nguồn.
4. Lưu thất bại thì không thông báo hoàn tất khi dữ liệu chưa ghi an toàn.
5. Người không có quyền không đọc/sửa được lịch sử.

### 11.4. Giới hạn về chứng cứ

Tài liệu không khẳng định bản tự xây có chữ ký số hợp lệ, chứng thư số, dấu thời gian tin cậy hoặc giá trị chứng cứ pháp lý. Bản tự xây chỉ được gọi là review/tuyến ký khi chưa có cơ chế chứng minh chữ ký và chứng cứ hợp lệ (`README.md`).

---

## 12. Quyền truy cập và bảo mật

### 12.1. Nhóm quyền dự kiến

Nhóm riêng dự kiến `erp_sign_student.group_student` theo `CUSTOMIZATION.md`; không khẳng định đã tồn tại. Trước khi code phải khai báo: nhóm mới, nhóm native liên quan, quyền hiệu lực khi người dùng thuộc nhiều nhóm (effective groups), owner/company, record rules, attachment/export/RPC. Không giả định cùng nhóm đồng nghĩa đọc được mọi hồ sơ. Không thêm ACL rộng vào model native; dùng ACL/rule native khi chỉ mở rộng field.

### 12.2. Ma trận quyền đề xuất (chờ G0-37-01, 04, 11)

| Tác nhân | Xem hồ sơ | Reject | Gửi yêu cầu Revoke | Thực hiện/phê duyệt Revoke | Xem chứng cứ |
|---|---|---|---|---|---|
| Người khởi tạo (ACT-01) | Theo quyền và phạm vi | Không | Theo chính sách | Không mặc định | Theo quyền |
| Người ký (ACT-02) | Hồ sơ được giao | Đúng người, đúng lượt | Không | Không | Theo quyền |
| Quản lý hồ sơ (ACT-03) | Theo phạm vi quản lý | Theo chính sách | Theo chính sách | Theo chính sách | Theo quyền |
| Hệ thống (ACT-04) | Theo job được duyệt | Không | Không | Chỉ Expire | Ghi nối tiếp |
| Người phê duyệt (ACT-05, đề xuất) | Theo yêu cầu | Không | Không | Phê duyệt nếu G0-37-05 | Theo quyền |

`owner-only` là chính sách Pending G0-37-11, không phải mặc định đã duyệt.

### 12.3. Ma trận kiểm thử quyền

| Đối tượng kiểm thử | Tình huống | Kết quả mong đợi |
|---|---|---|
| Ordinary user đúng group | Thực hiện hành động trong phạm vi quyền | Cho phép theo policy |
| User khác module | Truy cập hồ sơ/hành động Sign | Từ chối |
| Hai user cùng group, khác owner | User B đọc/ghi hồ sơ của A | Từ chối nếu owner-only (Pending G0-37-11) |
| User B – URL, attachment, export, RPC | Truy cập trực tiếp dữ liệu của A | Từ chối |
| Hai company | User company khác truy cập hồ sơ | Từ chối |
| Thu hồi group/quyền | Quyền bị thu hồi khi job đang chạy | Kiểm tra lại quyền hiện hành trước khi công bố |

### 12.4. Yêu cầu kiểm soát

| Mã | Yêu cầu | Mục đích |
|---|---|---|
| SEC-37-01 | Kiểm tra quyền tại máy chủ cho từng hành động | Ngăn truy cập trái phép |
| SEC-37-02 | Kiểm tra quyền khi truy cập URL trực tiếp | Không phụ thuộc giao diện |
| SEC-37-03 | Kiểm tra quyền đọc/tải attachment và export | Bảo vệ dữ liệu hồ sơ |
| SEC-37-04 | Kiểm tra quyền qua RPC/API | Ngăn bỏ qua giao diện |
| SEC-37-05 | Kiểm tra company và owner theo chính sách | Ngăn truy cập chéo phạm vi |
| SEC-37-06 | Kiểm tra trạng thái và version trước khi ghi | Ngăn cập nhật dữ liệu cũ |
| SEC-37-07 | Xử lý transaction khi chuyển trạng thái | Ngăn dữ liệu dở dang |
| SEC-37-08 | Kiểm soát gửi lặp bằng business key | Ngăn xử lý trùng |
| SEC-37-09 | Kiểm tra quyền hiện hành trước khi công bố kết quả job | Tránh dùng quyền đã thu hồi |
| SEC-37-10 | Không dùng `sudo()` để bỏ qua kiểm tra quyền nghiệp vụ | Bảo đảm kiểm soát truy cập |
| SEC-37-11 | Đánh giá quyền hiệu lực từ group, ACL, record rules, owner, company | Tránh cấp quyền quá rộng |
| SEC-37-12 | Job và snapshot cùng transaction | Ngăn job mồ côi |
| SEC-37-13 | Không ghi token/secret vào log hoặc bộ chứng cứ | Bảo vệ thông tin xác thực |
| SEC-37-14 | Chặn token/lời mời cũ tại máy chủ | Ngăn ký trên hồ sơ đã kết thúc |

---

## 13. Xử lý đồng thời và giao dịch

| Trường hợp | Yêu cầu |
|---|---|
| Sign / Revoke | Một kết quả cuối duy nhất; không cùng tồn tại `signed` và `revoked` không giải thích được |
| Sign / Expire | Một kết quả cuối; lượt ký không được ghi sau khi Expired đã được ghi nhận hợp lệ; ưu tiên theo G0-37-07 |
| Expire / Revoke | Không ghi hai trạng thái kết thúc mâu thuẫn |
| Sign / Sign | Không tạo hai quyết định cho cùng lượt ký và version |
| Revoke / Revoke, Expire / Expire | Không tạo sự kiện trùng |

Nguyên tắc kỹ thuật: kiểm tra trạng thái và version trong transaction phía máy chủ; cơ chế kiểm soát đồng thời phù hợp ORM/PostgreSQL; job có idempotency và nhất quán với snapshot; lỗi giữa chừng rollback; không dùng dữ liệu client làm căn cứ duy nhất. Phải kiểm thử bằng giao dịch thực, không chỉ mô phỏng sơ đồ.

---

## 14. Ràng buộc Native / Custom / AI

| Thành phần | Phân loại | Trạng thái |
|---|---|---|
| Odoo 19.0 Community | Native platform | Baseline |
| `base`, `mail` | Native dependencies | Public dependencies dự kiến |
| App Sign | Native nếu bản cài có | Phải xác minh; `sign` không có trong kho Community public đã kiểm tra |
| `erp_sign_student` | Custom add-on | Dự kiến |
| `erp.sign.review` | Custom model đề xuất | Chưa chốt model cuối |
| `erp_sign_student.group_student` | Custom security group đề xuất | Phải thiết kế trước code |
| Reject / Expire / Revoke | Business workflow | Phải ánh xạ vào model/action đã xác minh |
| Snapshot, version, checksum, lịch sử, bộ chứng cứ | Data/Audit | Phải xác định cơ chế lưu thực tế |
| Job/queue Expire | Technical | Phải thiết kế; nếu dùng queue, job và snapshot cùng transaction |
| AI (`SIG-MF-06/07`) | Ngoài phạm vi PMP-37 | Chỉ ghi nhận điểm giao (mục 18.2) |

Nguyên tắc: không tạo shadow core record model; không coi fixture JSON hoặc kết quả chạy ERP.Core gốc là bằng chứng add-on Odoo đã hoạt động; không dùng uninstall làm rollback dữ liệu.

---

## 15. Chính sách G0 đang Pending

Các mục dưới đây phải được xác nhận tại PMP-56. Ghi nhận trong PMP-37 không đồng nghĩa chính sách đã duyệt.

| Mã | Nội dung cần xác nhận | Liên quan |
|---|---|---|
| G0-37-01 | Ai được Reject (ngoài người ký đúng lượt) theo vai trò/trạng thái | PMP-56 |
| G0-37-02 | Lý do bắt buộc nhập hay hệ thống tự sinh (đặc biệt Expire); nội dung tối thiểu | PMP-56 |
| G0-37-03 | Cách tính hạn ký, múi giờ, thời điểm biên, cơ chế/lịch job, hạn của hồ sơ Draft | MF-01, PMP-33, PMP-56 |
| G0-37-04 | Ai được gửi yêu cầu và ai được thực hiện Revoke; vai trò ACT-01/03 | PMP-56 |
| G0-37-05 | Revoke có bắt buộc qua phê duyệt không; ai là người phê duyệt (ACT-05) | PMP-56 |
| G0-37-06 | Hồ sơ đã có một phần chữ ký có được Revoke không | PMP-56 |
| G0-37-07 | Quy tắc phân xử Sign/Revoke, Sign/Expire, Expire/Revoke khi đồng thời | PMP-56 |
| G0-37-08 | Có cho phép tạo hồ sơ thay thế sau Reject/Expire không; quy tắc phiên bản khi sửa nội dung | PMP-56 |
| G0-37-09 | Hồ sơ Completed có được Revoke không; điều kiện, thẩm quyền, hệ quả | PMP-56 |
| G0-37-10 | Cấp lại lời mời, thời hạn lời mời, cách vô hiệu token cũ, xử lý token đã mở trước | PMP-34, PMP-56 |
| G0-37-11 | Phạm vi truy cập: owner-only, company, export/download | PMP-56 |
| G0-37-12 | Lưu giữ lịch sử và bộ chứng cứ sau khi kết thúc: thời gian, quyền tra cứu | PMP-56 |
| G0-37-13 | Đồng bộ hồ sơ nguồn khi phân hệ lỗi: retry, đối soát | PMP-56 |
| G0-37-14 | Phương thức ký/xác minh, giá trị chứng cứ, pháp lý và nhà cung cấp | PMP-56 |
| G0-37-15 | Ngoại lệ mở lại/đổi kết quả hồ sơ đã Rejected/Expired/Revoked | PMP-56 |

Không tự chốt: Revoke Completed (cho phép/cấm), thời hạn và múi giờ, owner-only, ACT-05 bắt buộc, cấp lại lời mời trong mọi trường hợp, giá trị pháp lý của phương thức ký.

---

## 16. Acceptance Criteria (cụ thể hóa SIG-AC-05, SIG-RQ-CORE-05)

Các mã AC dưới đây là mã phân rã của nhóm. AC phụ thuộc G0 chỉ là tiêu chí nghiệm thu cuối sau khi G0 tương ứng được xác nhận.

| Mã AC | Nhóm | Given | When | Then |
|---|---|---|---|---|
| AC-05-01 | Reject hợp lệ | Hồ sơ Waiting/Signing; người dùng là người ký đúng lượt, đủ xác minh, có lý do | Thực hiện Reject | Hồ sơ → Rejected; lưu lý do, người thực hiện, thời điểm; quyết định đã ký giữ nguyên |
| AC-05-02 | Sai người/lượt | Fixture: SIGNER-A order 1 `pending`, SIGNER-B order 2 `signed` | SIGNER-B hoặc người không được giao gửi quyết định/Reject khi chưa đến lượt | Từ chối; record, state, tổng hợp quyết định và quan hệ dữ liệu không bị thay sai |
| AC-05-03 | Không đủ quyền Reject | Tác nhân không có quyền | Gửi yêu cầu qua giao diện, URL trực tiếp hoặc RPC | Từ chối; dữ liệu không đổi |
| AC-05-04 | Thiếu lý do Reject | Chính sách bắt buộc lý do (G0-37-02) | Reject không có lý do | Không ghi nhận Reject; trả lỗi chỉ hành động tiếp theo |
| AC-05-05 | Expire hợp lệ | Hồ sơ Waiting/Signing, vượt hạn ký MF-01 (G0-37-03) | ACT-04 xử lý Expire | Hồ sơ → Expired; lưu căn cứ (hạn ký, thời điểm kiểm tra) và tác nhân hệ thống |
| AC-05-06 | Expire không đủ căn cứ | Hồ sơ chưa đến hạn hoặc không xác định được hạn | Hệ thống/tác nhân yêu cầu Expire | Không kết thúc hồ sơ; trả lỗi hoặc bỏ qua có ghi nhận |
| AC-05-07 | Hồ sơ Completed | Hồ sơ Completed | Yêu cầu Reject hoặc Expire | Không đổi trạng thái; lịch sử Completed không bị sửa |
| AC-05-08 | Revoke hợp lệ | Hồ sơ chưa Completed; tác nhân có quyền; đã duyệt nếu cần | Thực hiện Revoke với lý do | Hồ sơ → Revoked; lưu người yêu cầu, lý do; lượt chưa hoàn thành bị chặn |
| AC-05-09 | Không đủ quyền Revoke | Tác nhân không có quyền thu hồi | Gửi yêu cầu Revoke | Từ chối; không tạo yêu cầu phê duyệt, không đổi dữ liệu |
| AC-05-10 | Chờ phê duyệt | Revoke cần phê duyệt (G0-37-05) | Gửi yêu cầu Revoke | Yêu cầu ở trạng thái chờ; hồ sơ chưa Revoked; lượt ký còn hiệu lực cho đến khi duyệt |
| AC-05-11 | Từ chối phê duyệt | Có yêu cầu Revoke chờ duyệt | Người phê duyệt từ chối | Hồ sơ giữ nguyên trạng thái; ghi kết quả phê duyệt và lý do |
| AC-05-12 | Thiếu lý do/căn cứ Revoke, Expire | Chính sách bắt buộc lý do/căn cứ | Revoke hoặc Expire thiếu lý do/căn cứ | Không ghi nhận sự kiện kết thúc |
| AC-05-13 | Revoke hồ sơ có một phần chữ ký | Một số lượt đã `Signed`; G0-37-06 đã xác nhận | Revoke | Theo G0-37-06; lượt `Signed` được giữ nguyên, các lượt còn lại bị chặn |
| AC-05-14 | Revoke hồ sơ Completed | Hồ sơ Completed | Yêu cầu Revoke | Kết quả theo G0-37-09; chưa xác nhận thì không đổi; lịch sử Completed không bị sửa/xóa |
| AC-05-15 | Sự kiện lên hồ sơ đã kết thúc | Hồ sơ Rejected/Expired/Revoked | Reject, Expire hoặc Revoke tiếp | Không đổi trạng thái; không Revoke lần hai; ngoại lệ theo G0-37-15 |
| AC-05-16 | Chặn ký sau Reject/Expire | Hồ sơ Rejected hoặc Expired | Người ký cố gắng ký tiếp | Từ chối; không tạo quyết định |
| AC-05-17 | Liên kết cũ sau Revoke | Hồ sơ Revoked | Người ký mở liên kết cũ và ký (SIG-AC-05) | Từ chối; không ký thêm được |
| AC-05-18 | Bảo toàn quyết định | Hồ sơ đã có một hoặc nhiều quyết định | Reject, Expire hoặc Revoke hợp lệ | Quyết định trước đó không bị xóa hoặc ghi đè |
| AC-05-19 | Chặn lượt chưa hoàn thành | Hồ sơ có lượt `Not yet turn`/`Ready`, kể cả nhánh song song | Hồ sơ kết thúc | Các lượt đó bị chặn (Cancelled/Blocked theo thiết kế); lượt `Signed`/`Rejected` giữ nguyên |
| AC-05-20 | Vô hiệu lời mời | Hồ sơ kết thúc còn lời mời/token chưa dùng | Dùng lời mời/token | Từ chối; không có quyết định ký |
| AC-05-21 | Token đã mở trước | Người ký mở lời mời trước khi hồ sơ kết thúc | Gửi quyết định sau khi kết thúc | Máy chủ kiểm tra lại trạng thái, từ chối |
| AC-05-22 | Lời mời hết hạn ≠ hồ sơ hết hạn | Lời mời hết hạn, hồ sơ còn hiệu lực | Người ký dùng lời mời | Chỉ lời mời mất hiệu lực; hồ sơ không Expired; cấp lại theo quyền và PMP-34 |
| AC-05-23 | Lượt ký đến muộn | Hồ sơ cũ đã kết thúc, có hồ sơ thay thế | Lượt ký cũ gửi quyết định | Không áp lên hồ sơ thay thế |
| AC-05-24 | Sửa nội dung | Hồ sơ đang ký cần sửa nội dung | Thu hồi và tạo bản thay thế | Tạo hồ sơ/phiên bản mới liên kết hồ sơ gốc; file/hồ sơ gốc không bị sửa |
| AC-05-25 | Version đổi | Yêu cầu tạo trên snapshot v1; hồ sơ sửa thành v2 (kể cả giữa job) | Kết quả v1 được xử lý | Kết quả v1 `superseded`; không áp lên v2 |
| AC-05-26 | Checksum/snapshot | Snapshot có `document_sha256` | Nội dung đổi hoặc checksum không khớp | Không coi là cùng snapshot; kết quả cũ không áp sai version |
| AC-05-27 | Race Sign/Revoke | Hai yêu cầu đồng thời trên cùng hồ sơ/version | Xử lý đồng thời | Một kết quả cuối duy nhất; không có `signed` và `revoked` không giải thích |
| AC-05-28 | Race Sign/Expire | Ký và job Expire đồng thời | Xử lý đồng thời | Một kết quả cuối nhất quán theo G0-37-07 |
| AC-05-29 | Race Expire/Revoke | Job Expire và yêu cầu Revoke đồng thời | Xử lý đồng thời | Không ghi hai trạng thái kết thúc mâu thuẫn |
| AC-05-30 | Gửi lặp | Sự kiện đã xử lý thành công | Gửi lại cùng business key | Không tạo tác động nghiệp vụ trùng |
| AC-05-31 | Job/queue lặp | Job Expire giao lặp, retry | Các lần chạy cùng business key | Một sự kiện, một tác động |
| AC-05-32 | Rollback | Lỗi giữa quá trình xử lý | Transaction rollback | Không trạng thái dở dang, không job mồ côi, không quan hệ dữ liệu sai |
| AC-05-33 | Quyền bị thu hồi khi job chạy | Job đang xử lý; quyền/group bị thu hồi | Job chuẩn bị công bố kết quả | Kiểm tra lại quyền hiện hành; không dùng quyền cũ |
| AC-05-34 | Owner/company/export | User B cùng group nhưng khác owner; user company khác (nếu owner-only theo G0-37-11) | Truy cập hồ sơ, attachment, export, RPC | Từ chối; không lộ nội dung |
| AC-05-35 | Bộ chứng cứ | Hồ sơ kết thúc | Ghi bộ chứng cứ / lưu thất bại | Ghi nối tiếp, không sửa/xóa; lưu thất bại thì không báo hoàn tất |
| AC-05-36 | Đồng bộ hồ sơ nguồn | Hồ sơ kết thúc, có `source_document_ref` | Gửi kết quả về phân hệ nguồn | Trạng thái nguồn cập nhật theo mã nguồn và mã sự kiện |
| AC-05-37 | Lỗi đồng bộ | Phân hệ nguồn lỗi/tắt | Gửi kết quả | Không báo thành công; giữ lỗi và trạng thái đối soát; retry không tạo bản ghi trùng |
| AC-05-38 | Phản hồi người dùng | Sự kiện thành công hoặc thất bại | Hệ thống trả kết quả | Thông báo rõ kết quả và hành động tiếp theo; không hiển thị thành công khi transaction thất bại |
| AC-05-39 | Lịch sử đầy đủ | Hồ sơ kết thúc hợp lệ | Xem lịch sử sự kiện | Có tác nhân, thời điểm, trạng thái trước/sau, lý do/căn cứ, version, checksum, business key |

### 16.1. Điều kiện nghiệm thu bắt buộc

- Phân biệt rõ Reject, Expire, Revoke; hồ sơ kết thúc có lý do/căn cứ và tác nhân.
- Không mất quyết định đã phát sinh; liên kết cũ không cho ký sau khi thu hồi.
- Lượt ký và lời mời cũ không tác động hồ sơ thay thế hoặc hồ sơ đã kết thúc.
- Race Sign/Expire/Revoke có kết quả cuối nhất quán.
- Quyền kiểm tra tại máy chủ qua giao diện, URL, RPC, attachment, export, job.
- Có bằng chứng kiểm thử thực (TransactionCase/HttpCase) và dữ liệu mẫu; mô tả yêu cầu không thay bằng chứng kiểm thử (`REQUIREMENTS.md` mục 10).

---

## 17. Requirement Traceability Matrix

### 17.1. Nguồn → thành phần PMP-37

| Nguồn | Business Rule | Main Flow | FR | AC |
|---|---|---|---|---|
| SIG-BR-04 | BRR-05-01..14 | SIG-MF-05 | FR-05-01..18 | AC-05-01..39 |
| SIG-UR-05 | BRR-05-01..14 | SIG-MF-05 | FR-05-01..18 | AC-05-01..39 |
| SIG-FR-05 | BRR-05-01..05, 07, 10, 11 | SIG-MF-05 bước 1–14 | FR-05-01..11, 15 | AC-05-01..24 |
| SIG-RQ-CORE-05 | BRR-05-06, 13, 14 | SIG-MF-05 bước 7 | FR-05-12, 13, 16, 18 | AC-05-25..33 |
| SIG-AC-05 | BRR-05-03, 04 | SIG-MF-05 bước 9, 10 | FR-05-08, 09 | AC-05-16, 17, 20, 21 |

### 17.2. BRR → FR → AC

| BRR | FR | AC | G0 |
|---|---|---|---|
| BRR-05-01 | FR-05-01, 02, 03 | AC-05-03, 07, 09, 15 | G0-37-01, 04, 15 |
| BRR-05-02 | FR-05-07 | AC-05-04, 12, 39 | G0-37-02 |
| BRR-05-03 | FR-05-08 | AC-05-16, 17, 19 | — |
| BRR-05-04 | FR-05-09 | AC-05-20, 21 | G0-37-10 |
| BRR-05-05 | FR-05-03, 10 | AC-05-07, 13, 14, 18 | G0-37-06, 09 |
| BRR-05-06 | FR-05-12 | AC-05-27, 28, 29 | G0-37-07 |
| BRR-05-07 | FR-05-04 | AC-05-01, 02 | G0-37-01 |
| BRR-05-08 | FR-05-02, 18 | AC-05-03, 09, 33, 34 | G0-37-11 |
| BRR-05-09 | FR-05-15 | AC-05-22 | G0-37-10 |
| BRR-05-10 | FR-05-10 | AC-05-18, 35 | G0-37-12 |
| BRR-05-11 | FR-05-11 | AC-05-23, 24 | G0-37-08 |
| BRR-05-12 | FR-05-14 | AC-05-36, 37 | G0-37-13 |
| BRR-05-13 | FR-05-16, 18 | AC-05-30, 31, 32 | — |
| BRR-05-14 | FR-05-13 | AC-05-25, 26 | — |

### 17.3. FR → AC → SEC

| FR | AC | SEC |
|---|---|---|
| FR-05-01 | AC-05-01, 05, 08, 15 | SEC-37-01 |
| FR-05-02 | AC-05-03, 09, 34 | SEC-37-01..05, 10, 11 |
| FR-05-03 | AC-05-07, 14, 15 | SEC-37-06 |
| FR-05-04 | AC-05-01, 02, 04 | SEC-37-01 |
| FR-05-05 | AC-05-05, 06 | SEC-37-09 |
| FR-05-06 | AC-05-08..11, 13 | SEC-37-01, 05 |
| FR-05-07 | AC-05-04, 12, 39 | SEC-37-13 |
| FR-05-08 | AC-05-16, 17, 19 | SEC-37-14 |
| FR-05-09 | AC-05-20, 21 | SEC-37-13, 14 |
| FR-05-10 | AC-05-18, 35 | SEC-37-07 |
| FR-05-11 | AC-05-23, 24 | SEC-37-06 |
| FR-05-12 | AC-05-27, 28, 29 | SEC-37-06, 07 |
| FR-05-13 | AC-05-25, 26 | SEC-37-06 |
| FR-05-14 | AC-05-36, 37 | SEC-37-07 |
| FR-05-15 | AC-05-22 | SEC-37-14 |
| FR-05-16 | AC-05-30, 32 | SEC-37-07, 08 |
| FR-05-17 | AC-05-38 | — |
| FR-05-18 | AC-05-31, 33 | SEC-37-09, 12 |

### 17.4. Kiểm tra độ bao phủ

| Nhóm | Số lượng | Ghi chú |
|---|---:|---|
| Business Rule chi tiết (BRR) | 14 | Mỗi BRR có FR và AC |
| Functional Requirement | 18 | Mỗi FR có AC |
| Acceptance Criteria | 39 | Mỗi AC xuất hiện trong ít nhất một dòng RTM |
| Alternative Flow | 16 | Mỗi AF có AC |
| Exception Flow | 10 | Mỗi EX có AC |
| SEC | 14 | Ánh xạ sang AC |
| G0 | 15 | Pending |
| Main Flow Diagram | 1 | Mermaid + Draw.io + SVG |

---

## 18. Rủi ro và hạn chế

### 18.1. Rủi ro

| Mã | Rủi ro | Biện pháp |
|---|---|---|
| RISK-37-01 | Revoke hồ sơ Completed chưa có chính sách | Giữ Pending G0-37-09 |
| RISK-37-02 | Thời hạn, múi giờ, job Expire chưa chốt | Đối chiếu MF-01, PMP-33, PMP-56 |
| RISK-37-03 | Token cũ vẫn dùng được | Kiểm tra tại máy chủ; phối hợp PMP-34 |
| RISK-37-04 | Race Sign/Expire/Revoke | Transaction và version check; kiểm thử đồng thời thực |
| RISK-37-05 | Hồ sơ nguồn lệch trạng thái do lỗi đồng bộ | Lưu lỗi và đối soát |
| RISK-37-06 | Owner-only chưa duyệt, có thể chặn nhầm hoặc lộ dữ liệu | Giữ Pending G0-37-11 |
| RISK-37-07 | Tên model/field/state chưa xác minh | Xác minh trên Odoo 19.0 trước khi code |
| RISK-37-08 | Bộ chứng cứ ghi không đầy đủ | Kiểm thử append-only và rollback |
| RISK-37-09 | Job mồ côi khi transaction tạo job bị rollback | Job và snapshot cùng transaction |

### 18.2. Hạn chế

- `document_sha256`, `snapshot_ref`, `source_document_ref` là tên mô tả yêu cầu, chưa xác nhận là field có sẵn.
- `Cancelled`, `Blocked` là trạng thái đề xuất.
- Chưa xác minh model, action, ACL, record rule, XML ID của add-on; tài liệu chưa chứng minh add-on đã cài đặt, chạy hoặc kiểm thử trên Odoo.
- Điểm giao với AI: khi hồ sơ kết thúc hoặc nguồn/quyền đổi, các đề nghị AI của `SIG-MF-06/07` gắn với hồ sơ đó không còn hiện hành (expired) theo `REQUIREMENTS.md` mục 13; chi tiết thuộc tài liệu AI, không triển khai trong PMP-37. AI chỉ là gợi ý, không có quyền ký (SIG-RQ-CORE-03).
- Không khẳng định bất kỳ module bên ngoài nào đáp ứng toàn bộ yêu cầu.

---

## 19. Change Log

| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 21/12/2026 | Bản dự thảo ban đầu: định nghĩa ba tình huống, BR, Main Flow, FR, AC, RTM |
| v0.2 | 21/12/2026 | Thêm snapshot/version/checksum, AC bảo mật và job, ma trận quyền |
| v0.3 | 21/12/2026 | Thêm lời mời/token, G0-37-09 (Completed + Revoke), race ba chiều, bộ chứng cứ, hồ sơ nguồn, rủi ro |
| v0.4 | 21/12/2026 | Khôi phục bảng so sánh ba tình huống, ACT-04, Native/Custom và ma trận quyền hiệu lực; bổ sung Reject đúng người/đúng lượt (BRR-05-07); mở rộng G0 lên 15 mục (đánh số lại so với v0.3); thêm AC cho từng AF/EX (39 AC); RTM theo từng BRR/FR/SEC; sửa Main Flow và Mermaid (kiểm tra version/xung đột chung cho cả ba sự kiện); bỏ nội dung ngoài nguồn (`sign_oca`, Sign Admin); thêm sơ đồ Draw.io và SVG; viết lại checklist theo hướng dẫn Fork/PR |
**Ghi chú:** Các phiên bản v0.1 đến v0.3 là các bản nháp nội bộ, được sử dụng trong quá trình phân tích, bổ sung và hiệu chỉnh yêu cầu. Các phiên bản này không phải bản phát hành chính thức để review hoặc nghiệm thu. Phiên bản v0.4 là bản được tổng hợp và chỉnh sửa sau các vòng rà soát.

**Kết luận:** PMP-37 v0.4 đặc tả Reject, Expire và Revoke theo `SIG-UR-05`/`SIG-MF-05`, kèm lời mời/token, snapshot/version/checksum, bộ chứng cứ, quyền truy cập, đồng thời, liên phân hệ, AC cho từng ngoại lệ và RTM. Các chính sách G0 chưa xác nhận vẫn Pending; các tên model, field, state chỉ là đề xuất. Tài liệu chỉ được xem là hoàn tất sau khi reviewer kiểm tra và xác nhận.
