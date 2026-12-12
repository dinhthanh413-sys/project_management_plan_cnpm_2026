## 1. Mục tiêu
- Tạo compose.yaml, .env và config/odoo.conf
- Chạy docker compose config --quiet, docker compose up -d, docker compose ps
- Mở localhost:8069, tạo database lab
- cài thử Contacts/Sales/Inventory, kiểm tra dừng/chạy lại vẫn giữ dữ liệu
## 2. Môi trường
Hệ điều hành Windows 11 
Docker Desktop 4.102.0 
Docker Engine 29.10.1
Odoo 19.0 (`Odoo Server 19.0-20261203`) |
PostgreSQL 15 
## 3. Cấu trúc thư mục local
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
## 4. Cấu hình
Mật khẩu trong `.env` và `odoo.conf` được lưu cục bộ, không đưa lên Git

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
```yalm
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
## 5. Các lệnh đã chạy
```powershell
docker compose config --quiet
docker compose up -d
docker compose ps
docker compose logs --tail=50 web
docker compose exec web odoo --version
docker compose stop
docker compose start
```
## 6. Minh chứng
### Trạng thái container
![docker compose ps](Images%20PMP-7/compose-ps.png)

### Log Odoo
![log web](Images%20PMP-7/compose-logs.png)

### Phiên bản Odoo
![odoo version](Images%20PMP-7/odoo-version.png)

### Giao diện Odoo và các ứng dụng đã cài
Database `odoo_lab`, đã cài Contacts, Sales, Inventory.

![ứng dụng Odoo](Images%20PMP-7/odoo-apps.png)

## 7. Kiểm tra dữ liệu còn sau khi dừng/chạy lại
Tạo liên hệ `Khach Test` đăng nhập lại thì liên hệ vẫn còn, nghĩa là dữ liệu được giữ nhờ named volume.

![khach test](Images%20PMP-7/contact-khach-test.png)
chạy `docker compose stop`:
![sau stop](Images%20PMP-7/ps-after-stop.png)
rồi chạy `docker compose start`:
![sau start](Images%20PMP-7/ps-after-start.png)
Kết quả đăng nhập lại:
![Khach Test còn sau khi chạy lại](Images%20PMP-7/Khach-Test-after-run-back.png)

## 8. Lưu ý bảo mật
`.env` và `config/odoo.conf` chỉ nằm trên máy cá nhân, đã khai báo trong `.gitignore`, không đưa lên Git. Trong bài, mật khẩu được ghi là `******`.
## 9. Nguồn
Odoo_19_ERP_Docker_Custom_Module_Guide_Illustrated.pdf, trang 7-12.












