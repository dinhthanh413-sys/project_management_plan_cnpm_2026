
# PMP-13 – Triển khai Odoo 19 bằng Docker Compose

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

[Giải thích admin_passwd, addons_path, data_dir, list_db, workers và log_level.]

![Odoo config](images/pmp-13/07-odoo-conf-local.jpg)

*Hình 7. Cấu hình Odoo tại môi trường local.*

### 4.7. File cấu hình Odoo mẫu

[Giải thích mục đích của odoo.conf.example.]

![Odoo config example](images/pmp-13/08-odoo-conf-example.jpg)

*Hình 8. File odoo.conf.example.*

## 5. Triển khai Odoo bằng Docker Compose

### 5.1. Kiểm tra cấu hình

```powershell
docker compose config --quiet
$LASTEXITCODE
```

Kết quả quan sát: Exit code 0.

[Giải thích ý nghĩa kết quả.]

![Kiểm tra cấu hình](images/pmp-13/09-compose-config-check.jpg)

*Hình 9. Kiểm tra tính hợp lệ của cấu hình Docker Compose.*

### 5.2. Khởi động hệ thống

```bash
docker compose up -d
```

[Mô tả quá trình tạo network, volume và khởi động container.]

![Khởi động Docker Compose](images/pmp-13/10-compose-up.jpg)

*Hình 10. Khởi động hệ thống Odoo và PostgreSQL.*

### 5.3. Kiểm tra trạng thái container

```bash
docker compose ps
```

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

Địa chỉ truy cập:

http://localhost:8069

![Giao diện tạo database](images/pmp-13/13-database-form.jpg)

*Hình 13. Giao diện tạo cơ sở dữ liệu.*

### 6.2. Thiết lập thông tin cơ sở dữ liệu

Tên database: `odoo_lab`.

[Mô tả các thông tin đã thiết lập, không ghi mật khẩu.]

![Thiết lập database](images/pmp-13/14-database-input.jpg)

*Hình 14. Nhập thông tin cơ sở dữ liệu.*

### 6.3. Xử lý lỗi cơ sở dữ liệu đã tồn tại

Thông báo lỗi:

```text
Database creation error: database 'odoo_lab' already exists!
```

Nguyên nhân: [Giải thích nguyên nhân thực tế.]

Cách xử lý: [Mô tả cách đã thực hiện để tiếp tục sử dụng database.]

![Lỗi database](images/pmp-13/15-database-already-exists.jpg)

*Hình 15. Thông báo cơ sở dữ liệu đã tồn tại.*

### 6.4. Đăng nhập Odoo

[Mô tả kết quả đăng nhập.]

![Đăng nhập Odoo](images/pmp-13/16-odoo-login.jpg)

*Hình 16. Giao diện đăng nhập Odoo.*

## 7. Cài đặt các ứng dụng Odoo

### 7.1. Giao diện trước khi cài đặt

![Danh sách ứng dụng](images/pmp-13/17-apps-before-install.jpg)

*Hình 17. Danh sách ứng dụng trước khi cài đặt.*

### 7.2. Kết quả cài đặt

| Module | Tên tiếng Việt | Vai trò |
|---|---|---|
| Contacts | Liên hệ | [Bổ sung] |
| Sales | Bán hàng | [Bổ sung] |
| Inventory | Tồn kho | [Bổ sung] |

![Ứng dụng đã cài đặt](images/pmp-13/18-installed-apps.jpg)

*Hình 18. Danh sách ứng dụng sau khi cài đặt.*

## 8. Kiểm tra khả năng lưu trữ dữ liệu

### 8.1. Tạo dữ liệu thử nghiệm

Tên liên hệ: `Test PMP-13`.

![Tạo liên hệ](images/pmp-13/19-contact-create.jpg)

*Hình 19. Tạo dữ liệu liên hệ thử nghiệm.*

### 8.2. Kiểm tra dữ liệu trước khi dừng hệ thống

![Dữ liệu trước khi dừng](images/pmp-13/20-contact-before-stop.jpg)

*Hình 20. Dữ liệu liên hệ trước khi dừng container.*

### 8.3. Dừng hệ thống

```bash
docker compose stop
docker compose ps -a
```

[Nhận xét trạng thái Exited (0) của các container.]

![Dừng container](images/pmp-13/21-compose-stop.jpg)

*Hình 21. Dừng hệ thống Odoo và PostgreSQL.*

### 8.4. Khởi động lại hệ thống

```bash
docker compose start
docker compose ps
```

[Nhận xét trạng thái container sau khi khởi động lại.]

![Khởi động lại container](images/pmp-13/22-compose-start.jpg)

*Hình 22. Khởi động lại hệ thống.*

### 8.5. Kiểm tra dữ liệu sau khi khởi động lại

![Dữ liệu sau khi khởi động lại](images/pmp-13/23-contact-after-start.jpg)

*Hình 23. Kiểm tra lại dữ liệu Test PMP-13.*

[So sánh dữ liệu trước và sau khi stop/start. Giải thích vai trò của Docker Volume.]

## 9. Tổng hợp kết quả kiểm tra

| STT | Nội dung kiểm tra | Kết quả |
|---|---|---|
| 1 | Kiểm tra Docker Images | [Kết quả] |
| 2 | Kiểm tra cấu hình Compose | [Kết quả] |
| 3 | Khởi động PostgreSQL | [Kết quả] |
| 4 | Khởi động Odoo | [Kết quả] |
| 5 | Kiểm tra phiên bản Odoo | [Kết quả] |
| 6 | Truy cập localhost:8069 | [Kết quả] |
| 7 | Thiết lập database | [Kết quả] |
| 8 | Cài đặt Contacts | [Kết quả] |
| 9 | Cài đặt Sales | [Kết quả] |
| 10 | Cài đặt Inventory | [Kết quả] |
| 11 | Tạo dữ liệu thử nghiệm | [Kết quả] |
| 12 | Dừng và khởi động lại hệ thống | [Kết quả] |
| 13 | Kiểm tra dữ liệu sau khi khởi động lại | [Kết quả] |

## 10. Lỗi gặp phải và cách xử lý

| Lỗi | Nguyên nhân | Cách xử lý | Kết quả |
|---|---|---|---|
| Database odoo_lab đã tồn tại | [Bổ sung] | [Bổ sung] | [Bổ sung] |

## 11. Kiến thức thu được

[Tự trình bày kiến thức về Docker Compose, PostgreSQL, Odoo, Docker Volume và bảo mật cấu hình sau khi thực hành.]

## 12. Kết luận

[Đánh giá mức độ hoàn thành nhiệm vụ PMP-13, những nội dung đã thực hiện được và những hạn chế còn tồn tại.]

## 13. Tài liệu tham khảo

- Odoo_19_ERP_Docker_Custom_Module_Guide_Illustrated.pdf – Tài liệu giảng viên cung cấp.
