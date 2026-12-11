# Cài đặt môi trường Docker - Odoo 19

## 1. Kiến thức nền tảng

### 1.1. ERP là gì?
ERP (Enterprise Resource Planning - hoạch định nguồn lực doanh nghiệp) là hệ thống phần mềm
tích hợp các nghiệp vụ của doanh nghiệp (bán hàng, mua hàng, kho, kế toán, nhân sự, sản xuất...)
vào một nền tảng duy nhất, dùng chung một cơ sở dữ liệu.

Lợi ích chính:
- Dữ liệu thống nhất, không phải nhập lại ở nhiều nơi.
- Các bộ phận cùng thấy một thông tin theo thời gian thực.
- Dễ lập báo cáo và kiểm soát quy trình.

### 1.2. Odoo Community là gì?
Odoo là phần mềm ERP mã nguồn mở, viết bằng Python, có giao diện web và cấu trúc dạng module
(mỗi chức năng là một module như Sales, Inventory, Accounting...).

Odoo có hai bản:
- **Community**: miễn phí, mã nguồn mở, gồm các module cơ bản.
- **Enterprise**: trả phí, có thêm module và tính năng nâng cao.

### 1.3. Kiến trúc 3 lớp trong Odoo

3 Lớp có vai trò trong Odoo là:
- Presentation (trình bày): Giao diện người dùng nhìn thấy và thao tác.Web client trên trình duyệt: form, list, menu; view được định nghĩa bằng XML.
- Business logic (nghiệp vụ): Xử lý quy tắc và tính toán nghiệp vụ.Code Python: model, field, method, ORM.
- Persistence (lưu trữ): Lưu và truy xuất dữ liệu lâu dài.Cơ sở dữ liệu PostgreSQL.

Luồng hoạt động: 
- Người dùng thao tác trên giao diện (Presentation) -> yêu cầu gửi tới server Odoo
- Xử lý (Business logic) -> Odoo đọc/ghi dữ liệu trong PostgreSQL (Persistence) -> kết quả trả về
và hiển thị trên giao diện.

### 1.4. Vai trò hai image Docker
- `odoo:19.0`: image chứa Odoo server, chạy phần Presentation và Business logic.
- `postgres:15`: image chứa PostgreSQL, đảm nhiệm phần Persistence (lưu dữ liệu).

Hai container giao tiếp với nhau qua mạng của Docker. Chỉ có `odoo:19.0` thì Odoo không có nơi lưu
dữ liệu nên không chạy được, vì vậy cần cả hai image.

## 2. Môi trường và điều kiện cài đặt
Kết quả: Hệ điều hành Windows 11 
CPU 11th Gen Intel Core i3-1125G4 (4 lõi, 8 luồng) 
RAM 11,8 GB
Ảo hóa (Virtualization) Enabled (Kích hoạt)
WSL WSL 2 (Default Version: 2) 


Kiểm tra ảo hóa bằng Task Manager > Performance > CPU, dòng "Ảo hóa" hiển thị "Kích hoạt".

![Kiểm tra ảo hóa](Images/virtualization.png)

## 3. Lỗi gặp phải và cách xử lý

### Lỗi 1: WSL chưa được cài đặt
- **Hiện tượng** : chạy `wsl --status` trong PowerShell (Admin) báo
  "The Windows Subsystem for Linux is not installed".
- **Nguyên nhân:** máy chưa cài WSL, trong khi Docker Desktop cần WSL 2 để chạy.
- **Cách xử lý:** chạy `wsl --install`, hệ thống tải và cài WSL cùng thành phần
  VirtualMachinePlatform, sau đó khởi động lại máy.
- **Kết quả:** chạy lại `wsl --status` hiển thị `Default Version: 2`. Hai dòng cảnh báo
  "WSL1 is not supported with your current machine configuration" chỉ cho biết máy không hỗ trợ
  WSL 1, không ảnh hưởng vì task dùng WSL 2.

![Lỗi và cài đặt WSL](Images/wsl-install.jpg)
![WSL sau khi sửa](Images/wsl-done.jpg)

### Lỗi 2: Máy chưa cài Git
- **Hiện tượng:** chạy `git --version` báo "'git' is not recognized as the name of a cmdlet...".
- **Cách xử lý:** cài Git for Windows (winget hoặc file cài từ git-scm.com), mở lại PowerShell
  rồi kiểm tra lại bằng `git --version`.

![Lỗi git chưa cài](Images/git-not-found.jpg)
![Git sau khi cài đặt](Images/git-done.jpg)

## 4. Cài Docker Desktop 
Mở Powershell Chạy lệnh sau:
``` bash
docker version
 ```
Cách phân biệt Docker Desktop version và Docker Engine version:
- Docker Desktop version: phiên bản ứng dụng Docker Desktop, xem tại About Docker Desktop.
![Docker Desktop version](Images/Docker%20Desktop%20version.png)
- Docker Engine version: phiên bản Docker Engine, xem ở dòng Server Version trong kết quả docker version.
![Docker Engine version](Images/Docker%20Engine%20version.png)

## 5. Kết quả chạy lệnh kiểm tra 

### docker version
Chạy lệnh: `docker version` trên Powershell
![docker version](Images/docker-version.jpg)

### docker compose version
Chạy lệnh: `docker compose version` trên Powershell
![docker compose](Images/docker-compose.jpg)

### docker run --rm hello-world
Chạy lệnh: `docker run --rm hello-world` trên Powershell
![docker-run-hello-world](Images/docker-run-hello-world.jpg)

## 6. Pull image Odoo 19 và PostgresSQL 15

Các lệnh đã chạy:

```bash
docker pull odoo:19.0
docker pull postgres:15
docker images
```

### Lỗi: Không kết nối được Docker daemon
- **Hiện tượng:** chạy `docker pull odoo:19.0` báo "failed to connect to the docker API at
  npipe:////./pipe/dockerDesktopLinuxEngine".
- **Nguyên nhân:** Docker Desktop chưa được mở nên Docker Engine chưa chạy.
- **Cách xử lý:** mở Docker Desktop, đợi trạng thái "Engine running", rồi chạy lại lệnh.
![docker run](Images/docker-run.png)

### Pull image odoo:19.0
![docker pull odoo:19.0](Images/docker-pull-odoo-19.png)

### Pull image postgres:15
![docker pull postgres:15](Images/docker-pull-postgres-15.png)

### Kiểm tra bằng docker images

![docker images](Images/docker-images.png)
Kết quả: `docker images` hiển thị image `odoo` tag `19.0` và image `postgres` tag `15`,
xác nhận hai image đã được tải về máy.

### Vai trò của hai image
- `odoo:19.0`: chứa Odoo server (Python), chạy phần giao diện web (Presentation)
  và xử lý nghiệp vụ (Business logic).
- `postgres:15`: chứa cơ sở dữ liệu PostgreSQL, lưu dữ liệu của Odoo (Persistence).

Odoo cần PostgreSQL để lưu dữ liệu, vì vậy phải có cả hai image để chạy hệ thống.
