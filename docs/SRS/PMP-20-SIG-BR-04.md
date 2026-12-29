# PMP-20 – SIG-BR-04: Quy tắc nghiệp vụ và điều kiện đóng hồ sơ ký (Từ chối, Hết hạn, Thu hồi)

| Thuộc tính | Nội dung |
|---|---|
| **Mã nhiệm vụ** | PMP-20 |
| **Tên nhiệm vụ** | Quy tắc nghiệp vụ và điều kiện đóng hồ sơ từ chối, hết hạn, thu hồi |
| **Dự án** | Odoo 19 – Sign ERP – CNPM 2026 |
| **Sprint** | Sprint 2 |
| **Chủ thể thực hiện (Owner)** | Nguyễn Thiên Phúc (MF-05 / BR-04) |
| **Người rà soát (Reviewer)** | Nguyễn Quốc Tuấn (Tác giả đặc tả PMP-37 / PR #29) |
| **Thành viên tích hợp** | Trần Đình Thành (Leader) |
| **Jira Issue** | Jira PMP-20 |
| **Yêu cầu nghiệp vụ (BR)** | `SIG-BR-04` |
| **Đặc tả User Requirement** | `SIG-UR-05` (Đối chiếu trực tiếp PMP-37 v0.6 / PR #29) |
| **Yêu cầu chức năng (FR)** | `SIG-FR-05` |
| **Luồng chính (Main Flow)** | `SIG-MF-05` |
| **Đặc tả chi tiết (System RQ)** | `SIG-RQ-CORE-05` (REQUIREMENTS.md mục 3–6, 12) |
| **Tiêu chí chấp nhận (AC)** | `SIG-AC-05` |
| **Baseline nghiệp vụ** | PMP-56 v0.5/v0.6 (DEC-01 đến DEC-13, BRR-25 đến BRR-32) |
| **Nền tảng kỹ thuật** | Odoo 19 Community (`erp_sign_student`) |
| **Phiên bản tài liệu** | v1.0 – Đồng bộ 100% với PMP-37 (v0.6) và PMP-56 (v0.6) |
| **Ngày cập nhật** | 29/12/2026 |
| **Trạng thái** | Ready for PR & Review |

---

## 1. Mục tiêu công việc

Tài liệu này xác định các **Quy tắc Nghiệp vụ (Business Rules - SIG-BR-04)** và điều kiện kỹ thuật để **đóng đúng các hồ sơ trình ký không còn có thể tiếp tục ký** (do Từ chối, Hết hạn, hoặc Thu hồi), với các mục tiêu cốt lõi:

1. **Bảo toàn bằng chứng và lịch sử:** Tuyệt đối không xóa, không sửa, không ghi đè bất kỳ bản ghi hoặc sự kiện nghiệp vụ nào đã phát sinh. Các lượt ký đã hoàn tất (`Signed`) phải được giữ nguyên giá trị bằng chứng.
2. **Chặn truy cập không hợp lệ:** Ngăn chặn tuyệt đối các lượt ký chưa hoàn thành (`Waiting`, `Ready`), vô hiệu hóa token/lời mời cũ, không cho phép tiếp tục thực hiện thao tác khi hồ sơ đã chuyển sang trạng thái kết thúc.
3. **Phân định rõ trách nhiệm và tác nhân:** Xác định chính xác người có thẩm quyền, điều kiện kích hoạt, bắt buộc nhập lý do đóng hồ sơ, và phân định rõ ranh giới quyền hạn giữa `Requester`, `Signer`, `Manager`, `Administrator` và tác vụ tự động `System`.
4. **Đồng bộ tuyệt đối với PMP-37 & PMP-56:** Đảm bảo toàn bộ ma trận RTM, quy định thời hạn 7/30 ngày/5 phút, và nguyên tắc phân xử xung đột đồng thời (*First-Valid-Commit*) khớp 100% với bản đặc tả PMP-37 (PR #29 của Nguyễn Quốc Tuấn) và Baseline PMP-56 v0.6.

---

## 2. Phạm vi và ranh giới nghiệp vụ

### 2.1. Trong phạm vi (In-Scope)
- **Ba tình huống đóng hồ sơ:** Reject (Từ chối), Expire (Hết hạn), Revoke (Thu hồi).
- **Phân định quyền hạn:** Kiểm soát phân quyền dựa trên ma trận DEC-08 ở phía Máy chủ (Server-side Enforcement qua ACL, Record Rules, RPC/API validation).
- **Quản lý hiệu lực lời mời, Token & OTP:** Quy tắc phân biệt độc lập 3 loại thời hạn (Lời mời 7 ngày, Hồ sơ 30 ngày, OTP 5 phút theo DEC-04), cơ chế vô hiệu hóa token cũ khi cấp token mới (DEC-05), giới hạn thử OTP (5 lần sai, resend cách nhau >= 60s).
- **Bảo tồn chứng cứ & Audit Log:** Ghi nối tiếp lịch sử append-only (DEC-07), lưu mã hash SHA-256 snapshot tài liệu và timestamp UTC.
- **Xử lý xung đột đồng thời (Race Condition):** Áp dụng quy tắc giao dịch hợp lệ commit đầu tiên (*First-Valid-Commit* theo DEC-09), thiết kế bảo vệ bằng Database Transaction, Record Locking / Version Check và Idempotency Key.
- **Ma trận truy vết đầy đủ 7 tầng (RTM):** Kết nối từ `SIG-BR-04` -> `DEC/BRR` -> `SIG-UR-05` -> `SIG-FR-05` -> `SIG-MF-05` -> `SIG-RQ-CORE-05` -> `SIG-AC-05`.

### 2.2. Ngoài phạm vi (Out-of-Scope)
- **Không lập trình mã nguồn:** Không trực tiếp viết mã Python/Odoo (Cron job, Transaction DB, UI custom widget) trong nhiệm vụ đặc tả này.
- **Không sửa/xóa hồ sơ Completed:** Hồ sơ đã ở trạng thái `Completed` là bất biến (Immutable), không được phép thu hồi, chỉnh sửa hay xóa.
- **Không có luồng phê duyệt Revoke mặc định:** PoC áp dụng Revoke trực tiếp bởi Requester hoặc Manager đủ quyền, không xây dựng quy trình phê duyệt Revoke đa cấp.
- **Không gọi Ký ảnh OTP là Chữ ký số:** Tuân thủ DEC-01, DEC-10, khẳng định rõ đây là phương thức Ký ảnh xác thực OTP qua SMS/Email, không tuyên bố giá trị chữ ký số pháp lý chuyên dùng.
- **Không cho phép AI quyết định:** AI (AI-01/AI-02) không có thẩm quyền tự động Từ chối, Thu hồi, Hết hạn hoặc thay đổi trạng thái hồ sơ (DEC-12, DEC-13).

---

## 3. Căn cứ và tài liệu tham chiếu

1. **Odoo/Sign/REQUIREMENTS.md:** Mục 3–6, 12 (`SIG-RQ-CORE-05` - Quy tắc xử lý từ chối, thu hồi và hết hạn hồ sơ).
2. **PMP-56 Business Policy Gate G0 (v0.5/v0.6):** 
   - **BRR-25 đến BRR-29:** Quy tắc nghiệp vụ dừng luồng ký, lý do và bảo toàn bằng chứng.
   - **BRR-30 đến BRR-32:** Quy tắc xử lý hết hạn, vô hiệu token và phân xử giao dịch đồng thời.
   - **Decision Log DEC-01 đến DEC-13:** 13 quyết định chính sách đã `Adopted for PoC`.
3. **PMP-37 – SIG-UR-05 (PR #29 bởi Nguyễn Quốc Tuấn):** Bản đặc tả User Requirement v0.6 làm baseline trực tiếp cho các luồng Main Flow (`SIG-MF-05`), Alternative/Exception Flow, và Ma trận AC (`SIG-AC-05`).
4. **PMP-40 (Fit-Gap Analysis):** Ranh giới tùy biến Addon `erp_sign_student` trên Odoo 19 Community.

---

## 4. Phân tích 3 Tình huống Đóng Hồ sơ Nghiệp vụ

| Tiêu chí đối chiếu | Reject (Từ chối) | Expire (Hết hạn) | Revoke (Thu hồi) |
|---|---|---|---|
| **Bản chất nghiệp vụ** | Người ký chủ động bác bỏ yêu cầu trình ký | Hệ thống tự động kết thúc khi vượt quá thời gian cho phép | Người tạo/Quản lý chủ động hủy hồ sơ chưa hoàn tất |
| **Tác nhân khởi phát** | `Signer` (đúng lượt `Ready`) | `System` (Tác vụ kiểm tra thời hạn tự động) | `Requester` (người tạo) hoặc `Manager` (được phân quyền) |
| **Điều kiện kích hoạt** | Hồ sơ `Sent`/`Signing`, lượt ký `Ready`, Token/OTP hợp lệ | Vượt quá 30 ngày (hồ sơ) hoặc 7 ngày (lời mời) tính từ lúc phát hành | Hồ sơ ở trạng thái `Draft`, `Sent` hoặc `Signing` (Chưa `Completed`) |
| **Bắt buộc nhập lý do** | **CÓ** (Bắt buộc Signer nhập lý do từ chối) | **KHÔNG** (Hệ thống ghi nhận lý do hệ thống: `System Timeout`) | **CÓ** (Bắt buộc Requester/Manager nhập lý do thu hồi) |
| **Xử lý lượt đã ký (`Signed`)** | Không có (xảy ra ngay tại lượt đang thực hiện) | Bảo toàn 100%, không thay đổi dữ liệu lượt đã ký | Bảo toàn 100%, giữ nguyên các lượt đã `Signed` trước đó |
| **Xử lý lượt chưa ký (`Waiting`/`Ready`)** | Chặn toàn bộ, chuyển trạng thái luồng sang `Rejected` | Chặn toàn bộ, chuyển trạng thái lượt chưa ký sang `Expired` | Chặn toàn bộ, chuyển các lượt chưa ký sang `Revoked` |
| **Xử lý Token & Lời mời** | Vô hiệu hóa ngay lập tức toàn bộ Token/Lời mời của hồ sơ | Vô hiệu hóa ngay lập tức toàn bộ Token/Lời mời | Vô hiệu hóa ngay lập tức toàn bộ Token/Lời mời |
| **Trạng thái đích của Hồ sơ** | `Rejected` | `Expired` | `Revoked` |

---

## 5. Ma trận Phân quyền và Kiểm soát Máy chủ (DEC-08)

### 5.1. Ma trận phân quyền thao tác (Server-side Matrix)

| Thao tác / Quyền hạn | Requester (Người tạo) | Signer (Người ký) | Manager (Quản lý) | Administrator (Quản trị hệ thống) |
|---|---|---|---|---|
| **Từ chối lượt ký (`Reject`)** | Không | **Có** (chỉ lượt được phân công và đang `Ready`) | Không ký/từ chối thay | Không ký/từ chối thay |
| **Thu hồi hồ sơ (`Revoke`)** | **Có** (nếu là chủ hồ sơ, trạng thái chưa `Completed`) | Không | **Có** (nếu thuộc phạm vi quản lý công ty/phân công) | Không mặc nhiên (Phải được cấp quyền nghiệp vụ cụ thể) |
| **Xem lịch sử & Chứng cứ** | Có (hồ sơ do mình tạo) | Có (phạm vi lượt ký được giao) | Có (phạm vi công ty/phân công) | Có (quyền audit kỹ thuật) |
| **Ký/Từ chối thay người khác** | **TUYỆT ĐỐI KHÔNG** | **TUYỆT ĐỐI KHÔNG** | **TUYỆT ĐỐI KHÔNG** | **TUYỆT ĐỐI KHÔNG** |

### 5.2. Nguyên tắc kiểm soát bảo mật Server-side (`SEC-05`)
- **Phân quyền tại Backend:** Mọi yêu cầu API/RPC, tải file, xuất báo cáo phải qua kiểm tra ACL và Record Rules của Odoo ORM. Ẩn nút trên UI không được coi là biện pháp bảo mật.
- **Không cho phép Administrator can thiệp trái phép:** Tài khoản Admin chỉ quản trị hạ tầng/cấu hình, không có quyền đại diện Signer để ký hoặc từ chối hồ sơ.

---

## 6. Chính sách Quản lý Thời hạn, Token & OTP (DEC-04, DEC-05)

### 6.1. Quy định 3 Loại thời hạn độc lập (DEC-04)

```
+-----------------------------------------------------------------------+
| HỒ SƠ KÝ (Document Lifecycle): 30 Ngày kể từ khi phát hành            |
|  +-----------------------------------------------------------------+  |
|  | LỜI MỜI KÝ (Invitation Lifetime): 7 Ngày mặc định               |  |
|  |  +-----------------------------------------------------------+  |  |
|  |  | OTP (Verification Code): 5 Phút hiệu lực                   |  |  |
|  |  +-----------------------------------------------------------+  |  |
|  +-----------------------------------------------------------------+  |
+-----------------------------------------------------------------------+
```

1. **Thời hạn Lời mời (Invitation Timeout - 7 ngày):** Hết 7 ngày mà chưa ký, lời mời bị vô hiệu. Người tạo có thể phát hành lại lời mời. *Hết hạn lời mời KHÔNG tự động chuyển trạng thái Hồ sơ thành Expired.*
2. **Thời hạn Hồ sơ ký (Document Timeout - 30 ngày):** Hết 30 ngày kể từ ngày phát hành mà hồ sơ chưa `Completed`, Hệ thống tự động chuyển hồ sơ sang `Expired`.
3. **Thời hạn Mã OTP (OTP Lifetime - 5 phút):** Mỗi mã OTP SMS/Email chỉ có hiệu lực 5 phút. Hết 5 phút phải xin mã mới. *Hết hạn OTP KHÔNG làm hết hạn lời mời hay hồ sơ.*

### 6.2. Quy tắc Quản lý Token & OTP
- **Cấp lại lời mời (DEC-05):** Khi Requester phát hành lại lời mời, Token cũ **bắt buộc phải bị vô hiệu hóa ngay lập tức**. Token mới được sinh ra và gắn duy nhất với lượt ký đó.
- **Ràng buộc OTP (DEC-02, DEC-04):** Tối đa 5 lần nhập sai OTP. Khoảng cách giữa 2 lần yêu cầu gửi lại OTP tối thiểu là 60 giây. Không lưu vết mã OTP dạng thô trong Log.

---

## 7. Quy tắc Phân xử Xung đột Đồng thời (Race Condition - DEC-09)

### 7.1. Nguyên tắc *First-Valid-Commit*
Khi xuất hiện hai thao tác diễn ra đồng thời trên cùng một hồ sơ (Ví dụ: Signer bấm **Ký** cùng lúc Requester bấm **Thu hồi**, hoặc Cron job chuyển **Hết hạn** đúng lúc Signer bấm **Từ chối**):

> **NGUYÊN TẮC:** Giao dịch nào hoàn thành hợp lệ và được Cơ sở dữ liệu COMMIT ĐẦU TIÊN sẽ quyết định trạng thái cuối cùng của hệ thống. Giao dịch đến sau phải bị từ chối và Rollback.

### 7.2. Các kịch bản xử lý cạnh tranh cụ thể

| Thao tác A (Đến trước & Commit) | Thao tác B (Đến sau) | Trạng thái cuối cùng | Kết quả xử lý cho Thao tác B |
|---|---|---|---|
| **Signer A Ký thành công** (Lượt cuối -> `Completed`) | **Requester bấm Revoke** | `Completed` | Thao tác Revoke bị **CHẶN**. Báo lỗi: *"Hồ sơ đã hoàn tất, không thể thu hồi."* |
| **Requester Revoke thành công** (`Revoked`) | **Signer A bấm Ký** | `Revoked` | Thao tác Ký bị **CHẶN**. Báo lỗi: *"Hồ sơ đã bị thu hồi bởi người khởi tạo."* |
| **System chuyển Expired** (`Expired`) | **Signer A bấm Ký** | `Expired` | Thao tác Ký bị **CHẶN**. Báo lỗi: *"Hồ sơ đã hết thời hạn hiệu lực."* |
| **Signer A Ký thành công** (Lượt 1/2 -> `Signing`) | **Requester bấm Revoke** | `Revoked` | Revoke **THÀNH CÔNG**. Lượt 1 (`Signed`) được bảo toàn chứng cứ, Lượt 2 (`Waiting`) bị chặn. |

### 7.3. Giải pháp Kỹ thuật Bắt buộc
- **Database Transaction & Pessimistic/Optimistic Locking:** Sử dụng Record Locking hoặc Version Check trong Odoo ORM để khóa bản ghi hồ sơ trong quá trình xử lý giao dịch.
- **Idempotency Key:** Mọi yêu cầu gửi từ Client hoặc Webhook/Callback phải kèm Idempotency Key để chống lặp lại sự kiện giao dịch.

---

## 8. Requirements Traceability Matrix – RTM 7 Tầng

Ma trận truy vết bảo đảm 100% tính liên tục và khả năng kiểm thử từ Quy tắc nghiệp vụ đến Tiêu chí chấp nhận:

| Layer 1: Business Rule (BRR) | Layer 2: Decision Baseline (DEC) | Layer 3: User RQ (SIG-UR-05) | Layer 4: Functional RQ (SIG-FR-05) | Layer 5: Main/Alt Flow (SIG-MF-05) | Layer 6: System RQ (SIG-RQ-CORE-05) | Layer 7: Acceptance Criteria (SIG-AC-05) |
|---|---|---|---|---|---|---|
| **BRR-05-01, 02** (Quyền Reject & Lý do) | DEC-02, DEC-07 | UR-05 Mục 7.1 | FR-05-01, FR-05-02 | MF-05 Step 5–10 | RQ-CORE-05.1 | `AC-05-01` đến `AC-05-08` |
| **BRR-05-03, 04** (Thời hạn 7 ngày / 30 ngày) | DEC-04 | UR-05 Mục 10.1 | FR-05-03, FR-05-04 | MF-05 Step 1–3 | RQ-CORE-05.2 | `AC-05-09`, `AC-05-10`, `AC-05-14..18` |
| **BRR-05-05, 06** (OTP 5 phút, 5 lần sai, 60s) | DEC-02, DEC-04 | UR-05 Mục 10.3 | FR-05-05, FR-05-06 | EX-05-13, EX-05-14 | RQ-CORE-05.3 | `AC-05-11` đến `AC-05-13` |
| **BRR-05-07** (Vô hiệu Token cũ) | DEC-05 | UR-05 Mục 10.2 | FR-05-07, FR-05-15 | AF-05-07, EX-05-10 | RQ-CORE-05.4 | `AC-05-28`, `AC-05-32`, `AC-05-33` |
| **BRR-05-08..10** (Quyền Revoke & Lý do) | DEC-06, DEC-08 | UR-05 Mục 7.3 | FR-05-08..10 | MF-05 Step 1–10 | RQ-CORE-05.5 | `AC-05-20` đến `AC-05-25`, `AC-05-29` |
| **BRR-05-11, 12** (Bảo toàn lượt đã ký, Khóa Completed) | DEC-06, DEC-07 | UR-05 Mục 4.3, 12.1 | FR-05-11..13, FR-05-21 | AF-05-05, AF-05-06 | RQ-CORE-05.6 | `AC-05-26`, `AC-05-27`, `AC-05-31` |
| **BRR-05-13** (Ký tuần tự Baseline) | DEC-03 | UR-05 Mục 5.2 | FR-05-19 | UR-05 Section 5.3 | RQ-CORE-05.7 | `AC-05-19` |
| **BRR-05-14** (Server-side Enforcement) | DEC-08 | UR-05 Mục 12.4 | FR-05-18 | EX-05-01 | RQ-CORE-05.8 | `AC-05-34`, `AC-05-35` |
| **BRR-05-15, 16** (Race Condition & Transaction) | DEC-09 | UR-05 Mục 13.2 | FR-05-16, FR-05-17 | EX-05-06, EX-05-08 | RQ-CORE-05.9 | `AC-05-36`, `AC-05-37`, `AC-05-39` |
| **BRR-05-17** (Append-only Audit Trail) | DEC-07 | UR-05 Mục 13.1 | FR-05-14 | EX-05-07 | RQ-CORE-05.10 | `AC-05-38` |
| **BRR-05-18, 19** (Ký ảnh OTP / Không xưng Chữ ký số) | DEC-01, DEC-10 | UR-05 Mục 11.1, 11.2 | FR-05-22 | Section 11.2 | RQ-CORE-05.11 | `AC-05-41` |
| **BRR-05-20** (Cấm AI tự đổi trạng thái) | DEC-12, DEC-13 | UR-05 Mục 11.3 | FR-05-24 | Section 11.3 | RQ-CORE-05.12 | `AC-05-42` |

---

## 9. Danh mục Tiêu chí Chấp nhận Nghiệm thu (Acceptance Criteria Summary)

- **`AC-05-01` đến `AC-05-08` (Reject):** Chỉ Signer đúng lượt mới được từ chối; bắt buộc có lý do; hệ thống vô hiệu lời mời ngay sau khi Reject thành công; gửi thông báo cho các bên.
- **`AC-05-09` đến `AC-05-18` (Expire):** Đúng thời hạn 7 ngày/30 ngày/5 phút; lời mời hết hạn không tự làm đổi trạng thái hồ sơ; hồ sơ Completed tuyệt đối không chuyển Expired.
- **`AC-05-20` đến `AC-05-31` (Revoke):** Bắt buộc nhập lý do; giữ nguyên 100% dữ liệu các lượt đã `Signed`; chặn đứng toàn bộ các lượt chưa ký; không Revoke hồ sơ `Completed`.
- **`AC-05-32` đến `AC-05-35` (Security & Token):** Vô hiệu Token cũ khi re-invite; kiểm tra phân quyền ACL/Record Rules hoàn toàn ở máy chủ (Server-side).
- **`AC-05-36` đến `AC-05-39` (Concurrency & Audit):** Áp dụng chuẩn nguyên tắc *First-Valid-Commit*; ghi nối tiếp Audit Trail (Append-only), không sửa xóa quá khứ.

---

## 10. Quy trình và Hướng dẫn Nộp Báo cáo / Pull Request (Git & Jira Workflow)

### 10.1. Cấu trúc thư mục & Tên tệp lưu trữ
- **Tài liệu Markdown đặc tả:** `docs/SRS/PMP-20-SIG-BR-04.md`
- **Sơ đồ kiến trúc Draw.io:** `docs/SRS/diagrams/PMP-20-SIG-BR-04-Diagram.drawio`

### 10.2. Lệnh Git Commit & Push chuẩn tiếng Anh (Conventional Commits)
```bash
# 1. Chuyển sang nhánh tính năng PMP-20
git checkout -b feature/pmp-20-sig-br-04-closure-policy

# 2. Thêm các tệp tài liệu và sơ đồ
git add docs/SRS/PMP-20-SIG-BR-04.md docs/SRS/diagrams/PMP-20-SIG-BR-04-Diagram.drawio

# 3. Tạo commit với thông điệp chuẩn tiếng Anh
git commit -m "docs(pmp-20): add business rules and closure condition spec for SIG-BR-04"

# 4. Đẩy nhánh lên GitHub repository
git push origin feature/pmp-20-sig-br-04-closure-policy
```

### 10.3. Tiêu đề Pull Request & Cập nhật Jira
- **Tiêu đề PR (PR Title):** `[PMP-20] Business Rules & Document Closure Policy Specification (SIG-BR-04)`
- **Reviewer:** Assign `@Tuấn` (Nguyễn Quốc Tuấn) và tag Leader `@Trần Đình Thành`.
- **Cập nhật Jira Ticket PMP-20:** Dán đường dẫn PR, đính kèm tên tệp `PMP-20-SIG-BR-04.md` phiên bản `v1.0`, và chuyển trạng thái ticket sang **In Review** (hoặc **Done** sau khi được Tuấn Approve).

---

## 11. Bảng Lịch sử Thay đổi (Change Log)

| Phiên bản | Ngày | Người thực hiện | Nội dung cập nhật | Trạng thái |
|---|---|---|---|---|
| **v0.1** | 20/12/2026 | Nguyễn Thiên Phúc | Khởi tạo bản thảo quy tắc đóng hồ sơ từ chối, hết hạn và thu hồi. | Draft |
| **v0.5** | 25/12/2026 | Nguyễn Thiên Phúc | Cập nhật baseline PMP-56 v0.5: bổ sung thời hạn 7/30 ngày/5 phút, ma trận DEC-08, nguyên tắc DEC-09. | In Review |
| **v1.0** | 29/12/2026 | Nguyễn Thiên Phúc | **Hoàn thiện bản chuẩn hóa cuối cùng:** Đồng bộ 100% với đặc tả PMP-37 v0.6 (PR #29 của Nguyễn Quốc Tuấn) & Baseline PMP-56 v0.6; hoàn thiện Ma trận RTM 7 tầng và sơ đồ Draw.io. | **Ready for Approval** |
