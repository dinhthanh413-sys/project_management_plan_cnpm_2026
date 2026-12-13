# BÁO CÁO CÁ NHÂN PMP-10
## PHÂN TÍCH QUẢN LÝ MÃ NGUỒN VÀ PHÁT TRIỂN ODOO 19

**Task ID:** PMP-10  
**Người thực hiện:** Nguyễn Quốc Tuấn  
**Dự án:** Odoo 19 ERP – Software Engineering Project  
**Repository:** `project_management_plan_cnpm_2026`  
**Branch:** `PMP-10-git-report-clean`  
**File báo cáo:** `docs/individual/tuan/report.md`  
**Thời gian thực hiện:** 13–14/12/2026  

---

## 1. Tổng quan ERP và kiến trúc Odoo 19

### 1.1. Khái niệm ERP

ERP (Enterprise Resource Planning) là hệ thống hoạch định nguồn lực doanh nghiệp, được sử dụng để quản lý và kết nối các hoạt động nghiệp vụ trên cùng một nền tảng.

Thay vì mỗi phòng ban sử dụng một phần mềm riêng biệt, ERP cho phép các bộ phận cùng làm việc trên một hệ thống dữ liệu thống nhất. Các thông tin được cập nhật và chia sẻ giữa những bộ phận có liên quan, giúp hạn chế trùng lặp dữ liệu và hỗ trợ nhà quản lý theo dõi hoạt động doanh nghiệp.

Một số nghiệp vụ phổ biến trong ERP:

- **Quản lý bán hàng:** Theo dõi khách hàng, báo giá, đơn bán hàng và doanh thu.
- **Quản lý kho:** Theo dõi sản phẩm, số lượng tồn kho, nhập kho và xuất kho.
- **Quản lý kế toán:** Quản lý hóa đơn, thanh toán và các giao dịch tài chính.
- **Quản lý nhân sự:** Theo dõi nhân viên, thông tin cá nhân và các hoạt động nhân sự.
- **Quản lý quan hệ khách hàng:** Lưu trữ thông tin khách hàng và lịch sử tương tác.

Ví dụ: Khi nhân viên bán hàng xác nhận một đơn hàng, thông tin đơn hàng có thể liên quan đến bộ phận kho để kiểm tra hàng tồn. Các bộ phận sử dụng dữ liệu chung nên giảm được việc nhập lại thông tin nhiều lần.

### 1.2. Giới thiệu Odoo 19

Odoo là một nền tảng ERP mã nguồn mở, cung cấp nhiều ứng dụng phục vụ hoạt động quản lý doanh nghiệp. Odoo có kiến trúc dạng module, cho phép người dùng cài đặt những ứng dụng phù hợp với nhu cầu sử dụng.

Trong phạm vi dự án, nhóm sử dụng Odoo 19 Community kết hợp với PostgreSQL 15 và Docker Compose.

Một số ứng dụng được sử dụng trong quá trình thực hành:

- Contacts: Quản lý thông tin liên hệ và khách hàng.
- Sales: Quản lý hoạt động bán hàng.
- Inventory: Quản lý kho và sản phẩm.

Ưu điểm của Odoo:

- Có nhiều module nghiệp vụ được tích hợp.
- Có thể mở rộng bằng cách phát triển Custom Addon.
- Sử dụng PostgreSQL để lưu trữ dữ liệu.
- Có thể triển khai bằng Docker để thuận tiện cho việc cài đặt và quản lý môi trường.
- Hỗ trợ quản lý người dùng và phân quyền truy cập.

### 1.3. Kiến trúc ba tầng của Odoo

Odoo có thể được mô tả theo mô hình kiến trúc ba tầng gồm Presentation Layer, Business Logic Layer và Data Layer.

**Tầng 1 – Presentation Layer (Tầng giao diện)**

Đây là tầng người dùng trực tiếp tương tác với hệ thống thông qua trình duyệt web.

Chức năng:
- Hiển thị giao diện quản lý và các biểu mẫu.
- Nhận dữ liệu do người dùng nhập.
- Gửi yêu cầu đến tầng xử lý nghiệp vụ.
- Hiển thị kết quả xử lý.

Trong Odoo, người dùng có thể truy cập các chức năng như Contacts, Sales và Inventory thông qua giao diện web.

**Tầng 2 – Business Logic Layer (Tầng xử lý nghiệp vụ)**

Đây là tầng xử lý các quy tắc nghiệp vụ và logic của hệ thống.

Chức năng:
- Xử lý yêu cầu từ giao diện.
- Kiểm tra và xác thực dữ liệu.
- Thực hiện các quy tắc nghiệp vụ.
- Quản lý quyền truy cập.
- Kết nối và thao tác dữ liệu thông qua ORM.

Trong Odoo, tầng này chủ yếu được triển khai bằng Python. Các model, method và module nghiệp vụ thực hiện việc xử lý dữ liệu.

**Tầng 3 – Data Layer (Tầng dữ liệu)**

Đây là tầng chịu trách nhiệm lưu trữ và truy xuất dữ liệu.

Trong dự án:
- PostgreSQL 15 lưu trữ dữ liệu nghiệp vụ như người dùng, khách hàng, sản phẩm và đơn hàng.
- Filestore lưu trữ các tệp đính kèm và dữ liệu dạng tệp do Odoo quản lý.
- Docker volumes hỗ trợ duy trì dữ liệu khi container được dừng hoặc khởi động lại.

**Mối quan hệ giữa ba tầng**

Khi người dùng tạo một khách hàng mới trên giao diện Odoo:

1. Presentation Layer nhận thông tin do người dùng nhập.
2. Business Logic Layer kiểm tra dữ liệu, quyền truy cập và xử lý yêu cầu.
3. ORM thực hiện thao tác với PostgreSQL.
4. Data Layer lưu thông tin khách hàng.
5. Kết quả được trả về giao diện để người dùng kiểm tra.

Việc phân chia ba tầng giúp hệ thống dễ bảo trì, dễ mở rộng và tách biệt giao diện, nghiệp vụ với dữ liệu.

---

## 2. Các bước thực hành và kết quả thật

### 2.1. Môi trường thực hành

Môi trường được sử dụng trong quá trình thực hành PMP-9 và làm cơ sở đối chiếu cho PMP-10:

| Thành phần | Phiên bản / Thông tin |
|---|---|
| Hệ điều hành | Windows 11 |
| Docker Desktop | 4.102.0 |
| Docker Engine | 29.10.1 |
| Docker Compose | v5.8.1 |
| Odoo Image | odoo:19.0 |
| PostgreSQL Image | postgres:15 |
| Odoo Server | 19.0-20261203 |
| Database thực hành | odoo_lab |

### 2.2. Kết quả triển khai Odoo đã thực hiện trong PMP-9

Trong PMP-9, mình đã thực hiện triển khai môi trường Odoo 19 bằng Docker Compose trên máy cá nhân.

Các bước thực hiện và kết quả:

**Bước 1: Chuẩn bị môi trường**

- Cài đặt và khởi động Docker Desktop.
- Kiểm tra Docker Engine và Docker Compose.
- Tải image `odoo:19.0`.
- Tải image `postgres:15`.
- Kiểm tra danh sách image đã tải.

**Bước 2: Cấu hình Docker Compose**

Tạo thư mục thực hành `odoo-lab`, bao gồm:

- `compose.yaml`: Khai báo các service Odoo và PostgreSQL.
- `.env`: Chứa các biến môi trường và thông tin kết nối.
- `config/odoo.conf`: Cấu hình Odoo.
- `addons/`: Thư mục dự kiến dùng để chứa các module mở rộng.

Sử dụng Docker Compose để kiểm tra cấu hình trước khi khởi chạy.

Kết quả kiểm tra `docker compose config --quiet` thành công.

**Bước 3: Khởi chạy hệ thống**

Sử dụng các lệnh:

```bash
docker compose up -d
docker compose ps
docker compose logs --tail=100 web
```

Kết quả: Các container Odoo và PostgreSQL đã được khởi chạy. PostgreSQL đạt trạng thái Healthy và container Odoo hoạt động.

**Bước 4: Tạo database và cài đặt ứng dụng**

- Truy cập Odoo tại `http://127.0.0.1:8069`.
- Tạo database `odoo_lab`.
- Đăng nhập bằng tài khoản quản trị.
- Cài đặt các ứng dụng Contacts, Sales và Inventory.
- Tạo một contact thử nghiệm có tên `Test PMP9`.

**Bước 5: Kiểm tra khả năng duy trì dữ liệu**

Thực hiện dừng và khởi động lại các container:

```bash
docker compose stop
docker compose start
docker compose ps
```

Sau khi khởi động lại, kiểm tra lại giao diện Odoo và tìm contact `Test PMP9`.

Kết quả: Contact thử nghiệm vẫn tồn tại sau khi container được dừng và khởi động lại. Điều này xác nhận dữ liệu thực hành được duy trì trong môi trường đã cấu hình.

### 2.3. Ý nghĩa của kết quả thực hành đối với PMP-10

Kết quả PMP-9 giúp mình hiểu rõ hơn vai trò của Git trong dự án phát triển phần mềm.

Một dự án Odoo không chỉ có mã nguồn mà còn có cấu hình, dữ liệu, tài liệu và các thành phần phục vụ triển khai.

Không phải tất cả các thành phần đều nên đưa lên GitHub. Cần phân biệt:

- File cấu hình mẫu cần được quản lý để thành viên khác có thể tái lập môi trường.
- File chứa mật khẩu phải được bảo vệ.
- Mã nguồn addon cần được quản lý phiên bản.
- Database và dữ liệu vận hành không nên đưa trực tiếp lên repository.

Kết quả PMP-9 được sử dụng làm cơ sở thực hành liên quan. Các nội dung lập trình Custom Addon, kiểm thử module và kiểm thử hiệu năng chưa được xác nhận là đã thực hiện trong phạm vi PMP-10.

Báo cáo triển khai liên quan: `docs/individual/tuan/deployment.md`.

---

## 3. Các file cần quản lý bằng Git và lý do

### 3.1. Vai trò của Git trong dự án

Git là hệ thống quản lý phiên bản phân tán, cho phép theo dõi lịch sử thay đổi của mã nguồn và tài liệu trong dự án.

Git hỗ trợ:

- Theo dõi ai đã thay đổi nội dung.
- Xem lại lịch sử commit.
- Khôi phục phiên bản trước khi cần thiết.
- Phối hợp nhiều thành viên phát triển trên các branch riêng.
- Kiểm tra và đánh giá thay đổi thông qua Pull Request.

Trong dự án Odoo 19, Git giúp nhóm quản lý mã nguồn, addon, cấu hình mẫu và tài liệu kỹ thuật một cách thống nhất.

### 3.2. Phân loại file nên commit và không nên commit

| Nhóm file | Ví dụ | Có commit? | Lý do |
|---|---|---|---|
| Docker Compose | `compose.yaml` | Có | Giúp tái lập môi trường triển khai |
| Cấu hình môi trường mẫu | `.env.example` | Có | Hướng dẫn các biến cần thiết mà không chứa mật khẩu thật |
| File loại trừ | `.gitignore` | Có | Ngăn file không phù hợp bị đưa lên Git |
| Cấu hình Odoo mẫu | `odoo.conf.example` | Có | Chia sẻ cấu hình tham khảo an toàn |
| Mã nguồn addon | File `.py` | Có | Là mã nguồn cần quản lý phiên bản |
| Giao diện addon | File `.xml` | Có | Lưu cấu trúc view và menu |
| Phân quyền addon | `ir.model.access.csv` | Có | Quản lý quyền truy cập của module |
| Dữ liệu mẫu | XML/CSV mẫu | Có | Phục vụ cài đặt và kiểm thử |
| Kiểm thử | Thư mục `tests/` | Có | Theo dõi mã kiểm thử |
| Tài liệu | Markdown, SRS, PMP, hướng dẫn | Có | Phục vụ review và theo dõi dự án |
| Mật khẩu môi trường | `.env` | Không | Chứa thông tin nhạy cảm |
| Cấu hình thật | `config/odoo.conf` có mật khẩu | Không | Có thể chứa master password |
| Database dump | `.sql`, `.dump` | Không | Có thể chứa dữ liệu thật và dung lượng lớn |
| Filestore | `filestore/` | Không | Chứa dữ liệu tệp vận hành |
| Bản sao lưu | `backups/` | Không | Không phải thành phần mã nguồn cần review thông thường |
| Token và khóa bí mật | API token, secret key | Không | Tránh lộ thông tin truy cập |
| Dữ liệu cá nhân thật | Email, số điện thoại khách hàng | Không | Bảo vệ quyền riêng tư |

### 3.3. Giải thích nguyên tắc phân loại

**Đối với file nên commit**

Các file cần thiết để xây dựng, cấu hình và phát triển hệ thống cần được lưu trên GitHub.

Ví dụ, `compose.yaml` giúp thành viên biết hệ thống có những service nào, sử dụng image gì và kết nối với nhau ra sao.

Thư mục `addons/` cần được commit vì chứa mã nguồn mở rộng do nhóm phát triển. Khi có thay đổi, thành viên có thể xem diff và review trước khi tích hợp vào nhánh chính.

Các file tài liệu Markdown cũng cần được quản lý phiên bản để theo dõi nội dung và lịch sử chỉnh sửa.

**Đối với file không nên commit**

Các file chứa mật khẩu, token hoặc dữ liệu thật không được đưa lên repository công khai.

Ví dụ, `.env` có thể chứa mật khẩu PostgreSQL. Nếu đưa file này lên GitHub, người khác có thể truy cập thông tin kết nối cơ sở dữ liệu.

Database dump và filestore cũng không phù hợp để commit thường xuyên vì có thể chứa dữ liệu vận hành, dung lượng lớn và thông tin nhạy cảm.

### 3.4. Cấu trúc repository đề xuất

Cấu trúc repository phù hợp với dự án Odoo 19:

```text
project_management_plan_cnpm_2026/
│
├── addons/
│   └── custom_addon/
│       ├── __init__.py
│       ├── __manifest__.py
│       ├── models/
│       │   ├── __init__.py
│       │   └── example_model.py
│       ├── views/
│       │   └── example_views.xml
│       ├── security/
│       │   └── ir.model.access.csv
│       ├── data/
│       ├── demo/
│       └── tests/
│
├── docs/
│   ├── PMP/
│   ├── SRS/
│   └── individual/
│       ├── phuc/
│       └── tuan/
│           ├── docker.md
│           ├── deployment.md
│           ├── report.md
│           └── evidence/
│
├── config/
│   └── odoo.conf.example
│
├── .env.example
├── .gitignore
├── compose.yaml
└── README.md
```

**Giải thích các thư mục chính:**

- `addons/`: Chứa các module mở rộng do nhóm tự phát triển.
- `models/`: Chứa các model và logic xử lý dữ liệu bằng Python.
- `views/`: Chứa các file XML định nghĩa giao diện.
- `security/`: Chứa các quy định phân quyền truy cập.
- `data/`: Chứa dữ liệu cần nạp khi cài đặt module.
- `demo/`: Chứa dữ liệu minh họa nếu module sử dụng.
- `tests/`: Chứa các trường hợp kiểm thử.
- `docs/`: Chứa tài liệu dự án và báo cáo cá nhân.
- `config/`: Chứa cấu hình mẫu an toàn.
- `.env.example`: Mẫu các biến môi trường cần thiết.
- `.gitignore`: Quy định những file không được Git theo dõi.
- `compose.yaml`: Khai báo môi trường Docker Compose.

Đây là cấu trúc đề xuất để tổ chức dự án. Không có nghĩa tất cả thư mục hoặc module ví dụ đã được triển khai trong repository hiện tại.

### 3.5. Nguyên tắc bảo vệ thông tin

Trong quá trình làm việc với GitHub, cần tuân thủ:

1. Không commit mật khẩu, token hoặc khóa bí mật.
2. Không đưa file `.env` thật lên repository.
3. Không commit database dump hoặc dữ liệu cá nhân thật.
4. Sử dụng `.gitignore` để loại trừ các file không phù hợp.
5. Nếu cần chia sẻ cấu hình, sử dụng file mẫu đã loại bỏ thông tin nhạy cảm.
6. Ảnh minh chứng phải che email, số điện thoại và thông tin riêng tư trước khi tải lên.

---

## 4. Custom Addon, ORM, ACL và kiểm thử

### 4.1. Khái niệm Addon trong Odoo

Addon là module chức năng trong Odoo. Mỗi addon có thể bổ sung một nghiệp vụ mới hoặc mở rộng chức năng có sẵn.

Odoo được thiết kế theo hướng module hóa, do đó việc phát triển thêm chức năng nên được thực hiện bằng addon riêng thay vì sửa trực tiếp mã nguồn lõi của Odoo.

Lợi ích:

- Dễ mở rộng chức năng.
- Dễ bảo trì và nâng cấp.
- Hạn chế ảnh hưởng đến các module gốc.
- Dễ quản lý mã nguồn bằng Git.
- Có thể cài đặt hoặc gỡ bỏ module theo nhu cầu.

Ví dụ: Nếu doanh nghiệp cần quản lý yêu cầu bảo trì thiết bị, nhóm có thể phát triển một addon riêng thay vì sửa trực tiếp module lõi.

### 4.2. Cấu trúc cơ bản của một Custom Addon

Ví dụ cấu trúc module `custom_addon`:

```text
custom_addon/
│
├── __init__.py
├── __manifest__.py
│
├── models/
│   ├── __init__.py
│   └── maintenance_request.py
│
├── views/
│   └── maintenance_views.xml
│
├── security/
│   └── ir.model.access.csv
│
├── data/
└── tests/
```

**Vai trò của từng thành phần:**

- `__manifest__.py`: Khai báo tên module, phiên bản, phụ thuộc và các file cần nạp.
- `__init__.py`: Khởi tạo và import các thành phần Python.
- `models/`: Chứa các model và logic nghiệp vụ.
- `views/`: Định nghĩa giao diện người dùng bằng XML.
- `security/`: Khai báo quyền truy cập.
- `data/`: Chứa dữ liệu được nạp khi cài đặt module.
- `tests/`: Chứa các bài kiểm thử module.

### 4.3. ORM trong Odoo

ORM (Object Relational Mapping) là cơ chế ánh xạ giữa đối tượng trong chương trình và bảng dữ liệu trong cơ sở dữ liệu.

Odoo sử dụng ORM để giúp lập trình viên thao tác dữ liệu thông qua các model Python thay vì phải viết trực tiếp câu lệnh SQL cho mọi thao tác.

Một số thao tác ORM phổ biến:

| Phương thức | Chức năng |
|---|---|
| `create()` | Tạo bản ghi mới |
| `search()` | Tìm kiếm bản ghi |
| `browse()` | Truy cập bản ghi theo ID |
| `write()` | Cập nhật bản ghi |
| `unlink()` | Xóa bản ghi |

Ví dụ minh họa:

```python
# Tạo một bản ghi
record = self.env['res.partner'].create({
    'name': 'Khach hang thu nghiem'
})

# Tìm kiếm bản ghi
partners = self.env['res.partner'].search([
    ('name', '=', 'Khach hang thu nghiem')
])

# Cập nhật bản ghi
record.write({
    'email': 'customer@example.test'
})

# Xóa bản ghi
record.unlink()
```

Đây là ví dụ minh họa cách sử dụng ORM của Odoo, không phải đoạn mã đã được triển khai trong module của PMP-10.

Ưu điểm của ORM:

- Giảm việc phải viết SQL thủ công.
- Giúp thao tác dữ liệu theo cấu trúc đối tượng.
- Hỗ trợ kiểm tra quyền truy cập theo cơ chế của Odoo.
- Giúp mã nguồn dễ đọc và dễ bảo trì.
- Tạo sự thống nhất khi thao tác với dữ liệu trong hệ thống.

### 4.4. Model trong Odoo

Model đại diện cho một đối tượng nghiệp vụ và thường được ánh xạ với một bảng dữ liệu trong PostgreSQL.

Model được khai báo bằng Python và kế thừa từ các lớp cơ sở của Odoo.

Ví dụ minh họa:

```python
from odoo import models, fields

class MaintenanceRequest(models.Model):
    _name = 'maintenance.request'
    _description = 'Maintenance Request'

    name = fields.Char(string='Request Name', required=True)
    description = fields.Text(string='Description')
    request_date = fields.Date(string='Request Date')
    state = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('done', 'Done')
    ], default='new')
```

Giải thích:

- `_name`: Tên kỹ thuật của model.
- `_description`: Mô tả model.
- `fields.Char`: Trường dữ liệu dạng chuỗi.
- `fields.Text`: Trường dữ liệu dạng văn bản dài.
- `fields.Date`: Trường ngày tháng.
- `fields.Selection`: Trường lựa chọn nhiều trạng thái.

Ví dụ trên mô tả một model quản lý yêu cầu bảo trì. Đây là ví dụ nghiên cứu, chưa phải module đã cài đặt và kiểm thử trong dự án.

### 4.5. ACL – Access Control List

ACL là cơ chế kiểm soát quyền truy cập của người dùng đối với model trong Odoo.

ACL xác định nhóm người dùng có được phép thực hiện các thao tác sau hay không:

- Read: Đọc dữ liệu.
- Write: Chỉnh sửa dữ liệu.
- Create: Tạo dữ liệu.
- Unlink: Xóa dữ liệu.

Ví dụ file `ir.model.access.csv`:

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_maintenance_user,maintenance user,model_maintenance_request,base.group_user,1,1,1,0
```

Ý nghĩa:

- `model_id:id`: Model được áp dụng quyền.
- `group_id:id`: Nhóm người dùng được cấp quyền.
- `perm_read = 1`: Cho phép đọc.
- `perm_write = 1`: Cho phép chỉnh sửa.
- `perm_create = 1`: Cho phép tạo.
- `perm_unlink = 0`: Không cho phép xóa.

ACL giúp giới hạn thao tác của người dùng theo vai trò và yêu cầu nghiệp vụ.

Cần lưu ý ACL là một phần trong cơ chế bảo mật của Odoo. Đối với những trường hợp cần giới hạn bản ghi cụ thể, hệ thống còn có cơ chế Record Rules. Vì vậy, chỉ khai báo ACL chưa đồng nghĩa đã hoàn thiện toàn bộ bảo mật dữ liệu.

### 4.6. Kiểm thử trong Odoo

Kiểm thử phần mềm giúp xác định module có hoạt động đúng yêu cầu hay không và hạn chế lỗi trước khi tích hợp vào hệ thống.

Một số loại kiểm thử cần quan tâm:

**Unit Test**

Kiểm tra từng thành phần hoặc phương thức riêng lẻ.

Ví dụ: Kiểm tra việc tạo yêu cầu bảo trì có lưu đúng tên và trạng thái mặc định hay không.

**Integration Test**

Kiểm tra khả năng phối hợp giữa nhiều thành phần.

Ví dụ: Kiểm tra model có hoạt động đúng với view và quyền truy cập hay không.

**Access Control Test**

Kiểm tra quyền của các nhóm người dùng.

Ví dụ:
- Người dùng thông thường có thể đọc dữ liệu được cấp quyền.
- Người dùng không có quyền không thể thực hiện thao tác xóa.
- Quản trị viên có thể thực hiện các thao tác theo quyền được cấp.

**Functional Test**

Kiểm tra chức năng theo quy trình nghiệp vụ thực tế.

Ví dụ: Tạo một yêu cầu, cập nhật trạng thái và kiểm tra kết quả hiển thị trên giao diện.

### 4.7. Quy trình phát triển Custom Addon đề xuất

Quy trình phát triển một addon trong dự án:

1. Xác định yêu cầu nghiệp vụ cần bổ sung.
2. Tạo thư mục addon riêng.
3. Khai báo `__manifest__.py`.
4. Xây dựng model trong thư mục `models/`.
5. Xây dựng giao diện trong `views/`.
6. Khai báo quyền trong `security/`.
7. Bổ sung dữ liệu mẫu nếu cần.
8. Viết kiểm thử trong `tests/`.
9. Cài đặt module trên môi trường thử nghiệm.
10. Kiểm tra chức năng, phân quyền và xử lý lỗi.
11. Commit mã nguồn lên branch riêng.
12. Tạo Pull Request để review trước khi tích hợp.

**Phạm vi thực hiện PMP-10:** Nội dung trên là phần phân tích và nghiên cứu kiến thức theo yêu cầu. Trong phạm vi công việc đã xác minh, mình chưa ghi nhận việc hoàn thành một Custom Addon riêng, chạy Unit Test hoặc kiểm thử ACL cho module tự phát triển.

---

## 5. Minh chứng, lỗi gặp phải và cách xử lý

### 5.1. Minh chứng thực hành

Các minh chứng triển khai Odoo được lưu trong thư mục cá nhân:

`docs/individual/tuan/evidence/`

Những nội dung minh chứng liên quan đến PMP-9 gồm:

| Tên minh chứng | Nội dung |
|---|---|
| `01-folder-structure.png` | Cấu trúc thư mục môi trường thực hành |
| `02a-compose.png` | File Docker Compose |
| `02b-env.png` | File biến môi trường đã che thông tin nhạy cảm |
| `02c-odoo-conf.png` | File cấu hình Odoo đã che mật khẩu |
| `03-compose-config-check.png` | Kết quả kiểm tra cấu hình Compose |
| `04-odoo-database.png` | Database Odoo đã tạo |
| `04a-container-status.png` | Trạng thái container |
| `04b-odoo-version.png` | Phiên bản Odoo |
| `04c-odoo-interface.png` | Giao diện Odoo |
| `04d-installed-apps.png` | Các ứng dụng đã cài đặt |
| `05-before-restart.png` | Dữ liệu trước khi khởi động lại |
| `06-container-after-restart.png` | Trạng thái container sau khi khởi động lại |
| `07-data-after-restart.png` | Dữ liệu sau khi khởi động lại |

Các ảnh trên là minh chứng cho phần triển khai PMP-9, không được xem là bằng chứng đã phát triển Custom Addon hoặc chạy kiểm thử module trong PMP-10.

### 5.2. Một số lỗi trong quá trình thực hành PMP-9

**Lỗi 1: Docker Engine chưa hoạt động**

Nguyên nhân: Docker Desktop chưa được khởi động hoặc môi trường WSL 2 chưa sẵn sàng.

Cách xử lý:
- Mở Docker Desktop.
- Kiểm tra trạng thái Docker Engine.
- Kiểm tra lại bằng lệnh `docker version`.
- Chỉ thực hiện Docker Compose sau khi Engine hoạt động.

**Lỗi 2: Không thể sử dụng lệnh Git**

Nguyên nhân: Git chưa được cài đặt hoặc chưa được thêm vào PATH.

Cách xử lý:
- Cài đặt Git for Windows.
- Mở lại PowerShell.
- Kiểm tra bằng `git --version`.

**Lỗi 3: Cấu hình Docker Compose chưa hợp lệ**

Nguyên nhân có thể do sai cú pháp YAML, thụt lề hoặc thiếu biến môi trường.

Cách xử lý:

```bash
docker compose config --quiet
```

Nếu cấu hình hợp lệ, lệnh hoàn thành mà không báo lỗi.

**Lỗi 4: Container không thể kết nối với PostgreSQL**

Cách kiểm tra:
- Kiểm tra trạng thái container bằng `docker compose ps`.
- Xem log bằng `docker compose logs`.
- Kiểm tra hostname `db`.
- Kiểm tra biến môi trường kết nối cơ sở dữ liệu.
- Kiểm tra cấu hình trong file Odoo.

### 5.3. Những nội dung chưa có minh chứng thực hành trong PMP-10

Các nội dung sau chưa được xác nhận là đã thực hiện:

- Chưa xây dựng và cài đặt Custom Addon riêng.
- Chưa xác nhận model minh họa đã được tạo trong database.
- Chưa chạy Unit Test cho addon tự phát triển.
- Chưa chạy Integration Test cho addon.
- Chưa kiểm thử ACL thực tế bằng các tài khoản có vai trò khác nhau.
- Chưa thực hiện kiểm thử hiệu năng.
- Chưa thực hiện kiểm thử bảo mật chuyên sâu.

Những nội dung này được trình bày dưới dạng kiến thức nghiên cứu và hướng phát triển tiếp theo, không ghi nhận là kết quả đã hoàn thành.

---

## 6. Phần chưa thực hiện và hạn chế

### 6.1. Phần đã hoàn thành trong PMP-10

- Nghiên cứu khái niệm ERP và vai trò của Odoo 19.
- Phân tích kiến trúc ba tầng của Odoo.
- Phân loại các file nên và không nên quản lý bằng Git.
- Đề xuất cấu trúc repository phù hợp với dự án.
- Nghiên cứu cấu trúc Custom Addon.
- Tìm hiểu ORM, Model và ACL.
- Phân tích các loại kiểm thử cần áp dụng cho module Odoo.
- Liên hệ kiến thức với kết quả triển khai PMP-9.
- Cập nhật quy trình quản lý tài liệu và phối hợp Jira – GitHub.
- Hoàn thiện báo cáo cá nhân và gửi Pull Request để review.

### 6.2. Phần chưa thực hiện

| Nội dung | Trạng thái |
|---|---|
| Tạo Custom Addon riêng | Chưa thực hiện |
| Cài đặt Custom Addon | Chưa thực hiện |
| Viết Unit Test cho addon | Chưa thực hiện |
| Chạy Integration Test | Chưa thực hiện |
| Kiểm thử ACL thực tế | Chưa thực hiện |
| Kiểm thử hiệu năng | Chưa thực hiện |
| Kiểm thử bảo mật chuyên sâu | Chưa thực hiện |

### 6.3. Hạn chế

Do phạm vi PMP-10 tập trung vào phân tích Git và nghiên cứu kiến trúc phát triển Odoo, phần thực hành lập trình module chưa được triển khai thành sản phẩm thực tế.

Các ví dụ Python, XML và CSV trong báo cáo được sử dụng để giải thích cấu trúc và cách hoạt động của Odoo. Không sử dụng các ví dụ này làm bằng chứng cho việc đã phát triển hoặc kiểm thử thành công module.

### 6.4. Hướng cải thiện

Trong các giai đoạn tiếp theo, có thể thực hiện:

1. Xây dựng một Custom Addon đơn giản theo yêu cầu nghiệp vụ của nhóm.
2. Tạo model và các trường dữ liệu phù hợp.
3. Xây dựng giao diện XML cho model.
4. Thiết lập ACL và Record Rules.
5. Viết Unit Test và Integration Test.
6. Chạy thử trên môi trường Odoo riêng.
7. Kiểm tra log và sửa lỗi.
8. Tạo Pull Request để các thành viên review.

---

## 7. Nguồn tham khảo

1. **Odoo 19 ERP Docker Custom Module Guide Illustrated.** Tài liệu hướng dẫn nội bộ 40 trang, các nội dung về ERP, kiến trúc Odoo, Docker, Custom Module và kiểm thử. Đặc biệt tham khảo các trang 7–9, 19–20 và 37–39 theo yêu cầu PMP-10.
2. **Odoo Documentation – Developer Tutorials.** Tài liệu chính thức về phát triển module và các thành phần của Odoo.  
   https://www.odoo.com/documentation/19.0/developer/tutorials.html
3. **Odoo Documentation – ORM API.** Tài liệu chính thức về ORM và thao tác dữ liệu.  
   https://www.odoo.com/documentation/19.0/developer/reference/backend/orm.html
4. **Odoo Documentation – Security.** Tài liệu về ACL, quyền truy cập và bảo mật trong Odoo.  
   https://www.odoo.com/documentation/19.0/developer/reference/backend/security.html
5. **Git Documentation.** Tài liệu chính thức về Git.  
   https://git-scm.com/doc
6. **GitHub Docs – About branches.** Tài liệu về branch và quy trình làm việc trên GitHub.  
   https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches
7. **GitHub Docs – About pull requests.** Tài liệu về Pull Request và quy trình review.  
   https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests
8. **Tài liệu hướng dẫn nội bộ Sprint 1 (09–15/12/2026).** Các phần hướng dẫn PMP-6, PMP-9, PMP-10 và quy trình nghiệm thu của nhóm.

---

## KẾT LUẬN

Qua quá trình thực hiện PMP-10, mình đã tìm hiểu được vai trò của Git trong quản lý mã nguồn và tài liệu của dự án Odoo 19. Việc phân loại file cần commit và không nên commit giúp hạn chế rủi ro lộ thông tin nhạy cảm, đồng thời bảo đảm các thành viên có thể sử dụng chung mã nguồn và cấu hình mẫu.

Bên cạnh đó, mình đã nghiên cứu cấu trúc Custom Addon, cách ORM ánh xạ dữ liệu, vai trò của Model, ACL và các phương pháp kiểm thử trong Odoo. Những kiến thức này là nền tảng cần thiết để phát triển và mở rộng chức năng ERP trong các sprint tiếp theo.

Kết quả triển khai PMP-9 được sử dụng để liên hệ với kiến thức đã nghiên cứu. Các phần chưa thực hiện như lập trình Custom Addon và kiểm thử module đã được ghi rõ để bảo đảm tính trung thực của báo cáo.

Thông qua nhiệm vụ này, mình hiểu rõ hơn cách phối hợp Jira để quản lý công việc và GitHub để lưu trữ, theo dõi, review các thay đổi của dự án. Đây là cơ sở để tiếp tục tham gia phát triển hệ thống Odoo 19 trong các giai đoạn tiếp theo.

**Công cụ AI:** ChatGPT được sử dụng để hỗ trợ hệ thống hóa nội dung, diễn đạt và rà soát cấu trúc báo cáo. Các kết quả thực hành được đối chiếu với quá trình thực hiện trên máy cá nhân; các nội dung chưa triển khai được ghi rõ, không sử dụng AI để tạo minh chứng thực hành.

