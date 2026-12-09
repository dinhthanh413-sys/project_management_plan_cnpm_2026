# Odoo 19 ERP — Software Engineering Project

Dự án học phần Công nghệ phần mềm (CNPM), sử dụng Odoo 19 Community và PostgreSQL 15 trên Docker Compose. Phạm vi nghiệp vụ chi tiết sẽ được thống nhất sau khi nghiên cứu cá nhân và họp nhóm.

## Quản lý dự án

- Jira: [Project Management Plan (PMP)](https://dinhthanh413.atlassian.net/jira/software/projects/PMP/boards/3)
- GitHub: quản lý phiên bản mã nguồn, cấu hình mẫu và tài liệu.
- Dự kiến 8 sprint; báo cáo kết quả và lập kế hoạch hằng tuần.
- Workflow: To Do → In Progress → In Review → Done; review không đạt thì quay lại In Progress.

## Cấu trúc repository

| Đường dẫn | Nội dung |
| --- | --- |
| `addons/` | Custom addon Odoo (không sửa trực tiếp core) |
| `docs/PMP/` | Kế hoạch và quản lý dự án |
| `docs/SRS/` | Đặc tả yêu cầu |
| `docs/SWD/` | Thiết kế kiến trúc, dữ liệu, giao diện |
| `docs/meetings/` | Biên bản họp |
| `docs/reports/` | Báo cáo tuần W1.md đến W8.md |
| `docs/testing/` | Kế hoạch, test case và kết quả kiểm thử |
| `CONTRIBUTING.md` | Quy trình đóng góp và review |

## Môi trường dự kiến

- Docker Desktop, Git, VS Code.
- Image `odoo:19.0` và `postgres:15`.
- Các file `compose.yaml`, `.env.example`, `config/odoo.conf.example` sẽ được bổ sung trong bài thực hành triển khai.
- Sau khi cấu hình được tạo và nghiệm thu, clone repo, tạo cấu hình local từ mẫu và chạy Docker Compose theo hướng dẫn triển khai.
- Không commit mật khẩu, token, database dump, filestore, dữ liệu thật hay thông tin sinh viên nhạy cảm.

## Trạng thái

Đang khởi tạo repository (PMP-4). Chưa có bản Odoo đã được build/run/test xác nhận trong repository này. Các thư mục tài liệu hiện là bộ khung, không phải tài liệu đã nghiệm thu.

Xem [quy định đóng góp](CONTRIBUTING.md) trước khi nhận task.
