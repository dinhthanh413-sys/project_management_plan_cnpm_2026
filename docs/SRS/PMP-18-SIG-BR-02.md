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
| Phiên bản | v0.7 (Revised Draft for Review) |
| Ngày cập nhật | 02/01/2027 |
| Trạng thái | Revised Draft for Review |
| Baseline chính sách | PMP-56 v0.7 (baseline thiết kế PoC hiện hành trên main; Approved for PoC, chưa phải xác nhận chính thức và Gate G0 chưa Passed) |
| Vị trí lưu | `docs/SRS/PMP-18-SIG-BR-02.md` |
| Pull Request / Jira | Cập nhật theo Feedback Review PMP-18 |

> **Phân định trạng thái quy định:** Các quyết định DEC trong tài liệu này ở trạng thái **Approved for PoC** (được áp dụng làm baseline thiết kế và phân tích cho phạm vi PoC của đồ án), được phân biệt rõ ràng với trạng thái **Confirmed** (chỉ dùng khi có xác nhận chính thức từ chủ nghiệp vụ/pháp lý). Chưa có nội dung nào được xem là đã kiểm thử runtime.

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
| Giảm rủi ro ký sai danh tính | Chỉ có URL lời mời thì không đủ điều kiện xem hoặc thực hiện quyết định nếu chưa đáp ứng xác minh và quyền truy cập |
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
| Chuẩn bị hồ sơ & tuyến ký (SIG-MF-01) | **PMP-17 (v0.3 tại PR #40)** | Đầu vào: Cung cấp hồ sơ đủ dữ liệu, phiên bản/checksum, danh sách Signer, thứ tự ký, thời hạn | Đã đối chiếu luồng đầu vào |
| Phát hành lời mời & xác minh (SIG-MF-02) | **PMP-34 (v0.4 tại PR #21)** | Quy trình phát hành lời mời và xác minh; cấp quyền phù hợp, OTP khi ký theo PMP-56 | Đã đối chiếu phạm vi MF-02 và BRR phân rã; chính sách chi tiết theo PMP-56 v0.7 |
| Xem & thực hiện quyết định ký (SIG-MF-03) | **PMP-35 (v0.9 được cung cấp; trạng thái PR chưa kiểm chứng)** | Luồng xử lý giao diện xem tài liệu và gửi quyết định Đồng ý / Từ chối | Đã đối chiếu v0.9: kiểm tra token/quyền/lượt/phiên bản, chống trùng và đối soát; PMP-35 còn ghi lý do từ chối và thứ tự ưu tiên là Pending, cần đồng bộ với PMP-56 v0.7. |
| Hoàn thành tuyến & bộ chứng cứ (SIG-MF-04) | **PMP-19 (v0.1 được cung cấp; PR #43 chưa kiểm chứng)** | Đầu ra: Tiếp nhận quyết định ký hợp lệ để kiểm tra kết thúc tuyến và đóng gói bộ chứng cứ | Đã đối chiếu ranh giới MF-04 với bản PMP-19 v0.1 được cung cấp; PR #43 chưa kiểm chứng |
| Từ chối, hết hạn, thu hồi (SIG-MF-05) | **PMP-37 (v0.7; đối chiếu bản cập nhật 31/12/2026)** & **PMP-20 (v1.4 tại PR #50)** | Tiếp nhận quyết định Từ chối từ SIG-BR-02 để đóng hồ sơ; SIG-BR-02 chặn ký khi hồ sơ đã đóng | Đã có bản đặc tả PMP-20 v1.4 tại PR #50; đang chờ review/merge |
| User Requirement phát hành lời mời và xác minh người ký (SIG-UR-02) | **PMP-23 v0.3 (PR #51)** | User story và tiêu chí nghiệm thu cấp UR; PMP-34 tiếp tục đặc tả hành vi hệ thống chi tiết cho MF-02 | Đã có bản Revised Draft for Review ngày 31/12/2026; trạng thái merge/nghiệm thu cần kiểm tra riêng |
| Tính năng AI (SIG-MF-06, 07 / AI-01, AI-02) | PMP-38, PMP-39, PMP-47, PMP-48 | AI chỉ hỗ trợ trích xuất/gợi ý; AI **tuyệt đối không có quyền ký** hoặc quyết định thay | Ranh giới AI được giữ nguyên |

> **Nguyên tắc xử lý phụ thuộc:** **PMP-20 đã có bản v1.4 tại PR #50, hiện chờ review/merge**; PMP-18 chỉ tham chiếu ranh giới MF-05, không thực hiện thay. **PMP-23 đã có bản v0.3 ngày 31/12/2026 (PR #51)**; cần tích hợp đúng tầng UR và kiểm tra trạng thái PR/nghiệm thu, không tiếp tục ghi là chưa có tài liệu.

---

## 5. Baseline PoC áp dụng (Theo PMP-56 v0.7 & Feedback Review)

| Chủ đề | Quy tắc baseline áp dụng | Nguồn PMP-56 |
|---|---|---|
| Phương thức ký | Ký ảnh có xác thực OTP qua SMS hoặc Email cho cả người nội bộ và bên ngoài. Không tự chuyển kênh xác thực. Không gọi ký ảnh OTP là chữ ký số. | DEC-01, DEC-10 |
| Xác minh Người nội bộ | Đăng nhập tài khoản Odoo, kiểm tra ACL/Record rules và đúng lượt ký; bắt buộc xác thực OTP khi thực hiện ký. | DEC-01, DEC-02 |
| Xác minh Người bên ngoài | Lời mời gắn với hồ sơ, phiên bản, người ký. Phải xác minh theo DEC-02 và đáp ứng OTP khi ký theo DEC-01. **Thiết kế chi tiết số lần OTP riêng khi truy cập và khi ký chưa chốt**. | DEC-01, DEC-02 |
| Quy tắc Từ chối | Từ chối phải **đúng người, đúng quyền, đúng lượt và đủ mức xác minh**. **Không yêu cầu nhập trường ký ảnh**. **Bắt buộc ghi lý do theo DEC-06**. **Khi từ chối, người ký phải đáp ứng mức xác minh hiện hành theo DEC-02; không tự đặt thêm một OTP riêng cho thao tác từ chối. Danh mục và độ dài lý do chưa chốt**. | DEC-02, DEC-06 |
| Tham số OTP | Hiệu lực 5 phút; tối đa 5 lần sai; gửi lại cách tối thiểu 60 giây. **Không áp dụng tham số này cho việc gửi lại lời mời**. **Chính sách khóa/reset & giới hạn resend lời mời giữ Pending**. | DEC-02, DEC-04, DEC-05 |
| Thứ tự ký | Tuyến ký tuần tự 100%. Lượt sau chỉ mở khi lượt trước hoàn thành hợp lệ. | DEC-03 |
| Thời hạn độc lập | Lời mời mặc định 7 ngày; hồ sơ mặc định 30 ngày từ khi phát hành; OTP 5 phút. Ba đồng hồ thời hạn được quản lý riêng, nhưng lời mời không được có hiệu lực vượt quá hạn hồ sơ. Gia hạn hồ sơ phải thực hiện trước khi hết hạn bởi người có quyền và ghi audit. | DEC-04 |
| Cấp lại & Đổi nội dung | Cấp lại lời mời vô hiệu token cũ. Đổi nội dung tài liệu phải tạo hồ sơ/phiên bản mới và lời mời mới, không đè lịch sử. | DEC-05 |
| Xử lý đồng thời | Giao dịch hợp lệ commit đầu tiên quyết định trạng thái (First-Valid-Commit). Yêu cầu đến sau phải kiểm tra lại trạng thái; nếu kết quả chưa rõ thì đối soát, không tự gửi lại gây trùng. | DEC-09 |

### 5.0. Phạm vi sử dụng lại xác minh và quyền xem (DEC-02, DEC-04, DEC-08)

- Người ký bên ngoài chỉ được xem sau khi xác minh thành công và đáp ứng quyền, đúng người, hồ sơ, phiên bản và lượt ký.
- Kết quả xác minh còn hiệu lực, gắn đúng lượt, có thể dùng cho một quyết định trên lượt đó. Không nhập lại cùng mã OTP đã sử dụng. Nếu kết quả hết hiệu lực hoặc thông tin hồ sơ thay đổi, phải xác minh lại. Không tự quy định số lần OTP riêng giữa truy cập và ký ngoài baseline.
- Người nội bộ phải đăng nhập Odoo, có quyền và đúng lượt, đúng phiên bản; khi Đồng ý/ký ảnh phải xác minh OTP thành công. Khi từ chối, phải đủ quyền và mức xác minh hiện hành; không tự suy ra yêu cầu OTP riêng ngoài baseline DEC-02.
- Quyền xem chỉ trong phạm vi được giao; URL trực tiếp không tự cấp quyền. Máy chủ kiểm tra quyền, hồ sơ, phiên bản và lượt. Sau khi ghi quyết định, đóng lượt và vô hiệu liên kết/quyền xác minh tương ứng.
- Việc tách phiên xem tối đa 30 phút khỏi hiệu lực xác minh quyết định là đề xuất chờ xác nhận, không phải quy tắc đã chốt.

### 5.1. Phân biệt độc lập các loại thời hạn (DEC-04)
1. **OTP hết hạn (5 phút):** Chỉ làm mã OTP đó mất hiệu lực, không làm lời mời hay hồ sơ bị hết hạn. Người ký có thể yêu cầu gửi lại OTP mới (sau tối thiểu 60 giây).
2. **Lời mời hết hạn (mặc định 7 ngày, không vượt hạn hồ sơ):** Chặn liên kết/token cũ. Nếu hồ sơ còn hiệu lực, Requester sở hữu hồ sơ hoặc Manager được phân quyền có thể cấp lại lời mời theo DEC-05; token cũ bị vô hiệu.
3. **Hồ sơ hết hạn (30 ngày từ phát hành):** Toàn bộ hồ sơ chuyển sang trạng thái `Expired`. Không thể tiếp tục ký hay cấp lại lời mời để hồi sinh hồ sơ hết hạn.

### 5.2. Ranh giới xác thực và pháp lý (DEC-01, DEC-10)
- Xác thực OTP chỉ chứng minh người thao tác kiểm soát được kênh liên lạc (SMS/Email) tại thời điểm xác minh; không thay thế KYC hay chứng minh danh tính pháp lý.
- Phương thức ký ảnh kèm xác thực OTP **không phải là chữ ký số** (không có chứng thư số PKI). Văn bản giao diện và chứng cứ phải ghi rõ "Ký ảnh xác thực OTP", không được tuyên bố là chữ ký số.

---

## 6. Luồng nghiệp vụ mức cao

```mermaid
flowchart TD
    A([Hồ sơ hợp lệ từ PMP-17]) --> B{Đủ dữ liệu và quyền phát hành?}
    B -- Không --> X1([Không phát hành lời mời])
    B -- Có --> C[Phát hành lời mời - PMP-34]
    C --> D{Hồ sơ còn hạn?}
    D -- Không --> X2([Chuyển luồng hết hạn - PMP-37])
    D -- Có --> E{Lời mời còn hiệu lực?}
    E -- Không --> X3([Chặn token cũ; cấp lại nếu đủ điều kiện])
    E -- Có --> F{Đủ xác minh theo DEC-02?}
    F -- Không --> X4([Chặn thao tác; xử lý OTP theo chính sách])
    F -- Có --> G{Đúng người, quyền, lượt và phiên bản?}
    G -- Không --> X5([Chặn quyết định; ghi nhận theo chính sách])
    G -- Có --> H[Hiển thị tài liệu, phương thức và mức xác minh]
    H --> I{Signer chọn}
    I -- Đồng ý --> J{Đủ trường bắt buộc và OTP ký hợp lệ?}
    J -- Không --> X6([Không ghi nhận ký])
    J -- Có --> K[Kiểm tra lại trạng thái và chống trùng]
    I -- Từ chối --> L{Đủ xác minh và có lý do?}
    L -- Không --> X7([Không ghi nhận từ chối])
    L -- Có --> K
    K --> M{Kết quả giao dịch}
    M -- Ký hợp lệ --> N([Ghi nhận Signed; chuyển PMP-19])
    M -- Từ chối hợp lệ --> O([Ghi nhận Rejected; chuyển PMP-37])
    M -- Trùng hoặc xung đột --> P([Trả kết quả đã có hoặc chặn theo trạng thái])
    M -- Chưa rõ --> Q([Chờ đối soát; không báo thành công])
```

> **Ghi chú sơ đồ:** Đây là luồng nghiệp vụ mức cao, không phải sơ đồ thiết kế kỹ thuật. Các bước kiểm tra lại, chống trùng và đối soát theo DEC-09. Khi từ chối, áp dụng mức xác minh hiện hành theo DEC-02; không tự đặt thêm OTP riêng cho thao tác từ chối. Hết hạn lời mời không đồng nghĩa hết hạn hồ sơ.

---

## 7. Business Rules (Quy tắc Nghiệp vụ Chi tiết)

*Các mã quy tắc sử dụng theo Register chuẩn của PMP-56 (`SIG-G0-BRR-xx`).*

| Mã | Quy tắc nghiệp vụ | Nguồn PMP-56 | Tiêu chí kiểm tra cấp nghiệp vụ |
|---|---|---|---|
| **SIG-G0-BRR-07** | Chỉ phát hành lời mời khi hồ sơ đủ dữ liệu bắt buộc, phát hành đúng quyền (Requester/Manager) và đã cấu hình kênh xác minh. | REQ MF-02; DEC-02, 08 | Thiếu dữ liệu bắt buộc hoặc không đúng quyền thì hệ thống không phát hành lời mời, hồ sơ giữ nguyên trạng thái Nháp. |
| **SIG-G0-BRR-08** | Lời mời ký phải có thời hạn hiệu lực (mặc định 7 ngày), không được vượt quá thời hạn chung của hồ sơ (30 ngày). | REQ MF-02, CORE-02; DEC-04 | Lời mời quá 7 ngày bị chặn truy cập. **Các tham số 5 phút / 60s của OTP không áp dụng cho thời hạn lời mời**. |
| **SIG-G0-BRR-09** | Người bên ngoài có URL lời mời không thể thực hiện thao tác nếu chưa vượt qua bước xác minh danh tính theo DEC-02. | REQ AC-02; DEC-02, DEC-08 | Người dùng mở URL nhưng không xác minh được OTP thì không được xem tài liệu hay thực hiện quyết định. **Thiết kế chi tiết số lần OTP riêng khi xem và khi ký chưa chốt**. |
| **SIG-G0-BRR-10** | Xác minh OTP có thời hạn 5 phút, tối đa 5 lần nhập sai và gửi lại cách tối thiểu 60 giây. | REQ MF-02; DEC-02, DEC-04 | Nhập sai lần thứ 5 thì mã OTP bị hủy. **Chính sách khóa/reset tài khoản/phiên sau khi sai 5 lần giữ Pending**. |
| **SIG-G0-BRR-11** | Token hết hạn, đã sử dụng hoặc bị vô hiệu không thể dùng để ký lại. Mọi secret (OTP, Token) tuyệt đối không ghi vào log. | REQ CORE-02; DEC-04, DEC-05 | Sử dụng lại token cũ bị máy chủ từ chối. Log hệ thống không chứa mã OTP hay secret token. |
| **SIG-G0-BRR-12** | Cấp lại lời mời phải do người có quyền thực hiện, giữ nguyên lượt ký và vô hiệu hóa ngay token cũ. | REQ MF-02, CORE-02; DEC-05 | Cấp lại lời mời tạo token mới, token cũ bị chặn lập tức. **Giới hạn số lần resend lời mời & xác nhận thông tin liên hệ giữ Pending**. |
| **SIG-G0-BRR-13** | Chỉ người ký được phân công, đúng lượt tuần tự và đủ mức xác minh mới được thực hiện quyết định Đồng ý hoặc Từ chối. | REQ mục 5, MF-03; DEC-02, DEC-03, DEC-06 | Người chưa đến lượt (lượt trước chưa Signed) hoặc chưa xác minh không thể bấm Đồng ý hay Từ chối. |
| **SIG-G0-BRR-14** | Quyết định ký/từ chối phải gắn cố định với danh tính người ký, vị trí lượt ký và phiên bản/checksum tài liệu tại thời điểm phát hành. | REQ MF-03, CORE-03; DEC-01, DEC-02 | Thay đổi checksum tài liệu khiến mọi thao tác ký trên phiên bản cũ bị máy chủ từ chối. |
| **SIG-G0-BRR-15** | Không cho ghi nhận Đồng ý/ký khi thiếu trường bắt buộc hoặc checksum tài liệu thay đổi. | REQ MF-03, CORE-03; DEC-01, DEC-05 | Thiếu trường bắt buộc hoặc checksum không khớp phiên bản đã phát hành thì máy chủ chặn ghi nhận quyết định ký. |
| **SIG-G0-BRR-16** | Gửi lặp lại cùng một quyết định không tạo ra lượt ký trùng hay hiệu ứng phụ. | REQ AC-03, CORE-03; DEC-09 | Gửi 2 lần cùng một request ký chỉ ghi nhận 1 kết quả Signed duy nhất (Idempotency). |
| **SIG-G0-BRR-17** | Khi chưa xác định được kết quả giao dịch (mất kết nối), hệ thống phải giữ trạng thái chờ đối soát, không báo thành công giả. | REQ MF-03, mục 7; DEC-09, DEC-11 | Khi mất mạng và chưa xác định được kết quả, không báo Signed hoặc mở lượt kế tiếp trước khi xác nhận kết quả. |
| **SIG-G0-BRR-18** | Giao diện hiển thị rõ phương thức "Ký ảnh xác thực OTP" và kênh xác minh, tuyệt đối không mạo danh chữ ký số. | REQ mục 5, 9; DEC-01, DEC-10 | Màn hình ký và bản xuất chứng cứ ghi rõ "Ký ảnh xác thực OTP", không chứa từ ngữ "Chữ ký số PKI". |
| **SIG-G0-BRR-30** | Mọi quyền truy cập và thao tác phải được kiểm tra phía máy chủ (Server-side ACL / Record rules), không phụ thuộc ẩn nút giao diện. | REQ mục 3, 8; DEC-08 | Gọi API/RPC trực tiếp khi không đủ quyền sẽ bị máy chủ từ chối ngay lập tức. |
| **SIG-G0-BRR-31** | Hành động nhạy cảm phải truy vết được người thao tác, thời điểm, trạng thái trước/sau và lý do. | REQ mục 8; DEC-07 | Có thể xác định ai thực hiện, thực hiện khi nào, trạng thái thay đổi ra sao và lý do nếu có. |
| **SIG-G0-BRR-33** | Không hiển thị giá trị secret của token hoặc OTP trong log, giao diện hay bản xuất dữ liệu; không tiết lộ token thô ngoài luồng truy cập được phép; môi trường vận hành bắt buộc dùng HTTPS/TLS. | REQ mục 8; DEC-08, DEC-10 | Rà soát bản xuất dữ liệu và HTTP response không chứa secret. |
| **SIG-G0-BRR-34** | Không tuyên bố xem duyệt hay ảnh chữ ký OTP là chữ ký số có chứng thư pháp lý khi chưa có căn cứ. | REQ mục 9, 11; DEC-01, DEC-10 | Tài liệu và giao diện tuân thủ đúng ranh giới pháp lý của PoC. |

---

## 8. Ngoại lệ và Xử lý Mong đợi (Exception Flows)

| Mã | Tình huống ngoại lệ | Quy tắc liên quan | Xử lý nghiệp vụ mong đợi | Tiêu chí kiểm tra |
|---|---|---|---|---|
| **EX-01** | URL lời mời bị lộ cho người không liên quan | BRR-09, BRR-12 | Chặn truy cập nếu không vượt qua xác minh OTP. Requester có thể cấp lại lời mời để vô hiệu token cũ. | Người có URL nhưng không kiểm soát kênh SMS/Email OTP không thể xem hay ký tài liệu. |
| **EX-02** | Lời mời hết hạn 7 ngày nhưng hồ sơ còn hạn | BRR-08, BRR-11 | Chặn token cũ. Nếu hồ sơ chưa quá 30 ngày, Requester/Manager có thể cấp lại lời mời mới. | Lời mời cũ quá 7 ngày không thể dùng; hồ sơ không tự động chuyển Expired. |
| **EX-03** | Hồ sơ hết hạn 30 ngày từ khi phát hành | BRR-11, BRR-13 | Máy chủ chuyển hồ sơ sang `Expired`, chặn mọi lượt ký còn lại, bảo toàn lịch sử đã ký. | Không thể ký hay cấp lại lời mời để hồi sinh hồ sơ đã Expired. |
| **EX-04** | Nhập sai OTP đủ 5 lần hoặc OTP quá 5 phút | BRR-10 | Mã OTP cũ mất hiệu lực theo baseline. Việc cấp mã mới phải tuân thủ khoảng cách tối thiểu 60s; không tự quy định khóa/reset phiên. | Mã OTP cũ/quá hạn bị từ chối. **Chính sách khóa phiên sau 5 lần sai giữ Pending**. |
| **EX-05** | Thao tác không đúng lượt ký tuần tự | BRR-13 | Máy chủ từ chối ghi nhận quyết định. | Signer ở lượt 2 bấm ký bị chặn khi Signer ở lượt 1 chưa hoàn tất. |
| **EX-06** | Checksum tài liệu thay đổi so với bản phát hành | BRR-14, BRR-15 | Chặn toàn bộ thao tác ký trên bản cũ. Yêu cầu tạo hồ sơ/phiên bản mới. | Quyết định trên phiên bản cũ bị máy chủ từ chối lập tức. |
| **EX-07** | Yêu cầu ký bị gửi trùng lặp (Duplicate Request) | BRR-16 (DEC-09) | Trả về kết quả đã ghi nhận trước đó, không tạo thêm lượt ký hay mở trùng lượt kế tiếp. | Chỉ có đúng 1 bản ghi Signed được lưu trữ. |
| **EX-08** | Kết quả giao dịch chưa rõ do sự cố mạng | BRR-17 | Giữ nguyên trạng thái chờ đối soát, không báo ký thành công khi chưa commit DB. | Không mở lượt ký tiếp theo khi giao dịch trước chưa xác nhận. |
| **EX-09** | Xung đột đồng thời giữa Ký, Từ chối, Thu hồi / Hết hạn | BRR-16, BRR-29 (DEC-09; tham chiếu chéo MF-05) | Giao dịch hợp lệ commit đầu tiên chi phối trạng thái; giao dịch cạnh tranh phải kiểm tra lại quyền, trạng thái và phiên bản. Nếu ký commit trước nhưng hồ sơ vẫn Signing, Revoke hợp lệ tiếp theo vẫn có thể xảy ra theo DEC-06 và phải bảo toàn lượt đã ký; nếu hồ sơ đã Completed thì không được Revoke. | Không phát sinh trạng thái mâu thuẫn dữ liệu. |
| **EX-10** | Từ chối ký mà không nhập lý do | PMP-56 SIG-G0-BRR-25; DEC-06; PMP-37 SIG-UR-05 | Giao diện và máy chủ bắt buộc nhập lý do từ chối; chặn xác nhận nếu lý do để trống. | Lý do để trống thì không ghi nhận Reject hoặc chuyển hồ sơ sang Rejected. |

---

## 9. Ma trận truy vết (Requirements Traceability Matrix – RTM)

*Ghi chú: `CORE` là viết gọn của `SIG-RQ-CORE`. Mọi dòng đều bắt đầu từ `SIG-BR-02`.*

| Business Rule | BRR | DEC | UR / PR Tham chiếu | FR | MF | CORE | AC | Ngoại lệ |
|---|---|---|---|---|---|---|---|---|
| **SIG-BR-02** | BRR-07 | DEC-02, 08 | SIG-UR-02 (PMP-23 v0.3 / PR #51; chi tiết PMP-34 v0.4 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-01 |
| **SIG-BR-02** | BRR-08 | DEC-04 | SIG-UR-02 (PMP-23 v0.3 / PR #51; chi tiết PMP-34 v0.4 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-02 |
| **SIG-BR-02** | BRR-09 | DEC-01, 02 | SIG-UR-02 (PMP-23 v0.3 / PR #51; chi tiết PMP-34 v0.4 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-01 |
| **SIG-BR-02** | BRR-10 | DEC-02 | SIG-UR-02 (PMP-23 v0.3 / PR #51; chi tiết PMP-34 v0.4 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-04 |
| **SIG-BR-02** | BRR-11 | DEC-04, 05 | SIG-UR-02 (PMP-23 v0.3 / PR #51; chi tiết PMP-34 v0.4 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-02, EX-03 |
| **SIG-BR-02** | BRR-12 | DEC-05 | SIG-UR-02 (PMP-23 v0.3 / PR #51; chi tiết PMP-34 v0.4 / PR #21) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | EX-01, EX-02 |
| **SIG-BR-02** | BRR-13 | DEC-02, 03 | SIG-UR-03 (PMP-35) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-03, EX-05 |
| **SIG-BR-02** | BRR-14 | DEC-01, 02, 05 | SIG-UR-03 (PMP-35) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-06 |
| **SIG-BR-02** | BRR-15 | DEC-01, 05 | SIG-UR-03 (PMP-35) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-06 |
| **SIG-BR-02** | BRR-16 | DEC-09 | SIG-UR-03 (PMP-35) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-07, EX-09 |
| **SIG-BR-02** | BRR-17 | DEC-09, 11 | SIG-UR-03 (PMP-35) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | EX-08 |
| **SIG-BR-02** | BRR-18 | DEC-01, 10 | SIG-UR-03 (PMP-35; bản được cung cấp v0.9, PR cần kiểm tra) | SIG-FR-03 | SIG-MF-03 | CORE-03 | SIG-AC-03 | — |
| **SIG-BR-02** | BRR-30 | DEC-08 | SIG-UR-02 (PMP-23/PMP-34), SIG-UR-03 (PMP-35) | SIG-FR-02, 03 | SIG-MF-02, 03 | CORE-02, 03 | SIG-AC-02, 03 | — |
| **SIG-BR-02** | BRR-31 | DEC-07 | SIG-UR-02 (PMP-23/PMP-34) | SIG-FR-02 | SIG-MF-02 | CORE-02 | SIG-AC-02 | — |
| **SIG-BR-02** | BRR-33 | DEC-08, 10 | SIG-UR-02 (PMP-23/PMP-34), SIG-UR-03 (PMP-35) | SIG-FR-02, 03 | SIG-MF-02, 03 | CORE-02, 03 | SIG-AC-02, 03 | — |
| **SIG-BR-02** | BRR-34 | DEC-01, 10 | SIG-UR-02 (PMP-23/PMP-34), SIG-UR-03 (PMP-35) | SIG-FR-02, 03 | SIG-MF-02, 03 | CORE-02, 03 | SIG-AC-02, 03 | — |

---

## 10. Tiêu chí chấp nhận tài liệu (Document Acceptance Criteria)

- [ ] Đã rà đầy đủ các tình huống ngoại lệ: URL bị lộ, token hết hạn, xác minh thất bại, sai lượt, sai phiên bản, yêu cầu trùng, từ chối thiếu lý do.
- [ ] Mỗi quy tắc nghiệp vụ đều có nguồn PMP-56 và tiêu chí kiểm tra cấp nghiệp vụ đi kèm.
- [ ] Đã rà các nội dung liên quan với REQUIREMENTS.md, PMP-56 v0.7, PMP-17, PMP-34, PMP-35, PMP-19 và PMP-37 v0.7. PMP-20 v1.4 tại PR #50 đang chờ review/merge; trạng thái nghiệm thu các tài liệu phụ thuộc cần được kiểm tra riêng.
- [ ] RTM đầy đủ 7 tầng; phân định rõ ranh giới, không làm thay hay trùng phạm vi với task khác.
- [ ] Phân định rõ ràng giữa **Approved for PoC** và **Confirmed**; ghi nhận đúng các mục **Pending** theo baseline hiện hành.

---

## 11. Danh mục Pending, Deferred và Đối chiếu Phụ thuộc

| STT | Nội dung chính sách / Phụ thuộc | Trạng thái | Hướng xử lý & Phân định ranh giới |
|---|---|---|---|
| 1 | **Baseline PMP-56 v0.7:** Baseline chính sách PoC được nhóm thống nhất ngày 29/12/2026, dùng làm căn cứ phân tích và thiết kế. | **Approved for PoC; G0 chưa Passed** | Áp dụng làm căn cứ thiết kế PoC. Trạng thái review/merge của PR PMP-56 được theo dõi riêng; không đồng nhất Approved for PoC với Confirmed, PR đã merge hoặc G0 tổng thể Passed. |
| 2 | **Xác minh Người bên ngoài:** xác minh theo lời mời và OTP theo DEC-02; OTP xác nhận hành động Đồng ý/ký ảnh theo DEC-01. | **Approved for PoC; chi tiết triển khai cần kiểm chứng** | Không mặc định yêu cầu OTP riêng cho thao tác từ chối. Nếu thiết kế chi tiết phát sinh yêu cầu OTP riêng, nhóm phải xem xét và chốt trước khi triển khai; không tự suy diễn thành chính sách đã được phê duyệt. |
| 3 | **Quy trình Từ chối:** Bắt buộc có lý do; danh mục và độ dài lý do chưa chốt. | **Approved for PoC / Pending chi tiết** | Đủ quyền, đúng người/đúng lượt và đáp ứng mức xác minh theo DEC-02; không yêu cầu trường ký ảnh. Không mặc định yêu cầu OTP riêng cho thao tác từ chối. Nếu thiết kế chi tiết phát sinh yêu cầu này, nhóm phải xem xét và chốt trước khi triển khai. |
| 4 | **Tham số OTP và giới hạn bổ sung:** OTP 5 phút, tối đa 5 lần sai, gửi lại cách ít nhất 60 giây. | **Approved for PoC; chi tiết bảo vệ bổ sung Pending** | Không áp dụng 5m/5 lần/60s cho resend lời mời. Chính sách reset/khóa, giới hạn resend lời mời và xác minh liên hệ cần đặc tả/kiểm chứng riêng. |
| 5 | **Đối chiếu Phụ thuộc PMP-20:** Đặc tả quy tắc nghiệp vụ đóng hồ sơ (Reject/Expire/Revoke). | **Đã có bản v1.4 tại PR #50 – chờ review/merge** | PMP-18 tham chiếu quy tắc đóng hồ sơ từ PMP-20; không tự hoàn thành thay PMP-20. |
| 6 | **Đối chiếu PMP-23 – SIG-UR-02:** User Requirement phát hành lời mời và xác minh người ký. | **Đã có bản v0.3 – Revised Draft for Review; PR #51** | Tích hợp PMP-23 ở tầng UR; PMP-34 giữ vai trò đặc tả hành vi hệ thống chi tiết. Cần kiểm tra trạng thái PR/merge và nghiệm thu riêng, không ghi PMP-23 là chưa có tài liệu. |
| 7 | **Ký song song, Chữ ký số pháp lý, Lưu trữ pháp lý dài hạn:** Các tính năng nâng cao ngoài phạm vi. | **Deferred / Ngoài phạm vi PoC** | Không triển khai trong phạm vi PoC của đồ án CNPM 2026. |

---

## 12. Nguồn tham chiếu

| Nguồn tài liệu | Phiên bản / PR đối chiếu | Phần nội dung sử dụng cho PMP-18 |
|---|---|---|
| `Odoo/Sign/REQUIREMENTS.md` | Bản gốc | Mục 3–6, 8, 9, 12: Yêu cầu chung về lời mời, xác minh, phân quyền và chứng cứ |
| **PMP-56** | **v0.7 (baseline hiện hành trên main; nhóm thống nhất ngày 29/12/2026)** | Baseline chính sách: DEC-01 đến DEC-11; Business Rules Register SIG-G0-BRR-07 đến 18, 25 (tham chiếu chéo), 30, 31, 33, 34 |
| **PMP-34** | **v0.4 (PR #21)** | Đặc tả hành vi hệ thống chi tiết cho SIG-UR-02 / SIG-MF-02: phát hành lời mời, xác minh và ngoại lệ |
| **PMP-23** | **v0.3 (31/12/2026; PR #51)** | User stories và Acceptance Criteria cấp SIG-UR-02; PMP-23 dẫn chiếu PMP-34, không thay thế đặc tả hệ thống chi tiết |
| **PMP-35** | **v0.9 được cung cấp; PR chưa kiểm chứng** | SIG-UR-03: Luồng xem tài liệu, thực hiện quyết định ký/từ chối và xử lý giao dịch MF-03 |
| **PMP-17** | **v0.3 (PR #40)** | Đối chiếu luồng đầu vào SIG-MF-01 (Chuẩn bị hồ sơ và tuyến ký tuần tự) |
| **PMP-19** | **v0.1 – Draft for Review; PR #43 chưa kiểm chứng** | Đối chiếu luồng đầu ra SIG-MF-04 (Hoàn thành tuyến ký và đóng gói bộ chứng cứ) |
| **PMP-20** | **v1.4 tại PR #50 – chờ review/merge** | Phụ thuộc luồng đóng hồ sơ; tham chiếu quy tắc Reject/Expire/Revoke |
| **PMP-37** | **v0.7 – 31/12/2026; Revised Draft for Review** | SIG-UR-05 / SIG-MF-05: từ chối, hết hạn, thu hồi; đối chiếu các quy tắc đóng hồ sơ và xử lý đồng thời. |

---

## 13. Change Log (Lịch sử Cập nhật)

| Phiên bản | Ngày | Người cập nhật | Nội dung thay đổi | Trạng thái |
|---|---|---|---|---|
| v0.1 | 27/12/2026 | Nguyễn Huỳnh Thiên Phúc | Khởi tạo tài liệu SIG-BR-02: phạm vi, stakeholder, luồng nghiệp vụ, Business Rules, ngoại lệ, RTM và danh mục Pending ban đầu. | Draft – Chờ review |
| v0.2 | 29/12/2026 | Nguyễn Huỳnh Thiên Phúc | Cập nhật theo feedback review và baseline PMP-56 v0.6; làm rõ OTP người bên ngoài, quy tắc từ chối, tham số OTP, phụ thuộc PMP-17/19/34/37; đồng bộ Business Rules, RTM và Pending. | Revised Draft for Review |
| v0.3 | 29/12/2026 | Nguyễn Huỳnh Thiên Phúc | Chuyển đối chiếu sang PMP-56 v0.7; làm rõ UR-02/PMP-23 và ranh giới các luồng; giữ PMP-20/PMP-23 ở trạng thái cần theo dõi, không tự xác nhận hoàn thành. | Revised Draft for Review |
| v0.4 | 29/12/2026 | Nguyễn Huỳnh Thiên Phúc | Đối chiếu bổ sung PMP-35 và PMP-37; sửa mô tả OTP, thời hạn, token, chống trùng, xung đột và sơ đồ nghiệp vụ. | Revised Draft for Review |
| v0.5 | 31/12/2026 | Nguyễn Huỳnh Thiên Phúc | Làm rõ phạm vi sử dụng lại kết quả xác minh, quyền xem theo lượt/phiên bản, trạng thái Pending và cập nhật tham chiếu phụ thuộc. | Revised Draft for Review |
| **v0.6** | **01/01/2027** | **Nguyễn Huỳnh Thiên Phúc** | **Đối chiếu PMP-56 v0.7, PMP-37 v0.7 và PMP-23 v0.3; sửa BRR-15 theo đúng Register, chuyển quy tắc lý do từ chối sang tham chiếu chéo BRR-25/DEC-06; làm rõ OTP khi từ chối, giới hạn thời hạn lời mời theo hạn hồ sơ, cập nhật RTM/phụ thuộc và gom toàn bộ lịch sử vào một bảng duy nhất.** | **Revised Draft for Review** |
| **v0.7** | **02/01/2027** | **Nguyễn Huỳnh Thiên Phúc** | **Cập nhật trạng thái tham chiếu PMP-20 theo bản v1.4 tại PR #50; ghi rõ PR đang chờ review/merge và đồng bộ bảng phụ thuộc, nguyên tắc xử lý phụ thuộc, checklist và danh mục tài liệu tham chiếu.** | **Revised Draft for Review** |

> Lịch sử phiên bản được trình bày trong một bảng duy nhất. Các mô tả trạng thái ở Change Log phản ánh trạng thái tài liệu tại thời điểm cập nhật, không phải xác nhận nghiệm thu, merge hoặc kiểm thử runtime.
