# PMP-41 – Báo cáo triển khai Addon Bootstrap

<text>**INTERNAL DRAFT – BẢN NHÁP NỘI BỘ**</text>

| Thông tin | Giá trị |
|---|---|
| Mã nhiệm vụ | PMP-41 |
| Tên nhiệm vụ | Technical Addon Bootstrap |
| Phiên bản báo cáo | v0.3 |
| Trạng thái tài liệu | Internal Draft – Chờ rà soát |
| Ngày cập nhật | 31/12/2026 |
| Người thực hiện | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Sprint thực hiện | Sprint 3 (theo thời điểm hoàn thành công việc) |
| Sprint hiện tại trên Jira | Sprint 4 (được xếp lịch 06–13/01/2027) |
| Repository | `dinhthanh413-sys/project_management_plan_cnpm_2026` |
| Branch | `PMP-41-addon-bootstrap` |
| Pull Request | PR #49 |
| Odoo | 19.0-20261203 |
| Database kiểm thử | `pmp41_review_fresh`, `pmp41_test` |
| Addon | `erp_sign_student` |

---

## 1. Mục tiêu

Xây dựng và kiểm chứng khung kỹ thuật ban đầu cho addon `erp_sign_student` trên Odoo 19 Community.

Nhiệm vụ tập trung vào việc thiết lập cấu trúc addon, khai báo manifest, model thử nghiệm, quyền truy cập kỹ thuật và giao diện Bootstrap cơ bản.

Kết quả PMP-41 là nền tảng kỹ thuật cho các nhiệm vụ phát triển tiếp theo. Phạm vi này chưa bao gồm việc triển khai hoàn chỉnh quy trình ký nội bộ hoặc xác nhận tính pháp lý của chữ ký.

## 2. Phạm vi thực hiện

### 2.1. Nội dung thực hiện

- Khởi tạo cấu trúc addon `erp_sign_student`.
- Khai báo thông tin module trong `__manifest__.py`.
- Khai báo các file `__init__.py` để nạp thành phần addon.
- Tạo model thử nghiệm `erp.sign.bootstrap`.
- Khai báo quyền truy cập model trong `security/ir.model.access.csv`.
- Xây dựng List View và Form View.
- Khai báo Window Action và menu Bootstrap.
- Kiểm tra cài mới addon trên database kiểm thử mới.
- Kiểm tra nâng cấp addon trên database kiểm thử đã tồn tại.
- Ghi nhận kết quả và lưu minh chứng.

### 2.2. Nội dung ngoài phạm vi

- Chưa triển khai đầy đủ mô hình hồ sơ ký và tuyến ký nghiệp vụ.
- Chưa xác lập chính sách phân quyền nghiệp vụ chính thức.
- Chưa triển khai chữ ký điện tử có giá trị pháp lý.
- Chưa triển khai chức năng AI.
- Chưa thay đổi hoặc xác nhận các quyết định nghiệp vụ đang Pending tại PMP-56.

## 3. Căn cứ và môi trường thực hiện

### 3.1. Căn cứ

- Nhiệm vụ PMP-41 trên Jira.
- Cấu trúc repository của dự án Odoo 19 – Sign ERP – CNPM 2026.
- Tài liệu và quyết định liên quan tại PMP-56.
- Feedback reviewer trên Pull Request #49.

PMP-41 chỉ triển khai khung kỹ thuật trong phạm vi được giao, không tự mở rộng các quyết định nghiệp vụ chưa được xác nhận.

### 3.2. Môi trường

| Thành phần | Giá trị |
|---|---|
| Hệ điều hành | Windows |
| Công cụ phát triển | Visual Studio Code |
| Container | Docker Compose |
| ERP | Odoo 19 Community |
| Phiên bản Odoo | 19.0-20261203 |
| Database | PostgreSQL 15 |
| Addon | `erp_sign_student` |
| Addons path | `/mnt/extra-addons` |
| Odoo config | `/etc/odoo/odoo.conf` |
| Fresh Install DB | `pmp41_review_fresh` |
| Upgrade DB | `pmp41_test` |

Đường dẫn addon trong repository:

```text
custom_addons/erp_sign_student
```

Addon được mount vào môi trường Odoo thông qua thư mục `/mnt/extra-addons`.

## 4. Cấu trúc addon

Cấu trúc addon được xây dựng như sau:

```text
erp_sign_student/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── erp_sign_bootstrap.py
├── security/
│   └── ir.model.access.csv
└── views/
    └── erp_sign_bootstrap_views.xml
```

### 4.1. Vai trò các thành phần

| Thành phần | Vai trò |
|---|---|
| `__manifest__.py` | Khai báo thông tin addon và dependencies |
| `__init__.py` | Nạp các thành phần Python |
| `models/` | Chứa model thử nghiệm |
| `security/ir.model.access.csv` | Khai báo quyền truy cập model |
| `views/` | Chứa giao diện XML, action và menu |

**Minh chứng:** E01 – Cấu trúc addon trong VS Code.

## 5. Model và quyền truy cập

### 5.1. Model Bootstrap

Model `erp.sign.bootstrap` được xây dựng nhằm kiểm tra khả năng khai báo và nạp model tùy chỉnh trong addon.

Các trường dữ liệu cơ bản:

- `name`: tên bản ghi.
- `description`: mô tả bản ghi.

Model này chỉ có mục đích kiểm chứng kỹ thuật, không phải mô hình hồ sơ ký hoặc tuyến ký nghiệp vụ chính thức.

### 5.2. Quyền truy cập

File:

```text
custom_addons/erp_sign_student/security/ir.model.access.csv
```

Khai báo quyền CRUD cho nhóm `base.group_user` đối với model `erp.sign.bootstrap`.

Các quyền được khai báo gồm:

| Quyền | Giá trị |
|---|---|
| Read | 1 |
| Write | 1 |
| Create | 1 |
| Unlink | 1 |

**Giới hạn quan trọng:** Quyền truy cập trên chỉ áp dụng cho model bootstrap thử nghiệm. Không được xem đây là chính sách phân quyền chính thức cho hồ sơ ký, người tạo, người duyệt, người ký hoặc tuyến ký.

Chính sách phân quyền nghiệp vụ cần được xác định riêng theo yêu cầu và quyết định được xác nhận của dự án.

## 6. Giao diện Bootstrap

File giao diện:

```text
custom_addons/erp_sign_student/views/erp_sign_bootstrap_views.xml
```

Các thành phần được khai báo:

1. List View cho model `erp.sign.bootstrap`.
2. Form View cho model `erp.sign.bootstrap`.
3. Window Action `action_erp_sign_bootstrap`.
4. Menu gốc `ERP Sign Student`.
5. Menu con `Bootstrap Records`.

Mục tiêu là kiểm tra Odoo có thể nạp và hiển thị view, action và menu của addon.

Giao diện Bootstrap chỉ phục vụ kiểm chứng khung kỹ thuật, chưa phải giao diện hoàn chỉnh của quy trình ký nội bộ.

**Minh chứng:** E02 – Giao diện Bootstrap Records trên Odoo.

## 7. Kiểm thử kỹ thuật

### 7.1. Kiểm thử cài mới (Fresh Install)

**Database:** `pmp41_review_fresh`

Lệnh kiểm thử:

```powershell
docker exec -e PGPASSWORD="$(docker exec project_management_plan_cnpm_2026-web-1 printenv PASSWORD)" project_management_plan_cnpm_2026-web-1 sh -c 'PGPASSWORD="$PGPASSWORD" odoo --config=/etc/odoo/odoo.conf -d pmp41_review_fresh -i erp_sign_student --without-demo=true --stop-after-init'
```

Kết quả ghi nhận từ log:

- Database kiểm thử được khởi tạo.
- Odoo nạp module `erp_sign_student`.
- File `security/ir.model.access.csv` được nạp.
- File `views/erp_sign_bootstrap_views.xml` được nạp.
- Module hoàn tất quá trình loading.
- Registry được khởi tạo thành công.
- Tiến trình Odoo kết thúc bình thường.

Các thông tin log đáng chú ý:

```text
Loading module erp_sign_student (19/28)
Module erp_sign_student loaded
Modules loaded.
Registry loaded
```

Không ghi nhận lỗi XML hoặc Python làm gián đoạn quá trình cài đặt.

**Kết luận:** Fresh Install thành công trên database `pmp41_review_fresh`.

**Minh chứng:** E03 – Fresh Install Success.

### 7.2. Kiểm tra trạng thái module

Sau khi cài mới, thực hiện truy vấn SQL:

```sql
SELECT name, state
FROM ir_module_module
WHERE name = 'erp_sign_student';
```

Kết quả ghi nhận:

```text
name              | state
------------------+-----------
erp_sign_student  | installed
```

Kết quả xác nhận module `erp_sign_student` có trạng thái `installed` trên database kiểm thử.

**Kết luận:** Module đã được đăng ký và cài đặt thành công trong database kiểm thử.

**Minh chứng:** E04 – Module Installed.

### 7.3. Kiểm thử nâng cấp (Upgrade)

**Database:** `pmp41_test`

Lệnh kiểm thử:

```powershell
docker exec -e PGPASSWORD="$(docker exec project_management_plan_cnpm_2026-web-1 printenv PASSWORD)" project_management_plan_cnpm_2026-web-1 sh -c 'PGPASSWORD="$PGPASSWORD" odoo --config=/etc/odoo/odoo.conf -d pmp41_test -u erp_sign_student --stop-after-init'
```

Kết quả ghi nhận:

- Odoo nạp module `erp_sign_student`.
- File ACL được nạp.
- File view XML được nạp.
- Module hoàn tất quá trình loading.
- Registry được khởi tạo thành công.
- Tiến trình Odoo kết thúc bình thường.

Không ghi nhận lỗi XML hoặc Python làm gián đoạn quá trình nâng cấp.

**Kết luận:** Upgrade thành công trên database `pmp41_test`.

**Minh chứng:** E05 – Upgrade Success.

### 7.4. Tổng hợp kết quả kiểm thử

| Hạng mục | Database | Kết quả ghi nhận |
|---|---|---|
| Fresh Install | `pmp41_review_fresh` | Thành công |
| Nạp ACL CSV | `pmp41_review_fresh` | Thành công |
| Nạp XML View | `pmp41_review_fresh` | Thành công |
| Kiểm tra trạng thái module | `pmp41_review_fresh` | `installed` |
| Upgrade | `pmp41_test` | Thành công |

Các kết quả trên chỉ xác nhận khả năng cài đặt, nạp module và nâng cấp trong môi trường kiểm thử đã nêu. Chúng không thay thế kiểm thử nghiệp vụ hoặc kiểm thử bảo mật toàn diện.

## 8. Danh sách minh chứng

Thư mục lưu minh chứng:

```text
docs/individual/tuan/PMP-41/evidence/
```

| Mã | Tên tệp | Nội dung |
|---|---|---|
| E01 | `PMP-41-E01-addon-structure.png` | Cấu trúc addon trong VS Code |
| E02 | `PMP-41-E02-bootstrap-views.png` | Giao diện Bootstrap Records trên Odoo |
| E03 | `PMP-41-E03-fresh-install-success.png` | Log kiểm thử Fresh Install |
| E04 | `PMP-41-E04-module-installed.png` | Kết quả truy vấn trạng thái module |
| E05 | `PMP-41-E05-upgrade-success.png` | Log kiểm thử Upgrade |

Các minh chứng phải là ảnh chụp thực tế từ repository và môi trường kiểm thử.

Không sử dụng ảnh minh họa hoặc ảnh không thuộc môi trường thực hiện để thay thế kết quả kiểm thử.

## 9. Đối chiếu feedback reviewer

| Feedback | Nội dung cập nhật |
|---|---|
| XML declaration | Đã sửa file XML, đưa khai báo XML về đầu file |
| Fresh Install và Upgrade | Bổ sung database và lệnh kiểm thử có thể tái hiện |
| ACL scope | Làm rõ CRUD chỉ áp dụng cho model bootstrap thử nghiệm |
| Evidence | Chuẩn hóa tên E01–E05 và đường dẫn lưu |
| Version và Change Log | Bổ sung phiên bản báo cáo và lịch sử thay đổi |
| Tested commit | Đối chiếu SHA với commit reviewer đã kiểm tra và head PR tại lần re-review |

Các nội dung trên được cập nhật trong bản nháp nội bộ. Việc hoàn tất feedback chỉ được xác nhận sau khi reviewer kiểm tra lại thay đổi và chấp thuận PR.

## 10. Giới hạn và rủi ro

1. Model `erp.sign.bootstrap` chỉ là model thử nghiệm.
2. ACL của `base.group_user` không đại diện cho chính sách phân quyền nghiệp vụ.
3. Giao diện Bootstrap chưa bao gồm chức năng hồ sơ ký hoặc tuyến ký.
4. Fresh Install và Upgrade chưa chứng minh tính đúng đắn của toàn bộ nghiệp vụ.
5. Chưa có kết luận về chữ ký điện tử có giá trị pháp lý.
6. Chưa triển khai chức năng AI.
7. Các quyết định nghiệp vụ còn Pending tại PMP-56 phải tiếp tục được giữ nguyên trạng thái cho tới khi có xác nhận có thẩm quyền.

## 11. Kết luận

PMP-41 đã xây dựng được khung addon kỹ thuật `erp_sign_student` trên Odoo 19 Community.

Kết quả kiểm thử ghi nhận:

- Cấu trúc addon đã được thiết lập.
- Model bootstrap đã được khai báo.
- ACL và XML View được Odoo nạp thành công.
- Fresh Install thành công trên `pmp41_review_fresh`.
- Trạng thái module được xác nhận là `installed`.
- Upgrade thành công trên `pmp41_test`.

Các kết quả phù hợp với mục tiêu kiểm chứng khung kỹ thuật ban đầu của PMP-41.

Bản báo cáo này được lập ở trạng thái **Internal Draft**, phục vụ rà soát nội bộ trước khi cập nhật chính thức vào Pull Request. Nhiệm vụ chỉ được chuyển sang Done sau khi reviewer chấp thuận thay đổi và các minh chứng liên quan.

## 12. Thông tin commit và Pull Request

**Repository:**

`dinhthanh413-sys/project_management_plan_cnpm_2026`

**Branch:** `PMP-41-addon-bootstrap`

**Pull Request:** [PR #49 – PMP-41](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/49)

**File XML đã sửa:**

`custom_addons/erp_sign_student/views/erp_sign_bootstrap_views.xml`

**Commit mã nguồn được reviewer kiểm tra và xác nhận kỹ thuật:**

```text
3c17044049b2c5bbfcc31b30a52813f8384b8035
```

SHA trên trùng với head commit của PR #49 tại thời điểm reviewer re-review ngày 30/12/2026. Reviewer xác nhận commit này đã qua kiểm tra cú pháp Python/XML/CSV và kết quả Fresh Install, Upgrade phù hợp phạm vi technical bootstrap.

Các commit tiếp theo (nếu có) trong lần hoàn thiện này chỉ cập nhật báo cáo và dọn minh chứng; không thay đổi mã nguồn addon đã được kiểm tra. Vì vậy, SHA nêu trên được giữ làm **tested source commit**, không nhầm với commit tài liệu/evidence mới.

**Lệnh đối chiếu commit hiện tại:**

```powershell
git rev-parse HEAD
git log -1 --format="%H" -- custom_addons/erp_sign_student/views/erp_sign_bootstrap_views.xml
```

## 13. Change Log

| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 28/12/2026 | Bản báo cáo ban đầu về cấu trúc addon và kết quả kiểm thử |
| v0.2 | 28/12/2026 | Bổ sung feedback reviewer, lệnh Fresh Install/Upgrade, phạm vi ACL, danh sách E01–E05 và giới hạn kiểm thử |
| v0.3 | 31/12/2026 | Đối chiếu tested source commit với PR #49; làm rõ Sprint thực hiện (Sprint 3) và Sprint hiện tại trên Jira (Sprint 4); chuẩn hóa thông tin bàn giao và evidence |

---

**Trạng thái tài liệu:** Internal Draft – Chờ rà soát nội bộ.

**Trạng thái nhiệm vụ:** Pending Reviewer Approval.

**Người thực hiện:** Nguyễn Quốc Tuấn.

**Reviewer:** Trần Đình Thành.
