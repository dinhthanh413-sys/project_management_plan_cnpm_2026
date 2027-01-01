# PMP-24 – Báo cáo nghiệm thu Story UR-03

## 1. Thông tin nhiệm vụ

| Trường | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-24 |
| Tên nhiệm vụ | Nghiệm thu Story UR-03 – Xem đúng phiên bản và thực hiện quyết định ký |
| Dự án | Odoo 19 – Sign ERP – CNPM 2026 |
| Sprint | Sprint 2 |
| Người thực hiện | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Pull Request | PR #35 |
| Tài liệu yêu cầu | `REQUIREMENTS.md` |
| Tài liệu đối chiếu | PMP-35 – SIG-UR-03 |
| Phiên bản báo cáo | v0.4 |
| Baseline chính sách | PMP-56 v0.6 – bản hiện hành trên `main` (DEC-01–DEC-13) |
| Business Requirement | SIG-BR-02 |
| Functional Requirement | SIG-FR-03 |
| Main Flow | SIG-MF-03 |
| Acceptance Criteria | SIG-AC-03 |
| Detailed Requirement | SIG-RQ-CORE-03 |
| Phương thức PoC | Ký ảnh xác thực OTP SMS/Email, ký tuần tự; không phải chữ ký số, không khẳng định giá trị pháp lý |
| Phạm vi nghiệm thu | Đối chiếu tài liệu, truy vết yêu cầu, quy tắc nghiệp vụ và ma trận kiểm thử |

## 2. Mục tiêu

Báo cáo này ghi nhận việc rà soát và đối chiếu Story UR-03 theo các yêu cầu nghiệp vụ, yêu cầu chức năng, luồng chính và tiêu chí chấp nhận đã xác định.

Các mục tiêu cụ thể:

- Xác định người ký được xem đúng tài liệu và đúng phiên bản tại lượt ký của mình.
- Làm rõ điều kiện xác minh danh tính và quyền thực hiện quyết định.
- Đối chiếu quy tắc Đồng ý, Từ chối và xử lý các request gửi lặp hoặc đồng thời.
- Làm rõ tính duy nhất của quyết định trong một lượt ký.
- Đối chiếu chính sách ký, xác thực và giới hạn pháp lý theo PMP-56 hiện hành trên `main`.
- Xây dựng ma trận kiểm thử để phục vụ xác minh kỹ thuật ở các bước tiếp theo.

Báo cáo tập trung vào việc nghiệm thu nội dung đặc tả và mức độ đầy đủ của truy vết yêu cầu. Báo cáo không thay thế bằng chứng triển khai, kiểm thử tích hợp hoặc kiểm thử vận hành thực tế.

## 3. Phạm vi

### 3.1. Trong phạm vi

- Người ký truy cập đúng hồ sơ và đúng phiên bản tài liệu được giao.
- Xác định đúng người ký và lượt ký hiện tại.
- Kiểm tra điều kiện xác thực trước khi cho phép quyết định.
- Thực hiện quyết định Đồng ý hoặc Từ chối.
- Kiểm soát việc gửi lại request và xử lý request trùng.
- Kiểm soát hai request cạnh tranh trên cùng một lượt ký.
- Ghi nhận trạng thái và kết quả quyết định.
- Bảo đảm quyết định của một phiên bản không tự động chuyển sang phiên bản tài liệu mới.
- Đối chiếu quyền của các vai trò Requester, Signer, Manager và Administrator.
- Đối chiếu phương thức ký PoC theo baseline PMP-56 hiện hành trên `main`.

### 3.2. Ngoài phạm vi

- Xác nhận giá trị pháp lý của chữ ký.
- Triển khai chứng thư số hoặc tích hợp nhà cung cấp chữ ký số bên ngoài.
- Chứng minh khả năng đáp ứng các yêu cầu pháp lý chuyên ngành.
- Kiểm thử lưu trữ pháp lý dài hạn.
- Kiểm thử tải hoặc kiểm thử hiệu năng quy mô lớn.
- Xác nhận triển khai thực tế toàn bộ chức năng UR-03 khi chưa có bằng chứng kỹ thuật.
- Huấn luyện hoặc triển khai mô hình AI trong phạm vi nghiệm thu tài liệu này.

## 4. Cơ sở đối chiếu

### 4.1. Tài liệu nguồn

| Tài liệu | Mục đích sử dụng |
|---|---|
| `REQUIREMENTS.md` | Nguồn yêu cầu nghiệp vụ và yêu cầu chức năng |
| PMP-35 – SIG-UR-03 | Đặc tả chi tiết Story UR-03, quy tắc xử lý và Acceptance Criteria |
| PMP-56 hiện hành trên `main` (DEC-01–DEC-13) | Baseline chính sách và các quyết định của PoC |
| PMP-37 – SIG-UR-05 | Đối chiếu các tình huống Từ chối, Hết hạn và Thu hồi có liên quan |
| Tài liệu Odoo 19 Community | Đối chiếu nền tảng kỹ thuật |
| Tài liệu khảo sát OCA `sign_oca` | Tham khảo khả năng và giới hạn của module có sẵn |

### 4.2. Nguyên tắc sử dụng nguồn

- Yêu cầu gốc được truy vết theo mã BR, FR, MF, AC và RQ tương ứng.
- Các AC phân rã trong PMP-35 được sử dụng để làm rõ cách kiểm tra yêu cầu, không thay thế mã yêu cầu gốc.
- PMP-56 v0.6 trên `main` được sử dụng làm baseline chính sách PoC; 13 quyết định DEC-01–DEC-13 là baseline phân tích và thiết kế nội bộ, không thay thế phê duyệt chính thức của chủ nghiệp vụ.
- Nội dung đã thống nhất về chính sách không đồng nghĩa với việc chức năng đã được triển khai hoặc kiểm thử thành công.
- Kết quả kiểm thử chỉ được đánh dấu đạt khi có bằng chứng chạy thực tế.
- Nội dung chưa có bằng chứng phải giữ trạng thái Chưa kiểm thử hoặc Chưa kiểm chứng.

## 5. Đối chiếu yêu cầu và truy vết

### 5.1. Yêu cầu gốc

| Nhóm | Mã | Nội dung |
|---|---|---|
| Business Requirement | SIG-BR-02 | Quản lý quá trình ký và quyết định ký của người tham gia |
| Functional Requirement | SIG-FR-03 | Người ký xem đúng phiên bản tài liệu và thực hiện quyết định khi đến lượt, đáp ứng điều kiện xác minh |
| Main Flow | SIG-MF-03 | Luồng người ký xem tài liệu và thực hiện quyết định ký |
| Acceptance Criteria | SIG-AC-03 | Tiêu chí chấp nhận của Story UR-03 |
| Detailed Requirement | SIG-RQ-CORE-03 | Các quy tắc chi tiết liên quan đến người ký, phiên bản, xác thực và quyết định |

### 5.2. Tiêu chí chấp nhận gốc

Đối với SIG-AC-03, cần bảo đảm tiêu chí sau được giữ nguyên theo yêu cầu nguồn:

> Gửi lại cùng quyết định không tạo hai lượt ký cho một người và phiên bản.

Tiêu chí này được sử dụng để kiểm soát việc xử lý request lặp, tránh tạo nhiều bản ghi quyết định cho cùng một người ký trên cùng một phiên bản tài liệu.

### 5.3. Đối chiếu các Acceptance Criteria phân rã trong PMP-35

| Mã AC | Tình huống được kiểm tra | Kết quả mong đợi | Liên kết |
|---|---|---|---|
| AC-03-08 | Người ký A đã ký xong và gửi lại cùng quyết định với cùng khóa | Trả về kết quả đã lưu, không tạo bản ghi quyết định mới | EX-07, SIG-BRR-03-07 |
| AC-03-13 | Hai request cùng token, cùng lượt ký được gửi gần như đồng thời | Chỉ một quyết định được ghi nhận; request còn lại nhận kết quả đã ghi hoặc trạng thái đang xử lý | SIG-RQ-CORE-03, Mục 5.3 PMP-35 |
| AC-03-22 | Cùng Idempotency Key nhưng người ký gửi Đồng ý rồi gửi Từ chối | Request sau bị từ chối với lỗi xung đột; chỉ quyết định đầu tiên được ghi nhận | Mục 5.3 PMP-35 |
| AC-03-23 | Request đầu vẫn đang xử lý, nhà cung cấp chưa phản hồi và request thứ hai đến | Trả trạng thái đang xử lý; không gọi nhà cung cấp lần nữa | Mục 5.3 PMP-35 |
| AC-03-24 | Người ký mở hai tab, một tab Đồng ý và một tab Từ chối, hai request đến đồng thời | Chỉ một quyết định được ghi nhận cho lượt ký đó | Mục 5.3 PMP-35 |

**Lưu ý về phạm vi Idempotency:**

- AC-03-08 kiểm tra gửi lại cùng quyết định và cùng khóa.
- AC-03-22 kiểm tra cùng khóa nhưng nội dung quyết định khác nhau.
- AC-03-13 và AC-03-23 kiểm tra xử lý request đồng thời hoặc request đến khi request trước chưa hoàn tất.
- AC-03-24 kiểm tra tính duy nhất của quyết định khi hai tab gửi hai quyết định khác nhau.

Không gộp các tình huống này thành một trường hợp kiểm tra duy nhất vì chúng có điều kiện đầu vào và kết quả mong đợi khác nhau.

### 5.4. Nguyên tắc truy vết

Các AC phân rã trong PMP-35 làm rõ cách kiểm tra các yêu cầu của SIG-AC-03. Chúng không thay thế các mã nguồn SIG-BR-02, SIG-FR-03, SIG-MF-03, SIG-AC-03 và SIG-RQ-CORE-03.

Trong quá trình đối chiếu, SIG-BRR-03-07 và SIG-FR-03-06 được giữ đúng vai trò liên kết với các quy tắc chống xử lý trùng; không sử dụng mã AC phân rã thay cho mã yêu cầu nguồn.

Chuỗi truy vết: SIG-AC-03 (tiêu chí nguồn) → SIG-BRR-03-07 (quy tắc chống trùng) → FR-03-06 (chức năng thực hiện quy tắc) → AC-03-08, 13, 22, 23, 24 (tình huống kiểm tra).

## 6. Đối chiếu Main Flow SIG-MF-03

### 6.1. Luồng xử lý chính

| Bước | Hoạt động | Điều kiện hoặc kết quả mong đợi |
|---|---|---|
| 1 | Người ký truy cập hồ sơ được giao | Xác định đúng hồ sơ và người ký |
| 2 | Hệ thống kiểm tra lượt ký | Người ký phải đúng lượt và đúng thứ tự |
| 3 | Hệ thống kiểm tra phiên bản tài liệu | Hiển thị đúng phiên bản được phát hành cho lượt ký |
| 4 | Người ký thực hiện xác minh | Đáp ứng phương thức xác thực được áp dụng |
| 5 | Người ký xem nội dung tài liệu | Nội dung được hiển thị đúng phiên bản |
| 6 | Người ký chọn Đồng ý hoặc Từ chối | Chỉ cho phép quyết định khi đủ điều kiện |
| 7 | Hệ thống kiểm tra request | Kiểm tra khóa Idempotency, trạng thái lượt ký và tính hợp lệ |
| 8 | Hệ thống ghi nhận quyết định | Chỉ ghi nhận một quyết định hợp lệ cho lượt ký |
| 9 | Hệ thống cập nhật trạng thái | Cập nhật kết quả và thông tin liên quan |
| 10 | Hệ thống lưu dấu vết | Ghi nhận lịch sử xử lý phục vụ đối soát |

### 6.2. Nguyên tắc kiểm soát

- Không cho phép người ký thực hiện quyết định khi chưa đến lượt.
- Không cho phép quyết định trên phiên bản tài liệu không còn hiệu lực.
- Không cho phép người khác quyết định thay người ký.
- Không tạo nhiều quyết định cho cùng một người ký trên cùng một phiên bản và lượt ký.
- Không gọi lại nhà cung cấp xử lý khi request trước vẫn đang được xử lý.
- Không tự động chuyển quyết định từ phiên bản cũ sang phiên bản mới.

## 7. Các quy tắc nghiệp vụ quan trọng

### 7.1. Quy tắc người ký và quyền quyết định

- Người thực hiện quyết định phải đúng người ký được giao.
- Người ký phải đáp ứng điều kiện xác thực và quyền thực hiện theo DEC-02.
- Người ký nội bộ phải đăng nhập Odoo, có quyền, đúng lượt và phiên bản; khi Đồng ý/ký ảnh vẫn phải xác minh OTP thành công. Không yêu cầu OTP bổ sung khi Từ chối.
- Người ký bên ngoài phải có lời mời hợp lệ; khi Đồng ý hoặc Từ chối phải có kết quả xác minh OTP còn hiệu lực, gắn đúng người, hồ sơ, phiên bản và lượt.
- Người ký chỉ được quyết định khi đến lượt trong luồng ký tuần tự.
- Không cho phép bất kỳ ai, kể cả Administrator, quyết định thay người ký.

### 7.2. Quy tắc phiên bản tài liệu

- Mỗi hồ sơ ký phải gắn với một phiên bản tài liệu cụ thể.
- Người ký phải xem đúng phiên bản được phát hành cho mình.
- Khi nội dung tài liệu thay đổi, phải tạo phiên bản hoặc hồ sơ mới theo chính sách.
- Quyết định trên phiên bản cũ không tự động có hiệu lực đối với phiên bản mới.
- Hệ thống kiểm tra lại checksum tại thời điểm gửi quyết định; checksum hoặc phiên bản không khớp thì chặn ký.
- Không cho Đồng ý khi thiếu trường ký bắt buộc; Từ chối không yêu cầu trường ký nhưng bắt buộc nhập lý do.

### 7.3. Quy tắc Idempotency

Mỗi lượt ký của một người trên một phiên bản chỉ có tối đa một quyết định. Idempotency Key gắn với người ký, hồ sơ, phiên bản, lượt ký và payload quyết định. Khi cùng người ký + hồ sơ + phiên bản + lượt ký gửi lại cùng key và cùng payload, hệ thống chỉ trả kết quả đã lưu (nếu người yêu cầu vẫn đủ quyền truy cập) hoặc trạng thái đang xử lý; không tạo quyết định mới và không gọi lại nhà cung cấp. Cùng key nhưng payload khác (ví dụ Đồng ý rồi Từ chối) phải trả lỗi xung đột.

Cần phân biệt hai nguyên tắc:

1. **Retry cùng giao dịch:** cùng người ký, hồ sơ, phiên bản, lượt ký, Idempotency Key và payload được coi là lần gửi lại của giao dịch cũ. Sau khi kiểm tra lại quyền, hệ thống trả kết quả đã lưu hoặc trạng thái đang xử lý; không ghi thêm quyết định, không tạo lượt ký mới và không gọi lại nhà cung cấp.
2. **Token đã tiêu thụ:** OTP/token xác minh đã dùng không được tái sử dụng để khởi tạo một giao dịch ký mới. Đây không phải retry hợp lệ của giao dịch cũ. Tính duy nhất của quyết định vẫn áp dụng kể cả khi request mới dùng Idempotency Key khác.

Idempotency Key không thay thế quy tắc duy nhất của quyết định. Khi request có khóa khác nhưng lượt ký đã có quyết định hợp lệ, hệ thống vẫn phải kiểm tra trạng thái lượt ký và từ chối quyết định tiếp theo.

### 7.4. Quy tắc request đồng thời

- Hai request hợp lệ cạnh tranh trên cùng một lượt ký không được tạo hai quyết định.
- Giao dịch hợp lệ commit đầu tiên quyết định trạng thái theo DEC-09.
- Request đến sau phải kiểm tra lại trạng thái và tính hợp lệ trước khi ghi nhận.
- Nếu request đầu vẫn đang xử lý, request sau nhận trạng thái đang xử lý.
- Không gọi nhà cung cấp lần thứ hai đối với cùng thao tác đang xử lý.

### 7.5. Quy tắc Từ chối và Thu hồi

- Từ chối là quyết định của người ký đúng lượt, đúng phiên bản và đủ quyền; người nội bộ phải đăng nhập Odoo nhưng không cần OTP bổ sung, người bên ngoài phải có lời mời hợp lệ và OTP còn hiệu lực.
- Người từ chối bắt buộc nhập lý do; hồ sơ chuyển `Rejected`, kết thúc luồng, chặn các lượt còn lại và giữ nguyên lịch sử quyết định đã ghi.
- Từ chối là quyết định của người ký, không đồng nhất với thu hồi do Requester sở hữu hồ sơ hoặc Manager được phân quyền thực hiện.
- Việc thu hồi hồ sơ chưa hoàn tất phải tuân theo quyền được cấp.
- Khi thu hồi phải bắt buộc nhập lý do.
- Không được nhầm lẫn Từ chối với Thu hồi hoặc Hết hạn.

### 7.6. Quy tắc AI

- AI chỉ có vai trò hỗ trợ theo chính sách được thống nhất.
- Kết quả AI không thay thế quyết định của người ký.
- Không tự động coi kết quả AI là bằng chứng xác thực danh tính.
- Không tự động chuyển kết quả AI thành quyết định Đồng ý hoặc Từ chối.
- Các chính sách AI phải tuân theo baseline PMP-56 hiện hành trên `main` và trạng thái kiểm chứng riêng.

## 8. Ma trận kiểm thử

### 8.1. Nguyên tắc

Các trường hợp dưới đây là ma trận kiểm thử dự kiến để đối chiếu yêu cầu và chuẩn bị xác minh kỹ thuật. Khi chưa có bằng chứng chạy thực tế, trạng thái phải giữ là **Chưa kiểm thử**.

| Mã TC | Tình huống kiểm thử | Kết quả mong đợi | Trạng thái |
|---|---|---|---|
| TC-24-01 | Người ký truy cập hồ sơ được giao | Hiển thị đúng hồ sơ của người ký | Chưa kiểm thử |
| TC-24-02 | Người không được giao truy cập hồ sơ | Hệ thống từ chối truy cập, không lộ nội dung hồ sơ | Chưa kiểm thử |
| TC-24-03 | Người ký truy cập khi chưa đến lượt | Không cho phép thực hiện quyết định | Chưa kiểm thử |
| TC-24-04 | Người ký xem hồ sơ có phiên bản hợp lệ | Hiển thị đúng phiên bản được phát hành | Chưa kiểm thử |
| TC-24-05 | Người ký truy cập phiên bản đã bị thay thế | Không cho phép quyết định trên phiên bản không còn hiệu lực | Chưa kiểm thử |
| TC-24-06 | Người ký chưa hoàn thành xác thực | Không cho phép thực hiện quyết định | Chưa kiểm thử |
| TC-24-07 | Người có quyền thu hồi hồ sơ chưa hoàn tất | Chỉ cho phép thu hồi khi đúng quyền và bắt buộc lý do | Chưa kiểm thử |
| TC-24-08 | Người ký chọn Từ chối | Ghi nhận quyết định Từ chối và trạng thái tương ứng; bắt buộc lý do | Chưa kiểm thử |
| TC-24-09 | Người ký gửi quyết định trên lượt ký đã kết thúc | Không tạo quyết định mới | Chưa kiểm thử |
| TC-24-10 | Cùng người ký gửi lại cùng quyết định trên cùng hồ sơ, phiên bản và lượt ký, với cùng Idempotency Key và payload | Sau khi kiểm tra lại quyền, trả kết quả đã lưu hoặc trạng thái đang xử lý; không tạo quyết định/lượt ký mới và không gọi nhà cung cấp lần nữa | Chưa kiểm thử |
| TC-24-11 | Cùng người ký, hồ sơ, phiên bản và lượt ký; dùng cùng Idempotency Key nhưng đổi payload từ Đồng ý sang Từ chối (hoặc ngược lại) | Trả lỗi xung đột; không ghi nhận quyết định thứ hai và không ghi đè kết quả đã lưu | Chưa kiểm thử |
| TC-24-12 | Hai request cùng quyết định, cùng khóa được gửi đồng thời | Chỉ một quyết định được ghi; request còn lại nhận kết quả đã ghi hoặc trạng thái phù hợp | Chưa kiểm thử |
| TC-24-13 | Request đầu đang xử lý, request thứ hai đến | Trả trạng thái đang xử lý hoặc kết quả đã lưu; không tạo quyết định trùng | Chưa kiểm thử |
| TC-24-14 | Hai giao dịch cạnh tranh trên cùng lượt ký | Giao dịch hợp lệ commit đầu tiên quyết định trạng thái (DEC-09); request sau kiểm tra lại và bị từ chối nếu không còn hợp lệ | Chưa kiểm thử |
| TC-24-15 | Kiểm tra kết quả AI trong luồng ký | AI chỉ hỗ trợ; không tự động thay người ký quyết định | Chưa kiểm thử |
| TC-24-16 | Kiểm tra dấu vết sau khi người ký quyết định | Lưu được thông tin phục vụ đối soát theo yêu cầu | Chưa kiểm thử |
| TC-24-17 | Request có kết quả không xác định hoặc lỗi xử lý | Không tự tạo quyết định thứ hai; trạng thái phải được kiểm tra trước khi xử lý lại | Chưa kiểm thử |
| TC-24-18 | Kiểm tra việc gọi nhà cung cấp khi request trước đang xử lý | Không gọi nhà cung cấp lần nữa cho cùng thao tác đang xử lý | Chưa kiểm thử |
| TC-24-19 | Người ký đã quyết định trên phiên bản v1, tài liệu được phát hành phiên bản v2 | Quyết định của v1 không tự động chuyển sang v2 | Chưa kiểm thử |
| TC-24-20 | Ký và Từ chối cùng lượt được gửi đồng thời, khác Idempotency Key | Chỉ quyết định commit hợp lệ đầu tiên được ghi; request còn lại bị từ chối | Chưa kiểm thử |
| TC-24-21 | Người ký Đồng ý khi đủ điều kiện | Ghi một quyết định, gắn đúng người, lượt và phiên bản | Chưa kiểm thử |
| TC-24-22 | Đồng ý khi thiếu trường bắt buộc | Chặn ký và chỉ rõ trường thiếu | Chưa kiểm thử |
| TC-24-23 | Checksum thay đổi trước khi ký | Chặn ký, ghi nhật ký | Chưa kiểm thử |
| TC-24-24 | Dùng lại OTP/token xác minh đã hết hạn hoặc đã tiêu thụ để khởi tạo một giao dịch ký mới | Máy chủ từ chối xác minh và không tạo quyết định mới. Phân biệt với retry cùng giao dịch tại TC-24-10, chỉ được trả kết quả đã lưu sau khi kiểm tra lại quyền | Chưa kiểm thử |
| TC-24-25 | Người ký nội bộ chưa xác minh OTP nhưng chọn Đồng ý/ký ảnh | Chặn quyết định; không ghi nhận chữ ký | Chưa kiểm thử |
| TC-24-26 | Người ký nội bộ đăng nhập Odoo, có quyền và đúng lượt/phiên bản, OTP hợp lệ rồi Đồng ý | Cho phép ghi nhận đúng một quyết định cho đúng lượt và phiên bản | Chưa kiểm thử |
| TC-24-27 | Người ký nội bộ OTP hết hạn hoặc đã sử dụng trước khi Đồng ý/ký ảnh | Yêu cầu xác minh lại; không ghi nhận quyết định | Chưa kiểm thử |
| TC-24-28 | Người ký nội bộ Từ chối khi đã đăng nhập Odoo, có quyền và đúng lượt/phiên bản | Cho phép Từ chối không cần OTP bổ sung; bắt buộc lý do, chuyển hồ sơ sang `Rejected`, chặn lượt còn lại và giữ lịch sử | Chưa kiểm thử |
| TC-24-29 | Người ký bên ngoài Từ chối với lời mời hợp lệ và OTP còn hiệu lực, đúng người/hồ sơ/phiên bản/lượt | Cho phép Từ chối sau khi xác minh; bắt buộc lý do, chuyển hồ sơ sang `Rejected`, chặn lượt còn lại và giữ lịch sử | Chưa kiểm thử |

### 8.2. Đối chiếu các trường hợp Idempotency

| Trường hợp | Điều kiện | Kết quả cần bảo đảm |
|---|---|---|
| Gửi lại cùng quyết định | Cùng khóa, cùng nội dung | Trả kết quả đã lưu |
| Cùng khóa, khác quyết định | Cùng khóa nhưng Đồng ý và Từ chối khác nhau | Lỗi xung đột |
| Hai request cùng khóa đồng thời | Cùng lượt ký và cùng nội dung | Một quyết định được ghi |
| Request đầu đang xử lý | Nhà cung cấp chưa phản hồi | Request sau nhận trạng thái đang xử lý, không gọi lại nhà cung cấp |
| Hai tab khác quyết định | Một tab Đồng ý, một tab Từ chối | Chỉ một quyết định được ghi |
| Hai khóa khác nhau nhưng cùng lượt ký | Lượt ký đã có quyết định hợp lệ | Kiểm tra trạng thái và từ chối quyết định tiếp theo |

## 9. Đánh giá môi trường và khả năng kiểm chứng

### 9.1. Môi trường

| Thành phần | Thông tin |
|---|---|
| ERP | Odoo 19 Community |
| Database | PostgreSQL 15 |
| Triển khai | Docker Compose |
| Addon tùy chỉnh | `erp_sign_student` |
| Module khảo sát | OCA `sign_oca` |
| Phạm vi báo cáo | Đối chiếu đặc tả, chính sách và khả năng kiểm chứng |

### 9.2. Đối chiếu kiến trúc và phương thức ký

- Kiến trúc mục tiêu của dự án là Odoo 19 Community kết hợp addon tùy chỉnh `erp_sign_student`.
- Module native `sign` của Odoo Community không được xem là chức năng sẵn có đã đáp ứng đầy đủ yêu cầu của dự án.
- OCA `sign_oca` chỉ dùng để khảo sát, không được chọn làm dependency baseline (DEC-11).
- Việc khảo sát module có sẵn không đồng nghĩa với việc kiến trúc cuối cùng sử dụng module đó.
- Theo baseline PMP-56 hiện hành trên `main`, phương thức ký trong phạm vi PoC là chữ ký dạng hình ảnh kết hợp xác thực OTP qua SMS hoặc Email, áp dụng theo luồng ký tuần tự. Phương thức này không được xem là chữ ký số và báo cáo không khẳng định giá trị pháp lý của chữ ký khi chưa có căn cứ xác nhận tương ứng.

### 9.3. Đối soát yêu cầu và khả năng kiểm chứng

| Nội dung | Đánh giá |
|---|---|
| Quy tắc xem đúng phiên bản | Có yêu cầu trong đặc tả, chưa kiểm thử |
| Điều kiện xác thực người ký | Có yêu cầu trong đặc tả, chưa kiểm thử |
| Quy tắc chỉ người ký được giao mới quyết định | Có yêu cầu trong đặc tả, chưa kiểm thử |
| Chống gửi trùng cùng quyết định | Có yêu cầu trong đặc tả, chưa kiểm thử |
| Xử lý cùng Idempotency Key nhưng khác nội dung | Có yêu cầu trong đặc tả, chưa kiểm thử |
| Xử lý request đồng thời | Có yêu cầu trong đặc tả, chưa kiểm thử |
| Xử lý request khi giao dịch đầu đang chạy | Có yêu cầu trong đặc tả, chưa kiểm thử |
| Đối soát giao dịch cạnh tranh theo DEC-09 | Có yêu cầu trong đặc tả, chưa kiểm thử |
| Ghi nhận dấu vết quyết định | Có yêu cầu trong đặc tả, chưa kiểm thử |
| Không chuyển quyết định sang phiên bản mới | Có yêu cầu trong đặc tả, chưa kiểm thử |
| Chính sách AI | Đã có baseline, chưa kiểm chứng kỹ thuật |

**Kết luận Mục 9:** Các quy tắc đã được xác định trong đặc tả và baseline chính sách. Tuy nhiên, chưa có đủ bằng chứng kiểm thử thực tế để kết luận các quy tắc đã được triển khai và hoạt động đúng trên môi trường Odoo.

## 10. Đối chiếu chính sách và quyết định PMP-56

### 10.1. Nguyên tắc phân loại

Các quyết định được phân loại theo trạng thái chính sách của PoC, không dựa riêng vào việc chức năng đã được triển khai hay chưa.

- **Adopted for PoC:** Chính sách được chọn áp dụng trong phạm vi PoC.
- **Deferred:** Nội dung được để ngoài phạm vi PoC.
- **Chưa kiểm chứng:** Chưa có bằng chứng xác nhận triển khai hoặc kiểm thử kỹ thuật.
- **Không phải xác nhận pháp lý:** Không được hiểu là chứng nhận hoặc kết luận về hiệu lực pháp lý.

### 10.2. Bảng quyết định

| Mã DEC | Nội dung quyết định | Trạng thái chính sách | Trạng thái kiểm chứng |
|---|---|---|---|
| DEC-01 | Phương thức PoC: ký ảnh kết hợp xác thực OTP SMS/Email, ký tuần tự | Adopted for PoC | Chưa xác nhận triển khai và kiểm thử đầy đủ |
| DEC-02 | Người nội bộ đăng nhập Odoo, có quyền và đúng lượt/phiên bản; khi Đồng ý/ký ảnh phải xác minh OTP thành công. Người ngoài cần lời mời hợp lệ và OTP còn hiệu lực. Khi Từ chối: nội bộ không cần OTP bổ sung; bên ngoài cần lời mời hợp lệ và OTP còn hiệu lực. | Adopted for PoC | Chưa xác nhận triển khai và kiểm thử đầy đủ |
| DEC-03 | Áp dụng luồng ký tuần tự | Adopted for PoC | Chưa xác nhận triển khai và kiểm thử đầy đủ |
| DEC-04 | Lời mời 7 ngày, hồ sơ ký 30 ngày từ khi phát hành | Adopted for PoC | Chưa kiểm chứng |
| DEC-05 | Cấp token mới làm token cũ mất hiệu lực; tài liệu đổi thì tạo phiên bản/hồ sơ mới | Adopted for PoC | Chưa kiểm chứng |
| DEC-06 | Người ký đúng lượt có thể Từ chối, bắt buộc lý do; hồ sơ chuyển `Rejected`, kết thúc luồng và chặn các lượt còn lại, bảo toàn lịch sử. Revoke do Requester sở hữu/Manager được phân quyền, chỉ khi chưa hoàn tất và có lý do. | Adopted for PoC | Chưa kiểm chứng |
| DEC-07 | Bộ chứng cứ ghi nối tiếp; lưu trữ pháp lý dài hạn ngoài PoC | Adopted for PoC | Chưa kiểm chứng |
| DEC-08 | Bốn vai trò Requester, Signer, Manager, Administrator; không cho phép bất kỳ ai, kể cả Administrator, quyết định thay người ký | Adopted for PoC | Chưa kiểm chứng đầy đủ |
| DEC-09 | Giao dịch hợp lệ commit đầu tiên quyết định trạng thái; transaction, khóa hoặc version check, idempotency | Adopted for PoC | Chưa kiểm chứng |
| DEC-10 | Không tuyên bố chữ ký số, giá trị pháp lý hay chứng nhận | Adopted for PoC | Không phải xác nhận pháp lý |
| DEC-11 | OCA `sign_oca` chỉ dùng để khảo sát, không chọn làm dependency baseline; sử dụng kiến trúc custom `erp_sign_student` | Adopted for PoC | Chưa xác nhận triển khai đầy đủ |
| DEC-12 | Chính sách AI-01 theo PMP-56 hiện hành trên `main` | Adopted for PoC | Chưa kiểm chứng; huấn luyện model đang No-Go |
| DEC-13 | Chính sách AI-02/playbook theo PMP-56 hiện hành trên `main` | Adopted for PoC | Chưa kiểm chứng; huấn luyện model đang No-Go |

### 10.3. Nội dung Deferred

**Kết luận trạng thái G0 theo PMP-56 v0.6:** Sign Core được Go cho phân tích và thiết kế trong phạm vi PoC; triển khai nghiệp vụ chính thức vẫn Pending xác nhận của chủ nghiệp vụ. AI-01/AI-02 Conditional Go cho thiết kế và chuẩn bị dữ liệu; AI Training No-Go khi chưa đủ điều kiện dữ liệu và các gate. Gate G0 toàn dự án chưa Passed. Trạng thái này không phủ định việc 13 DEC đã được Adopted for PoC; cũng không chứng minh chức năng đã triển khai hoặc kiểm thử Pass.

**Deferred, ngoài phạm vi PoC:** xác nhận giá trị pháp lý; chứng thư số và nhà cung cấp chữ ký số bên ngoài; lưu trữ pháp lý dài hạn; ký song song; KYC.

Các nội dung Deferred không được xem là điều kiện để kết luận PoC đã hoàn tất. Việc đưa các nội dung này vào phạm vi chỉ thực hiện khi có thay đổi phạm vi và quyết định tương ứng.

## 11. Kết quả đối chiếu

### 11.1. Mức độ đầy đủ của tài liệu

| Nội dung | Kết quả |
|---|---|
| Xác định yêu cầu gốc | Đã đối chiếu |
| Truy vết BR, FR, MF, AC và RQ | Đã đối chiếu theo tài liệu nguồn |
| Làm rõ các AC phân rã về Idempotency | Đã bổ sung |
| Làm rõ quy tắc phiên bản tài liệu | Đã bổ sung |
| Làm rõ quy tắc người ký và quyền quyết định | Đã bổ sung |
| Đối chiếu phương thức ký PoC | Đã đồng bộ PMP-56 hiện hành trên `main` |
| Phân loại các quyết định chính sách | Đã bổ sung |
| Ma trận kiểm thử | Đã xây dựng |
| Bằng chứng kiểm thử thực tế | Chưa có đầy đủ |

### 11.2. Kết quả kiểm chứng kỹ thuật

- Chưa có đủ bằng chứng để kết luận toàn bộ chức năng UR-03 đã được triển khai hoàn chỉnh.
- Các trường hợp trong Mục 8 hiện là ma trận kiểm thử, chưa được xác nhận Pass.
- Các quyết định Adopted for PoC là chính sách được chọn, không đồng nghĩa với việc đã triển khai thành công.
- AI-01 và AI-02 Conditional Go cho thiết kế/chuẩn bị dữ liệu; AI Training No-Go cho đến khi đáp ứng điều kiện dữ liệu và gate. Chưa có kết luận triển khai AI hoặc kiểm thử Pass.
- Các nội dung Deferred chỉ mở lại khi phạm vi thay đổi.

### 11.3. Kết quả chung

Báo cáo đã làm rõ các yêu cầu, quy tắc nghiệp vụ, quan hệ truy vết, các tình huống xử lý request lặp và đồng thời, đồng thời đồng bộ các quyết định chính sách theo PMP-56 hiện hành trên `main`.

Tuy nhiên, kết quả hiện tại chỉ xác nhận mức độ hoàn thiện của tài liệu và việc đối chiếu chính sách. Chưa đủ cơ sở để xác nhận triển khai kỹ thuật hoặc nghiệm thu kết quả kiểm thử thực tế.

## 12. Kết luận và kiến nghị

### 12.1. Kết luận

PMP-24 đã được cập nhật để đối chiếu Story UR-03 theo SIG-BR-02, SIG-FR-03, SIG-MF-03, SIG-AC-03 và SIG-RQ-CORE-03.

Báo cáo đã làm rõ:

- Người ký phải xem đúng phiên bản tài liệu và đúng lượt ký.
- Quyết định chỉ được thực hiện bởi đúng người ký sau khi đáp ứng điều kiện xác minh.
- Một người ký trên một phiên bản và một lượt ký chỉ có tối đa một quyết định.
- Retry cùng giao dịch phải giữ nguyên người ký, hồ sơ, phiên bản, lượt ký, Idempotency Key và payload; chỉ trả kết quả đã lưu/trạng thái đang xử lý sau khi kiểm tra lại quyền. Cùng key nhưng khác payload phải trả lỗi xung đột.
- OTP/token đã tiêu thụ không được dùng để khởi tạo giao dịch ký mới.
- Request đồng thời phải được kiểm soát bằng giao dịch và kiểm tra trạng thái theo DEC-09.
- Phương thức ký PoC là chữ ký hình ảnh kết hợp OTP SMS/Email theo luồng ký tuần tự, không tuyên bố là chữ ký số hoặc khẳng định giá trị pháp lý.
- Các quyết định chính sách được phân loại rõ giữa Adopted for PoC và Deferred.

### 12.2. Giới hạn và điều kiện tiếp theo

- Sign Core: Go cho phân tích và thiết kế PoC; triển khai nghiệp vụ chính thức Pending xác nhận của chủ nghiệp vụ. Gate G0 toàn dự án chưa Passed.
- AI-01/AI-02: Conditional Go cho thiết kế và chuẩn bị dữ liệu; AI Training No-Go khi chưa đủ điều kiện.
- Các TC trong Mục 8 vẫn giữ trạng thái Chưa kiểm thử khi chưa có bằng chứng chạy thực tế.
- Các DEC Adopted for PoC vẫn cần xác minh kỹ thuật tương ứng.
- Nội dung Deferred chỉ mở lại khi phạm vi thay đổi.

### 12.3. Kiến nghị

1. Tiếp tục đối chiếu nội dung báo cáo với PMP-35 và PMP-56 trước khi chốt tài liệu.
2. Khi có triển khai, thực hiện kiểm thử các trường hợp trong Mục 8, ưu tiên Idempotency, request đồng thời và kiểm soát phiên bản.
3. Lưu bằng chứng kiểm thử tương ứng với từng TC.
4. Không chuyển trạng thái TC sang Pass nếu chưa có kết quả và bằng chứng thực tế.
5. Chỉ kết luận nghiệm thu kỹ thuật sau khi có kết quả triển khai và kiểm thử được reviewer xác nhận.

## 13. Change Log

| Phiên bản | Ngày | Người cập nhật | Nội dung thay đổi |
|---|---|---|---|
| v0.1 | 23/12/2026 | Nguyễn Quốc Tuấn | Bản báo cáo ban đầu cho PMP-24 – Story UR-03 |
| v0.2 | 25/12/2026 | Nguyễn Quốc Tuấn | Cập nhật theo feedback review; hoàn thiện truy vết SIG-AC-03 và các AC phân rã; bổ sung các tình huống Idempotency và TC-24-20 đến TC-24-24; đồng bộ baseline PMP-56 v0.5; bổ sung DEC-04 đến DEC-07, DEC-09, DEC-10; phân loại Deferred; cập nhật quy tắc checksum, trường ký bắt buộc và thông tin PR #35 |
| v0.3 | 01/01/2027 | Nguyễn Quốc Tuấn | Đồng bộ PMP-56 hiện hành trên `main`; làm rõ OTP nội bộ khi Đồng ý/ký ảnh và Từ chối; bổ sung TC-24-25 đến TC-24-28; làm rõ DEC-06 về trạng thái `Rejected`, lý do, chặn lượt còn lại và bảo toàn lịch sử. |
| v0.4 | 01/01/2027 | Nguyễn Quốc Tuấn | Đồng bộ baseline PMP-56 v0.6; phân biệt retry cùng giao dịch với tái sử dụng OTP/token đã tiêu thụ; làm rõ điều kiện và kết quả Từ chối cho người nội bộ/bên ngoài; bổ sung TC-24-29; cập nhật kết luận G0 theo trạng thái Sign Core, AI và Implementation. |

---

**Trạng thái báo cáo:** Bản cập nhật sau feedback review – chờ reviewer kiểm tra lại.

**Lưu ý:** Báo cáo này không xác nhận UR-03 đã được triển khai hoặc kiểm thử thành công. Mọi kết quả kiểm thử vẫn phải được bổ sung bằng bằng chứng thực tế trước khi nghiệm thu kỹ thuật.
