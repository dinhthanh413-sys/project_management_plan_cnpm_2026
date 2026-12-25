# PMP-17 – SIG-BR-01: Quản lý quy trình hồ sơ ký

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Mã nhiệm vụ | PMP-17 |
| Mã yêu cầu | SIG-BR-01 |
| Tên yêu cầu | Quản lý quy trình hồ sơ ký |
| Sprint | Sprint 2 |
| Người phụ trách | Trần Đình Thành |
| Phiên bản | v0.1 – Draft |
| Baseline PoC | PMP-56 v0.5 – quyết định phạm vi ngày 25/12/2026 |
| Nền tảng mục tiêu | Odoo 19.0 Community + custom addon erp_sign_student |
| Trạng thái xác nhận | Draft; chưa có xác nhận của chủ nghiệp vụ bên ngoài |

## 2. Mục đích và bối cảnh nghiệp vụ

### 2.1. Vấn đề nghiệp vụ

Quy trình ký hợp đồng có nhiều bước và nhiều bên tham gia. Nếu thông tin tài liệu, phiên bản, người tham gia, trách nhiệm, thứ tự xử lý và phương thức xác minh được quản lý rời rạc qua email hoặc trao đổi thủ công, doanh nghiệp có nguy cơ:

- Gửi nhầm tài liệu hoặc nhầm phiên bản cần ký.
- Thiếu người tham gia, sai vai trò hoặc không rõ ai cần xử lý tiếp theo.
- Thiếu thông tin cần thiết trước khi phát hành yêu cầu ký, dẫn đến phải sửa hoặc gửi lại.
- Khó theo dõi hồ sơ đang ở bước nào và ai chịu trách nhiệm.
- Khó đối chiếu lịch sử khi có thay đổi, từ chối hoặc phát sinh tranh chấp.

Đây là các rủi ro nghiệp vụ cần được hệ thống kiểm soát; không khẳng định mọi doanh nghiệp đều đang gặp các vấn đề trên.

### 2.2. Mục tiêu nghiệp vụ

Hệ thống cần chuẩn hóa việc chuẩn bị và điều phối hồ sơ ký theo một quy trình có thể kiểm soát, trong đó mỗi hồ sơ gắn với tài liệu và phiên bản xác định, có danh sách người tham gia cùng trách nhiệm rõ ràng, có tuyến xử lý được kiểm tra trước khi phát hành và có trạng thái để theo dõi.

### 2.3. Giá trị kỳ vọng

- Giảm sai sót khi chuẩn bị hồ sơ và thiết lập tuyến ký.
- Hạn chế việc gửi yêu cầu ký khi thiếu thông tin hoặc cấu hình không hợp lệ.
- Rút ngắn thời gian điều phối và giảm thao tác trao đổi thủ công.
- Làm rõ trách nhiệm của người khởi tạo, người ký và người quản lý hồ sơ.
- Tạo nền tảng truy vết giữa hồ sơ, tài liệu, phiên bản và các bước xử lý.
- Hỗ trợ chuẩn hóa quy trình giữa các phòng ban mà không tự áp đặt chính sách riêng của từng doanh nghiệp.

## 3. Phát biểu Business Requirement

**SIG-BR-01 – Quản lý quy trình hồ sơ ký**

Hệ thống phải hỗ trợ người dùng có thẩm quyền chuẩn bị và điều phối hồ sơ cần ký trên một phiên bản tài liệu xác định; cấu hình những người tham gia, vai trò, tuyến xử lý, vị trí cần xác nhận, phương thức xác minh và thời hạn theo baseline nghiệp vụ đã được chốt cho PoC; kiểm tra tính đầy đủ và hợp lệ trước khi lưu hoặc chuyển hồ sơ sang bước phát hành. Quá trình phải thể hiện rõ trạng thái và trách nhiệm xử lý, đồng thời bảo đảm việc thay đổi tài liệu không làm nhầm lẫn với phiên bản đã được đưa vào tuyến ký.

**Business outcome:** Hồ sơ được chuẩn bị nhất quán, có thể kiểm tra trước khi phát hành và có thông tin đủ để chuyển sang quy trình mời người ký.

## 4. Phạm vi nghiệp vụ

### 4.1. Trong phạm vi (In Scope)

1. Tiếp nhận hoặc lựa chọn tài liệu cần ký từ nguồn được phép truy cập.
2. Xác định tài liệu và phiên bản cụ thể; gắn thông tin kiểm tra toàn vẹn với phiên bản.
3. Xác định người khởi tạo và những người tham gia hồ sơ.
4. Khai báo vai trò và trách nhiệm của từng người tham gia.
5. Thiết lập tuyến ký theo thứ tự được hỗ trợ trong PoC.
6. Xác định vị trí hoặc trường thông tin cần người ký xác nhận.
7. Chọn kênh xác minh phù hợp với loại người ký và thông tin liên hệ đã khai báo.
8. Thiết lập thời hạn hồ sơ/lời mời theo cấu hình PoC.
9. Kiểm tra quyền truy cập, dữ liệu bắt buộc, phiên bản tài liệu và cấu hình tuyến.
10. Lưu hồ sơ ở trạng thái Draft khi dữ liệu hợp lệ.
11. Cung cấp thông tin để chuyển giao hồ sơ sang bước phát hành lời mời và theo dõi quy trình tiếp theo.

### 4.2. Ngoài phạm vi (Out of Scope)

| Nội dung | Nơi xử lý |
|---|---|
| Phân tích sâu tiêu chí định danh, xác minh và chống giả mạo người ký | SIG-BR-02 / PMP-18; SIG-UR-02 |
| Gửi lời mời, cấp token truy cập và xác minh người ký trong phiên ký | SIG-UR-02 / PMP-34 |
| Người ký xem tài liệu và thực hiện quyết định ký | SIG-UR-03 / PMP-35 |
| Hoàn thành tuyến, lưu và xuất bộ chứng cứ chi tiết | SIG-BR-03 / PMP-19; SIG-UR-04 / PMP-36 |
| Từ chối, hết hạn, hủy/thu hồi và xử lý xung đột trạng thái | SIG-BR-04 / PMP-20; SIG-UR-05 / PMP-37 |
| AI trích xuất thông tin hoặc đánh giá sai khác điều khoản | SIG-BR-05 / PMP-21; PMP-38, PMP-39 |
| Thiết kế chi tiết database, API, giao diện, model và lập trình addon | Software Design / Software Programming |
| Tích hợp nhà cung cấp chữ ký số hoặc xác nhận hiệu lực pháp lý | Ngoài phạm vi PoC theo PMP-56 |

### 4.3. Ranh giới với các Business Requirement khác

SIG-BR-01 tập trung vào việc tổ chức và điều phối quy trình chuẩn bị hồ sơ. Các yêu cầu chuyên sâu về danh tính và thứ tự hợp lệ của người ký thuộc SIG-BR-02; toàn vẹn và chứng cứ thuộc SIG-BR-03; ngoại lệ và kết thúc hồ sơ thuộc SIG-BR-04; AI hỗ trợ kiểm tra thuộc SIG-BR-05.

Một số quy tắc có liên hệ chéo, nhưng không được sao chép thành các yêu cầu độc lập trùng nghĩa. Mỗi yêu cầu chi tiết phải giữ mã truy vết đến đúng BR/UR/FR/MF/RQ/AC.

## 5. Các bên liên quan và trách nhiệm nghiệp vụ

| Vai trò | Trách nhiệm ở mức nghiệp vụ | Giới hạn |
|---|---|---|
| Người khởi tạo (Requester) | Chọn tài liệu, chuẩn bị hồ sơ, cấu hình tuyến và theo dõi hồ sơ do mình tạo theo quyền được cấp. | Không được tự vượt qua điều kiện xác minh hoặc quyền truy cập. |
| Người ký (Signer) | Nhận và xử lý đúng lượt ký được giao; xem đúng tài liệu/phiên bản. | Không được thao tác trên hồ sơ hoặc lượt không được cấp quyền. |
| Quản lý (Manager) | Theo dõi và quản lý hồ sơ trong phạm vi công ty/phạm vi được phân công. | Không mặc nhiên có quyền ký thay người khác. |
| Quản trị hệ thống (Administrator) | Quản lý cấu hình kỹ thuật và quyền hệ thống. | Quyền quản trị không tự động tạo quyền ký nghiệp vụ. |
| Chủ nghiệp vụ/người phê duyệt chính sách | Xác nhận quy tắc nghiệp vụ khi có thẩm quyền. | Không đồng nhất với người review tài liệu hoặc người quản trị kỹ thuật. |

Các vai trò ứng dụng Requester, Signer, Manager và Administrator là baseline PoC theo SIG-G0-DEC-08. Phân quyền chi tiết phải được kiểm tra ở phía máy chủ và được kiểm thử trong các nhiệm vụ thiết kế/triển khai.

## 6. Quy trình nghiệp vụ mức cao

| Bước | Hoạt động nghiệp vụ | Kết quả mong đợi |
|---|---|---|
| 1 | Người khởi tạo chọn tài liệu và phiên bản được phép sử dụng. | Xác định đúng tài liệu nguồn và phiên bản. |
| 2 | Hệ thống kiểm tra quyền truy cập và gắn thông tin nhận diện/toàn vẹn của phiên bản. | Không tạo hồ sơ từ tài liệu người dùng không có quyền sử dụng. |
| 3 | Người khởi tạo khai báo người tham gia, vai trò và tuyến xử lý. | Mỗi người có trách nhiệm và vị trí trong tuyến rõ ràng. |
| 4 | Người khởi tạo xác định vị trí/trường cần xác nhận và phương thức xác minh theo baseline. | Cấu hình hồ sơ phù hợp với từng người tham gia. |
| 5 | Người khởi tạo thiết lập thời hạn và kiểm tra lại thông tin. | Các tham số thời hạn được ghi nhận rõ ràng. |
| 6 | Hệ thống kiểm tra dữ liệu bắt buộc, quyền, phiên bản và tính hợp lệ của tuyến. | Phát hiện lỗi trước khi lưu hoặc chuyển bước. |
| 7 | Hồ sơ hợp lệ được lưu ở trạng thái Draft. | Có hồ sơ nháp gắn với phiên bản tài liệu và tuyến đã cấu hình. |
| 8 | Hồ sơ được bàn giao sang quy trình phát hành lời mời khi người có quyền thực hiện bước tiếp theo. | Không nhầm lẫn giữa hồ sơ Draft và hồ sơ đã phát hành. |

Chi tiết thao tác, luồng thay thế và điều kiện chấp nhận được đặc tả tại SIG-UR-01/SIG-MF-01 trong PMP-33. Bảng này chỉ mô tả kết quả nghiệp vụ mức cao, không thay thế Main Flow Diagram.

## 7. Baseline PoC theo PMP-56

Nguồn nội bộ được đối chiếu là [PMP-56 – Business Policy G0, phiên bản v0.5](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/PMP-56-business-policy-g0/docs/SRS/PMP-56-Business-Policy-G0.md), đặc biệt Mục 7.4. Đây là quyết định quản lý phạm vi đồ án của Trưởng nhóm ngày 25/12/2026, không phải xác nhận của doanh nghiệp bên ngoài, phê duyệt pháp lý hoặc biên bản họp.

| Chủ đề | Baseline PoC áp dụng cho SIG-BR-01 | Truy vết |
|---|---|---|
| Phương thức ký | Ký ảnh có xác thực OTP qua SMS hoặc Email; hai kênh phải được kiểm thử riêng. Không gọi là chữ ký số. | DEC-01 |
| Người dùng nội bộ | Đăng nhập Odoo và kiểm tra quyền trên từng hồ sơ. | DEC-02, DEC-08 |
| Người ký bên ngoài | Lời mời gắn với hồ sơ/người ký, kết hợp OTP gửi đến kênh đã khai báo. | DEC-02 |
| OTP | Hiệu lực mặc định 5 phút; tối đa 5 lần nhập sai; gửi lại cách nhau tối thiểu 60 giây. Giá trị cấu hình được và phải kiểm thử. | DEC-02 |
| Thứ tự ký | PoC chỉ hỗ trợ ký tuần tự; không hỗ trợ ký song song hoặc tuyến kết hợp. | DEC-03 |
| Thời hạn | Mặc định lời mời 7 ngày, hồ sơ ký 30 ngày; có thể cấu hình và gia hạn theo quyền, mọi thay đổi phải audit. | DEC-04 |
| Phát hành lại | Gửi lại lời mời trên cùng hồ sơ không tạo người ký mới; token cũ bị vô hiệu khi cấp token mới. Thay đổi nội dung tài liệu phải tạo phiên bản/hồ sơ mới. | DEC-05 |
| Vai trò | Requester, Signer, Manager, Administrator; quyền được kiểm tra server-side. | DEC-08 |
| Nền tảng | Odoo 19 Community và custom addon erp_sign_student. | DEC-11 |

### 7.1. Những giới hạn bắt buộc phải giữ

- Không tự động chuyển từ SMS sang Email hoặc ngược lại khi chưa có quy tắc phù hợp.
- Không báo SMS OTP hoạt động nếu chưa tích hợp và kiểm thử SMS gateway thật. Nếu chưa có gateway, chỉ demo Email OTP và ghi rõ giới hạn.
- Không lưu OTP dạng rõ trong log hoặc bộ chứng cứ.
- Không sửa nội dung file gốc đang được sử dụng trong hồ sơ; thay đổi nội dung phải tạo phiên bản/hồ sơ mới.
- Không cho người dùng chỉ có URL truy cập thực hiện ký trái quyền.
- Không tự cấp quyền ký thay cho Manager hoặc Administrator.
- Không tự động thêm người ký, ký, từ chối hợp đồng hoặc kết luận pháp lý dựa trên kết quả AI.
- Không tuyên bố PoC có chữ ký số, chứng thư số, chứng nhận tuân thủ hoặc giá trị pháp lý đã được xác nhận.
- Các giá trị mặc định nêu trên là baseline PoC, không được mô tả thành chính sách áp dụng cho mọi doanh nghiệp.

## 8. Kết quả và tiêu chí thành công ở mức nghiệp vụ

SIG-BR-01 được xem là đáp ứng ở mức yêu cầu nghiệp vụ khi:

1. Quy trình chuẩn bị hồ sơ và trách nhiệm các vai trò được mô tả rõ, không mâu thuẫn với SIG-BR-02 đến SIG-BR-05.
2. Hồ sơ được gắn với tài liệu/phiên bản xác định; việc thay đổi nội dung không làm thay đổi ngầm phiên bản đã chọn.
3. Tuyến ký PoC thể hiện được người tham gia, vai trò và thứ tự tuần tự.
4. Có lựa chọn phương thức xác minh, thời hạn theo baseline PoC và phân biệt rõ SMS OTP với Email OTP.
5. Hệ thống có bước kiểm tra trước khi lưu Draft; dữ liệu không hợp lệ không được chuyển sang bước phát hành.
6. Có ranh giới rõ giữa Draft, phát hành lời mời và thực hiện ký.
7. Các quy tắc có mã và truy vết được tới UR, FR, MF, RQ, AC và nhiệm vụ Jira liên quan.
8. Không có tuyên bố về tính năng, kiểm thử runtime hoặc giá trị pháp lý chưa được kiểm chứng.

Các tiêu chí trên là điều kiện nghiệm thu tài liệu nghiệp vụ. Việc chứng minh chức năng chạy đúng phải được thực hiện ở task thiết kế, lập trình và kiểm thử tương ứng; không dùng tài liệu mô tả thay cho bằng chứng runtime.

## 9. Chỉ số theo dõi giá trị nghiệp vụ

Các chỉ số dưới đây được đề xuất để đánh giá PoC; chưa phải SLA hoặc KPI doanh nghiệp đã được phê duyệt.

| Chỉ số | Cách đo | Mục đích |
|---|---|---|
| Tỷ lệ hồ sơ Draft đầy đủ | Số hồ sơ Draft có đủ trường bắt buộc / tổng số hồ sơ Draft hợp lệ | Đánh giá chất lượng bước chuẩn bị. |
| Tỷ lệ cấu hình tuyến bị trả lại | Số cấu hình bị trả lại do thiếu/sai dữ liệu / tổng số cấu hình được kiểm tra | Theo dõi lỗi chuẩn bị tuyến. |
| Thời gian chuẩn bị hồ sơ | Thời điểm lưu Draft trừ thời điểm bắt đầu tạo hồ sơ | Đánh giá thời gian thao tác. |
| Tỷ lệ phát hành không phải sửa cấu hình | Số hồ sơ được phát hành mà không phải sửa lại cấu hình / tổng số hồ sơ phát hành | Đánh giá chất lượng bàn giao từ Draft sang phát hành. |
| Tỷ lệ truy vết đủ thông tin | Số hồ sơ truy được tài liệu, phiên bản, người tạo và tuyến / tổng số hồ sơ được lấy mẫu | Đánh giá khả năng kiểm soát quy trình. |

Không đặt ngưỡng số liệu khi chưa có dữ liệu PoC hoặc quyết định của người phụ trách.

## 10. Ma trận truy vết

| Thành phần | Mã liên quan | Vai trò trong truy vết |
|---|---|---|
| Business Requirement | SIG-BR-01 | Chuẩn hóa quy trình chuẩn bị và điều phối hồ sơ ký. |
| Business Rules | SIG-G0-BRR-01..06, BRR-30, BRR-34 | Quyền sử dụng tài liệu, phiên bản/checksum, cấu hình tuyến, người ký hợp lệ, xác minh/thời hạn, kiểm tra quyền và giới hạn phương thức ký. |
| Decision Log | SIG-G0-DEC-01..06, DEC-08, DEC-11 | Phương thức ký, xác minh, thứ tự, thời hạn, phát hành lại, hủy, phân quyền và baseline Odoo. |
| User Requirement | SIG-UR-01 | Chuẩn bị hồ sơ và tuyến ký. |
| Functional Requirement | SIG-FR-01 | Hỗ trợ chuẩn bị hồ sơ và tuyến ký. |
| Main Flow | SIG-MF-01 | Chuẩn bị hồ sơ và tuyến ký. |
| Detailed Requirement | SIG-RQ-CORE-01 | Ràng buộc dữ liệu, version, signer role/order và điều kiện hồ sơ. |
| Acceptance Criteria | SIG-AC-01 | Tuyến ký luôn gắn với một phiên bản/checksum xác định. |
| Jira | PMP-17, PMP-22, PMP-33, PMP-56 | Quản lý BR, UR, đặc tả chi tiết và chính sách PoC. |

Các mã BRR/DEC được tham chiếu theo PMP-56 v0.5. Khi mã hoặc trạng thái trong tài liệu phụ thuộc thay đổi, phải cập nhật RTM và Change Log; không tự đổi Specified thành Confirmed.

## 11. Tham khảo quy trình từ sản phẩm/doanh nghiệp

Các sản phẩm dưới đây được dùng để đối chiếu cách tổ chức quy trình và trải nghiệm người dùng. Đây không phải bằng chứng rằng nhóm đã triển khai các tính năng tương tự hoặc được phép sao chép toàn bộ chính sách của nhà cung cấp.

### 11.1. FPT.eContract

Tài liệu hướng dẫn tạo hợp đồng của FPT.eContract mô tả việc chọn loại và tên tài liệu, tải file, khai báo người xem xét/người ký của nội bộ và đối tác, chọn kênh thông báo Email/SMS, chọn hình thức ký, tạo lời nhắc, bố trí trường ký và kiểm tra thông tin trước khi gửi. Tài liệu hướng dẫn ký cũng phân biệt ký ảnh thường, ký ảnh có OTP qua SMS/Email và ký số USB Token/chứng thư số.

**Điểm tham khảo cho SIG-BR-01:** gom thông tin tài liệu, người tham gia, kênh thông báo, hình thức ký và vị trí ký vào một quy trình chuẩn bị; có bước rà soát trước khi gửi; không đánh đồng OTP với chữ ký số.

Nguồn:
- [FPT.eContract – Hướng dẫn tạo hợp đồng mới](https://econtract.fpt.com/bai-huong-dan/tao-va-gui-hop-dong-dien-tu-fpt/)
- [FPT.eContract – Hướng dẫn ký tài liệu](https://econtract.fpt.com/bai-huong-dan/ky-tai-lieu/)
- [Nestlé Việt Nam – Tài liệu hướng dẫn xem xét, ký và điều phối luồng ký FPT.eContract](https://www.nestle.com.vn/sites/g/files/pydnoa216/files/2022-07/3-FPT.eContract-Xem-xet-Ky-va-%C4%90ieu-phoi-luong-ky-tai-lieu.pdf)

Tài liệu được đăng trên website Nestlé Việt Nam là tài liệu hướng dẫn thao tác, không được diễn giải thành bằng chứng về toàn bộ quy chế nội bộ hoặc phạm vi triển khai của Nestlé.

### 11.2. Odoo Sign – tham khảo hành vi sản phẩm

Tài liệu Odoo 19 mô tả việc tạo yêu cầu ký từ ứng dụng hoặc bản ghi, dùng mẫu, thêm một hoặc nhiều người ký, cấu hình thứ tự ký, xác thực, thời hạn, nhắc ký và lưu tài liệu hoàn tất cùng certificate of completion.

**Điểm tham khảo:** cách tổ chức dữ liệu hồ sơ, người ký, template, thứ tự và thời hạn trong một yêu cầu ký.

**Giới hạn:** tài liệu Odoo Sign là tài liệu sản phẩm Sign, không chứng minh Sign native có sẵn trong Odoo 19 Community. Theo Fit-Gap PMP-40, nhóm chọn custom addon làm baseline; không được suy diễn tài liệu tham khảo thành tính năng đã có trong Community.

Nguồn: [Odoo 19 – Request a signature](https://www.odoo.com/documentation/19.0/applications/productivity/sign/request_signatures.html).

### 11.3. Adobe Acrobat Sign và DocuSign

Adobe Acrobat Sign mô tả các thao tác quản lý thỏa thuận đã gửi như gửi nhắc, đặt hoặc thay đổi ngày hết hạn, hủy giao dịch và tải audit report. DocuSign mô tả thao tác void envelope với lý do và thông báo cho người nhận.

**Điểm tham khảo:** vòng đời sau khi phát hành cần có trạng thái, nhắc việc, hết hạn/hủy và lịch sử thao tác; đây là đầu vào đối chiếu cho BR-03/BR-04, không mở rộng phạm vi chi tiết của PMP-17.

Nguồn:
- [Adobe Acrobat Sign – Manage, track, and change agreements](https://helpx.adobe.com/sign/web/using/manage-documents-sent-for-signature.html)
- [DocuSign – Other Signing Actions](https://support.docusign.com/s/document-item?_LANG=enus&bundleId=yca1573855023892&language=en_US&topicId=qdy1573854987499.html)

## 12. Giả định, ràng buộc và nội dung chưa xác nhận

| Mã | Nội dung | Trạng thái/giới hạn |
|---|---|---|
| A-01 | PoC sử dụng Odoo 19 Community và custom addon erp_sign_student. | Adopted for PoC theo DEC-11; triển khai thực tế phải có task và kiểm thử riêng. |
| A-02 | Người ký bên ngoài sử dụng lời mời gắn với hồ sơ và OTP SMS/Email. | Adopted for PoC theo DEC-01/02; từng kênh phải kiểm thử riêng. |
| A-03 | PoC chỉ dùng ký tuần tự. | Adopted for PoC theo DEC-03; ký song song/kết hợp ngoài phạm vi. |
| A-04 | Thời hạn mặc định 7 ngày cho lời mời và 30 ngày cho hồ sơ. | Adopted for PoC theo DEC-04; có thể cấu hình. |
| C-01 | Không tích hợp nhà cung cấp chữ ký số bên ngoài trong PoC. | DEC-10; không tuyên bố chữ ký số hoặc giá trị pháp lý. |
| C-02 | Chưa có kết quả kiểm thử runtime cho toàn bộ luồng Sign, ACL, concurrency, OTP và checksum. | Chuyển task implementation/testing; không ghi Pass khi chưa có kết quả. |
| C-03 | Xác nhận chính thức của chủ doanh nghiệp/giảng viên chưa được chứng minh trong tài liệu này. | Giữ tách biệt với Adopted for PoC. |

## 13. Kết luận

SIG-BR-01 xác định nhu cầu nghiệp vụ chuẩn hóa việc chuẩn bị và điều phối hồ sơ ký, từ lựa chọn tài liệu đến cấu hình tuyến và kiểm tra trước khi chuyển sang bước phát hành. PMP-56 v0.5 cung cấp baseline PoC cụ thể để tránh để các quyết định đã được Trưởng nhóm chốt tiếp tục bị hiểu nhầm là Pending trong phạm vi đồ án.

Tài liệu này không thay thế đặc tả chi tiết SIG-UR-01/PMP-33, không chứng minh chức năng đã được lập trình hoặc kiểm thử và không xác nhận giá trị pháp lý của phương thức ký.

## 14. Change Log

| Phiên bản | Ngày | Người cập nhật | Nội dung |
|---|---|---|---|
| v0.1 | 25/12/2026 | Trần Đình Thành | Khởi tạo Business Requirement SIG-BR-01; đối chiếu PMP-56 v0.5 và nguồn tham khảo doanh nghiệp/sản phẩm. |
