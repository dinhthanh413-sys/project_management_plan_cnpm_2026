# PMP-9: BÁO CÁO TRIỂN KHAI ODOO 19 BẰNG DOCKER COMPOSE

**Sinh viên:** Nguyễn Quốc Tuấn  
**Mã công việc:** PMP-9  
**Dự án:** ERP Odoo 19  
**Branch:** `PMP-9-deploy-odoo`  
**Thời gian thực hiện:** 10/12/2026 – 13/12/2026

---

## 1. Mục tiêu

Thực hiện triển khai hệ thống Odoo 19 Community bằng Docker Compose kết hợp PostgreSQL 15. Kiểm tra khả năng khởi động hệ thống, truy cập giao diện Odoo, cài đặt các ứng dụng cơ bản và khả năng duy trì dữ liệu sau khi dừng và khởi động lại container.

## 2. Môi trường thực hiện

| Thành phần | Thông tin |
|---|---|
| Hệ điều hành | Windows |
| Công cụ triển khai | Docker Desktop |
| Công cụ quản lý container | Docker Compose |
| Hệ thống ERP | Odoo 19 Community |
| Cơ sở dữ liệu | PostgreSQL 15 |
| Địa chỉ truy cập | http://localhost:8069 |
| Database thực hành | `odoo_lab` |

## 3. Cấu trúc thư mục

Các file cấu hình và hình ảnh minh chứng được sắp xếp theo cấu trúc dự án để thuận tiện quản lý và kiểm tra.

![Cấu trúc thư mục dự án](evidence/<img width="432" height="858" alt="01-folder-structure" src="https://github.com/user-attachments/assets/1b7005aa-8ae6-4fc2-a923-ee607c5304db" />
)

## 4. Cấu hình Docker Compose

Sử dụng Docker Compose để định nghĩa và quản lý hai dịch vụ chính là Odoo và PostgreSQL.

### 4.1. File Compose

![Cấu hình Docker Compose](evidence/<img width="1876" height="1618" alt="02a-compose" src="https://github.com/user-attachments/assets/0fe92c99-d304-4ed9-a0b6-54c91965f0fc" />
)

### 4.2. File biến môi trường

Các biến môi trường được thiết lập riêng trong file `.env`, giúp quản lý thông tin cấu hình và hạn chế đưa thông tin nhạy cảm trực tiếp vào mã nguồn.

![Cấu hình biến môi trường](evidence/<img width="1742" height="978" alt="02b-env" src="https://github.com/user-attachments/assets/21ae3cd2-a18a-4849-ac8e-49038fef1727" />
)

### 4.3. File cấu hình Odoo

![Cấu hình Odoo](evidence/<img width="1840" height="962" alt="02c-odoo-conf" src="https://github.com/user-attachments/assets/27dddb5b-8d29-4d22-8571-e10264416ce0" />
)

### 4.4. Kiểm tra cấu hình

Sử dụng lệnh sau để kiểm tra tính hợp lệ của cấu hình Docker Compose:

```powershell
docker compose config --quiet
$LASTEXITCODE
```

Kết quả mã thoát bằng `0` cho biết cấu hình hợp lệ.

![Kết quả kiểm tra Docker Compose](evidence/<img width="1834" height="1082" alt="03-compose-config-check" src="https://github.com/user-attachments/assets/d600069c-f0b1-4ade-b32e-d554f85a090e" />
)

## 5. Triển khai hệ thống Odoo 19

Sau khi hoàn tất cấu hình, tiến hành khởi chạy các dịch vụ bằng Docker Compose.

### 5.1. Kiểm tra trạng thái container

![Trạng thái container](evidence/<img width="2338" height="1204" alt="04a-container-status" src="https://github.com/user-attachments/assets/5bec09be-53a7-44e7-9ba5-f56d90cee733" />
)

### 5.2. Kiểm tra phiên bản Odoo

Phiên bản máy chủ được kiểm tra là Odoo Server 19.0-20261203.

![Phiên bản Odoo](evidence/<img width="2322" height="1214" alt="04b-odoo-version" src="https://github.com/user-attachments/assets/3e294bc5-0a9a-4404-b8a4-0dfc20b9e61b" />
)

### 5.3. Truy cập giao diện hệ thống

Truy cập Odoo thông qua địa chỉ `http://localhost:8069`.

![Giao diện Odoo](evidence/<img width="2874" height="1620" alt="04c-odoo-interface" src="https://github.com/user-attachments/assets/f16f0a62-e62b-42e0-8648-2f2ecdc15a24" />
)

### 5.4. Kiểm tra cơ sở dữ liệu

Cơ sở dữ liệu sử dụng trong quá trình thực hành là `odoo_lab`.

![Cơ sở dữ liệu Odoo](evidence/04-odoo-database.png)

### 5.5. Cài đặt ứng dụng

Tiến hành cài đặt và kiểm tra các ứng dụng cơ bản:
- Contacts.
- Sales.
- Inventory.

![Các ứng dụng đã cài đặt](evidence/<img width="392" height="664" alt="04d-installed-apps" src="https://github.com/user-attachments/assets/bfedacfe-e9cb-4a65-8188-219760a277df" />
)

## 6. Kiểm tra khả năng duy trì dữ liệu

Để kiểm tra dữ liệu có được duy trì sau khi khởi động lại container hay không, tiến hành tạo một liên hệ thử nghiệm có tên `Test PMP9`.

### 6.1. Dữ liệu trước khi khởi động lại

![Dữ liệu trước khi restart](evidence/<img width="1738" height="1240" alt="05-before-restart" src="https://github.com/user-attachments/assets/3af39761-d056-4449-8599-af7138665542" />
)

### 6.2. Dừng và khởi động lại container

Sử dụng các lệnh:

```powershell
docker compose stop
docker compose start
docker compose ps
```

Sau khi khởi động lại, kiểm tra trạng thái hoạt động của các container.

![Container sau khi restart](evidence/<img width="2338" height="1214" alt="06-container-after-restart" src="https://github.com/user-attachments/assets/6d46ffa1-c9ae-4186-b556-abfd1ba415da" />
)

### 6.3. Kiểm tra dữ liệu sau khi khởi động lại

Truy cập lại hệ thống Odoo và kiểm tra liên hệ `Test PMP9`. Kết quả cho thấy bản ghi vẫn được giữ lại sau quá trình dừng và khởi động lại container.

![Dữ liệu sau khi restart](evidence/<img width="2856" height="1516" alt="07-data-after-restart" src="https://github.com/user-attachments/assets/2519364e-c150-4501-962d-814ea926e921" />
)

## 7. Khó khăn và cách xử lý

| Khó khăn | Cách xử lý |
|---|---|
| Chạy lệnh Docker Compose tại sai thư mục nên không tìm thấy file cấu hình. | Di chuyển đến đúng thư mục chứa file Compose trước khi thực hiện lệnh. |
| Docker Desktop Engine chưa hoạt động nên một số lệnh Docker không thực hiện được. | Khởi động Docker Desktop và chờ Engine sẵn sàng. |
| Cần xác minh dữ liệu có còn sau khi container khởi động lại. | Tạo bản ghi thử nghiệm, thực hiện stop/start và kiểm tra lại dữ liệu. |

## 8. Kết quả thực hiện

Qua quá trình triển khai, đã đạt được các kết quả:

- Cấu hình và kiểm tra Docker Compose thành công.
- Triển khai Odoo 19 Community kết hợp PostgreSQL 15.
- Truy cập được giao diện Odoo thông qua cổng 8069.
- Tạo và sử dụng cơ sở dữ liệu `odoo_lab`.
- Cài đặt các ứng dụng Contacts, Sales và Inventory.
- Tạo dữ liệu thử nghiệm `Test PMP9`.
- Dừng và khởi động lại container thành công.
- Kiểm tra dữ liệu vẫn được duy trì sau khi khởi động lại.

## 9. Công cụ hỗ trợ

| Công cụ | Mục đích sử dụng |
|---|---|
| Docker Desktop | Quản lý môi trường Docker. |
| Docker Compose | Cấu hình và triển khai các dịch vụ. |
| Odoo 19 Community | Hệ thống ERP thực hành. |
| PostgreSQL 15 | Quản lý cơ sở dữ liệu. |
| PowerShell | Thực hiện lệnh triển khai và kiểm tra. |
| Visual Studio Code | Chỉnh sửa file cấu hình và tài liệu. |
| Git và GitHub | Quản lý phiên bản và lưu trữ mã nguồn, tài liệu. |
| ChatGPT | Hỗ trợ giải thích lệnh, hướng dẫn xử lý lỗi và rà soát báo cáo. |

## 10. Tài liệu tham khảo

1. Odoo Documentation 19.0: https://www.odoo.com/documentation/19.0/
2. Docker Compose Documentation: https://docs.docker.com/compose/
3. Docker Documentation: https://docs.docker.com/
4. PostgreSQL Documentation 15: https://www.postgresql.org/docs/15/

## 11. Kết luận

Thông qua nhiệm vụ PMP-9, mình đã thực hiện triển khai Odoo 19 Community bằng Docker Compose kết hợp PostgreSQL 15. Hệ thống có thể truy cập và sử dụng các ứng dụng cơ bản. Ngoài ra, mình đã kiểm tra khả năng duy trì dữ liệu thông qua quá trình dừng và khởi động lại container.

Các kết quả thực hiện được ghi nhận bằng hình ảnh minh chứng trong thư mục `evidence` của repository.
Hệ thống đáp ứng các yêu cầu:
- Odoo 19 hoạt động và kết nối được với PostgreSQL.
- Truy cập được giao diện quản trị thông qua trình duyệt.
- Cài đặt thành công các ứng dụng Contacts, Sales và Inventory.
- Dữ liệu được duy trì sau khi dừng và khởi động lại các container Docker.

**Kết luận:** Công việc PMP-9 – Deploy Odoo 19 đã hoàn thành và sẵn sàng gửi trưởng nhóm kiểm tra, đánh giá.
