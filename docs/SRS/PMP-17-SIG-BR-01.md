# PMP-17 – SIG-BR-01: Quản lý quy trình hồ sơ ký

> **Phiên bản:** v0.2 – Draft for Review  
> **Phạm vi:** Business Requirement cấp nghiệp vụ cho quy trình chuẩn bị
> và điều phối hồ sơ ký trong PoC Odoo Sign ERP.  
> **Căn cứ chính:** `REQUIREMENTS.md` và `PMP-56-Business-Policy-G0.md`
> v0.5 trên branch `PMP-56-business-policy-g0`.  
> **Lưu ý:** Tài liệu mô tả yêu cầu nghiệp vụ; không phải bằng chứng
> chức năng đã được lập trình, kiểm thử, tích hợp hoặc xác nhận pháp lý.

## 1. Thông tin tài liệu

| Thuộc tính            | Nội dung                                                                                                                                                                  |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Dự án                 | CNPM 2026 – Odoo Sign ERP                                                                                                                                                 |
| Học phần              | Công nghệ phần mềm – 122005                                                                                                                                               |
| Mã nhiệm vụ           | PMP-17                                                                                                                                                                    |
| Mã yêu cầu nghiệp vụ  | SIG-BR-01                                                                                                                                                                 |
| Tên yêu cầu           | Quản lý quy trình hồ sơ ký                                                                                                                                                |
| Sprint                | Sprint 2                                                                                                                                                                  |
| Người phụ trách       | Trần Đình Thành                                                                                                                                                           |
| Reviewer              | Theo phân công thực tế trên Jira                                                                                                                                          |
| Ngày lập              | 25/12/2026                                                                                                                                                                |
| Ngày cập nhật         | 25/12/2026                                                                                                                                                                |
| Phiên bản             | v0.2                                                                                                                                                                      |
| Trạng thái tài liệu   | Draft – chờ review                                                                                                                                                        |
| Baseline kỹ thuật     | Odoo 19.0 Community                                                                                                                                                       |
| Add-on dự kiến        | `erp_sign_student`                                                                                                                                                        |
| Repository            | `project_management_plan_cnpm_2026`                                                                                                                                       |
| Branch dự kiến        | `PMP-17-sig-br-01-v2`                                                                                                                                                     |
| Jira                  | [PMP-17](https://dinhthanh413.atlassian.net/browse/PMP-17)                                                                                                                |
| Chính sách tham chiếu | [PMP-56 – Business Policy G0](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/PMP-56-business-policy-g0/docs/SRS/PMP-56-Business-Policy-G0.md) |

## 2. Mục đích và bối cảnh nghiệp vụ

### 2.1. Bối cảnh

Quy trình ký tài liệu có thể liên quan đến người khởi tạo, người xem
xét, người ký và người quản lý hồ sơ. Trước khi phát hành yêu cầu ký,
người khởi tạo cần xác định tài liệu sử dụng, phiên bản tài liệu, người
tham gia, vai trò, tuyến xử lý và nội dung cần xác nhận.

Nếu các thông tin này được quản lý rời rạc, có thể phát sinh các rủi ro
như gửi nhầm tài liệu, thiếu người tham gia, sai vai trò, không rõ thứ
tự xử lý hoặc không xác định được trách nhiệm khi hồ sơ bị trả lại. Đây
là các rủi ro nghiệp vụ cần được xem xét và kiểm soát; tài liệu không
khẳng định mọi doanh nghiệp đều đang gặp các vấn đề này.

### 2.2. Vấn đề nghiệp vụ

| Mã        | Vấn đề                                                | Hệ quả có thể xảy ra                              | Nhu cầu kiểm soát                              |
|-----------|-------------------------------------------------------|---------------------------------------------------|------------------------------------------------|
| BR-ISS-01 | Không xác định rõ tài liệu và phiên bản đưa vào hồ sơ | Người tham gia có thể xử lý nhầm bản              | Gắn hồ sơ với tài liệu/phiên bản xác định      |
| BR-ISS-02 | Thiếu thông tin người tham gia hoặc vai trò           | Không rõ ai chịu trách nhiệm xử lý                | Khai báo và kiểm tra người tham gia, vai trò   |
| BR-ISS-03 | Không thể hiện rõ tuyến xử lý                         | Hồ sơ có thể chuyển sai lượt hoặc sai nhóm        | Cấu hình tuyến theo baseline PoC               |
| BR-ISS-04 | Không xác định vị trí/trường cần xác nhận             | Người tham gia không rõ vị trí thao tác           | Khai báo vị trí hoặc trường cần xác nhận       |
| BR-ISS-05 | Hồ sơ thiếu dữ liệu vẫn được chuyển bước              | Phải sửa hoặc chuẩn bị lại hồ sơ                  | Kiểm tra tính đầy đủ trước khi lưu/chuyển bước |
| BR-ISS-06 | Không kiểm soát quyền trên tài liệu/hồ sơ             | Người dùng có thể thao tác ngoài phạm vi được cấp | Kiểm tra quyền ở phía máy chủ                  |

### 2.3. Mục tiêu nghiệp vụ

1.  Chuẩn hóa thông tin cần có khi chuẩn bị hồ sơ ký.
2.  Bảo đảm hồ sơ gắn với đúng tài liệu và phiên bản.
3.  Xác định rõ người tham gia, vai trò và trách nhiệm xử lý.
4.  Cấu hình tuyến xử lý phù hợp với chính sách PoC đã được Trưởng nhóm
    lựa chọn.
5.  Phát hiện dữ liệu thiếu, sai quyền hoặc cấu hình không hợp lệ trước
    khi chuyển hồ sơ sang bước phát hành.
6.  Tạo đầu vào có thể truy vết cho các yêu cầu chi tiết tiếp theo.

## 3. Phát biểu Business Requirement

### SIG-BR-01 – Quản lý quy trình hồ sơ ký

Hệ thống phải hỗ trợ người dùng có thẩm quyền chuẩn bị và điều phối hồ
sơ ký trên một tài liệu và phiên bản xác định; khai báo người khởi tạo,
người tham gia, vai trò, tuyến xử lý và vị trí hoặc nội dung cần xác
nhận; lựa chọn phương thức xác minh và thời hạn theo Policy Baseline
PoC; kiểm tra quyền truy cập, tính đầy đủ và tính nhất quán của cấu hình
trước khi lưu hồ sơ nháp hoặc bàn giao sang quy trình phát hành lời mời.

Hồ sơ được chuẩn bị phải thể hiện được tài liệu nguồn, thông tin phiên
bản/toàn vẹn, người khởi tạo, người tham gia, trách nhiệm và cấu hình
tuyến để hỗ trợ theo dõi và truy vết ở các bước tiếp theo.

**Kết quả nghiệp vụ:** Hồ sơ ký được chuẩn bị nhất quán, có thể rà soát
trước khi phát hành và có đủ thông tin để chuyển sang quy trình phát
hành lời mời, xác minh và thực hiện quyết định ký.

## 4. Phạm vi nghiệp vụ

### 4.1. Trong phạm vi (In Scope)

1.  Tiếp nhận hoặc lựa chọn tài liệu cần đưa vào hồ sơ ký từ nguồn được
    phép truy cập.
2.  Xác định tài liệu và phiên bản cụ thể; ghi nhận thông tin nhận
    diện/toàn vẹn theo thiết kế được phê duyệt.
3.  Xác định người khởi tạo và những người tham gia hồ sơ.
4.  Khai báo vai trò và trách nhiệm của từng người tham gia.
5.  Thiết lập tuyến xử lý theo mô hình được lựa chọn trong Policy
    Baseline PoC.
6.  Xác định vị trí hoặc trường thông tin cần người tham gia xác nhận.
7.  Lựa chọn phương thức xác minh phù hợp với loại người ký và thông tin
    liên hệ đã khai báo.
8.  Khai báo thời hạn theo chính sách/cấu hình được chốt; không tự đặt
    thời hạn mặc định khi PMP-56 chưa quy định.
9.  Kiểm tra quyền truy cập, dữ liệu bắt buộc, phiên bản tài liệu và
    tính hợp lệ của tuyến.
10. Lưu hồ sơ ở trạng thái nháp khi dữ liệu đáp ứng điều kiện.
11. Bàn giao thông tin hồ sơ sang quy trình phát hành lời mời và theo
    dõi các bước tiếp theo.

### 4.2. Ngoài phạm vi (Out of Scope)

| Nội dung                                                       | Nơi xử lý                                    | Ranh giới của SIG-BR-01                                     |
|----------------------------------------------------------------|----------------------------------------------|-------------------------------------------------------------|
| Tiêu chí định danh, xác minh và chống giả mạo người ký         | SIG-BR-02 / PMP-18; SIG-UR-02 / PMP-34       | BR-01 chỉ xác định nhu cầu cấu hình phương thức xác minh    |
| Phát hành lời mời, tạo token và xác minh trong phiên ký        | SIG-UR-02 / PMP-34                           | Bàn giao hồ sơ đã chuẩn bị; không đặc tả chi tiết token/OTP |
| Người ký xem tài liệu và thực hiện quyết định ký               | SIG-UR-03 / PMP-35                           | Không đặc tả thao tác ký chi tiết                           |
| Hoàn thành tuyến và lưu bộ chứng cứ                            | SIG-BR-03 / PMP-19; SIG-UR-04 / PMP-36       | Không đặc tả việc xác nhận hoàn tất hoặc xuất bộ chứng cứ   |
| Từ chối, hết hạn, hủy/thu hồi và xử lý xung đột trạng thái     | SIG-BR-04 / PMP-20; SIG-UR-05 / PMP-37       | Không đặc tả vòng đời kết thúc hồ sơ                        |
| AI trích xuất hoặc đánh dấu sai khác điều khoản                | SIG-BR-05 / PMP-21; SIG-UR-06/07 / PMP-38/39 | Không tự động đưa quyết định AI vào quy trình ký            |
| Thiết kế chi tiết database, API, UI, model và lập trình addon  | Software Design / Software Programming       | Thuộc tài liệu và nhiệm vụ kỹ thuật tương ứng               |
| Tích hợp nhà cung cấp chữ ký số hoặc xác nhận hiệu lực pháp lý | Ngoài phạm vi PoC theo PMP-56                | Không tuyên bố đã tích hợp hoặc có hiệu lực pháp lý         |

### 4.3. Ranh giới với các Business Requirement khác

- **SIG-BR-01:** chuẩn bị tài liệu, phiên bản, người tham gia, vai trò,
  tuyến xử lý và cấu hình hồ sơ.
- **SIG-BR-02:** phát hành lời mời và xác minh người ký.
- **SIG-BR-03:** thực hiện quyết định ký, hoàn thành tuyến và lưu chứng
  cứ.
- **SIG-BR-04:** xử lý từ chối, hết hạn, hủy/thu hồi và xung đột trạng
  thái.
- **SIG-BR-05:** hỗ trợ AI trong phạm vi trích xuất và rà soát điều
  khoản.

Một số quy tắc có liên hệ chéo nhưng không được sao chép thành yêu cầu
độc lập trùng nghĩa. Mỗi yêu cầu chi tiết phải giữ mã truy vết về đúng
BR/UR/FR/MF/RQ/AC.

## 5. Các bên liên quan và trách nhiệm nghiệp vụ

| Vai trò                           | Trách nhiệm ở mức nghiệp vụ                                                                  | Giới hạn                                                     |
|-----------------------------------|----------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| Người khởi tạo (Requester)        | Chọn tài liệu, chuẩn bị hồ sơ, khai báo người tham gia và cấu hình tuyến theo quyền được cấp | Không được vượt qua điều kiện xác minh hoặc quyền truy cập   |
| Người xem xét (Reviewer)          | Xem xét hồ sơ/tài liệu theo tuyến được giao                                                  | Vai trò xem xét không mặc nhiên là vai trò ký                |
| Người ký (Signer)                 | Xử lý đúng lượt ký được giao và đúng phiên bản tài liệu                                      | Không được thao tác trên hồ sơ/lượt không được cấp quyền     |
| Quản lý hồ sơ (Manager)           | Theo dõi và quản lý hồ sơ trong phạm vi được phân công                                       | Không mặc nhiên có quyền ký thay người khác                  |
| Quản trị hệ thống (Administrator) | Quản lý cấu hình kỹ thuật và quyền hệ thống                                                  | Quyền quản trị kỹ thuật không tự động tạo quyền ký nghiệp vụ |

Các vai trò và nguyên tắc phân quyền phải được đối chiếu với
SIG-G0-DEC-08. Ma trận quyền chi tiết/ACL/record rules là đầu ra thiết
kế và kiểm thử; không coi bảng vai trò nghiệp vụ này là cấu hình ACL đã
triển khai.

## 6. Quy trình nghiệp vụ mức cao

### 6.1. Tiền điều kiện

- Người khởi tạo đã được xác thực và có quyền sử dụng tài liệu.
- Tài liệu nguồn có thể truy cập và xác định được phiên bản.
- Các thông tin chính sách cần dùng đã được đối chiếu với PMP-56 v0.5.
- Người tham gia và tuyến xử lý nằm trong phạm vi PoC đã lựa chọn.

### 6.2. Luồng chính

| Bước | Tác nhân       | Hoạt động                                                               | Kết quả mong đợi                        |
|------|----------------|-------------------------------------------------------------------------|-----------------------------------------|
| 1    | Người khởi tạo | Chọn tài liệu cần ký                                                    | Xác định tài liệu nguồn                 |
| 2    | Hệ thống       | Kiểm tra quyền và ghi nhận thông tin phiên bản/toàn vẹn                 | Tài liệu đủ điều kiện sử dụng           |
| 3    | Người khởi tạo | Khai báo người tham gia và vai trò                                      | Danh sách người tham gia rõ trách nhiệm |
| 4    | Người khởi tạo | Thiết lập tuyến xử lý theo baseline PoC                                 | Tuyến xử lý được khai báo               |
| 5    | Người khởi tạo | Xác định vị trí/trường cần xác nhận                                     | Cấu hình nội dung cần thao tác          |
| 6    | Người khởi tạo | Chọn phương thức xác minh và khai báo thời hạn theo chính sách          | Cấu hình phục vụ bước phát hành         |
| 7    | Hệ thống       | Kiểm tra dữ liệu bắt buộc, quyền, phiên bản và tính nhất quán của tuyến | Phát hiện lỗi trước khi chuyển bước     |
| 8    | Người khởi tạo | Lưu hồ sơ nháp hoặc bàn giao sang quy trình phát hành                   | Hồ sơ được lưu với trạng thái phù hợp   |

Bảng trên mô tả quy trình nghiệp vụ mức cao. Main Flow, Alternative Flow
và điều kiện chi tiết phải đối chiếu SIG-UR-01/SIG-MF-01 trong PMP-33;
không thay thế sơ đồ luồng chi tiết.

### 6.3. Luồng thay thế và ngoại lệ mức nghiệp vụ

| Mã        | Tình huống                                                    | Hành vi mong đợi                                  |
|-----------|---------------------------------------------------------------|---------------------------------------------------|
| BR-ALT-01 | Người khởi tạo không có quyền với tài liệu                    | Từ chối thao tác; không tạo hồ sơ hợp lệ          |
| BR-ALT-02 | Tài liệu thay đổi trong lúc chuẩn bị                          | Yêu cầu xác định lại phiên bản trước khi tiếp tục |
| BR-ALT-03 | Thiếu thông tin người tham gia                                | Yêu cầu bổ sung trước khi lưu hồ sơ hợp lệ        |
| BR-ALT-04 | Người tham gia không hợp lệ hoặc trùng ngoài quy tắc cho phép | Hiển thị lỗi và yêu cầu điều chỉnh                |
| BR-ALT-05 | Tuyến xử lý không phù hợp baseline                            | Không cho chuyển bước; nêu rõ cấu hình cần sửa    |
| BR-ALT-06 | Người dùng không đủ quyền sửa hồ sơ                           | Từ chối cập nhật và giữ nguyên dữ liệu hiện có    |

### 6.4. Hậu điều kiện

- Hồ sơ nháp được lưu cùng thông tin tài liệu, phiên bản, người khởi tạo
  và cấu hình tuyến.
- Hồ sơ chưa đạt kiểm tra không được coi là sẵn sàng phát hành.
- Hồ sơ đủ điều kiện có thể được bàn giao sang SIG-UR-02/SIG-MF-02.
- Việc thay đổi nội dung tài liệu phải tuân thủ quy tắc versioning và
  phát hành lại tại DEC-05; không âm thầm thay file của hồ sơ đã đưa vào
  tuyến.

## 7. Business Rules liên quan

Các quy tắc dưới đây được tham chiếu từ Business Rules Register trong
PMP-56 v0.5. Trạng thái `Specified` nghĩa là quy tắc đã được nêu trong
tài liệu nguồn; không tự động đồng nghĩa đã được kiểm thử hoặc có xác
nhận chuyên môn/bên ngoài.

| Mã quy tắc    | Nội dung áp dụng cho SIG-BR-01                                                             | Nguồn / quyết định liên quan |
|---------------|--------------------------------------------------------------------------------------------|------------------------------|
| SIG-G0-BRR-01 | Người khởi tạo phải có quyền sử dụng tài liệu và phiên bản được chọn                       | PMP-56 §5.1; DEC-08          |
| SIG-G0-BRR-02 | Hồ sơ ký phải gắn với phiên bản và checksum xác định                                       | PMP-56 §5.1; DEC-05          |
| SIG-G0-BRR-03 | Không thay đổi file gốc của hồ sơ đang ký; thay nội dung phải tạo hồ sơ hoặc phiên bản mới | PMP-56 §5.1; DEC-05          |
| SIG-G0-BRR-04 | Tuyến ký phải xác định người ký, vai trò, thứ tự và vị trí/phần cần xác nhận               | PMP-56 §5.1; DEC-03          |
| SIG-G0-BRR-05 | Người ký không hợp lệ phải được yêu cầu chỉnh sửa trước khi lưu hồ sơ hợp lệ               | PMP-56 §5.1; DEC-02, DEC-08  |
| SIG-G0-BRR-06 | Hồ sơ phải có phương thức xác minh và hạn ký theo chính sách được chốt                     | PMP-56 §5.1; DEC-02, DEC-04  |

## 8. Đối chiếu PMP-56 v0.5 – Policy Baseline và Gate G0

### 8.1. Trạng thái và nguyên tắc sử dụng

PMP-56 v0.5 trên branch `PMP-56-business-policy-g0` ghi nhận:

- 13/13 quyết định `SIG-G0-DEC-01..13` đã được Trưởng nhóm lựa
  chọn/adopted cho phạm vi PoC.
- Trạng thái tài liệu là
  `Updated Draft – PoC decision baseline adopted`.
- Gate G0 được ghi nhận là **Conditional Go – core Sign PoC; AI training
  No-Go pending eligible data**.
- Việc Adopted for PoC là quyết định quản lý phạm vi đồ án của Trưởng
  nhóm; không phải xác nhận của doanh nghiệp bên ngoài, phê duyệt pháp
  lý hoặc chứng nhận sản phẩm.
- Gate G0 Conditional Go cho phép tiếp tục thiết kế/triển khai Sign core
  trong phạm vi PoC; không có nghĩa toàn bộ chức năng đã build, test
  hoặc sẵn sàng production.
- Hai chức năng AI tiếp tục ở mức thiết kế/chuẩn bị dữ liệu; chưa được
  bắt đầu huấn luyện khi chưa đáp ứng điều kiện dữ liệu, quyền sử dụng,
  playbook/schema, tài nguyên và protocol.

### 8.2. Các quyết định tác động trực tiếp đến SIG-BR-01

| Quyết định                         | Baseline/định hướng được ghi trong PMP-56 v0.5                                                                                                                                          | Tác động tới SIG-BR-01                                                                                                            |
|------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| SIG-G0-DEC-01 – Phương thức ký     | PoC ưu tiên ký ảnh có xác thực OTP SMS hoặc Email. Đây là phương án Adopted for PoC; xác nhận pháp lý chính thức nằm ngoài PoC.                                                         | Hồ sơ phải ghi rõ phương thức ký/xác minh dự kiến; không gọi ký ảnh OTP là chữ ký số.                                             |
| SIG-G0-DEC-02 – Mức xác minh       | Người dùng nội bộ dùng tài khoản Odoo và quyền theo hồ sơ; người ký bên ngoài dùng lời mời kết hợp SMS OTP/Email OTP theo phương án PoC; token có hạn, dùng một lần và có giới hạn thử. | Hồ sơ phải khai báo người ký và thông tin liên hệ/kênh xác minh cần thiết; chi tiết phát hành và OTP thuộc SIG-BR-02.             |
| SIG-G0-DEC-03 – Thứ tự ký          | Adopted for PoC theo định hướng Hybrid Signing Workflow; các thành viên cùng thứ tự có thể xử lý song song; phân biệt Reviewer và Signer; không bỏ qua bước bắt buộc.                   | Không ghi PoC chỉ hỗ trợ tuần tự. Tuyến phải thể hiện thứ tự/nhóm xử lý và vai trò phù hợp baseline.                              |
| SIG-G0-DEC-04 – Thời hạn           | Thời hạn hồ sơ/lời mời cần cấu hình được; các mốc 30/90/7 ngày chỉ là tham khảo, chưa mặc định thành tham số dự án.                                                                     | Hồ sơ khai báo thời hạn theo cấu hình/chính sách đã chọn; không tự đặt số ngày mặc định.                                          |
| SIG-G0-DEC-05 – Phát hành lại      | Phân biệt gửi lại lời mời, thay người thực hiện, ủy quyền/chuyển tiếp và tạo phiên bản/hồ sơ mới; vô hiệu quyền/token cũ khi thay thế theo điều kiện tương ứng.                         | BR-01 phải bảo toàn ranh giới giữa sửa cấu hình nháp và thay đổi hồ sơ/phiên bản sau phát hành.                                   |
| SIG-G0-DEC-08 – Phân quyền         | Định hướng RBAC kết hợp record-level access; các vai trò Creator/Reviewer/Signer/Manager; kiểm tra server-side; Admin không mặc nhiên ký thay.                                          | Chỉ người có quyền mới được tạo/sửa hồ sơ và cấu hình tuyến trong phạm vi được cấp. Ma trận ACL chi tiết thuộc thiết kế/kiểm thử. |
| SIG-G0-DEC-11 – Native/Custom Odoo | Baseline Odoo 19 Community kết hợp custom add-on `erp_sign_student`; khảo sát `sign_oca` là đầu vào, không chọn làm dependency baseline.                                                | Không mô tả native Sign là tính năng sẵn có của Odoo 19 Community; nghiệp vụ chưa được đáp ứng thuộc custom add-on theo Fit-Gap.  |

### 8.3. Các giới hạn phải bảo toàn

1.  Không tự chuyển SMS sang Email hoặc ngược lại nếu chưa có quy tắc và
    điều kiện phù hợp.
2.  Không tuyên bố SMS OTP hoạt động nếu chưa có tích hợp và kiểm thử
    SMS gateway thật. Nếu môi trường chỉ hỗ trợ Email OTP, phải ghi rõ
    giới hạn.
3.  Không lưu OTP dạng rõ trong log hoặc bộ chứng cứ.
4.  Không sửa âm thầm nội dung file gốc của hồ sơ đang xử lý; thay đổi
    nội dung phải theo quy tắc versioning/phát hành lại.
5.  Không cho người dùng chỉ có URL truy cập thực hiện thao tác trái
    danh tính hoặc trái quyền.
6.  Không mặc định người quản lý hoặc quản trị hệ thống có quyền ký
    thay.
7.  Không tự động thêm người ký, ký, từ chối hợp đồng hoặc kết luận pháp
    lý dựa trên kết quả AI.
8.  Không tuyên bố PoC có chữ ký số/chứng thư số, chứng nhận tuân thủ
    hoặc giá trị pháp lý đã được xác nhận.
9.  Không biến các mốc tham khảo 30/90/7 ngày thành giá trị mặc định của
    dự án khi DEC-04 không quy định như vậy.
10. Không biến các follow-up triển khai/kiểm chứng thành trạng thái
    Pending của quyết định chính sách đã Adopted for PoC.

## 9. Ràng buộc PoC và nền tảng triển khai

| Mã     | Ràng buộc                                                                    | Ảnh hưởng tới SIG-BR-01                                                 |
|--------|------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| CON-01 | Baseline kỹ thuật Odoo 19.0 Community                                        | Không mặc định tính năng Enterprise có sẵn trong Community              |
| CON-02 | Add-on custom dự kiến `erp_sign_student`                                     | Các nghiệp vụ chưa được framework đáp ứng phải được phân tích để custom |
| CON-03 | `sign_oca` không được chọn làm dependency baseline theo kết luận PMP-56 v0.5 | Không thiết kế tài liệu với giả định module này là thành phần bắt buộc  |
| CON-04 | Ký ảnh có OTP SMS/Email là phương án Adopted for PoC                         | Phải mô tả đúng loại ký và mức xác minh; không đồng nhất với ký số      |
| CON-05 | Tích hợp nhà cung cấp chữ ký số và xác nhận pháp lý nằm ngoài phạm vi PoC    | Không ghi nhận tích hợp hoặc hiệu lực pháp lý khi chưa có căn cứ        |
| CON-06 | Quyền truy cập phải được kiểm tra tại máy chủ                                | Không dựa riêng vào việc ẩn/hiện nút trên giao diện                     |
| CON-07 | Chức năng AI chỉ được dùng trong ranh giới human review và quyền được cấp    | Không tự động áp dụng quyết định AI vào hồ sơ ký                        |

## 10. Tham khảo quy trình doanh nghiệp và sản phẩm

Các nguồn dưới đây được dùng để tham khảo cách tổ chức quy trình, dữ
liệu người tham gia và trải nghiệm sử dụng. Không sao chép toàn bộ chính
sách của nhà cung cấp; không dùng tài liệu sản phẩm làm bằng chứng rằng
chức năng đó đã được triển khai trong PoC.

### 10.1. FPT.eContract

Nguồn tham khảo: - [FPT.eContract – Hướng dẫn tạo và gửi hợp đồng điện
tử](https://econtract.fpt.com/bai-huong-dan/tao-va-gui-hop-dong-dien-tu-fpt/) -
[FPT.eContract – Hướng dẫn ký tài
liệu](https://econtract.fpt.com/bai-huong-dan/ky-tai-lieu/) -
[FPT.eContract – Chính sách xử lý dữ liệu cá
nhân](https://econtract.fpt.com/chinh-sach-xu-ly-du-lieu-ca-nhan/) -
[Nestlé Việt Nam – Hướng dẫn xem xét, ký và điều phối luồng ký
FPT.eContract
(PDF)](https://www.nestle.com.vn/sites/g/files/pydnoa216/files/2022-07/3-FPT.eContract-Xem-xet-Ky-va-%C4%90ieu-phoi-luong-ky-tai-lieu.pdf)

**Điểm tham khảo:** quy trình chuẩn bị tài liệu, khai báo người xem
xét/người ký, thông tin liên hệ, kênh Email/SMS, hình thức ký, vị trí ký
và bước rà soát trước khi gửi. Tài liệu FPT phân biệt ký ảnh có OTP với
các phương thức ký số như USB Token/chứng thư số.

**Bài học áp dụng:** gom thông tin tài liệu, người tham gia, kênh xác
minh và vị trí ký vào bước chuẩn bị; hiển thị rõ loại phương thức trước
khi phát hành; không đánh đồng OTP với chữ ký số.

**Giới hạn:** điều kiện sử dụng của FPT là chính sách dịch vụ của FPT,
không mặc nhiên là chính sách bắt buộc của dự án. Tài liệu hướng dẫn
được công khai trên website Nestlé không phải bằng chứng về toàn bộ quy
chế nội bộ của Nestlé.

### 10.2. Odoo Sign

Nguồn tham khảo: - [Odoo 19 – Request a
signature](https://www.odoo.com/documentation/19.0/applications/productivity/sign/request_signatures.html) -
[Odoo 18 –
Sign](https://www.odoo.com/documentation/18.0/applications/productivity/sign.html)

**Điểm tham khảo:** tổ chức yêu cầu ký, tài liệu/mẫu, người ký, thứ tự
ký, xác thực, thời hạn và nhắc ký.

**Bài học áp dụng:** tách thông tin tài liệu, danh sách người tham gia,
thứ tự và cấu hình xác minh/thời hạn; có bước rà soát trước khi phát
hành.

**Giới hạn:** tài liệu Odoo Sign mô tả hành vi sản phẩm Sign; không
chứng minh ứng dụng Sign native có sẵn trong Odoo 19 Community của dự
án. Baseline hiện thực phải theo PMP-56 và kết quả Fit-Gap PMP-40.

### 10.3. Adobe Acrobat Sign

Nguồn tham khảo: - [Adobe Acrobat Sign – Send agreements
overview](https://helpx.adobe.com/sign/web/users/send-agreements/overview.html) -
[Adobe Acrobat Sign – Signing order
options](https://helpx.adobe.com/uk/sign/config/send-settings/signing-order.html) -
[Adobe Acrobat Sign – Document
expiration](https://helpx.adobe.com/sign/web/settings-configuration/send-settings/document-expiration.html)

**Điểm tham khảo:** chuẩn bị agreement, khai báo người nhận, cấu hình
thứ tự xử lý, thời hạn và nhắc nhở.

**Bài học áp dụng:** phân biệt cấu hình người nhận với tuyến xử lý; các
giá trị thời hạn và nhắc nhở phải lấy theo chính sách dự án, không sao
chép mặc định nhà cung cấp.

### 10.4. DocuSign

Nguồn tham khảo: - [DocuSign – Set a Signing
Order](https://support.docusign.com/s/document-item?_LANG=en_US&bundleId=ulp1643236876813&language=en_US&topicId=kcb1578456479440.html) -
[DocuSign – Void
Envelopes](https://support.docusign.com/s/document-item?_LANG=en_US&bundleId=oeq1643226594604&language=en_US&topicId=vks1578456426150.html)

**Điểm tham khảo:** khai báo người nhận và thứ tự xử lý; phân biệt việc
dừng/hủy envelope với thay đổi nội dung hoặc tạo envelope mới.

**Bài học áp dụng:** tuyến xử lý phải thể hiện rõ vai trò và thứ tự;
việc hủy/thu hồi thuộc yêu cầu vòng đời riêng, không gộp vào bước chuẩn
bị hồ sơ.

### 10.5. Tổng hợp benchmark

| Tiêu chí                  | FPT.eContract                                       | Odoo Sign                             | Adobe Acrobat Sign                      | DocuSign                            |
|---------------------------|-----------------------------------------------------|---------------------------------------|-----------------------------------------|-------------------------------------|
| Chuẩn bị/chọn tài liệu    | Có hướng dẫn tạo và tải tài liệu                    | Có yêu cầu ký từ tài liệu/mẫu         | Có quy trình tạo agreement              | Có quy trình tạo envelope           |
| Khai báo người tham gia   | Người xem xét/người ký                              | Người ký                              | Người nhận                              | Người nhận                          |
| Cấu hình tuyến            | Luồng người tham gia theo quy trình                 | Signing order                         | Signing order                           | Signing order                       |
| Kênh/phương thức xác minh | SMS/Email và hình thức ký theo dịch vụ              | Authentication theo cấu hình sản phẩm | Theo cấu hình sản phẩm                  | Theo cấu hình sản phẩm              |
| Vị trí/trường ký          | Có bước bố trí vị trí ký                            | Có trường ký                          | Có trường ký                            | Có trường ký                        |
| Thời hạn/nhắc nhở         | Theo dịch vụ                                        | Valid Until/Reminders                 | Expiration/Reminders                    | Theo cấu hình sản phẩm              |
| Bài học chính             | Rà soát tài liệu, người ký và phương thức trước gửi | Tách tài liệu, người ký và cấu hình   | Minh bạch người nhận, tuyến và thời hạn | Truy vết tuyến và vòng đời envelope |

Bảng trên chỉ tổng hợp hành vi tham khảo từ tài liệu được dẫn; không
phải bảng xếp hạng, không chứng minh mọi tính năng có trong mọi gói dịch
vụ và không phải căn cứ pháp lý.

## 11. Chỉ số theo dõi giá trị nghiệp vụ

Các chỉ số dưới đây là đề xuất đo lường trong PoC, chưa phải KPI/SLA
doanh nghiệp đã được phê duyệt.

| Chỉ số                               | Cách đo                                                                              | Mục đích                           |
|--------------------------------------|--------------------------------------------------------------------------------------|------------------------------------|
| Tỷ lệ hồ sơ nháp đủ dữ liệu          | Số hồ sơ nháp đủ trường bắt buộc / tổng hồ sơ nháp được kiểm tra                     | Đánh giá mức đầy đủ dữ liệu        |
| Tỷ lệ cấu hình tuyến bị trả lại      | Số hồ sơ bị trả lại do sai/thiếu cấu hình / tổng hồ sơ được rà soát                  | Đánh giá chất lượng chuẩn bị tuyến |
| Thời gian chuẩn bị hồ sơ             | Thời điểm lưu nháp trừ thời điểm bắt đầu chuẩn bị                                    | Theo dõi thời gian thao tác        |
| Tỷ lệ hồ sơ phải sửa trước phát hành | Số hồ sơ cần sửa cấu hình / tổng hồ sơ được rà soát                                  | Xác định lỗi ở bước chuẩn bị       |
| Tỷ lệ truy vết đủ thông tin          | Số hồ sơ truy được tài liệu, phiên bản, người tạo và tuyến / tổng hồ sơ được lấy mẫu | Đánh giá khả năng truy vết         |

Không đặt ngưỡng mục tiêu khi chưa có dữ liệu thử nghiệm hoặc quyết định
của nhóm.

## 12. Tiêu chí chấp nhận ở cấp Business Requirement

Các tiêu chí sau dùng để nghiệm thu tài liệu đặc tả nghiệp vụ; không
thay thế kiểm thử runtime.

| Mã       | Tiêu chí chấp nhận                                                                | Cách xác nhận                |
|----------|-----------------------------------------------------------------------------------|------------------------------|
| BR-AC-01 | Mục tiêu và vấn đề nghiệp vụ được mô tả rõ                                        | Review nội dung              |
| BR-AC-02 | Phạm vi In Scope/Out of Scope không chồng lấn SIG-BR-02..05                       | Đối chiếu các BR liên quan   |
| BR-AC-03 | Vai trò và trách nhiệm được xác định ở mức nghiệp vụ                              | Review bảng Stakeholder      |
| BR-AC-04 | Quy trình mức cao có tiền điều kiện, luồng chính, ngoại lệ và hậu điều kiện       | Review quy trình             |
| BR-AC-05 | Các Business Rules có mã và truy vết được về PMP-56                               | Kiểm tra BRR/DEC             |
| BR-AC-06 | Policy Baseline, Gate G0 và follow-up được phân biệt đúng                         | Đối chiếu PMP-56 v0.5        |
| BR-AC-07 | Benchmark có nguồn và nêu giới hạn áp dụng                                        | Kiểm tra liên kết nguồn      |
| BR-AC-08 | Baseline Odoo Community/custom được mô tả đúng                                    | Đối chiếu PMP-40 và DEC-11   |
| BR-AC-09 | Có truy vết tới SIG-UR-01, SIG-FR-01, SIG-MF-01, SIG-RQ-CORE-01 và SIG-AC-01      | Kiểm tra Traceability Matrix |
| BR-AC-10 | Không tuyên bố build, test, tích hợp hoặc hiệu lực pháp lý khi chưa có bằng chứng | Review nội dung              |

## 13. Ma trận truy vết

| Tầng truy vết          | Mã                                | Nội dung                                                                            | Nguồn/Jira          |
|------------------------|-----------------------------------|-------------------------------------------------------------------------------------|---------------------|
| Business Requirement   | SIG-BR-01                         | Quản lý quy trình hồ sơ ký                                                          | PMP-17              |
| Business Rule          | SIG-G0-BRR-01                     | Quyền sử dụng tài liệu và phiên bản                                                 | PMP-56 §5.1         |
| Business Rule          | SIG-G0-BRR-02                     | Phiên bản và checksum                                                               | PMP-56 §5.1         |
| Business Rule          | SIG-G0-BRR-03                     | Không thay đổi file gốc đang ký; thay nội dung phải tạo hồ sơ/phiên bản mới         | PMP-56 §5.1         |
| Business Rule          | SIG-G0-BRR-04                     | Người ký, vai trò, thứ tự và vị trí xác nhận                                        | PMP-56 §5.1         |
| Business Rule          | SIG-G0-BRR-05                     | Kiểm tra người ký hợp lệ                                                            | PMP-56 §5.1         |
| Business Rule          | SIG-G0-BRR-06                     | Phương thức xác minh và hạn ký theo chính sách                                      | PMP-56 §5.1         |
| Decision               | SIG-G0-DEC-01..05, DEC-08, DEC-11 | Phương thức ký, xác minh, tuyến, thời hạn, phát hành lại, phân quyền, native/custom | PMP-56 §6           |
| User Requirement       | SIG-UR-01                         | Chuẩn bị hồ sơ và tuyến ký                                                          | PMP-33              |
| Functional Requirement | SIG-FR-01                         | Hệ thống hỗ trợ chuẩn bị hồ sơ và tuyến ký                                          | REQUIREMENTS.md §5  |
| Main Flow              | SIG-MF-01                         | Chuẩn bị hồ sơ và tuyến ký                                                          | REQUIREMENTS.md §6  |
| Detailed Requirement   | SIG-RQ-CORE-01                    | File hash/version, signer roles/order, fields và expiry                             | REQUIREMENTS.md §12 |
| Acceptance Criteria    | SIG-AC-01                         | Tuyến ký luôn gắn với một phiên bản/checksum xác định                               | REQUIREMENTS.md §6  |
| Jira                   | PMP-17, PMP-33, PMP-56            | Quản lý BR, UR/đặc tả chi tiết và Policy Baseline                                   | Jira                |

Mã định danh được giữ theo tài liệu nguồn. Nếu tài liệu phụ thuộc thay
đổi, phải cập nhật liên kết và Change Log; không tự tạo mã trùng hoặc
đổi trạng thái `Specified` thành `Confirmed`.

## 14. Giả định, ràng buộc và rủi ro

| Mã     | Nội dung                                                                                   | Phân loại      | Cách xử lý                                                       |
|--------|--------------------------------------------------------------------------------------------|----------------|------------------------------------------------------------------|
| ASM-01 | PoC triển khai trên Odoo 19 Community                                                      | Baseline dự án | Đối chiếu PMP-56 và Fit-Gap                                      |
| ASM-02 | Dữ liệu demo là dữ liệu thử nghiệm được phép sử dụng                                       | Assumption     | Không đưa dữ liệu cá nhân/tài liệu thật không được phép vào demo |
| CON-01 | Ký ảnh OTP SMS/Email là phương án PoC, không đồng nhất với ký số                           | Constraint     | Hiển thị đúng loại ký và mức xác minh                            |
| CON-02 | Thời hạn là cấu hình/chính sách; không tự đặt số ngày mặc định                             | Constraint     | Đối chiếu DEC-04                                                 |
| CON-03 | Hybrid Signing Workflow là định hướng PoC; chi tiết triển khai phải theo UR/FR và thiết kế | Constraint     | Không mô tả PoC chỉ có ký tuần tự                                |
| CON-04 | Quyền truy cập phải được kiểm tra phía máy chủ                                             | Constraint     | Kiểm thử ACL/record rules ở giai đoạn kỹ thuật                   |
| CON-05 | OCA `sign_oca` không phải dependency baseline đã chọn                                      | Constraint     | Không thêm dependency nếu chưa có quyết định thay đổi            |
| RSK-01 | Tài liệu thay đổi trong lúc chuẩn bị                                                       | Risk           | Gắn phiên bản/checksum và kiểm tra trước khi chuyển bước         |
| RSK-02 | Khai báo sai người tham gia hoặc vai trò                                                   | Risk           | Kiểm tra dữ liệu và quyền trước khi lưu                          |
| RSK-03 | Hiểu nhầm benchmark nhà cung cấp thành chính sách của dự án                                | Risk           | Ưu tiên PMP-56; benchmark chỉ để tham khảo                       |
| RSK-04 | Nhầm Adopted for PoC với xác nhận pháp lý/bên ngoài                                        | Risk           | Ghi rõ thẩm quyền và giới hạn                                    |
| RSK-05 | Nhầm Conditional Go với hoàn thành triển khai                                              | Risk           | Tách trạng thái Gate, tài liệu, Jira và kiểm thử                 |

## 15. Kết luận

SIG-BR-01 xác định nhu cầu chuẩn hóa bước chuẩn bị và điều phối hồ sơ ký
trước khi phát hành. Hồ sơ phải xác định được tài liệu/phiên bản, người
khởi tạo, người tham gia, vai trò, tuyến xử lý, vị trí cần xác nhận và
cấu hình phương thức xác minh/thời hạn theo Policy Baseline PoC.

PMP-56 v0.5 ghi nhận 13/13 quyết định được Adopted for PoC và Gate G0 ở
trạng thái Conditional Go cho Sign core PoC. Trạng thái này cho phép
tiếp tục thiết kế và triển khai Sign core trong phạm vi PoC; không phải
xác nhận pháp lý, production approval hoặc bằng chứng chức năng đã
build/test. Hai chức năng AI vẫn No-Go ở giai đoạn huấn luyện cho đến
khi đáp ứng điều kiện dữ liệu và các điều kiện liên quan.

Tài liệu này không thay thế đặc tả chi tiết SIG-UR-01/PMP-33, không
chứng minh chức năng đã được lập trình hoặc kiểm thử và không xác nhận
giá trị pháp lý của phương thức ký.

## 16. Tài liệu tham chiếu

### 16.1. Tài liệu nội bộ dự án

1.  `REQUIREMENTS.md` – Odoo Sign, đặc biệt mục 1–6 và mục 12.
2.  `CUSTOMIZATION.md` – định hướng custom phân hệ.
3.  `CUSTOMIZATION_GUIDE.md` – quy chuẩn triển khai Odoo.
4.  `REFERENCE_SOURCES.md` – danh mục nguồn tham khảo.
5.  `PMP-56-Business-Policy-G0.md` v0.5 – Policy Baseline, Decision Log
    và kết luận Gate G0.
6.  Jira [PMP-17](https://dinhthanh413.atlassian.net/browse/PMP-17).
7.  Jira [PMP-33](https://dinhthanh413.atlassian.net/browse/PMP-33) –
    SIG-UR-01.
8.  Jira [PMP-40](https://dinhthanh413.atlassian.net/browse/PMP-40) –
    Fit-Gap Odoo Community.

### 16.2. Nguồn tham khảo bên ngoài

1.  FPT.eContract, [Hướng dẫn tạo và gửi hợp đồng điện
    tử](https://econtract.fpt.com/bai-huong-dan/tao-va-gui-hop-dong-dien-tu-fpt/).
2.  FPT.eContract, [Hướng dẫn ký tài
    liệu](https://econtract.fpt.com/bai-huong-dan/ky-tai-lieu/).
3.  FPT.eContract, [Chính sách xử lý dữ liệu cá
    nhân](https://econtract.fpt.com/chinh-sach-xu-ly-du-lieu-ca-nhan/).
4.  Nestlé Việt Nam, [Hướng dẫn xem xét, ký và điều phối luồng ký
    FPT.eContract
    (PDF)](https://www.nestle.com.vn/sites/g/files/pydnoa216/files/2022-07/3-FPT.eContract-Xem-xet-Ky-va-%C4%90ieu-phoi-luong-ky-tai-lieu.pdf).
5.  Odoo, [Odoo 19 – Request a
    signature](https://www.odoo.com/documentation/19.0/applications/productivity/sign/request_signatures.html).
6.  Odoo, [Odoo 18 –
    Sign](https://www.odoo.com/documentation/18.0/applications/productivity/sign.html).
7.  Adobe, [Send agreements
    overview](https://helpx.adobe.com/sign/web/users/send-agreements/overview.html).
8.  Adobe, [Signing order
    options](https://helpx.adobe.com/uk/sign/config/send-settings/signing-order.html).
9.  Adobe, [Document
    expiration](https://helpx.adobe.com/sign/web/settings-configuration/send-settings/document-expiration.html).
10. DocuSign, [Set a Signing
    Order](https://support.docusign.com/s/document-item?_LANG=en_US&bundleId=ulp1643236876813&language=en_US&topicId=kcb1578456479440.html).
11. DocuSign, [Void
    Envelopes](https://support.docusign.com/s/document-item?_LANG=en_US&bundleId=oeq1643226594604&language=en_US&topicId=vks1578456426150.html).

## 17. Change Log

| Phiên bản | Ngày       | Người cập nhật  | Nội dung                                                                                                                                                                     |
|-----------|------------|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| v0.1      | 25/12/2026 | Trần Đình Thành | Khởi tạo SIG-BR-01 từ phạm vi nghiệp vụ và Policy Baseline                                                                                                                   |
| v0.2      | 25/12/2026 | Trần Đình Thành | Rà soát lại theo PMP-56 v0.5 trên GitHub; sửa mô hình Hybrid Signing Workflow, thời hạn cấu hình, trạng thái Conditional Go và ranh giới AI; chuẩn hóa benchmark và truy vết |

## 18. Checklist review tài liệu

- [ ] Đúng phạm vi PMP-17 và SIG-BR-01.
- [ ] Đã đối chiếu `REQUIREMENTS.md` và PMP-56 v0.5 trên GitHub.
- [ ] Business Rules SIG-G0-BRR-01..06 được giữ đúng mã và trạng thái
  Specified.
- [ ] Đã phân biệt 13/13 DEC Adopted for PoC với Gate G0 Conditional Go.
- [ ] Không ghi Gate G0 là Pending hoặc Passed toàn phần.
- [ ] Không ghi AI training là Go; giữ No-Go pending eligible data.
- [ ] Không mô tả PoC chỉ hỗ trợ ký tuần tự; đã phản ánh Hybrid Signing
  Workflow.
- [ ] Không tự đặt thời hạn mặc định 7/30 ngày hoặc tham số OTP khi
  PMP-56 không quy định.
- [ ] Không đồng nhất ký ảnh OTP với chữ ký số/chứng thư số.
- [ ] Không khẳng định native Sign có sẵn trong Odoo 19 Community.
- [ ] Đã phân biệt BR-01 với BR-02..05 và AI-01/AI-02.
- [ ] Đã truy vết đúng SIG-UR-01, SIG-FR-01, SIG-MF-01, SIG-RQ-CORE-01
  và SIG-AC-01.
- [ ] Benchmark có nguồn và giới hạn áp dụng.
- [ ] Không tuyên bố build/test/integration/legal approval khi chưa có
  bằng chứng.
- [ ] Reviewer đã kiểm tra trước khi chuyển Jira sang Done.
