# PMP-18 – SIG-BR-02: Yêu cầu nghiệp vụ về lời mời, xác minh và quyết định ký

## 1. Metadata

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo 19 Sign ERP |
| Mã nhiệm vụ | PMP-18 |
| Mã yêu cầu | SIG-BR-02 |
| Tên nhiệm vụ | Yêu cầu nghiệp vụ về lời mời, xác minh và quyết định ký |
| Owner luồng (MF-02, MF-03) | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Trần Đình Thành, Nguyễn Quốc Tuấn |
| Phiên bản | v0.5 |
| Ngày cập nhật | 31/12/2026 |
| Trạng thái | Revised Draft for Review |
| Baseline chính sách | PMP-56 v0.7 (bản trên main, merge 30/12/2026) |
| Vị trí lưu | `docs/SRS/PMP-18-SIG-BR-02.md` |
| Pull Request / Jira | Cập nhật theo Feedback Review PMP-18 |

> **Phân định trạng thái quy định:** Các quyết định DEC theo PMP-56 v0.7 (bản trên main, merge 30/12/2026) được dùng làm baseline phân tích và thiết kế PoC trên cơ sở thống nhất nội bộ nhóm, chưa thay thế phê duyệt chính thức của chủ nghiệp vụ. Gate G0 toàn dự án chưa Passed. Các đề xuất chờ xác nhận giữ trạng thái Pending. Chưa có nội dung nào được xem là đã kiểm thử runtime.

---

## 2. Phát biểu yêu cầu nghiệp vụ

**SIG-BR-02:** Doanh nghiệp cần phát hành lời mời, xác minh người ký và ghi nhận quyết định ký sao cho không ký sai danh tính, sai quyền hoặc sai thứ tự; mỗi quyết định phải gắn đúng người, đúng lượt và đúng phiên bản tài liệu.

### 2.1. Vấn đề

- Người không được chỉ định có URL hoặc lời mời bị lộ có thể tìm cách xem hoặc ký thay.
- Người ký có thể thao tác khi chưa đến lượt, hoặc thực hiện trên phiên bản tài liệu đã thay đổi.
- Lời mời cũ, token đã dùng hoặc các yêu cầu gửi lặp có thể tạo ra quyết định sai hoặc trùng lặp.
- Nếu không ghi nhận và lưu trữ được chính xác tác nhân, thời điểm, lượt ký và phiên bản tài liệu thì hệ thống không thể đối soát hay bảo toàn chứng cứ.

### 2.2. Giá trị nghiệp vụ

| Giá trị | Dấu hiệu đạt được |
|---|---|
| Giảm rủi ro ký sai danh tính | Chỉ có URL lời mời thì không thể ký nếu không vượt qua bước xác minh danh tính |
| Giữ đúng trách nhiệm và thứ tự | Lượt ký tiếp theo chỉ mở khi lượt ký trước đó hoàn tất hợp lệ (Ký tuần tự 100%) |
| Toàn vẹn nội dung | Quyết định ký/từ chối không thể bị chuyển sang phiên bản tài liệu khác |
| Truy vết minh bạch | Mỗi quyết định đều truy xuất được người thực hiện, lượt ký, phiên bản, thời điểm và kết quả xác minh |
| Rõ ràng giới hạn | Người ký và bên liên quan thấy đúng phương thức (Ký ảnh xác thực OTP) và mức xác minh |

---

## 3. Stakeholder và trách nhiệm

| Stakeholder | Trách nhiệm | Giới hạn quyền hạn (DEC-08) |
|---|---|---|
| Requester | Phát hành, gia hạn, cấp lại lời mời cho hồ sơ do mình khởi tạo | Chỉ thực hiện quyết định ký khi đồng thời được phân công là Signer ở lượt tương ứng |
| Signer | Xác minh danh tính, xem đúng phiên bản tài liệu, chọn Đồng ý hoặc Từ chối ở đúng lượt | Không được thao tác hoặc quyết định thay cho lượt của người khác |
| Manager | Phát hành, gia hạn, cấp lại lời mời trong phạm vi công ty hoặc danh mục được phân công | Không có quyền ký thay Signer khác |
| Administrator | Quản trị cấu hình kỹ thuật hệ thống (thời hạn, gateway OTP) | Không mặc định có quyền xem nội dung tài liệu, không ký thay, không qua mặt quy trình xác minh |
| Chủ nghiệp vụ | Xem xét xác nhận phương thức ký, tham số quy trình và quy tắc phê duyệt | Chưa cấp xác nhận Confirmed tại thời điểm lập tài liệu này |
| Người phụ trách ATTT | Xem xét mức độ an toàn xác minh và phân quyền hệ thống | Chưa cấp xác nhận Confirmed tại thời điểm lập tài liệu này |

*Nguồn tham chiếu:* REQUIREMENTS mục 3; PMP-56 DEC-02, DEC-08.

---

## 4. Phạm vi và ranh giới

### 4.1. Trong phạm vi

- Phát hành lời mời ký (gắn hồ sơ, phiên bản, người ký, thời hạn).
- Xác minh người ký (phân biệt người nội bộ Odoo và người ký bên ngoài theo DEC-02).
- Quản lý luồng ký tuần tự (DEC-03).
- Phân quyền xem và thực hiện quyết định ký/từ chối (DEC-08).
- Bảo đảm người ký xem đúng phiên bản và checksum tài liệu (DEC-05).
- Ghi nhận quyết định Đồng ý (với đầy đủ trường bắt buộc và OTP) hoặc Từ chối (bắt buộc lý do theo DEC-06).
- Cơ chế chống xử lý trùng lặp và phân xử xung đột giao dịch (DEC-09).

### 4.2. Ngoài phạm vi

- Phân rã Functional Requirement chi tiết, thiết kế bảng dữ liệu/API, viết code module hay kiểm thử runtime.
- Chữ ký số có chứng thư, tích hợp nhà cung cấp CA, hoặc tuyên bố giá trị pháp lý đầy đủ (DEC-10).
- Ký song song hoặc tuyến ký kết hợp (DEC-03).
- Tự động bổ sung các chính sách chưa có căn cứ hoặc tự thực hiện các nhiệm vụ phụ thuộc ngoài phạm vi PMP-18.

### 4.3. Ranh giới và Đối chiếu Phụ thuộc với các Nhiệm vụ khác

| Phần việc / Luồng | Mã PR đối chiếu | Quan hệ với SIG-BR-02 | Ghi chú trạng thái phụ thuộc |
|---|---|---|---|
| Chuẩn bị hồ sơ & tuyến ký (SIG-MF-01) | **PMP-17 – SIG-BR-01 v0.3 (PR #40)** | Đầu vào: hồ sơ đủ dữ liệu, phiên bản/checksum, người ký, thứ tự tuần tự, kênh OTP, hạn | Đã đối chiếu; bản nguồn là Draft for Review |
| Phát hành lời mời & xác minh (SIG-MF-02) | **PMP-34 v0.4 (PR #21)** | Phát hành lời mời, token, OTP và xác minh người ký | Đã đối chiếu; bản nguồn là Draft |
| Xem & thực hiện quyết định ký (SIG-MF-03) | **PMP-35 (PR #28 / PR #35)** | Luồng xử lý giao diện xem tài liệu và gửi quyết định Đồng ý / Từ chối | Đã đối chiếu quy tắc giao dịch |
| Toàn vẹn tài liệu & chứng cứ (SIG-MF-04) | **PMP-19 – SIG-BR-03 v0.1 (PR #43)** | Tiếp nhận kết quả xác minh và quyết định hợp lệ; không thực hiện OTP lại | Đã đối chiếu; bản nguồn là Draft for Review |
| Từ chối, hết hạn, thu hồi (SIG-MF-05) | **PMP-20 (SIG-BR-04)**, **PMP-37 v0.6 (PR #29)** | SIG-BR-02 ghi quyết định Từ chối và chặn ký khi hồ sơ đã đóng | **PMP-20 chưa hoàn chỉnh** (Draft, chờ review) |
| Đặc tả SIG-UR-02 | **PMP-23** | PMP-17 nêu PMP-23 cùng PMP-34 cho SIG-UR-02 | **Chưa có tài liệu** để đối chiếu |
| Tính năng AI (SIG-MF-06, 07 / AI-01, AI-02) | PMP-38, PMP-39, PMP-47, PMP-48 | AI chỉ hỗ trợ trích xuất/gợi ý; AI **tuyệt đối không có quyền ký** hoặc quyết định thay | Ranh giới AI được giữ nguyên |

> **Nguyên tắc xử lý phụ thuộc:** PMP-20 và PMP-23 chưa có tài liệu hoàn chỉnh. PMP-18 chỉ ghi nhận phụ thuộc, không tự đặt chính sách hoặc làm thay.

---

## 5. Baseline PoC áp dụng (Theo PMP-56 v0.7 & Feedback Review)

| Chủ đề | Quy tắc baseline áp dụng | Nguồn PMP-56 |
|---|---|---|
| Phương thức ký | Ký ảnh có xác thực OTP qua SMS hoặc Email cho cả người nội bộ và bên ngoài. Không tự chuyển kênh xác thực. Không gọi ký ảnh OTP là chữ ký số. | DEC-01, DEC-10 |
| Xác minh Người nội bộ | Xem: đăng nhập Odoo, có quyền trên hồ sơ, đúng lượt và phiên bản. Ký: đáp ứng điều kiện xem và xác minh OTP. | DEC-01, DEC-02 |
| Xác minh Người bên ngoài | Chỉ được xem sau khi xác minh OTP thành công với lời mời còn hiệu lực. Kết quả xác minh còn hiệu lực được dùng cho một quyết định trên đúng lượt, không nhập lại mã đã dùng; hết hiệu lực hoặc hồ sơ thay đổi thì xác minh lại. | DEC-01, DEC-02 |
| Quy tắc Từ chối | Đúng người, quyền, lượt; bắt buộc lý do; không yêu cầu ảnh chữ ký. Người nội bộ không cần OTP bổ sung. Người bên ngoài phải có lời mời hợp lệ và xác minh OTP cho đúng lượt. Danh mục và độ dài lý do giữ Pending. | DEC-02, DEC-06 |
| Tham số OTP | Hiệu lực 5 phút; tối đa 5 lần sai; gửi lại cách tối thiểu 60 giây. **Không áp dụng tham số này cho việc gửi lại lời mời**. **Chính sách khóa/reset & giới hạn resend lời mời giữ Pending**. | DEC-02, DEC-04, DEC-05 |
| Thứ tự ký | Tuyến ký tuần tự 100%. Lượt sau chỉ mở khi lượt trước hoàn thành hợp lệ. | DEC-03 |
| Thời hạn độc lập | Lời mời mặc định 7 ngày; Hồ sơ mặc định 30 ngày từ khi phát hành; OTP 5 phút. Ba loại hạn độc lập hoàn toàn. Đây là giá trị mặc định, có thể cấu hình. Chỉ chủ hồ sơ hoặc quản lý có quyền được gia hạn khi hồ sơ ở Waiting/Signing và chưa đến hạn; gia hạn hồ sơ không tự gia hạn lời mời; ghi audit. | DEC-04 |
| Cấp lại & Đổi nội dung | Cấp lại lời mời vô hiệu token cũ. Đổi nội dung tài liệu đã phát hành: thu hồi hồ sơ còn hiệu lực, tạo phiên bản tài liệu mới và hồ sơ thay thế liên kết bản gốc, thiết lập lại tuyến và phát hành lời mời mới; giữ lịch sử cũ. | DEC-05 |
| Xử lý đồng thời | Giao dịch hợp lệ commit đầu tiên quyết định trạng thái (First-Valid-Commit). Yêu cầu đến sau phải kiểm tra lại trạng thái. | DEC-09 |

### 5.1. Phân biệt độc lập các loại thời hạn (DEC-04)
1. **OTP hết hạn (5 phút):** Chỉ làm mã OTP đó mất hiệu lực, không làm lời mời hay hồ sơ bị hết hạn. Người ký có thể yêu cầu gửi lại OTP mới (sau tối thiểu 60 giây).
2. **Lời mời hết hạn (7 ngày):** Chặn liên kết/token cũ. Nếu hồ sơ vẫn còn thời hạn (chưa quá 30 ngày), người có quyền (Requester/Manager) có thể cấp lại lời mời mới (vô hiệu token cũ).
3. **Hồ sơ hết hạn (30 ngày từ phát hành):** Toàn bộ hồ sơ chuyển sang trạng thái `Expired`. Không thể tiếp tục ký hay cấp lại lời mời để hồi sinh hồ sơ hết hạn.

### 5.2. Ranh giới xác thực và pháp lý (DEC-01, DEC-10)
- Xác thực OTP chỉ chứng minh người thao tác kiểm soát được kênh liên lạc (SMS/Email) tại thời điểm xác minh; không thay thế KYC hay chứng minh danh tính pháp lý.
- Phương thức ký ảnh kèm xác thực OTP **không phải là chữ ký số** (không có chứng thư số PKI). Văn bản giao diện và chứng cứ phải ghi rõ "Ký ảnh xác thực OTP", không được tuyên bố là chữ ký số.

---

## 6. Luồng nghiệp vụ mức cao

```mermaid
flowchart TD
    A[Hồ sơ đã phát hành - PMP-17 / PR #40] --> B{Đúng quyền & đủ dữ liệu?}
    B -- Không --> X1[Không phát hành lời mời]
    B -- Có --> C[Phát hành lời mời ký tuần tự - PMP-34 / PR #21]
    C --> D{Lời mời & Hồ sơ còn hiệu lực?}
    D -- Quá hạn hồ sơ mặc định 30d --> X2[Chuyển Expired - PMP-37 / PR #29]
    D -- Quá hạn lời mời mặc định 7d --> X3[Chặn Token; Cấp lại nếu hồ sơ còn hạn]
    D -- Còn hiệu lực --> E{Đủ điều kiện xem - DEC-02<br/>Nội bộ: đăng nhập Odoo<br/>Bên ngoài: OTP}
    E -- Không đạt --> X4[Chặn thao tác; OTP mất hiệu lực]
    E -- Đạt --> F{Đúng lượt tuần tự & Đúng checksum?}
    F -- Không --> X5[Chặn thao tác ký]
    F -- Đúng lượt & phiên bản --> G[Hiển thị tài liệu, loại ký & mức xác minh]
    G --> H{Quyết định của Signer}
    H -- Đồng ý --> I{Đủ trường bắt buộc & OTP ký hợp lệ?}
    I -- Thiếu/Sai --> X6[Từ chối ghi nhận; Yêu cầu nhập lại]
    I -- Đạt --> J[Ghi nhận Signed; Gửi sự kiện tới PMP-19 / PR #43]
    H -- Từ chối --> K{Đủ quyền, đúng lượt & có nhập lý do?<br/>Bên ngoài: cần OTP còn hiệu lực}
    K -- Không có lý do --> X7[Chặn từ chối; Bắt buộc nhập lý do - DEC-06]
    K -- Đạt lý do --> L[Ghi nhận Rejected; Chuyển PMP-37 / PR #29 đóng hồ sơ]
```

---

## 7. Business Rules (Quy tắc Nghiệp vụ Chi tiết)

*Các mã quy tắc sử dụng theo Register chuẩn của PMP-56 (`SIG-BRR-xx`).*

| Mã | Quy tắc nghiệp vụ | Nguồn PMP-56 | Tiêu chí kiểm tra cấp nghiệp vụ |
|---|---|---|---|
| **SIG-BRR-07** | Chỉ phát hành lời mời khi hồ sơ đủ dữ liệu bắt buộc, phát hành đúng quyền (Requester/Manager) và đã cấu hình kênh xác minh. | REQ MF-02; DEC-02, 08 | Thiếu dữ liệu bắt buộc hoặc không đúng quyền thì hệ thống không phát hành lời mời, hồ sơ giữ nguyên trạng thái Nháp. |
| **SIG-BRR-08** | Lời mời ký phải có thời hạn hiệu lực (mặc định 7 ngày), không được vượt quá thời hạn chung của hồ sơ (30 ngày). | REQ MF-02, CORE-02; DEC-04 | Lời mời quá 7 ngày bị chặn truy cập. **Các tham số 5 phút / 60s của OTP không áp dụng cho thời hạn lời mời**. |
| **SIG-BRR-09** | Người bên ngoài có URL lời mời không thể thực hiện thao tác nếu chưa vượt qua bước xác minh danh tính theo DEC-02. | REQ AC-02; DEC-01, DEC-02 | Người dùng mở URL nhưng không xác minh được OTP thì không được xem tài liệu hay thực hiện quyết định. Người nội bộ xem bằng phiên đăng nhập Odoo, xác minh OTP khi ký. |
| **SIG-BRR-10** | Xác minh OTP có thời hạn 5 phút, tối đa 5 lần nhập sai và gửi lại cách tối thiểu 60 giây. | REQ MF-02; DEC-02, DEC-04 | Nhập sai lần thứ 5 thì mã OTP bị hủy. **Chính sách khóa/reset tài khoản/phiên sau khi sai 5 lần giữ Pending**. |
| **SIG-BRR-11** | Token hết hạn, đã sử dụng hoặc bị vô hiệu không thể dùng để ký lại. Mọi secret (OTP, Token) tuyệt đối không ghi vào log. | REQ CORE-02; DEC-04, DEC-05 | Sử dụng lại token cũ bị máy chủ từ chối. Log hệ thống không chứa mã OTP hay secret token. |
| **SIG-BRR-12** | Cấp lại lời mời phải do người có quyền thực hiện, giữ nguyên lượt ký và vô hiệu hóa ngay token cũ. | REQ MF-02, CORE-02; DEC-05 | Cấp lại lời mời tạo token mới, token cũ bị chặn lập tức. **Giới hạn số lần resend lời mời & xác nhận thông tin liên hệ giữ Pending**. |
| **SIG-BRR-13** | Chỉ người ký được phân công, đúng lượt tuần tự và đủ mức xác minh mới được thực hiện quyết định Đồng ý hoặc Từ chối. Từ chối bắt buộc có lý do, không yêu cầu ảnh chữ ký. | REQ mục 5, MF-03; DEC-02, DEC-03, DEC-06 | Người chưa đến lượt (lượt trước chưa Signed) hoặc chưa xác minh không thể bấm Đồng ý hay Từ chối. |
| **SIG-BRR-14** | Quyết định ký/từ chối phải gắn cố định với danh tính người ký, vị trí lượt ký và phiên bản/checksum tài liệu tại thời điểm phát hành. | REQ MF-03, CORE-03; DEC-01, DEC-02, DEC-05 | Thay đổi checksum tài liệu khiến mọi thao tác ký trên phiên bản cũ bị máy chủ từ chối. |
| **SIG-BRR-15** | Không cho ký khi thiếu trường bắt buộc hoặc checksum tài liệu thay đổi. | REQ MF-03, CORE-03; DEC-01, DEC-05 | Thiếu trường hoặc checksum sai thì máy chủ chặn ký. |
| **SIG-BRR-16** | Gửi lặp lại cùng một quyết định không tạo ra lượt ký trùng hay hiệu ứng phụ. | REQ AC-03, CORE-03; DEC-09 | Gửi 2 lần cùng một request ký chỉ ghi nhận 1 kết quả Signed duy nhất (Idempotency). |
| **SIG-BRR-17** | Khi chưa xác định được kết quả giao dịch (mất kết nối), hệ thống phải giữ trạng thái chờ đối soát, không báo thành công giả. | REQ MF-03, mục 7; DEC-09, DEC-11 | Mô phỏng mất mạng khi commit: hồ sơ không chuyển Signed, không mở lượt kế tiếp khi chưa đối soát xong. |
| **SIG-BRR-18** | Giao diện hiển thị rõ phương thức "Ký ảnh xác thực OTP" và kênh xác minh, tuyệt đối không mạo danh chữ ký số. | REQ mục 5, 9; DEC-01, DEC-10 | Màn hình ký và bản xuất chứng cứ ghi rõ "Ký ảnh xác thực OTP", không chứa từ ngữ "Chữ ký số PKI". |
| **SIG-BRR-30** | Mọi quyền truy cập và thao tác phải được kiểm tra phía máy chủ (Server-side ACL / Record rules), không phụ thuộc ẩn nút giao diện. | REQ mục 3, 8; DEC-08 | Gọi API/RPC trực tiếp khi không đủ quyền sẽ bị máy chủ từ chối ngay lập tức. |
| **SIG-BRR-33** | Không đưa secret, token, OTP vào giao diện hay bản xuất dữ liệu; môi trường vận hành bắt buộc dùng HTTPS/TLS. | REQ mục 8; DEC-08, DEC-10 | Rà soát bản xuất dữ liệu và HTTP response không chứa secret. |
| **SIG-BRR-34** | Không tuyên bố xem duyệt hay ảnh chữ ký OTP là chữ ký số có chứng thư pháp lý khi chưa có căn cứ. | REQ mục 9, 11; DEC-01, DEC-10 | Tài liệu và giao diện tuân thủ đúng ranh giới pháp lý của PoC. |

---

## 8. Ngoại lệ và Xử lý Mong đợi (Exception Flows)

| Mã | Tình huống ngoại lệ | Quy tắc liên quan | Xử lý nghiệp vụ mong đợi | Tiêu chí kiểm tra |
|---|---|---|---|---|
| **EX-01** | URL lời mời bị lộ cho người không liên quan | BRR-09, BRR-12, BRR-30 | Chặn truy cập nếu không vượt qua xác minh OTP. Requester có thể cấp lại lời mời để vô hiệu token cũ. | Người có URL nhưng không kiểm soát kênh SMS/Email OTP không thể xem hay ký tài liệu. |
| **EX-02** | Lời mời hết hạn 7 ngày nhưng hồ sơ còn hạn | BRR-08, BRR-11 | Chặn token cũ. Nếu hồ sơ chưa quá 30 ngày, Requester/Manager có thể cấp lại lời mời mới. | Lời mời cũ quá 7 ngày không thể dùng; hồ sơ không tự động chuyển Expired. |
| **EX-03** | Hồ sơ hết hạn 30 ngày từ khi phát hành | BRR-11, BRR-13 | Máy chủ chuyển hồ sơ sang `Expired`, chặn mọi lượt ký còn lại, bảo toàn lịch sử đã ký. | Không thể ký hay cấp lại lời mời để hồi sinh hồ sơ đã Expired. |
| **EX-04** | Nhập sai OTP quá 5 lần hoặc OTP quá 5 phút | BRR-10 | Mã OTP bị hủy. Yêu cầu xin gửi lại mã OTP mới (sau tối thiểu 60s). | Mã OTP cũ/quá hạn bị từ chối. **Chính sách khóa phiên sau 5 lần sai giữ Pending**. |
| **EX-05** | Thao tác không đúng lượt ký tuần tự | BRR-13 | Máy chủ từ chối ghi nhận quyết định. | Signer ở lượt 2 bấm ký bị chặn khi Signer ở lượt 1 chưa hoàn tất. |
| **EX-06** | Checksum tài liệu thay đổi so với bản phát hành | BRR-14, BRR-15 | Chặn toàn bộ thao tác ký trên bản cũ. Nếu cần thay nội dung: thu hồi hồ sơ còn hiệu lực, tạo phiên bản mới và hồ sơ thay thế. | Quyết định trên phiên bản cũ bị máy chủ từ chối lập tức. |
| **EX-07** | Yêu cầu ký bị gửi trùng lặp (Duplicate Request) | BRR-16 (DEC-09) | Trả về kết quả đã ghi nhận trước đó, không tạo thêm lượt ký hay mở trùng lượt kế tiếp. | Chỉ có đúng 1 bản ghi Signed được lưu trữ. |
| **EX-08** | Kết quả giao dịch chưa rõ do sự cố mạng | BRR-17 | Giữ nguyên trạng thái chờ đối soát, không báo ký thành công khi chưa commit DB. | Không mở lượt ký tiếp theo khi giao dịch trước chưa xác nhận. |
| **EX-09** | Xung đột đồng thời giữa Ký và Thu hồi / Hết hạn | BRR-16, BRR-30 (DEC-09) | Giao dịch commit thành công đầu tiên chi phối (First-Valid-Commit). Yêu cầu đến sau bị chặn và rollback. | Không phát sinh trạng thái mâu thuẫn dữ liệu. |
| **EX-10** | Từ chối ký mà không nhập lý do | BRR-15 (DEC-06) | Giao diện và máy chủ bắt buộc nhập lý do từ chối. Chặn xác nhận nếu lý do để trống. | Lý do để trống thì không chuyển trạng thái hồ sơ sang Rejected. |

---

## 9. Ma trận truy vết (Requirements Traceability Matrix – RTM)

*Ghi chú: `CORE` là viết gọn của `SIG-RQ-CORE`. Mọi dòng đều bắt đầu từ `SIG-BR-02`.*

| Business Rule | BRR | DEC | UR / PR Tham chiếu | FR | MF | CORE | AC | Ngoại lệ |
|---|---|---|---|---|---|---|---|---|
| **SIG-BR-02** | BRR-07 | DEC-02, 08 | SIG-UR-02 (PMP-34 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-01 |
| **SIG-BR-02** | BRR-08 | DEC-04 | SIG-UR-02 (PMP-34 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-02 |
| **SIG-BR-02** | BRR-09 | DEC-01, 02 | SIG-UR-02 (PMP-34 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-01 |
| **SIG-BR-02** | BRR-10 | DEC-02, 04 | SIG-UR-02 (PMP-34 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-04 |
| **SIG-BR-02** | BRR-11 | DEC-04, 05 | SIG-UR-02, 03 (PMP-35 / PR #28) | SIG-FR-02, 03 | SIG-MF-02, 03 | CORE-02, 03 | SIG-AC-02, 03 | EX-02, EX-03 |
| **SIG-BR-02** | BRR-12 | DEC-05 | SIG-UR-02 (PMP-34 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-01, EX-02 |
| **SIG-BR-02** | BRR-13 | DEC-02, 03, 06 | SIG-UR-03 (PMP-35 / PR #28) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-03, EX-05, EX-10 |
| **SIG-BR-02** | BRR-14 | DEC-01, 02, 05 | SIG-UR-03 (PMP-35 / PR #28) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-06 |
| **SIG-BR-02** | BRR-15 | DEC-01, 05 | SIG-UR-03, 05 (PMP-37 / PR #29) | SIG-FR-03, 05 | SIG-MF-03, 05 | CORE-03, 05 | SIG-AC-03, 05 | EX-06 |
| **SIG-BR-02** | BRR-16 | DEC-09 | SIG-UR-03 (PMP-35 / PR #28) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-07, EX-09 |
| **SIG-BR-02** | BRR-17 | DEC-09, 11 | SIG-UR-03 (PMP-35 / PR #28) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-08 |
| **SIG-BR-02** | BRR-18 | DEC-01, 10 | SIG-UR-03 (PMP-35 / PR #28) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | — |
| **SIG-BR-02** | BRR-30 | DEC-08 | SIG-UR-02, 03 (PMP-34, PMP-35) | SIG-FR-02, 03 | SIG-MF-02, 03 | CORE-02, 03 | SIG-AC-02, 03 | EX-01, EX-09 |
| **SIG-BR-02** | BRR-33 | DEC-08, 10 | SIG-UR-02, 03 (PMP-34, PMP-35) | SIG-FR-02, 03 | SIG-MF-02, 03 | CORE-02, 03 | SIG-AC-02, 03 | — |
| **SIG-BR-02** | BRR-34 | DEC-01, 10 | SIG-UR-02, 03 (PMP-34, PMP-35) | SIG-FR-02, 03 | SIG-MF-02, 03 | CORE-02, 03 | SIG-AC-02, 03 | — |

---

## 10. Tiêu chí chấp nhận tài liệu (Document Acceptance Criteria)

- [ ] Có đầy đủ các tình huống ngoại lệ: URL bị lộ, token hết hạn, xác minh thất bại, sai lượt, sai phiên bản, yêu cầu trùng, từ chối thiếu lý do.
- [ ] Mỗi quy tắc nghiệp vụ đều có nguồn PMP-56 và tiêu chí kiểm tra cấp nghiệp vụ đi kèm.
- [ ] Nhất quán với PMP-56 v0.7, PMP-17, PMP-19, PMP-34, PMP-35, PMP-37; đối chiếu lại khi PMP-20, PMP-23 hoàn chỉnh.
- [ ] RTM đầy đủ 7 tầng; phân định rõ ranh giới, không làm thay hay trùng phạm vi với task khác.
- [ ] Phân định rõ **Adopted for PoC** và **Confirmed**; ghi đúng các mục **Pending**.
- [ ] Reviewer khác người thực hiện xác nhận; Leader tích hợp PR.

---

## 11. Danh mục Pending, Deferred và Đối chiếu Phụ thuộc

| STT | Nội dung chính sách / Phụ thuộc | Trạng thái | Hướng xử lý & Phân định ranh giới |
|---|---|---|---|
| 1 | **Baseline PMP-56 v0.7:** đã merge vào main ngày 30/12/2026. | **Thống nhất nội bộ nhóm** | Chưa phê duyệt chính thức; G0 chưa Passed. |
| 2 | **Phiên xem tối đa 30 phút** tách khỏi hiệu lực xác minh quyết định ký. | **Pending (đề xuất DEC-02)** | Chờ xác nhận, chưa áp dụng. |
| 3 | **Lý do từ chối:** độ dài và danh mục. | **Pending (DEC-06)** | Lý do vẫn bắt buộc; OTP khi từ chối áp dụng theo DEC-06. |
| 4 | **Tham số OTP vs Lời mời:** 5 phút, 5 lần sai, 60s resend áp dụng cho OTP. Chính sách khóa/reset phiên khi sai 5 lần; Giới hạn số lần gửi lại lời mời; Quy trình xác nhận thông tin liên hệ. | **Pending (DEC-02, DEC-05)** | **Adopted for PoC:** Không áp dụng các tham số 5m/60s của OTP cho resend lời mời. Các chính sách khóa/reset và giới hạn resend lời mời tiếp tục giữ Pending. |
| 5 | **Phụ thuộc PMP-20:** quy tắc đóng hồ sơ (Reject/Expire/Revoke). | **Chưa hoàn chỉnh** | Draft, chờ review; còn điểm chưa chốt với PMP-37. Rà lại PMP-18 sau khi được duyệt. |
| 6 | **Phụ thuộc PMP-23:** liên quan SIG-UR-02 theo PMP-17. | **Chưa có tài liệu** | Đối chiếu khi có; không tự quy định thay. |
| 7 | **Ký song song, Chữ ký số pháp lý, Lưu trữ pháp lý dài hạn:** Các tính năng nâng cao ngoài phạm vi. | **Deferred / Ngoài phạm vi PoC** | Không triển khai trong phạm vi PoC của đồ án CNPM 2026. |

---

## 12. Nguồn tham chiếu

| Nguồn tài liệu | Phiên bản / PR đối chiếu | Phần nội dung sử dụng cho PMP-18 |
|---|---|---|
| `Odoo/Sign/REQUIREMENTS.md` | Bản gốc | Mục 3–6, 8, 9, 12: Yêu cầu chung về lời mời, xác minh, phân quyền và chứng cứ |
| **PMP-56** | **v0.7 (30/12/2026)** | Baseline chính sách: DEC-01 đến DEC-11; Business Rules Register SIG-BRR-07 đến 18, 30, 33, 34 |
| **PMP-34** | **v0.4 (PR #21)** | SIG-UR-02: phát hành lời mời, xác minh và ngoại lệ MF-02 |
| **PMP-35** | **Bản cập nhật (PR #28 / PR #35)** | SIG-UR-03: Luồng xem tài liệu, thực hiện quyết định ký/từ chối và xử lý giao dịch MF-03 |
| **PMP-17** | **v0.3 (PR #40)** | SIG-BR-01: đầu vào SIG-MF-01 |
| **PMP-19** | **v0.1 (PR #43)** | SIG-BR-03: toàn vẹn tài liệu, chứng cứ, SIG-MF-04 |
| **PMP-37** | **v0.6 (PR #29)** | Đối chiếu kết nối luồng SIG-MF-05 (Xử lý Từ chối, Hết hạn, Thu hồi) |
| **PMP-20** | Draft, chờ review | Phụ thuộc chưa hoàn chỉnh về đóng hồ sơ |
| **PMP-23** | Chưa có tài liệu | Phụ thuộc chưa hoàn chỉnh (SIG-UR-02) |

---

## 13. Change Log (Lịch sử Cập nhật)

| Phiên bản | Ngày | Người cập nhật | Nội dung thay đổi | Trạng thái |
|---|---|---|---|---|
| v0.1 | 27/12/2026 | Nguyễn Huỳnh Thiên Phúc | Khởi tạo tài liệu SIG-BR-02: Phạm vi, Stakeholders, Luồng nghiệp vụ, Business Rules, Ngoại lệ, RTM và danh mục Pending ban đầu. | Draft – Chờ review |
| v0.2 | 29/12/2026 | Nguyễn Huỳnh Thiên Phúc | Cập nhật toàn diện theo Feedback Review của Tuấn & Baseline PMP-56 v0.6: Thống nhất PMP-56 v0.6; làm rõ OTP người ngoài; quy tắc từ chối (bắt buộc lý do DEC-06, không cần trường ký ảnh); phân biệt tham số OTP với resend lời mời; bổ sung đối chiếu PMP-17, PMP-19, PMP-34, PMP-37; đồng bộ RTM và Pending list. | Revised Draft for Review |
| **v0.3** | **29/12/2026** | **Nguyễn Huỳnh Thiên Phúc** | **Cập nhật trạng thái đối chiếu phụ thuộc:** Cập nhật PMP-20 thành 'Đã hoàn thành đặc tả' (`PMP-20-SIG-BR-04.md`), chốt PMP-23 là phụ thuộc duy nhất còn thiếu/chưa hoàn thành. | **Revised Draft for Review** |
| v0.4 | 29/12/2026 | Nguyễn Huỳnh Thiên Phúc | Đối chiếu PMP-17 v0.3, PMP-19 v0.1, PMP-34 v0.4; đính chính PMP-20 là chưa hoàn chỉnh và vai trò của PMP-23; bỏ tick checklist nghiệm thu | Revised Draft for Review |
| v0.5 | 31/12/2026 | Nguyễn Huỳnh Thiên Phúc | Theo feedback PR #46 ngày 30/12: đồng bộ OTP (DEC-02, DEC-06); thời hạn 7/30 ngày là mặc định; đổi nội dung phải tạo phiên bản mới và hồ sơ thay thế; đồng bộ sơ đồ, mã BRR, tham chiếu. | Revised Draft for Review |# PMP-18 – SIG-BR-02: Yêu cầu nghiệp vụ về lời mời, xác minh và quyết định ký

## 1. Metadata

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo 19 Sign ERP |
| Mã nhiệm vụ | PMP-18 |
| Mã yêu cầu | SIG-BR-02 |
| Tên nhiệm vụ | Yêu cầu nghiệp vụ về lời mời, xác minh và quyết định ký |
| Owner luồng (MF-02, MF-03) | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Trần Đình Thành, Nguyễn Quốc Tuấn |
| Phiên bản | v0.5 |
| Ngày cập nhật | 31/12/2026 |
| Trạng thái | Revised Draft for Review |
| Baseline chính sách | PMP-56 v0.7 (bản trên main, merge 30/12/2026) |
| Vị trí lưu | `docs/SRS/PMP-18-SIG-BR-02.md` |
| Pull Request / Jira | Cập nhật theo Feedback Review PMP-18 |

> **Phân định trạng thái quy định:** Các quyết định DEC theo PMP-56 v0.7 (bản trên main, merge 30/12/2026) được dùng làm baseline phân tích và thiết kế PoC trên cơ sở thống nhất nội bộ nhóm, chưa thay thế phê duyệt chính thức của chủ nghiệp vụ. Gate G0 toàn dự án chưa Passed. Các đề xuất chờ xác nhận giữ trạng thái Pending. Chưa có nội dung nào được xem là đã kiểm thử runtime.

---

## 2. Phát biểu yêu cầu nghiệp vụ

**SIG-BR-02:** Doanh nghiệp cần phát hành lời mời, xác minh người ký và ghi nhận quyết định ký sao cho không ký sai danh tính, sai quyền hoặc sai thứ tự; mỗi quyết định phải gắn đúng người, đúng lượt và đúng phiên bản tài liệu.

### 2.1. Vấn đề

- Người không được chỉ định có URL hoặc lời mời bị lộ có thể tìm cách xem hoặc ký thay.
- Người ký có thể thao tác khi chưa đến lượt, hoặc thực hiện trên phiên bản tài liệu đã thay đổi.
- Lời mời cũ, token đã dùng hoặc các yêu cầu gửi lặp có thể tạo ra quyết định sai hoặc trùng lặp.
- Nếu không ghi nhận và lưu trữ được chính xác tác nhân, thời điểm, lượt ký và phiên bản tài liệu thì hệ thống không thể đối soát hay bảo toàn chứng cứ.

### 2.2. Giá trị nghiệp vụ

| Giá trị | Dấu hiệu đạt được |
|---|---|
| Giảm rủi ro ký sai danh tính | Chỉ có URL lời mời thì không thể ký nếu không vượt qua bước xác minh danh tính |
| Giữ đúng trách nhiệm và thứ tự | Lượt ký tiếp theo chỉ mở khi lượt ký trước đó hoàn tất hợp lệ (Ký tuần tự 100%) |
| Toàn vẹn nội dung | Quyết định ký/từ chối không thể bị chuyển sang phiên bản tài liệu khác |
| Truy vết minh bạch | Mỗi quyết định đều truy xuất được người thực hiện, lượt ký, phiên bản, thời điểm và kết quả xác minh |
| Rõ ràng giới hạn | Người ký và bên liên quan thấy đúng phương thức (Ký ảnh xác thực OTP) và mức xác minh |

---

## 3. Stakeholder và trách nhiệm

| Stakeholder | Trách nhiệm | Giới hạn quyền hạn (DEC-08) |
|---|---|---|
| Requester | Phát hành, gia hạn, cấp lại lời mời cho hồ sơ do mình khởi tạo | Chỉ thực hiện quyết định ký khi đồng thời được phân công là Signer ở lượt tương ứng |
| Signer | Xác minh danh tính, xem đúng phiên bản tài liệu, chọn Đồng ý hoặc Từ chối ở đúng lượt | Không được thao tác hoặc quyết định thay cho lượt của người khác |
| Manager | Phát hành, gia hạn, cấp lại lời mời trong phạm vi công ty hoặc danh mục được phân công | Không có quyền ký thay Signer khác |
| Administrator | Quản trị cấu hình kỹ thuật hệ thống (thời hạn, gateway OTP) | Không mặc định có quyền xem nội dung tài liệu, không ký thay, không qua mặt quy trình xác minh |
| Chủ nghiệp vụ | Xem xét xác nhận phương thức ký, tham số quy trình và quy tắc phê duyệt | Chưa cấp xác nhận Confirmed tại thời điểm lập tài liệu này |
| Người phụ trách ATTT | Xem xét mức độ an toàn xác minh và phân quyền hệ thống | Chưa cấp xác nhận Confirmed tại thời điểm lập tài liệu này |

*Nguồn tham chiếu:* REQUIREMENTS mục 3; PMP-56 DEC-02, DEC-08.

---

## 4. Phạm vi và ranh giới

### 4.1. Trong phạm vi

- Phát hành lời mời ký (gắn hồ sơ, phiên bản, người ký, thời hạn).
- Xác minh người ký (phân biệt người nội bộ Odoo và người ký bên ngoài theo DEC-02).
- Quản lý luồng ký tuần tự (DEC-03).
- Phân quyền xem và thực hiện quyết định ký/từ chối (DEC-08).
- Bảo đảm người ký xem đúng phiên bản và checksum tài liệu (DEC-05).
- Ghi nhận quyết định Đồng ý (với đầy đủ trường bắt buộc và OTP) hoặc Từ chối (bắt buộc lý do theo DEC-06).
- Cơ chế chống xử lý trùng lặp và phân xử xung đột giao dịch (DEC-09).

### 4.2. Ngoài phạm vi

- Phân rã Functional Requirement chi tiết, thiết kế bảng dữ liệu/API, viết code module hay kiểm thử runtime.
- Chữ ký số có chứng thư, tích hợp nhà cung cấp CA, hoặc tuyên bố giá trị pháp lý đầy đủ (DEC-10).
- Ký song song hoặc tuyến ký kết hợp (DEC-03).
- Tự động bổ sung các chính sách chưa có căn cứ hoặc tự thực hiện các nhiệm vụ phụ thuộc ngoài phạm vi PMP-18.

### 4.3. Ranh giới và Đối chiếu Phụ thuộc với các Nhiệm vụ khác

| Phần việc / Luồng | Mã PR đối chiếu | Quan hệ với SIG-BR-02 | Ghi chú trạng thái phụ thuộc |
|---|---|---|---|
| Chuẩn bị hồ sơ & tuyến ký (SIG-MF-01) | **PMP-17 – SIG-BR-01 v0.3 (PR #40)** | Đầu vào: hồ sơ đủ dữ liệu, phiên bản/checksum, người ký, thứ tự tuần tự, kênh OTP, hạn | Đã đối chiếu; bản nguồn là Draft for Review |
| Phát hành lời mời & xác minh (SIG-MF-02) | **PMP-34 v0.4 (PR #21)** | Phát hành lời mời, token, OTP và xác minh người ký | Đã đối chiếu; bản nguồn là Draft |
| Xem & thực hiện quyết định ký (SIG-MF-03) | **PMP-35 (PR #28 / PR #35)** | Luồng xử lý giao diện xem tài liệu và gửi quyết định Đồng ý / Từ chối | Đã đối chiếu quy tắc giao dịch |
| Toàn vẹn tài liệu & chứng cứ (SIG-MF-04) | **PMP-19 – SIG-BR-03 v0.1 (PR #43)** | Tiếp nhận kết quả xác minh và quyết định hợp lệ; không thực hiện OTP lại | Đã đối chiếu; bản nguồn là Draft for Review |
| Từ chối, hết hạn, thu hồi (SIG-MF-05) | **PMP-20 (SIG-BR-04)**, **PMP-37 v0.6 (PR #29)** | SIG-BR-02 ghi quyết định Từ chối và chặn ký khi hồ sơ đã đóng | **PMP-20 chưa hoàn chỉnh** (Draft, chờ review) |
| Đặc tả SIG-UR-02 | **PMP-23** | PMP-17 nêu PMP-23 cùng PMP-34 cho SIG-UR-02 | **Chưa có tài liệu** để đối chiếu |
| Tính năng AI (SIG-MF-06, 07 / AI-01, AI-02) | PMP-38, PMP-39, PMP-47, PMP-48 | AI chỉ hỗ trợ trích xuất/gợi ý; AI **tuyệt đối không có quyền ký** hoặc quyết định thay | Ranh giới AI được giữ nguyên |

> **Nguyên tắc xử lý phụ thuộc:** PMP-20 và PMP-23 chưa có tài liệu hoàn chỉnh. PMP-18 chỉ ghi nhận phụ thuộc, không tự đặt chính sách hoặc làm thay.

---

## 5. Baseline PoC áp dụng (Theo PMP-56 v0.7 & Feedback Review)

| Chủ đề | Quy tắc baseline áp dụng | Nguồn PMP-56 |
|---|---|---|
| Phương thức ký | Ký ảnh có xác thực OTP qua SMS hoặc Email cho cả người nội bộ và bên ngoài. Không tự chuyển kênh xác thực. Không gọi ký ảnh OTP là chữ ký số. | DEC-01, DEC-10 |
| Xác minh Người nội bộ | Xem: đăng nhập Odoo, có quyền trên hồ sơ, đúng lượt và phiên bản. Ký: đáp ứng điều kiện xem và xác minh OTP. | DEC-01, DEC-02 |
| Xác minh Người bên ngoài | Chỉ được xem sau khi xác minh OTP thành công với lời mời còn hiệu lực. Kết quả xác minh còn hiệu lực được dùng cho một quyết định trên đúng lượt, không nhập lại mã đã dùng; hết hiệu lực hoặc hồ sơ thay đổi thì xác minh lại. | DEC-01, DEC-02 |
| Quy tắc Từ chối | Đúng người, quyền, lượt; bắt buộc lý do; không yêu cầu ảnh chữ ký. Người nội bộ không cần OTP bổ sung. Người bên ngoài phải có lời mời hợp lệ và xác minh OTP cho đúng lượt. Danh mục và độ dài lý do giữ Pending. | DEC-02, DEC-06 |
| Tham số OTP | Hiệu lực 5 phút; tối đa 5 lần sai; gửi lại cách tối thiểu 60 giây. **Không áp dụng tham số này cho việc gửi lại lời mời**. **Chính sách khóa/reset & giới hạn resend lời mời giữ Pending**. | DEC-02, DEC-04, DEC-05 |
| Thứ tự ký | Tuyến ký tuần tự 100%. Lượt sau chỉ mở khi lượt trước hoàn thành hợp lệ. | DEC-03 |
| Thời hạn độc lập | Lời mời mặc định 7 ngày; Hồ sơ mặc định 30 ngày từ khi phát hành; OTP 5 phút. Ba loại hạn độc lập hoàn toàn. Đây là giá trị mặc định, có thể cấu hình. Chỉ chủ hồ sơ hoặc quản lý có quyền được gia hạn khi hồ sơ ở Waiting/Signing và chưa đến hạn; gia hạn hồ sơ không tự gia hạn lời mời; ghi audit. | DEC-04 |
| Cấp lại & Đổi nội dung | Cấp lại lời mời vô hiệu token cũ. Đổi nội dung tài liệu đã phát hành: thu hồi hồ sơ còn hiệu lực, tạo phiên bản tài liệu mới và hồ sơ thay thế liên kết bản gốc, thiết lập lại tuyến và phát hành lời mời mới; giữ lịch sử cũ. | DEC-05 |
| Xử lý đồng thời | Giao dịch hợp lệ commit đầu tiên quyết định trạng thái (First-Valid-Commit). Yêu cầu đến sau phải kiểm tra lại trạng thái. | DEC-09 |

### 5.1. Phân biệt độc lập các loại thời hạn (DEC-04)
1. **OTP hết hạn (5 phút):** Chỉ làm mã OTP đó mất hiệu lực, không làm lời mời hay hồ sơ bị hết hạn. Người ký có thể yêu cầu gửi lại OTP mới (sau tối thiểu 60 giây).
2. **Lời mời hết hạn (7 ngày):** Chặn liên kết/token cũ. Nếu hồ sơ vẫn còn thời hạn (chưa quá 30 ngày), người có quyền (Requester/Manager) có thể cấp lại lời mời mới (vô hiệu token cũ).
3. **Hồ sơ hết hạn (30 ngày từ phát hành):** Toàn bộ hồ sơ chuyển sang trạng thái `Expired`. Không thể tiếp tục ký hay cấp lại lời mời để hồi sinh hồ sơ hết hạn.

### 5.2. Ranh giới xác thực và pháp lý (DEC-01, DEC-10)
- Xác thực OTP chỉ chứng minh người thao tác kiểm soát được kênh liên lạc (SMS/Email) tại thời điểm xác minh; không thay thế KYC hay chứng minh danh tính pháp lý.
- Phương thức ký ảnh kèm xác thực OTP **không phải là chữ ký số** (không có chứng thư số PKI). Văn bản giao diện và chứng cứ phải ghi rõ "Ký ảnh xác thực OTP", không được tuyên bố là chữ ký số.

---

## 6. Luồng nghiệp vụ mức cao

```mermaid
flowchart TD
    A[Hồ sơ đã phát hành - PMP-17 / PR #40] --> B{Đúng quyền & đủ dữ liệu?}
    B -- Không --> X1[Không phát hành lời mời]
    B -- Có --> C[Phát hành lời mời ký tuần tự - PMP-34 / PR #21]
    C --> D{Lời mời & Hồ sơ còn hiệu lực?}
    D -- Quá hạn hồ sơ mặc định 30d --> X2[Chuyển Expired - PMP-37 / PR #29]
    D -- Quá hạn lời mời mặc định 7d --> X3[Chặn Token; Cấp lại nếu hồ sơ còn hạn]
    D -- Còn hiệu lực --> E{Đủ điều kiện xem - DEC-02<br/>Nội bộ: đăng nhập Odoo<br/>Bên ngoài: OTP}
    E -- Không đạt --> X4[Chặn thao tác; OTP mất hiệu lực]
    E -- Đạt --> F{Đúng lượt tuần tự & Đúng checksum?}
    F -- Không --> X5[Chặn thao tác ký]
    F -- Đúng lượt & phiên bản --> G[Hiển thị tài liệu, loại ký & mức xác minh]
    G --> H{Quyết định của Signer}
    H -- Đồng ý --> I{Đủ trường bắt buộc & OTP ký hợp lệ?}
    I -- Thiếu/Sai --> X6[Từ chối ghi nhận; Yêu cầu nhập lại]
    I -- Đạt --> J[Ghi nhận Signed; Gửi sự kiện tới PMP-19 / PR #43]
    H -- Từ chối --> K{Đủ quyền, đúng lượt & có nhập lý do?<br/>Bên ngoài: cần OTP còn hiệu lực}
    K -- Không có lý do --> X7[Chặn từ chối; Bắt buộc nhập lý do - DEC-06]
    K -- Đạt lý do --> L[Ghi nhận Rejected; Chuyển PMP-37 / PR #29 đóng hồ sơ]
```

---

## 7. Business Rules (Quy tắc Nghiệp vụ Chi tiết)

*Các mã quy tắc sử dụng theo Register chuẩn của PMP-56 (`SIG-BRR-xx`).*

| Mã | Quy tắc nghiệp vụ | Nguồn PMP-56 | Tiêu chí kiểm tra cấp nghiệp vụ |
|---|---|---|---|
| **SIG-BRR-07** | Chỉ phát hành lời mời khi hồ sơ đủ dữ liệu bắt buộc, phát hành đúng quyền (Requester/Manager) và đã cấu hình kênh xác minh. | REQ MF-02; DEC-02, 08 | Thiếu dữ liệu bắt buộc hoặc không đúng quyền thì hệ thống không phát hành lời mời, hồ sơ giữ nguyên trạng thái Nháp. |
| **SIG-BRR-08** | Lời mời ký phải có thời hạn hiệu lực (mặc định 7 ngày), không được vượt quá thời hạn chung của hồ sơ (30 ngày). | REQ MF-02, CORE-02; DEC-04 | Lời mời quá 7 ngày bị chặn truy cập. **Các tham số 5 phút / 60s của OTP không áp dụng cho thời hạn lời mời**. |
| **SIG-BRR-09** | Người bên ngoài có URL lời mời không thể thực hiện thao tác nếu chưa vượt qua bước xác minh danh tính theo DEC-02. | REQ AC-02; DEC-01, DEC-02 | Người dùng mở URL nhưng không xác minh được OTP thì không được xem tài liệu hay thực hiện quyết định. Người nội bộ xem bằng phiên đăng nhập Odoo, xác minh OTP khi ký. |
| **SIG-BRR-10** | Xác minh OTP có thời hạn 5 phút, tối đa 5 lần nhập sai và gửi lại cách tối thiểu 60 giây. | REQ MF-02; DEC-02, DEC-04 | Nhập sai lần thứ 5 thì mã OTP bị hủy. **Chính sách khóa/reset tài khoản/phiên sau khi sai 5 lần giữ Pending**. |
| **SIG-BRR-11** | Token hết hạn, đã sử dụng hoặc bị vô hiệu không thể dùng để ký lại. Mọi secret (OTP, Token) tuyệt đối không ghi vào log. | REQ CORE-02; DEC-04, DEC-05 | Sử dụng lại token cũ bị máy chủ từ chối. Log hệ thống không chứa mã OTP hay secret token. |
| **SIG-BRR-12** | Cấp lại lời mời phải do người có quyền thực hiện, giữ nguyên lượt ký và vô hiệu hóa ngay token cũ. | REQ MF-02, CORE-02; DEC-05 | Cấp lại lời mời tạo token mới, token cũ bị chặn lập tức. **Giới hạn số lần resend lời mời & xác nhận thông tin liên hệ giữ Pending**. |
| **SIG-BRR-13** | Chỉ người ký được phân công, đúng lượt tuần tự và đủ mức xác minh mới được thực hiện quyết định Đồng ý hoặc Từ chối. Từ chối bắt buộc có lý do, không yêu cầu ảnh chữ ký. | REQ mục 5, MF-03; DEC-02, DEC-03, DEC-06 | Người chưa đến lượt (lượt trước chưa Signed) hoặc chưa xác minh không thể bấm Đồng ý hay Từ chối. |
| **SIG-BRR-14** | Quyết định ký/từ chối phải gắn cố định với danh tính người ký, vị trí lượt ký và phiên bản/checksum tài liệu tại thời điểm phát hành. | REQ MF-03, CORE-03; DEC-01, DEC-02, DEC-05 | Thay đổi checksum tài liệu khiến mọi thao tác ký trên phiên bản cũ bị máy chủ từ chối. |
| **SIG-BRR-15** | Không cho ký khi thiếu trường bắt buộc hoặc checksum tài liệu thay đổi. | REQ MF-03, CORE-03; DEC-01, DEC-05 | Thiếu trường hoặc checksum sai thì máy chủ chặn ký. |
| **SIG-BRR-16** | Gửi lặp lại cùng một quyết định không tạo ra lượt ký trùng hay hiệu ứng phụ. | REQ AC-03, CORE-03; DEC-09 | Gửi 2 lần cùng một request ký chỉ ghi nhận 1 kết quả Signed duy nhất (Idempotency). |
| **SIG-BRR-17** | Khi chưa xác định được kết quả giao dịch (mất kết nối), hệ thống phải giữ trạng thái chờ đối soát, không báo thành công giả. | REQ MF-03, mục 7; DEC-09, DEC-11 | Mô phỏng mất mạng khi commit: hồ sơ không chuyển Signed, không mở lượt kế tiếp khi chưa đối soát xong. |
| **SIG-BRR-18** | Giao diện hiển thị rõ phương thức "Ký ảnh xác thực OTP" và kênh xác minh, tuyệt đối không mạo danh chữ ký số. | REQ mục 5, 9; DEC-01, DEC-10 | Màn hình ký và bản xuất chứng cứ ghi rõ "Ký ảnh xác thực OTP", không chứa từ ngữ "Chữ ký số PKI". |
| **SIG-BRR-30** | Mọi quyền truy cập và thao tác phải được kiểm tra phía máy chủ (Server-side ACL / Record rules), không phụ thuộc ẩn nút giao diện. | REQ mục 3, 8; DEC-08 | Gọi API/RPC trực tiếp khi không đủ quyền sẽ bị máy chủ từ chối ngay lập tức. |
| **SIG-BRR-33** | Không đưa secret, token, OTP vào giao diện hay bản xuất dữ liệu; môi trường vận hành bắt buộc dùng HTTPS/TLS. | REQ mục 8; DEC-08, DEC-10 | Rà soát bản xuất dữ liệu và HTTP response không chứa secret. |
| **SIG-BRR-34** | Không tuyên bố xem duyệt hay ảnh chữ ký OTP là chữ ký số có chứng thư pháp lý khi chưa có căn cứ. | REQ mục 9, 11; DEC-01, DEC-10 | Tài liệu và giao diện tuân thủ đúng ranh giới pháp lý của PoC. |

---

## 8. Ngoại lệ và Xử lý Mong đợi (Exception Flows)

| Mã | Tình huống ngoại lệ | Quy tắc liên quan | Xử lý nghiệp vụ mong đợi | Tiêu chí kiểm tra |
|---|---|---|---|---|
| **EX-01** | URL lời mời bị lộ cho người không liên quan | BRR-09, BRR-12, BRR-30 | Chặn truy cập nếu không vượt qua xác minh OTP. Requester có thể cấp lại lời mời để vô hiệu token cũ. | Người có URL nhưng không kiểm soát kênh SMS/Email OTP không thể xem hay ký tài liệu. |
| **EX-02** | Lời mời hết hạn 7 ngày nhưng hồ sơ còn hạn | BRR-08, BRR-11 | Chặn token cũ. Nếu hồ sơ chưa quá 30 ngày, Requester/Manager có thể cấp lại lời mời mới. | Lời mời cũ quá 7 ngày không thể dùng; hồ sơ không tự động chuyển Expired. |
| **EX-03** | Hồ sơ hết hạn 30 ngày từ khi phát hành | BRR-11, BRR-13 | Máy chủ chuyển hồ sơ sang `Expired`, chặn mọi lượt ký còn lại, bảo toàn lịch sử đã ký. | Không thể ký hay cấp lại lời mời để hồi sinh hồ sơ đã Expired. |
| **EX-04** | Nhập sai OTP quá 5 lần hoặc OTP quá 5 phút | BRR-10 | Mã OTP bị hủy. Yêu cầu xin gửi lại mã OTP mới (sau tối thiểu 60s). | Mã OTP cũ/quá hạn bị từ chối. **Chính sách khóa phiên sau 5 lần sai giữ Pending**. |
| **EX-05** | Thao tác không đúng lượt ký tuần tự | BRR-13 | Máy chủ từ chối ghi nhận quyết định. | Signer ở lượt 2 bấm ký bị chặn khi Signer ở lượt 1 chưa hoàn tất. |
| **EX-06** | Checksum tài liệu thay đổi so với bản phát hành | BRR-14, BRR-15 | Chặn toàn bộ thao tác ký trên bản cũ. Nếu cần thay nội dung: thu hồi hồ sơ còn hiệu lực, tạo phiên bản mới và hồ sơ thay thế. | Quyết định trên phiên bản cũ bị máy chủ từ chối lập tức. |
| **EX-07** | Yêu cầu ký bị gửi trùng lặp (Duplicate Request) | BRR-16 (DEC-09) | Trả về kết quả đã ghi nhận trước đó, không tạo thêm lượt ký hay mở trùng lượt kế tiếp. | Chỉ có đúng 1 bản ghi Signed được lưu trữ. |
| **EX-08** | Kết quả giao dịch chưa rõ do sự cố mạng | BRR-17 | Giữ nguyên trạng thái chờ đối soát, không báo ký thành công khi chưa commit DB. | Không mở lượt ký tiếp theo khi giao dịch trước chưa xác nhận. |
| **EX-09** | Xung đột đồng thời giữa Ký và Thu hồi / Hết hạn | BRR-16, BRR-30 (DEC-09) | Giao dịch commit thành công đầu tiên chi phối (First-Valid-Commit). Yêu cầu đến sau bị chặn và rollback. | Không phát sinh trạng thái mâu thuẫn dữ liệu. |
| **EX-10** | Từ chối ký mà không nhập lý do | BRR-15 (DEC-06) | Giao diện và máy chủ bắt buộc nhập lý do từ chối. Chặn xác nhận nếu lý do để trống. | Lý do để trống thì không chuyển trạng thái hồ sơ sang Rejected. |

---

## 9. Ma trận truy vết (Requirements Traceability Matrix – RTM)

*Ghi chú: `CORE` là viết gọn của `SIG-RQ-CORE`. Mọi dòng đều bắt đầu từ `SIG-BR-02`.*

| Business Rule | BRR | DEC | UR / PR Tham chiếu | FR | MF | CORE | AC | Ngoại lệ |
|---|---|---|---|---|---|---|---|---|
| **SIG-BR-02** | BRR-07 | DEC-02, 08 | SIG-UR-02 (PMP-34 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-01 |
| **SIG-BR-02** | BRR-08 | DEC-04 | SIG-UR-02 (PMP-34 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-02 |
| **SIG-BR-02** | BRR-09 | DEC-01, 02 | SIG-UR-02 (PMP-34 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-01 |
| **SIG-BR-02** | BRR-10 | DEC-02, 04 | SIG-UR-02 (PMP-34 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-04 |
| **SIG-BR-02** | BRR-11 | DEC-04, 05 | SIG-UR-02, 03 (PMP-35 / PR #28) | SIG-FR-02, 03 | SIG-MF-02, 03 | CORE-02, 03 | SIG-AC-02, 03 | EX-02, EX-03 |
| **SIG-BR-02** | BRR-12 | DEC-05 | SIG-UR-02 (PMP-34 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-01, EX-02 |
| **SIG-BR-02** | BRR-13 | DEC-02, 03, 06 | SIG-UR-03 (PMP-35 / PR #28) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-03, EX-05, EX-10 |
| **SIG-BR-02** | BRR-14 | DEC-01, 02, 05 | SIG-UR-03 (PMP-35 / PR #28) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-06 |
| **SIG-BR-02** | BRR-15 | DEC-01, 05 | SIG-UR-03, 05 (PMP-37 / PR #29) | SIG-FR-03, 05 | SIG-MF-03, 05 | CORE-03, 05 | SIG-AC-03, 05 | EX-06 |
| **SIG-BR-02** | BRR-16 | DEC-09 | SIG-UR-03 (PMP-35 / PR #28) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-07, EX-09 |
| **SIG-BR-02** | BRR-17 | DEC-09, 11 | SIG-UR-03 (PMP-35 / PR #28) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-08 |
| **SIG-BR-02** | BRR-18 | DEC-01, 10 | SIG-UR-03 (PMP-35 / PR #28) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | — |
| **SIG-BR-02** | BRR-30 | DEC-08 | SIG-UR-02, 03 (PMP-34, PMP-35) | SIG-FR-02, 03 | SIG-MF-02, 03 | CORE-02, 03 | SIG-AC-02, 03 | EX-01, EX-09 |
| **SIG-BR-02** | BRR-33 | DEC-08, 10 | SIG-UR-02, 03 (PMP-34, PMP-35) | SIG-FR-02, 03 | SIG-MF-02, 03 | CORE-02, 03 | SIG-AC-02, 03 | — |
| **SIG-BR-02** | BRR-34 | DEC-01, 10 | SIG-UR-02, 03 (PMP-34, PMP-35) | SIG-FR-02, 03 | SIG-MF-02, 03 | CORE-02, 03 | SIG-AC-02, 03 | — |

---

## 10. Tiêu chí chấp nhận tài liệu (Document Acceptance Criteria)

- [ ] Có đầy đủ các tình huống ngoại lệ: URL bị lộ, token hết hạn, xác minh thất bại, sai lượt, sai phiên bản, yêu cầu trùng, từ chối thiếu lý do.
- [ ] Mỗi quy tắc nghiệp vụ đều có nguồn PMP-56 và tiêu chí kiểm tra cấp nghiệp vụ đi kèm.
- [ ] Nhất quán với PMP-56 v0.7, PMP-17, PMP-19, PMP-34, PMP-35, PMP-37; đối chiếu lại khi PMP-20, PMP-23 hoàn chỉnh.
- [ ] RTM đầy đủ 7 tầng; phân định rõ ranh giới, không làm thay hay trùng phạm vi với task khác.
- [ ] Phân định rõ **Adopted for PoC** và **Confirmed**; ghi đúng các mục **Pending**.
- [ ] Reviewer khác người thực hiện xác nhận; Leader tích hợp PR.

---

## 11. Danh mục Pending, Deferred và Đối chiếu Phụ thuộc

| STT | Nội dung chính sách / Phụ thuộc | Trạng thái | Hướng xử lý & Phân định ranh giới |
|---|---|---|---|
| 1 | **Baseline PMP-56 v0.7:** đã merge vào main ngày 30/12/2026. | **Thống nhất nội bộ nhóm** | Chưa phê duyệt chính thức; G0 chưa Passed. |
| 2 | **Phiên xem tối đa 30 phút** tách khỏi hiệu lực xác minh quyết định ký. | **Pending (đề xuất DEC-02)** | Chờ xác nhận, chưa áp dụng. |
| 3 | **Lý do từ chối:** độ dài và danh mục. | **Pending (DEC-06)** | Lý do vẫn bắt buộc; OTP khi từ chối áp dụng theo DEC-06. |
| 4 | **Tham số OTP vs Lời mời:** 5 phút, 5 lần sai, 60s resend áp dụng cho OTP. Chính sách khóa/reset phiên khi sai 5 lần; Giới hạn số lần gửi lại lời mời; Quy trình xác nhận thông tin liên hệ. | **Pending (DEC-02, DEC-05)** | **Adopted for PoC:** Không áp dụng các tham số 5m/60s của OTP cho resend lời mời. Các chính sách khóa/reset và giới hạn resend lời mời tiếp tục giữ Pending. |
| 5 | **Phụ thuộc PMP-20:** quy tắc đóng hồ sơ (Reject/Expire/Revoke). | **Chưa hoàn chỉnh** | Draft, chờ review; còn điểm chưa chốt với PMP-37. Rà lại PMP-18 sau khi được duyệt. |
| 6 | **Phụ thuộc PMP-23:** liên quan SIG-UR-02 theo PMP-17. | **Chưa có tài liệu** | Đối chiếu khi có; không tự quy định thay. |
| 7 | **Ký song song, Chữ ký số pháp lý, Lưu trữ pháp lý dài hạn:** Các tính năng nâng cao ngoài phạm vi. | **Deferred / Ngoài phạm vi PoC** | Không triển khai trong phạm vi PoC của đồ án CNPM 2026. |

---

## 12. Nguồn tham chiếu

| Nguồn tài liệu | Phiên bản / PR đối chiếu | Phần nội dung sử dụng cho PMP-18 |
|---|---|---|
| `Odoo/Sign/REQUIREMENTS.md` | Bản gốc | Mục 3–6, 8, 9, 12: Yêu cầu chung về lời mời, xác minh, phân quyền và chứng cứ |
| **PMP-56** | **v0.7 (30/12/2026)** | Baseline chính sách: DEC-01 đến DEC-11; Business Rules Register SIG-BRR-07 đến 18, 30, 33, 34 |
| **PMP-34** | **v0.4 (PR #21)** | SIG-UR-02: phát hành lời mời, xác minh và ngoại lệ MF-02 |
| **PMP-35** | **Bản cập nhật (PR #28 / PR #35)** | SIG-UR-03: Luồng xem tài liệu, thực hiện quyết định ký/từ chối và xử lý giao dịch MF-03 |
| **PMP-17** | **v0.3 (PR #40)** | SIG-BR-01: đầu vào SIG-MF-01 |
| **PMP-19** | **v0.1 (PR #43)** | SIG-BR-03: toàn vẹn tài liệu, chứng cứ, SIG-MF-04 |
| **PMP-37** | **v0.6 (PR #29)** | Đối chiếu kết nối luồng SIG-MF-05 (Xử lý Từ chối, Hết hạn, Thu hồi) |
| **PMP-20** | Draft, chờ review | Phụ thuộc chưa hoàn chỉnh về đóng hồ sơ |
| **PMP-23** | Chưa có tài liệu | Phụ thuộc chưa hoàn chỉnh (SIG-UR-02) |

---

## 13. Change Log (Lịch sử Cập nhật)

| Phiên bản | Ngày | Người cập nhật | Nội dung thay đổi | Trạng thái |
|---|---|---|---|---|
| v0.1 | 27/12/2026 | Nguyễn Huỳnh Thiên Phúc | Khởi tạo tài liệu SIG-BR-02: Phạm vi, Stakeholders, Luồng nghiệp vụ, Business Rules, Ngoại lệ, RTM và danh mục Pending ban đầu. | Draft – Chờ review |
| v0.2 | 29/12/2026 | Nguyễn Huỳnh Thiên Phúc | Cập nhật toàn diện theo Feedback Review của Tuấn & Baseline PMP-56 v0.6: Thống nhất PMP-56 v0.6; làm rõ OTP người ngoài; quy tắc từ chối (bắt buộc lý do DEC-06, không cần trường ký ảnh); phân biệt tham số OTP với resend lời mời; bổ sung đối chiếu PMP-17, PMP-19, PMP-34, PMP-37; đồng bộ RTM và Pending list. | Revised Draft for Review |
| **v0.3** | **29/12/2026** | **Nguyễn Huỳnh Thiên Phúc** | **Cập nhật trạng thái đối chiếu phụ thuộc:** Cập nhật PMP-20 thành 'Đã hoàn thành đặc tả' (`PMP-20-SIG-BR-04.md`), chốt PMP-23 là phụ thuộc duy nhất còn thiếu/chưa hoàn thành. | **Revised Draft for Review** |
| v0.4 | 29/12/2026 | Nguyễn Huỳnh Thiên Phúc | Đối chiếu PMP-17 v0.3, PMP-19 v0.1, PMP-34 v0.4; đính chính PMP-20 là chưa hoàn chỉnh và vai trò của PMP-23; bỏ tick checklist nghiệm thu | Revised Draft for Review |
| v0.5 | 31/12/2026 | Nguyễn Huỳnh Thiên Phúc | Theo feedback PR #46 ngày 30/12: đồng bộ OTP (DEC-02, DEC-06); thời hạn 7/30 ngày là mặc định; đổi nội dung phải tạo phiên bản mới và hồ sơ thay thế; đồng bộ sơ đồ, mã BRR, tham chiếu. | Revised Draft for Review |

