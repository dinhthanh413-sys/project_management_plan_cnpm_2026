# PMP-22 – SIG-UR-01 · Chuẩn bị hồ sơ và tuyến ký

| Thuộc tính | Giá trị |
|---|---|
| Dự án | CNPM 2026 · Sign trên Odoo 19 Community |
| Nhiệm vụ | [PMP-22](https://dinhthanh413.atlassian.net/browse/PMP-22) · Sprint 2 · hạn 28/12/2026 |
| Người phụ trách | Trần Đình Thành |
| Reviewer | Chờ nhóm xác nhận. Đề xuất Nguyễn Quốc Tuấn để đối chiếu PMP-33 |
| Phiên bản | v0.2 · 01/01/2027 · Revised for Review |
| Phạm vi | Yêu cầu người dùng trước phát hành. Baseline [PMP-56 đã merge 30/12/2026, commit 9297bb8](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md) |
| Vị trí | `docs/SRS/PMP-22-SIG-UR-01.md` |

## 1. Nhu cầu và kết quả mong đợi

Là người khởi tạo, tôi muốn chọn tài liệu, xác định người ký, vai trò và thứ tự ký để chuẩn bị hồ sơ đúng quy trình.

Trước khi lưu, tôi cần thấy phiên bản tài liệu, người chịu trách nhiệm tại từng lượt, phần họ phải xác nhận và cách hệ thống xác minh họ. Khi có lỗi, tôi cần biết phải sửa trường nào, ở lượt nào. Khi mở lại bản nháp, tôi phải nhận ra đúng bản tài liệu mình đã chọn và biết rằng chưa có lời mời nào được gửi.

## 2. Tác nhân và ranh giới

- **Kích hoạt.** Người khởi tạo có tài liệu cần ký và yêu cầu tạo hồ sơ hoặc mở lại Draft thuộc quyền chỉnh sửa.
- **Điều kiện trước.** Người dùng có quyền trên hồ sơ và đúng phiên bản tài liệu trong phạm vi công ty. Hệ thống kiểm tra quyền ở máy chủ khi mở và trước lúc lưu.
- **Requester** tạo hoặc sửa bản nháp của mình. **Manager** chỉ sửa khi được phân công và có quyền trên tài liệu nguồn. **Signer** được khai báo cho từng lượt, chưa có quyền ký chỉ vì được thêm vào tuyến. **Administrator** quản lý cấu hình, không tự có quyền đọc hoặc ký thay.
- **Điều kiện sau khi thành công.** Hồ sơ ở trạng thái `Draft`, gắn với một phiên bản và SHA-256 của file gốc xác định. Mọi lượt đều chưa mở. Chưa gửi lời mời, sinh OTP hoặc ghi nhận quyết định ký.
- **Điểm bàn giao.** MF-02 kiểm tra lại điều kiện phát hành trên dữ liệu hiện hành; MF-01 không mở lượt hoặc gửi lời mời. Xác minh và ký thực tế ngoài UR-01. Sau phát hành, không sửa file gốc hoặc tuyến; nếu cần đổi nội dung, thu hồi hồ sơ còn hiệu lực theo DEC-06, tạo phiên bản mới và hồ sơ thay thế liên kết bản gốc theo DEC-05, thiết lập lại tuyến; không chuyển chữ ký hoặc dùng chứng cứ cũ xác nhận bản mới.

## 3. Người khởi tạo thực hiện gì?

| Bước nguồn | Thao tác và thông tin cần thấy | Ràng buộc và phản hồi |
|---|---|---|
| S01 | Chọn đúng tài liệu, phiên bản và nhập mục đích ký. Kiểm tra lại tên và bản đã chọn. | Hệ thống xác định người tạo và tính SHA-256 từ file gốc ổn định. Nếu mất quyền hoặc file đang đổi, dừng và yêu cầu chọn lại bản được phép. |
| S02 | Thêm, bỏ hoặc sắp lại người ký. Gán vai trò và thứ tự cho từng lượt. | Cần ít nhất một lượt hợp lệ. PoC chỉ ký tuần tự, không ký song song hoặc tuyến kết hợp. Nếu hai lượt cùng thứ tự hoặc thiếu vai trò, chỉ rõ các lượt cần sửa. AI không tự thêm người ký. |
| S03 | Đánh dấu vị trí hoặc phần cần xác nhận và các trường bắt buộc cho từng lượt. | Vị trí phải thuộc đúng tài liệu, phiên bản và lượt ký. Khi đổi file hoặc tuyến, kiểm tra lại liên kết và yêu cầu sửa vị trí mất hiệu lực. |
| S04 | Chọn Email hoặc SMS theo từng người ký và kiểm tra địa chỉ nhận tương ứng. Xem cấu hình hạn trước khi lưu. | Thiếu địa chỉ email cho Email OTP hoặc số điện thoại cho SMS OTP thì yêu cầu bổ sung. Không tự đổi kênh. Chưa gửi mã tại đây. |
| S05 | Xem tổng hợp rồi lưu. Mở lại bản nháp để sửa trước phát hành. | Kiểm tra lại quyền, phiên bản, checksum, tuyến, vị trí, kênh và hạn. Nếu có lỗi, giữ nguyên bản hợp lệ đã lưu trước đó. |

**Dữ liệu và thời hạn.** Bản lưu thành công cần mục đích, tài liệu và phiên bản, người tạo, checksum, người ký, vai trò, thứ tự, vị trí xác nhận, kênh và liên hệ phù hợp, cấu hình hạn hợp lệ. Người dùng có thể để trống phần tùy chỉnh hạn nếu đã có cấu hình mặc định hợp lệ. Theo DEC-04, PoC mặc định 7 ngày kể từ phát hành lời mời và 30 ngày kể từ phát hành hồ sơ; các giá trị có thể cấu hình. Hạn lời mời không vượt hạn hồ sơ. Hạn OTP được quản lý riêng tại MF-02/03. Chỉ cấu hình kênh ở MF-01, không chứng minh tích hợp; chỉ trình diễn giao dịch thật khi kênh tương ứng đã kiểm thử thành công và có minh chứng. Nếu cấu hình thiếu cả giá trị nhập và mặc định hợp lệ, chỉ rõ lỗi trước khi lưu. Không tự thay giá trị tùy chỉnh sai bằng mặc định.

**Ràng buộc chung.** Máy chủ mặc định từ chối khi không đủ quyền, kể cả URL/API, tải file, export và tác vụ nền. Khi tính năng Sign hoặc phân hệ phụ thuộc bị tắt, chặn thao tác mới bị ảnh hưởng, giữ trạng thái có thể truy vết (BRR-35, DEC-11). Kiểm tra và lưu Draft không được tuyên bố đã ký hay chứng thực.

**Ví dụ.** Hồ sơ cần A ký trước B. Nếu cả hai đều được xếp lượt 1, người tạo phải sửa thứ tự. Sau khi chuyển B sang lượt 2 và kiểm tra lại các vị trí, người tạo lưu Draft. Dù mở lại hồ sơ sau hai ngày, thời hạn chưa bắt đầu và A vẫn chưa nhận được lời mời.

## 4. Tiêu chí nghiệm thu ở mức yêu cầu

Các dòng dưới đây là tình huống dự kiến để reviewer đối chiếu. SIG-AC-01 yêu cầu tuyến ký luôn gắn với một phiên bản và checksum xác định. Mã chi tiết lấy từ PMP-33, các mã 14–17 là đề xuất đang chờ nhóm/reviewer xác nhận. Không coi là AC đã nghiệm thu hoặc tạo mã mới.

| Tình huống | Thao tác | Kết quả cần quan sát | AC-01 |
|---|---|---|---|
| Hồ sơ đủ thông tin | Lưu rồi mở lại | Đúng phiên bản, checksum, tuyến và vị trí. Trạng thái Draft, không gửi lời mời | 01, 05, 06 |
| Mất quyền hoặc file đổi sau khi chọn | Lưu | Từ chối ghi bản sai. Yêu cầu chọn lại bản ổn định nếu còn quyền | 02, 03 |
| Thiếu người ký hoặc người ký không hợp lệ | Lưu | Báo thiếu hoặc chỉ rõ người cần sửa. Không tạo bản Draft hợp lệ mới | 04, 09 |
| Vai trò trống hoặc thứ tự trùng | Kiểm tra tuyến | Chỉ rõ lượt lỗi. Không tự sắp thứ tự thay người tạo | 10 |
| Vị trí ngoài trang hoặc mất liên kết sau đổi tuyến | Lưu | Yêu cầu gán lại trên đúng phiên bản và đúng lượt | 11 |
| Sai kênh hoặc thiếu liên hệ | Lưu | Báo lỗi theo kênh. Không tự chuyển từ SMS sang Email | 12 |
| Nhập hạn sai hoặc hạn lời mời dài hơn hạn hồ sơ | Lưu | Báo lỗi cấu hình. Không ghi đè bằng mặc định để che lỗi | 13 |
| Không nhập hạn riêng, có cấu hình mặc định | Lưu Draft | Hiển thị cấu hình 7/30 ngày, chưa tính ngày hết hạn thực tế | 14 |
| Gửi lại cùng thao tác lưu | Gửi hai lần cùng yêu cầu | Chỉ có một bản ghi và một bộ lượt ký tương ứng; cùng định danh yêu cầu nhưng khác nội dung báo xung đột, không ghi đè | 15 |
| Hai phiên cùng sửa | B lưu sau khi A đã lưu bản mới | B nhận thông báo xung đột, tải lại để đối chiếu. Không ghi đè A | 16 |
| Xem bản nháp | Xem trạng thái hồ sơ | Không hiển thị đã ký hoặc đã chứng thực | 17 |

## 5. Ma trận truy vết

Chuỗi nguồn là SIG-BR-01 → SIG-UR-01 → SIG-FR-01 → SIG-MF-01 → SIG-RQ-CORE-01 → SIG-AC-01. Số cuối trong bảng là hậu tố của mã tương ứng trong PMP-33 và PMP-56. AC-14–17 vẫn là đề xuất.

| MF-01 | FR-01 | G0-BRR | G0-DEC | AC-01 | Nội dung |
|---|---|---|---|---|---|
| S01 | 01, 02 | 01, 02, 03, 30 | 05, 08, 11 | 01–03, 06, 07 | Quyền, phiên bản và tính toàn vẹn |
| S02 | 03 | 04, 05, 40 | 02, 03, 08 | 04, 08, 10 | Người ký, vai trò và thứ tự |
| S03 | 04 | 04 | 03 | 11 | Phần xác nhận theo lượt |
| S04 | 05 | 06 | 01, 02, 04 | 12–14 | Kênh và thời hạn |
| S05 | 06 | 01–06, 30, 34 | 05, 08, 09, 10 | 05, 06, 09, 15–17 | Lưu Draft an toàn và giới hạn tuyên bố |

AC-07 là ràng buộc sau phát hành. AC-08 giới hạn vai trò AI. Không yêu cầu chạy AI hay phát hành lời mời để nghiệm thu tài liệu này.

## 6. Đối chiếu baseline và nội dung còn chờ

| Căn cứ | Phạm vi áp dụng | Việc còn chờ |
|---|---|---|
| DEC-01/02/03/08 | Ký tuần tự, bốn vai trò và kênh xác minh theo từng người. Nội bộ đăng nhập đúng quyền, lượt và phiên bản để xem; OTP khi ký. Người ngoài cần lời mời hợp lệ và OTP trước khi xem. | MF-02/03 chịu trách nhiệm xác minh và quyết định; không triển khai trong UR-01. |
| DEC-04 | Hạn lời mời 7 ngày từ phát hành lời mời, hồ sơ 30 ngày từ phát hành hồ sơ; hạn lời mời không vượt hạn hồ sơ; chưa tính hạn khi Draft. | Giá trị tùy chỉnh phải hợp lệ. Không cấu hình thêm chính sách ngoài baseline. |
| DEC-05/06 | Chặn thay đổi file gốc và tuyến sau phát hành; đổi nội dung tạo phiên bản mới và hồ sơ thay thế liên kết bản gốc. | Hủy nháp, thu hồi và cấp lại thuộc luồng tương ứng. |
| DEC-09; BRR-34 | Lưu lặp không nhân đôi; sửa đồng thời không ghi đè; không tuyên bố đã ký/chứng thực. | AC-14–17 đang đề xuất trong PMP-33, cần xác nhận trước tổng hợp PMP-51. |
| DEC-11; BRR-35 | Chặn thao tác mới bị ảnh hưởng khi tính năng hoặc phân hệ phụ thuộc bị tắt. | Chi tiết xử lý tích hợp và kiểm thử thuộc nhiệm vụ liên quan. |

PMP-56 đã merge vào main là baseline thống nhất nội bộ nhóm cho phân tích và thiết kế PoC, chưa thay thế phê duyệt chính thức của chủ nghiệp vụ. Sign Core: Go cho phân tích và thiết kế PoC; AI-01/02: Conditional Go cho thiết kế và chuẩn bị dữ liệu, No-Go cho huấn luyện khi chưa đủ điều kiện. Triển khai nghiệp vụ chính thức chờ xác nhận. Các đề xuất về phiên xem, bộ đếm OTP và khóa vẫn Pending, ngoài UR-01. Gate G0 chưa Passed; chưa có minh chứng runtime hoặc xác nhận pháp lý.

## 7. Nguồn và lịch sử

- Bộ đề Odoo/Sign/REQUIREMENTS.md, mục 3–6 và 12.
- [PMP-17 v0.4, commit f500fb4](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/f500fb477d082436eee5b1b82947cd0312c478c3/docs/SRS/PMP-17-SIG-BR-01.md) · [PR #40](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/40) đang mở, chưa nghiệm thu; [PMP-33 – PR #19](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/19) đang review; [PMP-56 đã merge PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md).
- [Góp ý của Tuấn](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/19#issuecomment-8061106888) và [ranh giới MF-02](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/21).

| Phiên bản | Ngày | Thay đổi | Tình trạng |
|---|---|---|---|
| v0.1 | 27/12/2026 | Tách nhu cầu người khởi tạo từ PMP-33, bổ sung điều kiện nghiệm thu, truy vết và chênh lệch chính sách | Dự thảo, chưa nghiệm thu hoặc kiểm thử Odoo |
| v0.2 | 01/01/2027 | Đồng bộ PMP-17 v0.4, baseline PMP-56 đã merge, SHA-256, phạm vi quyền, thời hạn, điều kiện thay đổi hồ sơ và AC đề xuất; giữ phạm vi UR-01 | Revised for Review |


