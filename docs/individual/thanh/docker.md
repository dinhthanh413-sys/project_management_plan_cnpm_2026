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
| Presentation | Hiển thị giao diện và tiếp nhận thao tác người dùng. |
| Business Logic | Xử lý nghiệp vụ bằng Python và ORM. |
| Persistence | Lưu trữ và truy xuất dữ liệu bằng PostgreSQL. |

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

![Virtualization](images/image-20261211-163844.png)

Hình 1 - Task Manager, Virtualization.

### 7.2. Kiểm tra WSL 2

![WSL 2](images/image-20261211-163918.png)

Hình 2 - WSL 2.

### 7.3. Kiểm tra Docker version

![Docker version](images/image-20261211-164013.png)

Hình 3 - Docker version.

### 7.4. Kiểm tra Docker Compose

![Docker Compose](images/image-20261211-164049.png)

Hình 4 - Docker Compose version.

### 7.5. Docker Desktop

![Docker Desktop](images/image-20261211-164111.png)

Hình 5 - Docker Desktop.

### 7.6. Kiểm thử Hello World

![Hello World](images/image-20261211-164302.png)

Hình 6 - Hello World.

### 7.7. Kiểm tra Docker Images

![Docker Images](images/image-20261211-164321.png)

Hình 7 - Docker Images.

## 8. Kết luận

Môi trường Docker trên máy tính cá nhân đã được kiểm tra và hoạt động bình thường. Kiểm thử Hello World thành công, xác nhận Docker Engine có khả năng tạo và thực thi container.

Hai image Odoo 19.0 và PostgreSQL 15 đã có trên máy, sẵn sàng cho nhiệm vụ triển khai Odoo bằng Docker Compose.

**Kết quả thực hành:** Đạt yêu cầu.

## 9. Tài liệu tham khảo

Odoo_19_ERP_Docker_Custom_Module_Guide_Illustrated.pdf, trang 1-6.
