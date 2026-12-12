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
| Odoo image 19.0 | Đã tải và sử dụng |
| PostgreSQL image 15 | Đã tải và sử dụng |

### 2.2. Kết quả kiểm tra môi trường

Các thao tác đã thực hiện:

- Kiểm tra phiên bản Git.
- Kiểm tra phiên bản Docker và Docker Compose.
- Chạy thử container bằng lệnh `docker run --rm hello-world`.
- Tải image `odoo:19.0`.
- Tải image `postgres:15`.
- Kiểm tra danh sách Docker images.

**Kết quả:** Các công cụ cần thiết đã được cài đặt và kiểm tra. Hai image Odoo 19.0 và PostgreSQL 15 đã được tải thành công để phục vụ triển khai.

### 2.3. Kết quả triển khai Odoo thực tế

Trong nhiệm vụ PMP-9, em đã tiếp tục sử dụng môi trường Docker đã chuẩn bị để triển khai Odoo 19 Community cùng PostgreSQL 15 bằng Docker Compose.

Các công việc đã thực hiện và xác nhận:

1. Tạo cấu hình `compose.yaml` để khai báo hai dịch vụ Odoo và PostgreSQL.
2. Chuẩn bị các biến môi trường và cấu hình kết nối cơ sở dữ liệu.
3. Kiểm tra cấu hình bằng lệnh `docker compose config --quiet`.
4. Khởi chạy các dịch vụ bằng lệnh `docker compose up -d`.
5. Kiểm tra trạng thái container bằng `docker compose ps`. Container PostgreSQL ở trạng thái Healthy và container Odoo đã khởi chạy.
6. Kiểm tra phiên bản máy chủ Odoo, kết quả là `Odoo Server 19.0-20261203`.
7. Truy cập giao diện Odoo thông qua địa chỉ `http://127.0.0.1:8069`.
8. Tạo cơ sở dữ liệu thực hành có tên `odoo_lab`.
9. Cài đặt và kiểm tra các ứng dụng Contacts, Sales và Inventory.
10. Tạo dữ liệu thử nghiệm, dừng và khởi động lại container bằng `docker compose stop` và `docker compose start`.
11. Kiểm tra lại trạng thái container và dữ liệu sau khi khởi động lại. Dữ liệu thử nghiệm vẫn được giữ lại.

**Kết quả:** Việc triển khai Odoo 19 và PostgreSQL 15 bằng Docker Compose đã thực hiện thành công. Giao diện Odoo truy cập được, các ứng dụng cần kiểm tra đã được cài đặt và dữ liệu được duy trì sau khi dừng, khởi động lại container.

**Phạm vi:** Kết quả trên là kết quả triển khai hệ thống tại PMP-9. Không đồng nghĩa với việc custom addon Lab Equipment đã được phát triển, cài đặt hoặc kiểm thử thành công.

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
| Tài liệu kỹ thuật trong `docs/` | Có | Lưu tài liệu kỹ thuật cần quản lý phiên bản |
| `README.md` | Có | Hướng dẫn sử dụng và triển khai dự án |
| `requirements.txt` (nếu có) | Có | Khai báo các thư viện cần thiết |

### 3.2. Các file không được commit

| File/thư mục | Commit? | Lý do |
|---|---|---|
| `.env` | Không | Có thể chứa mật khẩu và thông tin bí mật |
| `config/odoo.conf` | Không nếu chứa mật khẩu thật | Có thể chứa master password |
| `backups/` | Không nếu chứa dữ liệu thực tế hoặc nhạy cảm | Có thể chứa dữ liệu hệ thống |
| Database dump | Không nếu chứa dữ liệu thực tế hoặc nhạy cảm | Có thể chứa thông tin của người dùng |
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

### 3.4. Cấu trúc repository và quy định lưu trữ tài liệu

Cấu trúc đề xuất cần phân biệt rõ mã nguồn, cấu hình, tài liệu kỹ thuật trên GitHub và báo cáo cá nhân trên Confluence.

**Cấu trúc đề xuất trên GitHub:**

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
├── docs/
│   ├── SRS.md
│   ├── SWD.md
│   ├── TEST_PLAN.md
│   ├── DATA_DICTIONARY.md
│   ├── ROLE_MATRIX.md
│   └── DEPLOYMENT.md
│
└── evidence/
    └── Các ảnh minh chứng kỹ thuật phù hợp
```

**Quy định lưu trữ tài liệu của nhóm:**

| Nền tảng | Nội dung lưu trữ |
|---|---|
| GitHub | Mã nguồn, cấu hình mẫu, tài liệu kỹ thuật, hướng dẫn triển khai và các minh chứng kỹ thuật phù hợp |
| Confluence | Báo cáo cá nhân, báo cáo tuần, biên bản cuộc họp và nội dung báo cáo phục vụ nghiệm thu |
| Jira | Quản lý nhiệm vụ, tiến độ, trạng thái công việc và liên kết đến kết quả nghiệm thu |

Báo cáo cá nhân PMP-9 và PMP-10 được đăng thành hai trang riêng trong Confluence, tại mục `04. Individual Reports`. Không xem báo cáo cá nhân trên Confluence là tài liệu bắt buộc phải lưu trong thư mục `docs/individual/` trên GitHub.

Cấu trúc trên là cấu trúc đề xuất để tổ chức repository và tài liệu; không khẳng định tất cả các thư mục, file và module đã được tạo hoàn chỉnh.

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

**Lưu ý về kết quả thực hành:** Các nội dung tại mục 4 là phần nghiên cứu, phân tích thiết kế và xác định yêu cầu kiểm thử. Trong phạm vi công việc đã xác nhận, em đã triển khai và kiểm tra hệ thống Odoo 19 tại PMP-9, nhưng chưa có kết quả thực tế chứng minh module Lab Equipment đã được phát triển, cài đặt và kiểm thử hoàn chỉnh. Vì vậy, các trường hợp kiểm thử trên được trình bày dưới dạng nội dung cần thực hiện, không phải kết quả đã đạt.

---

## 5. Bằng chứng thực hành và xử lý lỗi

### 5.1. Bằng chứng triển khai hệ thống

Các minh chứng triển khai Odoo 19 được thực hiện trong nhiệm vụ PMP-9. Những nội dung cần giữ lại và liên kết trong báo cáo này gồm:

- Ảnh cấu trúc thư mục triển khai.
- Ảnh cấu hình Docker Compose và cấu hình môi trường đã che thông tin bí mật.
- Ảnh kiểm tra cấu hình Docker Compose.
- Ảnh trạng thái các container Odoo và PostgreSQL.
- Ảnh phiên bản Odoo.
- Ảnh giao diện Odoo và database `odoo_lab`.
- Ảnh các ứng dụng Contacts, Sales và Inventory đã cài đặt.
- Ảnh dữ liệu trước và sau khi dừng, khởi động lại container.

**Liên kết báo cáo thực hành PMP-9:** [[https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/3](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/3) link dẫn pmp 9]

Các ảnh minh chứng cần được đính kèm trực tiếp vào trang Confluence hoặc dẫn liên kết đến vị trí lưu trữ phù hợp trên GitHub. Khi sử dụng ảnh từ GitHub, cần kiểm tra đường dẫn và quyền truy cập trước khi Publish.

### 5.2. Minh chứng dữ liệu sau khi khởi động lại

Trong quá trình PMP-9, em đã tạo dữ liệu thử nghiệm, dừng container và khởi động lại bằng Docker Compose. Sau đó, em kiểm tra lại dữ liệu trên giao diện Odoo và xác nhận dữ liệu vẫn được giữ lại.

Minh chứng cần trình bày theo thứ tự:

1. Ảnh dữ liệu trước khi dừng container.
2. Ảnh trạng thái container sau khi khởi động lại.
3. Ảnh dữ liệu sau khi khởi động lại.

**Lưu ý bảo mật:** Trước khi đưa ảnh Data Persistence vào báo cáo chính thức, cần che email, số điện thoại và các thông tin cá nhân khác nếu xuất hiện. Đồng thời kiểm tra các ảnh đã đăng trên GitHub; nếu ảnh cũ còn để lộ thông tin cá nhân, cần thay thế bằng ảnh đã che hoặc xử lý quyền truy cập phù hợp.

### 5.3. Các vấn đề và hướng xử lý

| Vấn đề | Hướng xử lý |
|---|---|
| Container không khởi động | Kiểm tra `docker compose ps` và `docker compose logs` |
| Không truy cập được Odoo | Kiểm tra cổng 8069 và trạng thái container |
| Odoo không kết nối PostgreSQL | Kiểm tra tên dịch vụ, thông tin đăng nhập và cấu hình mạng |
| Thay đổi addon không được cập nhật | Kiểm tra mount volume và cập nhật module |
| File bí mật có nguy cơ bị commit | Kiểm tra `.gitignore` và trạng thái Git trước khi commit |

Các tình huống trên là những lỗi có thể gặp và cách xử lý đề xuất; không phải khẳng định rằng tất cả đã xảy ra trong quá trình thực hành.

---

## 6. Kết quả thực hiện và những nội dung còn hạn chế

### 6.1. Kết quả đã thực hiện

Qua quá trình chuẩn bị môi trường và triển khai tại PMP-9, em đã thực hiện được:

1. Cài đặt và kiểm tra WSL2, Docker Desktop và Git.
2. Tải và sử dụng image Odoo 19.0 cùng PostgreSQL 15.
3. Tạo cấu hình Docker Compose cho hai dịch vụ Odoo và PostgreSQL.
4. Kiểm tra cấu hình và khởi chạy hệ thống bằng Docker Compose.
5. Truy cập giao diện Odoo 19 trên trình duyệt.
6. Tạo database thực hành `odoo_lab`.
7. Cài đặt các ứng dụng Contacts, Sales và Inventory.
8. Kiểm tra trạng thái container và phiên bản máy chủ Odoo.
9. Dừng và khởi động lại container, sau đó xác nhận dữ liệu thử nghiệm vẫn được duy trì.

Những kết quả trên là bằng chứng thực hành triển khai hệ thống Odoo 19, được thực hiện trong nhiệm vụ PMP-9 và được sử dụng để cập nhật báo cáo PMP-10.

### 6.2. Nội dung còn hạn chế

Bên cạnh các kết quả đã đạt được, vẫn còn những nội dung cần tiếp tục thực hiện:

- Chưa có bằng chứng về việc phát triển và cài đặt hoàn chỉnh custom addon Lab Equipment.
- Chưa có kết quả kiểm thử thực tế cho các trường hợp nghiệp vụ của module Lab Equipment.
- Chưa có kết quả kiểm thử backup và restore cơ sở dữ liệu thực tế.
- Cần tiếp tục hoàn thiện tài liệu kỹ thuật và tổ chức minh chứng theo quy định của nhóm.

Các hạn chế trên được phân biệt với kết quả triển khai Odoo tại PMP-9 để tránh nhầm lẫn giữa việc hệ thống đã chạy thành công và việc custom addon đã được phát triển, kiểm thử hoàn chỉnh.

---

## 7. Kết luận

Qua nhiệm vụ PMP-10, em đã tìm hiểu được cách tổ chức repository cho dự án Odoo 19, cách phân loại file cần commit và không nên commit, vai trò của Docker Compose, Custom Addon và ORM.

Thông qua phần thực hành tại PMP-9, em đã triển khai thành công Odoo 19 Community cùng PostgreSQL 15 bằng Docker Compose, truy cập được giao diện hệ thống, tạo database `odoo_lab`, cài đặt Contacts, Sales và Inventory. Em cũng đã kiểm tra việc duy trì dữ liệu sau khi dừng và khởi động lại container.

Bên cạnh đó, em hiểu rõ hơn tầm quan trọng của việc bảo vệ thông tin cấu hình, không đưa mật khẩu và dữ liệu nhạy cảm lên GitHub. Việc sử dụng module riêng giúp mở rộng chức năng Odoo mà không cần chỉnh sửa trực tiếp mã nguồn lõi.

Các nội dung phát triển và kiểm thử custom addon vẫn cần được thực hiện và có minh chứng riêng. Em sẽ tiếp tục hoàn thiện những phần còn thiếu, đồng thời tuân thủ quy định của nhóm về quản lý mã nguồn trên GitHub, báo cáo trên Confluence và theo dõi nhiệm vụ trên Jira.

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
