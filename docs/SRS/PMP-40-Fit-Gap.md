# PMP-40 — Khảo sát Fit-Gap Odoo 19 Community cho nghiệp vụ Sign

| Mục | Nội dung |
|---|---|
| Task / Jira | PMP-40 (mục cha PMP-29 SIG-POC-01) |
| Dự án | Sign ERP — CNPM 2026 |
| Người thực hiện / Reviewer | Nguyễn Quốc Tuấn / Trần Đình Thành |
| Nền tảng | Odoo 19.0 Community, PostgreSQL 15, Docker Compose (PMP-50) |
| Addon của nhóm | `custom_addons/erp_sign_student` (kế hoạch: `depends = base, mail`) |
| Model đề xuất | `erp.sign.review` — đề xuất, chưa chốt thiết kế |
| Module tham khảo | OCA `sign_oca`, nhánh 19.0 (bên thứ ba, chưa quyết định dùng) |
| Phiên bản tài liệu | **v0.4 — Preliminary (đã kiểm chứng một phần)** |
| Ngày cập nhật | 20/12/2026 |
| Branch | `PMP-40-fit-gap` |

> **Trạng thái minh chứng.** Kết luận trong tài liệu này dựa trên (a) tài liệu yêu cầu của nhóm, (b) đọc source Odoo 19.0 / OCA `sign_oca` 19.0 và (c) **kết quả chạy thật trên instance Docker của nhóm ngày 19/12/2026 (Mục 9)**. Trong 10 thí nghiệm: E1–E4 có kết quả đầy đủ cho phạm vi đã nêu; E5–E10 mới chạy **một phần** (Mục 9 ghi rõ phần đã chạy và phần chưa chạy). Phần đọc source về hành vi của `sign_oca` (Mục 6) **chưa được kiểm chứng bằng chạy thật** và vẫn là Preliminary. Không ghi Pass khi chưa chạy.

## 1. Mục tiêu và phạm vi

Đánh giá mức đáp ứng của Odoo 19 Community đối với 7 luồng Sign (5 nghiệp vụ + 2 AI) và hợp đồng RQ-CORE-01..05, AI-01/02-RQ-01..10, để nhóm quyết định phần nào dùng sẵn, tùy biến, tích hợp, tự huấn luyện hay còn thiếu.

Không thuộc phạm vi: xây addon hoàn chỉnh (PMP-41..44), huấn luyện AI, kết luận pháp lý về chữ ký số. Tài liệu này không tuyên bố chữ ký tạo trong hệ thống có giá trị pháp lý; bản tự xây chỉ là quy trình review/tuyến ký nội bộ khi chưa có cơ chế chứng minh chữ ký và chứng cứ hợp lệ (REQUIREMENTS, mục đầu).

## 2. Nguồn và mức tin cậy

| Ký hiệu | Nguồn | Mức tin cậy |
|---|---|---|
| [YC] | Sign/REQUIREMENTS.md, CUSTOMIZATION.md, EXAMPLES.md, bàn giao Sprint 2, Project Context | Yêu cầu gốc của nhóm |
| [SRC-ODOO] | Source `odoo/odoo` nhánh 19.0 (đọc file, ví dụ `ir_attachment.py`) | Đọc source, chưa chạy |
| [SRC-OCA] | Source `OCA/sign` nhánh 19.0, module `sign_oca` (manifest, models, controller, security, readme) | Đọc source, chưa chạy |
| [DOC-E] | Tài liệu Odoo 19 "Sign" (Enterprise) và Odoo 18 Sign | Chỉ tham khảo hành vi, không phải bằng chứng cho Community 19 |
| [RUN] | Kết quả chạy trên Docker của nhóm (ảnh trong `docs/SRS/images/PMP-40/`) | Mục 9 — **E1–E4 đầy đủ, E5–E10 một phần** |

## 3. Phân loại

| Nhãn | Ý nghĩa |
|---|---|
| Native | Có trong Odoo 19 Community (core) |
| OCA | Có trong module cộng đồng; không phải core, cần duyệt dependency/license |
| Custom | Phải viết trong `erp_sign_student` |
| Integration | Cần phân hệ/dịch vụ ngoài (Documents, Employees, Sales, Purchase, provider ký) |
| AI | Phải do sinh viên tự train/fine-tune, chạy nội bộ |
| Gap | Chưa có phương án đáp ứng |
| Pending | Phụ thuộc chính sách G0 hoặc chưa kiểm chứng |

Một yêu cầu có thể mang nhiều nhãn. Module có tính năng "tương tự" không đồng nghĩa đạt Acceptance Criteria của nhóm.

## 4. Kết luận cấp cao

| # | Câu hỏi | Kết luận | Mức tin cậy |
|---|---|---|---|
| K1 | Có App Sign native trong Community? | **Không có trên instance của nhóm.** Module `sign` có bản ghi nhưng ở trạng thái `uninstallable`, license `OEEL-1` (module Enterprise); `ir.model` không có model nào chứa "sign" trước khi cài `sign_oca`. Odoo Sign chính thức là tài liệu Enterprise [DOC-E], không dùng làm bằng chứng | **[RUN] E2** |
| K2 | Có phương án ký sẵn cho Community? | OCA `sign_oca` 19.0 **cài được và đang ở trạng thái `installed`** (version `19.0.1.0.1`, AGPL-3) trên instance [RUN E7]. Chức năng thực tế mới chỉ kiểm chứng ở mức tạo Sign Request + upload PDF (E9 một phần) | [RUN] một phần |
| K3 | Dùng `sign_oca` có phù hợp dependency nhóm? | Manifest và DB xác nhận `depends = ['portal']`; module `portal` đã `installed` (LGPL-3) trong E2, nên dependency thêm thực tế chỉ là `portal`. License **AGPL-3** (nhóm dự kiến LGPL-3) → cần Leader/G0 duyệt (P-01) | **[RUN] E2, E7** + chính sách Pending |
| K4 | Hash tài liệu | `ir.attachment.checksum` là **SHA-1** (40 ký tự hex, đổi khi đổi nội dung; trùng `sha1sum` của nội dung thử) [RUN E4]. `sign_oca` dùng SHA-1 cho hash PDF cuối: chỉ mới đọc source. EXAMPLES dùng SHA-256 → cần Custom | **[RUN] E4** (phần attachment); [SRC-OCA] (phần `sign_oca`) |
| K5 | 5 CORE đáp ứng bởi OCA? | Một phần. Phần ký/portal/bằng chứng cơ bản có; thiếu từ chối/hết hạn, thứ tự ký, chống trùng/race, version-lock (Mục 6). **Chưa kiểm chứng bằng chạy**: E9 mới tạo được request, chưa ký qua portal | [SRC-OCA], chưa chạy |
| K6 | Hai AI | Không có sẵn; AI + Custom (Mục 7) | [YC] |
| K7 | Quyết định kiến trúc | Chưa chốt. Hai phương án: (A) kế thừa `sign_oca` + Custom; (B) tự xây `erp.sign.review`. Chốt ở G0 sau khi hoàn tất E8–E10 (hiện mới chạy một phần) | Pending |

## 5. Khảo sát năng lực nền tảng Odoo 19 Community

| # | Năng lực | Đối tượng Odoo | Nhận định | Nhãn | Nguồn / kiểm chứng |
|---|---|---|---|---|---|
| N1 | ORM, field, constraint, transaction | `models.Model`, `@api.constrains`, SQL constraint | Native; transaction do framework quản lý, không tự commit. Rollback đã kiểm ở mức PostgreSQL (BEGIN/ROLLBACK); chưa kiểm ở mức ORM `TransactionCase` | Native | [YC] mục 8, 14; **E10 (một phần)** |
| N2 | Lưu file | `ir.attachment` | Native; có trường `checksum` = SHA-1, tự cập nhật khi ghi lại `datas` | Native (+Custom cho SHA-256) | [SRC-ODOO]; **[RUN] E4** |
| N3 | Thông báo, lịch sử | `mail.thread`, `mail.activity.mixin`, `mail.template` | Native; `tracking=True` ghi **tên field, giá trị cũ, giá trị mới** vào `mail.tracking.value` gắn `mail.message`. Chưa kiểm actor trong output, và **không có trường "lý do"** → cần Custom cho yêu cầu truy vết | Native + Custom | [YC] mục 8; **[RUN] E5 (một phần)** |
| N4 | Phân quyền | `res.groups`, `ir.model.access`, `ir.rule`, đa công ty | Native; user không thuộc nhóm bị `AccessError` ở mức ORM. Cần group riêng `erp_sign_student.group_student`, ACL/rule cho model mới; kiểm tra cả RPC, export, download, job | Native + Custom | [YC] CUSTOMIZATION mục 3; **[RUN] E6 (một phần)** |
| N5 | Truy cập qua link | `portal`, `access_token` (`portal.mixin`) | `sign_oca` dùng `portal.mixin`; `portal` đã `installed` | Native (module portal) + Custom | [SRC-OCA]; **[RUN] E2, E7** |
| N6 | Tác vụ nền | `ir.cron` | Native; instance có 19 scheduled actions. Chưa tạo/chạy cron thử. `queue_job` (OCA) **không có** trên instance | Native / OCA | [YC] EXAMPLES; **[RUN] E2, E8 (một phần)** |
| N7 | Giao diện | View form/list/search, kế thừa view | Native | Native | — |
| N8 | Sinh/chèn PDF | Thư viện Python trong image | `reportlab` **4.1.0** có trong image; `sign_oca` cài thành công. Chưa kiểm `pypdf`/`PyPDF2` | Native (thư viện có sẵn) | [SRC-OCA]; **[RUN] E3, E7** |
| N9 | Khóa chống race | Row lock PostgreSQL qua ORM/SQL | Odoo không tự cung cấp quy tắc nghiệp vụ; phải viết. **Chưa chạy thử đồng thời** | Custom | [YC] CORE-05; E10 (chưa chạy phần race) |
| N10 | Idempotency | Unique constraint + business key | Phải viết | Custom | [YC] CORE-03/04 |
| N11 | Audit append-only | Model log chỉ ghi thêm | `mail` chưa đủ; `sign_oca` có model `sign.oca.request.log` (xác nhận tồn tại ở E7) nhưng chưa xác minh bất biến | Custom | [SRC-OCA]; **[RUN] 
E7** |

### 5.1. Đối chiếu XML ID và định danh kỹ thuật

Tên model kỹ thuật, tên nhóm quyền và XML ID là các loại định danh
khác nhau. Không suy ra XML ID chỉ từ tên model, tên nhóm hoặc tên
hiển thị trên giao diện.

Bảng dưới đây ghi nhận các đối tượng nền tảng đã được đề cập trong
khảo sát. XML ID chỉ được điền khi đã đối chiếu được với source hoặc
External ID trên instance.

| Đối tượng | Định danh kỹ thuật | XML ID | Nguồn xác minh | Trạng thái |
|---|---|---|---|---|
| Attachment | `ir.attachment` | Pending | Odoo 19.0 – chưa đối chiếu External ID | Pending |
| Mail Thread | `mail.thread` | Pending | Odoo 19.0 – chưa đối chiếu External ID | Pending |
| Mail Activity Mixin | `mail.activity.mixin` | Pending | Odoo 19.0 – chưa đối chiếu External ID | Pending |
| Portal Mixin | `portal.mixin` | Pending | Module `portal` – chưa đối chiếu External ID | Pending |
| Scheduled Action | `ir.cron` | Pending | Odoo 19.0 – chưa đối chiếu External ID | Pending |

**Lưu ý:** Các giá trị ở cột Định danh kỹ thuật là tên model,
không phải XML ID. Việc các model tồn tại hoặc đã được sử dụng
trong thí nghiệm không chứng minh XML ID tương ứng.

Các XML ID chưa có nguồn xác minh được giữ Pending; không tự suy
đoán hoặc điền theo quy ước đặt tên.

## 6. Fit-Gap theo luồng nghiệp vụ (5 luồng đầu)

> Cột "OCA quan sát được" **chỉ dựa trên đọc source; chưa kiểm chứng bằng chạy**. E9 mới xác nhận tạo được Sign Request ở trạng thái Draft với file PDF đính kèm; chưa có template, người ký, gửi, ký qua portal, ký lại bằng token đã dùng hay đổi file.

### 6.1. SIG-MF-01 — Chuẩn bị hồ sơ và tuyến ký (FR-01, AC-01, CORE-01)

| Yêu cầu | OCA quan sát được [SRC-OCA] | Gap / việc Custom | Nhãn |
|---|---|---|---|
| Chọn tài liệu, người ký, vai trò | Template PDF, `sign.oca.role`, `sign.oca.field`, signer theo role; request liên kết bản ghi nguồn qua `record_ref` | Vai trò theo chính sách nhóm | OCA + Custom |
| Vị trí ký/trường | Cấu hình trường trên PDF (USAGE.md) | — | OCA |
| Checksum/version gắn tuyến ký | Có `current_hash` (SHA-1) trên request; không thấy khóa phiên bản | Model version tài liệu + SHA-256; vô hiệu yêu cầu cũ khi đổi file; không tự thêm signer | Custom |
| Thứ tự ký | Không thấy trường thứ tự; `is_allow_signature` chỉ kiểm tra chưa ký và đúng partner | Trường thứ tự, trạng thái lượt (Chưa đến lượt → Sẵn sàng → Đã ký/Từ chối) | Custom |
| Hạn ký | Không thấy trường hạn trong models | Trường hạn + kiểm tra | Custom |

### 6.2. SIG-MF-02 — Lời mời và xác minh (FR-02, AC-02, CORE-02)

| Yêu cầu | OCA quan sát được | Gap / việc Custom | Nhãn |
|---|---|---|---|
| Gửi lời mời/liên kết | Signer có `access_token`, URL `/sign_oca/document/<signer_id>/<token>` | — | OCA |
| Token có hạn | Không thấy hạn token | Hạn token, không log secret | Custom |
| Xác minh danh tính | ROADMAP nói OTP là hướng tương lai | Mức xác minh = Pending G0 (P-02) | Pending |
| Token đã dùng không ký lại | Controller kiểm `signed_on`; chưa kiểm chứng race | Kiểm thử E9 (phần ký lại **chưa chạy**), khóa dòng | OCA + Custom |
| Gửi lại không tạo signer trùng | Không thấy ràng buộc unique | Unique (request, partner, role) | Custom |
| Giới hạn thử xác minh | Không thấy | Giới hạn thử xác minh: Pending G0 (P-02; đối chiếu PEN-02/DEC-02) | Pending |

### 6.3. SIG-MF-03 — Xem và quyết định ký (FR-03, AC-03, CORE-03)

| Yêu cầu | OCA quan sát được | Gap / việc Custom | Nhãn |
|---|---|---|---|
| Xem đúng version | Controller trả nội dung request | Kiểm checksum trước ký | Custom |
| Trường bắt buộc | Có cấu hình trường; mức kiểm bắt buộc chưa xác minh | Validate ở server | OCA + Custom |
| Ghi quyết định, thời điểm | `signed_on`, `signature_hash`, log hành động | Bổ sung actor/lý do theo yêu cầu | OCA + Custom |
| Hai request cùng token chỉ ghi một quyết định | Không thấy lock/idempotency | Business key + khóa dòng | Custom |
| Từ chối | State chỉ có Draft/Sent/Signed/Cancelled; không có "từ chối" của signer | Trạng thái và hành động từ chối | Custom |
| AI không ký | — | Chặn tài khoản/job AI gọi action ký | Custom |

> Ghi chú từ E9: giao diện Sign Request trên instance hiển thị thanh trạng thái Sent / Draft / Signed và nút Send, Cancel — khớp với việc source chỉ có các state trên, không có "Từ chối".

### 6.4. SIG-MF-04 — Hoàn tất và bộ chứng cứ (FR-04, AC-04, CORE-04)

| Yêu cầu | OCA quan sát được | Gap / việc Custom | Nhãn |
|---|---|---|---|
| Hoàn tất khi đủ lượt | Request chuyển `2_signed` khi signer cuối ký; sinh PDF cuối | Điều kiện "không có từ chối", lượt song song/tuần tự | OCA + Custom |
| Hash file cuối | SHA-1; mã nguồn còn dòng TODO kiểm tra hash không đổi | SHA-256, kiểm tra đối chiếu | Custom |
| Chuỗi bằng chứng | `secure_sequence_number`, `inalterable_hash`, `altered_hash`, báo cáo chứng nhận chữ ký. Instance có `ir.sequence` mã `SECUR_SIGN` [RUN E7] | Đánh giá đủ cho "append-only" theo yêu cầu; ROADMAP ghi tính bất biến chưa bảo đảm | OCA + Custom |
| Callback lặp không nhân đôi | Không thấy cơ chế | Khóa sự kiện | Custom |
| Tải bộ chứng cứ theo quyền | ACL theo group (user/manager/admin); 3 group xác nhận tồn tại [RUN E7] | Rule owner/company, kiểm tra RPC/download | OCA + Custom |
| Lưu vào Documents | **Không có module `documents` trong danh sách module của instance** [RUN E2] | Lưu `ir.attachment`; tích hợp Documents = Pending | Integration |
| Giá trị pháp lý/chứng thư | Không có | Provider/pháp lý = Pending G0 (P-06, P-09) | Pending |

### 6.5. SIG-MF-05 — Từ chối, hết hạn, thu hồi (FR-05, AC-05, CORE-05)

| Yêu cầu | OCA quan sát được | Gap / việc Custom | Nhãn |
|---|---|---|---|
| Hủy/thu hồi | Có `cancel()` → `3_cancel`, ghi log | Quyền thu hồi, lý do, actor | OCA + Custom |
| Từ chối | Không có | State + lý do | Custom |
| Hết hạn | Không thấy (không có trường hạn) | Cron/kiểm tra hết hạn (`ir.cron` có sẵn — E8 một phần) | Custom |
| Vô hiệu liên kết cũ | Chưa xác minh | Kiểm tra trạng thái ở controller | Custom |
| Race ký–thu hồi | Không thấy lock | Row lock + test đồng thời (**chưa chạy**, E10) | Custom + Pending (P-05) |
| Giữ quyết định đã ký | Cần kiểm chứng | Không xóa/sửa signer đã ký | Custom |
| Hồ sơ thay thế | Không có | Model/tham chiếu hồ sơ mới | Custom |

### 6.6. Tổng hợp 5 luồng

| Luồng | Native | OCA | Custom | Integration | Pending |
|---|---|---|---|---|---|
| MF-01 | ORM, attachment | template/role/field | version, SHA-256, thứ tự, hạn | — | thứ tự (P-03) |
| MF-02 | portal token | gửi liên kết | hạn token, chống trùng | provider xác minh | xác minh (P-02), hạn (P-04) |
| MF-03 | — | màn hình ký | khóa version, idempotency, từ chối | — | — |
| MF-04 | attachment | PDF cuối, hash chain | SHA-256, evidence, callback | Documents (không có trên instance), provider | pháp lý (P-06, P-09) |
| MF-05 | cron, mail | cancel | từ chối, hết hạn, race | — | race (P-05) |

### 6.7. Đối chiếu XML ID của module `sign_oca`

CMục này phân biệt tên model, tên kỹ thuật của bản ghi và XML ID.
Tên model hoặc tên hiển thị trên giao diện không được xem là XML ID.

Các model và nhóm dưới đây được ghi nhận từ kết quả E7 trên instance.
Cột XML ID chỉ ghi giá trị khi đã đối chiếu được External ID tương ứng
trên instance hoặc trong tệp khai báo của module OCA `sign_oca`
nhánh 19.0. Những giá trị chưa có minh chứng được giữ Pending.

| Thành phần | Định danh kỹ thuật đã ghi nhận | XML ID | Nguồn xác minh | Trạng thái |
|---|---|---|---|---|
| Sign Request | `sign.oca.request` | Pending | E7 – danh sách model trên instance | Model đã xác nhận; XML ID Pending |
| Sign Request Log | `sign.oca.request.log` | Pending | E7 – danh sách model trên instance | Model đã xác nhận; XML ID Pending |
| Signer | `sign.oca.request.signer` | Pending | E7 – danh sách model trên instance | Model đã xác nhận; XML ID Pending |
| Template | `sign.oca.template` | Pending | E7 – danh sách model trên instance | Model đã xác nhận; XML ID Pending |
| Template Field | `sign.oca.field` | Pending | E7 – danh sách model trên instance | Model đã xác nhận; XML ID Pending |
| Role | `sign.oca.role` | Pending | E7 – danh sách model trên instance | Model đã xác nhận; XML ID Pending |
| Template Generate | `sign.oca.template.generate` | Pending | E7 – danh sách model trên instance | Model đã xác nhận; XML ID Pending |
| Template Generate Multi | `sign.oca.template.generate.multi` | Pending | E7 – danh sách model trên instance | Model đã xác nhận; XML ID Pending |
| Template Generate Signer | `sign.oca.template.generate.signer` | Pending | E7 – danh sách model trên instance | Model đã xác nhận; XML ID Pending |
| Template Item | `sign.oca.template.item` | Pending | E7 – danh sách model trên instance | Model đã xác nhận; XML ID Pending |
| Sign Admin Group | `res.groups`; tên kỹ thuật `sign_oca_group_admin` | Pending | E7 – danh sách nhóm trên instance | Nhóm đã xác nhận; XML ID Pending |
| Sign Manager Group | `res.groups`; tên kỹ thuật `sign_oca_group_manager` | Pending | E7 – danh sách nhóm trên instance | Nhóm đã xác nhận; XML ID Pending |
| Sign User Group | `res.groups`; tên kỹ thuật `sign_oca_group_user` | Pending | E7 – danh sách nhóm trên instance | Nhóm đã xác nhận; XML ID Pending |
| Sign Sequence | `ir.sequence`; mã `SECUR_SIGN` | Pending | E7 – thông tin sequence trên instance | Sequence đã xác nhận; XML ID Pending |
| Sign menu / action | `ir.ui.menu` / `ir.actions.*` | Pending | Chưa đối chiếu tệp khai báo views | Pending |

**Nguồn đối chiếu:** [OCA/sign – nhánh 19.0](https://github.com/OCA/sign/tree/19.0/sign_oca).

**Giới hạn xác minh:** E7 xác nhận các tên model, nhóm và sequence nêu trên tồn tại trên instance. Kết quả đó không tự chứng minh XML ID tương ứng. Chưa đối chiếu được External ID thì tiếp tục ghi Pending; không suy ra XML ID từ tên kỹ thuật hoặc quy ước đặt tên.

Các dòng Pending không có nghĩa thành phần không tồn tại, mà chỉ thể hiện XML ID chưa được xác minh.

## 7. Hai chức năng AI (MF-06, MF-07)

Cả hai: không có sẵn trong Odoo hoặc `sign_oca` (xác nhận một phần: instance không có model/module AI liên quan trong các truy vấn ở E2, E7). Nhãn: AI + Custom. Không dùng API bên thứ ba hoặc native AI provider để thay phần phải tự train [YC].

| Hạng mục | SIG-AI-01 (trích điều khoản) | SIG-AI-02 (sai khác so với playbook) |
|---|---|---|
| Loại bài toán | Extraction (span/field) + entity linking | Phân loại cặp clause–policy / NLI |
| Nhãn | Span/field người gán; trường thiếu = absent | compliant / deviation / missing / insufficient-context |
| Quy mô sàn | 500 tài liệu độc lập, 20 biến thể, 100 test (5 biến thể chưa thấy) | 2.000 mẫu độc lập, ≥100/lớp, ≥30 test/lớp |
| Baseline (≥2) | Keyword/regex; model nền chưa fine-tune | Rule keyword; frozen NLI/model nền |
| Ablation | ≥2 | ≥2 |
| Ngưỡng ban đầu | Macro field/span F1 ≥ 0,85; hơn baseline mạnh nhất ≥ 5 điểm % | Macro-F1 ≥ 0,75; recall từng lớp ≥ 0,60; ECE ≤ 0,10 nếu công bố xác suất; hơn baseline ≥ 5 điểm % |
| Output | Trường/điều khoản + page/span/confidence; cảnh báo thiếu/mâu thuẫn; abstained | Danh sách điều kiện, nhãn, clause nguồn, playbook span, confidence |
| Tích hợp Odoo | Model proposal/run gắn record + version; job nền; người dùng review; kết quả hết hiệu lực khi nguồn/quyền đổi | Như AI-01, kèm playbook có version |
| Đánh giá | ≥30 ca tích hợp, ≥20 lỗi phân tích | ≥30 ca tích hợp, ≥20 lỗi phân tích |
| Việc ở PMP-40 | Chỉ phân loại; khả thi dữ liệu thuộc PMP-47 | Chỉ phân loại; khả thi dữ liệu thuộc PMP-48 |

Các ngưỡng là yêu cầu đề bài, chưa phải kết quả đo; chỉ điều chỉnh qua G0 trước train. Nếu dữ liệu thiếu thì dừng G0, không dựng test để đạt số lượng. Kết luận Go/No-Go thuộc PMP-49.

## 8. Tích hợp liên phân hệ, phân quyền, phi chức năng, rủi ro

### 8.1. Tích hợp (REQUIREMENTS mục 7; liên quan PMP-55)

| Phân hệ | Vai trò | Nhận định hiện tại | Nhãn |
|---|---|---|---|
| Documents | Khóa tham chiếu bản cần ký, lưu file kết quả | **Không có bản ghi module `documents` trong danh sách module của instance** [RUN E2]. Phương án thay: `ir.attachment` | Integration / Gap |
| Employees (`hr`) | Nguồn hồ sơ cần ký | Có trong danh sách, trạng thái `uninstalled`, LGPL-3 → cài được [RUN E2] | Integration |
| Sales | Gửi hồ sơ, nhận kết quả theo mã nguồn | `sale` đã `installed`, LGPL-3 [RUN E2]; chống xử lý trùng theo mã sự kiện vẫn phải viết | Integration |
| Purchase | Như Sales | `purchase` có trong danh sách, `uninstalled`, LGPL-3 [RUN E2] | Integration |
| Provider ký/xác minh | Xác minh giao dịch/chứng thư | Chưa chọn; kết quả chưa xác nhận không được coi là thành công | Pending (P-06) |

### 8.2. Phân quyền và bảo mật

- Mọi kiểm tra quyền thực hiện ở server, gồm truy cập URL trực tiếp, download, export, RPC, job nền; không chỉ ẩn nút.
- ORM chặn đúng user không thuộc nhóm: user thử (uid 5) đọc `crm.tag` bị `AccessError`, log ghi "Access Denied by ACLs for operation: read" [RUN E6]. Đây là mô hình thay thế, chưa phải model Sign và chưa phải đường RPC/export/download.
- `sign_oca` có group user/manager/admin (`sign_oca_group_user`, `sign_oca_group_manager`, `sign_oca_group_admin` — xác nhận trên instance [RUN E7]), ACL và rule theo công ty [SRC-OCA]; chưa đủ cho owner-only, thu hồi group và export (cần Custom, E6 mở rộng).
- Không đưa mật khẩu, token, secret vào Git hoặc log. Không dùng `sudo()` để bỏ qua quyền.
- Tài khoản chạy AI bị hạn chế, không ký/từ chối/thu hồi/thêm signer.

### 8.3. Phi chức năng

| Yêu cầu | Đánh giá | Hướng xử lý |
|---|---|---|
| Toàn vẹn / transaction | PostgreSQL rollback hoạt động đúng ở mức SQL [E10]; cần bổ sung khóa dòng và test ORM | Khóa dòng, rollback test |
| Chống xử lý trùng | Cần bổ sung | Business key, unique constraint |
| Audit trail | Cần xác minh | Log chỉ ghi thêm |
| Hiệu năng | Chưa đo | Mục tiêu tham khảo 90% API < 5 giây ở 100 người dùng đồng thời; chưa phải SLA |
| Tác vụ dài | `ir.cron` có sẵn; `queue_job` không có trên instance | `ir.cron` hoặc `queue_job` (cần duyệt) |
| Install/upgrade | Cài `sign_oca` thành công; chưa thử upgrade | Test upgrade |

### 8.4. Rủi ro

| ID | Rủi ro | Mức | Giảm thiểu |
|---|---|---|---|
| R1 | `sign_oca` khác AC của nhóm (thứ tự, từ chối, hết hạn, race) | Cao | Fit-Gap chi tiết; Custom; hoặc phương án B |
| R2 | License AGPL-3 của `sign_oca` so với kế hoạch LGPL-3 | Trung bình | Leader quyết định ở G0 |
| R3 | Thêm dependency `portal`/OCA ngoài kế hoạch `base, mail` | Trung bình (đã giảm: `portal` là module core đã cài) | Duyệt trước khi sửa manifest |
| R4 | SHA-1 không đạt yêu cầu SHA-256 | Trung bình | Custom (đã xác nhận `checksum` là SHA-1) |
| R5 | Module cộng đồng không tương thích instance thực | Thấp (đã cài được `19.0.1.0.1`) | Test upgrade, test chức năng đầy đủ |
| R6 | Lộ tài liệu qua URL/token | Cao | Hạn token, kiểm tra server, test |
| R7 | AI sai hoặc kết luận thiếu căn cứ | Cao | Abstain, human review, version playbook |
| R8 | Thư mục `/mnt/extra-addons` không được mount ở một số lần chạy (cảnh báo "invalid addons directory") | Trung bình | Kiểm tra volume trong `docker-compose.yml` mỗi lần khởi động; ghi trong hướng dẫn PMP-50 |

## 9. Kế hoạch và kết quả kiểm chứng thực nghiệm

Chạy trên Docker của nhóm (PMP-50), ngày 19/12/2026, container `project_management_plan_cnpm_2026-web-1`, database `odoo`, Odoo `19.0-20261203`. Ảnh đặt trong `docs/SRS/images/PMP-40/`, đã che mật khẩu (lệnh dùng biến môi trường `$HOST`, `$USER`, `$PASSWORD` trong container, không in giá trị).

**Quy ước kết quả:** *Pass* = đã chạy đủ phạm vi nêu ở cột "Phạm vi đã chạy"; *Một phần* = đã chạy một phần, phần còn lại ghi ở "Chưa chạy"; *Chưa chạy*.

### 9.1. Tổng hợp

| # | Thí nghiệm | Kết quả | Ảnh minh chứng |
|---|---|---|---|
| E1 | Version/edition | **Pass** (phiên bản); edition chưa in trực tiếp | `E1-odoo-version.png` |
| E2 | Module có/không | **Pass** | `E2-module-availability.png`, `E2-connection-error.png` |
| E3 | Thư viện PDF trong image | **Pass** (reportlab); pypdf/PyPDF2 chưa kiểm | `E3-reportlab-check.png` |
| E4 | Checksum attachment | **Pass** | `E4-checksum-sha1.png` |
| E5 | Tracking mail | **Một phần** | `E5-tracking-diagnostic.png` |
| E6 | Quyền user thường | **Một phần** | `E6-access-denied.png` |
| E7 | Cài `sign_oca` | **Một phần** (đã cài, thiếu log cài đặt) | `E7-01-03-install-prep.png` |
| E8 | Cron | **Một phần** (chỉ danh sách) | `E8-scheduled-actions-list.png` |
| E9 | Luồng ký cơ bản của `sign_oca` | **Một phần** (tạo request + upload PDF) | `E9-01-pdf-upload.png`, `E9-persistence-after-docker-restart.png` |
| E10 | Race / rollback | **Một phần** (rollback SQL; chưa race) | `E10-rollback-cleanup.png` |

### 9.2. Chi tiết từng thí nghiệm

**E1 — Version/edition.**
- Lệnh: `docker compose exec web odoo --version` → `Odoo Server 19.0-20261203`. Lệnh `from odoo import release; print(release.version, release.series)` → `19.0-20261203` và `19.0`.
- Lưu ý: lệnh trong kế hoạch ban đầu `import odoo; odoo.release...` báo `AttributeError: module 'odoo' has no attribute 'release'`; phải dùng `from odoo import release`.
- Kết luận: instance là Odoo series 19.0. Chuỗi phiên bản **không** cho biết Community hay Enterprise; kết luận Community dựa gián tiếp trên E2 (module `sign` là OEEL-1, `uninstallable`) và addons path chỉ gồm `odoo/addons` + thư mục extra. Có thể bổ sung bằng việc xác nhận không có module `web_enterprise`.

**E2 — Module có/không.**
- Lần chạy đầu `odoo shell -d odoo --no-http` thất bại: `psycopg2.OperationalError: ... fe_sendauth: no password supplied`. Cách xử lý: truyền `--db_host "$HOST" --db_port 5432 --db_user "$USER" --db_password "$PASSWORD"`; đã kiểm `HOST/USER/PASSWORD` ở trạng thái `set` mà không in giá trị. Cấu hình `odoo.conf`: `db_host = db`, `db_port = 5432`, `db_user = odoo`, mật khẩu được che.
- Cảnh báo lặp lại: `invalid addons directory '/mnt/extra-addons', skipped` (thư mục chưa tồn tại/chưa mount ở thời điểm đó).
- Kết quả truy vấn `ir.module.module` (tên, state, license):

| Module | Trạng thái | License |
|---|---|---|
| `sign` | `uninstallable` | OEEL-1 |
| `mail` | `installed` | LGPL-3 |
| `portal` | `installed` | LGPL-3 |
| `sale` | `installed` | LGPL-3 |
| `hr` | `uninstalled` | LGPL-3 |
| `purchase` | `uninstalled` | LGPL-3 |
| `documents`, `queue_job`, `sign_oca` | **không có bản ghi** (tại thời điểm chạy, trước E7) | — |

- `env['ir.model'].search([('model','ilike','sign')])` → `[]` (chạy hai lần).
- Kết luận: không có App Sign dùng được trên instance (K1); không có Documents và `queue_job`; `hr`, `purchase` cài được.

**E3 — Thư viện PDF.** `docker compose exec web python3 -c "import reportlab; print(reportlab.Version)"` → `ReportLab version: 4.1.0`. Chưa kiểm `pypdf`/`PyPDF2`. Việc `sign_oca` cài thành công (E7) cho thấy dependency Python lúc cài không chặn.

**E4 — Checksum attachment.**
- Tạo `ir.attachment` id 525 (`PMP40-checksum-test.txt`, nội dung `PMP40 checksum test version 1`): `checksum = 0ba4cf98328c315a3fe4de18860822534ce39534`, độ dài **40**.
- Ghi lại `datas` = `PMP40 checksum test version 2`: `checksum = c2f3656cb3ab00938359b3e7eb0f3e170abbca5f`, độ dài 40, `checksum changed: True`.
- Đối chiếu ngoài Odoo bằng `sha1sum` trên hai chuỗi nội dung: **trùng khớp** cả hai giá trị.
- Kết luận: `checksum` của `ir.attachment` là SHA-1 của nội dung; SHA-256 phải là Custom (K4). Việc dọn attachment id 525 chưa có trong ảnh.

**E5 — Tracking mail (một phần).**
- Đã chạy trên `res.partner` (không phải model thử riêng): `mail` ở `installed`; field `name` có `tracking = True`; có `message_ids`, `message_follower_ids`; model `mail.tracking.value` tồn tại, có 3 bản ghi:

| ID | Message | Field | Cũ | Mới |
|---|---|---|---|---|
| 3 | 80 | `email` | False | test-pmp50@example.com |
| 2 | 76 | `contact_address_inline` | My Company | My Company, United States |
| 1 | 18 | `name` | System | OdooBot |

- Kết luận: tracking lưu field + giá trị cũ/mới. **Chưa kiểm:** actor (cần đọc `author_id` của `mail.message`), tracking trên model tự tạo, và không có trường "lý do" → vẫn cần Custom cho truy vết đầy đủ.

**E6 — Quyền user thường (một phần).**
- Tạo user thử "PMP40 E6 Test User" (id 5); dùng `env['crm.tag'].with_user(test_user).search([], limit=1)` → `AccessError`: *You are not allowed to access 'CRM Tag' (crm.tag) records*; log `Access Denied by ACLs for operation: read, uid: 5, model: crm.tag` (chạy 2 lần, 08:34 và 08:35 UTC). Sau đó xóa user thử, xác nhận `Test user deleted: True`.
- Kết luận: ACL ở mức ORM chặn đúng. **Chưa kiểm:** model Sign/`sign_oca`, `ir.rule`, RPC `read`, export, download attachment, owner-only.

**E7 — Cài `sign_oca` (một phần).**
- Manifest (`custom_addons/sign_oca/__manifest__.py`): name `Sign Oca`, version `19.0.1.0.1`, license `AGPL-3`, author Dixmit, Odoo Community Association (OCA), `depends: ["portal"]`.
- Trong `odoo shell`: `sign_oca` có state **`installed`**, license `AGPL-3`, version `19.0.1.0.1`; dependency `['portal']`.
- Model (10): `sign.oca.field`, `sign.oca.request`, `sign.oca.request.log`, `sign.oca.request.signer`, `sign.oca.role`, `sign.oca.template`, `sign.oca.template.generate`, `sign.oca.template.generate.multi`, `sign.oca.template.generate.signer`, `sign.oca.template.item`.
- Group: `sign_oca_group_admin`, `sign_oca_group_manager`, `sign_oca_group_user`. Sequence: `SECUR_SIGN`.
- `addons_path` trong cấu hình: `['/usr/lib/python3/dist-packages/odoo/addons', '/mnt/extra-addons']`.
- `git status --short` (chạy hai lần) không in gì (working tree sạch). **Cần xác nhận** `sign_oca` được ignore hay đã tracked (ví dụ `git check-ignore -v custom_addons/sign_oca`); không commit mã OCA vào repo khi chưa có quyết định P-01.
- **Chưa có:** lệnh và log cài đặt (`-i sign_oca` hoặc Apps), kiểm tra lỗi khi cài.

**E8 — Cron (một phần).**
- Màn hình Settings → Scheduled Actions (`/odoo/crons?debug=1`) hiển thị 19 bản ghi (ví dụ Mail: Email Queue Manager mỗi 1 giờ, Base: Auto-vacuum mỗi 1 ngày; một số cron đang tắt như Mail: Fetchmail Service, Payment: Post-process transactions).
- Kết luận: `ir.cron` có sẵn. **Chưa chạy:** tạo cron thử, chạy tay, quan sát lỗi/retry.

**E9 — Luồng ký cơ bản của `sign_oca` (một phần).**
- Đã làm: tạo Sign Request "E9" (menu Sign, `/odoo/action-358/1`) với file `E9-test-signature-document.pdf`, Responsible = Administrator, trạng thái **Draft**, bảng signer rỗng; chatter ghi "Sign Request created" (4:34 PM). Danh sách Sign Requests có thêm "PMP40 E9 Test Signature" (thẻ "PMP-50 Persistence Test", 5:05 PM). Ảnh `E9-persistence-after-docker-restart.png` cho thấy cả hai request còn trong danh sách sau khi khởi động lại Docker; lệnh restart không nằm trong ảnh, cần bổ sung.
- **Chưa chạy:** tạo template, thêm signer, gửi, ký qua portal, ký lại bằng token đã dùng, đổi file sau khi gửi. Do đó các nhận định "không thấy" ở Mục 6 vẫn chưa được xác nhận.

**E10 — Race / rollback (một phần).**
- Trên database tạm `e10_scratch` (bảng `e10_signer`: `id, note, signed_on`): hàng `1 | committed-row` đã commit; trong `BEGIN` chèn `2 | uncommitted-row` và sửa hàng 1 thành `changed-in-tx` → thấy 2 hàng; sau `ROLLBACK` chỉ còn `1 | committed-row`.
- Dọn dẹp: `DROP DATABASE e10_scratch` lần đầu lỗi *being accessed by other users* (còn 1 session); dùng `DROP DATABASE e10_scratch WITH (FORCE)` thành công; `\l` chỉ còn `odoo`, `postgres`, `template0`, `template1`. Client `psql 15.20`.
- Kết luận: rollback transaction PostgreSQL hoạt động đúng ở mức SQL. **Chưa chạy:** hai transaction đồng thời (`SELECT ... FOR UPDATE`), `TransactionCase` của Odoo, cancel khi đang ký.

### 9.3. Việc còn lại để hoàn tất E5–E10

| Thí nghiệm | Việc cần làm thêm |
|---|---|
| E5 | Đọc `author_id` của `mail.message` gắn tracking; thử model thử `tracking=True` |
| E6 | Thử với `sign.oca.request` và attachment của request; thử RPC `read`, export, download bằng user không có group |
| E7 | Chụp log cài đặt hoặc lệnh `-i sign_oca`; xác nhận trạng thái Git của `custom_addons/sign_oca` |
| E8 | Tạo `ir.cron` thử, chạy, quan sát log/lỗi |
| E9 | Tạo template, signer, gửi, ký qua portal; thử ký lại bằng token cũ; đổi file sau khi gửi |
| E10 | Hai phiên PostgreSQL cùng khóa một dòng; thử cancel đồng thời với ký |

Quy tắc: chỉ chuyển một dòng trong Mục 4–6 sang "Verified" khi thí nghiệm tương ứng có kết quả thật, đủ phạm vi.

## 10. Chính sách Pending G0 và ánh xạ PMP-56

Các mã P-01..P-09 là mã chính sách nội bộ của tài liệu PMP-40, không phải mã chính thức của PMP-56.

Việc ánh xạ dưới đây tham chiếu `PMP-56-Business-Policy-G0.md` phiên bản v0.2 Draft tại PR #20. PR #20 chưa được merge và Gate G0 vẫn Pending. Vì vậy, bảng này dùng để truy vết các vấn đề liên quan, không có nghĩa các chính sách đã được phê duyệt.

| **Mã PMP-40** | **Nội dung** | **PMP-56 Pending** | **PMP-56 Decision** | **Trạng thái** |
|---|---|---|---|---|
| P-01 | Có sử dụng OCA `sign_oca` làm nền không; dependency và license AGPL-3 | `SIG-G0-PEN-12` | `SIG-G0-DEC-11` | Pending |
| P-02 | Phương thức, mức xác minh người ký và giới hạn số lần thử | `SIG-G0-PEN-02` | `SIG-G0-DEC-02` | Pending |
| P-03 | Ký tuần tự hay song song, quy tắc thứ tự ký | `SIG-G0-PEN-03` | `SIG-G0-DEC-03` | Pending |
| P-04 | Hạn lời mời/token, cấp lại, vô hiệu token cũ và giới hạn thử xác minh | `SIG-G0-PEN-02`, `SIG-G0-PEN-04`, `SIG-G0-PEN-05` | `SIG-G0-DEC-02`, `SIG-G0-DEC-04`, `SIG-G0-DEC-05` | Pending |
| P-05 | Xử lý xung đột ký–thu hồi và giao dịch đồng thời | `SIG-G0-PEN-09` | `SIG-G0-DEC-09` | Pending |
| P-06 | Phương thức ký chính thức, giới hạn pháp lý và nhà cung cấp dịch vụ ký/xác minh | `SIG-G0-PEN-01`, `SIG-G0-PEN-10`, `SIG-G0-PEN-11` | `SIG-G0-DEC-01`, `SIG-G0-DEC-10` | Pending |
| P-07 | Playbook chuẩn và thẩm quyền phê duyệt cho AI-02 | `SIG-G0-PEN-14` | `SIG-G0-DEC-13` | Pending |
| P-08 | Dữ liệu, schema, mô hình và tiêu chí đánh giá AI-01/AI-02 | `SIG-G0-PEN-13`, `SIG-G0-PEN-14`, `SIG-G0-PEN-15` | `SIG-G0-DEC-12`, `SIG-G0-DEC-13` | Pending |
| P-09 | Yêu cầu pháp lý và thời hạn lưu giữ chứng cứ | `SIG-G0-PEN-07`, `SIG-G0-PEN-10` | `SIG-G0-DEC-07`, `SIG-G0-DEC-10` | Pending |

**Các vấn đề cần theo dõi bổ sung:**

- `SIG-G0-PEN-06` / `SIG-G0-DEC-06` liên quan điều kiện và chính sách thu hồi. Nội dung này được phản ánh trong luồng MF-05, mục 6.5; không đồng nhất với vấn đề xung đột ký–thu hồi tại P-05.
- `SIG-G0-PEN-08` / `SIG-G0-DEC-08` liên quan phân quyền chi tiết. Nội dung này được phản ánh tại mục 5, 6.4 và 8.2.
- `SIG-G0-PEN-16` liên quan thẩm quyền xác nhận chung, áp dụng cho các quyết định `SIG-G0-DEC-01..13`; đây không phải một chính sách nghiệp vụ riêng trong P-01..P-09.

**Lưu ý riêng về P-01:** `SIG-G0-DEC-11` liên quan quyết định phạm vi Native/Custom Odoo và đánh giá Fit-Gap. Việc cài thành công `sign_oca` là kết quả kỹ thuật, không đồng nghĩa đã được phê duyệt sử dụng OCA hoặc chấp nhận license AGPL-3. Nội dung này vẫn Pending.

**Thẩm quyền xác nhận:** Theo PMP-56, các vai trò có thẩm quyền hiện mới là đề xuất phân công; chưa có cá nhân hoặc đơn vị được chỉ định chính thức cho tất cả quyết định. Reviewer tài liệu không thay thế người có thẩm quyền phê duyệt chính sách.

PMP-40 chỉ cung cấp kết quả khảo sát kỹ thuật làm đầu vào cho việc xem xét chính sách. Không tự xác nhận quyết định, không tự đóng Pending và không kết luận Gate G0 đã đạt.
## 11. Ma trận truy vết

Ma trận dưới đây liên kết yêu cầu người dùng (UR), yêu cầu chức năng (FR), luồng nghiệp vụ (MF), tiêu chí chấp nhận (AC), yêu cầu chi tiết (RQ) và kết quả khảo sát Fit-Gap. Các mã Decision/Pending chỉ thể hiện quan hệ truy vết với PMP-56, không thể hiện trạng thái phê duyệt.

| UR | FR | MF | AC | RQ | Mục Fit-Gap | Decision / Pending PMP-56 | Hướng dự kiến |
|---|---|---|---|---|---|---|---|
| UR-01 | SIG-FR-01 | SIG-MF-01 | AC-01 | SIG-RQ-CORE-01 | 5, 6.1 | DEC-03, DEC-05, DEC-11 / PEN-03, PEN-05, PEN-12 | OCA + Custom + Pending |
| UR-02 | SIG-FR-02 | SIG-MF-02 | AC-02 | SIG-RQ-CORE-02 | 5, 6.2, 8.2 | DEC-02, DEC-04, DEC-05, DEC-08 / PEN-02, PEN-04, PEN-05, PEN-08 | OCA + Custom + Pending |
| UR-03 | SIG-FR-03 | SIG-MF-03 | AC-03 | SIG-RQ-CORE-03 | 5, 6.3 | DEC-01, DEC-02, DEC-03, DEC-09 / PEN-01, PEN-02, PEN-03, PEN-09 | OCA + Custom + Pending |
| UR-04 | SIG-FR-04 | SIG-MF-04 | AC-04 | SIG-RQ-CORE-04 | 5, 6.4, 8.1, 8.2 | DEC-07, DEC-08, DEC-10, DEC-11 / PEN-07, PEN-08, PEN-10, PEN-12 | OCA + Custom + Integration + Pending |
| UR-05 | SIG-FR-05 | SIG-MF-05 | AC-05 | SIG-RQ-CORE-05 | 5, 6.5 | DEC-04, DEC-05, DEC-06, DEC-07, DEC-09 / PEN-04, PEN-05, PEN-06, PEN-07, PEN-09 | Custom + Pending |
| UR-06 | SIG-FR-06 | SIG-MF-06 | AC-06 | SIG-AI-01-RQ-01..10 | 7 | DEC-12 / PEN-13, PEN-15 | AI + Custom + Pending |
| UR-07 | SIG-FR-07 | SIG-MF-07 | AC-07 | SIG-AI-02-RQ-01..10 | 7 | DEC-13 / PEN-14, PEN-15 | AI + Custom + Pending |

**Quy ước:** DEC-xx tương ứng `SIG-G0-DEC-xx`; PEN-xx tương ứng `SIG-G0-PEN-xx` trong PMP-56.

**Giới hạn:** Ma trận thể hiện quan hệ truy vết giữa yêu cầu và các vấn đề cần xem xét. Việc một yêu cầu được ánh xạ tới Decision/Pending không có nghĩa quyết định đã được xác nhận, phương án đã được triển khai hoặc Acceptance Criteria đã đạt.

## 12. Kết luận và đề xuất

1. Odoo 19 Community cung cấp nền tảng cần thiết: ORM, `ir.attachment` (checksum SHA-1), `mail` tracking (giá trị cũ/mới), phân quyền ACL, `ir.cron`, `portal`. Các điểm này đã được xác nhận trên instance ở mức đã nêu trong Mục 9.
2. Nghiệp vụ Sign **không có sẵn** trên instance: module `sign` là Enterprise (OEEL-1, `uninstallable`), không có model "sign", không có `documents`, không có `queue_job` [E2].
3. `sign_oca` 19.0.1.0.1 **cài được** và chỉ cần thêm dependency `portal` (đã có), nhưng license AGPL-3 cần quyết định ở G0. Theo source đã đọc, nó chưa đáp ứng từ chối, hết hạn, thứ tự ký, khóa phiên bản, SHA-256, chống trùng và race; các phần này là Custom. Nhận định này **chưa được xác nhận bằng chạy** vì E9 mới dừng ở bước tạo request Draft.
4. Hai AI là phạm vi riêng (AI + Custom), thuộc G0 qua PMP-47/48/49.
5. Đề xuất cho Leader: hoàn tất E9 (ký qua portal, ký lại bằng token cũ, đổi file) và E10 (race) trước khi chốt P-01; giữ phương án B (`erp.sign.review`) làm dự phòng; không thêm dependency ngoài `base, mail` khi chưa duyệt; không commit mã `sign_oca` vào repo khi chưa có quyết định.

Trạng thái: **Fit-Gap Preliminary — đã kiểm chứng một phần (E1–E4 đầy đủ; E5–E10 một phần).**

## 13. Hạn chế của khảo sát

- Phần hành vi của `sign_oca` (Mục 6) chỉ dựa trên đọc source; chưa chạy qua portal.
- Edition Community chưa được in trực tiếp bằng lệnh; kết luận dựa gián tiếp trên E2.
- Danh sách module phản ánh Apps list tại thời điểm chạy; "không có bản ghi" (`documents`, `queue_job`) cần cập nhật nếu cập nhật Apps list.
- E5 chưa kiểm actor và chưa thử model riêng; E6 dùng `crm.tag` làm mô hình thay thế; E8 chưa tạo cron; E10 chưa có race đồng thời.
- Nhận định "không thấy" trong `sign_oca` dựa trên tìm kiếm trong thư mục models, controller và security; cần xác nhận khi chạy.
- Chưa kiểm tra multi-company, upgrade, hiệu năng.
- Chưa có kết luận pháp lý.

## 14. Tài liệu tham khảo

- Sign/REQUIREMENTS.md, CUSTOMIZATION.md, EXAMPLES.md, README.md (bộ Sign, 16/12/2026).
- Bàn giao Sprint 2 và Project Context & AI Working Guide (18/12/2026).
- OCA Sign, nhánh 19.0, module `sign_oca`: https://github.com/OCA/sign/tree/19.0/sign_oca (manifest, models, controllers, security, readme).
- Odoo 19.0 source, `odoo/addons/base/models/ir_attachment.py`: https://github.com/odoo/odoo/blob/19.0/odoo/addons/base/models/ir_attachment.py
- Odoo 19 Developer — Security: https://www.odoo.com/documentation/19.0/developer/reference/backend/security.html
- [DOC-E] Odoo Sign (Enterprise): https://www.odoo.com/documentation/19.0/applications/productivity/sign.html — chỉ tham khảo hành vi.
- CUSTOMIZATION_GUIDE.md, AI_REQUIREMENTS_STANDARD.md, REFERENCE_SOURCES.md (bộ đề tài chung).

## 15. Checklist trước khi gửi PR

- [x] Đã ghi nhận kết quả E1–E4 và giới hạn kiểm thử E5–E10 tại Mục 9.
- [x] Đã ánh xạ P-01..P-09 với PMP-56; các quyết định vẫn giữ trạng thái Pending G0.
- [x] Đã phân biệt tên model, định danh kỹ thuật và XML ID; XML ID chưa xác minh tiếp tục để Pending.
- [x] Không đánh dấu Verified hoặc Pass khi chưa có bằng chứng kiểm thử tương ứng.
- [x] Đã rà soát nội dung, ảnh minh chứng và tệp trước khi gửi PR; không chứa secret, dữ liệu nhạy cảm hoặc tệp thử nghiệm không cần thiết.
- [x] Đã hoàn tất commit, tạo PR, gắn Jira và chuyển trạng thái In Review.

## 16. Change log

| Ngày | Người | Nội dung |
|---|---|---|
| 19/12/2026 | Tuấn | v0.2: bổ sung khảo sát nền tảng, đối chiếu source `sign_oca`, tích hợp, RTM, kế hoạch thí nghiệm |
| 19/12/2026 | Tuấn | v0.3: điền kết quả E1–E10 từ ảnh chạy thật (E1–E4 đầy đủ; E5–E10 một phần), cập nhật K1–K4, Mục 5, 8, 12, 13, 15 |
| 20/12/2026 | Tuấn | v0.4: chuẩn hóa định danh kỹ thuật và XML ID của Odoo/OCA; đối chiếu P-01..P-09 với Decision Log PMP-56 (PR #20); làm rõ thẩm quyền xác nhận và giữ nguyên trạng thái Pending G0 |
