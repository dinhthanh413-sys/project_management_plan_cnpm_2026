# PMP-10 – BÁO CÁO CÁ NHÂN
## Tìm hiểu Git, cấu trúc dự án và Odoo 19 ERP

**Người thực hiện:** Nguyễn Quốc Tuấn  
**Nhiệm vụ:** PMP-10  
**Dự án:** Odoo 19 ERP – Docker và Custom Module

---

## 1. Tổng quan về ERP và kiến trúc Odoo

### 1.1. ERP là gì?

ERP (Enterprise Resource Planning) là hệ thống hoạch định nguồn lực doanh nghiệp, giúp quản lý và kết nối các hoạt động như:

- Quản lý khách hàng.
- Quản lý bán hàng.
- Quản lý kho.
- Quản lý nhân sự.
- Quản lý kế toán và tài chính.

Odoo là một nền tảng ERP có nhiều ứng dụng tích hợp. Doanh nghiệp có thể cài đặt các ứng dụng có sẵn hoặc phát triển module riêng để đáp ứng nhu cầu quản lý.

### 1.2. Kiến trúc cơ bản của Odoo

Odoo có thể được hiểu thông qua ba thành phần chính:

- **Presentation Layer:** Giao diện người dùng, nơi người dùng thao tác trên trình duyệt.
- **Application Layer:** Xử lý nghiệp vụ bằng Python, các module và ORM của Odoo.
- **Data Layer:** Cơ sở dữ liệu PostgreSQL dùng để lưu trữ thông tin.

Docker Compose hỗ trợ triển khai các dịch vụ Odoo và PostgreSQL trong những container riêng biệt.

---

## 2. Kết quả thực hành và môi trường

### 2.1. Môi trường đã chuẩn bị

Các công cụ và môi trường đã được kiểm tra trong quá trình chuẩn bị:

| Thành phần | Kết quả |
|---|---|
| Windows | Đã sử dụng |
| WSL2 Ubuntu | Đã cài đặt |
| Docker Desktop | Đã cài đặt |
| Docker Engine | Phiên bản 29.10.1 |
| Docker Compose | Phiên bản 5.8.1 |
| Git | Phiên bản 2.56.1 |
| Odoo image 19.0 | Đã tải |
| PostgreSQL image 15 | Đã tải |

### 2.2. Kết quả kiểm tra

Các thao tác đã thực hiện và có kết quả:

- Kiểm tra phiên bản Git.
- Kiểm tra phiên bản Docker và Docker Compose.
- Chạy thử container bằng lệnh `docker run --rm hello-world`.
- Tải image `odoo:19.0`.
- Tải image `postgres:15`.
- Kiểm tra danh sách Docker images.

**Kết quả:** Các bước kiểm tra công cụ và tải image Docker đã thực hiện thành công.

### 2.3. Những nội dung chưa xác nhận

Tại thời điểm viết báo cáo, chưa có đủ bằng chứng để xác nhận các bước sau đã hoàn thành:

- Khởi chạy toàn bộ hệ thống bằng `docker compose up -d`.
- Kiểm tra trạng thái dịch vụ Odoo và PostgreSQL.
- Truy cập giao diện Odoo tại `http://localhost:8069`.
- Tạo cơ sở dữ liệu thực hành.
- Cài đặt và kiểm tra Contacts, Sales, Inventory.
- Kiểm tra dữ liệu vẫn được giữ lại sau khi dừng và khởi động lại container.
- Hoàn thành custom addon và kiểm thử addon trên Odoo.

Các nội dung trên cần tiếp tục thực hiện và bổ sung ảnh minh chứng. Không xem việc tải image thành công là bằng chứng hệ thống Odoo đã triển khai thành công.

---

## 3. Phân loại file cần commit và không cần commit

### 3.1. Các file nên commit lên Git

| File/thư mục | Commit? | Lý do |
|---|---|---|
| `compose.yaml` | Có | Lưu cấu hình triển khai Docker Compose |
| `.env.example` | Có | Cung cấp mẫu biến môi trường |
| `.gitignore` | Có | Quy định các file không được đưa lên Git |
| `config/odoo.conf.example` | Có | Cung cấp mẫu cấu hình Odoo |
| `addons/` | Có | Chứa mã nguồn module mở rộng |
| `docs/` | Có | Lưu tài liệu phân tích, thiết kế và kiểm thử |
| `README.md` | Có | Hướng dẫn sử dụng và triển khai dự án |
| `requirements.txt` (nếu có) | Có | Khai báo các thư viện cần thiết |

### 3.2. Các file không được commit

| File/thư mục | Commit? | Lý do |
|---|---|---|
| `.env` | Không | Có thể chứa mật khẩu và thông tin bí mật |
| `config/odoo.conf` | Không nếu chứa mật khẩu thật | Có thể chứa master password |
| `backups/` | Không | Chứa dữ liệu sao lưu, có thể có dữ liệu nhạy cảm |
| Database dump | Không | Có thể chứa toàn bộ dữ liệu hệ thống |
| Filestore | Không | Chứa file đính kèm và dữ liệu phát sinh |
| `__pycache__/` | Không | File cache Python, không cần thiết |
| `*.pyc` | Không | File bytecode được tạo tự động |
| `.DS_Store` | Không | File hệ thống macOS |
| `.vscode/` | Thông thường không | Cấu hình cá nhân của môi trường phát triển |
| Token và mật khẩu | Không | Thông tin xác thực cần được bảo vệ |

### 3.3. Vai trò của file mẫu cấu hình

- `.env.example` chứa tên các biến môi trường và giá trị mẫu, không chứa mật khẩu thật.
- `config/odoo.conf.example` cung cấp cấu hình mẫu cho Odoo.
- Mỗi thành viên tự tạo `.env` và `config/odoo.conf` trên máy cá nhân.
- `.gitignore` giúp hạn chế việc đưa nhầm file nhạy cảm lên repository.

### 3.4. Cấu trúc repository đề xuất

```text
odoo-lab/
│
├── compose.yaml
├── .env.example
├── .gitignore
├── README.md
│
├── config/
│   └── odoo.conf.example
│
├── addons/
│   ├── lab_equipment/
│   │   ├── __init__.py
│   │   ├── __manifest__.py
│   │   ├── models/
│   │   ├── views/
│   │   ├── security/
│   │   ├── data/
│   │   └── tests/
│   │
│   └── lab_sale_extension/
│       ├── __init__.py
│       ├── __manifest__.py
│       ├── models/
│       ├── views/
│       └── security/
│
└── docs/
    ├── SRS.md
    ├── SWD.md
    ├── TEST_PLAN.md
    ├── DATA_DICTIONARY.md
    ├── ROLE_MATRIX.md
    ├── DEPLOYMENT.md
    │
    └── individual/
        └── tuan/
            └── report.md
```

Cấu trúc trên là cấu trúc đề xuất để tổ chức mã nguồn và tài liệu, không khẳng định tất cả các file và module đã được tạo hoàn chỉnh.

---

## 4. Tìm hiểu Custom Addon và ORM trong Odoo

### 4.1. Custom Addon là gì?

Addon là module dùng để bổ sung hoặc mở rộng chức năng cho Odoo.

Thay vì chỉnh sửa trực tiếp mã nguồn lõi của Odoo, người phát triển nên tạo module riêng trong thư mục `addons/`.

Một addon cơ bản thường có:

- `__manifest__.py`: Khai báo tên module, phiên bản, phụ thuộc và các file dữ liệu.
- `__init__.py`: Khởi tạo và nạp các thành phần của module.
- `models/`: Chứa các lớp và logic nghiệp vụ.
- `views/`: Chứa giao diện XML.
- `security/`: Chứa quyền truy cập và quy tắc bảo mật.
- `data/`: Chứa dữ liệu được nạp khi cài module.
- `tests/`: Chứa các trường hợp kiểm thử.

### 4.2. ORM là gì?

ORM (Object Relational Mapping) là cơ chế ánh xạ giữa đối tượng trong Python và bảng dữ liệu trong cơ sở dữ liệu.

ORM giúp lập trình viên thao tác dữ liệu thông qua các phương thức Python mà không cần viết SQL cho mọi thao tác.

Một số phương thức thường dùng:

| Phương thức | Chức năng |
|---|---|
| `create()` | Tạo bản ghi mới |
| `search()` | Tìm kiếm bản ghi theo điều kiện |
| `browse()` | Truy cập bản ghi theo ID |
| `write()` | Cập nhật dữ liệu |
| `unlink()` | Xóa bản ghi |

Sử dụng ORM giúp tận dụng cơ chế bảo mật, kiểm tra dữ liệu và xử lý nghiệp vụ của Odoo. Không nên sử dụng SQL trực tiếp khi ORM đã đáp ứng được yêu cầu.

### 4.3. Các loại Model

- `models.Model`: Dùng để tạo các đối tượng dữ liệu được lưu trong cơ sở dữ liệu.
- `models.TransientModel`: Dùng cho dữ liệu tạm thời, ví dụ wizard.
- `models.AbstractModel`: Dùng để xây dựng lớp mô hình dùng chung.

Một số thuộc tính quan trọng:

- `_name`: Khai báo tên model mới.
- `_inherit`: Kế thừa hoặc mở rộng model có sẵn.

### 4.4. Ví dụ module Lab Equipment

Module Lab Equipment có thể được sử dụng để quản lý thiết bị phòng thực hành.

Các thông tin chính:

- Mã thiết bị.
- Tên thiết bị.
- Danh mục.
- Ngày mua.
- Số lượng.
- Đơn giá.
- Tổng giá trị.
- Trạng thái thiết bị.

Công thức tổng giá trị:

`Tổng giá trị = Số lượng × Đơn giá`

Một số điều kiện nghiệp vụ:

- Mã thiết bị không được trùng.
- Số lượng phải lớn hơn 0.
- Đơn giá phải lớn hơn hoặc bằng 0.
- Trạng thái gồm Available, In Use và Maintenance.
- Người dùng nội bộ được đọc, tạo và cập nhật nhưng không được xóa trực tiếp nếu theo yêu cầu phân quyền; có thể lưu trữ thiết bị.
- Người dùng Portal không được cấp quyền truy cập module nếu không có yêu cầu riêng.

### 4.5. Kiểm thử module

Các nội dung cần kiểm thử:

- Kiểm tra tạo thiết bị.
- Kiểm tra mã thiết bị bị trùng.
- Kiểm tra số lượng không hợp lệ.
- Kiểm tra đơn giá âm.
- Kiểm tra giá trị tính toán.
- Kiểm tra quyền truy cập của người dùng nội bộ.
- Kiểm tra người dùng Portal không được truy cập trái phép.

Đối với giao diện Odoo 19, cần lưu ý sử dụng cú pháp `<list>` và `view_mode="list,form"` theo hướng dẫn, thay vì sử dụng cú pháp `<tree>` cũ.

**Lưu ý:** Đây là các yêu cầu và nội dung phân tích phục vụ phát triển, chưa phải kết quả kiểm thử thực tế của module.

---

## 5. Bằng chứng thực hành và xử lý lỗi

### 5.1. Bằng chứng đã có

Các kết quả đã xác nhận trong quá trình chuẩn bị:

- WSL2 Ubuntu đã được cài đặt.
- Docker Desktop đã được cài đặt.
- Lệnh chạy thử `hello-world` thành công.
- Image Odoo 19.0 đã được tải.
- Image PostgreSQL 15 đã được tải.
- Git đã được cài đặt và kiểm tra phiên bản.

Cần bổ sung ảnh chụp màn hình thực tế vào báo cáo hoặc thư mục tài liệu minh chứng khi có.

### 5.2. Các vấn đề cần lưu ý

| Vấn đề | Hướng xử lý |
|---|---|
| Container không khởi động | Kiểm tra `docker compose ps` và `docker compose logs` |
| Không truy cập được Odoo | Kiểm tra cổng 8069 và trạng thái container |
| Odoo không kết nối PostgreSQL | Kiểm tra tên dịch vụ, thông tin đăng nhập và cấu hình mạng |
| Thay đổi addon không được cập nhật | Kiểm tra mount volume và cập nhật module |
| File bí mật có nguy cơ bị commit | Kiểm tra `.gitignore` và trạng thái Git trước khi commit |

Các tình huống trên là những lỗi có thể gặp và cách xử lý đề xuất, không phải khẳng định rằng tất cả đã xảy ra trong quá trình thực hành.

---

## 6. Nội dung chưa hoàn thành và hạn chế

Tại thời điểm lập báo cáo, các nội dung sau cần tiếp tục kiểm tra hoặc bổ sung minh chứng:

1. Chưa xác nhận hệ thống Odoo và PostgreSQL đã khởi chạy hoàn chỉnh bằng Docker Compose.
2. Chưa xác nhận đã truy cập được giao diện Odoo trên trình duyệt.
3. Chưa xác nhận đã tạo database thực hành và cài đặt các ứng dụng Contacts, Sales, Inventory.
4. Chưa xác nhận dữ liệu được bảo toàn sau khi dừng và khởi động lại container.
5. Chưa có bằng chứng hoàn chỉnh về việc tạo, cài đặt và kiểm thử custom addon.
6. Chưa có kết quả kiểm thử backup và restore thực tế.

Các bước tiếp theo là thực hiện những nội dung còn thiếu, lưu ảnh minh chứng và cập nhật báo cáo khi có kết quả thực tế.

---

## 7. Kết luận

Qua nhiệm vụ PMP-10, em đã tìm hiểu được cách tổ chức repository cho dự án Odoo 19, cách phân loại file cần commit và không nên commit, vai trò của Docker Compose, Custom Addon và ORM.

Em cũng hiểu được tầm quan trọng của việc bảo vệ thông tin cấu hình, không đưa mật khẩu và dữ liệu nhạy cảm lên GitHub. Việc sử dụng module riêng giúp mở rộng chức năng Odoo mà không cần chỉnh sửa trực tiếp mã nguồn lõi.

Các bước triển khai và kiểm thử Odoo còn chưa được xác nhận đầy đủ sẽ tiếp tục được thực hiện và bổ sung minh chứng.

---

## 8. Tài liệu tham khảo

1. Tài liệu hướng dẫn Odoo 19 ERP, Docker và Custom Module được cung cấp trong dự án.
2. Tài liệu hướng dẫn Sprint 1 – Phúc và Tuấn.
3. Tài liệu chính thức Odoo: https://www.odoo.com/documentation/19.0/
4. Tài liệu Docker Compose: https://docs.docker.com/compose/

---

## 9. Công cụ hỗ trợ thực hiện

Trong quá trình thực hiện nhiệm vụ, em có sử dụng **ChatGPT (OpenAI)** làm công cụ hỗ trợ học tập và soạn thảo báo cáo.

ChatGPT được sử dụng để:
- Hỗ trợ tìm hiểu và hệ thống hóa kiến thức về Git, Odoo 19, Custom Addon và ORM.
- Giải thích chức năng của các thành phần trong cấu trúc dự án.
- Hỗ trợ phân loại file cần commit và không nên commit.
- Hỗ trợ sắp xếp nội dung, kiểm tra lỗi diễn đạt và định dạng báo cáo Markdown.

Toàn bộ nội dung được em xem xét, đối chiếu với tài liệu hướng dẫn của dự án và chịu trách nhiệm kiểm tra tính chính xác trước khi nộp. ChatGPT chỉ đóng vai trò là công cụ hỗ trợ, không thay thế quá trình tìm hiểu và thực hiện của cá nhân.
