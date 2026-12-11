1. Mục tiêu
- Tạo compose.yaml, .env và config/odoo.conf
- Chạy docker compose config --quiet, docker compose up -d, docker compose ps
- Mở localhost:8069, tạo database lab
- cài thử Contacts/Sales/Inventory, kiểm tra dừng/chạy lại vẫn giữ dữ liệu
2. Cấu hình
Đã tạo file cấu hình:
- compose.yaml
- .env
- config/odoo.conf
Đã kiểm tra cấu hình bằng lệnh ở Powershell:
``` docker compose config --quiet ```
Kết quả: Cấu hình hợp lệ không xảy ra lỗi 
![docker compose config](Images/docker-compose-config.jpg)
3. Khởi chạy Odoo
Các lệnh thực hiện:
```
    docker compose up -d
    docker compose pd
```
Kết quả: Các container hoạt động bình thường
![docker compose up -d](Images/docker-compose-up-d.jpg)

Lệnh này sẽ hiển thị trạng thái các container:
- odoo: Up
- db: Up
- Cổng truy cập: 8069
- ![docker compose ps](Images/docker-compose-ps.jpg)

4. Kiểm tra giao diện Odoo
- Địa chỉ: http://localhost:8069
- Database: lab
- Ứng dụng đã kiểm tra: Contacts, Sales, Inventory.
![Cài Contacts,Sales,Inventory](Images/Cai-Contact-Sales-Inventory.jpg)

5.Kiểm tra trạng thái container và log
Các lệnh:
```
docker compose ps
docker compose logs --tail=50

```
Kết quả: 

6. Kiểm tra phiên bản Odoo

docker compose exec odoo odoo --version

Kết quả: 

Minh chứng: 

7. Kiểm tra Persistence

Thực hiện dừng và khởi động lại container:
```
docker compose stop
docker compose start
docker compose ps
```
Sau khi khởi động lại, kiểm tra database lab và các ứng dụng đã cài đặt.

Kết quả: 

Minh chứng: 

8. Kết luận

Đã thực hiện triển khai Odoo bằng Docker Compose và kiểm tra cấu hình, trạng thái container, phiên bản Odoo và khả năng lưu trữ dữ liệu sau khi khởi động lại.

9. Bảo mật

Không đưa mật khẩu, file .env chứa secret hoặc thông tin nhạy cảm lên Git.











