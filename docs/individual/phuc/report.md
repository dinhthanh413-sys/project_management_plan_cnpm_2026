# Phân tích tài sản Git và nghiên cứu Odoo 19

## 1. Thông tin nhiệm vụ

| Thông tin | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-8 |
| Người thực hiện | Nguyễn Huỳnh Thiên Phúc |
| Dự án | CNPM 2026 – Odoo ERP |
| Sprint | Sprint 1 |
| Branch | PMP-8-git-assets-odoo-research |
| Jira | [PMP-8](https://dinhthanh413.atlassian.net/browse/PMP-8) |

## 2. Mục tiêu và phạm vi
- Phân loại tài sản phần mềm nên và không nên đưa lên GitHub, giải thích lý do.
- Đề xuất cấu trúc repository cho dự án Odoo 19.
- Phân tích vai trò của addon và ORM trong Odoo.
- Tổng hợp kết quả thực hành triển khai cá nhân và các vấn đề còn tồn tại.

## 3. Phân loại tài sản Git

### 3.1. Tài sản nên commit

| Tài sản | Lý do quản lý bằng Git |
|---|---|
| `compose.yaml` | Mô tả cách chạy hệ thống; dùng biến `${...}` nên không chứa mật khẩu; giúp người khác tái lập môi trường |
| `.env.example` | Cho biết cần khai báo biến nào; mật khẩu chỉ là giá trị giả |
| `config/odoo.conf.example` | Mẫu cấu hình Odoo; `admin_passwd` chỉ là giá trị giả |
| `.gitignore` | Giữ quy tắc loại trừ thống nhất cho cả nhóm |
| `addons/` (`.py`, `.xml`, `.csv`, `static/`, `tests/`) | Là sản phẩm của dự án; cần lịch sử thay đổi, review và kiểm thử |
| `addons/.gitkeep` | Giữ thư mục `addons` khi chưa có addon |
| `docs/*.md` (SRS, SWD, TEST_PLAN, DEPLOYMENT...) | Tài liệu có phiên bản, truy vết được tới thiết kế và test |
| `README.md` | Hướng dẫn clone, tạo `.env`, chạy Compose |
| Báo cáo cá nhân và ảnh minh chứng đã che thông tin | Là sản phẩm nộp |

### 3.2. Tài sản không commit

| Tài sản | Lý do loại trừ |
|---|---|
| `.env` | Chứa mật khẩu PostgreSQL |
| `config/odoo.conf` | Chứa `admin_passwd` (master password) |
| `backups/` | Chứa DB dump và filestore, có thể có dữ liệu thật |
| `__pycache__/`, `*.py[cod]` | File sinh tự động, gây nhiễu và xung đột |
| `.DS_Store` | File rác của macOS |
| `.vscode/` | Cấu hình IDE riêng của từng người |
| Dữ liệu volume `db_data`, `odoo_data` | Dữ liệu chạy thật, nằm ngoài repo |
| Source core Odoo | Không sửa core trong container; tùy biến bằng addon riêng |
| Log hoặc ảnh chưa che thông tin | Có nguy cơ lộ secret |

### 3.3. Nguyên tắc chung
Không commit mật khẩu, secret, DB dump hoặc dữ liệu thật. Mẫu cấu hình (`*.example`) được commit, bản thật nằm cục bộ. Mỗi thay đổi đi qua branch, pull request, reviewer và có minh chứng kiểm thử.


Sau đó dùng lệnh `dir` để hiện danh sách file cấu hình cục bộ, liệt kê các file trong C:\odoo-lab. Cho thấy .env, .gitignore, compose.yaml và các thư mục addons, backups, config.

![Danh sách file cấu hình cục bộ](Images%20PMP-8/folder-structure.png)
*Hình 1. Các file cấu hình trong thư mục làm việc `C:\odoo-lab` (nằm ngoài repo).*

![Thư mục config](Images%20PMP-8/dir-config.png)

*Hình 2. `config/` có `odoo.conf` (không commit) và `odoo.conf.example` (commit).*

Ảnh gitignore.png là kết quả lệnh type .gitignore, cho thấy .env, config/odoo.conf và backups/ nằm trong danh sách không đưa lên Git. 

![Nội dung .gitignore](Images%20PMP-8/gitignore.png)

*Hình 3. `.gitignore` loại trừ `.env`, `config/odoo.conf` và `backups/`.*

## 4. Cấu trúc repository đề xuất

```
project_management_plan_cnpm_2026/
├── README.md
├── compose.yaml
├── .env.example
├── .gitignore
├── config/
│   └── odoo.conf.example
├── addons/
│   ├── .gitkeep
│   ├── lab_equipment/
│   └── lab_sale_extension/
└── docs/
    ├── SRS.md, SWD.md, TEST_PLAN.md
    ├── DATA_DICTIONARY.md, ROLE_MATRIX.md, DEPLOYMENT.md
    ├── meetings/
    └── individual/phuc/
        ├── report.md
        └── Images PMP-8/
```

- Cây thư mục dựa trên mục 14.3 (trang 38) và mục 4.1 (trang 7) của tài liệu, có điều chỉnh theo repository của nhóm (thêm `meetings/`, `individual/`).
- Cấu hình triển khai nằm ở gốc để chạy được ngay sau khi clone; mã nguồn tùy biến nằm trong `addons/`, mỗi addon một thư mục; tài liệu ở `docs/`, bài cá nhân và ảnh ở `docs/individual/phuc/`. Thư mục `backups/` và các file `.env`, `config/odoo.conf` chỉ tồn tại cục bộ, không đưa lên Git.

## 5. Vai trò của addon và ORM trong Odoo 19

### 5.1. Addon

| Nội dung | Phân tích |
|---|---|
| Ba mức tùy biến | Configuration (ưu tiên), Low-code (Studio, chỉ Enterprise), Custom addon (Python, XML, CSV, JS/Owl, QWeb) |
| Nguyên tắc | Không sửa core trong container; tạo addon riêng, khai báo dependency, dùng view inheritance |
| Thành phần module | `__manifest__.py`, `__init__.py`, `models/`, `views/`, `security/`, `data/`, `tests/`, `static/` |
| Vai trò với Git | Addon là phần mã do nhóm tạo ra, nên là đối tượng chính cần quản lý phiên bản |

### 5.2. ORM

| Nội dung | Phân tích |
|---|---|
| Loại model | `Model` (lưu DB), `TransientModel` (wizard tạm), `AbstractModel` (mixin) |
| `_name`, `_inherit` | `_name` tạo model mới; `_inherit` (không `_name`) mở rộng model có sẵn |
| Kiểu field | Char, Text, Integer, Float, Monetary, Boolean, Selection, Date, Many2one, One2many, Many2many, Binary |
| Thao tác | `create`, `search`, `browse`, `write`, `unlink`, domain, computed field, constraint |
| Lưu ý | Không truy vấn SQL trực tiếp khi ORM đáp ứng, vì SQL có thể bỏ qua bảo mật, validation và recompute |
| Odoo 19 | Dùng `<list>` và `view_mode="list,form"`; không chép `<tree>` hoặc `attrs` từ tutorial cũ |

## 6. Thực hành cá nhân và minh chứng (trọng tâm triển khai)

- **PMP-5:** cài Docker Desktop, kiểm tra WSL 2, pull `odoo:19.0` và `postgres:15` qua bài thực hành, em hiểu được ERP là gì, vai trò của phần mềm Odoo trong quản lý doanh nghiệp và kiến trúc 3 lớp của Odoo gồm Presentation, Business Logic và Persistence. Đồng thời, em hiểu được Docker là công cụ giúp triển khai ứng dụng thông qua container, biết vai trò của hai image Odoo 19 và PostgreSQL 15, cũng như cách cài đặt, kiểm tra Docker, tải image và xử lý một số lỗi cơ bản trong quá trình thiết lập môi trường.
- **PMP-7:** triển khai Odoo + PostgreSQL bằng Docker Compose trong `C:\odoo-lab`, tạo database `odoo_lab`. Qua bài này bản thân em đã hiểu được cách triển khai hệ thống Odoo 19 bằng Docker Compose, cách cấu hình và kết nối Odoo với PostgreSQL, sử dụng Docker để quản lý container và volume lưu trữ dữ liệu. Ngoài ra, em biết cách tạo database, cài đặt các ứng dụng ERP và kiểm tra khả năng duy trì dữ liệu khi dừng, chạy lại hệ thống.

Thông tin môi trường (theo Definition of Done, trang 39):

| Hạng mục | Giá trị |
|---|---|
| Edition | Odoo Community |
| Hệ điều hành | Windows 11 |
| Docker Desktop | 4.102.0 |
| Docker Engine | 29.10.1 |
| Odoo | 19.0 |
| PostgreSQL | 15 |
| Image digest | <ghi cột DIGEST của odoo:19.0 và postgres:15 từ Hình 4> |

![Image và digest](Images%20PMP-8/images-digests.png)

*Hình 4. `docker images --digests`: image `odoo:19.0` và `postgres:15`.*

![Trạng thái container](Images%20PMP-8/docker-compose-ps.png)

*Hình 5. `docker compose ps`: `db` healthy, `web` Up.*

![3 ứng dụng đã cài](Images%20PMP-8/3-apps-cho-odoo.png)

*Hình 6. Contacts, Sales, Inventory đã được cài.*

![Dữ liệu còn sau khi chạy lại](Images%20PMP-8/Khach-Test-sau-khi-chay-1.png)
![Dữ liệu còn sau khi chạy lại](Images%20PMP-8/Khach-Test-sau-khi-chay-2.png)

*Hình 7. Liên hệ `Khach Test` vẫn còn sau `docker compose stop` và `docker compose start`.*

Liên hệ với phần quản lý Git: các file `.env` và `odoo.conf` chứa mật khẩu nên được giữ cục bộ, còn `compose.yaml` chỉ tham chiếu biến nên có thể commit.

## 7. Vấn đề còn tồn tại 

- `.gitignore` cục bộ đã cập nhật đủ 7 dòng theo mục 4.5 của tài liệu (`.env`, `config/odoo.conf`, `backups/`, `__pycache__/`, `*.py[cod]`, `.DS_Store`, `.vscode/`).
- Giới hạn của môi trường lab: role PostgreSQL do `POSTGRES_USER` tạo là superuser (chấp nhận cho lab local, production phải tách role quản trị và role ứng dụng); `list_db = True` chỉ phù hợp local, không mở ra Internet; `workers = 0` chỉ phù hợp phát triển local.
- Chưa thực hiện: viết custom addon (`lab_equipment`), kiểm thử tự động, backup/restore, CI.

## 8. Kết luận
- Qua bài nghiên cứu, em xác định nhóm tài sản nên đưa lên Git gồm `compose.yaml`, các file mẫu (`.env.example`, `config/odoo.conf.example`), `.gitignore`, mã nguồn addon và tài liệu, vì đây là phần giúp cả nhóm tái lập môi trường và theo dõi thay đổi.
- Cấu trúc repository đề xuất tách rõ cấu hình triển khai, `addons/` và `docs/`. Qua PMP-5 và PMP-7, em đã triển khai Odoo 19 với PostgreSQL 15 bằng Docker Compose và kiểm tra dữ liệu còn sau khi dừng/chạy lại. Phần custom addon, kiểm thử và backup/restore chưa thực hiện, được nêu ở mục 7.

## 9. Tài liệu tham khảo
- Odoo_19_ERP_Docker_Custom_Module_Guide_Illustrated.pdf:
  - Trang 7-9 (mục 4.1-4.5): cấu trúc dự án, `.env`, `compose.yaml`, `odoo.conf`, `.gitignore`.
  - Trang 19-20 (mục 9): kiến trúc addon và ORM.
  - Trang 37 (mục 14.2): Lab 1 – bàn giao repo, compose, ảnh/log chạy thành công.
  - Trang 38-39 (mục 14.3-14.5): tổ chức Git và tài liệu, rubric, Definition of Done.













