# Quy định đóng góp (Git Guideline)

Bản đề xuất để thống nhất tại Kickoff. Mỗi thành viên sử dụng tài khoản GitHub và thông tin tác giả Git của chính mình; không làm thay hoặc ghi nhận đóng góp không đúng thực tế. Nếu dùng AI hỗ trợ, ghi rõ trong PR hoặc tài liệu liên quan và tự kiểm tra kết quả.

## 1. Quản lý task trên Jira

Mỗi task cần có Summary, Description, Reporter, Assignee, Start date, Due date, Original estimate, Sprint và tiêu chí nghiệm thu. Chia công việc lớn thành task/subtask có thể thực hiện trong khoảng 1–2 ngày. Reporter làm rõ yêu cầu; Assignee chịu trách nhiệm thực hiện, báo cáo trở ngại và cung cấp minh chứng.

## 2. Branch và commit

- Nhánh `main` chứa kết quả đã nghiệm thu. Không push trực tiếp vào main; không force-push nhánh dùng chung.
- Tạo branch từ main mới nhất theo mã task, ví dụ `PMP-12-setup-odoo`.
- Commit nhỏ, rõ nội dung, đúng thời điểm; ví dụ `PMP-12: Configure Docker Compose`.
- Không đưa nhiều task không liên quan vào cùng commit.
- Tài liệu Markdown/LaTeX và test cũng được quản lý bằng Git.

Ví dụ thao tác local (thay PMP-12 bằng mã task được giao):

```bash
git switch main
git pull --ff-only origin main
git switch -c PMP-12-setup-odoo
# Chỉnh sửa và kiểm tra file trước khi stage.
git status
git add compose.yaml
git diff --cached
git commit -m "PMP-12: Configure Docker Compose"
git push -u origin PMP-12-setup-odoo
```

## 3. Pull request và workflow

| Trạng thái Jira | Điều kiện |
| --- | --- |
| To Do | Task đã được xác định và giao |
| In Progress | Assignee bắt đầu thực hiện |
| In Review | Có PR/link commit, sản phẩm và minh chứng kiểm tra phù hợp |
| Done | Reviewer xác nhận đạt tiêu chí; thay đổi được tích hợp nếu cần |

Review không đạt: ghi rõ vấn đề và chuyển lại In Progress. Không tự chuyển Done trước khi nghiệm thu.

PR sử dụng tiêu đề có mã task, ví dụ `[PMP-12] Configure Docker Compose`. Nội dung PR nêu mục tiêu, thay đổi, cách kiểm tra, kết quả thực tế, hạn chế và link Jira. Đề nghị một thành viên khác review. Nếu chưa tích hợp Jira-GitHub tự động, dán link PR/commit vào task Jira.


### 3.1. Quy định mô tả Pull Request

- Sử dụng mẫu `.github/pull_request_template.md`.
- Ghi rõ mã Jira, Sprint, người thực hiện và deadline.
- Liệt kê các công việc đã thực hiện và sản phẩm bàn giao.
- Nếu nhiều thành viên cùng thực hiện, ghi rõ đóng góp của từng người.
- Cung cấp kết quả kiểm tra và minh chứng thực tế.
- Ghi rõ hạn chế và nguyên nhân trễ hạn nếu có.
- PR thiếu thông tin hoặc minh chứng cần được bổ sung trước khi nghiệm thu.

### 3.2. Quy trình chỉnh sửa sau Review

- Reviewer ghi rõ nội dung đạt và chưa đạt.
- Assignee sửa trên branch hiện tại.
- Commit chỉnh sửa phải có mã nhiệm vụ.
- Cập nhật nội dung đã sửa trong Description của PR hoặc comment.
- Chuyển lại In Review và yêu cầu nghiệm thu.
- Chỉ Merge khi được Approve và đáp ứng tiêu chí nghiệm thu.

### 3.3. Quy định Commit Message

- Mỗi commit phải có mã nhiệm vụ Jira.
- Mô tả cụ thể nội dung thêm, sửa hoặc xóa.
- Không sử dụng các mô tả chung chung như Update, Fix, Done.
- Một commit chỉ tập trung vào các thay đổi có liên quan.
- Thành viên phải giải thích được nội dung commit của mình.
- Sử dụng Extended description khi thay đổi phức tạp.

Cú pháp: PMP-XX: <Nội dung thay đổi>

Ví dụ:
- PMP-16: Add pull request template
- PMP-16: Update pull request guidelines

## 4. Kiểm soát chất lượng

- Task tài liệu: kiểm tra nội dung, thuật ngữ, đường dẫn, khả năng truy xuất yêu cầu.
- Task code/cấu hình: kiểm tra cú pháp, cài đặt/build khi phù hợp, chạy được và test liên quan; đính kèm log hoặc demo đã loại bỏ thông tin nhạy cảm.
- CI nên kiểm tra Python/XML, cài addon trên DB sạch và chạy test Odoo khi môi trường CI được thiết lập. Không báo pass nếu chưa chạy.
- Mỗi yêu cầu cần mã định danh để truy xuất từ SRS đến thiết kế, mã nguồn và test case.

## 5. Dữ liệu và bảo mật


### 5.1. Các file và thư mục nên commit

- `compose.yaml`: Cấu hình Docker Compose.
- `.env.example`: File biến môi trường mẫu.
- `.gitignore`: Quy định loại trừ file.
- `config/odoo.conf.example`: Cấu hình Odoo mẫu.
- `addons/`: Mã nguồn custom addons.
- Tài liệu dự án, test và dữ liệu demo giả lập.

### 5.2. Các file và dữ liệu không được commit

- `.env`: Biến môi trường chứa thông tin nhạy cảm.
- `config/odoo.conf` chứa mật khẩu.
- Mật khẩu, token và API Key.
- Database dump.
- `filestore/`.
- `backups/`.
- Thông tin cá nhân và dữ liệu doanh nghiệp thật.

Repository hiện công khai; kiểm tra kỹ nội dung
trước khi push.

.gitignore không loại bỏ bí mật đã được Git
theo dõi. Nếu phát hiện lộ bí mật, báo Leader
và thay đổi thông tin xác thực.

## 6. Báo cáo và họp

Daily Meeting: cập nhật công việc đã làm, dự kiến làm và trở ngại. Weekly Meeting: demo, đối chiếu kế hoạch với thực tế, đánh giá thành viên, ghi nhận tồn đọng/backlog và lập kế hoạch tuần sau. Leader tổng hợp W1.md đến W8.md; chỉ tính hoàn thành khi task đã được nghiệm thu, không đánh giá đóng góp chỉ bằng số commit.
- GitHub: quản lý mã nguồn, tài liệu kỹ thuật và báo cáo cá nhân Markdown tại `docs/individual/`.
- Jira: quản lý nhiệm vụ, tiến độ, deadline và liên kết minh chứng nghiệm thu.


Lịch và phân công cụ thể sẽ được nhóm thống nhất trong PMP.
