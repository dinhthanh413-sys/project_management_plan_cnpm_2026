# PMP-6: BÁO CÁO CÀI ĐẶT MÔI TRƯỜNG DOCKER

**Sinh viên:** Nguyễn Quốc Tuấn  
**Mã công việc:** PMP-6  
**Dự án:** ERP Odoo 19  
**Ngày thực hiện:** 09/12/2026

## 1. Mục tiêu

Mục tiêu của nhiệm vụ PMP-6 là chuẩn bị môi trường phát triển cho dự án ERP Odoo 19 bằng cách cài đặt và cấu hình WSL 2, Ubuntu, Docker Desktop và Git trên Windows.

Bên cạnh đó, tiến hành kiểm tra khả năng hoạt động của Docker thông qua việc chạy thử container Hello World và tải các Docker Image cần thiết cho quá trình triển khai Odoo 19 và PostgreSQL 15.

## 2. Thông tin môi trường

| Thành phần | Phiên bản / Thông tin |
|---|---|
| Hệ điều hành | Windows 11 |
| Windows Build | 10.0.26300.10075 |
| WSL Version | 3.0.5.0 |
| WSL Kernel | 6.18.58.1-1 |
| Bản phân phối Linux | Ubuntu |
| WSL Default Version | 2 |
| Docker Desktop | 4.102.0 |
| Docker Engine | 29.10.1 |
| Docker Compose | v5.8.1 |
| Git | 2.56.1.windows.2 |
| Kiến trúc | linux/amd64 |

## 3. Quá trình cài đặt và cấu hình

### 3.1. Cài đặt WSL 2 và Ubuntu

Tiến hành cài đặt WSL và Ubuntu thông qua PowerShell. Sau đó, kiểm tra phiên bản, trạng thái hoạt động và cấu hình WSL trên máy tính.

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

**Hình 1. Kiểm tra phiên bản và thông tin WSL.**

![Kiểm tra WSL](evidence<img width="1565" height="795" alt="01-wsl-check" src="https://github.com/user-attachments/assets/9ef5a807-1b5e-4e48-8e92-a3d499260d9c" />
)

**Hình 2. Kiểm tra tài khoản Ubuntu và thông tin hệ thống Linux.**

![Kiểm tra Ubuntu](evidence<img width="2880" height="1310" alt="02-ubuntu-check" src="https://github.com/user-attachments/assets/64d2d9a7-7a5b-4f99-8372-503927e82cbc" />
)

### 3.2. Cài đặt Docker Desktop

Tiến hành cài đặt Docker Desktop trên Windows và sử dụng WSL 2 làm môi trường hỗ trợ chạy Linux Containers.

Các lệnh kiểm tra:

```powershell
docker version
docker compose version
```

**Kết quả:**

- Docker Desktop được cài đặt thành công.
- Docker Engine Client và Server hoạt động bình thường.
- Docker Compose được cài đặt và sử dụng thành công.
- Docker sử dụng context `desktop-linux`.
- Docker Engine phiên bản 29.10.1 và Docker Compose phiên bản v5.8.1.

**Hình 3. Kiểm tra phiên bản Docker Engine và Docker Compose.**

![Kiểm tra Docker](evidence<img width="1278" height="1184" alt="04-docker-version" src="https://github.com/user-attachments/assets/87a8096b-dbf9-4924-8d76-6730b9c59074" />
)

### 3.3. Cài đặt và cấu hình Git

Tiến hành cài đặt Git for Windows và cấu hình thông tin người dùng trên máy tính.

Các lệnh sử dụng:

```powershell
git --version
git config --global user.name "Nguyen Quoc Tuan"
git config --global user.email "[EMAIL ĐÃ CHE]"
git config --global --list
```

**Kết quả:**

- Git phiên bản 2.56.1.windows.2 được cài đặt thành công.
- Tên người dùng và email được cấu hình.
- Git LFS đã được cấu hình.

**Hình 4. Kiểm tra phiên bản Git và cấu hình thông tin người dùng (email đã được che).**

![Kiểm tra Git](evidence<img width="1600" height="633" alt="03-git-check" src="https://github.com/user-attachments/assets/27596ab3-9ed3-4427-9ecb-d04f9d07c0fa" />
)

### 3.4. Kiểm tra Virtualization

Virtualization là tính năng hỗ trợ ảo hóa phần cứng, cần thiết cho môi trường chạy máy ảo và các công nghệ liên quan như WSL 2, Docker Desktop.

Tiến hành kiểm tra trạng thái Virtualization trên máy tính thông qua Task Manager:

1. Mở Task Manager bằng tổ hợp phím `Ctrl + Shift + Esc`.
2. Chọn mục **Performance**.
3. Chọn **CPU**.
4. Quan sát thông tin **Virtualization**.

**Kết quả:** Trạng thái Virtualization được ghi nhận theo thông tin hiển thị trên Task Manager.

**Hình 5. Kiểm tra trạng thái Virtualization trên máy tính.**

![Kiểm tra Virtualization](evidence<img width="2808" height="1146" alt="09-virtualization-check" src="https://github.com/user-attachments/assets/a4e8962e-0faa-45a2-87ac-a28f8adafc2a" />
)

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

**Hình 6. Kết quả chạy thử container Hello World.**

![Docker Hello World](evidence<img width="1602" height="914" alt="05-hello-world" src="https://github.com/user-attachments/assets/83be1bb5-b832-4ba5-9aad-8ba77b8e9cd1" />
)

### 4.2. Tải Docker Image Odoo 19

Sử dụng lệnh:

```powershell
docker pull odoo:19.0
```

**Kết quả:**

- Image: `odoo:19.0`.
- Trạng thái: Image is up to date.
- Quá trình tải Image hoàn tất thành công.

**Hình 7. Kết quả tải Docker Image Odoo 19.0.**

![Odoo Image](evidence<img width="1574" height="262" alt="06-odoo-image" src="https://github.com/user-attachments/assets/92df035e-b5ed-4a8e-90ad-4e264cc27e7e" />
)

### 4.3. Tải Docker Image PostgreSQL 15

Sử dụng lệnh:

```powershell
docker pull postgres:15
```

**Kết quả:**

- Image: `postgres:15`.
- Trạng thái: Image is up to date.
- Quá trình tải Image hoàn tất thành công.

**Hình 8. Kết quả tải Docker Image PostgreSQL 15.**

![PostgreSQL Image](evidence<img width="1626" height="258" alt="07-postgres-image" src="https://github.com/user-attachments/assets/200333c4-f03b-449e-9be5-47b2ee4f8ed5" />
)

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

Danh sách Container hiện tại không có dữ liệu. Nguyên nhân là Container Hello World được chạy với tùy chọn `--rm`, nên Docker tự động xóa Container sau khi chương trình kết thúc. Các Container Odoo và PostgreSQL chưa được khởi chạy trong phạm vi nhiệm vụ PMP-6.

**Hình 9. Kiểm tra danh sách Docker Images và Containers.**

![Kiểm tra Docker Images](evidence<img width="2880" height="370" alt="08-docker-images" src="https://github.com/user-attachments/assets/260f96e4-98cb-4fd0-9fe0-a2e79ebd12d7" />
)

## 5. Các vấn đề gặp phải và cách khắc phục

Trong quá trình cài đặt và cấu hình môi trường, gặp một số vấn đề như sau:

### 5.1. Khó nhập và xác nhận mật khẩu Ubuntu

**Mô tả:** Trong quá trình thiết lập Ubuntu ban đầu, terminal Linux không hiển thị ký tự khi nhập mật khẩu nên khó quan sát nội dung đã nhập.

**Cách khắc phục:**

- Truy cập Ubuntu bằng tài khoản root.
- Sử dụng lệnh sau để đặt lại mật khẩu:

```bash
passwd asus
```

- Nhập và xác nhận mật khẩu mới.

**Kết quả:** Đặt lại mật khẩu Ubuntu thành công và có thể đăng nhập bằng tài khoản người dùng bình thường.

### 5.2. Thông báo không hỗ trợ WSL 1

**Mô tả:** Khi sử dụng lệnh `wsl --status`, hệ thống hiển thị thông báo WSL 1 không được hỗ trợ với cấu hình máy hiện tại.

**Cách xử lý:** Kiểm tra lại cấu hình WSL bằng các lệnh:

```powershell
wsl --version
wsl --status
wsl -l -v
```

**Kết quả:** Ubuntu đang hoạt động với WSL 2 và phiên bản mặc định là 2. Thông báo về WSL 1 không ảnh hưởng đến môi trường dự án.

### 5.3. Danh sách Docker Container trống

**Mô tả:** Sau khi chạy thử Docker, lệnh `docker ps -a` trả về danh sách Container trống.

**Nguyên nhân:** Container Hello World được chạy với tùy chọn `--rm`, khiến Docker tự động xóa Container sau khi thực thi xong. Các Container Odoo và PostgreSQL chưa được khởi tạo.

**Kết quả:** Đây là hoạt động bình thường của Docker, không phải lỗi. Các Image cần thiết vẫn được lưu trữ đầy đủ.

## 6. Kết quả đạt được

Sau khi hoàn thành các bước cài đặt, cấu hình và kiểm tra, môi trường phát triển cho dự án ERP Odoo 19 đã được chuẩn bị thành công.

Các thành phần đã được cài đặt và kiểm tra:

- WSL 2 và Ubuntu.
- Docker Desktop và Docker Engine.
- Docker Compose.
- Git for Windows.
- Docker Image `hello-world:latest`.
- Docker Image `odoo:19.0`.
- Docker Image `postgres:15`.

Quá trình chạy thử Docker bằng Hello World thành công. Các Image cần thiết cũng đã được tải và kiểm tra đầy đủ.

Môi trường đã sẵn sàng để thực hiện nhiệm vụ tiếp theo là triển khai Odoo 19 kết hợp PostgreSQL 15 bằng Docker Compose.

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

Trong môi trường Docker Compose, Odoo và PostgreSQL chạy trong hai Container riêng biệt. Container Odoo kết nối đến Container PostgreSQL thông qua mạng nội bộ Docker để truy xuất và lưu trữ dữ liệu.

## 10. Tài liệu tham khảo

1. Docker, *Docker Documentation*. https://docs.docker.com/
2. Microsoft, *Install WSL*. https://learn.microsoft.com/en-us/windows/wsl/install
3. Microsoft, *WSL Basic Commands*. https://learn.microsoft.com/en-us/windows/wsl/basic-commands
4. Git, *Git Documentation*. https://git-scm.com/doc
5. Odoo, *Odoo Documentation*. https://www.odoo.com/documentation/19.0/
6. PostgreSQL, *PostgreSQL Documentation*. https://www.postgresql.org/docs/

---

**Kết luận:** Nhiệm vụ PMP-6 đã hoàn thành các nội dung cài đặt và kiểm tra môi trường cơ bản. WSL 2, Ubuntu, Docker Desktop, Docker Compose và Git hoạt động theo kết quả kiểm tra. Các Docker Image cần thiết cho dự án Odoo 19 đã được tải thành công, tạo tiền đề cho giai đoạn triển khai hệ thống tiếp theo.
