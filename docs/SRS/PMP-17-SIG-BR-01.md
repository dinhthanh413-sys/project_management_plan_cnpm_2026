# PMP-17 – SIG-BR-01: Quản lý quy trình hồ sơ ký

> **Phiên bản:** v0.4 – Revised for Review  
> **Phạm vi:** Business Requirement cấp nghiệp vụ cho quy trình chuẩn bị
> và điều phối hồ sơ ký trong PoC Odoo Sign ERP.  
> **Căn cứ chính:** `REQUIREMENTS.md` và `PMP-56-Business-Policy-G0.md`
> bản đã tích hợp vào `main` (PR #20, commit `9297bb8`, 30/12/2026).  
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
| Reviewer | Nguyễn Quốc Tuấn (reviewer tài liệu/PR) |
| Ngày lập              | 25/12/2026                                                                                                                                                                |
| Ngày cập nhật | 02/01/2027 |
| Phiên bản | v0.4 |
| Trạng thái tài liệu | Revised for Review – chờ reviewer xác nhận |
| Baseline kỹ thuật     | Odoo 19.0 Community                                                                                                                                                       |
| Add-on dự kiến        | `erp_sign_student`                                                                                                                                                        |
| Repository            | `project_management_plan_cnpm_2026`                                                                                                                                       |
| Branch | `PMP-17-SIG-BR_01` (branch hiện tại) |
| Pull Request | [#40](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/40) |
| Jira                  | [PMP-17](https://dinhthanh413.atlassian.net/browse/PMP-17)                                                                                                                |
| Chính sách tham chiếu | [PMP-56 – Business Policy G0](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md) |

## 2. Mục đích và bối cảnh nghiệp vụ

### 2.1. Bối cảnh

Quy trình ký tài liệu có thể liên quan đến người khởi tạo, người ký/người duyệt đúng lượt và người quản lý hồ sơ. Trước khi phát hành yêu cầu ký,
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
    diện/toàn vẹn (SHA-256 của file gốc) theo baseline phân tích và thiết kế hiện hành.
3.  Xác định người khởi tạo và những người tham gia hồ sơ.
4.  Khai báo vai trò và trách nhiệm của từng người tham gia.
5.  Thiết lập tuyến ký tuần tự theo thứ tự đã cấu hình; ký song song và tuyến kết hợp nằm ngoài PoC.
6.  Xác định vị trí hoặc trường thông tin cần người tham gia xác nhận.
7.  Khai báo thông tin liên hệ phù hợp kênh OTP đã chọn (Email hoặc SMS); người ký nội bộ phải xác minh OTP khi ký, người ký bên ngoài phải xác minh OTP trước khi xem và có kết quả xác minh còn hiệu lực khi ký.
8.  Khai báo thời hạn theo DEC-04: mặc định lời mời 7 ngày từ lúc phát hành lời mời, hồ sơ 30 ngày từ lúc phát hành hồ sơ; hạn lời mời không vượt hạn hồ sơ. Các giá trị có thể cấu hình.
9.  Kiểm tra quyền truy cập, dữ liệu bắt buộc, phiên bản tài liệu và
    tính hợp lệ của tuyến.
10. Lưu hồ sơ ở trạng thái Draft khi dữ liệu đáp ứng điều kiện của MF-01.
11. Bàn giao Draft đủ điều kiện sang MF-02; phát hành lời mời và đổi trạng thái thực tế không thuộc MF-01.

### 4.2. Ngoài phạm vi (Out of Scope)

| Nội dung                                                       | Nơi xử lý                                    | Ranh giới của SIG-BR-01                                     |
|----------------------------------------------------------------|----------------------------------------------|-------------------------------------------------------------|
| Tiêu chí định danh, xác minh và chống giả mạo người ký         | SIG-BR-02 / PMP-18; SIG-UR-02 / PMP-23, PMP-34       | BR-01 chỉ xác định nhu cầu cấu hình phương thức xác minh    |
| Phát hành lời mời, tạo token và xác minh trong phiên ký        | SIG-UR-02 / PMP-23, PMP-34                           | Bàn giao hồ sơ đã chuẩn bị; không đặc tả chi tiết token/OTP |
| Người ký xem tài liệu và thực hiện quyết định ký               | SIG-UR-03 / PMP-24, PMP-35                           | Không đặc tả thao tác ký chi tiết                           |
| Hoàn thành tuyến và lưu bộ chứng cứ                            | SIG-BR-03 / PMP-19; SIG-UR-04 / PMP-25, PMP-36       | Không đặc tả việc xác nhận hoàn tất hoặc xuất bộ chứng cứ   |
| Từ chối, hết hạn, hủy/thu hồi và xử lý xung đột trạng thái     | SIG-BR-04 / PMP-20; SIG-UR-05 / PMP-26, PMP-37       | Không đặc tả vòng đời kết thúc hồ sơ                        |
| AI trích xuất hoặc đánh dấu sai khác điều khoản                | SIG-BR-05 / PMP-21; SIG-UR-06/07 / PMP-28/27, PMP-38/39 | Không tự động đưa quyết định AI vào quy trình ký            |
| Thiết kế chi tiết database, API, UI, model và lập trình addon  | Software Design / Software Programming       | Thuộc tài liệu và nhiệm vụ kỹ thuật tương ứng               |
| Tích hợp nhà cung cấp chữ ký số hoặc xác nhận hiệu lực pháp lý | Ngoài phạm vi PoC theo PMP-56                | Không tuyên bố đã tích hợp hoặc có hiệu lực pháp lý         |

### 4.3. Ranh giới với các Business Requirement khác

- **SIG-BR-01:** chuẩn bị tài liệu, phiên bản, người tham gia, vai trò,
  tuyến xử lý và cấu hình hồ sơ.
- **SIG-BR-02:** kiểm soát danh tính, xác minh và thứ tự người ký; phát hành lời mời được đặc tả tại UR-02/MF-02.
- **SIG-BR-03:** toàn vẹn tài liệu, hoàn thành tuyến và truy vết bộ chứng cứ; hành động ký chi tiết thuộc UR-03/MF-03.
- **SIG-BR-04:** xử lý từ chối, hết hạn, hủy/thu hồi và xung đột trạng
  thái.
- **SIG-BR-05:** hỗ trợ AI trong phạm vi trích xuất và rà soát điều
  khoản.

Một số quy tắc có liên hệ chéo nhưng không được sao chép thành yêu cầu
độc lập trùng nghĩa. Mỗi yêu cầu chi tiết phải giữ mã truy vết về đúng
BR/UR/FR/MF/RQ/AC.

## 5. Các bên liên quan và trách nhiệm nghiệp vụ

Theo REQUIREMENTS.md mục 3 và PMP-56 hiện hành, DEC-08, PoC có bốn vai trò thiết kế:

| Vai trò | Trách nhiệm ở mức nghiệp vụ | Giới hạn |
|---|---|---|
| Người khởi tạo (Requester) | Chọn tài liệu có quyền nguồn; tạo/chỉnh Draft do mình tạo; khai báo người ký, tuyến và kênh OTP | Không vượt quyền, không phát hành hồ sơ thiếu điều kiện; chỉ ký khi có vai trò Signer riêng, đúng lượt và đủ xác minh |
| Người ký/người duyệt (Signer) | Xem đúng hồ sơ, phiên bản và lượt được giao; thực hiện quyết định theo quyền, đúng lượt và mức xác minh | Không mặc định được tạo/chỉnh Draft, ký thay hoặc tra cứu toàn bộ hồ sơ ngoài quyền |
| Quản lý hồ sơ (Manager) | Quản lý Draft và hồ sơ trong phạm vi công ty/được phân công, có quyền nguồn | Không ký thay; chỉ ký khi được giao lượt riêng; không vượt quyền quản lý |
| Quản trị hệ thống (Administrator) | Quản trị cấu hình kỹ thuật và phân quyền hệ thống | Không mặc nhiên có quyền nghiệp vụ, xem tải tài liệu hoặc ký thay |

"Người xem xét" trong tài liệu benchmark là chức năng nghiệp vụ tham khảo, không phải vai trò thứ năm trong ma trận PoC; reviewer tài liệu dự án là Nguyễn Quốc Tuấn, không phải actor của hệ thống. Người duyệt thuộc Signer trong phạm vi được giao theo nguồn yêu cầu. Quyền review đề nghị AI chỉ khi được ủy quyền riêng. Các quyền áp dụng theo hồ sơ/công ty, default deny và kiểm tra server-side, kể cả URL trực tiếp, RPC/API, tải file, export, tác vụ nền. Đây là baseline thiết kế; chủ nghiệp vụ phải xác nhận quyền cụ thể trước implementation. ACL/record rules thực tế và kết quả kiểm thử thuộc giai đoạn sau.

## 6. Quy trình nghiệp vụ mức cao

### 6.1. Tiền điều kiện

- Người khởi tạo đã được xác thực và có quyền sử dụng tài liệu.
- Tài liệu nguồn có thể truy cập và xác định được phiên bản.
- Các thông tin chính sách cần dùng đã được đối chiếu với PMP-56 hiện hành trên `main`.
- Người tham gia và tuyến xử lý nằm trong phạm vi PoC đã lựa chọn.

### 6.2. Luồng chính

| Bước | Tác nhân       | Hoạt động                                                               | Kết quả mong đợi                        |
|------|----------------|-------------------------------------------------------------------------|-----------------------------------------|
| 1    | Người khởi tạo | Chọn tài liệu cần ký                                                    | Xác định tài liệu nguồn                 |
| 2    | Hệ thống       | Kiểm tra quyền và ghi nhận thông tin phiên bản/toàn vẹn                 | Tài liệu đủ điều kiện sử dụng           |
| 3    | Người khởi tạo | Khai báo người tham gia, vai trò và thông tin liên hệ/kênh OTP                                      | Danh sách người tham gia rõ trách nhiệm |
| 4    | Người khởi tạo | Thiết lập tuyến ký tuần tự theo DEC-03; không có nhóm song song                                 | Tuyến xử lý được khai báo               |
| 5    | Người khởi tạo | Xác định vị trí/trường cần xác nhận                                     | Cấu hình nội dung cần thao tác          |
| 6    | Người khởi tạo | Chọn phương thức/kênh OTP và khai báo hạn theo DEC-01/02/04          | Cấu hình phục vụ bước phát hành         |
| 7    | Hệ thống       | Kiểm tra dữ liệu bắt buộc, quyền, phiên bản và tính nhất quán của tuyến | Phát hiện lỗi trước khi chuyển bước     |
| 8    | Người khởi tạo | Lưu Draft; bàn giao hồ sơ đủ điều kiện sang MF-02                   | Hồ sơ được lưu Draft; MF-01 không phát hành   |

Bảng trên phân rã 5 bước nguồn MF-01 ở mức nghiệp vụ, không tạo Main Flow mới. Chỉ MF-02 mới phát hành. Hạn hồ sơ tính từ lúc phát hành hồ sơ, hạn lời mời tính từ lúc phát hành lời mời và không vượt hạn hồ sơ; không bắt đầu khi lưu Draft. Bảng trên mô tả quy trình nghiệp vụ mức cao. Main Flow, Alternative Flow
và điều kiện chi tiết phải đối chiếu SIG-UR-01 (PMP-22) và SIG-MF-01 (PMP-33, PR #19 chưa nghiệm thu lại);
không thay thế sơ đồ luồng chi tiết.

### 6.3. Luồng thay thế và ngoại lệ mức nghiệp vụ

| Mã        | Tình huống                                                    | Hành vi mong đợi                                  |
|-----------|---------------------------------------------------------------|---------------------------------------------------|
| BR-ALT-01 | Người khởi tạo không có quyền với tài liệu                    | Từ chối thao tác; không tạo hồ sơ hợp lệ          |
| BR-ALT-02 | Tài liệu thay đổi trong lúc chuẩn bị                          | Yêu cầu xác định lại phiên bản trước khi tiếp tục |
| BR-ALT-03 | Thiếu thông tin người tham gia hoặc thông tin liên hệ phù hợp kênh OTP                                | Yêu cầu bổ sung trước khi lưu hồ sơ hợp lệ        |
| BR-ALT-04 | Người tham gia không hợp lệ hoặc trùng ngoài quy tắc cho phép | Hiển thị lỗi và yêu cầu điều chỉnh                |
| BR-ALT-05 | Trùng thứ tự, tuyến song song hoặc cấu hình đơn vị ký không hợp lệ                            | Không cho chuyển bước; nêu rõ cấu hình cần sửa    |
| BR-ALT-06 | Người dùng không đủ quyền sửa hồ sơ                           | Từ chối cập nhật và giữ nguyên dữ liệu hiện có    |

### 6.4. Hậu điều kiện

- Hồ sơ nháp được lưu cùng thông tin tài liệu, phiên bản, người khởi tạo
  và cấu hình tuyến.
- Hồ sơ chưa đạt kiểm tra không được coi là sẵn sàng phát hành.
- Hồ sơ đủ điều kiện có thể được bàn giao sang SIG-UR-02/SIG-MF-02.
- Việc đổi nội dung sau phát hành phải tuân thủ DEC-05: thu hồi hồ sơ còn hiệu lực theo DEC-06, tạo cả phiên bản mới và hồ sơ thay thế liên kết bản gốc, thiết lập lại tuyến và phát hành lời mời mới. Không chuyển chữ ký hoặc chứng cứ cũ sang bản mới.

## 7. Business Rules liên quan

Các quy tắc dưới đây được tham chiếu từ Business Rules Register trong
PMP-56 hiện hành, mục 10. Trạng thái `Specified` nghĩa là quy tắc đã được nêu trong
tài liệu nguồn; không tự động đồng nghĩa đã được kiểm thử hoặc có xác
nhận chuyên môn/bên ngoài.

| Mã quy tắc    | Nội dung áp dụng cho SIG-BR-01                                                             | Nguồn / quyết định liên quan |
|---------------|--------------------------------------------------------------------------------------------|------------------------------|
| SIG-G0-BRR-01 | Người khởi tạo phải có quyền sử dụng tài liệu và phiên bản được chọn. | PMP-56 §10; DEC-08 |
| SIG-G0-BRR-02 | Hồ sơ ký phải gắn với phiên bản và checksum xác định. | PMP-56 §10; DEC-05 |
| SIG-G0-BRR-03 | Không thay đổi file gốc của hồ sơ đang ký. Đổi nội dung sau phát hành phải tạo cả phiên bản mới và hồ sơ thay thế, không chuyển chữ ký cũ. | PMP-56 §10; DEC-05 |
| SIG-G0-BRR-04 | Tuyến ký phải xác định người ký, vai trò, thứ tự và vị trí hoặc phần cần xác nhận. | PMP-56 §10; DEC-03 |
| SIG-G0-BRR-05 | Người ký không hợp lệ phải được yêu cầu chỉnh sửa trước khi lưu hồ sơ hợp lệ. | PMP-56 §10; DEC-02, DEC-08 |
| SIG-G0-BRR-06 | Hồ sơ phải có phương thức xác minh và hạn ký theo DEC-02 và DEC-04. | PMP-56 §10; DEC-02, DEC-04 |
| SIG-G0-BRR-30 | Mọi thao tác phải được kiểm tra quyền tại máy chủ, kể cả URL trực tiếp, tải file, export và tác vụ nền. | PMP-56 §10; DEC-08 |
| SIG-G0-BRR-31 | Hành động nhạy cảm phải truy vết được người thao tác, thời điểm, trạng thái trước/sau và lý do. Áp dụng cho tạo/chỉnh Draft, thay đổi tài liệu/phiên bản, khai báo hoặc sửa người ký, vai trò, thứ tự, vị trí xác nhận, kênh xác minh và cấu hình hạn; ghi lý do theo nghiệp vụ, không ghi secret. | PMP-56 §10; DEC-07 |
| SIG-G0-BRR-34 | Không tuyên bố quy trình review hoặc ảnh chữ ký là chữ ký số có chứng thư khi chưa có căn cứ xác nhận. | PMP-56 §10; DEC-01, DEC-10 |
| SIG-G0-BRR-40 | AI chỉ tạo đề nghị. Không tự ký, tự thêm người ký, tự từ chối hợp đồng hoặc kết luận pháp lý. | PMP-56 §10; DEC-12, DEC-13 |

## 8. Đối chiếu PMP-56 hiện hành – Policy Baseline và Gate G0

### 8.1. Trạng thái và nguyên tắc sử dụng

PMP-56 đã merge vào `main` qua PR #20 (commit `9297bb8`, 30/12/2026), ghi nhận:

- 13 quyết định DEC-01 đến DEC-13 được sử dụng làm baseline phân tích và thiết kế PoC trên cơ sở thống nhất nội bộ nhóm; chưa thay thế phê duyệt chính thức của chủ nghiệp vụ.
- Các đề xuất bổ sung chưa được thống nhất tiếp tục giữ Pending. Không dùng việc thống nhất baseline để suy ra đã kiểm thử Pass, đã triển khai hoặc Gate G0 Passed.
- Sign Core: Go cho phân tích và thiết kế trong phạm vi PoC. Triển khai nghiệp vụ chính thức còn chờ xác nhận của chủ nghiệp vụ; Gate G0 toàn dự án chưa Passed.
- AI-01/02: Conditional Go cho thiết kế và chuẩn bị dữ liệu; No-Go cho huấn luyện, do chưa đủ dữ liệu có quyền, schema/playbook, protocol, tài nguyên và điều kiện liên quan.
- Việc nghiệm thu tài liệu PMP-17 hoặc PMP-56 không thay thế xác nhận nghiệp vụ hoặc kiểm thử runtime.

### 8.2. Các quyết định tác động trực tiếp đến SIG-BR-01

| Quyết định | Baseline thiết kế theo PMP-56 hiện hành | Tác động tới SIG-BR-01 |
|---|---|---|
| SIG-G0-DEC-01 – Phương thức ký | Ký ảnh có OTP SMS hoặc Email cho hành động ký, cả nội bộ và bên ngoài; không gọi là chữ ký số | Khai báo phương thức, kênh OTP và thông tin liên hệ; không tự chuyển kênh |
| SIG-G0-DEC-02 – Mức xác minh | Nội bộ đăng nhập Odoo, đúng quyền, lượt và phiên bản để xem, xác minh OTP khi ký. Bên ngoài cần lời mời hợp lệ và OTP trước khi xem, được dùng kết quả xác minh còn hiệu lực cho một quyết định đúng lượt. Mặc định OTP 5 phút, tối đa 5 lần sai, gửi lại sau ít nhất 60 giây, dùng một lần; mã mới vô hiệu mã cũ | Khai báo thông tin liên hệ phù hợp kênh, không tự chuyển kênh; kiểm thử thực tế thuộc MF-02/03 |
| SIG-G0-DEC-03 – Thứ tự ký | Chỉ ký tuần tự; lượt sau chỉ mở khi lượt trước hoàn thành hợp lệ; ký song song/tuyến kết hợp ngoài PoC | Khai báo thứ tự rõ ràng, không bỏ qua lượt bắt buộc và không chấp nhận cấu hình song song |
| SIG-G0-DEC-04 – Thời hạn | Lời mời mặc định 7 ngày từ lúc phát hành lời mời; hồ sơ 30 ngày từ lúc phát hành hồ sơ; không vượt hạn hồ sơ. Có thể cấu hình. Chủ hồ sơ hoặc Manager có quyền chỉ gia hạn khi Waiting/Signing và trước hạn; ghi audit, không tự gia hạn lời mời | Chuẩn bị cấu hình hợp lệ; không tính hạn từ khi lưu Draft; xử lý gia hạn/cấp lại, hết hạn thuộc MF-02/05 |
| SIG-G0-DEC-05 – Phát hành lại | Cấp lại đúng lượt đang mở khi hồ sơ còn hiệu lực và người thực hiện có quyền; giữ hồ sơ, phiên bản, signer và lượt, vô hiệu token cũ. Đổi nội dung sau phát hành phải tạo cả phiên bản mới và hồ sơ thay thế liên kết bản gốc; thu hồi hồ sơ còn hiệu lực, không chuyển chữ ký cũ | Phân biệt chỉnh Draft, cấp lại lời mời và thay nội dung đã phát hành; giữ phiên bản/checksum đúng |
| SIG-G0-DEC-06 – Kết thúc hồ sơ | Chủ hồ sơ hoặc Manager có quyền hủy Draft thành Cancelled; thu hồi Waiting/Signing thành Revoked, bắt buộc lý do; Signer đúng lượt từ chối có lý do thành Rejected; chỉ hết hạn từ Waiting/Signing. Sent chỉ là sự kiện gửi lời mời, không phải trạng thái hồ sơ | BR-01 giữ ranh giới Draft; không mở lại hồ sơ đã kết thúc; chi tiết ở MF-05 |
| SIG-G0-DEC-08 – Phân quyền | Requester, Signer, Manager, Administrator; default deny và quyền theo hồ sơ/công ty | Chỉ người có quyền nguồn và quyền nghiệp vụ được tạo/chỉnh Draft; không ký thay; server-side trên mọi kênh |
| SIG-G0-DEC-11 – Native/Custom Odoo | Odoo 19 Community + custom addon erp_sign_student; OCA sign_oca không là baseline dependency; SHA-256 riêng; tài liệu/tích hợp còn Gap/Pending theo PMP-55 | Không khẳng định native Sign có sẵn hay addon đã triển khai; chuẩn bị đúng phiên bản/checksum và quyền dữ liệu nguồn |

Các quy tắc trên là baseline thống nhất nội bộ cho phân tích và thiết kế; triển khai nghiệp vụ chính thức chờ xác nhận của chủ nghiệp vụ. Không gán các ngưỡng thời hạn và OTP cho nhà cung cấp benchmark. Các DEC-07/09/10/12/13 được bảo toàn tại ranh giới MF-01 (audit, tính nhất quán, giới hạn pháp lý, AI chỉ đề nghị), không đặc tả chi tiết thay cho flow phụ trách.

### 8.3. Các giới hạn phải bảo toàn

1. Không tự chuyển SMS sang Email hoặc ngược lại; chỉ demo giao dịch thật trên kênh đã kiểm thử thành công và có minh chứng. Mock không chứng minh kênh hoạt động.
2. Không lưu OTP dạng rõ trong log/bộ chứng cứ; không coi URL hoặc đăng nhập Odoo là đủ quyền ký.
3. Khi từ chối, người nội bộ đăng nhập Odoo, đúng quyền, lượt và phiên bản, không cần OTP bổ sung; người bên ngoài cần lời mời hợp lệ và kết quả xác minh OTP còn hiệu lực, gắn đúng lượt. Cả hai phải nêu lý do, không nhập trường dành riêng cho việc đồng ý ký. Chi tiết thuộc MF-03/05.
4. Không sửa âm thầm file của hồ sơ đang xử lý; đổi nội dung sau phát hành phải tạo cả phiên bản mới và hồ sơ thay thế theo DEC-05, không chuyển chữ ký cũ.
5. Không mặc định Manager hoặc Administrator có quyền ký thay.
6. AI chỉ đề nghị; không tự thêm signer, ký, từ chối, thay dữ liệu nguồn hoặc kết luận pháp lý.
7. Không tuyên bố PoC có chữ ký số, chứng thư số, hiệu lực pháp lý hoặc tích hợp nhà cung cấp ngoài khi chưa có minh chứng.
8. Mặc định 7/30 ngày và tham số OTP là baseline thiết kế có thể cấu hình; không tự nâng cấp thành chính sách doanh nghiệp đã Confirmed.
9. Không đồng nhất baseline thống nhất nội bộ với phê duyệt chính thức, approval của reviewer, Gate G0 Passed hoặc kết quả kiểm thử.
10. Đề xuất tách phiên xem tối đa 30 phút, giới hạn gửi lại OTP 3 lần trong 15 phút và bộ đếm sai cộng dồn/khóa/reset giữ Pending theo DEC-02/04; không tự đưa vào điều kiện lưu Draft hoặc phát hành.

## 9. Ràng buộc PoC và nền tảng triển khai

| Mã     | Ràng buộc                                                                    | Ảnh hưởng tới SIG-BR-01                                                 |
|--------|------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| CON-01 | Baseline kỹ thuật Odoo 19.0 Community                                        | Không mặc định tính năng Enterprise có sẵn trong Community              |
| CON-02 | Add-on custom dự kiến `erp_sign_student`                                     | Các nghiệp vụ chưa được framework đáp ứng phải được phân tích để custom |
| CON-03 | `sign_oca` không được chọn làm dependency baseline theo PMP-56 hiện hành | Không thiết kế tài liệu với giả định module này là thành phần bắt buộc |
| CON-04 | Ký ảnh có OTP SMS/Email là phương án PoC được thống nhất nội bộ | Phải mô tả đúng loại ký và mức xác minh; không đồng nhất với ký số |
| CON-05 | Tích hợp nhà cung cấp chữ ký số và xác nhận pháp lý nằm ngoài phạm vi PoC    | Không ghi nhận tích hợp hoặc hiệu lực pháp lý khi chưa có căn cứ        |
| CON-06 | Quyền truy cập phải được kiểm tra tại máy chủ                                | Không dựa riêng vào việc ẩn/hiện nút trên giao diện                     |
| CON-07 | Chức năng AI chỉ được dùng trong ranh giới human review và quyền được cấp    | Không tự động áp dụng quyết định AI vào hồ sơ ký                        |

## 10. Tham khảo quy trình doanh nghiệp và sản phẩm

Các nguồn dưới đây được dùng để tham khảo cách tổ chức quy trình, dữ
liệu người tham gia và trải nghiệm sử dụng. Không sao chép toàn bộ chính
sách của nhà cung cấp; không dùng tài liệu sản phẩm làm bằng chứng rằng
chức năng đó đã được triển khai trong PoC.

### 10.1. FPT IS – FPT.eContract và Nestlé Việt Nam

Nguồn tham khảo: - [FPT.eContract – Hướng dẫn tạo và gửi hợp đồng điện
tử](https://econtract.fpt.com/bai-huong-dan/tao-va-gui-hop-dong-dien-tu-fpt/) -
[FPT.eContract – Hướng dẫn ký tài
liệu](https://econtract.fpt.com/bai-huong-dan/ky-tai-lieu/) -
[FPT.eContract – Chính sách xử lý dữ liệu cá
nhân](https://econtract.fpt.com/chinh-sach-xu-ly-du-lieu-ca-nhan/) -
[Nestlé Việt Nam – Hướng dẫn xem xét, ký và điều phối luồng ký
FPT.eContract
(PDF)](https://www.nestle.com.vn/sites/g/files/pydnoa216/files/2022-07/3-FPT.eContract-Xem-xet-Ky-va-%C4%90ieu-phoi-luong-ky-tai-lieu.pdf)

**Doanh nghiệp tham chiếu chính:** FPT IS (nhà cung cấp FPT.eContract thuộc Tập đoàn FPT) và Nestlé Việt Nam (doanh nghiệp công bố hướng dẫn sử dụng eContract). Theo PMP-56 mục 11, đây là benchmark tài liệu công khai, không phải kết quả phỏng vấn hoặc xác nhận chủ nghiệp vụ. Nestlé công bố sử dụng ký số; nhóm lựa chọn ký ảnh OTP riêng cho PoC.

**Điểm tham khảo:** quy trình chuẩn bị tài liệu, khai báo người xem
xét/người ký, thông tin liên hệ, kênh Email/SMS, hình thức ký, vị trí ký
và bước rà soát trước khi gửi. Tài liệu FPT phân biệt ký ảnh có OTP với
các phương thức ký số như USB Token/chứng thư số.

**Bài học áp dụng:** gom thông tin tài liệu, người tham gia, kênh xác
minh và vị trí ký vào bước chuẩn bị; hiển thị rõ loại phương thức trước
khi phát hành; không đánh đồng OTP với chữ ký số.

**Giới hạn:** điều kiện sử dụng của FPT là chính sách dịch vụ của FPT,
không mặc nhiên là chính sách bắt buộc của dự án. Mô hình tuần tự, bốn vai trò, OTP nội bộ và các giá trị thời hạn là lựa chọn thiết kế của nhóm theo PMP-56 hiện hành, không được gán là chính sách của FPT IS hoặc Nestlé. Tài liệu hướng dẫn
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

Các tiêu chí BR-AC dưới đây là tiêu chí review tài liệu đặc tả nghiệp vụ, không thay thế SIG-AC-01 hoặc kiểm thử runtime.

| Mã       | Tiêu chí chấp nhận                                                                | Cách xác nhận                |
|----------|-----------------------------------------------------------------------------------|------------------------------|
| BR-AC-01 | Mục tiêu và vấn đề nghiệp vụ được mô tả rõ                                        | Review nội dung              |
| BR-AC-02 | Phạm vi In Scope/Out of Scope không chồng lấn SIG-BR-02..05                       | Đối chiếu các BR liên quan   |
| BR-AC-03 | Vai trò và trách nhiệm được xác định ở mức nghiệp vụ                              | Review bảng Stakeholder      |
| BR-AC-04 | Quy trình mức cao có tiền điều kiện, luồng chính, ngoại lệ và hậu điều kiện       | Review quy trình             |
| BR-AC-05 | Các Business Rules có mã và truy vết được về PMP-56                               | Kiểm tra BRR/DEC             |
| BR-AC-06 | Policy Baseline, Gate G0 và follow-up được phân biệt đúng                         | Đối chiếu PMP-56 hiện hành        |
| BR-AC-07 | Benchmark có nguồn và nêu giới hạn áp dụng                                        | Kiểm tra liên kết nguồn      |
| BR-AC-08 | Baseline Odoo Community/custom được mô tả đúng                                    | Đối chiếu PMP-40 và DEC-11   |
| BR-AC-09 | Có truy vết tới SIG-UR-01, SIG-FR-01, SIG-MF-01, SIG-RQ-CORE-01 và SIG-AC-01      | Kiểm tra Traceability Matrix |
| BR-AC-10 | Không tuyên bố build, test, tích hợp hoặc hiệu lực pháp lý khi chưa có bằng chứng | Review nội dung              |

## 13. Ma trận truy vết

| Tầng truy vết          | Mã                                | Nội dung                                                                            | Nguồn/Jira          |
|------------------------|-----------------------------------|-------------------------------------------------------------------------------------|---------------------|
| Business Requirement   | SIG-BR-01                         | Quản lý quy trình hồ sơ ký                                                          | PMP-17              |
| Business Rule | SIG-G0-BRR-01 | Người khởi tạo phải có quyền sử dụng tài liệu và phiên bản được chọn. | PMP-56 §10; DEC-08 |
| Business Rule | SIG-G0-BRR-02 | Hồ sơ ký phải gắn với phiên bản và checksum xác định. | PMP-56 §10; DEC-05 |
| Business Rule | SIG-G0-BRR-03 | Không thay đổi file gốc của hồ sơ đang ký. Đổi nội dung sau phát hành phải tạo cả phiên bản mới và hồ sơ thay thế, không chuyển chữ ký cũ. | PMP-56 §10; DEC-05 |
| Business Rule | SIG-G0-BRR-04 | Tuyến ký phải xác định người ký, vai trò, thứ tự và vị trí hoặc phần cần xác nhận. | PMP-56 §10; DEC-03 |
| Business Rule | SIG-G0-BRR-05 | Người ký không hợp lệ phải được yêu cầu chỉnh sửa trước khi lưu hồ sơ hợp lệ. | PMP-56 §10; DEC-02, DEC-08 |
| Business Rule | SIG-G0-BRR-06 | Hồ sơ phải có phương thức xác minh và hạn ký theo DEC-02 và DEC-04. | PMP-56 §10; DEC-02, DEC-04 |
| Business Rule dùng chung | SIG-G0-BRR-31 | Truy vết hành động nhạy cảm khi tạo/chỉnh Draft, chọn file/phiên bản và thiết lập tuyến, người ký, kênh/hạn; liên kết SIG-UR-01, SIG-FR-01, SIG-MF-01 (S01–S05) và SIG-RQ-CORE-01; không tự tạo AC nguồn mới | PMP-56 §10; DEC-07 |
| Business Rule dùng chung | SIG-G0-BRR-30, 34, 40 | Kiểm quyền server-side; không gọi ký ảnh là chữ ký số; AI không tự thêm signer/ký | PMP-56 §10; DEC-08, DEC-01/10, DEC-12/13 |
| Decision | SIG-G0-DEC-01..06, DEC-08, DEC-11 | Phương thức ký, xác minh, tuyến tuần tự, hạn, cấp lại, ranh giới Draft/hồ sơ đã phát hành, quyền và native/custom | PMP-56 §1–5, §8 |
| User Requirement | SIG-UR-01 | Nhu cầu chuẩn bị hồ sơ và tuyến ký | PMP-22; đặc tả chi tiết PMP-33 (PR #19 đang chờ chỉnh sửa) |
| Functional Requirement | SIG-FR-01                         | Hệ thống hỗ trợ chuẩn bị hồ sơ và tuyến ký                                          | REQUIREMENTS.md §5  |
| Main Flow              | SIG-MF-01                         | Chuẩn bị hồ sơ và tuyến ký                                                          | REQUIREMENTS.md §6  |
| Detailed Requirement   | SIG-RQ-CORE-01                    | File hash/version, signer roles/order, fields và expiry                             | REQUIREMENTS.md §12 |
| Acceptance Criteria    | SIG-AC-01                         | Tuyến ký luôn gắn với một phiên bản/checksum xác định                               | REQUIREMENTS.md §6  |
| Jira | PMP-17, PMP-22, PMP-33, PMP-56 | Quản lý BR, UR/đặc tả MF-01 và baseline thiết kế | Jira |

Mã định danh được giữ theo tài liệu nguồn. Nếu tài liệu phụ thuộc thay
đổi, phải cập nhật liên kết và Change Log; không tự tạo mã trùng hoặc
đổi trạng thái `Specified` thành `Confirmed`.

## 14. Giả định, ràng buộc và rủi ro

Mã BR-CON dưới đây là mã ràng buộc cục bộ cấp BR, tách với danh mục CON tại Mục 9; không phải mã RQ/AC nguồn.

| Mã     | Nội dung                                                                                   | Phân loại      | Cách xử lý                                                       |
|--------|--------------------------------------------------------------------------------------------|----------------|------------------------------------------------------------------|
| ASM-01 | PoC triển khai trên Odoo 19 Community                                                      | Baseline dự án | Đối chiếu PMP-56 và Fit-Gap                                      |
| ASM-02 | Dữ liệu demo là dữ liệu thử nghiệm được phép sử dụng                                       | Assumption     | Không đưa dữ liệu cá nhân/tài liệu thật không được phép vào demo |
| BR-CON-01 | Ký ảnh OTP SMS/Email là phương án PoC, không đồng nhất với ký số                           | Constraint     | Hiển thị đúng loại ký và mức xác minh                            |
| BR-CON-02 | Lời mời 7 ngày, hồ sơ 30 ngày từ phát hành; cấu hình được, chờ xác nhận chủ nghiệp vụ                             | Constraint     | Đối chiếu DEC-04                                                 |
| BR-CON-03 | PoC chỉ ký tuần tự; không ký song song/tuyến kết hợp | Constraint     | Đối chiếu DEC-03, không tự mở rộng                                |
| BR-CON-04 | Quyền truy cập phải được kiểm tra phía máy chủ                                             | Constraint     | Kiểm thử ACL/record rules ở giai đoạn kỹ thuật                   |
| BR-CON-05 | OCA `sign_oca` không phải dependency baseline đã chọn                                      | Constraint     | Không thêm dependency nếu chưa có quyết định thay đổi            |
| RSK-01 | Tài liệu thay đổi trong lúc chuẩn bị                                                       | Risk           | Gắn phiên bản/checksum và kiểm tra trước khi chuyển bước         |
| RSK-02 | Khai báo sai người tham gia hoặc vai trò                                                   | Risk           | Kiểm tra dữ liệu và quyền trước khi lưu                          |
| RSK-03 | Hiểu nhầm benchmark nhà cung cấp thành chính sách của dự án                                | Risk           | Ưu tiên PMP-56; benchmark chỉ để tham khảo                       |
| RSK-04 | Nhầm baseline thống nhất nội bộ với xác nhận pháp lý/bên ngoài | Risk | Ghi rõ thẩm quyền và giới hạn |
| RSK-05 | Nhầm Go cho phân tích/thiết kế với hoàn thành triển khai | Risk | Tách trạng thái Gate, tài liệu, Jira và kiểm thử |

## 15. Kết luận

SIG-BR-01 chuẩn hóa bước chuẩn bị hồ sơ trước khi MF-02 phát hành. Hồ sơ phải xác định đúng tài liệu/phiên bản/checksum, mục đích, người khởi tạo, người ký, vai trò, thứ tự tuần tự, vị trí hoặc phần xác nhận và kênh OTP/thời hạn theo baseline thiết kế. MF-01 kết thúc ở Draft; không tự phát hành, không tự thêm signer từ AI.

PMP-56 đã merge vào `main` qua PR #20, commit `9297bb8`. 13 DEC là baseline thống nhất nội bộ nhóm cho phân tích và thiết kế PoC, chưa được chủ nghiệp vụ phê duyệt chính thức. Sign Core: Go cho phân tích và thiết kế PoC; triển khai nghiệp vụ chính thức chờ xác nhận. AI-01/02: Conditional Go cho thiết kế và chuẩn bị dữ liệu; No-Go cho huấn luyện khi chưa đủ điều kiện. Các đề xuất còn mở giữ Pending. Gate G0 toàn dự án chưa Passed.

Tài liệu này không thay thế SIG-UR-01/PMP-22 và đặc tả MF-01/PMP-33. Kết quả nghiệm thu tài liệu không chứng minh chức năng đã lập trình, kiểm thử hay tích hợp thực tế.

## 16. Tài liệu tham chiếu

### 16.1. Tài liệu nội bộ dự án

1.  `Odoo/Sign/REQUIREMENTS.md` trong Odoo.zip – đặc biệt mục 1–6 và mục 12.
2.  `CUSTOMIZATION.md` – định hướng custom phân hệ.
3.  `CUSTOMIZATION_GUIDE.md` – quy chuẩn triển khai Odoo.
4.  `REFERENCE_SOURCES.md` – danh mục nguồn tham khảo.
5.  [PMP-56-Business-Policy-G0.md](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md) – PR #20 đã merge vào `main`, commit `9297bb8` ngày 30/12/2026; mục 1–5, 8, 10–11 là căn cứ chính của SIG-BR-01.

6.  Jira [PMP-17](https://dinhthanh413.atlassian.net/browse/PMP-17).
7.  Jira [PMP-22](https://dinhthanh413.atlassian.net/browse/PMP-22) – SIG-UR-01; [PMP-33](https://dinhthanh413.atlassian.net/browse/PMP-33) – SIG-MF-01, PR #19 chưa nghiệm thu lại.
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
| v0.3 | 27/12/2026 | Trần Đình Thành (bản nháp hỗ trợ AI, chờ kiểm tra/commit) | Đồng bộ PMP-56 v0.6: OTP nội bộ, tuần tự, hạn 7/30 ngày, 4 vai trò, ranh giới Draft/implementation, PEN/DEC, benchmark, RTM và metadata Jira/PR. |
| v0.4 | 01/01/2027 | Trần Đình Thành | Đồng bộ PMP-56 đã merge; cập nhật BRR-01–06, quyết định liên quan, trạng thái G0, điều kiện thay đổi tài liệu, xác minh, RTM, tham chiếu và checklist theo feedback PR #40. |
| v0.4 | 02/01/2027 | Bản đề xuất để Thành rà soát | Bổ sung BRR-31/DEC-07 trong mục 7, RTM và checklist; xác định phạm vi audit thao tác chuẩn bị hồ sơ. |

## 18. Checklist review tài liệu

Checklist dành cho người thực hiện và reviewer; đánh dấu sau khi kiểm tra thực tế. Đây là bản nháp, không tự ghi đã nghiệm thu.

- [ ] Phạm vi đúng PMP-17/SIG-BR-01, phân biệt BR-02..05, UR-01/PMP-22 và MF-01/PMP-33.
- [ ] Đối chiếu REQUIREMENTS.md và PMP-56 hiện hành trên main (commit 9297bb8); giữ nguyên mã nguồn BRR-01..06, BRR dùng chung và trạng thái Specified.
- [ ] 13 DEC là baseline thống nhất nội bộ; chưa có phê duyệt chính thức của chủ nghiệp vụ, các đề xuất chưa chốt giữ Pending.
- [ ] Gate G0 chưa Passed; Sign Core Go cho phân tích/thiết kế PoC, triển khai nghiệp vụ chờ xác nhận, AI Conditional Go cho thiết kế/chuẩn bị dữ liệu và No-Go cho huấn luyện.
- [ ] Tuyến chỉ ký tuần tự; nội bộ cần OTP khi ký, bên ngoài cần xác minh trước khi xem và kết quả xác minh còn hiệu lực khi ký; kênh và liên hệ rõ ràng.
- [ ] Mặc định lời mời 7 ngày từ phát hành lời mời, hồ sơ 30 ngày từ phát hành hồ sơ; hạn lời mời không vượt hạn hồ sơ. OTP 5 phút/5 lần sai/ít nhất 60 giây gửi lại; kiểm thử kỹ thuật ở giai đoạn sau.
- [ ] Bốn vai trò DEC-08, default deny và kiểm tra server-side; không nhầm reviewer tài liệu với actor.
- [ ] Đối chiếu BRR-31/DEC-07: truy vết người thao tác, thời điểm, trạng thái trước/sau và lý do của các hành động nhạy cảm trong chuẩn bị Draft; không ghi secret.
- [ ] MF-01 kết thúc Draft; MF-02 phát hành; đổi nội dung sau phát hành phải tạo cả phiên bản mới và hồ sơ thay thế, không chuyển chữ ký cũ.
- [ ] Không đồng nhất ký ảnh OTP với chữ ký số; không mặc định native Sign có sẵn trong Odoo 19 Community.
- [ ] RTM bảo toàn SIG-UR-01, SIG-FR-01, SIG-MF-01, SIG-RQ-CORE-01, SIG-AC-01; liên kết PMP-22, PMP-33 và PMP-56.
- [ ] Benchmark ghi rõ FPT IS/Nestlé Việt Nam và nguồn Odoo/Adobe/Docusign, không tuyên bố xác nhận doanh nghiệp hoặc chính sách benchmark là policy dự án.
- [ ] Tài liệu không khai build/test/integration/legal approval khi thiếu minh chứng.
- [ ] Nguyễn Quốc Tuấn review, PR #40 được nghiệm thu và merge trước khi chuyển Done.


