# PMP-13 – Triển khai Odoo 19 bằng Docker Compose – Trần Đình Thành

## 1. Thông tin nhiệm vụ

| Thông tin | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-13 |
| Người thực hiện | Trần Đình Thành |
| Dự án | CNPM 2026 – Odoo ERP |
| Sprint | Sprint 1 |
| Branch | PMP-13-deploy-odoo |
| Jira | [PMP-13](https://dinhthanh413.atlassian.net/browse/PMP-13) |

## 2. Mục tiêu

Triển khai Odoo 19, PostgreSQL 15, cài đặt module và kiểm tra lưu trữ dữ liệu.
## 3. Môi trường thực hiện

| Thành phần | Thông tin |
|---|---|
| Hệ điều hành | Windows |
| Công cụ soạn thảo | Visual Studio Code |
| Docker | Docker Desktop |
| Odoo Image | odoo:19.0 |
| PostgreSQL Image | postgres:15 |
| Cổng truy cập | 8069 |
| Thư mục thực hành | C:\Projects\odoo-lab |
| Database | odoo_lab |

### 3.1. Kiểm tra Docker Images

```bash
docker images
```

Đã có odoo:19.0 và postgres:15

![Docker Images](images/pmp-13/01-docker-images.jpg)

*Hình 1. Kiểm tra Docker Images.*

## 4. Chuẩn bị cấu hình triển khai

### 4.1. Cấu trúc thư mục

```text
odoo-lab/
├── addons/
│   └── .gitkeep
├── backups/
├── config/
│   ├── odoo.conf
│   └── odoo.conf.example
├── .env
├── .env.example
├── .gitignore
└── compose.yaml
```
| Thư mục/File | Vai trò |
|---|---|
| addons/ | Chứa các module Odoo tùy chỉnh. |
| .gitkeep | Giúp Git theo dõi thư mục chưa có nội dung. |
| backups/ | Lưu các bản sao lưu dữ liệu. |
| config/ | Chứa các file cấu hình Odoo. |
| odoo.conf | Cấu hình Odoo sử dụng trên môi trường thực hành. |
| odoo.conf.example | File cấu hình Odoo mẫu. |
| .env | Chứa các biến môi trường thực tế. |
| .env.example | Cung cấp mẫu khai báo biến môi trường. |
| .gitignore | Khai báo các file và thư mục Git cần bỏ qua. |
| compose.yaml | Định nghĩa các service, network và volume của hệ thống. |

![Cấu trúc thư mục](images/pmp-13/02-project-structure.jpg)

*Hình 2. Cấu trúc thư mục thực hành Odoo.*

### 4.2. Cấu hình biến môi trường

- `ODOO_DB_USER`: Tên tài khoản kết nối PostgreSQL.
- `ODOO_DB_PASSWORD`: Mật khẩu kết nối PostgreSQL.
- `ODOO_HTTP_PORT`: Cổng truy cập Odoo trên máy host, được thiết lập là 8069.

![Cấu hình biến môi trường](images/pmp-13/03-env-local.jpg)

*Hình 3. Cấu hình file .env đã che mật khẩu.*

### 4.3. Cấu hình Gitignore

| Thành phần | Lý do loại trừ khỏi Git |
|---|---|
| .env | Chứa thông tin kết nối và mật khẩu. |
| config/odoo.conf | Có thể chứa Master Password của Odoo. |
| backups/ | Có thể chứa dữ liệu nhạy cảm. |
| __pycache__/ | Bộ nhớ đệm do Python tạo ra. |
| *.py[cod] | Các tệp phát sinh trong quá trình thực thi Python. |
| .DS_Store | Tệp metadata của macOS. |
| .vscode/ | Cấu hình môi trường soạn thảo cá nhân. |

![Gitignore](images/pmp-13/04-gitignore.jpg)

*Hình 4. Nội dung file .gitignore.*

### 4.4. File môi trường mẫu

| Tiêu chí | .env | .env.example |
|---|---|---|
| Nội dung | Giá trị cấu hình thực tế | Giá trị cấu hình mẫu |
| Mật khẩu | Mật khẩu thực | Giá trị thay thế |
| Quản lý trên Git | Không | Có |
| Mục đích | Vận hành hệ thống | Hướng dẫn thiết lập môi trường |

![Env example](images/pmp-13/05-env-example.jpg)

*Hình 5. Nội dung file .env.example.*

### 4.5. Cấu hình Docker Compose

| Thành phần | Chức năng |
|---|---|
| Service db | Chạy PostgreSQL 15 để lưu trữ dữ liệu. |
| Service web | Chạy Odoo 19 và cung cấp giao diện web. |
| healthcheck | Kiểm tra trạng thái sẵn sàng của PostgreSQL. |
| depends_on | Đảm bảo PostgreSQL sẵn sàng trước khi khởi động Odoo. |
| ports | Ánh xạ cổng truy cập Odoo từ container ra máy host. |
| environment | Truyền các biến cấu hình vào container. |
| db_data | Volume lưu trữ dữ liệu PostgreSQL. |
| odoo_data | Volume lưu trữ dữ liệu tệp của Odoo. |
| restart: unless-stopped | Tự động khởi động lại container, trừ trường hợp chủ động dừng. |

![Docker Compose](images/pmp-13/06-compose-yaml.jpg)

*Hình 6. Cấu hình compose.yaml.*

### 4.6. Cấu hình Odoo

| Thông số | Ý nghĩa |
|---|---|
| `admin_passwd` | Mật khẩu quản lý cơ sở dữ liệu Odoo. |
| `addons_path` | Đường dẫn chứa các addon mở rộng. |
| `data_dir` | Thư mục lưu dữ liệu tệp của Odoo. |
| `list_db = True` | Cho phép liệt kê cơ sở dữ liệu. |
| `workers = 0` | Sử dụng chế độ máy chủ đa luồng. |
| `log_level = info` | Thiết lập mức ghi log INFO. |

![Odoo config](images/pmp-13/07-odoo-conf-local.jpg)

*Hình 7. Cấu hình Odoo tại môi trường local.*

### 4.7. File cấu hình Odoo mẫu

odoo.conf.example dùng để chia sẻ cấu hình cho thành viên khác mà không chứa mật khẩu thật.

![Odoo config example](images/pmp-13/08-odoo-conf-example.jpg)

*Hình 8. File odoo.conf.example.*

## 5. Triển khai Odoo bằng Docker Compose

### 5.1. Kiểm tra cấu hình

```powershell
docker compose config --quiet
$LASTEXITCODE
```

Exit code 0: Cấu hình Compose hợp lệ.

![Kiểm tra cấu hình](images/pmp-13/09-compose-config-check.jpg)

*Hình 9. Kiểm tra tính hợp lệ của cấu hình Docker Compose.*

### 5.2. Khởi động hệ thống

```bash
docker compose up -d
```

- Network odoo-lab_default được tạo.
- Hai volume odoo-lab_db_data và odoo-lab_odoo_data được tạo.
- PostgreSQL Healthy, Odoo Started.

![Khởi động Docker Compose](images/pmp-13/10-compose-up.jpg)

*Hình 10. Khởi động hệ thống Odoo và PostgreSQL.*


### 5.3. Kiểm tra trạng thái container

```bash
docker compose ps
```

Kết quả kiểm tra:

| Service | Image | Trạng thái quan sát |
|---|---|---|
| db | postgres:15 | Up, healthy |
| web | odoo:19.0 | Up |

![Trạng thái container](images/pmp-13/11-compose-ps.jpg)

*Hình 11. Kiểm tra trạng thái các container.*

### 5.4. Kiểm tra phiên bản Odoo

```bash
docker compose exec web odoo --version
```

Kết quả quan sát:

```text
Odoo Server 19.0-20261203
```

![Phiên bản Odoo](images/pmp-13/12-odoo-version.jpg)

*Hình 12. Kiểm tra phiên bản Odoo Server.*

## 6. Truy cập và thiết lập cơ sở dữ liệu

### 6.1. Truy cập Odoo

Địa chỉ truy cập: http://localhost:8069

![Giao diện tạo database](images/pmp-13/13-database-form.jpg)

*Hình 13. Giao diện tạo cơ sở dữ liệu.*

### 6.2. Thiết lập thông tin cơ sở dữ liệu

| Thành phần | Thông tin |
|---|---|
| Database Name | `odoo_lab` |
| Master Password | Đã che |
| Email | Đã che thông tin cá nhân |
| Password | Đã che |
| Ngôn ngữ | Tiếng Việt |
| Demo Data | Không chọn |

![Thiết lập database](images/pmp-13/14-database-input.jpg)

*Hình 14. Nhập thông tin cơ sở dữ liệu.*

### 6.3. Kiểm tra database hiện có

![Kiểm tra database](images/pmp-13/15-database-already-exists.jpg)

*Hình 15. Thông báo cơ sở dữ liệu đã tồn tại.*

- Hiện tượng: Database creation error: database 'odoo_lab' already exists!
- Nguyên nhân: Nhấn nút Create database hai lần, dẫn đến yêu cầu tạo cơ sở dữ liệu trùng tên.
- Cách xử lý: Sử dụng cơ sở dữ liệu odoo_lab đã tồn tại thay vì tiếp tục tạo mới.
- Kết quả: Truy cập được giao diện đăng nhập Odoo và tiếp tục quá trình thực hành.

### 6.4. Đăng nhập Odoo

![Đăng nhập Odoo](images/pmp-13/16-odoo-login.jpg)

*Hình 16. Giao diện đăng nhập Odoo.*

- Email và Password: Thông tin xác thực tài khoản người dùng Odoo.
- Master Password: Mật khẩu quản lý cơ sở dữ liệu, không phải mật khẩu đăng nhập người dùng.

## 7. Cài đặt các ứng dụng Odoo

### 7.1. Giao diện trước khi cài đặt

![Danh sách ứng dụng](images/pmp-13/17-apps-before-install.jpg)

*Hình 17. Danh sách ứng dụng trước khi cài đặt.*

### 7.2. Kết quả cài đặt

| Module | Vai trò |
|---|---|
| Contacts | Quản lý khách hàng và thông tin liên hệ. |
| Sales | Quản lý báo giá và đơn bán hàng. |
| Inventory | Quản lý hàng tồn kho, nhập và xuất kho. |

![Ứng dụng đã cài đặt](images/pmp-13/18-installed-apps.jpg)

*Hình 18. Danh sách ứng dụng sau khi cài đặt.*

## 8. Kiểm tra khả năng lưu trữ dữ liệu

### 8.1. Tạo dữ liệu thử nghiệm

Tên liên hệ: `Test PMP-13`.

![Tạo liên hệ](images/pmp-13/19-contact-create.jpg)

*Hình 19. Tạo dữ liệu liên hệ thử nghiệm.*

### 8.2. Kiểm tra dữ liệu trước khi dừng hệ thống

- Tên liên hệ: Test PMP-13.
- ID bản ghi: 6.
- Trạng thái: Dữ liệu đã được lưu và hiển thị trong ứng dụng Contacts.

![Dữ liệu trước khi dừng](images/pmp-13/20-contact-before-stop.jpg)

*Hình 20. Dữ liệu liên hệ trước khi dừng container.*
### 8.3. Dừng hệ thống

```powershell
docker compose stop
docker compose ps -a
```

Sau khi dừng hệ thống, hai container đều ở trạng thái `Exited (0)`.

![Dừng container](images/pmp-13/21-compose-stop.jpg)

*Hình 21. Dừng hệ thống Odoo và PostgreSQL.*

### 8.4. Khởi động lại hệ thống

```bash
docker compose start
docker compose ps
```

Sau khi khởi động lại, PostgreSQL ở trạng thái Healthy và Odoo ở trạng thái Up.

![Khởi động lại container](images/pmp-13/22-compose-start.jpg)

*Hình 22. Khởi động lại hệ thống.*

### 8.5. Kiểm tra dữ liệu sau khi khởi động lại

![Dữ liệu sau khi khởi động lại](images/pmp-13/23-contact-after-start.jpg)

*Hình 23. Kiểm tra lại dữ liệu Test PMP-13.*

Dữ liệu sau khi khởi động lại vẫn còn liên hệ `Test PMP-13` với ID 6.

- db_data: Lưu trữ dữ liệu PostgreSQL.
- odoo_data: Lưu trữ dữ liệu tệp và filestore của Odoo.

Kết quả kiểm tra xác nhận dữ liệu vẫn được duy trì sau khi dừng và khởi động lại container.



## 9. Tổng hợp kết quả kiểm tra

| STT | Nội dung kiểm tra | Kết quả |
|---|---|---|
| 1 | Kiểm tra Docker Images | Có odoo:19.0 và postgres:15 |
| 2 | Kiểm tra cấu hình Compose | Exit code 0 |
| 3 | Khởi động PostgreSQL | Healthy |
| 4 | Khởi động Odoo | Up |
| 5 | Kiểm tra phiên bản Odoo | 19.0-20261203 |
| 6 | Truy cập localhost:8069 | Thành công |
| 7 | Kiểm tra database | odoo_lab |
| 8 | Cài đặt Contacts | Thành công |
| 9 | Cài đặt Sales | Thành công |
| 10 | Cài đặt Inventory | Thành công |
| 11 | Tạo dữ liệu thử nghiệm | Test PMP-13 |
| 12 | Dừng và khởi động lại hệ thống | Thành công |
| 13 | Kiểm tra dữ liệu sau khi khởi động lại | Dữ liệu vẫn được duy trì |


### 9.1. Lỗi phát sinh và cách xử lý

| Nội dung | Ghi nhận |
|---|---|
| Lỗi phát sinh | Database odoo_lab already exists |
| Nguyên nhân | Nhấn nút Create database hai lần |
| Cách xử lý | Sử dụng database đã tồn tại |
| Kết quả | Đăng nhập Odoo và tiếp tục thực hành thành công |


## 10. Kiến thức thu được

- Docker Compose quản lý đồng thời Odoo và PostgreSQL.
- Healthcheck kiểm tra trạng thái sẵn sàng của PostgreSQL.
- Docker Volume duy trì dữ liệu sau khi dừng và khởi động lại container.
- .env và odoo.conf chứa thông tin nhạy cảm, cần được loại trừ khỏi Git.
- File cấu hình mẫu giúp các thành viên tái lập môi trường triển khai mà không cần chia sẻ thông tin nhạy cảm.
- Cần phân biệt Master Password quản lý cơ sở dữ liệu và mật khẩu đăng nhập Odoo.

## 11. Công cụ hỗ trợ

| Công cụ | Mục đích sử dụng |
|---|---|
| Docker Desktop | Quản lý môi trường Docker |
| Docker Compose | Triển khai và quản lý container |
| Odoo 19 Community | Hệ thống ERP thực hành |
| PostgreSQL 15 | Quản lý cơ sở dữ liệu |
| PowerShell | Thực hiện các lệnh triển khai |
| Visual Studio Code | Soạn thảo cấu hình và tài liệu |
| Git và GitHub | Quản lý phiên bản và báo cáo |
| ChatGPT | Hỗ trợ tìm hiểu kiến thức, hướng dẫn thực hành và rà soát báo cáo |

## 12. Kết luận


- Triển khai Odoo 19 và PostgreSQL 15 thành công.
- Truy cập được hệ thống tại localhost:8069.
- Cài đặt được Contacts, Sales và Inventory.
- Kiểm tra thành công khả năng duy trì dữ liệu sau stop/start.
- Có 23 ảnh minh chứng thực hành.
- Chưa kiểm tra riêng log hoạt động của Odoo.

## 13. Tài liệu tham khảo

- Odoo_19_ERP_Docker_Custom_Module_Guide_Illustrated.pdf – Tài liệu giảng viên cung cấp, trang 7–12.
