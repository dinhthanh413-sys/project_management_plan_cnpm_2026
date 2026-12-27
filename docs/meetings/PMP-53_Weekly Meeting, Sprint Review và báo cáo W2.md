# BIÊN BẢN HỌP -- WEEKLY MEETING & SPRINT REVIEW

## CNPM 2026 -- ODOO ERP / SIGN

**Ngày họp:** 24/12/2026\
**Hình thức:** Google Meet\
**Chủ trì và trình bày:** Trần Đình Thành -- Trưởng nhóm\
**Thành viên tham gia:** Trần Đình Thành, Nguyễn Quốc Tuấn, Nguyễn Huỳnh Thiên Phúc
------------------------------------------------------------------------

## 1. Mục tiêu cuộc họp

Cuộc họp nhằm tổng kết tình hình thực hiện công việc, cập nhật tiến độ
dự án CNPM 2026 -- Odoo ERP, giúp các thành viên nắm lại kiến trúc tổng
thể và mối liên hệ giữa các nhóm nhiệm vụ PMP, đồng thời định hướng kế
hoạch triển khai trong Sprint 3.

Các nội dung chính được trình bày:

-   Công việc đã thực hiện, tiến độ và nhiệm vụ còn tồn đọng.
-   Kiến trúc tổng thể và định hướng phát triển phân hệ Odoo Sign.
-   Mối liên hệ giữa Business Rules, User Requirements, SRS, Software
    Design, Programming và Testing.
-   Cách phối hợp, bàn giao giữa ba luồng nghiệp vụ.
-   Định hướng Sprint 3, tập trung rà soát điều kiện và xác định trạng
    thái Gate G0.

## 2. Báo cáo tiến độ và tình hình công việc

Trưởng nhóm đã trình bày tình hình thực hiện các nhiệm vụ PMP, tiến độ
công việc và định hướng tiếp theo của nhóm.

Nội dung báo cáo tập trung vào:

-   Các nhiệm vụ đã hoàn thành và minh chứng tương ứng.
-   Các nhiệm vụ đang ở trạng thái In Review, cần tiếp tục rà soát và
    hoàn thiện theo feedback.
-   Các nhiệm vụ đang thực hiện và nội dung còn tồn đọng.
-   Các nhiệm vụ chưa triển khai, cần được sắp xếp theo mức độ ưu tiên
    và quan hệ phụ thuộc.
-   Trách nhiệm của từng thành viên đối với các nhiệm vụ được giao.

Nhóm cần phân biệt rõ trạng thái công việc trên Jira. In Review chưa
đồng nghĩa với Done; chỉ nghiệm thu khi nhiệm vụ đáp ứng yêu cầu và có
sản phẩm, minh chứng phù hợp.

## 3. Kiến trúc và định hướng sản phẩm

### 3.1. Định hướng sản phẩm

Nhóm không xây dựng lại toàn bộ hệ thống ERP mà phát triển phân hệ quản
lý quy trình ký tài liệu (Sign) mở rộng trên nền tảng Odoo 19 Community.

Odoo cung cấp nền tảng ERP, hệ thống người dùng, ORM, giao diện và cơ
chế mở rộng. Nhóm tập trung phân tích, thiết kế và kiểm chứng các nghiệp
vụ quản lý hồ sơ, tuyến ký, người ký, chứng cứ và chức năng hỗ trợ AI.

### 3.2. Kiến trúc ba tầng

Hệ thống được định hướng theo kiến trúc ba tầng:

1.  **Presentation Layer:** Trình duyệt web, nơi người dùng tương tác
    với hệ thống.
2.  **Application Layer:** Odoo Server, xử lý nghiệp vụ bằng Python, ORM
    và XML Views.
3.  **Data Layer:** PostgreSQL, quản lý dữ liệu quan hệ của hệ thống.

Docker Compose được sử dụng để triển khai và điều phối các dịch vụ Odoo
và PostgreSQL. Filestore được sử dụng để lưu trữ tệp đính kèm theo cơ
chế của Odoo.

### 3.3. Các thành phần kỹ thuật

-   **Python:** Xây dựng model và xử lý logic nghiệp vụ.
-   **ORM:** Ánh xạ đối tượng Python với dữ liệu PostgreSQL.
-   **XML:** Khai báo giao diện, menu, form, list và các thành phần hiển
    thị.
-   **Manifest:** Khai báo thông tin, phụ thuộc và dữ liệu của addon.
-   **Security:** Quản lý ACL và Record Rules.
-   **PostgreSQL:** Lưu trữ dữ liệu.
-   **Docker Compose:** Chuẩn hóa và điều phối môi trường triển khai.

Thiết kế, code, cơ sở dữ liệu và kết quả demo phải nhất quán với nhau.

## 4. Định hướng tổ chức công việc theo Main Flow

Trưởng nhóm đã trình bày đề xuất phân chia trách nhiệm theo ba luồng
nghiệp vụ chính. Mục tiêu là giúp mỗi thành viên hiểu và theo sát một
phần chức năng xuyên suốt từ phân tích yêu cầu đến thiết kế, lập trình
và kiểm thử.

### 4.1. MF-A -- Chuẩn bị hồ sơ và phát hành lời mời

**Thành viên phụ trách theo đề xuất:** Trần Đình Thành.

Phạm vi nghiệp vụ:

-   Chuẩn bị hồ sơ ký.
-   Tải tài liệu và nhập thông tin.
-   Lựa chọn người ký và thiết lập tuyến ký.
-   Phát hành lời mời ký.
-   Kiểm tra các điều kiện trước khi phát hành.

PMP liên quan: PMP-22, PMP-23, PMP-33, PMP-34; phối hợp các nhiệm vụ
PMP-41 đến PMP-44.

### 4.2. MF-B -- Xem, xác minh và quyết định ký

**Thành viên phụ trách theo đề xuất:** Nguyễn Quốc Tuấn.

Phạm vi nghiệp vụ:

-   Người ký tiếp nhận và xem tài liệu.
-   Xác minh người ký.
-   Kiểm tra quyền và thứ tự ký.
-   Thực hiện quyết định ký hoặc từ chối.
-   Xử lý ngoại lệ và hoàn tất tuyến ký.

PMP liên quan: PMP-24, PMP-25, PMP-26, PMP-35, PMP-36, PMP-37; phối hợp
PMP-30 và PMP-42 đến PMP-46.

### 4.3. MF-C -- AI hỗ trợ kiểm tra hợp đồng

**Thành viên phụ trách theo đề xuất:** Nguyễn Thiên Phúc.

Phạm vi nghiệp vụ:

-   Khảo sát và đánh giá nguồn dữ liệu.
-   AI trích xuất thông tin hợp đồng.
-   AI so sánh và phát hiện sai khác điều khoản.
-   Đánh giá kết quả và độ tin cậy.
-   Người dùng kiểm tra, xác nhận kết quả AI.

PMP liên quan: PMP-27, PMP-28, PMP-38, PMP-39, PMP-47, PMP-48, PMP-49;
phối hợp PMP-32 và PMP-52.

**Lưu ý:** Đây là định hướng tổ chức trách nhiệm theo luồng nghiệp vụ
được trình bày trong tài liệu thảo luận. Không tự động xem đây là thay
đổi Assignee chính thức trên Jira. Việc điều chỉnh phân công cần được
nhóm thống nhất và cập nhật riêng.

## 5. Cách tiếp cận phân tích và thiết kế phần mềm

### 5.1. Software Requirements

SRS cần xác định:

-   Các tác nhân tương tác với hệ thống.
-   Ranh giới hệ thống và các dịch vụ bên ngoài.
-   Use Case tổng quan và Use Case chi tiết.
-   Main Flow, Alternative Flow và Exception Flow.
-   Functional Requirements và Non-functional Requirements.
-   Acceptance Criteria.

Các tác nhân cần xem xét gồm người tạo hồ sơ, người ký, reviewer nghiệp
vụ, quản trị viên và các dịch vụ bên ngoài nếu thực sự được tích hợp.

### 5.2. Software Design

Thiết kế phải xuất phát từ yêu cầu đã phân tích, bao gồm:

-   Kiến trúc hệ thống.
-   ERD và Data Dictionary.
-   Các model và trường dữ liệu.
-   Primary Key và Foreign Key.
-   Quan hệ 1--1, 1--N và N--N.
-   Quy tắc trạng thái và quan hệ giữa các thực thể.
-   Thiết kế giao diện và phân quyền.

### 5.3. Software Programming và Testing

Phần lập trình phải triển khai theo thiết kế đã thống nhất.

Kiểm thử phải đối chiếu với yêu cầu và Acceptance Criteria, bao gồm kiểm
thử nghiệp vụ, thứ tự ký, phân quyền, tính toàn vẹn dữ liệu, xử lý ngoại
lệ và tích hợp AI.

Nhóm cần duy trì truy vết từ yêu cầu đến thiết kế, code, Pull Request và
Test Case để bảo đảm tính nhất quán.

## 6. Định hướng xác định Gate G0 trong Sprint 3

Đây là trọng tâm định hướng công việc tiếp theo được trưởng nhóm trình
bày trong cuộc họp.

Nhóm định hướng Sprint 3 tập trung rà soát điều kiện, chính sách nghiệp
vụ và mức độ sẵn sàng của Gate G0 trước khi mở rộng phạm vi triển khai.

### 6.1. Rà soát chính sách nghiệp vụ

-   Kiểm tra Business Rules Register (BRR).
-   Rà soát Decision Log (DEC).
-   Phân biệt nội dung đã được mô tả, nội dung đã được xác nhận và nội
    dung còn Pending.
-   Làm rõ căn cứ và thẩm quyền xác nhận từng chính sách.

### 6.2. Rà soát tính khả thi kỹ thuật

-   Đối chiếu yêu cầu với khả năng Odoo 19 Community thông qua Fit-Gap.
-   Rà soát kết quả các PoC liên quan.
-   Kiểm tra khả năng xây dựng addon và workflow ký.
-   Đánh giá nguồn dữ liệu, tài nguyên, chi phí và khả năng tích hợp AI.

### 6.3. Xác định điều kiện Go/No-Go

-   Xây dựng và đối chiếu checklist G0.
-   Tổng hợp minh chứng cho từng điều kiện.
-   Xác định rủi ro và phụ thuộc còn tồn tại.
-   Đề xuất phương án tiếp tục, giới hạn phạm vi hoặc tạm hoãn các chức
    năng chưa đủ điều kiện.

Việc hoàn thành tài liệu, merge Pull Request hoặc thống nhất nội bộ
không tự động đồng nghĩa Gate G0 đã Passed. Trạng thái G0 cần được đánh
giá dựa trên điều kiện, minh chứng và thẩm quyền xác nhận phù hợp.

## 7. Định hướng kế hoạch Sprint 3

Các hướng công việc trọng tâm được trình bày như sau:

  -----------------------------------------------------------------------
  Thành viên                          Định hướng công việc
  ----------------------------------- -----------------------------------
  Trần Đình Thành                     Tiếp tục rà soát BRR, DEC, Pending
                                      và checklist G0; hoàn thiện yêu cầu
                                      nghiệp vụ, SRS/RTM và phối hợp
                                      thống nhất Main Flow.

  Nguyễn Quốc Tuấn                    Tiếp tục hoàn thiện các nội dung kỹ
                                      thuật Odoo, addon, model, workflow,
                                      phân quyền và rà soát thiết kế dữ
                                      liệu dùng chung.

  Nguyễn Huỳnh Thiên Phúc                   Tiếp tục đánh giá dữ liệu AI, tài
                                      nguyên, khả năng tích hợp, tiêu chí
                                      đánh giá và kết quả kiểm thử PoC.
  -----------------------------------------------------------------------

Các công việc phối hợp chung:

1.  Rà soát các nhiệm vụ còn In Review và hoàn thiện theo feedback.
2.  Thống nhất các luồng nghiệp vụ và điểm bàn giao giữa ba Main Flow.
3.  Kiểm tra sự nhất quán giữa SRS, thiết kế, model và yêu cầu kiểm thử.
4.  Tổng hợp các nội dung còn Pending và rủi ro ảnh hưởng đến G0.
5.  Hoàn thiện minh chứng và căn cứ phục vụ đánh giá Gate G0.
6.  Tiếp tục cập nhật tiến độ, kết quả và vấn đề phát sinh trên Jira và
    GitHub.

Các nhiệm vụ cụ thể, Assignee, deadline và Sprint cần được đối chiếu,
cập nhật trên Jira sau khi nhóm thống nhất; biên bản này không thay thế
việc cập nhật issue.

## 8. Kết luận

Trưởng nhóm đã trình bày tình hình thực hiện công việc, kiến trúc tổng
thể của sản phẩm Odoo Sign, định hướng phân chia trách nhiệm theo Main
Flow và mối liên hệ giữa các nhóm nhiệm vụ trong dự án.

Các thành viên được định hướng nắm rõ hơn vai trò của từng thành phần
trong kiến trúc hệ thống, cách các luồng nghiệp vụ liên kết với nhau và
trách nhiệm phối hợp từ phân tích yêu cầu đến thiết kế, lập trình và
kiểm thử.

Trong Sprint 3, nhóm định hướng ưu tiên rà soát điều kiện và xác định
trạng thái Gate G0, đồng thời tiếp tục hoàn thiện các nhiệm vụ còn tồn
đọng và bảo đảm tính nhất quán của sản phẩm.



