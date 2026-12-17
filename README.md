
# Odoo 19 – Sign ERP – CNPM 2026

Dự án học phần Công nghệ phần mềm (CNPM), sử dụng Odoo 19 Community và PostgreSQL 15 trên Docker Compose. Phạm vi dự án là phân hệ Sign, gồm 5 luồng nghiệp vụ và 2 chức năng AI.

## Quản lý dự án

- Jira: [Project Management Plan (PMP)](https://dinhthanh413.atlassian.net/jira/software/projects/PMP/boards/3)
- GitHub: quản lý phiên bản mã nguồn, cấu hình mẫu và tài liệu.
- Dự kiến 8 Sprint; báo cáo kết quả và lập kế hoạch hằng tuần.
- Workflow: To Do → In Progress → In Review → Done; review không đạt thì quay lại In Progress.

## Cấu trúc repository

| Đường dẫn | Nội dung |
| --- | --- |
| `.github/` | PR Template và CI/CD |
| `custom_addons/erp_sign_student/` | Custom addon Odoo (dự kiến) |
| `config/` | Cấu hình mẫu Odoo (PMP-50) |
| `ai/` | Phát triển và kiểm thử AI (dự kiến) |
| `docs/PMP/` | Kế hoạch và quản lý dự án |
| `docs/SRS/` | Đặc tả yêu cầu phần mềm |
| `docs/SWD/` | Thiết kế phần mềm |
| `docs/testing/` | Kế hoạch và kết quả kiểm thử |
| `docs/individual/` | Báo cáo cá nhân |
| `docs/meetings/` | Biên bản họp |
| `docs/reports/` | Báo cáo tuần |
| `docs/references/` | Tài liệu tham chiếu được phép lưu (dự kiến) |
| `CONTRIBUTING.md` | Quy trình đóng góp và review |

## Môi trường dự kiến

- Docker Desktop, Git, VS Code.
- Image `odoo:19.0` và `postgres:15`.
- Các file `compose.yaml`, `.env.example`, `config/odoo.conf.example` sẽ được bổ sung tại PMP-50.
- Sau khi cấu hình được nghiệm thu, clone repository, tạo cấu hình local từ mẫu và chạy Docker Compose theo hướng dẫn triển khai.
- Không commit mật khẩu, token, database dump, filestore, dữ liệu thật hay thông tin sinh viên nhạy cảm.

## Trạng thái

Sprint 2 – Phân tích yêu cầu, khảo sát khả thi G0 và chuẩn hóa môi trường.

Chưa xác nhận build/run/test thành công từ repository dùng chung. Các thư mục dự kiến sẽ được bổ sung theo nhiệm vụ tương ứng.

Xem [quy định đóng góp](CONTRIBUTING.md) trước khi thực hiện nhiệm vụ.
