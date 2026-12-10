# PMP-6: BÁO CÁO CÀI ĐẶT MÔI TRƯỜNG DOCKER

**Sinh viên:** Nguyễn Quốc Tuấn  
**Mã công việc:** PMP-6  
**Dự án:** ERP Odoo 19  
**Ngày thực hiện:** 09/12/2026

## 1. Mục tiêu

Mục tiêu của công việc này là chuẩn bị môi trường phát triển cho dự án ERP Odoo 19 bằng cách cài đặt và cấu hình WSL 2, Ubuntu, Docker Desktop và Git.

Đồng thời, tiến hành kiểm tra Docker bằng cách chạy thử container và tải các Docker Image cần thiết cho quá trình triển khai hệ thống.

## 2. Thông tin môi trường

| Thành phần          | Phiên bản / Thông tin |
| Hệ điều hành        | Windows 11            |
| Windows Build       | 10.0.26300.10075      |
| WSL Version         | 3.0.5.0               |
| WSL Kernel          | 6.18.58.1-1           |
| Bản phân phối Linux | Ubuntu                |
| WSL Default Version | 2                     |
| Docker Desktop      | 4.102.0               |
| Docker Engine       | 29.10.1               |
| Docker Compose      | v5.8.1                |
| Git                 | 2.56.1.windows.2      |
| Kiến trúc           | linux/amd64           |
 
## 3. Quá trình cài đặt và cấu hình

### 3.1. Cài đặt WSL 2 và Ubuntu

Tôi tiến hành cài đặt WSL và Ubuntu thông qua PowerShell. Sau đó, kiểm tra phiên bản và trạng thái hoạt động của WSL.

Các lệnh sử dụng:

```powershell
wsl --install -d Ubuntu
wsl --version
wsl --status
wsl -l -v
```

**Kết quả:**
- WSL được cài đặt thành công.
- Ubuntu được cài đặt và thiết lập làm bản phân phối mặc định.
- Phiên bản WSL mặc định là 2.
- Ubuntu hoạt động trên WSL 2.
  

### 3.2. Cài đặt Docker Desktop

Tôi tiến hành cài đặt Docker Desktop trên Windows và sử dụng WSL 2 làm môi trường hỗ trợ chạy Linux Containers.

Các lệnh kiểm tra:

```powershell
docker version
docker compose version
```

**Kết quả:**
- Docker Desktop được cài đặt thành công.
- Docker Engine Client và Server đều hoạt động.
- Docker Compose được cài đặt và sử dụng bình thường.
- Docker sử dụng context `desktop-linux`.

### 3.3. Cài đặt và cấu hình Git

Tôi cài đặt Git for Windows và cấu hình thông tin người dùng trên máy tính.

Các lệnh sử dụng:

```powershell
git --version
git config --global user.name "Nguyen Quoc Tuan"
git config --global user.email "tuan0972350841@gmail.com"
git config --global --list
```

**Kết quả:**
- Git phiên bản 2.56.1.windows.2 được cài đặt thành công.
- Tên người dùng và email được cấu hình thành công.
- Git LFS đã được cấu hình.

## 4. Kiểm tra hoạt động của Docker

### 4.1. Kiểm tra Docker bằng Hello World

Sử dụng lệnh:

```powershell
docker run --rm hello-world
```

**Kết quả:**

Docker hiển thị thông báo:

```text
Hello from Docker!
This message shows that your installation appears to be working correctly.
```

Kết quả này xác nhận Docker có thể kết nối với Docker Daemon, tải Image, tạo Container và thực thi chương trình thành công.

### 4.2. Tải Docker Image Odoo 19

Sử dụng lệnh:

```powershell
docker pull odoo:19.0
```

**Kết quả:**
- Image: `odoo:19.0`
- Trạng thái: Image is up to date.
- Quá trình tải hoàn tất thành công.

### 4.3. Tải Docker Image PostgreSQL 15

Sử dụng lệnh:

```powershell
docker pull postgres:15
```

**Kết quả:**
- Image: `postgres:15`
- Trạng thái: Image is up to date.
- Quá trình tải hoàn tất thành công.

### 4.4. Kiểm tra Docker Images và Containers

Sử dụng hai lệnh:

```powershell
docker images
docker ps -a
```

**Kết quả Docker Images:**

| Docker Image | Trạng thái |
|---|---|
| hello-world:latest | Đã tải thành công |
| odoo:19.0 | Đã tải thành công |
| postgres:15 | Đã tải thành công |

**Kết quả Docker Containers:**

Danh sách Container hiện tại không có dữ liệu. Nguyên nhân là Container Hello World được chạy với tùy chọn `--rm`, nên Docker tự động xóa Container sau khi chương trình kết thúc. Các Container Odoo và PostgreSQL chưa được khởi chạy ở giai đoạn này.

## 5. Các vấn đề gặp phải và cách khắc phục

Trong quá trình cài đặt và cấu hình môi trường, tôi gặp một số vấn đề như sau:

### Vấn đề 1: Khó nhập và xác nhận mật khẩu Ubuntu

**Mô tả:** Trong quá trình thiết lập Ubuntu ban đầu, tôi gặp khó khăn khi nhập và xác nhận mật khẩu. Terminal Linux không hiển thị ký tự khi nhập mật khẩu nên khó quan sát nội dung đã nhập.

**Cách khắc phục:**
- Truy cập Ubuntu bằng tài khoản root.
- Sử dụng lệnh sau để đặt lại mật khẩu:

```bash
passwd asus
```

- Nhập và xác nhận mật khẩu mới.

**Kết quả:** Đặt lại mật khẩu Ubuntu thành công và có thể đăng nhập bằng tài khoản người dùng bình thường.

### Vấn đề 2: Thông báo không hỗ trợ WSL 1

**Mô tả:** Khi sử dụng lệnh `wsl --status`, hệ thống hiển thị thông báo WSL 1 không được hỗ trợ với cấu hình máy hiện tại.

**Cách xử lý:** Kiểm tra lại cấu hình WSL bằng các lệnh:

```powershell
wsl --version
wsl --status
wsl -l -v
```

**Kết quả:** Ubuntu đang hoạt động với WSL 2 và phiên bản mặc định là 2. Thông báo về WSL 1 không ảnh hưởng đến môi trường dự án.

### Vấn đề 3: Danh sách Docker Container trống

**Mô tả:** Sau khi chạy thử Docker, lệnh `docker ps -a` trả về danh sách Container trống.

**Nguyên nhân:** Container Hello World được chạy với tùy chọn `--rm`, khiến Docker tự động xóa Container sau khi thực thi xong. Các Container Odoo và PostgreSQL chưa được khởi tạo.

**Kết quả:** Đây là hoạt động bình thường của Docker, không phải lỗi. Các Image cần thiết vẫn được lưu trữ đầy đủ.

## 6. Kết quả đạt được

Sau khi hoàn thành các bước cài đặt, cấu hình và kiểm tra, tôi đã chuẩn bị thành công môi trường phát triển cho dự án ERP Odoo 19.

Các thành phần đã được cài đặt và kiểm tra:
- WSL 2 và Ubuntu.
- Docker Desktop và Docker Engine.
- Docker Compose.
- Git for Windows.
- Docker Image `hello-world:latest`.
- Docker Image `odoo:19.0`.
- Docker Image `postgres:15`.

Quá trình chạy thử Docker bằng Hello World thành công. Các Image cần thiết cũng đã được tải và kiểm tra đầy đủ.
## 7. Tổng quan về ERP và Odoo Community

### 7.1. ERP là gì?

ERP (Enterprise Resource Planning) là hệ thống hoạch định nguồn lực doanh nghiệp. Hệ thống giúp doanh nghiệp quản lý và tích hợp các hoạt động như bán hàng, mua hàng, kho hàng, kế toán và nhân sự trên cùng một nền tảng.

### 7.2. Odoo Community là gì?

Odoo Community là phiên bản mã nguồn mở của nền tảng quản trị doanh nghiệp Odoo. Phiên bản này cung cấp các ứng dụng quản lý doanh nghiệp cơ bản và cho phép người dùng tùy chỉnh, phát triển thêm các module theo nhu cầu.

## 8. Ba tầng kiến trúc của Odoo

### 8.1. Presentation Layer (Tầng giao diện)

- Là tầng tương tác trực tiếp với người dùng.
- Hiển thị giao diện website, biểu mẫu, danh sách và các chức năng.
- Tiếp nhận thao tác từ người dùng và gửi yêu cầu đến tầng xử lý nghiệp vụ.

### 8.2. Business Logic Layer (Tầng xử lý nghiệp vụ)

- Xử lý các quy tắc và nghiệp vụ của hệ thống.
- Thực hiện các chức năng như tạo đơn hàng, quản lý sản phẩm và cập nhật tồn kho.
- Odoo sử dụng Python và ORM để xử lý dữ liệu và tương tác với cơ sở dữ liệu.

### 8.3. Persistence Layer (Tầng lưu trữ dữ liệu)

- Đảm nhiệm việc lưu trữ và truy xuất dữ liệu.
- Odoo sử dụng PostgreSQL làm hệ quản trị cơ sở dữ liệu.
- Dữ liệu được lưu lại để có thể truy xuất khi hệ thống hoạt động trở lại.

## 9. Vai trò của Docker Image Odoo và PostgreSQL

### 9.1. Odoo Image

- Cung cấp môi trường chạy ứng dụng Odoo 19.0.
- Chứa mã nguồn và các thành phần cần thiết để khởi chạy máy chủ Odoo.
- Tiếp nhận yêu cầu từ người dùng và thực hiện xử lý nghiệp vụ.

### 9.2. PostgreSQL Image

- Cung cấp hệ quản trị cơ sở dữ liệu PostgreSQL 15.
- Lưu trữ dữ liệu của Odoo như thông tin khách hàng, sản phẩm, đơn hàng và các dữ liệu nghiệp vụ khác.
- Được Odoo kết nối để thực hiện thao tác đọc và ghi dữ liệu.

### 9.3. Quan hệ giữa hai Image

Trong môi trường Docker Compose, Odoo và PostgreSQL chạy trong hai container riêng biệt. Container Odoo kết nối đến container PostgreSQL thông qua mạng nội bộ Docker để truy xuất và lưu trữ dữ liệu.

**Kết luận:** Môi trường phát triển đã sẵn sàng cho công việc tiếp theo là triển khai Odoo 19 kết hợp PostgreSQL 15.
4. Kết quả chạy thử Hello World.
5. Kết quả tải Docker Image Odoo 19.
6. Kết quả tải Docker Image PostgreSQL 15.
7. Danh sách Docker Images và Containers.
