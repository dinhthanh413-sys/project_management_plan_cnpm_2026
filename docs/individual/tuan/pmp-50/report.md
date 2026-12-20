# Báo cáo nhiệm vụ PMP-50 – Docker Compose

**Người thực hiện:** Nguyễn Quốc Tuấn  
**Nhiệm vụ:** PMP-50 – Docker Compose  
**Nhánh Git:** `PMP-50-docker-compose`  
**Công nghệ:** Docker Compose, Odoo 19 Community, PostgreSQL 15

---

## 1. Mục tiêu

Nhiệm vụ PMP-50 tập trung xây dựng môi trường triển khai Odoo 19 Community và PostgreSQL 15 bằng Docker Compose.

Các mục tiêu chính:

- Chuẩn hóa cấu trúc thư mục dự án.
- Khai báo và quản lý các dịch vụ bằng Docker Compose.
- Tách cấu hình môi trường và thông tin nhạy cảm khỏi mã nguồn.
- Cấu hình kết nối giữa Odoo và PostgreSQL.
- Thiết lập volume để lưu trữ dữ liệu lâu dài.
- Kiểm tra khả năng khởi động, truy cập và duy trì dữ liệu sau khi khởi động lại.

## 2. Cấu trúc dự án

Dự án được tổ chức thành các thư mục và tệp phục vụ việc cấu hình, triển khai và phát triển:

- `config/`: chứa cấu hình Odoo và tệp cấu hình mẫu.
- `custom_addons/`: thư mục dành cho các module tùy chỉnh.
- `addons/`: thư mục phục vụ các thành phần mở rộng của dự án.
- `docs/`: lưu trữ tài liệu và báo cáo.
- `compose.yaml`: định nghĩa các dịch vụ Docker.
- `.env.example`: cung cấp mẫu biến môi trường.
- `.gitignore`: quy định các tệp không đưa lên Git.

**Hình 01. Cấu trúc dự án**

![Minh chứng 01 - Cấu trúc dự án](evidence/<img width="2072" height="1300" alt="01-project-structure" src="https://github.com/user-attachments/assets/14567000-de31-4edd-8217-152e3d6cdfe9" />
)

## 3. Cấu hình Docker Compose

Tệp `compose.yaml` định nghĩa hai dịch vụ chính:

### 3.1. Dịch vụ PostgreSQL

- Sử dụng image `postgres:15`.
- Khai báo database, username và password thông qua biến môi trường.
- Sử dụng volume `postgres_data` để lưu trữ dữ liệu.
- Thiết lập healthcheck bằng `pg_isready`.
- Kết nối vào network nội bộ của dự án.

### 3.2. Dịch vụ Odoo

- Sử dụng image `odoo:19.0`.
- Kết nối PostgreSQL thông qua hostname `db`.
- Sử dụng cổng mặc định 8069.
- Khai báo phụ thuộc vào dịch vụ database với điều kiện database đạt trạng thái healthy.
- Mount cấu hình Odoo và thư mục `custom_addons`.
- Sử dụng volume `odoo_data` để lưu trữ dữ liệu Odoo.

### 3.3. Volume và network

Docker Compose khai báo hai volume:

- `postgres_data`: lưu dữ liệu PostgreSQL.
- `odoo_data`: lưu dữ liệu của Odoo.

Network `odoo_network` sử dụng driver `bridge`, cho phép các dịch vụ giao tiếp với nhau.

**Hình 02. Cấu hình Docker Compose**

![Minh chứng 02 - Cấu hình Docker Compose](evidence/<img width="2876" height="1752" alt="02-compose-yaml" src="https://github.com/user-attachments/assets/d01e7a22-4d40-4cb2-b885-8991231021c4" />
)

## 4. Quản lý biến môi trường

Tệp `.env.example` cung cấp các biến môi trường mẫu:

- `POSTGRES_DB`: tên database.
- `POSTGRES_USER`: tài khoản kết nối PostgreSQL.
- `POSTGRES_PASSWORD`: mật khẩu mẫu.
- `ODOO_PORT`: cổng truy cập Odoo.

Tệp `.env` thực tế được sử dụng ở máy triển khai và không đưa lên GitHub.

**Hình 03. Tệp biến môi trường mẫu**

![Minh chứng 03 - Tệp env example](evidence/<img width="2880" height="774" alt="03-env-example" src="https://github.com/user-attachments/assets/48afc5e3-27a4-4c6b-8a78-8453f4c81a30" />
)

## 5. Cấu hình Odoo

Tệp `config/odoo.conf.example` cung cấp cấu hình mẫu cho Odoo.

Các thông số chính:

- `db_host = db`: hostname của dịch vụ PostgreSQL.
- `db_port = 5432`: cổng PostgreSQL.
- `db_user = odoo`: tài khoản kết nối.
- `addons_path`: đường dẫn chứa các module mặc định và thư mục mở rộng.
- `data_dir = /var/lib/odoo`: vị trí lưu dữ liệu Odoo.
- `http_port = 8069`: cổng dịch vụ web.

Tệp `config/odoo.conf` được sử dụng tại môi trường triển khai và không đưa lên GitHub.

**Hình 04. Cấu hình Odoo mẫu**

![Minh chứng 04 - Cấu hình Odoo](evidence/<img width="1724" height="786" alt="04-odoo-config-example" src="https://github.com/user-attachments/assets/d1461167-f72a-48c3-be73-c8429c55799c" />
)

## 6. Bảo vệ thông tin và quản lý Git

Tệp `.gitignore` được sử dụng để loại trừ các tệp cấu hình chứa thông tin riêng tư khỏi Git.

Các quy tắc quan trọng:

- Bỏ qua `.env`.
- Bỏ qua các tệp `.env.*`.
- Cho phép theo dõi `.env.example`.
- Bỏ qua `config/odoo.conf`.

Cách tổ chức này giúp hạn chế việc đưa mật khẩu và cấu hình môi trường cá nhân lên repository.

**Hình 05. Quy tắc Git Ignore**

![Minh chứng 05 - Gitignore](evidence/<img width="1720" height="1558" alt="05-gitignore" src="https://github.com/user-attachments/assets/4370a540-a78d-4a2e-b73f-5c3c7f763a4d" />
)

## 7. Triển khai và kiểm thử

### 7.1. Kiểm tra Docker Images

Môi trường sử dụng hai Docker image:

- `odoo:19.0`.
- `postgres:15`.
**Phiên bản thực tế đã kiểm tra:**

- Odoo: `19.0-20261203`.
- PostgreSQL: `15.20`.

Các phiên bản trên được ghi nhận từ môi trường Docker đang triển khai.

**Hình 06. Docker Images**

![Minh chứng 06 - Docker images](evidence/<img width="1200" height="548" alt="06-docker-images" src="https://github.com/user-attachments/assets/4f194197-feca-42cc-be2f-b227b16c7674" />
)

### 7.2. Kiểm tra trạng thái Container

Sử dụng lệnh:

```powershell
docker compose ps
```

Kết quả kiểm tra ghi nhận:

- Container PostgreSQL đang hoạt động và đạt trạng thái `healthy`.
- Container Odoo đang hoạt động.
- Dịch vụ Odoo được ánh xạ qua cổng 8069.

**Hình 07. Trạng thái Container**

![Minh chứng 07 - Container status](evidence/<img width="1186" height="1200" alt="07-container-status" src="https://github.com/user-attachments/assets/5570f207-b76c-41e9-b8db-60b7d2e89813" />
)

### 7.3. Kiểm tra Database

Database được khởi tạo và kiểm tra bằng PostgreSQL.

Kết quả kiểm tra thực tế ghi nhận các bảng dữ liệu của Odoo đã được tạo. Lần kiểm tra trước ghi nhận 134 bảng trong database.

**Hình 08. Các bảng trong Database**

![Minh chứng 8.1 - Database tables](evidence/<img width="2880" height="1754" alt="08-database-tables" src="https://github.com/user-attachments/assets/6c18f5a0-3515-431b-84c6-01f871d88f41" />
)
![Minh chứng 8.2 - Database tables - Phần 2](evidence/<img width="2880" height="1746" alt="08a-database-tables" src="https://github.com/user-attachments/assets/da4ee16c-208a-4012-88f4-60539bf6ab4b" />
)
![Minh chứng 8.3 - Database tables - Phần 3](evidence/<img width="2880" height="1752" alt="08b-database-tables" src="https://github.com/user-attachments/assets/d03323c9-781a-4749-826f-de6921266072" />
)
![Minh chứng 8.4 - Database tables - Phần 4](evidence/<img width="2880" height="1744" alt="08c-database-tables" src="https://github.com/user-attachments/assets/c27bd71f-7e02-4106-947b-da6a18e0b476" />
)


### 7.4. Kiểm tra giao diện Odoo

Truy cập Odoo thông qua trình duyệt tại địa chỉ:

`http://localhost:8069`

Kiểm tra khả năng đăng nhập và truy cập giao diện hệ thống.

**Hình 09. Giao diện Odoo**

![Minh chứng 09 - Odoo browser](evidence/<img width="2866" height="1676" alt="09-odoo-browser" src="https://github.com/user-attachments/assets/332405de-13a7-4325-b348-241db4d813a7" />
)

## 8. Kiểm thử khả năng duy trì dữ liệu

Mục tiêu của kiểm thử là xác định dữ liệu có được giữ lại sau khi các dịch vụ Docker Compose được khởi động lại hay không.

**Dữ liệu kiểm thử:** `PMP-50 Persistence Test`.

Quy trình thực hiện:

1. Tạo bản ghi `PMP-50 Persistence Test` trên hệ thống Odoo.
2. Kiểm tra và ghi nhận bản ghi trước khi khởi động lại.
3. Thực hiện dừng các dịch vụ Docker Compose.
4. Khởi động lại các dịch vụ Docker Compose.
5. Truy cập lại Odoo tại `http://localhost:8069`.
6. Tìm lại bản ghi `PMP-50 Persistence Test` và kiểm tra dữ liệu.

**Kết quả:** Bản ghi vẫn tồn tại sau khi khởi động lại các dịch vụ. Điều này xác nhận dữ liệu được duy trì thông qua volume lưu trữ PostgreSQL (`postgres_data`).
**Hình 10. Dữ liệu trước khi khởi động lại**

![Minh chứng 10 - Persistence before restart](evidence/<img width="2872" height="1674" alt="10-persistence-before" src="https://github.com/user-attachments/assets/e5ec6140-74eb-4ad4-9000-1550a89fb15c" />
)

**Hình 11. Dữ liệu sau khi khởi động lại**

![Minh chứng 11 - Persistence after restart](evidence/<img width="2878" height="1670" alt="11-persistence-after" src="https://github.com/user-attachments/assets/d39d06a0-21cb-479a-8d15-43a440f752a9" />
)

## 9. Kết quả thực hiện

Qua quá trình triển khai và kiểm tra, ghi nhận:

| Nội dung | Kết quả |
|---|---|
| Docker Compose configuration | PASS |
| PostgreSQL 15 container | Running, healthy |
| Odoo 19 container | Running |
| Kết nối giao diện Odoo | Đã truy cập được |
| Database Odoo | Đã khởi tạo |
| Volume lưu trữ | Đã cấu hình |
| Kiểm thử sau khởi động lại | Có ảnh minh chứng trước và sau |

Các kết quả trên được ghi nhận từ môi trường Docker thực tế.

## 10. Hạn chế và lưu ý

### 10.1. Kiểm tra `custom_addons` và `addons_path`

**Mục tiêu:** Xác minh thư mục addon tùy chỉnh trên máy host được ánh xạ vào container Odoo và được khai báo trong cấu hình `addons_path`.

**Kết quả kiểm tra thực tế:**

| Thành phần | Đường dẫn host | Đường dẫn container |
|---|---|---|
| Custom addons | `custom_addons` | `/mnt/extra-addons` |
| Odoo config | `config/odoo.conf` | `/etc/odoo/odoo.conf` |
| Odoo data | Docker volume `odoo_data` | `/var/lib/odoo` |

Cấu hình `addons_path` trong container:

```ini
addons_path = /usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons
```

Kết quả kiểm tra thư mục `/mnt/extra-addons` cho thấy addon `sign_oca` đang tồn tại. Chưa tìm thấy thư mục `erp_sign_student` trong container tại thời điểm kiểm tra.

**Kết luận:** Bind mount `custom_addons` và cấu hình `addons_path` đã được xác minh hoạt động đúng về mặt đường dẫn. Việc mount thư mục không đồng nghĩa addon tùy chỉnh đã được triển khai hoặc cài đặt hoàn chỉnh.

### 10.2. Lưu ý khi sử dụng

- Trong phạm vi log 24 giờ gần nhất được kiểm tra, không tìm thấy dòng khớp với `addons_path`, `extra-addons`, `WARNING` hoặc `ERROR`.
- Không đưa mật khẩu thật và tệp cấu hình cá nhân chứa thông tin nhạy cảm lên repository.
- Không sử dụng lệnh xóa volume khi cần giữ dữ liệu database.

## 11. Kết luận

Nhiệm vụ PMP-50 đã triển khai được môi trường Docker Compose gồm Odoo 19 Community và PostgreSQL 15.

Các dịch vụ được cấu hình kết nối, sử dụng volume lưu trữ dữ liệu và network riêng. Những bước kiểm tra cấu hình, trạng thái container, database và giao diện Odoo đã được thực hiện trên môi trường thực tế.

Báo cáo kèm theo các hình ảnh minh chứng nhằm thể hiện cấu trúc dự án, cấu hình, quá trình triển khai và kiểm thử.

**Phạm vi báo cáo:** tập trung vào môi trường Docker Compose; không khẳng định chức năng của module Sign hoặc module tùy chỉnh đã hoàn thành nếu chưa có kiểm thử tương ứng.
