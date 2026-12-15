# PMP-8 – Phân tích tài sản Git và nghiên cứu Odoo 19 – Nguyễn Huỳnh Thiên Phúc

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

## 3. Git trong dự án

### 3.1. Git trong quy trình làm việc của nhóm
Nhóm dùng GitHub để lưu cấu hình mẫu, mã addon và tài liệu, còn Jira để giao việc và nghiệm thu. Một nhiệm vụ đi qua các bước sau:

| Khái niệm | Áp dụng trong PMP-8 |
|---|---|
| Branch | Làm bài trên nhánh riêng `PMP-8-git-assets-odoo-research`, không sửa trực tiếp `main` |
| Commit | Mỗi lần lưu thay đổi có mã nhiệm vụ và nội dung rõ ràng |
| Pull Request | Đề xuất đưa nhánh PMP-8 vào `main`, gửi link vào Jira |
| Review | Thành viên khác đọc bài, kiểm tra ảnh minh chứng rồi approve hoặc góp ý |
| Merge | Chỉ thực hiện sau khi được chấp thuận |

### 3.2. Tài sản nên commit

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

### 3.3. Tài sản không commit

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

### 3.4. Nguyên tắc chung
Không commit mật khẩu, secret, DB dump hoặc dữ liệu thật. Mẫu cấu hình (`*.example`) được commit, bản thật nằm cục bộ. Mỗi thay đổi đi qua branch, pull request, reviewer và có minh chứng kiểm thử.
Cần lưu ý: thêm tên file vào `.gitignore` chỉ ngăn Git theo dõi file **chưa** được commit. Nếu một file chứa mật khẩu đã lỡ commit, nó vẫn nằm trong lịch sử. Khi đó phải gỡ khỏi Git (ví dụ `git rm --cached <file>`), thêm vào `.gitignore` và **đổi mật khẩu đã lộ**. Vì vậy cần kiểm tra kỹ trước mỗi lần commit, không dựa vào việc xóa sau.

Các hình dưới đây là kết quả thực tế trên máy cá nhân, trong thư mục làm việc `C:\odoo-lab` (nằm ngoài repository).

![Danh sách file cấu hình cục bộ](Images%20PMP-8/folder-structure.png)

*Hình 1. Kết quả lệnh `dir`: `.env`, `.gitignore`, `compose.yaml` và các thư mục `addons`, `backups`, `config`.*

![Thư mục config](Images%20PMP-8/dir-config.png)

*Hình 2. `config/` có `odoo.conf` (không commit).*

![Nội dung .gitignore](Images%20PMP-8/gitignore.png)

*Hình 3. Kết quả lệnh `type .gitignore`: xuất hiện 7 dòng loại trừ .env, config/odoo.conf, backups/*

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

## 5. Addon, ORM và phân quyền 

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
Ví dụ minh họa (từ kiến thức nghiên cứu, chưa chạy trong bài này): tìm liên hệ đã tạo ở phần thực hành.
```python
partners = self.env['res.partner'].search([('name', '=', 'Khach Test')])
```
Đoạn mã dùng ORM trên model `res.partner` thay vì viết SQL, nên vẫn đi qua kiểm tra quyền và validation của Odoo.

### 5.3. Phân quyền: ACL và Record Rules
| Tiêu chí | ACL | Record Rules |
|---|---|---|
| Phạm vi | Theo model | Theo từng bản ghi |
| Trả lời câu hỏi | Nhóm nào được Read/Write/Create/Unlink | Trong số bản ghi đó, được thấy bản ghi nào |
| File khai báo | `security/ir.model.access.csv` | File XML trong `security/` |

ACL cấp quyền thao tác trên cả model, sau đó Record Rules mới thu hẹp lại theo điều kiện (ví dụ theo công ty). Khi kiểm thử cần dùng user nội bộ thường, không dùng tài khoản quản trị vì superuser có thể bỏ qua các giới hạn này.


## 6. Kiểm thử và CI/CD đề xuất

| Loại | Mục đích | Ví dụ cho addon của nhóm |
|---|---|---|
| Kiểm thử thủ công (UAT) | Làm theo kịch bản như người dùng thật | Tạo thiết bị, kiểm tra tổng giá trị = số lượng × đơn giá |
| Unit/Integration test | Chạy tự động trong `tests/` | `TransactionCase` kiểm tra tính toán và ràng buộc |
| Kiểm thử quyền | Xác nhận ACL hoạt động đúng | User thường không xóa được thiết bị |
| Regression | Đảm bảo chức năng cũ không hỏng | Quy trình Sales vẫn chạy sau khi cài addon mở rộng |

CI đề xuất bằng GitHub Actions (`.github/workflows/`): kiểm tra cú pháp Python/XML, cài addon trên database sạch, chạy test, rồi mới cho merge vào `main`.
*Đây là phần nghiên cứu và đề xuất, chưa được triển khai trong PMP-8.*

## 7. Thực hành cá nhân và minh chứng (trọng tâm triển khai)

Kiến trúc 3 lớp trong Odoo có vai trò là:

| Lớp | Vai trò | Trong Odoo |
|---|---|---|
| Presentation (trình bày) | Giao diện người dùng nhìn thấy và thao tác | Web client trên trình duyệt: form, list, menu; view định nghĩa bằng XML |
| Business Logic (nghiệp vụ) | Xử lý quy tắc và tính toán nghiệp vụ | Code Python: model, field, method, ORM |
| Persistence (lưu trữ) | Lưu và truy xuất dữ liệu lâu dài | Cơ sở dữ liệu PostgreSQL |

Luồng hoạt động: người dùng thao tác trên giao diện (Presentation), yêu cầu được gửi tới server Odoo xử lý nghiệp vụ (Business Logic), Odoo đọc/ghi dữ liệu trong PostgreSQL (Persistence), rồi kết quả trả về và hiển thị trên giao diện. Phần kiến thức này được rút ra từ quá trình thực hành PMP-5 và PMP-7 trình bày dưới đây.

- **PMP-5:** cài Docker Desktop, kiểm tra WSL 2, pull `odoo:19.0` và `postgres:15`. Qua bài thực hành, em hiểu được ERP là gì, vai trò của phần mềm Odoo trong quản lý doanh nghiệp và kiến trúc 3 lớp của Odoo gồm Presentation, Business Logic và Persistence. Đồng thời, em hiểu được Docker là công cụ giúp triển khai ứng dụng thông qua container, biết vai trò của hai image Odoo 19 và PostgreSQL 15, cũng như cách cài đặt, kiểm tra Docker, tải image và xử lý một số lỗi cơ bản trong quá trình thiết lập môi trường.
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
| Image digest | Xem cột DIGEST ở Hình 4 |

![Image và digest](Images%20PMP-8/images-digests.png)

*Hình 4. `docker images --digests`: image `odoo:19.0` và `postgres:15`.*

![Trạng thái container](Images%20PMP-8/docker-compose-ps.png)

*Hình 5. `docker compose ps`: `db` healthy, `web` Up.*

![3 ứng dụng đã cài](Images%20PMP-8/3-apps-cho-odoo.png)

*Hình 6. Contacts, Sales, Inventory đã được cài.*

![Dữ liệu còn sau khi chạy lại](Images%20PMP-8/Khach-Test-sau-khi-chay-1.png)
![Dữ liệu còn sau khi chạy lại](Images%20PMP-8/Khach-Test-sau-khi-chay-2.png)

*Hình 7. Liên hệ `Khach Test` vẫn còn sau `docker compose stop` và `docker compose start`.*

- Liên hệ với phần quản lý Git: các file `.env` và `odoo.conf` chứa mật khẩu nên được giữ cục bộ, còn `compose.yaml` chỉ tham chiếu biến nên có thể commit.
- Từ kết quả trên có thể thấy hai lớp của Odoo hoạt động thực tế: giao diện web (Presentation) nhận
thông tin khi em tạo liên hệ Khach Test trong Contacts, và PostgreSQL (Persistence) lưu bản ghi.
Theo kiến trúc của Odoo, lớp Business Logic (Python và ORM) xử lý yêu cầu ở giữa; em chưa trực tiếp
chạy ORM trong bài này. Việc liên hệ vẫn còn sau `docker compose stop` và `start` (Hình 7) cho thấy
dữ liệu nằm ở Docker volume chứ không mất theo container.

## 8. Lỗi gặp phải và cách xử lý 
### 8.1. Tổng hợp

| Nhiệm vụ | Lỗi / cảnh báo | Nguyên nhân | Cách xử lý | Kết quả |
|---|---|---|---|---|
| PMP-5 | `wsl --status` báo "The Windows Subsystem for Linux is not installed" | Máy chưa cài WSL, trong khi Docker Desktop cần WSL 2 để chạy | Chạy `wsl --install` (cài WSL và VirtualMachinePlatform), sau đó khởi động lại máy | `wsl --status` hiển thị `Default Version: 2`. Hai dòng cảnh báo "WSL1 is not supported with your current machine configuration" chỉ cho biết máy không hỗ trợ WSL 1, không ảnh hưởng vì bài dùng WSL 2 |
| PMP-5 | `git --version` báo "'git' is not recognized as the name of a cmdlet..." | Máy chưa cài Git nên PowerShell không nhận lệnh `git` | Cài Git for Windows (winget hoặc file cài từ git-scm.com), mở lại PowerShell | Kiểm tra lại bằng `git --version`, lệnh trả về git version 2.56.1.windows.2 |
| PMP-7 | Cảnh báo `invalid addons directory '/mnt/extra-addons', skipped` | `./addons` được mount vào `/mnt/extra-addons` nhưng chưa có module nào (không có `__manifest__.py`) nên Odoo bỏ qua đường dẫn này | Giữ nguyên cấu hình vì thư mục dành cho custom module ở các bước sau; khi có module, cảnh báo sẽ tự hết | Odoo vẫn nạp các đường dẫn addons mặc định (`/usr/lib/python3/dist-packages/odoo/addons`, `/var/lib/odoo/addons/19.0`), khởi động và chạy bình thường |
| PMP-7 | Cảnh báo `missing --http-interface/http_interface, using 0.0.0.0 by default` | `odoo.conf` chưa khai báo `http_interface` nên Odoo lắng nghe trên mọi địa chỉ bên trong container | Giữ nguyên; việc giới hạn truy cập đã làm ở cổng ánh xạ `127.0.0.1:8069:8069` trong `compose.yaml` | Chỉ máy local truy cập được `http://localhost:8069/`. Đây là thông báo về thay đổi mặc định ở bản 20.0, không ảnh hưởng bản 19.0 |

### 8.2. Kiểm tra cảnh báo trong log (PMP-7)

![Hình 8](Images%20PMP-7/docker-compose-logs-hien-2-canh-bao.png)

*Hình 8. `docker compose logs --tail=50 web` có hai cảnh báo, trong đó `invalid addons directory` xuất hiện 2 lần liên tiếp.*

Để tìm nguyên nhân cảnh báo thứ nhất, em chạy ba lệnh:

```powershell
docker compose logs web | Select-String "addons"
docker compose logs web | Select-String "invalid addons"
docker compose exec web ls -la /mnt/extra-addons
```

- **Bước 1:** lọc theo từ khóa `addons`. Kết quả khá dài vì từ này xuất hiện ở nhiều dòng log. Phần đầu cho thấy hai dòng WARNING và dòng `INFO odoo: addons paths`, cho biết Odoo vẫn nạp các đường dẫn addons mặc định (Hình 9).
- **Bước 2:** lọc kỹ hơn bằng `invalid addons`, kết quả chỉ còn các dòng WARNING về `/mnt/extra-addons` (Hình 10).
- **Bước 3:** kiểm tra bên trong container bằng `ls -la`. Thư mục `/mnt/extra-addons` tồn tại nhưng chỉ có `.` và `..`, tức là đang rỗng (Hình 11).

![Hình 9](Images%20PMP-7/docker-compose-logs-web.png)

*Hình 9. Lọc log theo từ khóa `addons`.*

![Hình 10](Images%20PMP-7/docker-compose-logs-web-short.png)

*Hình 10. Lọc log theo `invalid addons`.*

![Hình 11](Images%20PMP-7/ls-extra-addons.png)

*Hình 11. Thư mục `/mnt/extra-addons` trong container đang rỗng.*

Ngoài hai cảnh báo trên, log xác nhận Odoo 19.0 dùng đúng file cấu hình `/etc/odoo/odoo.conf`, kết nối cơ sở dữ liệu `odoo@db:5432` và dịch vụ HTTP chạy trên cổng 8069. Các cron job sau đó chạy ổn định.


## 9. Vấn đề đã giải quyết và Vấn đề còn tồn tại

- `.gitignore` cục bộ đã cập nhật đủ 7 dòng theo mục 4.5 của tài liệu (`.env`, `config/odoo.conf`, `backups/`, `__pycache__/`, `*.py[cod]`, `.DS_Store`, `.vscode/`).
- Giới hạn của môi trường lab: role PostgreSQL do `POSTGRES_USER` tạo là superuser (chấp nhận cho lab local, production phải tách role quản trị và role ứng dụng); `list_db = True` chỉ phù hợp local, không mở ra Internet; `workers = 0` chỉ phù hợp phát triển local.
- Những nội dung chưa thực hiện trong PMP-8:

| Nội dung | Trạng thái |
|---|---|
| Viết custom addon (`lab_equipment`) | Chưa thực hiện |
| Kiểm thử tự động (Unit/Integration test) | Chưa thực hiện |
| Kiểm thử ACL và Record Rules | Chưa thực hiện |
| CI với GitHub Actions | Chưa thực hiện |
| Backup và restore database | Chưa thực hiện |

Các nội dung về addon, ORM, phân quyền và kiểm thử trong báo cáo là kiến thức nghiên cứu, không phải kết quả thực hành đã hoàn thành.

## 10. Hướng phát triển 
1. Viết addon `lab_equipment` với model Python và view XML.
2. Thiết lập ACL, kiểm thử bằng user nội bộ.
3. Viết test tự động và workflow GitHub Actions.
4. Thực hành backup/restore bằng database manager (có filestore).
5. Tách role PostgreSQL quản trị và role ứng dụng khi chuyển sang môi trường thật.

## 11. Kết luận
- Qua bài nghiên cứu, em xác định nhóm tài sản nên đưa lên Git gồm `compose.yaml`, các file mẫu (`.env.example`, `config/odoo.conf.example`), `.gitignore`, mã nguồn addon và tài liệu, vì đây là phần giúp cả nhóm tái lập môi trường và theo dõi thay đổi.
- Cấu trúc repository đề xuất tách rõ cấu hình triển khai, `addons/` và `docs/`. Qua PMP-5 và PMP-7, em đã triển khai Odoo 19 với PostgreSQL 15 bằng Docker Compose và kiểm tra dữ liệu còn sau khi dừng/chạy lại. Phần custom addon, kiểm thử và backup/restore chưa thực hiện, được nêu ở mục 9.

## 12. Tài liệu tham khảo
- Odoo_19_ERP_Docker_Custom_Module_Guide_Illustrated.pdf:
  - Dữ liệu thực hành lấy từ báo cáo PMP-5 (https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/4) và PMP-7 ([PR #6](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/6)).
  - Trang 7-9 (mục 4.1-4.5): cấu trúc dự án, `.env`, `compose.yaml`, `odoo.conf`, `.gitignore`.
  - Trang 19-20 (mục 9): kiến trúc addon và ORM.
  - Trang 37 (mục 14.2): Lab 1 – bàn giao repo, compose, ảnh/log chạy thành công.
  - Trang 38-39 (mục 14.3-14.5): tổ chức Git và tài liệu, rubric, Definition of Done.













