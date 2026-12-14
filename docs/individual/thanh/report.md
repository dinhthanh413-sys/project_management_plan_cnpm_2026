
# PMP-15 – Phân tích tài sản Git và hoàn thiện bài cá nhân – Trần Đình Thành

## 1. Thông tin nhiệm vụ

| Thông tin | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-15 |
| Người thực hiện | Trần Đình Thành |
| Vai trò | Leader |
| Dự án | CNPM 2026 – Odoo ERP |
| Sprint | Sprint 1 |
| Branch | PMP-15-git-report |
| Jira | [PMP-15](https://dinhthanh413.atlassian.net/browse/PMP-15) |

## 2. Mục tiêu

- Nghiên cứu kiến thức nền tảng về Odoo 19 Community.
- Tổng hợp kết quả nghiên cứu và thực hành từ PMP-12 và PMP-13.
- Phân loại tài sản nên và không nên quản lý bằng Git.
- Giải thích lý do quản lý hoặc loại trừ từng nhóm tài sản.
- Đề xuất cấu trúc repository phù hợp với dự án.
- Tìm hiểu Custom Addon, ORM, phân quyền và kiểm thử.

## 3. Tổng quan ERP và kiến trúc Odoo 19

### 3.1. ERP và Odoo Community

ERP (Enterprise Resource Planning) là hệ thống hoạch định nguồn lực doanh nghiệp, giúp tích hợp các nghiệp vụ như bán hàng, mua hàng, kho và kế toán trên một hệ thống thống nhất.

Odoo Community là phiên bản ERP mã nguồn mở của Odoo, có cấu trúc module, sử dụng Python để xử lý nghiệp vụ và PostgreSQL để lưu trữ dữ liệu.



### 3.2. Kiến trúc ba tầng


| Tầng | Công nghệ | Chức năng |
|---|---|---|
| Presentation | Web, XML, JavaScript | Cung cấp giao diện để người dùng tương tác với Odoo, nhập dữ liệu, thao tác trên các ứng dụng và xem kết quả xử lý. |
| Business Logic | Python, ORM | Xử lý quy tắc nghiệp vụ, kiểm tra dữ liệu, thực hiện phân quyền và sử dụng ORM để tương tác với cơ sở dữ liệu. |
| Persistence | PostgreSQL, Filestore | PostgreSQL lưu trữ dữ liệu nghiệp vụ; Filestore lưu trữ các tệp đính kèm và dữ liệu dạng tệp của Odoo. |

**Ví dụ liên hệ với PMP-13:**

Trong quá trình thực hành, liên hệ `Test PMP-13` được tạo thông qua ứng dụng Contacts. Giao diện Odoo tiếp nhận thông tin người dùng nhập. Tầng Business Logic xử lý yêu cầu, sử dụng ORM để thao tác với model `res.partner`. Dữ liệu liên hệ được lưu trong PostgreSQL.

Sau khi dừng và khởi động lại các container, liên hệ `Test PMP-13` với ID 6 vẫn tồn tại. Đây là kết quả quan sát thực tế trong PMP-13.

## 4. Tổng hợp kết quả thực hành cá nhân

### 4.1. Kết quả PMP-12

| Nội dung | Kết quả ghi nhận |
|---|---|
| Virtualization | Đã kiểm tra trên máy cá nhân |
| WSL 2 | Đã kiểm tra môi trường WSL |
| Docker Engine | Đã kiểm tra bằng `docker version` |
| Docker Compose | Đã kiểm tra bằng `docker compose version` |
| Hello World | Chạy container thử nghiệm thành công |
| Odoo Image | Có `odoo:19.0` |
| PostgreSQL Image | Có `postgres:15` |
| Docker Pull | Kiểm tra bổ sung ngày 14/12/2026, hai image đều báo `Image is up to date` |

Trong PMP-12, môi trường Docker đã được kiểm tra thông qua các lệnh thực hành và hình ảnh minh chứng. Docker Engine có thể thực thi container, đồng thời hai image cần thiết cho việc triển khai Odoo đã có trên máy.

Trong lần kiểm tra bổ sung, Docker Engine chưa sẵn sàng kết nối. Sau khi khởi động Docker Desktop, các lệnh kiểm tra và Docker Pull được thực hiện thành công.

Báo cáo: [PMP-12](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/8)

### 4.2. Kết quả PMP-13

| Nội dung | Kết quả ghi nhận |
|---|---|
| Odoo Image | `odoo:19.0` |
| PostgreSQL Image | `postgres:15` |
| Odoo Server | `19.0-20261203` |
| Thư mục | `C:\Projects\odoo-lab` |
| Database | `odoo_lab` |
| Kiểm tra cấu hình Docker Compose | `docker compose config --quiet`, Exit code 0 |
| PostgreSQL | Healthy |
| Odoo | Up |
| Ứng dụng | Contacts, Sales, Inventory |
| Dữ liệu thử nghiệm | Test PMP-13, ID 6 |
| Kiểm tra stop/start | Dữ liệu vẫn tồn tại |

**Ý nghĩa đối với việc quản lý tài sản Git:**

Kết quả triển khai PMP-13 cho thấy một môi trường Odoo bao gồm nhiều loại tài sản khác nhau: cấu hình Docker Compose, biến môi trường, cấu hình Odoo, dữ liệu PostgreSQL, Docker Volume và tài liệu hướng dẫn.

Các thành viên cần sử dụng chung những file cấu hình mẫu và mã nguồn có thể quản lý phiên bản, nhưng không nên chia sẻ trực tiếp mật khẩu hoặc dữ liệu vận hành lên GitHub.

Ví dụ, `compose.yaml` có thể được quản lý bằng Git để hỗ trợ tái lập môi trường, trong khi `.env` chứa mật khẩu thực tế cần được loại trừ. Tương tự, `config/odoo.conf.example` có thể chia sẻ cho nhóm, nhưng `config/odoo.conf` chứa Master Password không được đưa lên repository.

Báo cáo: [PMP-13](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/9)

## 5. Phân tích tài sản quản lý bằng Git

### 5.1. Vai trò của Git

Git là hệ thống quản lý phiên bản phân tán, giúp theo dõi thay đổi của mã nguồn, cấu hình và tài liệu trong quá trình phát triển phần mềm.

Các khái niệm chính:

| Thành phần | Vai trò |
|---|---|
| Repository | Nơi quản lý mã nguồn, tài liệu và lịch sử thay đổi của dự án. |
| Branch | Cho phép thực hiện nhiệm vụ riêng mà không chỉnh sửa trực tiếp nhánh `main`. |
| Commit | Ghi nhận một tập hợp thay đổi tại thời điểm cụ thể. |
| Pull Request | Đề xuất tích hợp các thay đổi từ branch nhiệm vụ vào nhánh chính. |
| Review | Kiểm tra nội dung thay đổi, phát hiện lỗi và đánh giá trước khi tích hợp. |
| Merge | Tích hợp thay đổi đã được chấp thuận vào nhánh đích. |

Đối với dự án CNPM 2026 – Odoo ERP, GitHub được sử dụng để quản lý mã nguồn, cấu hình mẫu và tài liệu kỹ thuật. Jira được sử dụng để phân công, theo dõi tiến độ và nghiệm thu nhiệm vụ.

### 5.2. Các file nên commit

| File/Thư mục | Vai trò | Lý do quản lý bằng Git |
|---|---|---|
| `compose.yaml` | Định nghĩa các service, network và volume của Docker Compose. | Giúp các thành viên tái lập môi trường triển khai theo cấu hình thống nhất. |
| `.env.example` | Cung cấp mẫu khai báo biến môi trường. | Hướng dẫn cấu hình mà không tiết lộ mật khẩu thực tế. |
| `config/odoo.conf.example` | Cung cấp cấu hình Odoo mẫu. | Giúp thành viên thiết lập Odoo theo cấu hình tham khảo an toàn. |
| `.gitignore` | Khai báo file và thư mục cần loại trừ. | Thống nhất quy tắc quản lý file và hạn chế commit nhầm dữ liệu không phù hợp. |
| `addons/` | Chứa các module mở rộng của Odoo. | Quản lý mã nguồn do nhóm phát triển và hỗ trợ review. |
| `__manifest__.py` | Khai báo thông tin, phụ thuộc và dữ liệu của addon. | Theo dõi thay đổi cấu hình module. |
| `__init__.py` | Khởi tạo và import các thành phần Python. | Bảo đảm cấu trúc và quá trình nạp module được quản lý phiên bản. |
| `models/` | Chứa Python Model và logic nghiệp vụ. | Theo dõi và review mã nguồn xử lý nghiệp vụ. |
| `views/` | Chứa các file XML định nghĩa giao diện Odoo. | Quản lý thay đổi giao diện, biểu mẫu và menu. |
| `security/` | Chứa ACL và cấu hình phân quyền. | Kiểm tra những thay đổi ảnh hưởng đến quyền truy cập. |
| `data/` | Chứa dữ liệu khởi tạo của module. | Bảo đảm dữ liệu cấu hình cần thiết được nạp nhất quán. |
| `demo/` | Chứa dữ liệu minh họa khi cần. | Hỗ trợ phát triển và kiểm thử bằng dữ liệu mẫu không nhạy cảm. |
| `tests/` | Chứa mã kiểm thử tự động. | Theo dõi thay đổi kiểm thử và hỗ trợ kiểm tra hồi quy. |
| `docs/` | Chứa tài liệu kỹ thuật và báo cáo. | Theo dõi lịch sử thay đổi và hỗ trợ review tài liệu. |
| `README.md` | Giới thiệu dự án và hướng dẫn sử dụng. | Giúp thành viên hiểu cách thiết lập và làm việc với repository. |
| `CONTRIBUTING.md` | Quy định cách đóng góp vào dự án. | Thống nhất quy trình branch, commit, PR và review. |
| `.github/` | Chứa cấu hình GitHub, mẫu PR và workflow. | Quản lý quy trình cộng tác và cấu hình tự động hóa. |

### 5.3. Các file không nên commit

| File/Thư mục | Lý do loại trừ |
|---|---|
| `.env` | Có thể chứa tên tài khoản, mật khẩu PostgreSQL và thông tin cấu hình thực tế. |
| `config/odoo.conf` | Có thể chứa Master Password và các thông số nhạy cảm của Odoo. |
| `backups/` | Có thể chứa bản sao lưu cơ sở dữ liệu hoặc dữ liệu vận hành. |
| `filestore/` | Chứa các tệp dữ liệu và tệp đính kèm do Odoo quản lý. |
| Database dump | Có thể chứa dữ liệu nghiệp vụ, thông tin cá nhân và có dung lượng lớn. |
| `__pycache__/` | Chứa bộ nhớ đệm Python được tạo tự động trong quá trình chạy. |
| `*.pyc` | Là bytecode Python có thể được tạo lại, không phải mã nguồn cần review. |
| Token và API key | Là thông tin xác thực cần được bảo vệ, tránh truy cập trái phép. |
| Dữ liệu cá nhân thật | Không nên công khai email, số điện thoại hoặc thông tin riêng tư của người dùng. |

### 5.4. Bảo mật thông tin

Cần phân biệt file cấu hình sử dụng trên môi trường thực tế và file cấu hình mẫu được chia sẻ trên GitHub.

File `.env` chứa các giá trị thực tế cần thiết để vận hành hệ thống, trong khi `.env.example` chỉ mô tả những biến môi trường cần khai báo và sử dụng giá trị thay thế an toàn.

Tương tự, `config/odoo.conf` có thể chứa Master Password, còn `config/odoo.conf.example` được sử dụng làm tài liệu tham khảo để các thành viên thiết lập cấu hình riêng.

File `.gitignore` giúp ngăn Git tự động theo dõi những file chưa được quản lý và khớp với quy tắc loại trừ. Tuy nhiên, nếu một file nhạy cảm đã được commit trước đó, việc bổ sung tên file vào `.gitignore` không tự xóa file khỏi lịch sử Git.



## 6. Cấu trúc repository đề xuất

### 6.1. Cây thư mục

```text
project_management_plan_cnpm_2026/
├── .github/
│   ├── pull_request_template.md
│   └── workflows/
├── addons/
│   └── custom_addon/
│       ├── __init__.py
│       ├── __manifest__.py
│       ├── models/
│       ├── views/
│       ├── security/
│       ├── data/
│       ├── demo/
│       └── tests/
├── config/
│   └── odoo.conf.example
├── docs/
│   ├── PMP/
│   ├── SRS/
│   ├── SWD/
│   ├── meetings/
│   ├── reports/
│   ├── testing/
│   └── individual/
│       ├── thanh/
│       │   ├── docker.md
│       │   ├── deployment.md
│       │   ├── report.md
│       │   └── images/
│       ├── tuan/
│       └── phuc/
├── compose.yaml
├── .env.example
├── .gitignore
├── CONTRIBUTING.md
└── README.md
```

### 6.2. Chức năng các thư mục

| Thư mục | Chức năng |
|---|---|
| `.github/` | Quản lý mẫu Pull Request và workflow tự động hóa. |
| `addons/` | Quản lý mã nguồn các module mở rộng Odoo. |
| `config/` | Lưu trữ cấu hình mẫu phục vụ triển khai. |
| `docs/PMP/` | Tài liệu quản lý dự án. |
| `docs/SRS/` | Tài liệu đặc tả yêu cầu phần mềm. |
| `docs/SWD/` | Tài liệu thiết kế phần mềm. |
| `docs/meetings/` | Tài liệu liên quan đến các buổi họp. |
| `docs/reports/` | Báo cáo tiến độ theo tuần. |
| `docs/testing/` | Tài liệu kế hoạch và kết quả kiểm thử. |
| `docs/individual/` | Báo cáo nghiên cứu và thực hành của từng thành viên. |

Đây là cấu trúc repository đề xuất cho các Sprint tiếp theo, không phải toàn bộ cấu trúc đã được triển khai và kiểm thử thực tế.



## 7. Phân tích Custom Addon

### 7.1. Khái niệm và vai trò

Addon là module chức năng trong Odoo, cho phép bổ sung nghiệp vụ mới hoặc mở rộng các chức năng hiện có.

Lợi ích của việc phát triển Custom Addon:

- Hạn chế chỉnh sửa trực tiếp mã nguồn lõi Odoo.
- Tách biệt chức năng do nhóm phát triển.
- Thuận tiện quản lý phiên bản bằng Git.
- Hỗ trợ bảo trì, kiểm thử và nâng cấp.
- Cho phép khai báo sự phụ thuộc giữa các module.

### 7.2. Cấu trúc Addon

| Thành phần | Vai trò |
|---|---|
| `__manifest__.py` | Khai báo tên, phiên bản, phụ thuộc và các file dữ liệu cần nạp. |
| `__init__.py` | Khởi tạo và import các thành phần Python. |
| `models/` | Khai báo model, trường dữ liệu và logic nghiệp vụ. |
| `views/` | Định nghĩa giao diện, biểu mẫu, danh sách và menu bằng XML. |
| `security/` | Khai báo ACL, nhóm người dùng và Record Rules. |
| `data/` | Chứa dữ liệu khởi tạo cần thiết cho module. |
| `demo/` | Chứa dữ liệu minh họa. |
| `tests/` | Chứa mã kiểm thử module. |
| `static/` | Chứa tài nguyên JavaScript, CSS và hình ảnh. |
| `report/` | Chứa các định nghĩa báo cáo của module. |
| `controllers/` | Xử lý các HTTP route khi module có nhu cầu. |


## 8. Phân tích ORM trong Odoo

### 8.1. Khái niệm ORM

ORM (Object Relational Mapping) là cơ chế ánh xạ giữa đối tượng trong chương trình và dữ liệu trong cơ sở dữ liệu quan hệ.

Odoo ORM cho phép lập trình viên thao tác với dữ liệu thông qua các model Python thay vì phải viết trực tiếp câu lệnh SQL cho mọi thao tác.

### 8.2. Model và Fields

| Thành phần | Ý nghĩa |
|---|---|
| `models.Model` | Lớp cơ sở để xây dựng model nghiệp vụ thông thường. |
| `_name` | Khai báo tên kỹ thuật của model. |
| `_description` | Mô tả model. |
| `_inherit` | Hỗ trợ kế thừa hoặc mở rộng model. |
| `fields.Char` | Dữ liệu chuỗi ký tự. |
| `fields.Text` | Dữ liệu văn bản dài. |
| `fields.Integer` | Dữ liệu số nguyên. |
| `fields.Float` | Dữ liệu số thực. |
| `fields.Boolean` | Dữ liệu đúng hoặc sai. |
| `fields.Date` | Dữ liệu ngày tháng. |
| `fields.Selection` | Dữ liệu lựa chọn từ danh sách giá trị. |
| `fields.Many2one` | Quan hệ nhiều - một. |
| `fields.One2many` | Quan hệ một - nhiều. |
| `fields.Many2many` | Quan hệ nhiều - nhiều. |

### 8.3. Các thao tác CRUD

CRUD là nhóm thao tác cơ bản gồm Create, Read, Update và Delete.

| Phương thức ORM | Chức năng |
|---|---|
| `create()` | Tạo bản ghi mới. |
| `search()` | Tìm kiếm bản ghi theo điều kiện. |
| `browse()` | Lấy recordset theo ID. |
| `read()` | Đọc dữ liệu của bản ghi. |
| `write()` | Cập nhật dữ liệu. |
| `unlink()` | Xóa bản ghi. |

### 8.4. Ví dụ minh họa ORM

```python
partners = self.env['res.partner'].search([
    ('name', '=', 'Test PMP-13')
])
```

Đoạn mã minh họa cách tìm kiếm liên hệ có tên Test PMP-13 thông qua model res.partner.

Đây là ví dụ nghiên cứu ORM, chưa phải đoạn mã đã được thực thi và kiểm thử trong PMP-15.



## 9. Phân quyền và kiểm thử

### 9.1. ACL và Record Rules

ACL (Access Control List) là cơ chế kiểm soát quyền truy cập của người dùng đối với các model trong Odoo.

| Quyền | Chức năng |
|---|---|
| Read | Cho phép đọc dữ liệu. |
| Write | Cho phép chỉnh sửa dữ liệu. |
| Create | Cho phép tạo bản ghi mới. |
| Unlink | Cho phép xóa bản ghi. |

ACL thường được khai báo trong file `security/ir.model.access.csv`.

Record Rules là cơ chế kiểm soát quyền truy cập trên từng bản ghi dựa trên các điều kiện nghiệp vụ và nhóm người dùng.

| Tiêu chí | ACL | Record Rules |
|---|---|---|
| Phạm vi | Model | Bản ghi |
| Mục đích | Kiểm soát thao tác được phép | Giới hạn bản ghi được phép truy cập |
| Định dạng thường sử dụng | CSV | XML |

Ví dụ: Nhân viên bán hàng có thể được cấp quyền đọc và chỉnh sửa đơn bán hàng thông qua ACL. Record Rules có thể được sử dụng để giới hạn nhân viên chỉ truy cập những đơn hàng được phân công.

### 9.2. Kiểm thử phần mềm

| Loại kiểm thử | Mục đích | Ví dụ đề xuất |
|---|---|---|
| Unit Test | Kiểm tra từng đơn vị xử lý. | Kiểm tra giá trị mặc định của một model. |
| Integration Test | Kiểm tra sự phối hợp giữa các thành phần. | Kiểm tra sự liên kết giữa Sales và Inventory. |
| Functional Test | Kiểm tra chức năng nghiệp vụ. | Tạo và xác nhận đơn bán hàng. |
| Access Control Test | Kiểm tra quyền truy cập. | Kiểm tra người dùng không có quyền xóa dữ liệu. |
| Regression Test | Kiểm tra chức năng cũ sau khi thay đổi. | Kiểm tra Sales sau khi cài đặt addon mở rộng. |
| UAT | Đánh giá khả năng đáp ứng yêu cầu người dùng. | Thực hiện quy trình nghiệp vụ theo kịch bản thực tế. |

Mã kiểm thử cần được quản lý trong thư mục `tests/` của addon để theo dõi thay đổi và hỗ trợ kiểm thử tự động.

### 9.3. CI/CD

CI (Continuous Integration) hỗ trợ tích hợp thường xuyên các thay đổi mã nguồn và thực hiện kiểm tra tự động.

CD (Continuous Delivery hoặc Continuous Deployment) hỗ trợ chuẩn bị hoặc tự động triển khai các phiên bản phần mềm.

Các bước CI/CD đề xuất:

1. Kiểm tra cú pháp Python.
2. Kiểm tra cú pháp XML.
3. Kiểm tra cấu hình Docker Compose.
4. Khởi tạo cơ sở dữ liệu thử nghiệm.
5. Cài đặt Custom Addon.
6. Chạy các bài kiểm thử tự động.
7. Kiểm tra kết quả trước khi tích hợp vào main.

Công cụ đề xuất sử dụng là GitHub Actions, với các workflow được quản lý trong thư mục `.github/workflows/`.

Các nội dung kiểm thử và CI/CD trên thuộc phạm vi nghiên cứu và đề xuất, chưa phải kết quả triển khai thực tế trong PMP-15.



## 10. Minh chứng thực hành

### 10.1. Kiểm tra môi trường Docker

![Docker Images](images/11-docker-images-check.png)

*Hình 1. Kiểm tra hai Docker Image odoo:19.0 và postgres:15 trong PMP-12.*

### 10.2. Cấu trúc thư mục triển khai

![Cấu trúc thư mục](images/pmp-13/02-project-structure.jpg)

*Hình 2. Cấu trúc thư mục thực hành tại C:\Projects\odoo-lab.*

### 10.3. Cấu hình Gitignore

![Gitignore](images/pmp-13/04-gitignore.jpg)

*Hình 3. Khai báo các file và thư mục cần loại trừ khỏi Git.*

### 10.4. File biến môi trường mẫu

![Env example](images/pmp-13/05-env-example.jpg)

*Hình 4. File .env.example cung cấp mẫu cấu hình biến môi trường.*

### 10.5. Cấu hình Docker Compose

![Docker Compose](images/pmp-13/06-compose-yaml.jpg)

*Hình 5. Cấu hình triển khai Odoo 19 và PostgreSQL 15 bằng Docker Compose.*

### 10.6. File cấu hình Odoo mẫu

![Odoo config example](images/pmp-13/08-odoo-conf-example.jpg)

*Hình 6. File odoo.conf.example phục vụ chia sẻ cấu hình mẫu.*

### 10.7. Kiểm tra tính hợp lệ của cấu hình

![Kiểm tra cấu hình](images/pmp-13/09-compose-config-check.jpg)

*Hình 7. Kiểm tra cấu hình Docker Compose với kết quả Exit code 0.*

### 10.8. Kết quả cài đặt ứng dụng Odoo

![Ứng dụng đã cài đặt](images/pmp-13/18-installed-apps.jpg)

*Hình 8. Các ứng dụng Contacts, Sales và Inventory trên môi trường thực hành.*

### 10.9. Kiểm tra dữ liệu trước khi dừng hệ thống

![Dữ liệu trước khi dừng](images/pmp-13/20-contact-before-stop.jpg)

*Hình 9. Dữ liệu liên hệ Test PMP-13 với ID 6 trước khi dừng container.*

### 10.10. Kiểm tra dữ liệu sau khi khởi động lại

![Dữ liệu sau khi khởi động lại](images/pmp-13/23-contact-after-start.jpg)

*Hình 10. Dữ liệu liên hệ Test PMP-13 vẫn tồn tại sau khi thực hiện stop/start.*



## 11. Lỗi phát sinh và cách xử lý

| Nhiệm vụ | Lỗi | Nguyên nhân | Cách xử lý | Kết quả |
|---|---|---|---|---|
| PMP-12 | Docker Engine chưa kết nối | Docker Engine chưa sẵn sàng trong lần kiểm tra bổ sung. | Khởi động Docker Desktop và kiểm tra lại bằng docker version. | Docker Engine hoạt động, hai lệnh Docker Pull được thực hiện thành công. |
| PMP-13 | Database odoo_lab already exists | Nhấn nút Create database hai lần, dẫn đến yêu cầu tạo database trùng tên. | Sử dụng cơ sở dữ liệu odoo_lab đã tồn tại. | Đăng nhập Odoo và tiếp tục thực hành thành công. |

Các lỗi trên được tổng hợp từ quá trình thực hành PMP-12 và PMP-13.



## 12. Những nội dung chưa thực hiện

| STT | Nội dung | Trạng thái |
|---|---|---|
| 1 | Xây dựng Custom Addon riêng | Chưa thực hiện |
| 2 | Cài đặt và kiểm thử Custom Addon | Chưa thực hiện |
| 3 | Lập trình Python Model | Chưa có minh chứng thực hành |
| 4 | Thực thi trực tiếp các phương thức ORM | Chưa kiểm chứng |
| 5 | Xây dựng XML View cho addon | Chưa thực hiện |
| 6 | Kiểm thử ACL và Record Rules | Chưa thực hiện |
| 7 | Unit Test và Integration Test cho addon | Chưa thực hiện |
| 8 | Triển khai CI/CD | Chưa thực hiện |
| 9 | Kiểm tra riêng log hoạt động của Odoo | Chưa thực hiện |
| 10 | Backup và Restore cơ sở dữ liệu | Chưa có minh chứng thực hành |
| 11 | Kiểm thử hiệu năng và bảo mật chuyên sâu | Chưa thực hiện |

Các ví dụ về Addon, ORM, ACL và kiểm thử trong báo cáo được sử dụng để minh họa kiến thức nghiên cứu, không được xem là kết quả thực hành đã hoàn thành.



## 13. Hướng phát triển tiếp theo

| STT | Nội dung đề xuất | Mục đích |
|---|---|---|
| 1 | Thống nhất cấu trúc repository | Tổ chức mã nguồn, cấu hình và tài liệu của nhóm. |
| 2 | Chuẩn hóa compose.yaml | Thống nhất môi trường triển khai Odoo và PostgreSQL. |
| 3 | Chuẩn hóa các file cấu hình mẫu | Hỗ trợ thành viên thiết lập môi trường riêng mà không chia sẻ mật khẩu. |
| 4 | Phát triển Custom Addon | Mở rộng chức năng Odoo theo yêu cầu nghiệp vụ. |
| 5 | Xây dựng Python Model và XML View | Triển khai logic nghiệp vụ và giao diện. |
| 6 | Thiết lập ACL và Record Rules | Kiểm soát quyền truy cập dữ liệu. |
| 7 | Xây dựng Test Case và Automated Test | Kiểm tra chất lượng phần mềm. |
| 8 | Nghiên cứu GitHub Actions | Tự động hóa quá trình kiểm tra và tích hợp mã nguồn. |
| 9 | Thực hành Backup và Restore | Kiểm tra khả năng sao lưu và phục hồi dữ liệu. |
| 10 | Chuẩn bị môi trường Demo | Phục vụ trình bày và nghiệm thu sản phẩm. |

Các nội dung trên sẽ được thảo luận trong buổi họp nhóm để xác định phạm vi, mức độ ưu tiên và phân công nhiệm vụ phù hợp cho các Sprint tiếp theo.



## 14. Kết luận

Kết quả thực hành PMP-12 và PMP-13 cho thấy môi trường Odoo 19 Community và PostgreSQL 15 đã được triển khai bằng Docker Compose. Các ứng dụng Contacts, Sales và Inventory đã được cài đặt, dữ liệu thử nghiệm vẫn được duy trì sau khi dừng và khởi động lại container.

Việc phân tích tài sản Git giúp xác định những thành phần cần quản lý phiên bản, những file cần loại trừ và cấu trúc repository phù hợp với dự án CNPM 2026 – Odoo ERP.

Các kiến thức về Custom Addon, ORM, Python Model, XML View, ACL và kiểm thử là nền tảng để phát triển các chức năng mở rộng của Odoo trong những Sprint tiếp theo.

Trong phạm vi PMP-15, các nội dung lập trình Custom Addon, kiểm thử tự động và CI/CD mới được nghiên cứu, chưa có kết quả triển khai thực tế được xác minh.


## 15. Công cụ hỗ trợ và tài liệu tham khảo


### 15.1. Công cụ hỗ trợ

| Công cụ | Mục đích sử dụng |
|---|---|
| Docker Desktop | Quản lý môi trường Docker trên Windows. |
| Docker Compose | Triển khai và quản lý các container. |
| Odoo 19 Community | Hệ thống ERP phục vụ nghiên cứu và thực hành. |
| PostgreSQL 15 | Hệ quản trị cơ sở dữ liệu. |
| PowerShell | Thực hiện các lệnh kiểm tra và triển khai. |
| Visual Studio Code | Soạn thảo các file cấu hình và tài liệu. |
| Git | Quản lý phiên bản. |
| GitHub | Lưu trữ repository, branch, Pull Request và review. |
| Jira | Quản lý nhiệm vụ và tiến độ dự án. |
| ChatGPT | Hỗ trợ giải thích kiến thức, phân tích tài sản Git, xây dựng cấu trúc Markdown, diễn đạt nội dung kỹ thuật và rà soát báo cáo. |

### 15.2. Tài liệu tham khảo

1. Odoo_19_ERP_Docker_Custom_Module_Guide_Illustrated.pdf – Tài liệu giảng viên cung cấp, đặc biệt trang 7–9, 19–20 và 37–39.

2. [PMP-12 – Nghiên cứu Odoo 19 và thiết lập môi trường Docker](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/8).

3. [PMP-13 – Triển khai Odoo 19 bằng Docker Compose](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/9).

4. [PMP-10 – Báo cáo cá nhân của Nguyễn Quốc Tuấn](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/main/docs/individual/tuan/report.md) – Tham khảo phương pháp tổ chức nội dung và phân tích tài sản Git.

5. [README.md – Repository dự án CNPM 2026](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/main/README.md).

6. [PMP-15 – Yêu cầu nhiệm vụ](https://dinhthanh413.atlassian.net/browse/PMP-15).

