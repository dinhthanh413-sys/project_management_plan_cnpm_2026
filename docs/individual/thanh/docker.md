# PMP-12 - Báo cáo nghiên cứu Odoo 19 và thiết lập môi trường Docker

- Người thực hiện: Trần Đình Thành
- Vai trò: Leader
- Sprint: Sprint 1
- Mã nhiệm vụ: PMP-12
- Jira: https://dinhthanh413.atlassian.net/browse/PMP-12

## 1. Mục tiêu

Nghiên cứu kiến thức nền tảng về ERP, Odoo 19 và thiết lập môi trường Docker phục vụ quá trình phát triển phần mềm của nhóm.

## 2. Khái niệm ERP

ERP (Enterprise Resource Planning) là hệ thống hoạch định nguồn lực doanh nghiệp, giúp tích hợp các nghiệp vụ như bán hàng, mua hàng, kho và kế toán trên một hệ thống thống nhất.

## 3. Odoo Community

Odoo Community là phiên bản ERP mã nguồn mở của Odoo, có cấu trúc module, sử dụng Python để xử lý nghiệp vụ và PostgreSQL để lưu trữ dữ liệu.

## 4. Kiến trúc ba tầng của Odoo

| Tầng | Chức năng |
|---|---|
| Presentation | Cung cấp giao diện web, hiển thị dữ liệu và tiếp nhận các thao tác của người dùng. |
| Business Logic | Xử lý các quy tắc nghiệp vụ bằng Python, kiểm tra dữ liệu và sử dụng ORM để tương tác với cơ sở dữ liệu. |
| Persistence | Sử dụng PostgreSQL để lưu trữ và truy xuất dữ liệu nghiệp vụ. Filestore hỗ trợ lưu trữ các tệp đính kèm. |

## 5. Kiểm tra môi trường Docker

Các lệnh kiểm tra:

```powershell
wsl --status
docker version
docker compose version
docker run --rm hello-world
```

## 6. Chuẩn bị Docker Images

- `odoo:19.0`: Image cung cấp môi trường chạy Odoo Server.
- `postgres:15`: Image cung cấp hệ quản trị cơ sở dữ liệu PostgreSQL.

Các lệnh sử dụng để tải và kiểm tra image:

```powershell
docker pull odoo:19.0
docker pull postgres:15
docker images
```

## 7. Hình ảnh minh chứng

### 7.1. Kiểm tra Virtualization

![Virtualization](images/01-virtualization.webp)

Hình 1 - Task Manager, Virtualization.

### 7.2. Kiểm tra WSL 2

![WSL 2](images/02-wsl2.webp)

Hình 2 - WSL 2.

### 7.3. Kiểm tra Docker version

![Docker version](images/03-docker-version.webp)

Hình 3 - Docker version.

### 7.4. Kiểm tra Docker Compose

![Docker Compose](images/04-docker-compose.webp)

Hình 4 - Docker Compose version.

### 7.5. Docker Desktop

![Docker Desktop](images/05-docker-desktop.webp)

Hình 5 - Docker Desktop.

### 7.6. Kiểm thử Hello World

![Hello World](images/06-hello-world.webp)

Hình 6 - Hello World.

### 7.7. Kiểm tra Docker Pull

![Pull Odoo](images/08-pull-odoo.png)

*Hình 7. Kiểm tra docker pull odoo:19.0.*

![Pull PostgreSQL](images/09-pull-postgres.png)

*Hình 8. Kiểm tra docker pull postgres:15.*
Kết quả kiểm tra bổ sung ngày 14/12/2026: Cả hai lệnh docker pull đều trả về Image is up to date.
### 7.8. Kiểm tra Docker Images

![Docker Images](images/07-docker-images.webp)

*Hình 9. Kiểm tra Docker Images ban đầu.*

![Docker Images List](images/10-docker-images-list.png)

*Hình 10. Danh sách Docker Images trong lần kiểm tra bổ sung.*

![Docker Images Check](images/11-docker-images-check.png)

*Hình 11. Kiểm tra riêng Odoo 19.0 và PostgreSQL 15.*

### 7.9. Ghi nhận lỗi phát sinh

Trong lần thực hành ban đầu không phát sinh lỗi. Trong lần kiểm tra bổ sung, Docker Engine chưa sẵn sàng kết nối. Sau khi khởi động Docker Desktop, các lệnh kiểm tra và docker pull đều thực hiện thành công.


## 8. Kết luận

Môi trường Docker trên máy tính cá nhân đã được kiểm tra và hoạt động bình thường. Kiểm thử Hello World thành công, xác nhận Docker Engine có khả năng tạo và thực thi container.

Hai image Odoo 19.0 và PostgreSQL 15 đã có trên máy, sẵn sàng cho nhiệm vụ triển khai Odoo bằng Docker Compose.


## 9. Tài liệu tham khảo

Odoo_19_ERP_Docker_Custom_Module_Guide_Illustrated.pdf, trang 1-6.
