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
| Phiên bản | v0.3 – Revised for Review |
| Ngày cập nhật | 01/01/2027 |
| Baseline | Odoo 19 Community; custom Sign dự kiến; không triển khai trong task này |
| Yêu cầu | SIG-BR-03 → SIG-UR-04 → SIG-FR-04 → SIG-MF-04 → SIG-RQ-CORE-04 → SIG-AC-04 |
| Chính sách | [PMP-56 trên main](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md), commit 9297bb8 ngày 30/12/2026. Baseline thống nhất nội bộ nhóm, chưa được chủ nghiệp vụ phê duyệt chính thức. |
| Gate G0 | Sign Core: Go cho phân tích và thiết kế PoC. AI-01/02: Conditional Go cho thiết kế và chuẩn bị dữ liệu, No-Go cho huấn luyện khi chưa đủ điều kiện. Triển khai nghiệp vụ chính thức chờ xác nhận. Gate G0 toàn dự án chưa Passed. |
| Sản phẩm bàn giao | `docs/SRS/PMP-19-SIG-BR-03.md` |
| Trạng thái tài liệu | Revised for Review – PR #43, chờ reviewer xác nhận |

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
3. Khi đủ mọi lượt bắt buộc đã ký và được xác minh trên cùng phiên bản, hồ sơ còn hiệu lực, không có từ chối hoặc trạng thái kết thúc khác, tạo file kết quả mới và tập hợp bộ chứng cứ; không ghi đè file nguồn.
4. Kiểm tra đầy đủ, lưu thành công file và chứng cứ, liên kết đúng hồ sơ, phiên bản, quyết định ký và file kết quả, tính SHA-256 riêng cho file gốc và file kết quả. Chỉ chuyển Completed khi đủ DEC-07 và hồ sơ còn hiệu lực.
5. Trả trạng thái và tham chiếu kết quả cho hồ sơ nguồn nếu có tích hợp. Phân biệt hoàn thành nghiệp vụ với xác nhận đồng bộ; không coi timeout/mock là thành công.

**Hậu điều kiện:** Completed truy vết được toàn bộ quyết định ký, file nguồn/kết quả, audit và chứng cứ; trường hợp chưa đủ điều kiện giữ trạng thái phù hợp và có thông tin xử lý tiếp. Trạng thái tích hợp độc lập, có thể đối soát.

### Các ngoại lệ cấp nghiệp vụ

| Tình huống | Yêu cầu nghiệp vụ |
|---|---|
| Thiếu lượt bắt buộc | Không Completed; tiếp tục chờ lượt hợp lệ. |
| Sai người/lượt/phiên bản hoặc kết quả không xác nhận | Không dùng kết quả, không mở lượt kế; lưu dấu vết phù hợp. |
| Từ chối, hết hạn, thu hồi hoặc hủy | Không chuyển Completed; bàn giao MF-05, giữ quyết định đã commit; không chuyển chữ ký sang hồ sơ thay thế. |
| Callback/retry trùng | Đối chiếu quyền, phạm vi và định danh giao dịch theo DEC-08/09. Cùng key, cùng payload và yêu cầu hợp lệ trả kết quả đã lưu; không nhân đôi quyết định, file, chứng cứ hoặc hiệu ứng đồng bộ. Cùng key khác payload: conflict, không ghi đè. Kết quả chưa rõ thì đối soát trước khi thử lại. |
| Cạnh tranh ký–thu hồi/hoàn tất | First-valid-commit theo DEC-09; kiểm lại quyền, trạng thái, phiên bản và hạn hiệu lực. Nếu thu hồi hợp lệ commit trước Completed thì giữ các quyết định đã ghi và chặn hoàn tất; nếu Completed commit trước thì chặn thu hồi. |
| Tạo/lưu file thất bại, chứng cứ thiếu hoặc hash sai trước hoàn tất | Giữ Signing nếu đã đủ lượt ký, không mở thêm lượt, không yêu cầu ký lại; đối soát phần còn thiếu khi hồ sơ còn hiệu lực. |
| Tích hợp lỗi, phân hệ tắt hoặc chưa xác nhận | Theo dõi riêng trạng thái đồng bộ; không báo thành công khi chưa có xác nhận. Giữ mã nguồn, sự kiện, phiên bản và lý do lỗi để đối soát. Không tự thay đổi trạng thái Completed đã được xác nhận hợp lệ. |
| Truy cập trái quyền/cross-company | Từ chối tại máy chủ, không tiết lộ tài liệu/chứng cứ qua URL trực tiếp, API/RPC, export hoặc job. |
| Hash mismatch hoặc file không thể kiểm tra sau Completed | Cảnh báo sự cố và audit; không sửa hash để che sai lệch, không tự sửa lịch sử, chuyển đối soát theo quyền. |

**Điều kiện Completed theo DEC-07**

Hồ sơ chỉ chuyển Completed khi còn hiệu lực và đồng thời đáp ứng:

1. Tất cả lượt ký bắt buộc đã ký và được xác minh trên cùng phiên bản; không có quyết định từ chối hoặc trạng thái kết thúc khác.
2. File kết quả mới được tạo và lưu thành công; giữ nguyên file gốc và tính SHA-256 riêng cho từng file.
3. Bộ chứng cứ được lưu đầy đủ, liên kết đúng hồ sơ, phiên bản, quyết định ký và file kết quả.

Nếu đủ lượt ký nhưng chưa lưu thành công file hoặc chứng cứ, hồ sơ giữ Signing, không mở thêm lượt và không yêu cầu ký lại. Chỉ đối soát và xử lý lại phần còn thiếu khi hồ sơ còn hiệu lực.

Nếu yêu cầu thu hồi hợp lệ được commit trước khi hoàn tất và hồ sơ còn hiệu lực thì chuyển Revoked. Nếu đến hạn khi đang Signing mà chưa đáp ứng DEC-07 thì chuyển Expired. Bảo toàn các quyết định và chứng cứ đã ghi nhận theo DEC-09; không mở lại hồ sơ đã kết thúc.

Trạng thái hoàn tất nghiệp vụ độc lập với trạng thái đồng bộ tích hợp. Nếu chưa được bên nhận xác nhận thì không báo đồng bộ thành công, nhưng không tự bổ sung điều kiện Completed ngoài DEC-07.

## 6. Business Rules và quyết định liên quan

Dùng mã gốc của PMP-56 (tiền tố SIG-G0-), đối chiếu mục 10, không phát sinh register cạnh tranh. Trạng thái Specified nghĩa là quy tắc đã được nêu; baseline được thống nhất nội bộ cho phân tích và thiết kế PoC, chưa được chủ nghiệp vụ phê duyệt chính thức.

| BRR cấp dự án | Áp dụng vào SIG-BR-03 | DEC |
|---|---|---|
| BRR-19 | Kết quả lượt ký phải được xác minh trước khi mở lượt tiếp theo hoặc hoàn thành tuyến. | DEC-03 |
| BRR-20 | Chỉ hoàn thành hồ sơ khi đủ các lượt bắt buộc và chứng cứ. Hồ sơ có người ký từ chối không được coi hoàn tất. | DEC-03, DEC-06, DEC-07 |
| BRR-21 | Bộ chứng cứ phải truy vết được phiên bản, quyết định, thời điểm, kết quả xác minh và file kết quả. | DEC-07 |
| BRR-22 | Chứng cứ phải được ghi nối tiếp và bảo toàn tính bất biến theo chính sách. | DEC-07 |
| BRR-23 | Callback lặp không được tạo thêm chứng cứ hoặc gửi lại lượt tiếp theo. | DEC-09 |
| BRR-24 | File kết quả phải truy vết về hồ sơ nguồn. Kết quả tích hợp chưa xác nhận không được coi thành công. | DEC-11 |
| BRR-27 | Thu hồi không được làm mất các quyết định ký đã xảy ra hoặc sửa lịch sử hồ sơ đã hoàn tất. | DEC-06, DEC-07 |
| BRR-30 | Mọi thao tác phải được kiểm tra quyền tại máy chủ, kể cả URL trực tiếp, tải file, export và tác vụ nền. | DEC-08 |
| BRR-31 | Hành động nhạy cảm phải truy vết được người thao tác, thời điểm, trạng thái trước/sau và lý do. | DEC-07 |
| BRR-32 | Trao đổi liên phân hệ phải có mã nguồn, mã yêu cầu hoặc sự kiện, phiên bản và cơ chế chống xử lý trùng. | DEC-11 |

Quy tắc giao thoa: BRR-03 (không thay file gốc; thay nội dung sau phát hành phải tạo cả phiên bản mới và hồ sơ thay thế, DEC-05); BRR-13/14 (đúng lượt, người, phiên bản; DEC-01/02/03); BRR-29 (xung đột, DEC-09); BRR-33/34 (không tiết lộ secret, giới hạn tuyên bố pháp lý); BRR-35 (phân hệ phụ thuộc bị tắt, DEC-11). Xem PMP-56 mục 10 và PMP-36 mục 16.2; không thay phạm vi của các BR khác.

### Chính sách G0 áp dụng

| Quyết định | Baseline PMP-56 hiện hành | Giới hạn cần bảo toàn |
|---|---|---|
| DEC-03 | Ký tuần tự; chỉ mở lượt kế hợp lệ | Song song/kết hợp ngoài PoC |
| DEC-07 | Hoàn thành theo đủ ba điều kiện ở mục 5; chứng cứ gắn hồ sơ, phiên bản, quyết định và file kết quả, ghi nối tiếp, SHA-256 riêng, thời điểm UTC, lưu phương thức và kết quả xác minh | Không lưu OTP rõ, token, secret; không tuyên bố bất biến tuyệt đối hoặc retention pháp lý; định dạng xuất/backup cần làm rõ |
| DEC-08 | 4 vai trò, default deny, quyền theo hồ sơ/phiên bản/công ty | Không khẳng định ACL đã triển khai; quyền chi tiết cần chủ nghiệp vụ xác nhận |
| DEC-09 | First-valid-commit và idempotency; cùng key khác payload conflict | Runtime concurrency, retry/đối soát chưa kiểm chứng |
| DEC-11 | Odoo 19 Community + custom addon erp_sign_student, base/mail; không chọn sign_oca làm baseline; trạng thái đồng bộ độc lập với Completed | Documents Gap/Pending; ir.attachment chỉ là phương án lưu nội bộ; PMP-55 đặc tả tích hợp; SHA-1 native không thay SHA-256 |

DEC-01/02 quy định ký ảnh + OTP (cả nội bộ/ngoài); MF-04 chỉ tiêu thụ kết quả xác minh hợp lệ, không thực hiện OTP lại. DEC-04/05/06 xác định hiệu lực, phiên bản và terminal; DEC-10 loại trừ chữ ký số/chứng thư pháp lý và nhà cung cấp ký số khỏi PoC. Tất cả là baseline thiết kế, không phải chính sách Confirmed.

Documents tiếp tục được xác định là Gap/Pending. Việc lưu file nội bộ qua ir.attachment không phải bằng chứng tích hợp Documents thành công. Chi tiết trao đổi dữ liệu và xác nhận từ hệ thống nhận thuộc PMP-55.

Liên kết riêng cho người ký bên ngoài xem hoặc tải file hoàn tất là đề xuất Pending theo DEC-07, chưa phải chính sách được xác nhận. Không tái sử dụng liên kết ký đã bị vô hiệu. Đề xuất chỉ cấp quyền đọc/tải tài liệu được phép, không cấp quyền ký, sửa hoặc xem chứng cứ ngoài phạm vi.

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

Kế thừa nguồn tham khảo tại mục 11 của PMP-56 hiện hành; không giả định đã phỏng vấn hoặc được doanh nghiệp phê duyệt.

| Doanh nghiệp/sản phẩm | Căn cứ kế thừa | Phạm vi áp dụng |
|---|---|---|
| FPT IS – FPT.eContract | [Hướng dẫn ký tài liệu](https://econtract.fpt.com/bai-huong-dan/ky-tai-lieu/) và [chính sách xử lý dữ liệu cá nhân](https://econtract.fpt.com/chinh-sach-xu-ly-du-lieu-ca-nhan/) | Tham khảo luồng ký và xác minh; chứng cứ phải nhận diện phương thức/kết quả. Không tích hợp FPT hoặc gán cơ chế hash cho FPT. |
| Nestlé Việt Nam | [Hướng dẫn hợp đồng điện tử](https://www.nestle.com.vn/vi/electronic-contract-guideline) | Tham khảo điều phối hợp đồng điện tử/thông báo theo quá trình; không khẳng định Nestlé dùng ký ảnh OTP của nhóm. |
| Odoo Sign | [Odoo 18 – Sign](https://www.odoo.com/documentation/18.0/applications/productivity/sign.html) | Tham khảo vai trò, tuyến và thứ tự; phân biệt tài liệu Sign 18.0 với nền tảng Community 19.0. |

SHA-256, append-only, first-valid-commit, idempotency và phạm vi quyền là lựa chọn/đặc tả của nhóm từ REQUIREMENTS.md và DEC-07/08/09/11; không quy chúng thành quy chế nội bộ của các doanh nghiệp.

## 9. Tiêu chí nghiệm thu ở cấp BR và RTM

Tiêu chí gốc SIG-AC-04: “Chỉ hồ sơ đủ các lượt bắt buộc mới được coi hoàn tất.” SIG-RQ-CORE-04 bổ sung chứng cứ, không hoàn thành nếu có từ chối, tra cứu theo quyền và hash kiểm tra được. Các hàng sau là tiêu chí đối chiếu tài liệu, không phải AC mới hoặc kết quả test.

Mọi hàng truy vết theo chuỗi SIG-BR-03 → SIG-UR-04 (PMP-25) → SIG-FR-04 / SIG-MF-04 (PMP-36) → SIG-RQ-CORE-04 / SIG-AC-04. Số FR-04-xx, AC-04-xx giữ đúng mã chi tiết trong PMP-36.

| Kết quả kinh doanh phải đạt | BRR/DEC cấp dự án | MF / FR chi tiết | AC chi tiết PMP-36 |
|---|---|---|---|
| Xác nhận đúng kết quả; không dùng bản cũ | 19; DEC-03/05 | S01; FR-04-01, 06, 09 | AC-04-01–03 |
| Đủ lượt, chờ hoặc mở đúng lượt, không hoàn tất khi có từ chối | 20, 27; DEC-03/06/07 | S02–S03; FR-04-02, 03, 07, 09 | AC-04-04, 05, 07, 13 |
| File mới, đủ chứng cứ, hash kiểm tra được | 20, 21, 22; DEC-07 | S04–S05; FR-04-04–07, 09 | AC-04-08–13, 16 |
| Không hiệu ứng trùng/xung đột trái phép | 23, 29; DEC-09 | S01–S05; FR-04-08, 09 | AC-04-14, 15 |
| Lưu lỗi và đồng bộ đúng nguồn, không báo thành công giả | 24, 32, 35; DEC-11 | S05; FR-04-07–10 | AC-04-16, 17 |
| Khai thác đúng quyền; audit đủ; không lộ bí mật | 30, 31, 33; DEC-07/08 | S01–S05, sau S05; FR-04-06, 11, 12 | AC-04-18–20, 22 |
| Không tuyên bố pháp lý; phát hiện sự cố toàn vẹn | 21, 22, 34; DEC-07/10 | S04–S05, sau S05; FR-04-04, 06, 09, 12 | AC-04-21, 23 |

AC-04-06 (song song) vẫn tồn tại trong PMP-36 nhưng không thuộc baseline PoC hiện hành; không xóa/sửa mã hoặc tuyên bố đáp ứng. AC-04-13 trong PMP-36 còn nhắc điều kiện tích hợp bắt buộc; khi áp dụng cho PoC, điều kiện Completed theo DEC-07 và trạng thái đồng bộ độc lập theo DEC-11, không bổ sung điều kiện tích hợp thành công. Giữ mã gốc và ghi nhận chênh lệch để đồng bộ SRS master/PMP-51 và PMP-36 khi có căn cứ và phê duyệt.

Chỉ số theo dõi đề xuất (chưa đo, không SLA): số hồ sơ Completed thiếu lượt/chứng cứ; số sự kiện trùng tạo hiệu ứng thêm; khả năng tra cứu file theo version; số trường hợp đồng bộ không rõ kết quả. Mục tiêu không có trường hợp hoàn tất sai hoặc hiệu ứng trùng trong các ca nghiệm thu tương ứng; không gán số liệu thực tế.

## 10. Chênh lệch baseline, phụ thuộc và giới hạn

| Vấn đề | Cách xử lý / nơi theo dõi |
|---|---|
| Jira PMP-19/PMP-25 còn dẫn baseline cũ | Sử dụng PMP-56 hiện hành trên main, commit 9297bb8. |
| PMP-36 v0.1 còn nhánh ký song song S03/AF-04-05/AC-04-06 | PoC chỉ hỗ trợ ký tuần tự; giữ ký song song ngoài phạm vi PoC. |
| PMP-36 ghi DEC/PEN Pending | Tách thống nhất nội bộ nhóm về thiết kế khỏi Pending xác nhận chủ nghiệp vụ/implementation; không tự đóng PEN chi tiết. |
| Documents là đích nguồn nhưng Community gap | Lưu nội bộ qua ir.attachment là phương án PoC, không chứng minh Documents end-to-end; PMP-55 đặc tả trao đổi dữ liệu, ACK, lỗi và đối soát. Không coi ACK tích hợp là điều kiện Completed bổ sung. |
| PMP-36 và PMP-56 đã merge vào main | Sử dụng tài liệu đã tích hợp làm căn cứ đối chiếu; không đồng nhất nghiệm thu tài liệu với kiểm thử runtime. |

## 11. Nguồn tham chiếu

- [PMP-56 – Business Policy G0](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md), mục 1–8, 10–11; [PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20).

- [PMP-36 v0.1 trên main](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/47c6433a7e5813a7f9dc19abcbe7b210e14c87e5/docs/SRS/PMP-36-SIG-UR-04.md), commit tích hợp 47c6433, mục 8, 10–16; [PR #26](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/26).
- [PMP-25](https://dinhthanh413.atlassian.net/browse/PMP-25) – đặc tả UR đồng hành; [PR #44](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/44).
- CNPM_2026_MASTER_WORKING_STANDARD_v3.docx, mục 4, 6, 9–11; nguồn định dạng [PMP-17 PR #40](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/40).

## 12. Checklist review và bàn giao

- [x] Soạn phạm vi BR, stakeholder, điều kiện hoàn tất, chứng cứ, quyền và ngoại lệ.
- [x] Đối chiếu BRR/DEC theo PMP-56 hiện hành, FR/MF/AC hiện hữu và yêu cầu nguồn; ghi nhận chênh lệch phạm vi.
- [ ] Thành kiểm tra nội dung và xác nhận bản nháp phù hợp cách hiểu nghiệp vụ.
- [ ] Reviewer Nguyễn Thiên Phúc xác nhận nhất quán và đủ truy vết.
- [ ] Cập nhật bản chỉnh sửa trên branch hiện tại và PR #43, gửi liên kết Jira để nghiệm thu lại; không push main.
- [ ] Tích hợp PR sau nghiệm thu; không chuyển Done trước điều kiện Jira.

Branch hiện tại: `PMP-19-sig-br-03`. PR hiện tại: [#43](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/43).

## 13. Change Log

| Version | Ngày | Thay đổi | Trạng thái |
|---|---|---|---|
| v0.1 | 27/12/2026 | Bản nháp BR dựa trên yêu cầu nguồn, PMP-56 v0.6 và PMP-36 v0.1; RTM và chênh lệch baseline | Draft for Review |
| v0.2 | 31/12/2026 | Đồng bộ PMP-56 đã merge; hoàn thiện điều kiện Completed, xử lý thiếu file/chứng cứ, phân biệt trạng thái đồng bộ tích hợp và cập nhật RTM theo feedback reviewer. | Revised for Review |
| v0.3 | 01/01/2027 | Rà soát cuối theo PMP-56 đã merge, đồng bộ mã BRR/DEC và RTM với PMP-36; làm rõ chênh lệch AC-04-13, nguồn tham chiếu và điều kiện tích hợp; sửa cấu trúc bảng Markdown, giữ AC-04-06 ngoài PoC. | Revised for Review |

Không có tuyên bố đã triển khai, kiểm thử runtime hoặc phê duyệt nghiệp vụ chính thức từ việc cập nhật tài liệu này.

