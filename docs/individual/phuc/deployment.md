# PMP-7 Báo cáo triển khai Odoo 19 bằng Docker Compose - Nguyễn Huỳnh Thiên Phúc

## 1. Thông tin nhiệm vụ

| Thông tin | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-7 |
| Người thực hiện | Nguyễn Huỳnh Thiên Phúc |
| Dự án | CNPM 2026 – Odoo ERP |
| Sprint | Sprint 1 |
| Branch | PMP-7-Deploying-Odoo-19-with-Docker-Compose |
| Jira | [PMP-7](https://dinhthanh413.atlassian.net/browse/PMP-7)|


## 2. Mục tiêu
- Tạo compose.yaml, .env và config/odoo.conf
- Chạy docker compose config --quiet, docker compose up -d, docker compose ps
- Mở localhost:8069, tạo database lab
- cài thử Contacts/Sales/Inventory, kiểm tra dừng/chạy lại vẫn giữ dữ liệu
  
## 3. Môi trường
| Hạng mục | Giá trị |
|---|---|
| Hệ điều hành | Windows 11 |
| Docker Desktop | 4.102.0 |
| Docker Engine | 29.10.1 |
| Odoo | 19.0 (`Odoo Server 19.0-20261203`) |
| PostgreSQL | 15 |

Kiểm tra `docker compose version`:

![docker version](Images%20PMP-7/docker-version.png)

Kiểm tra `docker images`:

![danh sách image](Images%20PMP-7/images-list.png)

## 4. Kiến trúc triển khai 
| Thành phần | Image | Vai trò |
|---|---|---|
| `web` | `odoo:19.0` | Odoo server: giao diện web (Presentation) và xử lý nghiệp vụ (Business logic) |
| `db` | `postgres:15` | PostgreSQL: lưu dữ liệu (Persistence) |

- `web` kết nối `db` qua tên dịch vụ `db` trong mạng nội bộ của Compose.
- Chỉ máy local truy cập được Odoo (http://localhost:8069/); PostgreSQL không mở cổng ra ngoài.
- Dữ liệu lưu trong volume `db_data` và `odoo_data`, nên vẫn còn sau khi dừng container.

## 5. Cấu trúc thư mục local và cấu hình 
Thư mục làm việc `C:\odoo-lab` nằm ngoài repo, không ghi đè cấu hình chung:

```
odoo-lab/
├── compose.yaml
├── .env              # không commit
├── .gitignore
├── config/odoo.conf  # không commit
├── addons/
└── backups/
```

## 5.1. Cấu hình
Mật khẩu trong `.env` và `odoo.conf` được lưu cục bộ

`.env`:
```
ODOO_DB_USER=odoo
ODOO_DB_PASSWORD=******
ODOO_HTTP_PORT=8069
```
`config/odoo.conf`:
```
[options]
admin_passwd = ******
addons_path = /mnt/extra-addons
data_dir = /var/lib/odoo
list_db = True
workers = 0
log_level = info
```
`compose.yaml`: 
```yaml
name: odoo-lab
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: postgres
      POSTGRES_USER: ${ODOO_DB_USER:-odoo}
      POSTGRES_PASSWORD: ${ODOO_DB_PASSWORD:?Set ODOO_DB_PASSWORD in .env}
    volumes:
      - db_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $$POSTGRES_USER -d postgres"]
      interval: 5s
      timeout: 5s
      retries: 15
    restart: unless-stopped

  web:
    image: odoo:19.0
    depends_on:
      db:
        condition: service_healthy
    ports:
      - "127.0.0.1:${ODOO_HTTP_PORT:-8069}:8069"
    environment:
      HOST: db
      PORT: "5432"
      USER: ${ODOO_DB_USER:-odoo}
      PASSWORD: ${ODOO_DB_PASSWORD:?Set ODOO_DB_PASSWORD in .env}
    volumes:
      - odoo_data:/var/lib/odoo
      - ./config/odoo.conf:/etc/odoo/odoo.conf:ro
      - ./addons:/mnt/extra-addons
    restart: unless-stopped

volumes:
  db_data:
  odoo_data:

```
| Thành phần | Chức năng |
|---|---|
| `db` | Chạy PostgreSQL 15, lưu dữ liệu, có healthcheck |
| `web` | Chạy Odoo 19, chờ `db` healthy mới khởi động |
| `ports` | Mở Odoo tại `http://localhost:8069/`, chỉ máy local truy cập được |
| `db_data`, `odoo_data` | Volume giữ dữ liệu khi dừng hoặc xoá container |
| `${ODOO_DB_PASSWORD}` | Lấy mật khẩu từ `.env`, không lưu trong `compose.yaml` |

## 6. Các bước thực hiện

## 6.1. Kiểm tra cú pháp và khởi động
```powershell
docker compose config --quiet
docker compose config --services
docker compose up -d
docker compose ps
```
Chạy docker compose config --quiet trong C:\odoo-lab. Lệnh không in ra lỗi hay cảnh báo nào, nghĩa là cú pháp compose.yaml hợp lệ và biến ODOO_DB_PASSWORD trong .env đã được nhận. 
![docker compose quiet và services](Images%20PMP-7/docker-compose-quiet-và-services.png)

![docker compose up](Images%20PMP-7/docker-compose-up.png)

Trạng thái container:

![docker compose ps](Images%20PMP-7/docker-compose-ps.png)

## 6.2. Kiểm tra log và phiên bản 
```powershell
docker compose logs --tail=50 web
docker compose exec web odoo --version
```
![docker compose logs](Images%20PMP-7/compose-logs.png)
![odoo server](Images%20PMP-7/odoo-server.png)

## 6.3. Kiểm tra cảnh báo trong log

Trong ảnh `compose-logs.png` (lệnh `docker compose logs --tail=50 web`) có hai cảnh báo:

1. `invalid addons directory '/mnt/extra-addons', skipped` (xuất hiện 2 lần liên tiếp)
2. `missing --http-interface/http_interface, using 0.0.0.0 by default, will change to 127.0.0.1 in 20.0`

![docker compose logs hien 2 canh bao](Images%20PMP-7/docker-compose-logs-hien-2-canh-bao.png)

Để tìm nguyên nhân của cảnh báo thứ nhất, chạy các lệnh sau:

```powershell
docker compose logs web | Select-String "addons"
docker compose logs web | Select-String "invalid addons"
docker compose exec web ls -la /mnt/extra-addons
```
**Bước 1: lọc log theo từ khóa `addons`.** Kết quả khá dài vì từ này xuất hiện trong nhiều dòng log khác. Phần đầu cho thấy hai dòng WARNING và dòng `INFO odoo: addons paths`; dòng này cho thấy Odoo vẫn nạp các đường dẫn addons mặc định. 
![docker compose logs web](Images%20PMP-7/docker-compose-logs-web.png)


**Bước 2: lọc kỹ hơn bằng `invalid addons`.** Kết quả chỉ còn các dòng `WARNING ... invalid addons directory '/mnt/extra-addons', skipped`. 
![docker compose logs web short](Images%20PMP-7/docker-compose-logs-web-short.png)

**Bước 3: kiểm tra thư mục bên trong container bằng `ls -la`.** [ls extra addons]
![ls extra addons](Images%20PMP-7/ls-extra-addons.png)

Kết quả: thư mục `/mnt/extra-addons` tồn tại nhưng chỉ có `.` và `..`, tức là đang rỗng.

| Cảnh báo | Nguyên nhân | Xử lý | Kết quả |
|---|---|---|---|
| `invalid addons directory '/mnt/extra-addons', skipped` | `./addons` được mount vào `/mnt/extra-addons` nhưng chưa có module nào (không có `__manifest__.py`), nên Odoo bỏ qua đường dẫn này | Giữ nguyên cấu hình vì thư mục dành cho custom module ở các bước sau; khi có module, cảnh báo sẽ tự hết | Odoo vẫn nạp các đường dẫn addons mặc định (`/usr/lib/python3/dist-packages/odoo/addons`, `/var/lib/odoo/addons/19.0`), khởi động và chạy bình thường |
| `missing --http-interface/http_interface, using 0.0.0.0 by default` | `odoo.conf` chưa khai báo `http_interface`, nên Odoo lắng nghe trên mọi địa chỉ bên trong container | Giữ nguyên; việc giới hạn truy cập đã làm ở cổng ánh xạ `127.0.0.1:8069:8069` trong `compose.yaml` | Chỉ máy local truy cập được `http://localhost:8069/`; đây là thông báo về thay đổi mặc định ở bản 20.0, không ảnh hưởng bản 19.0 |

Ngoài hai cảnh báo trên, log xác nhận Odoo 19.0 dùng đúng file cấu hình `/etc/odoo/odoo.conf`, kết nối cơ sở dữ liệu `odoo@db:5432` và dịch vụ HTTP chạy trên cổng 8069. Các cron job sau đó chạy ổn định.

## 6.4 Tạo database và cài ứng dụng

Sau khi chạy `docker compose exec web odoo --version` thì tiếp theo sẽ vào giao diện web Odoo (http://localhost:8069/) 
Hình ảnh giao diện:
![giao dien odoo](Images%20PMP-7/giao-dien-odoo.png)

| Trường | Giá trị | Ghi chú |
|---|---|---|
| Master Password | `******` | Giá trị `admin_passwd` trong `config/odoo.conf`, dùng để quản lý database |
| Database Name | `odoo_lab` | Database nghiệp vụ của bài lab |
| Email | `admin@example.test` | Tài khoản lab, không phải hộp thư thật |
| Password | `******` | Mật khẩu đăng nhập ERP của tài khoản admin |
| Country | Vietnam | |
| Demo data | Không chọn | Thực hành trên dữ liệu sạch |

Sau khi nhập bấm Create Database phía dưới.
Hình ảnh đã nhập:
![sign in odoo](Images%20PMP-7/sign-in-odoo.png)

Giao diện chính Odoo:
![giao dien chinh odoo](Images%20PMP-7/giao%20dien%20chinh%20odoo.png)

Cài 3 apps Contacts, Sales, Inventory
![3 apps cho odoo](Images%20PMP-7/3-apps-cho-odoo.png)

Vào liên hệ tạo Khach Test:
![tao Khach Test](Images%20PMP-7/tao-Khach-Test.png)


## 6.5. Kiểm tra dữ liệu sau khi dừng/chạy lại
Chạy lệnh `docker compose stop` 
![docker compose stop](Images%20PMP-7/docker-compose-stop.png)

Sau đó chạy `docker compose ps` sẽ xuất hiện kết quả sau khi dùng lệnh dừng là tất cả đều đã trống không có container nào đang chạy.
![docker after stop](Images%20PMP-7/docker-after-stop.png)

Rồi chạy tiếp `docker compose start` 
![docker compose start](Images%20PMP-7/docker-compose-start.png)

Cuối cùng chạy `docker compose ps` để hiển thị lại kết quả "db và web" đều Up
![docker after start](Images%20PMP-7/docker-after-start.png)

Và sau đó vào lại đường dẫn (http://localhost:8069/) để kiểm tra là khi dừng và chạy lại có còn dữ liệu Khach Test không.

![Khach Test sau khi chay 1](Images%20PMP-7/Khach-Test-sau-khi-chay-1.png)
![Khach Test sau khi chay 2](Images%20PMP-7/Khach-Test-sau-khi-chay-2.png)

## 7. Lưu ý bảo mật
- `.env` và `config/odoo.conf` chỉ nằm trên máy cá nhân, đã khai báo trong `.gitignore`, không đưa lên Git. Trong bài, mật khẩu được ghi là `******`.
- Thư mục làm việc `C:\odoo-lab` nằm ngoài repository.
- Ảnh minh chứng đã che mật khẩu và thông tin cá nhân.
- Không dùng `docker compose down -v` để tránh mất dữ liệu.
## 8.Kết luận
Đã triển khai thành công Odoo 19 và PostgreSQL 15 bằng Docker Compose, cài Contacts, Sales, Inventory, và xác nhận dữ liệu được giữ lại sau khi dừng/chạy lại container. 
## 9. Nguồn
Odoo_19_ERP_Docker_Custom_Module_Guide_Illustrated.pdf, trang 7-12.












