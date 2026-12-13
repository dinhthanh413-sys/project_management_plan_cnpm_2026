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

