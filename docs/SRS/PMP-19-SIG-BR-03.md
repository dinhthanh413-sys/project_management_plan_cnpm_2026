# PMP-19 – SIG-BR-03: Toàn vẹn tài liệu và truy vết chứng cứ ký

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Jira | [PMP-19](https://dinhthanh413.atlassian.net/browse/PMP-19) |
| Sprint | Sprint 2 |
| Owner / Assignee | Trần Đình Thành |
| Reviewer | Nguyễn Huỳnh Thiên Phúc |
| Deadline | 27/12/2026 |
| Phiên bản | v0.2 – Revised for Review |
| Ngày cập nhật | 31/12/2026 |
| Baseline | Odoo 19 Community; custom Sign dự kiến; không triển khai trong task này |
| Yêu cầu | SIG-BR-03 → SIG-UR-04 → SIG-FR-04 → SIG-MF-04 → SIG-RQ-CORE-04 → SIG-AC-04 |
| Chính sách | PMP-56 trên main, commit 9297bb8 ngày 30/12/2026. Baseline thống nhất nội bộ nhóm, chưa được chủ nghiệp vụ phê duyệt chính thức. |
| Gate G0 | Sign Core: Go cho phân tích và thiết kế PoC. Triển khai nghiệp vụ chờ xác nhận. Gate G0 toàn dự án chưa Passed. |
| Bàn giao dự kiến | docs/SRS/PMP-19-SIG-BR-03.md |
| Trạng thái tài liệu | Revised for Review – PR #43 |

## 2. Bối cảnh, vấn đề và mục tiêu nghiệp vụ

Một hồ sơ ký có thể đi qua nhiều người và nhiều lượt quyết định. Nếu đánh dấu hoàn tất ngay khi nhận một kết quả ký, hoặc cho phép thay tài liệu sau khi đã phát hành, đơn vị quản lý không thể biết hồ sơ đã đủ người ký bắt buộc hay quyết định thuộc phiên bản nào. Việc thiếu chứng cứ, xử lý trùng hoặc mất liên kết với hồ sơ nguồn còn gây khó khăn khi đối soát và tra cứu.

**Mục tiêu:** bảo toàn file gốc và lịch sử quyết định; chỉ công nhận hoàn thành tuyến khi đủ quyết định hợp lệ và chứng cứ bắt buộc; cung cấp kết quả có thể truy vết, kiểm tra toàn vẹn và khai thác theo quyền; không báo thành công giả khi xử lý hoặc đồng bộ thất bại.

### Phát biểu Business Requirement – SIG-BR-03

Đơn vị quản lý hồ sơ phải có khả năng xác định chính xác khi nào hồ sơ ký đã hoàn tất, dựa trên tuyến bắt buộc và các quyết định đã được xác nhận trên đúng phiên bản. Mỗi hồ sơ hoàn tất phải có tài liệu kết quả riêng và bộ chứng cứ đầy đủ, có khả năng truy xuất và kiểm tra toàn vẹn theo quyền. Các quyết định, thay đổi trạng thái và sự kiện liên quan phải được bảo toàn, kể cả khi gặp sự kiện lặp, từ chối, thu hồi, hết hạn hoặc lỗi tích hợp.

Giá trị nghiệp vụ: hạn chế công nhận hoàn tất sai, giảm tranh chấp nội bộ do không xác định được người quyết định/phiên bản, hỗ trợ kiểm tra và đối soát hồ sơ. Không đồng nghĩa chứng minh hiệu lực pháp lý.

## 3. Phạm vi và ranh giới

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Điều kiện chấp nhận kết quả lượt, mở lượt sau và hoàn thành | Tạo/cấu hình hồ sơ, vị trí ký, tuyến ban đầu (SIG-BR-01/PMP-17) |
| Bảo toàn nguồn, phiên bản, checksum; file kết quả mới | Phát hành token/OTP, nhập chữ ký, xác minh và ghi nhận quyết định ban đầu (SIG-BR-02/PMP-18, MF-02/03) |
| Bộ chứng cứ, audit, quyền tra cứu và đối soát | Chi tiết hủy/thu hồi/gia hạn/từ chối/hết hạn (SIG-BR-04/PMP-20, MF-05) |
| Nguyên tắc chống hiệu ứng trùng, xung đột và lỗi | AI (SIG-BR-05), ERD, API, ORM, UI, thuật toán dựng PDF, cơ chế khóa giao dịch, test runtime |
| Trạng thái trả về hồ sơ nguồn và giới hạn tích hợp | Hợp đồng tích hợp chi tiết PMP-55; NFR PMP-54; FR/diagram chi tiết PMP-36; chứng thư số và retention pháp lý |

## 4. Các bên liên quan

| Stakeholder | Nhu cầu và trách nhiệm |
|---|---|
| Requester – Người khởi tạo | Theo dõi hồ sơ mình tạo, biết còn lượt nào, kiểm tra kết quả và tra cứu chứng cứ được cấp quyền; không thay dữ liệu đã ký. |
| Signer – Người ký/người duyệt | Quyết định đúng người, lượt và phiên bản; được xem phần tài liệu/chứng cứ được phép của lượt mình; không mặc nhiên xuất toàn bộ hồ sơ. |
| Manager – Quản lý hồ sơ (chủ thể nghiệp vụ chính MF-04) | Theo dõi tiến trình, kiểm tra điều kiện hoàn tất, khai thác hồ sơ trong phạm vi công ty/phân công, xử lý đối soát theo thẩm quyền. |
| Administrator | Quản trị kỹ thuật; không mặc nhiên đọc toàn bộ, ký thay, hủy hoặc sửa/xóa chứng cứ nghiệp vụ. |
| Chủ nghiệp vụ / phụ trách quản trị dữ liệu | Xác nhận phạm vi quyền, chứng cứ, chính sách lưu giữ và điều kiện chuyển sang implementation. |
| Hệ thống Sign / hệ thống nguồn | Xác nhận và lưu kết quả đúng hồ sơ; chỉ ghi nhận đồng bộ thành công khi bên nhận xác nhận theo hợp đồng tích hợp. |

Reviewer trong metadata là người nghiệm thu tài liệu; không tự đồng nhất với vai trò Signer/Manager hoặc người có thẩm quyền phê duyệt chính sách.

## 5. Quy trình nghiệp vụ mức cao

**Tiền điều kiện:** có hồ sơ và tuyến đã phát hành gắn phiên bản cố định; có kết quả lượt đã xác nhận từ MF-03. Mọi hành động phải phù hợp trạng thái, quyền, hiệu lực hồ sơ/lượt và phiên bản.

1. Tiếp nhận kết quả lượt đã xác nhận, đối chiếu hồ sơ, người ký, vai trò, lượt, phiên bản và kết quả xác minh tương ứng. Quyết định chưa xác nhận hoặc không hợp lệ không làm tăng tiến độ.
2. Đánh giá các lượt bắt buộc còn lại và các trạng thái kết thúc bất thường. Baseline chỉ ký tuần tự: lượt tiếp theo chỉ mở sau lượt trước hợp lệ; không bỏ qua lượt bắt buộc. Khi còn lượt thì hồ sơ chưa Completed.
3. Khi đủ tất cả lượt bắt buộc hợp lệ và không có từ chối, không ở trạng thái terminal bất thường, tạo file kết quả mới và tập hợp bộ chứng cứ, không ghi đè file nguồn.
4. Kiểm tra đầy đủ, lưu thành công file và chứng cứ, có liên kết đúng phiên bản, hash nguồn/kết quả có thể kiểm tra. Chỉ khi mọi điều kiện bắt buộc được đáp ứng mới công nhận Completed.
5. Trả trạng thái và tham chiếu kết quả cho hồ sơ nguồn nếu có tích hợp. Phân biệt hoàn thành nghiệp vụ với xác nhận đồng bộ; không coi timeout/mock là thành công.

**Hậu điều kiện:** Completed truy vết được toàn bộ quyết định ký, file nguồn/kết quả, audit và chứng cứ; trường hợp chưa đủ điều kiện giữ trạng thái phù hợp và có thông tin xử lý tiếp. Trạng thái tích hợp độc lập, có thể đối soát.

### Các ngoại lệ cấp nghiệp vụ

| Tình huống | Yêu cầu nghiệp vụ |
|---|---|
| Thiếu lượt bắt buộc | Không Completed; tiếp tục chờ lượt hợp lệ. |
| Sai người/lượt/phiên bản hoặc kết quả không xác nhận | Không dùng kết quả, không mở lượt kế; lưu dấu vết phù hợp. |
| Từ chối, hết hạn, thu hồi hoặc hủy | Không chuyển Completed; bàn giao MF-05, giữ quyết định đã commit; không chuyển chữ ký sang hồ sơ thay thế. |
| Callback/retry trùng | Cùng sự kiện/key và payload trả kết quả đã có; không nhân đôi quyết định, lời mời, file, chứng cứ, hiệu ứng đồng bộ. Cùng key khác payload: conflict, không ghi đè. |
| Cạnh tranh ký–thu hồi/hoàn tất | First-valid-commit theo DEC-09; kiểm lại quyền, trạng thái, version. Ký trước nhưng còn lượt thì vẫn có thể thu hồi hợp lệ; Completed trước thì không thu hồi lịch sử. |
| Tạo/lưu file thất bại, chứng cứ thiếu hoặc hash sai trước hoàn tất | Giữ Signing nếu đã đủ lượt ký, không mở thêm lượt, không yêu cầu ký lại; đối soát phần còn thiếu khi hồ sơ còn hiệu lực. |
| Tích hợp lỗi, phân hệ tắt hoặc chưa xác nhận | Theo dõi riêng trạng thái đồng bộ; không báo thành công khi chưa có xác nhận. Giữ mã nguồn, sự kiện, phiên bản và lý do lỗi để đối soát. Không tự thay đổi trạng thái Completed đã được xác nhận hợp lệ. |
| Truy cập trái quyền/cross-company | Từ chối tại máy chủ, không tiết lộ tài liệu/chứng cứ qua URL trực tiếp, API/RPC, export hoặc job. |
| Hash mismatch hoặc file không thể kiểm tra sau Completed | Cảnh báo sự cố và audit; không sửa hash để che sai lệch, không tự sửa lịch sử, chuyển đối soát theo quyền. |

**Điều kiện Completed theo DEC-07**

Hồ sơ chỉ chuyển Completed khi đồng thời đáp ứng:

1. Tất cả lượt ký bắt buộc đã ký và được xác minh trên cùng phiên bản; không có quyết định từ chối hoặc trạng thái kết thúc khác.
2. File kết quả mới được tạo và lưu thành công; giữ nguyên file gốc và tính SHA-256 riêng cho từng file.
3. Bộ chứng cứ được lưu đầy đủ, liên kết đúng hồ sơ, phiên bản, quyết định ký và file kết quả.

Nếu đủ lượt ký nhưng chưa lưu thành công file hoặc chứng cứ, hồ sơ giữ Signing, không mở thêm lượt và không yêu cầu ký lại. Chỉ đối soát và xử lý lại phần còn thiếu khi hồ sơ còn hiệu lực.

Nếu yêu cầu thu hồi hợp lệ được commit trước khi hoàn tất thì chuyển Revoked. Nếu đến hạn mà chưa đáp ứng DEC-07 thì chuyển Expired. Bảo toàn các quyết định và chứng cứ đã ghi nhận theo DEC-09.

Trạng thái hoàn tất nghiệp vụ độc lập với trạng thái đồng bộ tích hợp. Nếu chưa được bên nhận xác nhận thì không báo đồng bộ thành công, nhưng không tự bổ sung điều kiện Completed ngoài DEC-07.


## 6. Business Rules và quyết định liên quan

Dùng mã gốc của PMP-56 (tiền tố SIG-G0-), không phát sinh register cạnh tranh. Các BRR dưới đây có trạng thái Specified; thống nhất nội bộ cho phân tích và thiết kế PoC, chưa được chủ nghiệp vụ phê duyệt chính thức.

| BRR cấp dự án | Áp dụng vào SIG-BR-03 | DEC |
|---|---|---|
| BRR-19 | Xác minh kết quả lượt trước mở lượt sau hoặc hoàn thành | 03 |
| BRR-20 | Chỉ hoàn tất đủ lượt bắt buộc và chứng cứ; không hoàn tất hồ sơ có từ chối | 03, 06, 07 |
| BRR-21 | Chứng cứ truy được phiên bản, quyết định, thời điểm, xác minh và file kết quả | 07 |
| BRR-22 | Ghi nối tiếp ở tầng nghiệp vụ, bảo toàn chứng cứ theo chính sách | 07 |
| BRR-23 | Callback lặp không tạo thêm chứng cứ hoặc gửi lại lượt tiếp theo | 09 |
| BRR-24 | File kết quả truy được hồ sơ nguồn, không đánh đồng chưa xác nhận với thành công | 11 |
| BRR-27 | Thu hồi không xóa quyết định đã xảy ra hoặc sửa lịch sử Completed | 06, 07 |
| BRR-30 | Kiểm tra quyền server-side với mọi thao tác, kể cả URL, export, job | 08 |
| BRR-31 | Audit actor, thời điểm, trạng thái trước/sau, lý do | 07 |
| BRR-32 | Tích hợp có mã nguồn, request/event, version và chống lặp | 11 |

Quy tắc giao thoa: BRR-03 (không thay file gốc, DEC-05); BRR-13/14 (đúng lượt, người, phiên bản; DEC-01/02/03); BRR-29 (xung đột, DEC-09); BRR-33/34 (không tiết lộ secret, giới hạn tuyên bố pháp lý); BRR-35 (phân hệ phụ thuộc bị tắt, DEC-11). Xem PMP-36 mục 16.2. Không thay phạm vi của các BR khác.

### Chính sách G0 áp dụng

| Quyết định | Baseline PMP-56 Hiện  | Giới hạn cần bảo toàn |
|---|---|---|
| DEC-03 | Ký tuần tự; chỉ mở lượt kế hợp lệ | Song song/kết hợp ngoài PoC |
| DEC-07 | Chứng cứ gắn hồ sơ/version, append-only nghiệp vụ, SHA-256, thời điểm UTC; lưu phương thức/kết quả OTP | Không lưu OTP rõ, token, secret; không tuyên bố bất biến tuyệt đối hoặc retention pháp lý; định dạng xuất/backup cần làm rõ |
| DEC-08 | 4 vai trò, default deny, quyền theo hồ sơ/phiên bản/công ty | Không khẳng định ACL đã triển khai; quyền chi tiết cần chủ nghiệp vụ xác nhận |
| DEC-09 | First-valid-commit và idempotency; cùng key khác payload conflict | Runtime concurrency, retry/đối soát chưa kiểm chứng |
| DEC-11 | Odoo 19 Community + custom addon erp_sign_student, base/mail; không chọn sign_oca làm baseline | Documents Gap/Pending; ir.attachment chỉ là phương án lưu nội bộ; PMP-55 xác nhận tích hợp; SHA-1 native không thay SHA-256 |

DEC-01/02 quy định ký ảnh + OTP (cả nội bộ/ngoài); MF-04 chỉ tiêu thụ kết quả xác minh hợp lệ, không thực hiện OTP lại. DEC-04/05/06 xác định hiệu lực, phiên bản và terminal; DEC-10 loại trừ chữ ký số/chứng thư pháp lý và nhà cung cấp ký số khỏi PoC. Tất cả là baseline thiết kế, không phải chính sách Confirmed.


Documents tiếp tục được xác định là Gap/Pending. Việc lưu file nội bộ qua ir.attachment không phải bằng chứng tích hợp Documents thành công. Chi tiết trao đổi dữ liệu và xác nhận từ hệ thống nhận thuộc PMP-55.

Liên kết riêng cho người ký bên ngoài xem hoặc tải file hoàn tất là đề xuất Pending theo DEC-07, chưa phải chính sách được xác nhận. Không tái sử dụng liên kết ký đã bị vô hiệu.
## 7. Dữ liệu/chứng cứ tối thiểu ở mức nghiệp vụ

| Thành phần kế thừa từ PMP-36 mục 12.2 | Dữ liệu cần truy vết |
|---|---|
| EV-04-01 | Mã hồ sơ, phiên bản, trạng thái, thời điểm hoàn tất nếu có |
| EV-04-02 | Tham chiếu file nguồn, version, checksum SHA-256; giữ nguyên nguồn |
| EV-04-03 | Tuyến, người ký, vai trò, thứ tự, lượt bắt buộc và trạng thái |
| EV-04-04 | Quyết định đã xác nhận, người/lượt/phiên bản và thời điểm |
| EV-04-05 | Phương thức/kết quả xác minh gắn quyết định; không lưu OTP dạng rõ |
| EV-04-06 | File kết quả mới, tham chiếu, version, SHA-256; bắt buộc khi Completed |
| EV-04-07 | Lịch sử nối tiếp: actor/role, event, UTC, trạng thái trước/sau, lý do, kết quả |
| EV-04-08 | Mã hồ sơ nguồn, request/event, version, trạng thái/biên nhận tích hợp nếu áp dụng |

Đây là yêu cầu thông tin, không quy định số bảng/model/file. Hash giúp kiểm tra sự thay đổi byte dữ liệu, không tự chứng minh danh tính, tính bất biến tuyệt đối hoặc giá trị pháp lý. Bản demo dùng dữ liệu tổng hợp/được phép, không đưa tài liệu thật hoặc secret vào repo public.

## 8. Nguồn benchmark doanh nghiệp và quyết định của nhóm

Kế thừa PMP-56 v0.6 mục 3.5, không giả định đã phỏng vấn hoặc được doanh nghiệp phê duyệt.

| Doanh nghiệp/sản phẩm | Căn cứ kế thừa | Phạm vi áp dụng |
|---|---|---|
| FPT IS – FPT.eContract | SRC-11/12 | Tham khảo luồng ký và xác minh; chứng cứ phải nhận diện phương thức/kết quả. Không tích hợp FPT hoặc gán cơ chế hash cho FPT. |
| Nestlé Việt Nam | SRC-13/18 | Tham khảo điều phối hợp đồng điện tử/thông báo theo quá trình; không khẳng định Nestlé dùng ký ảnh OTP của nhóm. |
| Odoo Sign | SRC-14/15 | Tham khảo vai trò, tuyến và thứ tự; phân biệt tài liệu Sign 18.0 với nền tảng Community 19.0. |

SHA-256, append-only, first-valid-commit, idempotency và phạm vi quyền là lựa chọn/đặc tả của nhóm từ SRC-01 và DEC-07/08/09/11; không quy chúng thành quy chế nội bộ của các doanh nghiệp.

## 9. Tiêu chí nghiệm thu ở cấp BR và RTM

Tiêu chí gốc SIG-AC-04: chỉ hồ sơ đủ các lượt bắt buộc mới được coi hoàn tất. CORE-04 bổ sung chứng cứ, không hoàn thành nếu có từ chối, tra cứu theo quyền và hash kiểm tra được. Các hàng sau là tiêu chí đối chiếu tài liệu, không phải AC mới hoặc kết quả test.

Mọi hàng truy vết theo chuỗi SIG-BR-03 → SIG-UR-04 (PMP-25) → SIG-FR-04 / SIG-MF-04 (PMP-36) → SIG-RQ-CORE-04 / SIG-AC-04. Số FR-04-xx, AC-04-xx giữ đúng mã chi tiết trong PMP-36.

| Kết quả kinh doanh phải đạt | BRR/DEC cấp dự án | MF / FR chi tiết | AC chi tiết PMP-36 |
|---|---|---|---|
| Xác nhận đúng kết quả; không dùng bản cũ | 19; DEC-03/05 | S01; FR-04-01, 06, 09 | AC-04-01–03 |
| Đủ lượt, chờ hoặc mở đúng lượt, không hoàn tất khi có từ chối | 20, 27; DEC-03/06 | S02–S03; FR-04-02, 03, 07, 09 | AC-04-04, 05, 07, 13 |
| File mới, đủ chứng cứ, hash kiểm tra được | 21, 22; DEC-07 | S04–S05; FR-04-04–07 | AC-04-08–13, 16 |
| Không hiệu ứng trùng/xung đột trái phép | 23, 29; DEC-09 | S01–S05; FR-04-08, 09 | AC-04-14, 15 |
| Lưu lỗi và đồng bộ đúng nguồn, không báo thành công giả | 24, 32, 35; DEC-11 | S05; FR-04-07–10 | AC-04-16, 17 |
| Khai thác đúng quyền; audit đủ; không lộ bí mật | 30, 31, 33; DEC-07/08 | S01–S05, sau S05; FR-04-06, 11, 12 | AC-04-18–20, 22 |
| Không tuyên bố pháp lý; phát hiện sự cố toàn vẹn | 21, 22, 34; DEC-07/10 | S04–S05, sau S05; FR-04-04, 06, 09, 12 | AC-04-21, 23 |

AC-04-06 (song song) vẫn tồn tại trong nguồn/PMP-36 nhưng không thuộc baseline PoC v0.6; không xóa/sửa mã hoặc tuyên bố đáp ứng. Đối chiếu và ghi scope tại PMP-51/SRS master sau review.

Chỉ số theo dõi đề xuất (chưa đo, không SLA): số hồ sơ Completed thiếu lượt/chứng cứ; số sự kiện trùng tạo hiệu ứng thêm; khả năng tra cứu file theo version; số trường hợp đồng bộ không rõ kết quả. Mục tiêu không có trường hợp hoàn tất sai hoặc hiệu ứng trùng trong các ca nghiệm thu tương ứng; không gán số liệu thực tế.

## 10. Chênh lệch baseline, phụ thuộc và giới hạn

| Vấn đề | Cách xử lý / nơi theo dõi |
|---|---|
| Jira PMP-19/PMP-25 dẫn v0.5 | Dùng v0.6 tại PR #20 (commit fd430e1) làm baseline mới nhất, chờ reviewer; cần đồng bộ dẫn chiếu Jira sau khi được phép. |
| PMP-36 v0.1 còn nhánh song song S03/AF-04-05/AC-04-06 | Chỉ tuần tự cho PoC; giữ nhánh nguồn như phương án ngoài PoC; cần owner/reviewer đồng bộ SRS và sơ đồ tại vòng thay đổi được duyệt. |
| PMP-36 ghi DEC/PEN Pending | Tách Adopted for PoC về thiết kế khỏi Pending xác nhận chủ nghiệp vụ/implementation; không tự đóng PEN chi tiết. |
| Documents là đích nguồn nhưng Community gap | Lưu nội bộ qua attachment là phương án thiết kế, không chứng minh Documents end-to-end; PMP-55 xác nhận contract/ACK và điều kiện hoàn tất bắt buộc. |
| Quyền, retention, backup, race/retry | Chủ nghiệp vụ, PMP-54/55 và các task thiết kế/kiểm thử làm rõ; không tự chọn thời hạn pháp lý hay số retry. |
| PMP-36 PR #26 được Phúc Approve (26/12 giờ Việt Nam) nhưng chưa merge; PMP-56 PR #20 còn open | Không đánh dấu các phụ thuộc Done; dùng bản snapshot có commit để đối chiếu. |

## 11. Nguồn tham chiếu

- Odoo.zip do nhóm cung cấp: Odoo/Sign/REQUIREMENTS.md, bản chuyển thể 16/12/2026, mục 3–9, 12 (SIG-RQ-CORE-04), 14.
- [PMP-56 v0.6, commit fd430e1](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/fd430e1512a3707039ab9a7440146ce12e10b847/docs/SRS/PMP-56-Business-Policy-G0.md), mục 3.5, 5.4, 5.5, 5.6, 6.3, 6.7–6.9, 6.11, 7.4, 8; [PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20).
- [PMP-36 v0.1, commit c00ddcb](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/c00ddcb74a741f286d72b1b5f45008e7c6494ba7/docs/SRS/PMP-36-SIG-UR-04.md), mục 8, 10–16; [PR #26](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/26).
- [PMP-25](https://dinhthanh413.atlassian.net/browse/PMP-25), tài liệu UR đồng hành cùng bản nháp này.
- CNPM_2026_MASTER_WORKING_STANDARD_v3.docx, mục 4, 6, 9–11; nguồn định dạng [PMP-17 PR #40](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/40). Không đồng nhất trạng thái G0 v0.5 của PMP-17 với v0.6.

## 12. Checklist review và bàn giao

- [x] Soạn phạm vi BR, stakeholder, điều kiện hoàn tất, chứng cứ, quyền và ngoại lệ.
- [x] Đối chiếu BRR/DEC v0.6, FR/MF/AC hiện hữu và yêu cầu nguồn; ghi nhận chênh lệch phạm vi.
- [ ] Thành kiểm tra nội dung và xác nhận bản nháp phù hợp cách hiểu nghiệp vụ.
- [ ] Reviewer Nguyễn Thiên Phúc xác nhận nhất quán và đủ truy vết.
- [ ] Tạo branch, commit, PR và dán link Jira theo quy trình sau khi được phép; không push main.
- [ ] Tích hợp PR sau nghiệm thu; không chuyển Done trước điều kiện Jira.

Nhánh đề xuất: PMP-19-sig-br-03. Commit đề xuất: PMP-19: Define document integrity and evidence business requirement. PR title đề xuất: [PMP-19] Đặc tả SIG-BR-03 về toàn vẹn tài liệu và chứng cứ ký.

## 13. Change Log

| Version | Ngày | Thay đổi | Trạng thái |
|---|---|---|---|
| v0.1 | 27/12/2026 | Bản nháp BR dựa trên yêu cầu nguồn, PMP-56 v0.6 và PMP-36 v0.1; RTM và chênh lệch baseline | Draft for Review |
| v0.2 | 31/12/2026 | Đồng bộ PMP-56 đã merge; hoàn thiện điều kiện Completed, xử lý thiếu file/chứng cứ, phân biệt trạng thái đồng bộ tích hợp và cập nhật RTM theo feedback reviewer. | Revised for Review |
Không có code, test runtime, commit, PR mới hoặc phê duyệt nghiệp vụ phát sinh từ việc soạn bản nháp.
