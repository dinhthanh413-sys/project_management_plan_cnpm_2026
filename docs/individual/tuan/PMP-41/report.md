# BÁO CÁO CÁ NHÂN – PMP-41
## Technical Bootstrap Addon – Odoo 19

### 1. Thông tin chung

| Nội dung | Thông tin |
|---|---|
| Mã nhiệm vụ | PMP-41 |
| Dự án | Odoo 19 – Sign ERP – CNPM 2026 |
| Sprint | Sprint 3 |
| Người thực hiện | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Repository | `dinhthanh413-sys/project_management_plan_cnpm_2026` |
| Branch | `PMP-41-addon-bootstrap` |
| Odoo version | Odoo 19.0-20261203 |
| Database kiểm thử | `pmp41_test`, `pmp41_fresh_test` |
| Loại thay đổi | Custom – Technical Bootstrap |
| Trạng thái G0 | Conditional Go for Software Design |

### 2. Mục tiêu công việc

Mục tiêu của PMP-41 là xây dựng bộ khung kỹ thuật ban đầu cho addon `erp_sign_student` trên nền tảng Odoo 19 Community.

Công việc tập trung vào việc thiết lập cấu trúc module, khai báo model, quyền truy cập, giao diện quản lý và kiểm tra khả năng cài đặt, nâng cấp addon.

Đây là bước chuẩn bị kỹ thuật cho quá trình phát triển tiếp theo, không đồng nghĩa với việc đã hoàn thành toàn bộ nghiệp vụ ký tài liệu hoặc chức năng AI của hệ thống.

### 3. Công việc cá nhân đã thực hiện

#### 3.1. Khởi tạo cấu trúc addon

Tạo addon tại:

`custom_addons/erp_sign_student/`

Thiết lập các thành phần:

- `__manifest__.py`: Khai báo thông tin module, phiên bản và dependencies.
- `__init__.py`: Khởi tạo module Python.
- `models/`: Chứa các model của addon.
- `security/`: Khai báo quyền truy cập.
- `views/`: Chứa các giao diện và menu.

Addon sử dụng hai dependencies chính là `base` và `mail`.

#### 3.2. Xây dựng model

Tạo model `erp.sign.bootstrap` để kiểm tra khả năng khởi tạo model tùy chỉnh trong Odoo.

Model gồm hai trường:

- `name`: Reference, bắt buộc nhập.
- `description`: Description, lưu nội dung mô tả.

Model được khai báo trong `models/erp_sign_bootstrap.py` và import thông qua file `models/__init__.py`.

#### 3.3. Thiết lập quyền truy cập

Tạo file:

`security/ir.model.access.csv`

Khai báo quyền đọc, ghi, tạo và xóa bản ghi cho nhóm người dùng nội bộ `base.group_user`.

Mục đích là đảm bảo người dùng nội bộ có thể thao tác với model bootstrap trong phạm vi kiểm thử.

#### 3.4. Xây dựng giao diện

Tạo file:

`views/erp_sign_bootstrap_views.xml`

Các thành phần được xây dựng:

- List View để hiển thị danh sách bản ghi.
- Form View để xem và chỉnh sửa thông tin.
- Window Action để mở model.
- Menu gốc `ERP Sign Student`.
- Menu con `Bootstrap Records`.

Qua đó, người dùng có thể truy cập và thao tác với model từ giao diện Odoo.

#### 3.5. Kiểm tra cài đặt và nâng cấp

Thực hiện kiểm thử trên hai database độc lập:

**Fresh Install**

- Database: `pmp41_fresh_test`.
- Thực hiện cài đặt addon `erp_sign_student`.
- Kiểm tra quá trình tải module, model, ACL và XML.
- Odoo hoàn thành quá trình khởi tạo registry và shutdown bình thường.
- Truy vấn PostgreSQL xác nhận module có trạng thái `installed`.

**Upgrade**

- Database: `pmp41_test`.
- Thực hiện nâng cấp addon bằng tùy chọn `-u erp_sign_student`.
- Kiểm tra quá trình cập nhật model, quyền truy cập và giao diện.
- Log ghi nhận module được tải thành công và registry được khởi tạo.

Các thao tác kiểm thử được thực hiện trên database riêng, không thay đổi database dùng chung của nhóm.

### 4. Kết quả đạt được

| STT | Nội dung | Kết quả |
|---|---|---|
| 1 | Khởi tạo addon `erp_sign_student` | Hoàn thành |
| 2 | Khai báo manifest và dependencies | Hoàn thành |
| 3 | Xây dựng model bootstrap | Hoàn thành |
| 4 | Thiết lập ACL | Hoàn thành |
| 5 | Xây dựng List View và Form View | Hoàn thành |
| 6 | Tạo Action và Menu | Hoàn thành |
| 7 | Kiểm thử Fresh Install | Thành công |
| 8 | Kiểm thử Upgrade | Thành công |
| 9 | Xác nhận module state | `installed` |

Kết quả cho thấy addon đã đáp ứng các yêu cầu kỹ thuật cơ bản của phạm vi bootstrap.

### 5. Minh chứng thực hiện

Các ảnh chụp màn hình được lưu tại:

`docs/individual/tuan/evidence/`

| Mã minh chứng | Nội dung |
|---|---|
| E01 | [Bổ sung minh chứng theo checklist PMP-41] |
| E02 | Giao diện Bootstrap Records và menu addon |
| E03 | Log kiểm thử Fresh Install |
| E04 | Kết quả PostgreSQL xác nhận module `installed` |

Các minh chứng được sử dụng để đối chiếu quá trình xây dựng và kiểm thử addon.

### 6. Khó khăn và cách xử lý

Trong quá trình triển khai, phát sinh một số vấn đề kỹ thuật:

- XML declaration ban đầu không nằm ở đầu file, gây lỗi khi nạp XML. Đã chỉnh sửa để khai báo XML nằm đúng vị trí.
- Quá trình truy vấn PostgreSQL từ PowerShell gặp vấn đề với cách lồng dấu nháy. Đã chuyển sang cách gọi `psql` trực tiếp từ Docker để truy vấn chính xác.
- Cần phân biệt rõ kiểm thử Fresh Install và Upgrade, do hai thao tác sử dụng database và mục tiêu kiểm tra khác nhau.

Sau khi xử lý, các lần kiểm thử được ghi nhận thành công.

### 7. Hạn chế và phạm vi chưa thực hiện

- Addon hiện mới là bộ khung kỹ thuật ban đầu.
- Model bootstrap chưa đại diện cho model nghiệp vụ ký tài liệu chính thức.
- Chưa triển khai quy trình tạo, gửi, phê duyệt và hoàn tất ký tài liệu.
- Chưa triển khai các chức năng AI.
- Các quyết định nghiệp vụ cần tiếp tục tuân thủ trạng thái G0 và xác nhận của người có thẩm quyền.

Vì vậy, kết quả PMP-41 không được xem là bằng chứng hoàn thành toàn bộ hệ thống Sign ERP.

### 8. Đánh giá kết quả cá nhân

Thông qua nhiệm vụ PMP-41, mình đã thực hiện được các công việc cơ bản trong phát triển module tùy chỉnh trên Odoo 19, bao gồm tổ chức cấu trúc addon, xây dựng model, thiết lập quyền truy cập, tạo giao diện XML và kiểm thử cài đặt, nâng cấp module.

Quá trình thực hiện cũng giúp mình hiểu rõ hơn cách Odoo quản lý module, dependencies, registry, database và cơ chế nạp dữ liệu XML.

Kết quả hiện tại tạo nền tảng kỹ thuật để tiếp tục triển khai các chức năng tiếp theo của dự án theo đúng phạm vi đã được định hướng.

### 9. Kết luận

PMP-41 đã hoàn thành phần xây dựng technical bootstrap addon `erp_sign_student` và kiểm thử cài đặt mới, nâng cấp trên các database thử nghiệm.

Sản phẩm và minh chứng được chuẩn bị để gửi reviewer kiểm tra thông qua Pull Request.

Nhiệm vụ chỉ được xem là nghiệm thu sau khi reviewer xác nhận. Các chức năng nghiệp vụ và AI sẽ được triển khai trong những nhiệm vụ tiếp theo theo quyết định và phạm vi được phê duyệt.
