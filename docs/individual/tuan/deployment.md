# PMP-9 – TRIỂN KHAI ODOO 19

**Người thực hiện:** Nguyễn Quốc Tuấn  
**Mã công việc:** PMP-9 – Deploy Odoo 19  
**Nhánh Git:** `PMP-9-deploy-odoo`  
**Trạng thái:** Hoàn thành – Chờ trưởng nhóm đánh giá

## 1. Mục tiêu

Triển khai hệ thống Odoo 19 bằng Docker Compose, sử dụng PostgreSQL làm hệ quản trị cơ sở dữ liệu.

Các mục tiêu chính:
- Cài đặt và khởi chạy Odoo 19 thành công.
- Kết nối Odoo với PostgreSQL.
- Truy cập được giao diện quản trị Odoo trên trình duyệt.
- Cài đặt và kiểm tra các ứng dụng Contacts, Sales và Inventory.
- Kiểm tra khả năng lưu trữ dữ liệu sau khi khởi động lại các container Docker.

## 2. Môi trường triển khai

| Thành phần | Phiên bản / Cấu hình |
|---|---|
| Hệ điều hành | Windows |
| Docker Desktop | 4.102.0 |
| Docker Engine | 29.10.1 |
| Docker Compose | v5.8.1 |
| Odoo | 19.0-20261203 |
| PostgreSQL | 15 |
| Cổng truy cập | 8069 |

## 3. Cấu trúc thư mục triển khai

```text
odoo-lab/
├── addons/
├── config/
│   └── odoo.conf
├── .env
└── compose.yaml
```

**Hình 3.1. Cấu trúc thư mục triển khai thực tế**

![Cấu trúc thư mục](evidence/<img width="432" height="858" alt="01-folder-structure" src="https://github.com/user-attachments/assets/34f77a31-6177-4e5c-b1e5-26bfe77455ed" />

)

Chức năng các tệp và thư mục:
- `compose.yaml`: Khai báo và cấu hình các dịch vụ Odoo, PostgreSQL.
- `.env`: Lưu thông tin cấu hình và thông tin kết nối cơ sở dữ liệu trên máy cục bộ.
- `config/odoo.conf`: Chứa cấu hình hoạt động của Odoo.
- `addons/`: Thư mục chứa các module tùy chỉnh của Odoo.

Các tệp chứa thông tin nhạy cảm được loại trừ khỏi Git thông qua `.gitignore`.

## 4. Các bước triển khai

### 4.1. Cấu hình Docker Compose

Tạo tệp `compose.yaml` với hai dịch vụ chính:

- **db:** Sử dụng PostgreSQL 15 để quản lý cơ sở dữ liệu.
- **web:** Sử dụng Odoo 19 làm ứng dụng chính.

Cấu hình các nội dung:
- Kết nối giữa Odoo và PostgreSQL.
- Thiết lập cổng truy cập.
- Khai báo biến môi trường.
- Thiết lập kiểm tra trạng thái hoạt động của PostgreSQL.
- Cấu hình volume để lưu trữ dữ liệu lâu dài.

**Hình 4.1.1. Cấu hình dịch vụ trong compose.yaml**

![Cấu hình Compose](evidence/<img width="1876" height="1618" alt="02a-compose" src="https://github.com/user-attachments/assets/51dc5c2e-27f7-4079-b9cd-eff7ebdd1325" />
)

**Hình 4.1.2. Cấu hình biến môi trường trong .env**

![Cấu hình môi trường](evidence/<img width="1742" height="978" alt="02b-env" src="https://github.com/user-attachments/assets/61ee45eb-0107-4ebf-bc4a-19b4b51eff37" />
)

**Hình 4.1.3. Cấu hình Odoo trong odoo.conf**

![Cấu hình Odoo](evidence/<img width="1840" height="962" alt="02c-odoo-conf" src="https://github.com/user-attachments/assets/9a76dd24-e736-474d-a8e3-edf5b379bdf9" />
)

*Lưu ý: Các giá trị mật khẩu và thông tin nhạy cảm đã được che trong ảnh minh chứng.*

### 4.2. Kiểm tra cấu hình

Sử dụng lệnh:

```powershell
docker compose config --quiet
```

**Kết quả:** Cấu hình Docker Compose được kiểm tra thành công, không xuất hiện lỗi.

**Hình 4.2. Kết quả kiểm tra cấu hình Docker Compose**

![Kiểm tra cấu hình](evidence/<img width="1834" height="1082" alt="03-compose-config-check" src="https://github.com/user-attachments/assets/eb6ae9d0-d7aa-4571-a815-3969a3274458" />


### 4.3. Khởi chạy hệ thống

Sử dụng lệnh:

```powershell
docker compose up -d
```

**Kết quả:**
- Container PostgreSQL được tạo và khởi chạy thành công.
- Container Odoo 19 được tạo và khởi chạy thành công.
- Docker Network và các Volume cần thiết được tạo.

### 4.4. Kiểm tra trạng thái hoạt động

Sử dụng lệnh:

```powershell
docker compose ps
```

Kết quả kiểm tra:
- PostgreSQL: Hoạt động với trạng thái Healthy.
- Odoo: Hoạt động với trạng thái Up.
- Cổng truy cập: `127.0.0.1:8069`.

Kiểm tra phiên bản Odoo bằng lệnh:

```powershell
docker compose exec web odoo --version
```

Kết quả:

```text
Odoo Server 19.0-20261203
```

### 4.5. Truy cập giao diện Odoo

Truy cập địa chỉ:

```text
http://127.0.0.1:8069
```

Tiến hành tạo và sử dụng cơ sở dữ liệu với tên:

```text
odoo_lab
```

**Hình 4.5. Minh chứng cơ sở dữ liệu odoo_lab**

![Database odoo_lab](evidence/<img width="1082" height="670" alt="04-odoo-database" src="https://github.com/user-attachments/assets/9b44efd8-7eed-4c87-9e98-f451d44490bb" />
)

Sau khi tạo thành công, truy cập được giao diện quản trị Odoo 19.

### 4.6. Cài đặt các ứng dụng

Tiến hành cài đặt và kiểm tra ba ứng dụng:

- **Contacts:** Quản lý thông tin liên hệ và khách hàng.
- **Sales:** Quản lý hoạt động bán hàng.
- **Inventory:** Quản lý hàng hóa và kho.

**Kết quả:** Cả ba ứng dụng đều được cài đặt và sử dụng trên hệ thống Odoo 19.

## 5. Kiểm tra khả năng lưu trữ dữ liệu

Thực hiện kiểm tra dữ liệu sau khi khởi động lại Docker.

**Bước 1:** Tạo một liên hệ thử nghiệm trong ứng dụng Contacts với thông tin:

| Trường | Giá trị |
|---|---|
| Tên | Test PMP9 |
| Email | testpmp9@example.com |

**Hình 5.1. Dữ liệu thử nghiệm trước khi dừng container**

![Dữ liệu trước restart](evidence/<img width="2880" height="1420" alt="05-before-restart" src="https://github.com/user-attachments/assets/940c6015-2e82-4892-8b93-2cd035e0dd2b" />


**Bước 2:** Dừng các dịch vụ Docker:

```powershell
docker compose stop
```

**Bước 3:** Khởi động lại các dịch vụ:

```powershell
docker compose start
```

**Bước 4:** Kiểm tra trạng thái container:

```powershell
docker compose ps
```

**Hình 5.2. Trạng thái container sau khi khởi động lại**

![Container sau restart](evidence/<img width="1722" height="784" alt="06-container-after-restart" src="https://github.com/user-attachments/assets/34007ca9-7c95-42b0-833e-1d403fa762a5" />
)

**Bước 5:** Truy cập lại Odoo, mở ứng dụng Contacts và kiểm tra liên hệ thử nghiệm.

**Hình 5.3. Dữ liệu thử nghiệm sau khi khởi động lại container**

![Dữ liệu sau restart](evidence/<img width="2880" height="1186" alt="07-data-after-restart" src="https://github.com/user-attachments/assets/fe5e0219-4c0f-4584-9719-ececf31f9b9c" />
)

**Kết quả:** Liên hệ thử nghiệm vẫn xuất hiện sau khi khởi động lại các container. Điều này xác nhận dữ liệu được lưu trữ thành công và không bị mất khi dừng, khởi động lại dịch vụ.

## 6. Cấu hình bảo mật

Trong quá trình triển khai, thực hiện các biện pháp bảo mật sau:

- Lưu thông tin kết nối PostgreSQL trong tệp `.env`.
- Lưu Master Password của Odoo trong `config/odoo.conf`.
- Sử dụng `.gitignore` để loại trừ các tệp chứa mật khẩu khỏi Git.
- Không đưa mật khẩu và thông tin nhạy cảm lên GitHub.
- Che thông tin cá nhân như email và số điện thoại trong ảnh minh chứng công khai.

## 7. Các vấn đề gặp phải và cách xử lý

| Vấn đề | Cách xử lý |
|---|---|
| Docker Engine chưa hoạt động | Khởi động lại Docker Desktop. |
| Không truy cập được Docker API | Kiểm tra trạng thái Docker Desktop và khởi động Docker Engine. |
| Master Password không chính xác | Kiểm tra lại cấu hình `admin_passwd` trong `odoo.conf`. |
| Quên mật khẩu đăng nhập tài khoản Odoo | Sử dụng Odoo Shell kết nối đúng database `odoo_lab`, kiểm tra tài khoản và đặt lại mật khẩu đăng nhập. |
| Cảnh báo thư mục addons không hợp lệ | Kiểm tra đường dẫn thư mục addons; cảnh báo không ảnh hưởng đến việc chạy Odoo cơ bản khi chưa có module tùy chỉnh. |

Các dịch vụ Docker đã được khởi động lại thành công mà không xóa các volume dữ liệu.

## 8. Kết luận

Công việc triển khai Odoo 19 bằng Docker Compose đã được thực hiện thành công.

Hệ thống đáp ứng các yêu cầu:
- Odoo 19 hoạt động và kết nối được với PostgreSQL.
- Truy cập được giao diện quản trị thông qua trình duyệt.
- Cài đặt thành công các ứng dụng Contacts, Sales và Inventory.
- Dữ liệu được duy trì sau khi dừng và khởi động lại các container Docker.

**Kết luận:** Công việc PMP-9 – Deploy Odoo 19 đã hoàn thành và sẵn sàng gửi trưởng nhóm kiểm tra, đánh giá.
