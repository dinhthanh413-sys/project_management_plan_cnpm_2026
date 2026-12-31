# PMP-29 – SIG-POC-01: Khảo sát khả năng custom Sign trên Odoo 19 Community

| Trường | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-29 (SIG-POC-01) |
| Dự án | Sign ERP – CNPM 2026 |
| Sprint | Sprint 3 |
| Người thực hiện | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Nhiệm vụ liên quan | PMP-40 (Fit-Gap); PMP-50 (Docker Compose); PMP-41 (khởi tạo addon, Sprint 3); PMP-56 (Business Policy G0) |
| Nền tảng | Odoo 19.0 Community, PostgreSQL 15, Docker Compose |
| Nguồn khảo sát chính | PMP-40 v0.4 – Preliminary, branch `PMP-40-fit-gap` |
| Nguồn chính sách | PMP-56 – baseline hiện hành trên `main`, PR #20 đã merged |
| Tài liệu | `docs/SRS/PMP-29-SIG-POC-01-Fit-Gap-Report.md` |
| Phiên bản tài liệu | v0.8 – Draft for Review |
| Ngày cập nhật | 31/12/2026 |
| Trạng thái G0 | Sign Core: Go cho phân tích và thiết kế PoC; implementation chính thức chờ xác nhận. AI-01/AI-02: Conditional Go cho thiết kế và chuẩn bị dữ liệu, No-Go cho huấn luyện; Gate G0 toàn dự án chưa Passed. |

> **Lưu ý về mức độ xác minh:** Báo cáo tổng hợp kết quả khảo sát PMP-40 và đối chiếu chính sách với baseline PMP-56 hiện hành trên `main`. Các kết quả được phân biệt giữa kiểm tra thực tế `[RUN]`, đọc source `[SRC-ODOO]`/`[SRC-OCA]`, tài liệu yêu cầu `[YC]` và nội dung chính sách `[PMP-56]`. Không có kiểm tra bổ sung ngoài E1–E10 của PMP-40. **Adopted for PoC** là lựa chọn của Trưởng nhóm cho phạm vi thiết kế PoC, không phải **Confirmed** bởi chủ nghiệp vụ. Báo cáo không khẳng định phân hệ Sign đã được triển khai hoàn chỉnh hoặc có hiệu lực pháp lý.

---

## 1. Mục tiêu

Khảo sát khả năng đáp ứng các yêu cầu nghiệp vụ của phân hệ Sign trên Odoo 19 Community, làm căn cứ xác định phạm vi triển khai PoC và các chính sách cần xác nhận tại G0.

Các mục tiêu cụ thể:

- Xác minh edition, version và các module hiện có trên môi trường Odoo của nhóm.
- Đối chiếu yêu cầu nghiệp vụ Sign với khả năng đáp ứng của Odoo Community và module bên thứ ba `sign_oca`.
- Khảo sát các thành phần nền tảng gồm ORM, attachment, mail, phân quyền và cơ chế phát triển custom addon.
- Xác định các model, field, action và thành phần kỹ thuật đã được kiểm tra hoặc ghi nhận từ source; phân biệt rõ kết quả runtime với kết quả đọc source.
- Phân loại khả năng đáp ứng thành Native, OCA, Custom, Integration, AI, Gap và Pending khi phù hợp.
- Tổng hợp kết quả khảo sát Fit-Gap từ PMP-40.
- Đề xuất phạm vi PoC và các hạng mục cần xác nhận tại G0.
- Ghi nhận minh chứng, giới hạn khảo sát và đề xuất hướng triển khai Sprint 3.

## 2. Phạm vi và ranh giới công việc

### 2.1. Phạm vi PMP-29

PMP-29 tập trung vào khảo sát, tổng hợp và đề xuất phương án kỹ thuật cho phân hệ Sign trên Odoo 19 Community.

| Nội dung | Phạm vi thực hiện |
|---|---|
| Xác minh Odoo edition và version | Có; edition Community là kết luận gián tiếp từ thông tin module và license |
| Kiểm tra module hiện có trên môi trường | Có |
| Khảo sát ORM, attachment, mail và phân quyền | Có; một số nội dung mới kiểm tra một phần |
| Đối chiếu yêu cầu nghiệp vụ Sign | Có |
| Khảo sát module OCA `sign_oca` | Có, trong phạm vi source và kiểm tra runtime đã thực hiện |
| Xác định model, field, action và thành phần kỹ thuật | Có; phân biệt runtime và source |
| Tổng hợp kết quả PMP-40 | Có |
| Xác định Gap và Pending | Có |
| Đề xuất phạm vi PoC | Có; theo baseline Adopted for PoC, chờ xác nhận trước implementation |
| Đề xuất hướng triển khai Sprint 3 | Có |
| Khởi tạo và triển khai addon hoàn chỉnh | Không |
| Xây dựng đầy đủ workflow ký thực tế | Không |
| Kiểm thử toàn bộ chức năng ký và tích hợp sản xuất | Không |

### 2.2. Ranh giới với PMP-40 và PMP-41

| Nội dung | PMP-40 | PMP-29 | PMP-41 |
|---|---|---|---|
| Khảo sát môi trường Odoo | Thực hiện | Tổng hợp kết quả | Sử dụng kết quả |
| Phân tích Fit-Gap | Thực hiện chi tiết | Tổng hợp và đối chiếu | Làm căn cứ triển khai |
| Khảo sát `sign_oca` | Thực hiện | Đánh giá và đề xuất | Chỉ sử dụng nếu được duyệt |
| Xác định Gap và Pending | Thực hiện | Tổng hợp và ưu tiên | Xử lý theo phạm vi được giao |
| Xác định model, field, action | Ghi nhận kết quả khảo sát | Tổng hợp phần đã xác minh | Kiểm tra khi triển khai |
| Đề xuất phạm vi PoC | Cung cấp dữ liệu | Thực hiện | Căn cứ triển khai |
| Khởi tạo addon `erp_sign_student` | Không | Không | Có |
| Tạo model, menu, view, ACL và cài addon | Không | Không | Có |
| Quyết định sử dụng `sign_oca` | Không tự quyết định | Theo baseline PMP-56 hiện hành, `sign_oca` không nằm trong dependency baseline; giữ kết quả khảo sát làm tài liệu tham khảo | Thực hiện theo baseline `erp_sign_student` với `base`, `mail` |

PMP-29 không thay thế PMP-40 và không thực hiện lại các thí nghiệm đã có trong PMP-40. PMP-29 không tạo hoặc commit mã nguồn addon; việc khởi tạo và triển khai addon thuộc PMP-41 và các nhiệm vụ Sprint 3 liên quan.

Theo Description hiện tại của Jira PMP-29, nhiệm vụ tập trung vào khảo sát khả năng custom Sign trên Odoo 19 Community, tổng hợp kết quả Fit-Gap và đề xuất phương án kỹ thuật. PMP-29 không bao gồm việc khởi tạo hoặc triển khai addon hoàn chỉnh.

Việc khởi tạo addon `custom_addons/erp_sign_student`, xây dựng model, menu, view, ACL và kiểm tra cài đặt thuộc phạm vi PMP-41 trong Sprint 3. PMP-29 cung cấp kết quả khảo sát và căn cứ kỹ thuật để PMP-41 cùng các nhiệm vụ triển khai liên quan sử dụng. Hai nhiệm vụ có liên quan về đầu vào và đầu ra nhưng không trùng phạm vi thực hiện.

## 3. Nguồn thông tin và mức độ tin cậy

| Nhãn | Nguồn | Cách sử dụng |
|---|---|---|
| `[YC]` | `REQUIREMENTS.md`, `CUSTOMIZATION.md`, `EXAMPLES.md`, `README.md` | Xác định yêu cầu nghiệp vụ và định hướng custom addon |
| `[RUN]` | Kết quả chạy trên môi trường Docker của nhóm, ghi trong PMP-40 | Bằng chứng kiểm tra thực tế trong phạm vi đã chạy |
| `[SRC-ODOO]` | Source Odoo 19.0 | Tham khảo cấu trúc và cơ chế kỹ thuật |
| `[SRC-OCA]` | Source OCA/sign nhánh 19.0, module `sign_oca` | Tham khảo cách module bên thứ ba triển khai; không phải kiểm thử runtime |
| `[DOC-E]` | Tài liệu Odoo Sign Enterprise | Chỉ tham khảo hành vi Enterprise, không dùng làm bằng chứng Community |
| `[PMP-40]` | Báo cáo Fit-Gap PMP-40 v0.4 | Nguồn tổng hợp kết quả khảo sát |
| `[PMP-56]` | Business Policy G0 v0.6, PR #20 | Nguồn mã DEC/PEN, baseline G0 và trạng thái chính sách |

**Nguyên tắc đánh giá:**

1. Kết quả chạy thực tế chỉ chứng minh nội dung đã kiểm tra trong môi trường và phạm vi tương ứng.
2. Kết quả đọc source không được ghi nhận là kiểm thử runtime.
3. Tài liệu Enterprise không được dùng để kết luận Community có cùng chức năng.
4. Nội dung đề xuất không được xem là quyết định đã phê duyệt.
5. Chính sách G0 chỉ chuyển sang Confirmed khi có xác nhận đúng thẩm quyền và căn cứ tương ứng.
6. Trạng thái Jira Done hoặc PR được review không tự động đồng nghĩa chính sách G0 đã được xác nhận.

## 4. Môi trường khảo sát

| Thành phần | Giá trị | Mức độ xác minh |
|---|---|---|
| Odoo version | `19.0-20261203` | Đã kiểm tra runtime (E1) |
| Odoo series | `19.0` | Đã kiểm tra runtime (E1) |
| Edition | Community | Kết luận gián tiếp từ module và license (E2); chưa có lệnh in trực tiếp edition |
| Database | `odoo` | Theo môi trường khảo sát PMP-40 |
| PostgreSQL | 15.x | Theo môi trường khảo sát PMP-40 |
| Môi trường chạy | Docker Compose | Theo môi trường PMP-50/PMP-40 |
| Addon dự kiến | `erp_sign_student` | Định hướng triển khai, chưa phải addon hoàn chỉnh |

Image Docker và tên file cấu hình Compose (`docker-compose.yml` theo PMP-40 hay `compose.yaml`) chưa được đối chiếu trực tiếp trong báo cáo này nên không ghi như kết quả đã xác minh.

### 4.1. Module liên quan

| Module | Trạng thái ghi nhận | Nhận xét |
|---|---|---|
| `base` | Có | Module nền tảng |
| `mail` | Installed | Hỗ trợ thông báo và lịch sử |
| `portal` | Installed | Hỗ trợ cơ chế portal |
| `sale` | Installed | Có thể phục vụ tích hợp nghiệp vụ |
| `hr` | Uninstalled | Cài đặt được khi cần và được duyệt |
| `purchase` | Uninstalled | Cài đặt được khi cần và được duyệt |
| `sign` | Uninstallable | Module Sign chính thức thuộc Enterprise, không cài được trên môi trường Community khảo sát |
| `documents` | Không xuất hiện trong môi trường khảo sát | Không xem là thành phần có sẵn |
| `queue_job` | Không xuất hiện trong môi trường khảo sát | Dependency cần xem xét nếu có nhu cầu |
| `sign_oca` | Installed để khảo sát | Module bên thứ ba thuộc OCA, không phải module native của Odoo |

`sign_oca` được cài trong môi trường khảo sát để phục vụ PMP-40/PMP-29. Việc cài đặt không đồng nghĩa module được chọn cho sản phẩm hoặc được commit vào addon của nhóm. Theo baseline PMP-56 hiện hành, stack cho Sign Core là Odoo 19 Community kết hợp addon `erp_sign_student` với dependencies `base` và `mail`. `sign_oca` được giữ làm tài liệu tham khảo khảo sát, không nằm trong dependency baseline.

### 4.2. Ghi chú vận hành phục vụ PMP-41

- Nếu thư mục `custom_addons/` chưa tồn tại khi container khởi động, Odoo có thể ghi nhận `invalid addons directory '/mnt/extra-addons', skipped`. Sau khi tạo thư mục, cần khởi động lại container.
- Khi dùng `odoo shell` trong container, cần truyền thông tin kết nối database từ cấu hình hoặc biến môi trường; nếu thiếu có thể gặp lỗi `no password supplied`.
- Khi viết custom addon, cần kiểm tra API thực tế của Odoo 19 thay vì sao chép ví dụ từ phiên bản cũ; không dùng tên field hoặc API từ tài liệu cũ nếu chưa xác minh trên Odoo 19.

## 5. Tổng hợp kết quả kiểm tra thực tế

Bảng dưới tổng hợp thí nghiệm E1–E10 từ PMP-40. Trạng thái giữ đúng mức độ kiểm chứng; không suy diễn từ việc module xuất hiện hoặc cài đặt thành công.

| ID | Nội dung | Trạng thái | Kết quả và giới hạn |
|---|---|---|---|
| E1 | Version Odoo | Đã chạy – có kết quả | Odoo Server `19.0-20261203`; `release.series = 19.0`. |
| E2 | Module có sẵn | Đã chạy – có kết quả | `sign`: `uninstallable`, license `OEEL-1`. `mail`, `sale`, `portal`: `installed`. Trước khi cài `sign_oca`, không tìm thấy model Sign trong `ir.model`. |
| E3 | Thư viện PDF | Đã chạy – có kết quả | ReportLab 4.1.0 có trong môi trường. `pypdf`/`PyPDF2` chưa kiểm. |
| E4 | `ir.attachment.checksum` | Đã chạy – có kết quả | Checksum dài 40 ký tự hex; giá trị đổi khi nội dung file đổi và khớp `sha1sum` bên ngoài trong phạm vi kiểm tra. Không thay thế yêu cầu SHA-256 của dự án. |
| E5 | Mail tracking | Đã chạy – chưa kết luận | Kiểm tra tracking trên `res.partner` qua shell; chưa kiểm actor, lý do và model nghiệp vụ Sign. |
| E6 | Phân quyền | Đã chạy – có kết quả trong phạm vi thử nghiệm | Kiểm tra ACL và access denied trên `crm.tag`, không phải model Sign. Chưa chứng minh quyền file theo bản ghi, RPC, export, download. |
| E7 | Cài `sign_oca` | Đã chạy – một phần | Quan sát `installed`, `19.0.1.0.1`, AGPL-3, phụ thuộc `portal`; có 10 model `sign.oca.*`, 3 nhóm quyền, sequence `SECUR_SIGN`. Chưa có ảnh log cài đặt. Cài đặt không đồng nghĩa đã kiểm thử luồng ký. |
| E8 | Cron | Đã chạy – một phần | Mở danh sách Scheduled Actions (19 mục); chưa tạo, chạy hay kiểm tra retry. |
| E9 | Luồng ký `sign_oca` | Đã chạy – một phần | Tạo Sign Request Draft kèm PDF qua giao diện; bản ghi còn sau khi khởi động lại Docker; giao diện hiển thị Sent/Draft/Signed và nút Send, Cancel. Chưa kiểm tra template, người ký, gửi lời mời, ký qua portal, từ chối, hết hạn, token đã dùng. |
| E10 | Rollback, race | Đã chạy – một phần | BEGIN/ROLLBACK bằng psql trên DB tạm `e10_scratch`; chưa kiểm tra ORM, khóa dòng, hai giao dịch đồng thời hay ký–thu hồi. |

### 5.1. Kết luận từ E1–E10

- Odoo đang dùng là 19.0. Kết luận Community suy ra gián tiếp từ E2, không phải kết quả in trực tiếp edition.
- Module Sign chính thức không khả dụng: `sign` là `uninstallable`, license `OEEL-1`.
- `sign_oca` cài thành công, nhưng minh chứng hiện có chưa gồm ảnh log cài đặt.
- E4: checksum `ir.attachment` khớp SHA-1 tính độc lập bằng `sha1sum`; không kết luận được đáp ứng SHA-256.
- E5 chỉ kiểm tracking trên `res.partner`; E6 chỉ kiểm ACL trên `crm.tag`. Không suy rộng thành kiểm thử đầy đủ cho model Sign.
- E8 mới mở danh sách Scheduled Actions; E9 mới tạo request Draft kèm PDF; E10 chỉ là BEGIN/ROLLBACK SQL trên database tạm.
- Odoo có nền ORM, attachment, mail, portal, ACL để phát triển custom addon.
- Tracking, quyền file theo bản ghi và xử lý đồng thời vẫn cần kiểm tra bổ sung.
- Kết quả chưa đủ bằng chứng không được ghi là Pass.

## 6. Đánh giá khả năng đáp ứng của Odoo Community

### 6.1. Community và Enterprise

Module `sign` chính thức có license `OEEL-1` và trạng thái `uninstallable` trên môi trường khảo sát. Từ E2 có thể kết luận gián tiếp môi trường không dùng được module Sign Enterprise; báo cáo không có lệnh riêng in trực tiếp edition.

| Thành phần | Thuộc về | Ghi chú |
|---|---|---|
| App Sign (`sign`) | Enterprise | `uninstallable`, `OEEL-1` (E2); tài liệu Odoo Sign chỉ tham khảo hành vi |
| `mail`, `portal`, `sale`, `hr`, `purchase` | Community (core) | LGPL-3 (E2) |
| `ir.attachment`, `ir.cron`, ORM, ACL | Community (core) | E4, E6, E8 |
| `sign_oca` | Bên thứ ba (OCA) | AGPL-3; cần duyệt dependency và license (GAP-10) |
| `documents`, `queue_job` | Không có trên instance | E2 |

Do đó:

- Không xem module Sign Enterprise là chức năng native cài được trên môi trường hiện tại.
- Tài liệu Enterprise không dùng để kết luận Community có cùng chức năng.
- Nếu cần luồng Sign trên Community, dự án phải xem xét phương án custom hoặc module bên thứ ba sau khi được duyệt.

README và EXAMPLES ghi "sign không có trong kho Community public đã kiểm tra", trong khi PMP-40 ghi nhận có `sign_oca` của OCA. Hai nhận định không mâu thuẫn nếu "kho Community public" là kho của Odoo và OCA là bên thứ ba; nên Leader thống nhất cách ghi khi chốt G0.

### 6.2. Năng lực nền của Odoo Community

| Năng lực | Đối tượng/thành phần | Đánh giá | Phân loại | Căn cứ |
|---|---|---|---|---|
| ORM, field, constraint, giao dịch | `models.Model`, API ORM | Có nền để xây model và quy tắc nghiệp vụ | Native | `[SRC-ODOO]`, PMP-40 |
| Lưu file và checksum | `ir.attachment` | Có checksum SHA-1; cần bổ sung SHA-256 nếu yêu cầu | Native + Custom | E4 |
| Thông báo, lịch sử | `mail.thread`, `mail.activity.mixin`, `mail.template` | Có module mail; tracking theo yêu cầu chưa kết luận đầy đủ | Native + Custom | E2, E5 |
| Phân quyền | `res.groups`, `ir.model.access`, `ir.rule` | ACL hoạt động trong phạm vi kiểm tra; cần group, ACL, rule riêng cho model mới | Native + Custom | E6 |
| Link truy cập có token | `portal`, `portal.mixin` | Có portal; cơ chế token của OCA mới đọc từ source | Native + OCA | E2, `[SRC-OCA]` |
| Tác vụ nền | `ir.cron` | Có Scheduled Actions; chưa kiểm tra thực thi và retry | Native + Custom | E8 |
| Sinh PDF | ReportLab | Có thư viện trong môi trường | Thư viện nền | E3 |
| Khóa chống race | Khóa dòng PostgreSQL | Phải thiết kế và kiểm thử theo nghiệp vụ | Custom | E10 chưa kiểm tra race |
| Idempotency | Unique constraint và khóa nghiệp vụ | Phải thiết kế theo yêu cầu | Custom | `[YC]` |
| Audit append-only | Model log chỉ ghi thêm | Chưa có bằng chứng đáp ứng đầy đủ | Custom | `[YC]`, `[SRC-OCA]` |

### 6.3. Model, field, action và thành phần kỹ thuật đã xác minh

Bảng phân biệt thành phần ghi nhận từ runtime với thành phần chỉ đọc từ source. Tên field hoặc action đọc từ source không phải bằng chứng đã kiểm thử runtime. XML ID chưa xác minh giữ Pending.

| Thành phần | Nội dung ghi nhận | Nguồn/mức độ | XML ID |
|---|---|---|---|
| `ir.attachment` | Field `checksum`; giá trị quan sát dài 40 ký tự hex, khớp SHA-1 | `[RUN]` E4 | Pending |
| `res.partner` | Đối tượng dùng để kiểm tra mail tracking | `[RUN]` E5 | Pending |
| `crm.tag` | Đối tượng dùng để kiểm tra ACL/access denied | `[RUN]` E6 | Pending |
| `sign.oca.request` | Model Sign Request | `[RUN]` E7 (model tồn tại) | Pending |
| `sign.oca.request.log` | Model log hành động | `[RUN]` E7 (model tồn tại; chưa xác minh bất biến) | Pending |
| `sign.oca.request.signer` | Model người ký | `[RUN]` E7 (model tồn tại) | Pending |
| `sign.oca.template`, `sign.oca.template.item`, `sign.oca.field`, `sign.oca.role` | Model template, mục template, field, vai trò | `[RUN]` E7 (model tồn tại) | Pending |
| `sign.oca.template.generate`, `.generate.multi`, `.generate.signer` | Model sinh yêu cầu từ template | `[RUN]` E7 (model tồn tại) | Pending |
| Nhóm quyền `sign_oca_group_user`, `sign_oca_group_manager`, `sign_oca_group_admin` | Ba nhóm quyền của module | `[RUN]` E7 (tên kỹ thuật); tên hiển thị và phạm vi quyền từng nhóm chưa xác minh trong PMP-40 | Pending |
| Sequence `SECUR_SIGN` | `ir.sequence` phục vụ số thứ tự bảo mật | `[RUN]` E7 (tồn tại); chưa kiểm thử nghiệp vụ | Pending |
| Trạng thái Draft, Sent, Signed, Cancelled | Nhãn hiển thị trên thanh trạng thái | `[RUN]` E9 (giao diện) | — |
| Nút `Send`, `Cancel` | Nút trên giao diện Sign Request | `[RUN]` E9 | Pending |
| Giá trị trạng thái nội bộ (ví dụ `2_signed`, `3_cancel`) và `cancel()` | Ghi nhận khi đọc source | `[SRC-OCA]`, chưa xác minh runtime | — |
| `current_hash`, `signature_hash`, `signed_on`, `access_token`, `secure_sequence_number`, `inalterable_hash`, `altered_hash`, `record_ref`, `is_allow_signature` | Field/thành phần ghi nhận khi đọc source | `[SRC-OCA]`, chưa xác minh runtime | — |
| Menu và action của Sign | `ir.ui.menu`, `ir.actions.*` | Chưa đối chiếu | Pending |

**Giới hạn:** PMP-40 chưa xác minh toàn bộ field, action, XML ID và luồng xử lý của module OCA. Model hoặc nhóm tồn tại trên instance không chứng minh XML ID tương ứng. Dòng Pending không có nghĩa thành phần không tồn tại.

### 6.4. Quan sát về `sign_oca` 19.0

**Theo source `[SRC-OCA]`:**

- Có thành phần template PDF, role và field ký, request và signer.
- Có link portal với `access_token`, log hành động và báo cáo chứng nhận chữ ký.
- Trạng thái request ghi trong source gồm Draft, Sent, Signed, Cancelled (giá trị nội bộ xem mục 6.3).
- Trong phạm vi source đã đọc, chưa thấy trạng thái từ chối và hết hạn theo yêu cầu dự án.
- Hash PDF cuối dùng SHA-1; source có ghi chú TODO liên quan kiểm tra hash.
- Chưa thấy đầy đủ cơ chế hạn token, thứ tự ký, khóa phiên bản, chống ký đồng thời và idempotency.
- Dependency của module là `portal`; license AGPL-3.

**Theo giao diện thực tế `[RUN]` E9:**

- Giao diện Requests cho phép tạo Sign Request Draft và upload PDF.
- Bản ghi còn tồn tại sau khi khởi động lại Docker.
- Hiển thị trạng thái Draft, Sent, Signed và nút Send, Cancel trong phạm vi đã quan sát.
- Chưa kiểm thử gửi lời mời, ký qua portal, từ chối, hết hạn hoặc dùng lại token.

**Kết luận:** Giao diện E9 phù hợp một phần với nhận định về trạng thái trong source, nhưng chưa phải kiểm thử toàn bộ luồng ký. Nhận định "chưa thấy" cần được xác minh trước khi dùng làm căn cứ quyết định.




## 7. Ma trận truy vết Functional Requirements và Fit-Gap

Mục này tổng hợp khả năng đáp ứng của Odoo 19 Community và module bên thứ ba `sign_oca` đối với bảy Functional Requirement của phân hệ Sign. Ma trận được xây dựng bằng cách đối chiếu yêu cầu nghiệp vụ, kết quả khảo sát PMP-40 và quan hệ truy vết chính sách trong PMP-56 hiện hành trên `main`. 

**Nguồn đối chiếu:**

- PMP-56 hiện hành trên `main`: baseline chính sách DEC-01 đến DEC-13 và Business Rules Register BRR-01 đến BRR-45.
- Các mã PEN và trạng thái Resolved/Deferred trong bản PMP-56 v0.6 chỉ được giữ như dữ liệu lịch sử phiên bản, không dùng làm trạng thái hiện hành.
- PMP-40 v0.4 – Preliminary: cung cấp kết quả khảo sát E1–E10 và phân tích Fit-Gap.
- `REQUIREMENTS.md`: cung cấp yêu cầu nghiệp vụ và yêu cầu AI của dự án.

### 7.1. Quy ước và nguyên tắc truy vết

| Nhãn | Ý nghĩa |
|---|---|
| BRR | Business Rules Register; mã đầy đủ có tiền tố `SIG-G0-BRR-` |
| DEC | Decision; mã đầy đủ có tiền tố `SIG-G0-DEC-` |

| UR | User Requirement |
| FR | Functional Requirement |
| MF | Main Flow |
| RQ | Requirement chi tiết |
| AC | Acceptance Criteria |
| `[RUN]` | Có kiểm tra runtime trong phạm vi E1–E10 |
| `[SRC-OCA]` | Ghi nhận từ source OCA, chưa được xác minh đầy đủ bằng runtime |
| `[SRC-ODOO]` | Ghi nhận từ source Odoo |
| `[YC]` | Đối chiếu tài liệu yêu cầu, chưa phải kết quả kiểm thử |

**Nguyên tắc truy vết:**

1. Quan hệ BRR và DEC được đối chiếu với nội dung PMP-56 hiện hành trên `main`; PMP-29 không tự tạo, sửa hoặc phê duyệt chính sách.
2. BRR được trình bày theo nhóm nghiệp vụ chính. Các BRR dùng chung được ghi riêng, không mặc nhiên gán toàn bộ vào từng FR.
3. Cột DEC thể hiện các chính sách có liên quan về mặt nội dung; không phải bằng chứng chức năng đã triển khai hoặc chính sách đã được chủ nghiệp vụ phê duyệt.
4. Các mã PEN và trạng thái PEN trong PMP-56 v0.6 là dữ liệu lịch sử; không sử dụng chúng như trạng thái hiện hành trong ma trận này.
5. FR-06 và FR-07 được đối chiếu với DEC-12 và DEC-13; điều này không có nghĩa chức năng AI đã được kiểm thử trong PMP-29.
6. Khi PMP-56 thay đổi, cần đối chiếu lại nội dung DEC và BRR trước khi phát hành bản PMP-29 tiếp theo.

### 7.2. Ma trận truy vết tổng hợp

| Functional Requirement | UR / Main Flow | BRR theo luồng nghiệp vụ | BRR dùng chung / AI | RQ liên quan | AC liên quan | DEC liên quan theo nội dung PMP-56 hiện hành |
|---|---|---|---|---|---|---|---|
| SIG-FR-01 – Chuẩn bị hồ sơ và tuyến ký | SIG-UR-01 / SIG-MF-01 | BRR-01 đến BRR-06 | BRR-30 đến BRR-35 là nhóm quy tắc dùng chung; không gán toàn bộ nhóm này riêng cho FR-01 | SIG-RQ-CORE-01 | SIG-AC-01 | DEC-03, DEC-05, DEC-07, DEC-08, DEC-11 |
| SIG-FR-02 – Phát hành lời mời và xác minh người ký | SIG-UR-02 / SIG-MF-02 | BRR-07 đến BRR-12 | BRR-30 đến BRR-35 là nhóm quy tắc dùng chung; không gán toàn bộ nhóm này riêng cho FR-02 | SIG-RQ-CORE-02 | SIG-AC-02 | DEC-02, DEC-04, DEC-05, DEC-08 |
| SIG-FR-03 – Xem hồ sơ và thực hiện quyết định ký | SIG-UR-03 / SIG-MF-03 | BRR-13 đến BRR-18 | BRR-30 đến BRR-35 là nhóm quy tắc dùng chung; không gán toàn bộ nhóm này riêng cho FR-03 | SIG-RQ-CORE-03 | SIG-AC-03 | DEC-01, DEC-02, DEC-03, DEC-06, DEC-07, DEC-08, DEC-09, DEC-10 |
| SIG-FR-04 – Hoàn tất tuyến và lưu bộ chứng cứ | SIG-UR-04 / SIG-MF-04 | BRR-19 đến BRR-24 | BRR-30 đến BRR-35 là nhóm quy tắc dùng chung; không gán toàn bộ nhóm này riêng cho FR-04 | SIG-RQ-CORE-04 | SIG-AC-04 | DEC-06, DEC-07, DEC-09, DEC-11 |
| SIG-FR-05 – Từ chối, hết hạn hoặc thu hồi hồ sơ ký | SIG-UR-05 / SIG-MF-05 | BRR-25 đến BRR-29 | BRR-30 đến BRR-35 là nhóm quy tắc dùng chung; không gán toàn bộ nhóm này riêng cho FR-05 | SIG-RQ-CORE-05 | SIG-AC-05 | DEC-04, DEC-05, DEC-06, DEC-08, DEC-09 |
| SIG-FR-06 – AI-01: Trích điều khoản và thông tin quan trọng trước ký | SIG-UR-06 / SIG-MF-06 | BRR-36, BRR-37, BRR-40 đến BRR-45 | BRR-30 đến BRR-35 là nhóm quy tắc dùng chung cần đối chiếu theo phạm vi nghiệp vụ | SIG-AI-01-RQ-01 đến SIG-AI-01-RQ-10; liên kết CORE-01 và CORE-03 theo RTM | SIG-AC-06 | DEC-08, DEC-12 |
| SIG-FR-07 – AI-02: Đánh dấu sai khác điều khoản so với playbook đã duyệt | SIG-UR-07 / SIG-MF-07 | BRR-38 đến BRR-45 | BRR-30 đến BRR-35 là nhóm quy tắc dùng chung cần đối chiếu theo phạm vi nghiệp vụ | SIG-AI-02-RQ-01 đến SIG-AI-02-RQ-10; liên kết CORE-01 và CORE-03 theo RTM | SIG-AC-07 | DEC-08, DEC-13 |

**Giải thích phạm vi ma trận:**

- BRR-01 đến BRR-29 là các nhóm quy tắc theo năm luồng CORE.
- BRR-30 đến BRR-35 là nhóm quy tắc dùng chung; phạm vi ảnh hưởng cần được đọc cùng nội dung từng BRR trong PMP-56.
- BRR-36 đến BRR-45 liên quan các yêu cầu AI theo PMP-56.
- DEC-12 và DEC-13 có liên kết mở rộng đến FR-01 và FR-03 trong RTM. Đây là quan hệ truy vết chính sách, không phải kết luận rằng AI đã được khảo sát hoặc kiểm thử trong PMP-29.
- PMP-56 hiện hành không sử dụng bảng PEN v0.6 làm trạng thái hiện hành. Các PEN-01..16 và trạng thái Resolved/Deferred chỉ được xem là lịch sử của PMP-56 v0.6.
- Baseline DEC-01..13 được dùng cho phân tích và thiết kế PoC theo PMP-56 hiện hành; chưa thay thế xác nhận chính thức của chủ nghiệp vụ.

### 7.3. Đánh giá khả năng đáp ứng theo Functional Requirement

| Functional Requirement | Nền tảng Odoo 19 Community | Khả năng `sign_oca` | Phần cần Custom hoặc xác minh | Kết quả Fit-Gap |
|---|---|---|---|---|
| SIG-FR-01 – Chuẩn bị hồ sơ và tuyến ký | Có ORM, attachment, mail và ACL làm nền để phát triển quản lý hồ sơ và tuyến ký. E4 xác minh checksum SHA-1 trên attachment; chưa có SHA-256 theo yêu cầu dự án. | `[SRC-OCA]` có template, request, signer và role; `[RUN]` E7 xác nhận các model `sign.oca.*` tồn tại. | Snapshot/version tài liệu, SHA-256, khóa phiên bản, thứ tự ký, kiểm tra người ký và thời hạn ký. | OCA + Custom + Pending |
| SIG-FR-02 – Phát hành lời mời và xác minh người ký | Có mail và portal làm nền để phát triển thông báo và cơ chế truy cập. Chưa kiểm thử đầy đủ quy trình gửi lời mời. | `[SRC-OCA]` ghi nhận portal và `access_token`; chưa có kiểm thử runtime đầy đủ về gửi lời mời và xác minh người ký. | Hạn token, chống dùng lại token, giới hạn lần thử, xác minh danh tính, phát hành lại lời mời và chống trùng người ký. | Custom + Pending |
| SIG-FR-03 – Xem hồ sơ và thực hiện quyết định ký | Có thể phát triển controller, view và xử lý nghiệp vụ bằng ORM. E6 chỉ kiểm tra ACL trên `crm.tag`, không phải model Sign. | `[RUN]` E9 xác nhận giao diện tạo Sign Request Draft, upload PDF và hiển thị một số trạng thái/nút. Chưa kiểm thử ký qua portal. | Kiểm tra đúng người, đúng lượt, từ chối, khóa phiên bản, idempotency, chống ký lặp, xử lý đồng thời và ngăn AI tự thực hiện hành động ký. | OCA + Custom + Pending |
| SIG-FR-04 – Hoàn tất tuyến và lưu bộ chứng cứ | Có attachment, ACL và nền tảng để phát triển bộ chứng cứ. E4 mới xác minh SHA-1; E6 chưa chứng minh quyền file theo bản ghi. | `[SRC-OCA]` ghi nhận PDF kết quả, log và thành phần hash; chưa xác minh đầy đủ tính bất biến và quy trình lưu trữ. | SHA-256, audit append-only, liên kết hồ sơ nguồn, quyền tải file theo bản ghi, chống callback lặp và tích hợp Documents nếu được duyệt. | OCA + Custom + Integration + Pending |
| SIG-FR-05 – Từ chối, hết hạn hoặc thu hồi hồ sơ ký | Có ORM và cron làm nền để xây dựng state machine và xử lý thời hạn. E8 mới kiểm tra danh sách Scheduled Actions, chưa kiểm tra cron thực thi. | `[SRC-OCA]` ghi nhận trạng thái Cancelled và phương thức `cancel()`; chưa kiểm thử đầy đủ từ chối, hết hạn và thu hồi. | Trạng thái từ chối, lý do, actor, hết hạn, thu hồi, hồ sơ thay thế, khóa giao dịch và xử lý lượt ký đến muộn. | Custom + Pending |
| SIG-FR-06 – AI-01: Trích điều khoản và thông tin quan trọng trước ký | Odoo Community có thể làm nền để tích hợp thành phần xử lý tài liệu, nhưng PMP-29 chưa đánh giá tính khả thi AI. | PMP-29 chưa khảo sát hoặc kiểm thử khả năng AI của `sign_oca`. | Trích xuất điều khoản, nguồn trích dẫn, schema, model nội bộ, dữ liệu đánh giá và ngưỡng Extraction theo yêu cầu AI. | AI + Custom; DEC-12: Conditional Go thiết kế, No-Go huấn luyện (0/500) |
| SIG-FR-07 – AI-02: Đánh dấu sai khác điều khoản so với playbook đã duyệt | Có thể phát triển chức năng đối chiếu bằng thành phần AI riêng; PMP-29 chưa kiểm thử. | PMP-29 chưa khảo sát hoặc kiểm thử khả năng AI của `sign_oca`. | Quản lý phiên bản playbook, đối chiếu sai khác, giải thích kết quả, model nội bộ, dữ liệu đánh giá và ngưỡng Classification. | AI + Custom; DEC-13: Conditional Go thiết kế, No-Go huấn luyện (0/2.000, chưa có playbook duyệt) |

**Giới hạn đánh giá:**

1. Khả năng Odoo Community trong bảng là đánh giá về nền tảng kỹ thuật, không đồng nghĩa chức năng nghiệp vụ đã hoàn thành.
2. Khả năng `sign_oca` được phân biệt giữa source và runtime. Model tồn tại hoặc giao diện hiển thị không chứng minh toàn bộ luồng ký hoạt động đúng.
3. Các hạng mục Custom là khoảng trống cần thiết kế hoặc kiểm chứng thêm; không phải mã nguồn đã được xây dựng trong PMP-29.
4. FR-06 và FR-07 mới được đối chiếu ở mức yêu cầu tài liệu. Cần sử dụng kết quả đánh giá từ các nhiệm vụ AI liên quan trước khi kết luận tính khả thi.
5. Trạng thái Fit-Gap không thay thế trạng thái nghiệm thu của từng nhiệm vụ triển khai hoặc kiểm thử.

### 7.4. Đối chiếu trạng thái chính sách và giới hạn kết luận

Theo PMP-56 hiện hành trên nhánh `main`:

- Sign Core: **Go cho phân tích và thiết kế trong phạm vi PoC**. Triển khai nghiệp vụ chính thức vẫn chờ xác nhận của chủ nghiệp vụ hoặc người được ủy quyền.
- AI-01 và AI-02: **Conditional Go cho thiết kế và chuẩn bị dữ liệu; No-Go cho huấn luyện** khi chưa đáp ứng điều kiện dữ liệu và các Gate tương ứng.
- 13 quyết định DEC-01 đến DEC-13 là baseline phân tích/thiết kế PoC trên cơ sở thống nhất nội bộ nhóm; chưa thay thế phê duyệt chính thức của chủ nghiệp vụ.
- **Gate G0 toàn dự án chưa Passed.** Không suy diễn trạng thái Go/Conditional Go của từng phạm vi thành nghiệm thu toàn dự án.
- PMP-56 hiện hành không dùng bảng PEN-01..16 của v0.6 làm trạng thái hiện hành. Nếu cần nhắc lại, các PEN cũ chỉ được ghi rõ là dữ liệu lịch sử của PMP-56 v0.6.

Không có nội dung nào trong PMP-29 tự chuyển quyết định sang trạng thái được chủ nghiệp vụ xác nhận. Việc PR được review/merge hoặc task chuyển Done không tự động chứng minh G0 đã Passed.

### 7.5. Kết luận Fit-Gap từ ma trận

1. Năm FR nghiệp vụ CORE có thể sử dụng nền tảng Odoo Community để phát triển, nhưng vẫn còn khoảng trống về xác minh người ký, thứ tự ký, phiên bản tài liệu, audit, quyền truy cập và xử lý đồng thời.
2. `sign_oca` có các thành phần kỹ thuật có thể tham khảo hoặc đánh giá kế thừa. Tuy nhiên, kết quả runtime E7–E9 chưa đủ để xác nhận module đáp ứng toàn bộ yêu cầu nghiệp vụ, bảo mật và chính sách của dự án.
3. Hai FR AI chưa thuộc phạm vi kiểm thử của PMP-29. Cần sử dụng kết quả đánh giá riêng từ các nhiệm vụ AI liên quan trước khi xác định phương án triển khai.
4. Các chính sách ảnh hưởng đến phương án kỹ thuật đã được chọn cho thiết kế PoC; vẫn phải được xác nhận trước implementation.
5. Quan hệ BRR, DEC và PEN trong mục này phục vụ truy vết giữa yêu cầu và chính sách; nếu phát hiện khác biệt giữa Business Rules Register và RTM PMP-56, cần đồng bộ tài liệu nguồn trước khi xem ma trận là cơ sở chính thức.
6. Ma trận này là phần tổng hợp Fit-Gap phục vụ PMP-29, không thay thế RTM chi tiết trong PMP-56 hoặc các tài liệu đặc tả UR tương ứng.
7. Stack kỹ thuật theo DEC-11 của PMP-56 hiện hành là baseline cho phân tích/thiết kế PoC; không đồng nghĩa implementation đã được xác nhận hoặc G0 đã Passed.


## 8. Danh sách Gap và Pending

| ID | Nội dung | Mức độ | Đề xuất xử lý |
|---|---|---|---|
| GAP-01 | Sign native thuộc Enterprise, không cài được trên Community khảo sát | Cao | Không dùng làm phương án trên môi trường hiện tại |
| GAP-02 | Checksum hiện có là SHA-1, chưa đáp ứng SHA-256 | Trung bình | Bổ sung SHA-256 riêng trong custom addon |
| GAP-03 | Chưa xác minh đầy đủ từ chối, hết hạn và thu hồi | Cao | Thiết kế state machine, lưu lý do và actor |
| GAP-04 | Chưa xác minh đầy đủ thứ tự ký và hạn token | Cao | Xây quy tắc tuyến ký và thời hạn theo DEC-03/04 (Adopted for PoC) |
| GAP-05 | Chưa có bằng chứng về chống ký lặp và xử lý đồng thời | Cao | Thiết kế idempotency, unique constraint, khóa giao dịch |
| GAP-06 | Audit append-only và mail tracking chưa xác minh đầy đủ | Trung bình | Thiết kế model log riêng; kiểm tra tracking qua giao diện |
| GAP-07 | Chưa chứng minh quyền truy cập file theo bản ghi | Cao | Kiểm thử ACL, record rule, RPC, export, download |
| GAP-08 | `documents` và `queue_job` không có trong môi trường | Trung bình | Dùng attachment và cron nếu phù hợp; dependency bổ sung phải được duyệt |
| GAP-09 | Phương thức ký đã chọn cho PoC nhưng chưa được xác nhận; giá trị pháp lý ngoài phạm vi | Cao | Theo DEC-01/10: ký ảnh có OTP SMS/Email, không tích hợp nhà cung cấp ký số; chờ xác nhận trước implementation |
| GAP-10 | `sign_oca` có dependency và license khác định hướng addon nhóm | Trung bình | Theo baseline PMP-56 hiện hành: không chọn làm dependency baseline; giữ làm tài liệu tham khảo |
| GAP-11 | Hai yêu cầu AI chưa được khảo sát kỹ thuật trong PMP-29 | Cao | Theo track AI riêng (PMP-32/47/48/49) |
| GAP-12 | OTP SMS/Email theo DEC-01/02 chưa được khảo sát trong E1–E10 | Cao | Khảo sát gateway SMS, cấu hình email và kiểm thử từng kênh ở task triển khai |

## 9. Baseline G0 và các nội dung còn cần xác nhận

Đối chiếu theo PMP-56 hiện hành trên `main`. PMP-29 tổng hợp chính sách phục vụ Fit-Gap và thiết kế PoC, không tự phê duyệt chính sách hoặc thay thế xác nhận của chủ nghiệp vụ.

| Mã quyết định | Chủ đề | Baseline hiện hành dùng cho phân tích/thiết kế |
|---|---|---|
| SIG-G0-DEC-01 | Phương thức ký | Ký ảnh có xác minh OTP; không gọi là chữ ký số có chứng thư. |
| SIG-G0-DEC-02 | Xác minh người ký | Xác minh theo vai trò và phương thức được cấu hình; kiểm tra quyền trước khi cho phép thao tác. |
| SIG-G0-DEC-03 | Tuyến ký | Ký tuần tự theo thứ tự người ký đã xác định. |
| SIG-G0-DEC-04 | Thời hạn | Quản lý thời hạn lời mời, OTP và hồ sơ theo chính sách hiện hành; hết hạn không tự tạo quyền ký mới. |
| SIG-G0-DEC-05 | Cấp lại và thay đổi tài liệu | Phân biệt cấp lại lời mời với phát hành phiên bản/hồ sơ thay thế; token cũ không được dùng để ký lại. |
| SIG-G0-DEC-06 | Vòng đời và thu hồi | Quản lý trạng thái, từ chối, hết hạn và thu hồi; lưu tác nhân, lý do và không mở lượt mới sau trạng thái kết thúc. |
| SIG-G0-DEC-07 | Hoàn tất và chứng cứ | Chỉ hoàn tất khi đủ lượt ký và chứng cứ; ghi nối tiếp, bảo toàn lịch sử và hỗ trợ đối chiếu SHA-256. |
| SIG-G0-DEC-08 | Phân quyền | Default deny; kiểm tra quyền tại server cho thao tác, URL trực tiếp, file, export và tác vụ nền. |
| SIG-G0-DEC-09 | Xung đột và chống trùng | Xử lý nguyên tử các thao tác đồng thời; bảo đảm idempotency và đối soát khi kết quả giao dịch chưa rõ. |
| SIG-G0-DEC-10 | Giới hạn pháp lý | Chỉ mô tả đúng phương thức ký ảnh có OTP; không tuyên bố định danh pháp lý, chữ ký số có chứng thư hoặc tuân thủ khi chưa có căn cứ. |
| SIG-G0-DEC-11 | Lưu file và tích hợp | Dùng Odoo 19 Community với addon `erp_sign_student`, dependencies `base`, `mail`; lưu file nội bộ qua `ir.attachment`, SHA-256 riêng và quản lý trạng thái trao đổi với phân hệ nguồn. |
| SIG-G0-DEC-12 | AI-01 | Chỉ trích xuất từ tài liệu được phép, đúng phiên bản; kết quả có trường/điều khoản, độ tin cậy và trang/đoạn nguồn; phân biệt absent với abstained. |
| SIG-G0-DEC-13 | AI-02 | Chỉ đối chiếu với playbook đã được duyệt, còn hiệu lực và có phiên bản; kết quả có nhãn, căn cứ và độ tin cậy. |

**Trạng thái G0 hiện hành:**

- Sign Core: Go cho phân tích và thiết kế trong phạm vi PoC; implementation chính thức chờ xác nhận.
- AI-01/AI-02: Conditional Go cho thiết kế và chuẩn bị dữ liệu; No-Go cho huấn luyện khi chưa đủ điều kiện dữ liệu và Gate.
- Gate G0 toàn dự án chưa Passed.
- Các PEN-01..16 và trạng thái Resolved/Deferred được ghi trong PMP-56 v0.6 chỉ là dữ liệu lịch sử của phiên bản đó, không phải trạng thái hiện hành. Không dùng số liệu 13/16 Resolved và 3/16 Deferred để mô tả baseline PMP-56 hiện hành.

**Nguyên tắc:** Baseline dùng cho PoC không đồng nghĩa với xác nhận chính thức của chủ nghiệp vụ. PR được Approve/Merge hoặc task chuyển Done không tự động đồng nghĩa Gate G0 đã Passed.

## 10. Phương án kỹ thuật và phạm vi PoC đề xuất

### 10.1. So sánh phương án

| Tiêu chí | Phương án A – Kế thừa `sign_oca` và Custom | Phương án B – Xây model riêng |
|---|---|---|
| Nền tảng | Odoo Community và `sign_oca` | Odoo Community, `base`, `mail` |
| Dependency | Thêm `portal` và module `sign_oca` | Theo định hướng `base`, `mail` của addon nhóm |
| License | `sign_oca`: AGPL-3 | LGPL-3 theo manifest khởi điểm trong `CUSTOMIZATION.md` |
| Thành phần kế thừa | Template, request, signer, portal theo source | ORM, mail, attachment, ACL |
| Phần cần phát triển | Các Gap nghiệp vụ và bảo mật còn thiếu | Model, workflow, trạng thái, giao diện ký, portal, ghi nhận chữ ký trên PDF và cơ chế nghiệp vụ |
| Rủi ro | Phụ thuộc module ngoài và license; hành vi chưa kiểm thử đầy đủ | Khối lượng phát triển và kiểm thử lớn |
| Trạng thái theo DEC-11 | Không nằm trong dependency baseline hiện hành | Odoo 19 Community + `erp_sign_student` (`base`, `mail`) |

### 10.2. Phương án theo baseline DEC-11

**Phương án B** được chọn cho thiết kế PoC (Adopted for PoC, chưa Confirmed): Odoo 19.0 Community kết hợp addon `erp_sign_student`, ưu tiên dependency `base` và `mail`.

`sign_oca` không được chọn làm dependency baseline vì:

- License AGPL-3, khác định hướng LGPL-3 của addon nhóm.
- Phụ thuộc `portal`.
- Luồng nghiệp vụ cốt lõi chưa được kiểm chứng đầy đủ (E7–E9).

Kết quả khảo sát OCA tại mục 5 và 6 được giữ nguyên làm tài liệu tham khảo kỹ thuật. Nhóm phải tự xây và kiểm thử giao diện ký, cơ chế truy cập cho người ký và ghi nhận chữ ký trên PDF; đây là khối lượng đáng kể. Cách cung cấp truy cập cho người ký bên ngoài trong phạm vi `base`/`mail` cần được xác định ở thiết kế. Thay đổi kiến trúc hoặc thêm dependency phải qua quyết định mới.

### 10.3. Phạm vi PoC đề xuất

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Ký ảnh có OTP SMS hoặc Email, kiểm thử riêng từng kênh | Chữ ký số, chứng thư, nhà cung cấp ký số |
| Hồ sơ, lượt ký, ký tuần tự | Ký song song hoặc kết hợp |
| Lời mời 7 ngày, hồ sơ 30 ngày (cấu hình được) | Retention pháp lý dài hạn |
| Từ chối, hết hạn, thu hồi theo DEC-06 | Phê duyệt thu hồi nhiều cấp |
| Bốn vai trò, quyền kiểm tra tại server | Cấp quyền ngoài ma trận phân quyền |
| SHA-256, snapshot, audit append-only | Tuyên bố giá trị pháp lý |
| Idempotency và xử lý ký–thu hồi đồng thời | Triển khai production |
| Lưu file bằng `ir.attachment` (tạm thời) | Tuyên bố đã tích hợp Documents (Gap/Pending) |
| Kiểm thử cài đặt, nâng cấp, các luồng CORE | Hai chức năng AI thuộc track riêng |

Việc demo OTP qua Email hoặc SMS chỉ được thực hiện sau khi hoàn tất kiểm chứng riêng từng kênh tại nhiệm vụ triển khai tương ứng. Nếu chưa có SMS gateway thật, không được tuyên bố kênh SMS đã hoạt động; kênh Email cũng phải có kết quả kiểm thử thực tế trước khi được ghi nhận là đã kiểm chứng. Implementation nghiệp vụ chỉ bắt đầu sau khi có xác nhận của chủ nghiệp vụ hoặc người được ủy quyền.

### 10.4. Kiểm chứng bổ sung đề xuất cho giai đoạn triển khai

Các việc dưới đây là kiểm chứng đề xuất cho các task triển khai, không phải điều kiện thực hiện lại E1–E10 trong PMP-29. Chỉ ghi "đã kiểm chứng" khi có kết quả thật, đủ phạm vi.

| Ưu tiên | Việc | Mục đích |
|---|---|---|
| P1 | E9 mở rộng (chỉ khi cần tham khảo hành vi `sign_oca`): template, signer, gửi, ký qua portal, token cũ, đổi file sau khi gửi | Làm rõ các nhận định "chưa thấy" ở mục 6.4 |
| P0 | E10: hai phiên PostgreSQL cùng khóa một dòng; thử cancel đồng thời với ký | Cơ sở cho GAP-05 |
| P0 | Kiểm edition trực tiếp (ví dụ xác nhận không có `web_enterprise`) | Hoàn tất phân biệt Community/Enterprise |
| P0 | E7: ảnh log cài đặt; xác nhận trạng thái Git của `custom_addons/sign_oca` | Không commit mã OCA khi chưa có quyết định |
| P1 | E6 mở rộng trên model Sign: RPC, export, download | GAP-07 |
| P1 | E5: đọc `author_id` của `mail.message`; thử model có `tracking=True` | GAP-06 |
| P1 | E8: tạo `ir.cron` thử, chạy, xem log/lỗi | GAP-08 |
| P2 | Upgrade, multi-company, hiệu năng | Mục 13 |

## 11. Đề xuất triển khai Sprint 3

Bảng dưới giữ các nhiệm vụ liên quan theo cấu trúc bàn giao trước đó; các trạng thái không được kiểm tra trực tiếp ở Jira trong lần cập nhật này được ghi là snapshot lịch sử, không dùng làm trạng thái hiện hành. PMP-29 hiện thuộc Sprint 3 theo Jira. PMP-41 hiện có PR #49 đang Open trên GitHub; Jira PMP-41 vẫn hiển thị In Progress tại thời điểm rà soát.

| Nhiệm vụ | Người phụ trách | Trạng thái | Nội dung (theo bàn giao) | Gap/Pending liên quan (đề xuất) |
|---|---|---|---|---|
| PMP-30 (PoC-02) | Tuấn | Chưa đối chiếu Jira | Hồ sơ PDF, hai người duyệt, ACL, hạn/thu hồi; cha của PMP-42–44 | GAP-03, 04, 07 |
| PMP-31 (PoC-03) | Thành | Chưa đối chiếu Jira | Checksum, snapshot, audit, idempotency, xung đột; cha của PMP-45–46 | GAP-02, 05, 06 |
| PMP-41 | Tuấn | Jira: In Progress; PR #49: Open, đang chờ review | Khởi tạo addon `custom_addons/erp_sign_student`; `base`/`mail`, manifest, imports, model/menu/form/ACL, install/upgrade | DEC-11; technical bootstrap, chưa phải Sign hoàn chỉnh |
| PMP-42 | Tuấn | Chưa đối chiếu Jira | Thử nghiệm model hồ sơ và tuyến ký | GAP-03, 04 |
| PMP-43 | Tuấn | Chưa đối chiếu Jira | Thử nghiệm workflow và giao diện duyệt | GAP-03, 05 |
| PMP-44 | Tuấn | Chưa đối chiếu Jira | Phân quyền server, thứ tự ký, CRUD/RPC/export/download, multi-company, thu hồi group | GAP-04, 07; DEC-03, DEC-08 |
| PMP-45 | Thành | Chưa đối chiếu Jira | Thử nghiệm toàn vẹn tài liệu và checksum | GAP-02, 05 |
| PMP-46 | Thành | Chưa đối chiếu Jira | Thử nghiệm audit trail và bộ chứng cứ | GAP-06; DEC-07 |
| PMP-51 | Thành | To Do | Tổng hợp SRS v0.1, NFR, INT, G0, Fit-Gap và ma trận truy vết | Nhận đầu vào từ báo cáo này |
| PMP-52 | Phúc | Chưa đối chiếu Jira | Test tích hợp PoC, install/upgrade, 5 CORE, ACL, checksum, audit, transaction; Pass/Fail/Blocked | Toàn bộ lát cắt PoC |
| PMP-54 | Thành | In Review | NFR: bảo mật, hiệu năng, tác vụ nền, toàn vẹn, transaction, usability | GAP-05, 07, 08 |
| PMP-55 | Phúc | To Do | INT: Documents, Employees, Sales, Purchase/provider; nguồn, version, quyền, lỗi, chống trùng | GAP-08; DEC-10 |

Cột cuối là đề xuất ánh xạ của PMP-29, không phải phạm vi đã được giao trên Jira. PMP-29 chỉ cung cấp căn cứ khảo sát, không thay thế các nhiệm vụ triển khai.

## 12. Rủi ro và biện pháp giảm thiểu

| ID | Rủi ro | Mức độ | Biện pháp giảm thiểu |
|---|---|---|---|
| R1 | Kết luận về `sign_oca` dựa một phần trên source, chưa kiểm thử toàn bộ | Trung bình | Bổ sung kiểm thử runtime trước khi quyết định |
| R2 | Tái sử dụng mã hoặc dependency AGPL-3 của `sign_oca` ngoài baseline | Trung bình | Không commit mã OCA; thay đổi phải có quyết định mới |
| R3 | Baseline mới Adopted for PoC, chưa được chủ nghiệp vụ xác nhận | Cao | Chỉ dùng cho thiết kế; implementation Pending |
| R4 | Xử lý đồng thời gây trạng thái không nhất quán | Cao | Thiết kế khóa giao dịch, kiểm thử race |
| R5 | Quyền truy cập file chưa xác minh đầy đủ | Cao | Kiểm thử quyền trên hồ sơ, RPC, export, download |
| R6 | Phương án tự xây (DEC-11) có khối lượng lớn hơn dự kiến | Cao | Ước lượng giao diện ký, truy cập người ký, chữ ký PDF, OTP khi lập kế hoạch |
| R7 | Dùng tài liệu Enterprise để suy luận Community | Cao | Phân biệt rõ edition và nguồn bằng chứng |
| R8 | Thiếu minh chứng đối chiếu cho một số kết quả khảo sát | Trung bình | Dẫn chiếu minh chứng PMP-40, bổ sung khi có kiểm tra mới |
| R9 | Kết quả PMP-40 v0.4 là snapshot khảo sát trước baseline PMP-56 hiện hành | Trung bình | Giữ nguyên E1–E10 làm bằng chứng lịch sử; diễn giải Fit-Gap theo PMP-56 hiện hành, không chạy lại thí nghiệm nếu không có yêu cầu mới |

## 13. Giới hạn khảo sát

- Kết quả phản ánh môi trường Docker của nhóm tại thời điểm khảo sát, không đại diện cho mọi bản cài Odoo 19.
- Kết luận Community là gián tiếp từ module và license trong E2.
- Một số thí nghiệm PMP-40 chỉ hoàn thành một phần hoặc chưa kết luận đầy đủ.
- Cài đặt và quan sát giao diện `sign_oca` không chứng minh toàn bộ luồng ký hoạt động đúng.
- E7 chưa có ảnh log cài đặt; E8 chỉ mở danh sách Scheduled Actions; E9 mới tạo request, upload PDF và kiểm tra persistence; E10 chỉ là BEGIN/ROLLBACK SQL trên database tạm.
- E5 kiểm tra trên `res.partner`, E6 trên `crm.tag`; không suy rộng thành kiểm thử đầy đủ cho model Sign.
- Field và thành phần OCA chỉ đọc từ source không được xem là đã xác minh runtime; XML ID chưa xác minh giữ Pending.
- Chưa kiểm tra đầy đủ multi-company, hiệu năng, nâng cấp và các tình huống bảo mật chuyên sâu.
- Chưa có kết luận pháp lý về phương thức ký hoặc giá trị pháp lý của hồ sơ.
- FR-06 và FR-07 chỉ đối chiếu với tài liệu yêu cầu; không có thử nghiệm AI trong PMP-29.
- Gate G0 chưa Passed; baseline Adopted for PoC không phải Confirmed. OTP SMS/Email chưa được khảo sát. Báo cáo không khẳng định chức năng Sign đã được triển khai hoàn chỉnh.

## 14. Đối chiếu điều kiện nghiệm thu

| Điều kiện nghiệm thu | Đánh giá | Căn cứ |
|---|---|---|
| Có căn cứ cho từng kết luận Fit-Gap | Đáp ứng một phần | Có kết quả RUN, source và tài liệu tham chiếu; một số nội dung chưa kiểm chứng đầy đủ |
| Phân biệt rõ Community và Enterprise | Đáp ứng một phần | `sign` là Enterprise qua E2; kết luận Community là gián tiếp (mục 6.1, 10.4) |
| Không tuyên bố chức năng đã triển khai khi mới khảo sát | Đáp ứng | Báo cáo phân biệt khảo sát, đề xuất và triển khai |
| Không trùng phạm vi addon PMP-41 | Đáp ứng | PMP-29 không tạo hoặc commit mã addon (mục 2.2) |
| Fit-Gap Analysis Report | Đáp ứng | Mục 5, 6, 7 |
| Bảng đối chiếu Functional Requirements | Đáp ứng | Mục 7 |
| Xác định model, field, action đã xác minh | Đáp ứng một phần | Mục 6.3 phân biệt runtime và source; một số field/XML ID chưa xác minh |
| Minh chứng khảo sát môi trường thực tế | Đáp ứng một phần | Đường dẫn minh chứng PMP-40 (mục 15); E7 chưa có ảnh log cài đặt |
| Danh sách Gap, Pending và đề xuất Sprint 3 | Đáp ứng | Mục 8, 9, 11 |
| Đối chiếu chính sách G0 với PMP-56 hiện hành | Đã cập nhật, chờ reviewer | Mục 7.4 và 9: Sign Core Go cho phân tích/thiết kế PoC; AI Conditional Go thiết kế/chuẩn bị dữ liệu, No-Go huấn luyện; G0 toàn dự án chưa Passed |

## 15. Minh chứng và tài liệu tham chiếu

### 15.1. Minh chứng khảo sát

Ảnh minh chứng E1–E10 lưu trong `docs/SRS/images/PMP-40/`. PMP-29 dùng lại minh chứng của PMP-40, không chụp lại. Việc ảnh tồn tại không đồng nghĩa mọi thí nghiệm đã được xác minh đầy đủ.

| ID | Nội dung minh chứng | Đường dẫn trong repository | Ghi chú |
|---|---|---|---|
| E1 | Odoo version | `docs/SRS/images/PMP-40/E1-odoo-version.png` | Minh chứng version |
| E2 | Module availability và connection error | `docs/SRS/images/PMP-40/E2-module-availability.png`, `docs/SRS/images/PMP-40/E2-connection-error.png` | Kiểm tra module và lỗi kết nối |
| E3 | ReportLab version | `docs/SRS/images/PMP-40/E3-reportlab-check.png` | Thư viện PDF |
| E4 | Attachment checksum | `docs/SRS/images/PMP-40/E4-checksum-sha1.png` | Checksum SHA-1 và đối chiếu `sha1sum` |
| E5 | Tracking diagnostic | `docs/SRS/images/PMP-40/E5-tracking-diagnostic.png` | Trên `res.partner`; chưa kết luận đầy đủ |
| E6 | Access denied | `docs/SRS/images/PMP-40/E6-access-denied.png` | Lỗi truy cập trên `crm.tag` |
| E7 | Install preparation | `docs/SRS/images/PMP-40/E7-01-03-install-prep.png` | Chỉ có ảnh chuẩn bị; chưa có ảnh log cài đặt |
| E8 | Scheduled Actions list | `docs/SRS/images/PMP-40/E8-scheduled-actions-list.png` | Chỉ danh sách 19 mục; chưa chứng minh cron chạy |
| E9 | PDF upload và persistence | `docs/SRS/images/PMP-40/E9-01-pdf-upload.png`, `docs/SRS/images/PMP-40/E9-persistence-after-docker-restart.png` | Tạo request, upload PDF, dữ liệu còn sau Docker restart |
| E10 | Rollback và cleanup | `docs/SRS/images/PMP-40/E10-rollback-cleanup.png` | BEGIN/ROLLBACK trên DB tạm; chưa kiểm tra race |

**Lưu ý bảo mật khi lưu minh chứng:** che mật khẩu, token và dữ liệu cá nhân; không đưa log chứa thông tin kết nối nhạy cảm, database dump hoặc secret lên repository; chỉ lưu phần liên quan đến nội dung cần chứng minh.

### 15.2. Tài liệu tham chiếu

1. `Sign/REQUIREMENTS.md`, `CUSTOMIZATION.md`, `EXAMPLES.md`, `README.md`.
2. PMP-40 v0.4 – Fit-Gap Odoo 19 Community, PR #24 (đã merge).
3. PMP-56 – Business Policy G0, bản hiện hành trên `main` (PR #20 đã merged); các trạng thái PEN trong v0.6 chỉ được tham chiếu lịch sử.
4. Tài liệu bàn giao Sprint 2 và Project Context & AI Working Guide.
5. OCA/sign, nhánh 19.0: https://github.com/OCA/sign/tree/19.0/sign_oca
6. Odoo 19.0 source: https://github.com/odoo/odoo/tree/19.0

## 16. Kết luận

Qua kết quả tổng hợp PMP-40 và đối chiếu với PMP-56 hiện hành, Odoo 19 Community có các thành phần nền làm cơ sở phát triển giải pháp quản lý hồ sơ và quy trình ký nội bộ theo yêu cầu dự án. Tuy nhiên, tracking, cron, quyền file theo bản ghi và xử lý đồng thời chưa được xác minh đầy đủ.

Module Sign chính thức không khả dụng trên môi trường khảo sát; kết luận edition Community được suy ra gián tiếp từ thông tin module và license trong E2. Module OCA `sign_oca` cài đặt thành công nhưng chưa đủ bằng chứng để kết luận đáp ứng toàn bộ yêu cầu nghiệp vụ, bảo mật và chính sách của dự án. Các yêu cầu về thứ tự ký, từ chối, hết hạn, thu hồi, SHA-256, audit, chống ký lặp, xử lý đồng thời và quyền truy cập file cần được thiết kế hoặc xác minh bổ sung.

Theo DEC-11 của PMP-56 hiện hành, phương án nền cho Sign Core là Odoo 19 Community kết hợp addon `erp_sign_student` với dependencies `base` và `mail`. `sign_oca` được giữ làm tài liệu tham khảo khảo sát, không nằm trong dependency baseline.

Theo PMP-56 hiện hành: Sign Core Go cho phân tích và thiết kế PoC; implementation chính thức chờ xác nhận. AI-01/AI-02 Conditional Go cho thiết kế và chuẩn bị dữ liệu, No-Go cho huấn luyện khi chưa đủ điều kiện; Gate G0 toàn dự án chưa Passed. Các PEN trong PMP-56 v0.6 chỉ là dữ liệu lịch sử. PMP-29 tổng hợp khảo sát và đề xuất kỹ thuật; việc phát triển addon thuộc PMP-41 và các nhiệm vụ liên quan.

## 17. Version và Change Log

Các phiên bản v0.1–v0.4 là **bản nháp nội bộ** của người thực hiện, chưa gửi reviewer; v0.5 là bản đầu tiên đề nghị review.

| Phiên bản | Ngày | Người cập nhật | Nội dung | Ghi chú |
|---|---|---|---|---|
| v0.1 | 21/12/2026 | Nguyễn Quốc Tuấn | Tổng hợp kết quả khảo sát PMP-40, môi trường Odoo, Gap, Pending và phạm vi PoC | Bản nháp nội bộ |
| v0.2 | 21/12/2026 | Nguyễn Quốc Tuấn | Chuẩn hóa trạng thái E1–E10, phân biệt kết quả chạy thực tế và đọc source, bổ sung DEC-01 đến DEC-13, làm rõ ranh giới PMP-41 | Bản nháp nội bộ |
| v0.3 | 22/12/2026 | Nguyễn Quốc Tuấn | Bổ sung đường dẫn minh chứng PMP-40; đồng bộ mô tả và trạng thái E7–E10; làm rõ phát hiện source và giao diện `sign_oca`; bổ sung mã nhiệm vụ Sprint 3, ghi chú vận hành, điều chỉnh kết luận theo mức độ xác minh | Bản nháp nội bộ |
| v0.4 | 22/12/2026 | Nguyễn Quốc Tuấn | Bổ sung model, field, action và thành phần kỹ thuật đã xác minh; làm rõ Community là kết luận gián tiếp; đồng bộ DEC/PEN theo PMP-56 v0.3; cập nhật nhiệm vụ Sprint 3 theo bàn giao; làm rõ phương án PoC tạm thời và giới hạn bằng chứng | Bản nháp nội bộ |
| v0.5 | 22/12/2026 | Nguyễn Quốc Tuấn | Đồng bộ ánh xạ DEC/PEN ở bảng FR với PMP-40 mục 11; dùng tên kỹ thuật nhóm quyền, liệt kê đủ 10 model `sign.oca.*`, sequence `SECUR_SIGN` ghi nhãn `[RUN]`, tách giá trị trạng thái nội bộ (source) khỏi nhãn hiển thị (giao diện); viết lại mục Sprint 3 theo đúng bàn giao ("thử nghiệm", PMP-44 đầy đủ, chưa đặt deadline, PMP-30/31 là mục cha); thêm mục kiểm chứng bổ sung 10.4, rủi ro R9, checklist PR; sửa lỗi vặt (nhãn nguồn, tên file Compose, header, license phương án B) | Bản đề nghị review |
| v0.6 | 22/12/2026 | Nguyễn Quốc Tuấn | Cập nhật Sprint 2, đồng bộ đường dẫn tài liệu với tên file thực tế trong PR và điều chỉnh mô tả ranh giới PMP-29/PMP-41 theo Description Jira | Sửa theo feedback review PR #33 |
| v0.7 | 28/12/2026 | Nguyễn Quốc Tuấn | Đồng bộ PMP-56 v0.6 tại mục 7, 9, 10, 12–16; phân biệt Adopted for PoC với Confirmed; cập nhật PMP-51/54/55; thêm GAP-12 (OTP); đồng bộ header với Change Log. Không thực hiện thêm thí nghiệm | Sửa theo feedback review PMP-29 |
| v0.8 | 31/12/2026 | Nguyễn Quốc Tuấn | Đối chiếu lại baseline PMP-56 hiện hành trên `main`; cập nhật Sign Core thành Go cho phân tích/thiết kế PoC, AI thành Conditional Go thiết kế/chuẩn bị dữ liệu và No-Go huấn luyện; loại PEN v0.6 khỏi trạng thái hiện hành và ghi rõ tính lịch sử; cập nhật PMP-41 PR #49 và Sprint 3 theo Jira; giữ nguyên E1–E10, không chạy lại thí nghiệm | Sửa theo re-review PMP-29 ngày 30/12/2026 |
| v0.8 | 31/12/2026 | Nguyễn Quốc Tuấn | Đối chiếu lại baseline PMP-56 hiện hành trên `main`; cập nhật Sign Core thành Go cho phân tích/thiết kế PoC, AI thành Conditional Go thiết kế/chuẩn bị dữ liệu và No-Go huấn luyện; loại PEN v0.6 khỏi trạng thái hiện hành và ghi rõ tính lịch sử; cập nhật PMP-41 PR #49 và Sprint 3 theo Jira; giữ nguyên E1–E10, không chạy lại thí nghiệm | Sửa theo re-review PMP-29 ngày 30/12/2026 |
