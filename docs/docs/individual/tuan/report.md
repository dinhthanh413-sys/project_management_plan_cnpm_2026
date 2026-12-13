# BÁO CÁO CÁ NHÂN PMP-10: NGHIÊN CỨU QUY TRÌNH QUẢN LÝ MÃ NGUỒN VÀ PHÁT TRIỂN ODOO 19

## 1. Tổng quan nhiệm vụ

### 1.1. Mục tiêu

Nhiệm vụ PMP-10 tập trung nghiên cứu cách tổ chức và quản lý mã nguồn trong dự án ERP sử dụng Odoo 19. Nội dung bao gồm kiến thức về ERP, kiến trúc hệ thống Odoo, quản lý tài sản trong Git, cấu trúc repository, Custom Addon, ORM, Model, phân quyền và kiểm thử.

Bên cạnh phần nghiên cứu lý thuyết, nhiệm vụ còn yêu cầu liên hệ với quá trình triển khai Odoo 19 thực tế trong dự án để phân biệt nội dung đã thực hiện và nội dung mới dừng ở mức nghiên cứu.

### 1.2. Phạm vi thực hiện

Các nội dung chính của nhiệm vụ:

- Tìm hiểu tổng quan hệ thống ERP và kiến trúc ba tầng của Odoo.
- Phân loại các tài sản cần quản lý bằng Git và các tài sản không nên đưa lên repository.
- Đề xuất cấu trúc repository phù hợp với dự án.
- Nghiên cứu Custom Addon, ORM, Model và cơ chế phân quyền.
- Tìm hiểu quy trình kiểm thử và quản lý thay đổi.
- Tổng hợp kết quả thực hành triển khai Odoo 19 và những nội dung chưa thực hiện.

## 2. Tổng quan ERP và kiến trúc Odoo

### 2.1. Khái niệm ERP

ERP (Enterprise Resource Planning) là hệ thống hoạch định nguồn lực doanh nghiệp, giúp tích hợp và quản lý các hoạt động nghiệp vụ trên cùng một nền tảng.

Các chức năng phổ biến của ERP bao gồm:

- Quản lý khách hàng.
- Quản lý bán hàng.
- Quản lý kho.
- Quản lý mua hàng.
- Quản lý kế toán.
- Quản lý nhân sự.

Việc sử dụng ERP giúp dữ liệu được tập trung, hạn chế trùng lặp thông tin và hỗ trợ doanh nghiệp theo dõi hoạt động hiệu quả hơn.

### 2.2. Giới thiệu Odoo 19

Odoo là nền tảng ERP mã nguồn mở, cung cấp nhiều ứng dụng phục vụ hoạt động quản lý doanh nghiệp. Odoo có khả năng mở rộng thông qua các module và Custom Addon.

Trong dự án, nhóm sử dụng Odoo 19 Community để nghiên cứu, triển khai môi trường và thực hành các chức năng ERP cơ bản.

### 2.3. Kiến trúc ba tầng của Odoo

Odoo có thể được mô tả thông qua kiến trúc ba tầng:

**Tầng giao diện (Presentation Layer)**

- Cung cấp giao diện để người dùng tương tác với hệ thống.
- Hiển thị dữ liệu và các chức năng nghiệp vụ.
- Tiếp nhận yêu cầu từ người dùng thông qua trình duyệt.

**Tầng xử lý nghiệp vụ (Application Layer)**

- Xử lý các yêu cầu nghiệp vụ.
- Thực hiện logic của các module.
- Sử dụng ORM để thao tác với dữ liệu.
- Kiểm tra quyền truy cập và thực hiện các quy tắc nghiệp vụ.

**Tầng dữ liệu (Data Layer)**

- Sử dụng PostgreSQL để lưu trữ dữ liệu.
- Quản lý thông tin người dùng, khách hàng, sản phẩm và các dữ liệu nghiệp vụ khác.
- Đảm bảo dữ liệu được lưu trữ và truy xuất theo yêu cầu.

Trong quá trình thực hành PMP-9, nhóm đã triển khai Odoo 19 Community kết hợp PostgreSQL 15 bằng Docker Compose. Hệ thống được truy cập thông qua cổng 8069 và sử dụng cơ sở dữ liệu thực hành `odoo_lab`.

Đã thực hiện cài đặt các ứng dụng Contacts, Sales và Inventory, đồng thời tạo bản ghi liên hệ thử nghiệm `Test PMP9`. Sau khi dừng và khởi động lại container, bản ghi này vẫn còn trong hệ thống.

Các kết quả trên xác nhận những chức năng triển khai và kiểm tra đã thực hiện. Những nội dung liên quan đến hiệu năng, khả năng chịu tải và bảo mật toàn diện của hệ thống chưa được kiểm thử trong phạm vi này.

## 3. Quản lý tài sản trong Git

### 3.1. Vai trò của Git

Git là hệ thống quản lý phiên bản phân tán, hỗ trợ theo dõi lịch sử thay đổi của mã nguồn và tài liệu trong dự án.

Việc sử dụng Git giúp các thành viên làm việc độc lập trên các branch, theo dõi commit, phối hợp thay đổi và kiểm tra nội dung trước khi tích hợp vào nhánh chính.

### 3.2. Các tài sản nên đưa lên Git

Các loại tài sản nên được quản lý trong repository:

| Nhóm tài sản | Ví dụ | Lý do |
|---|---|---|
| Mã nguồn | Python, JavaScript, XML | Cần theo dõi và quản lý phiên bản. |
| Custom Addon | `__manifest__.py`, models, views | Là thành phần mở rộng của hệ thống Odoo. |
| File cấu hình mẫu | File cấu hình không chứa bí mật | Giúp thành viên thiết lập môi trường thống nhất. |
| Tài liệu | README, SRS, báo cáo Markdown | Giúp lưu trữ và theo dõi nội dung dự án. |
| Kiểm thử | Test code, test data mẫu | Hỗ trợ kiểm tra chất lượng phần mềm. |
| Cấu hình triển khai | `compose.yaml`, `.gitignore` | Hỗ trợ tái tạo môi trường và thống nhất quy trình. |

### 3.3. Các tài sản không nên đưa lên Git

| Nhóm tài sản | Ví dụ | Lý do |
|---|---|---|
| Thông tin bí mật | Mật khẩu, API key, token | Tránh rò rỉ thông tin xác thực. |
| File môi trường cá nhân | `.env` chứa mật khẩu | Chứa thông tin cấu hình riêng và dữ liệu nhạy cảm. |
| Dữ liệu cơ sở dữ liệu thực tế | Database dump, dữ liệu khách hàng | Có thể chứa dữ liệu lớn hoặc thông tin cá nhân. |
| Dữ liệu phát sinh | Log, cache, file tạm | Không cần thiết cho việc quản lý mã nguồn. |
| Thư viện cài đặt | Thư mục môi trường ảo, dependency đã cài | Có thể được cài đặt lại theo hướng dẫn dự án. |
| File cá nhân | Cấu hình IDE riêng, file hệ thống | Không phục vụ trực tiếp cho dự án chung. |

Đối với các file cấu hình có chứa thông tin nhạy cảm, cần sử dụng `.gitignore` để loại trừ khỏi Git. Nếu cần chia sẻ cấu hình, nên cung cấp file mẫu không chứa mật khẩu hoặc thông tin bí mật.

### 3.4. Cấu trúc repository đề xuất

Cấu trúc repository cần phân chia rõ mã nguồn, tài liệu, cấu hình và các thành phần phục vụ triển khai.

Cấu trúc đề xuất:

```text
project_management_plan_cnpm_2026/
│
├── addons/
│   └── custom_addon/
│       ├── __init__.py
│       ├── __manifest__.py
│       ├── models/
│       ├── views/
│       ├── security/
│       ├── data/
│       └── tests/
│
├── config/
│   └── odoo.conf.example
│
├── docs/
│   ├── PMP/
│   ├── SRS/
│   └── individual/
│       └── tuan/
│           ├── docker.md
│           ├── deployment.md
│           └── report.md
│
├── compose.yaml
├── .env.example
├── .gitignore
└── README.md
```

Giải thích:

- `addons/`: Chứa các module mở rộng do nhóm phát triển.
- `config/`: Chứa file cấu hình mẫu phục vụ thiết lập Odoo.
- `docs/PMP/`: Chứa tài liệu quản lý dự án.
- `docs/SRS/`: Chứa tài liệu đặc tả yêu cầu phần mềm.
- `docs/individual/`: Chứa báo cáo cá nhân của từng thành viên.
- `compose.yaml`: Định nghĩa các dịch vụ Docker.
- `.env.example`: Cung cấp mẫu biến môi trường không chứa bí mật.
- `.gitignore`: Quy định các file và thư mục không được theo dõi.
- `README.md`: Giới thiệu dự án và hướng dẫn sử dụng.

**Quy định lưu trữ tài liệu của nhóm:**

- Jira được sử dụng để quản lý công việc, tiến độ và nghiệm thu.
- GitHub được sử dụng để quản lý mã nguồn, cấu hình và tài liệu Markdown cần theo dõi phiên bản, bao gồm báo cáo cá nhân.
- Báo cáo cá nhân được lưu trong `docs/individual/<tên-thành-viên>/`.
- Không bắt buộc sử dụng Confluence để lưu báo cáo cá nhân.

## 4. Custom Addon và ORM trong Odoo

### 4.1. Custom Addon

Custom Addon là module do người phát triển xây dựng để mở rộng chức năng của Odoo theo nhu cầu nghiệp vụ.

Một Custom Addon cơ bản thường có cấu trúc:

```text
custom_addon/
├── __init__.py
├── __manifest__.py
├── models/
├── views/
├── security/
├── data/
└── tests/
```

Vai trò của các thành phần:

- `__manifest__.py`: Khai báo thông tin module, phiên bản, phụ thuộc và dữ liệu cần nạp.
- `__init__.py`: Khởi tạo và import các thành phần Python.
- `models/`: Khai báo các Model và logic nghiệp vụ.
- `views/`: Định nghĩa giao diện hiển thị dữ liệu.
- `security/`: Khai báo quyền truy cập và nhóm người dùng.
- `data/`: Chứa dữ liệu khởi tạo.
- `tests/`: Chứa các trường hợp kiểm thử.

### 4.2. ORM trong Odoo

ORM (Object Relational Mapping) là cơ chế ánh xạ giữa các đối tượng trong chương trình và bảng dữ liệu trong cơ sở dữ liệu.

Odoo ORM giúp lập trình viên thao tác với dữ liệu thông qua Python thay vì phải viết trực tiếp các câu lệnh SQL cho mọi thao tác.

Một số thao tác ORM thường gặp:

- `create()`: Tạo bản ghi.
- `search()`: Tìm kiếm bản ghi.
- `browse()`: Truy cập bản ghi theo ID.
- `write()`: Cập nhật bản ghi.
- `unlink()`: Xóa bản ghi.

### 4.3. Model trong Odoo

Model là thành phần đại diện cho một đối tượng nghiệp vụ trong hệ thống.

Ví dụ:

```python
from odoo import models, fields

class Student(models.Model):
    _name = 'student.management'
    _description = 'Student Management'

    name = fields.Char(string='Student Name', required=True)
    email = fields.Char(string='Email')
    age = fields.Integer(string='Age')
```

Trong ví dụ trên:

- `_name` xác định tên kỹ thuật của Model.
- `_description` mô tả Model.
- `name`, `email`, `age` là các trường dữ liệu.
- `required=True` quy định trường bắt buộc nhập.

Đây là ví dụ nghiên cứu về cách khai báo Model, không phải bằng chứng cho thấy Custom Addon đã được triển khai vào hệ thống thực hành PMP-9.

### 4.4. Phân quyền trong Odoo

Odoo hỗ trợ kiểm soát quyền truy cập thông qua nhóm người dùng và các quy tắc bảo mật.

Các thành phần quan trọng:

- Access Control List (ACL): Xác định quyền đọc, tạo, sửa và xóa trên Model.
- Record Rules: Giới hạn các bản ghi mà người dùng được phép truy cập.
- Groups: Phân nhóm người dùng theo vai trò và quyền hạn.

Việc thiết lập phân quyền cần phù hợp với yêu cầu nghiệp vụ và nguyên tắc bảo mật của hệ thống.

## 5. Kiểm thử và liên hệ với kết quả triển khai

### 5.1. Các loại kiểm thử

Một số loại kiểm thử cần quan tâm trong quá trình phát triển Odoo:

| Loại kiểm thử | Mục đích |
|---|---|
| Unit Test | Kiểm tra từng thành phần hoặc hàm riêng lẻ. |
| Integration Test | Kiểm tra sự phối hợp giữa nhiều thành phần. |
| Functional Test | Kiểm tra chức năng theo yêu cầu nghiệp vụ. |
| Regression Test | Đảm bảo thay đổi mới không làm hỏng chức năng cũ. |
| Security Test | Kiểm tra quyền truy cập và các vấn đề bảo mật. |

### 5.2. Kết quả thực hành PMP-9

Trong nhiệm vụ PMP-9, mình đã thực hiện triển khai môi trường Odoo 19 Community kết hợp PostgreSQL 15 bằng Docker Compose.

Các kết quả đã thực hiện và có minh chứng:

1. Kiểm tra cấu hình Docker Compose hợp lệ bằng `docker compose config --quiet`.
2. Khởi chạy các container Odoo và PostgreSQL.
3. Truy cập giao diện Odoo qua địa chỉ `http://localhost:8069`.
4. Sử dụng cơ sở dữ liệu thực hành `odoo_lab`.
5. Cài đặt các ứng dụng Contacts, Sales và Inventory.
6. Tạo liên hệ thử nghiệm `Test PMP9`.
7. Thực hiện `docker compose stop` và `docker compose start`.
8. Kiểm tra liên hệ thử nghiệm vẫn còn sau khi khởi động lại.

Báo cáo triển khai chi tiết được lưu tại:

[`docs/individual/tuan/deployment.md`](deployment.md)

Các kết quả trên là bằng chứng cho việc triển khai môi trường, truy cập ứng dụng, cài đặt module có sẵn và kiểm tra khả năng duy trì dữ liệu qua stop/start.

**Những nội dung chưa được xác nhận hoặc chưa thực hiện trong phạm vi báo cáo:**

- Chưa xác nhận việc phát triển và cài đặt một Custom Addon hoàn chỉnh vào hệ thống.
- Chưa có kết quả kiểm thử Unit Test cho Custom Addon.
- Chưa thực hiện đánh giá hiệu năng hoặc kiểm thử tải.
- Chưa có kết quả kiểm thử bảo mật toàn diện.
- Chưa xác nhận khả năng khôi phục dữ liệu từ bản sao lưu.

Vì vậy, không sử dụng kết quả triển khai Odoo cơ bản để kết luận rằng các nội dung phát triển Custom Addon hoặc kiểm thử chuyên sâu đã hoàn thành.

## 6. Quy trình làm việc với Git và GitHub

### 6.1. Branch

Branch giúp các thành viên thực hiện công việc độc lập mà không ảnh hưởng trực tiếp đến nhánh chính.

Quy ước đặt tên branch:

```text
PMP-<mã-công-việc>-<mô-tả-ngắn>
```

Ví dụ:

```text
PMP-9-deploy-odoo
PMP-10-git-report
```

### 6.2. Commit

Commit dùng để ghi nhận một nhóm thay đổi trong repository.

Các commit cần tuân thủ:

- Có mã công việc PMP tương ứng.
- Nội dung mô tả cụ thể thay đổi.
- Không gộp các thay đổi không liên quan vào cùng một commit.
- Không commit mật khẩu, token hoặc thông tin cá nhân nhạy cảm.

Ví dụ:

```text
PMP-10: Update Git report based on review feedback
```

### 6.3. Pull Request

Pull Request (PR) được sử dụng để đề xuất tích hợp thay đổi từ branch công việc vào branch đích.

Một PR cần có:

- Tiêu đề chứa mã PMP.
- Mô tả phạm vi công việc.
- Nội dung đã thực hiện.
- Kết quả kiểm tra hoặc minh chứng.
- Liên kết Jira tương ứng.

Sau khi tạo PR, thành viên cần theo dõi phản hồi review và chỉnh sửa khi có yêu cầu.

### 6.4. Quy trình phối hợp Jira và GitHub

Nhóm sử dụng hai công cụ với mục đích riêng:

| Công cụ | Vai trò |
|---|---|
| Jira | Quản lý task, người phụ trách, tiến độ và nghiệm thu. |
| GitHub | Quản lý mã nguồn, branch, commit, Pull Request, cấu hình và tài liệu Markdown. |

Quy trình thực hiện:

1. Nhận nhiệm vụ và theo dõi yêu cầu trên Jira.
2. Tạo branch tương ứng với mã PMP.
3. Thực hiện công việc trên branch cá nhân.
4. Commit các thay đổi với nội dung rõ ràng.
5. Push branch lên GitHub.
6. Tạo hoặc cập nhật Pull Request.
7. Nhận phản hồi và chỉnh sửa theo review.
8. Cập nhật kết quả trên Jira.
9. Chỉ hoàn thành nhiệm vụ sau khi đáp ứng yêu cầu nghiệm thu.

## 7. Quy định quản lý tài liệu và phối hợp nhóm

Để tránh thất lạc và nhầm lẫn giữa tài liệu của các nhiệm vụ, nhóm cần thống nhất các nguyên tắc:

- Mỗi nhiệm vụ sử dụng mã PMP riêng để nhận diện.
- Báo cáo Markdown được lưu trong thư mục cá nhân thuộc `docs/individual/`.
- Mỗi báo cáo cần phản ánh đúng kết quả của nhiệm vụ tương ứng.
- Không đưa tài liệu hoặc ảnh minh chứng của nhiệm vụ khác vào PR nếu không thuộc phạm vi thay đổi.
- Khi sử dụng ảnh minh chứng, cần kiểm tra nội dung và che email, số điện thoại, mật khẩu hoặc thông tin nhạy cảm.
- Không đưa file `.env` chứa thông tin xác thực lên GitHub.
- Cập nhật liên kết báo cáo và PR trên Jira để nhóm thuận tiện theo dõi.
- Khi nhận phản hồi review, cần chỉnh sửa trên đúng branch và PR đang được đánh giá.
- Không tự xác nhận nhiệm vụ đã nghiệm thu nếu chưa có xác nhận từ người review.

## 8. Kết quả nghiên cứu và tự đánh giá

### 8.1. Kiến thức đạt được

Sau khi thực hiện nhiệm vụ, mình hiểu rõ hơn về:

- Vai trò của ERP trong quản lý hoạt động doanh nghiệp.
- Kiến trúc ba tầng và cách tổ chức hệ thống Odoo.
- Vai trò của Git trong quản lý phiên bản.
- Cách phân loại tài sản nên và không nên đưa lên repository.
- Cấu trúc của một Custom Addon.
- Cách ORM ánh xạ và thao tác dữ liệu.
- Vai trò của Model, ACL và Record Rules.
- Các loại kiểm thử trong quá trình phát triển phần mềm.
- Quy trình phối hợp giữa Jira và GitHub.

### 8.2. Kết quả thực hành

Đã có kết quả thực hành triển khai Odoo 19 Community và PostgreSQL 15 trong nhiệm vụ PMP-9, bao gồm truy cập hệ thống, cài đặt ứng dụng và kiểm tra dữ liệu sau khi dừng/khởi động lại container.

Các nội dung nghiên cứu Custom Addon, ORM, Model, phân quyền và kiểm thử được trình bày ở mức kiến thức và phân tích kỹ thuật. Không khẳng định các nội dung này đã được triển khai hoặc kiểm thử thực tế nếu chưa có minh chứng.

### 8.3. Hạn chế

- Chưa triển khai một Custom Addon hoàn chỉnh trong hệ thống thực hành.
- Chưa thực hiện đầy đủ các loại kiểm thử chuyên sâu.
- Chưa đánh giá hiệu năng hệ thống trong điều kiện tải lớn.
- Cần tiếp tục nâng cao kỹ năng tổ chức mã nguồn và quản lý phạm vi Pull Request.

## 9. Công cụ hỗ trợ và cam kết học tập

### 9.1. Công cụ sử dụng

- Odoo 19 Community: nghiên cứu và thực hành hệ thống ERP.
- Docker Desktop và Docker Compose: triển khai môi trường.
- PostgreSQL 15: quản lý dữ liệu.
- Git và GitHub: quản lý mã nguồn, tài liệu và lịch sử thay đổi.
- Jira: quản lý công việc và theo dõi tiến độ.
- Visual Studio Code: chỉnh sửa mã nguồn và tài liệu.
- ChatGPT: hỗ trợ giải thích kiến thức, hướng dẫn sử dụng công cụ, rà soát cấu trúc báo cáo và gợi ý cách trình bày.

### 9.2. Cam kết sử dụng AI

Mình sử dụng ChatGPT như một công cụ hỗ trợ học tập và tham khảo trong quá trình thực hiện nhiệm vụ. Các nội dung kiến thức, kết quả thực hành và thông tin trong báo cáo cần được đối chiếu với tài liệu chính thức và kết quả thực tế.

Mình chịu trách nhiệm về nội dung báo cáo, cần hiểu và có khả năng giải thích lại những kiến thức đã trình bày, không sử dụng AI để khai báo những công việc chưa thực hiện thành kết quả đã hoàn thành.

## 10. Tài liệu tham khảo

1. Odoo Documentation 19.0: https://www.odoo.com/documentation/19.0/
2. Odoo Developer Documentation: https://www.odoo.com/documentation/19.0/developer.html
3. Git Documentation: https://git-scm.com/doc
4. GitHub Documentation: https://docs.github.com/
5. Docker Documentation: https://docs.docker.com/
6. Docker Compose Documentation: https://docs.docker.com/compose/
7. PostgreSQL Documentation 15: https://www.postgresql.org/docs/15/

## 11. Kết luận

Nhiệm vụ PMP-10 giúp mình hệ thống hóa kiến thức về ERP, kiến trúc Odoo, quản lý tài sản Git, Custom Addon, ORM, Model, phân quyền và kiểm thử phần mềm.

Thông qua việc liên hệ với kết quả triển khai PMP-9, mình phân biệt được nội dung đã thực hành và nội dung mới dừng ở mức nghiên cứu. Đồng thời, việc tìm hiểu quy trình branch, commit, Pull Request và phối hợp Jira với GitHub giúp mình hiểu rõ hơn cách quản lý mã nguồn và tài liệu trong một dự án phần mềm làm việc theo nhóm.

Trong các nhiệm vụ tiếp theo, mình sẽ tiếp tục tuân thủ quy ước quản lý phiên bản, bảo vệ thông tin nhạy cảm, cập nhật tài liệu đúng phạm vi và tiếp thu phản hồi review để cải thiện chất lượng công việc.
