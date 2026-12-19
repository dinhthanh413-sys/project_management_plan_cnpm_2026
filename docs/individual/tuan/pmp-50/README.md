# PMP-50 – Hướng dẫn triển khai môi trường Odoo 19

## 1. Mục đích

Tài liệu hướng dẫn thành viên tái lập môi trường Odoo 19 Community và PostgreSQL 15 bằng Docker Compose trong dự án Sign ERP – CNPM 2026.

## 2. Yêu cầu môi trường

Cài đặt các công cụ:

- Docker Desktop.
- Git.
- Windows 10/11 hoặc hệ điều hành hỗ trợ Docker.

Kiểm tra Docker:

```powershell
docker --version
docker compose version
```

## 3. Lấy mã nguồn

Clone repository:

```powershell
git clone https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026.git
cd project_management_plan_cnpm_2026
```

## 4. Chuẩn bị cấu hình

Tạo file `.env` từ mẫu:

```powershell
Copy-Item .env.example .env
```

Mở `.env`, kiểm tra và thay đổi mật khẩu PostgreSQL mặc định trước khi chạy môi trường.

Tạo file cấu hình Odoo local:

```powershell
Copy-Item config/odoo.conf.example config/odoo.conf
```

Không commit `.env` và `config/odoo.conf` lên GitHub.

## 5. Khởi chạy hệ thống

Kiểm tra cấu hình:

```powershell
docker compose config --quiet
```

Khởi chạy các dịch vụ:

```powershell
docker compose up -d
```

Kiểm tra trạng thái:

```powershell
docker compose ps
```

Kiểm tra log Odoo:

```powershell
docker compose logs --tail=50 web
```

Kiểm tra log PostgreSQL:

```powershell
docker compose logs --tail=50 db
```

## 6. Truy cập Odoo

Mở trình duyệt:

http://localhost:8069

Sử dụng thông tin quản trị được thiết lập trong quá trình khởi tạo database.

Không chia sẻ mật khẩu quản trị trong tài liệu hoặc repository.

## 7. Dừng và khởi động lại

Dừng container nhưng giữ dữ liệu:

```powershell
docker compose stop
```

Khởi động lại:

```powershell
docker compose start
```

Kiểm tra lại trạng thái:

```powershell
docker compose ps
```

Không sử dụng `docker compose down -v` trong quá trình kiểm thử thông thường vì lệnh này có thể xóa các Docker volumes chứa dữ liệu.

## 8. Xử lý lỗi cơ bản

### 8.1. Cổng 8069 đã được sử dụng

Kiểm tra tiến trình sử dụng cổng:

```powershell
netstat -ano | findstr :8069
```

Có thể thay đổi `ODOO_PORT` trong `.env` sang một cổng khác chưa được sử dụng.

### 8.2. PostgreSQL chưa healthy

Kiểm tra log:

```powershell
docker compose logs db
```

Kiểm tra lại các biến `POSTGRES_DB`, `POSTGRES_USER` và `POSTGRES_PASSWORD` trong `.env`.

### 8.3. Odoo không kết nối được database

Kiểm tra:

- PostgreSQL đang chạy.
- `db_host` trong cấu hình Odoo trỏ đến service `db`.
- `db_user` và thông tin database khớp với cấu hình PostgreSQL.

Xem log:

```powershell
docker compose logs web
```

### 8.4. Không nhận diện custom addon

Kiểm tra:

- Thư mục `custom_addons/` tồn tại.
- Volume mount trong `compose.yaml` trỏ đúng đến `/mnt/extra-addons`.
- `addons_path` trong cấu hình Odoo có `/mnt/extra-addons`.

Addon muốn cài đặt được cần có cấu trúc hợp lệ của module Odoo, bao gồm `__manifest__.py` và các file khởi tạo cần thiết.

## 9. Dữ liệu và bảo mật

- PostgreSQL sử dụng Docker volume để lưu dữ liệu.
- Odoo sử dụng volume riêng để lưu filestore và dữ liệu liên quan.
- Không commit mật khẩu, token, API key, database dump, filestore hoặc dữ liệu thật.
- Chỉ sử dụng cấu hình mẫu khi chia sẻ trên repository.

## 10. Phạm vi PMP-50

Nhiệm vụ PMP-50 tập trung chuẩn hóa môi trường Docker Compose cho Odoo 19 Community và PostgreSQL 15.

Việc hoàn thiện addon Sign ERP và triển khai AI runtime thuộc các nhiệm vụ tiếp theo của dự án.

Phương án triển khai sau này có thể sử dụng Docker network nội bộ riêng cho các AI service. Các service này chỉ được bổ sung khi có yêu cầu và cấu hình được nhóm thống nhất.

---

**Người thực hiện:** Nguyễn Quốc Tuấn

**Nhiệm vụ:** PMP-50 – Docker Compose

**Branch:** `PMP-50-docker-compose`
