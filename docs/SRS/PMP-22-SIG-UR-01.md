# PMP-22 – SIG-UR-01 · Chuẩn bị hồ sơ và tuyến ký

| Thuộc tính | Giá trị |
|---|---|
| Dự án | CNPM 2026 · Sign trên Odoo 19 Community |
| Nhiệm vụ | [PMP-22](https://dinhthanh413.atlassian.net/browse/PMP-22) · Sprint 2 · hạn 28/12/2026 |
| Người phụ trách | Trần Đình Thành |
| Reviewer | Chờ nhóm xác nhận. Đề xuất Nguyễn Quốc Tuấn để đối chiếu PMP-33 |
| Phiên bản | v0.1 · 27/12/2026 · Draft |
| Phạm vi | Yêu cầu người dùng trước phát hành. Cấu hình PoC theo dự thảo PMP-56 v0.6 |
| Vị trí | `docs/SRS/PMP-22-SIG-UR-01.md` |

## 1. Nhu cầu và kết quả mong đợi

Là người khởi tạo, tôi muốn chọn tài liệu, xác định người ký, vai trò và thứ tự ký để chuẩn bị hồ sơ đúng quy trình.

Trước khi lưu, tôi cần thấy phiên bản tài liệu, người chịu trách nhiệm tại từng lượt, phần họ phải xác nhận và cách hệ thống xác minh họ. Khi có lỗi, tôi cần biết phải sửa trường nào, ở lượt nào. Khi mở lại bản nháp, tôi phải nhận ra đúng bản tài liệu mình đã chọn và biết rằng chưa có lời mời nào được gửi.

## 2. Tác nhân và ranh giới

- **Kích hoạt.** Người khởi tạo có tài liệu cần ký và yêu cầu tạo hồ sơ hoặc mở lại Draft thuộc quyền chỉnh sửa.
- **Điều kiện trước.** Người dùng có quyền trên hồ sơ và đúng phiên bản tài liệu trong phạm vi công ty. Hệ thống kiểm tra quyền ở máy chủ khi mở và trước lúc lưu.
- **Requester** tạo hoặc sửa bản nháp của mình. **Manager** chỉ sửa khi được phân công và có quyền trên tài liệu nguồn. **Signer** được khai báo cho từng lượt, chưa có quyền ký chỉ vì được thêm vào tuyến. **Administrator** quản lý cấu hình, không tự có quyền đọc hoặc ký thay.
- **Điều kiện sau khi thành công.** Hồ sơ ở trạng thái `Draft`, gắn với một phiên bản và checksum xác định. Mọi lượt đều chưa mở. Chưa gửi lời mời, sinh OTP hoặc ghi nhận quyết định ký.
- **Điểm bàn giao.** MF-02 kiểm tra điều kiện phát hành lại trên dữ liệu hiện hành. Xác minh và ký thực tế nằm ngoài UR-01. Sau phát hành, thay nội dung phải theo DEC-05, không chuyển chữ ký cũ sang bản mới.

## 3. Người khởi tạo thực hiện gì?

| Bước nguồn | Thao tác và thông tin cần thấy | Ràng buộc và phản hồi |
|---|---|---|
| S01 | Chọn đúng tài liệu, phiên bản và nhập mục đích ký. Kiểm tra lại tên và bản đã chọn. | Hệ thống xác định người tạo và tính checksum từ file ổn định. Nếu mất quyền hoặc file đang đổi, dừng và yêu cầu chọn lại bản được phép. |
| S02 | Thêm, bỏ hoặc sắp lại người ký. Gán vai trò và thứ tự cho từng lượt. | Cần ít nhất một lượt hợp lệ. PoC ký tuần tự. Nếu hai lượt cùng thứ tự hoặc thiếu vai trò, chỉ rõ các lượt cần sửa. AI không tự thêm người ký. |
| S03 | Đánh dấu vị trí hoặc phần cần xác nhận cho từng lượt. | Vị trí phải thuộc đúng tài liệu, phiên bản và người ký. Khi đổi file hoặc tuyến, kiểm tra lại liên kết và yêu cầu sửa vị trí mất hiệu lực. |
| S04 | Chọn Email hoặc SMS và kiểm tra địa chỉ nhận tương ứng. Xem cấu hình hạn trước khi lưu. | Thiếu địa chỉ email cho Email OTP hoặc số điện thoại cho SMS OTP thì yêu cầu bổ sung. Không tự đổi kênh. Chưa gửi mã tại đây. |
| S05 | Xem tổng hợp rồi lưu. Mở lại bản nháp để sửa trước phát hành. | Kiểm tra lại quyền, phiên bản, checksum, tuyến, vị trí, kênh và hạn. Nếu có lỗi, giữ nguyên bản hợp lệ đã lưu trước đó. |

**Dữ liệu và thời hạn.** Bản lưu thành công cần mục đích, tài liệu và phiên bản, người tạo, checksum, người ký, vai trò, thứ tự, vị trí xác nhận, kênh và liên hệ phù hợp, cấu hình hạn hợp lệ. Người dùng có thể để trống phần tùy chỉnh hạn nếu đã có cấu hình mặc định hợp lệ. Theo DEC-04, PoC mặc định 7 ngày cho lời mời và 30 ngày cho hồ sơ tính từ lúc phát hành. Hạn lời mời không vượt hạn hồ sơ. Hạn OTP được quản lý riêng. Nếu cấu hình thiếu cả giá trị nhập và mặc định hợp lệ, chỉ rõ lỗi trước khi lưu.

**Ví dụ.** Hồ sơ cần A ký trước B. Nếu cả hai đều được xếp lượt 1, người tạo phải sửa thứ tự. Sau khi chuyển B sang lượt 2 và kiểm tra lại các vị trí, người tạo lưu Draft. Dù mở lại hồ sơ sau hai ngày, thời hạn chưa bắt đầu và A vẫn chưa nhận được lời mời.

## 4. Tiêu chí nghiệm thu ở mức yêu cầu

Các dòng dưới đây là tình huống dự kiến để reviewer đối chiếu. SIG-AC-01 yêu cầu tuyến ký luôn gắn với một phiên bản và checksum xác định. Mã chi tiết lấy từ PMP-33, các mã 14–17 là đề xuất trong bản sửa v0.4.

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
| Gửi lại cùng thao tác lưu | Gửi hai lần cùng yêu cầu | Chỉ có một bản ghi và một bộ lượt ký tương ứng | 15 |
| Hai phiên cùng sửa | B lưu sau khi A đã lưu bản mới | B nhận thông báo xung đột, tải lại để đối chiếu. Không ghi đè A | 16 |
| Xem bản nháp | Xem trạng thái hồ sơ | Không hiển thị đã ký hoặc đã chứng thực | 17 |

## 5. Ma trận truy vết

Chuỗi nguồn là SIG-BR-01 → SIG-UR-01 → SIG-FR-01 → SIG-MF-01 → SIG-RQ-CORE-01 → SIG-AC-01. Số cuối trong bảng là hậu tố của mã tương ứng trong PMP-33 và PMP-56.

| MF-01 | FR-01 | G0-BRR | G0-DEC | AC-01 | Nội dung |
|---|---|---|---|---|---|
| S01 | 01, 02 | 01, 02, 03, 30 | 05, 08, 11 | 01–03, 06, 07 | Quyền, phiên bản và tính toàn vẹn |
| S02 | 03 | 04, 05, 40 | 02, 03, 08 | 04, 08, 10 | Người ký, vai trò và thứ tự |
| S03 | 04 | 04 | 03 | 11 | Phần xác nhận theo lượt |
| S04 | 05 | 06 | 01, 02, 04 | 12–14 | Kênh và thời hạn |
| S05 | 06 | 01–06, 30, 34 | 05, 08, 10 | 05, 06, 09, 15–17 | Lưu Draft an toàn và giới hạn tuyên bố |

AC-07 là ràng buộc sau phát hành. AC-08 giới hạn vai trò AI. Không yêu cầu chạy AI hay phát hành lời mời để nghiệm thu tài liệu này.

## 6. Chênh lệch và việc còn chờ

| Căn cứ | Chênh lệch với bản PMP-33 tại 60c66ee | Cách xử lý đề xuất |
|---|---|---|
| DEC-02/03/08 | Thiếu vai trò quản trị, liên hệ theo kênh và lựa chọn tuyến cụ thể | Dùng bốn vai trò, tuyến tuần tự và liên hệ theo kênh. Người ký nội bộ vẫn cần OTP khi ký ảnh |
| DEC-04 | EX-01-06 và AC-01-13 gộp trường hợp bỏ trống và nhập sai | Tách cấu hình mặc định hợp lệ khỏi dữ liệu sai. Chỉ tính hạn khi phát hành |
| Góp ý lưu đồng thời và BRR-34 | Chưa có ca lưu lặp, sửa đồng thời và kiểm tra cách thể hiện trạng thái | Đề xuất AC-15 đến 17 trong bản sửa. Nhóm duyệt mã trước khi tổng hợp PMP-51 |

PMP-56 v0.6 là phương án thiết kế PoC đang được review. Chưa có xác nhận chính thức cho triển khai nghiệp vụ, nhà cung cấp SMS hoặc hiệu lực pháp lý. Cần xác minh khả năng gửi thực tế bằng thử nghiệm riêng. Không suy ra G0 Passed từ việc duyệt UR-01.

## 7. Nguồn và lịch sử

- Bộ đề Odoo/Sign/REQUIREMENTS.md, mục 3–6 và 12.
- [PMP-17 v0.3](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/40) · [PMP-33](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/19) · [PMP-56 v0.6](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20).
- [Góp ý của Tuấn](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/19#issuecomment-8061106888) và [ranh giới MF-02](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/21).

| Phiên bản | Ngày | Thay đổi | Tình trạng |
|---|---|---|---|
| v0.1 | 27/12/2026 | Tách nhu cầu người khởi tạo từ PMP-33, bổ sung điều kiện nghiệm thu, truy vết và chênh lệch chính sách | Dự thảo, chưa nghiệm thu hoặc kiểm thử Odoo |

