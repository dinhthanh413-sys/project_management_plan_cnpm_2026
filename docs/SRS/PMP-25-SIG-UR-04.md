# PMP-25 – SIG-UR-04: Theo dõi hoàn thành tuyến và tra cứu chứng cứ

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Jira | [PMP-25](https://dinhthanh413.atlassian.net/browse/PMP-25) |
| Sprint | Sprint 2 |
| Owner / Assignee | Trần Đình Thành |
| Reviewer | Nguyễn Thiên Phúc |
| Deadline | 29/12/2026 |
| Phiên bản | v0.2 – Revised for Review (02/01/2027) |
| Ngày lập | 27/12/2026 |
| Business Requirement | SIG-BR-03 (PMP-19, v0.3 Revised for Review, chưa merge) |
| User Requirement | SIG-UR-04 |
| FR / MF / RQ / AC | SIG-FR-04 / SIG-MF-04 / SIG-RQ-CORE-04 / SIG-AC-04 (PMP-36) |
| Nền tảng | Odoo 19 Community với addon `erp_sign_student` |
| Chính sách | [PMP-56 · 30/12/2026 · `9297bb8`](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md) trên `main`. Sign Core Go cho phân tích và thiết kế PoC. AI-01/02 Conditional Go cho thiết kế và chuẩn bị dữ liệu; No-Go cho huấn luyện khi chưa đủ điều kiện. Baseline thống nhất nội bộ nhóm, chưa thay thế phê duyệt chính thức của chủ nghiệp vụ. Triển khai nghiệp vụ chờ xác nhận. G0 chưa Passed. |
| Tài liệu | `docs/SRS/PMP-25-SIG-UR-04.md` |
| Tình trạng ngày 02/01/2027 | Jira In Progress · [PR #44](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/44) đang mở · Bản nháp chờ review lại |

## 2. Nhu cầu người dùng và giá trị

Người quản lý hồ sơ phải biết hồ sơ mình phụ trách đã ký đến đâu, vì sao chưa hoàn tất, có thể khai thác bản kết quả nào, và cách đối soát nếu tài liệu/chứng cứ thiếu hoặc kết quả gửi về nguồn chưa xác nhận. Không nên buộc người dùng suy đoán trạng thái chỉ từ số chữ ký nhìn thấy hoặc một thông báo gửi thành công.

### User Story – SIG-UR-04

**Là** người quản lý hồ sơ (Manager) được cấp quyền,

**tôi muốn** theo dõi tiến độ từng lượt ký bắt buộc, nhận biết hồ sơ đã đủ điều kiện hoàn tất hay chưa, và tra cứu/tải đúng tài liệu kết quả cùng bộ chứng cứ gắn phiên bản trong phạm vi quyền của mình,

**để** có thể xác nhận kết quả nghiệp vụ một cách đáng tin cậy, giải thích các trường hợp chưa hoàn tất và đối soát khi xảy ra sai lệch.

Requester có nhu cầu theo dõi và khai thác hồ sơ mình sở hữu tương tự trong phạm vi quyền đã cấp. Signer chỉ khai thác dữ liệu thuộc lượt được giao và phần chứng cứ được phép.

### Phạm vi

- Theo dõi tiến trình và trạng thái; hiểu lý do chưa Completed.
- Tra cứu tài liệu gốc/phiên bản, file kết quả, quyết định, xác minh, audit và hash theo quyền.
- Nhận biết lỗi, sự kiện trùng, đồng bộ chưa xác nhận; biết hướng xử lý/đối soát.
- Không lặp FR/diagram/đặc tả dữ liệu PMP-36, không mô tả UI chi tiết, thiết kế DB, API, mã nguồn hay test runtime.
- Không bao gồm phát hành/OTP/ký (MF-02/03), sửa tuyến/file (MF-01), thao tác hủy/thu hồi/từ chối/hết hạn (MF-05), AI hoặc xác minh pháp lý.

## 3. Actors và phạm vi truy cập

| Actor | Nhu cầu | Phạm vi baseline DEC-08 |
|---|---|---|
| Manager – chính | Theo dõi hồ sơ và xác định kết quả; tra cứu, tải, đối soát | Hồ sơ thuộc công ty/phân công, có quyền nguồn, quyền xuất tương ứng |
| Requester – hỗ trợ | Biết tiến độ hồ sơ do mình tạo và xem/tải kết quả được phép | Hồ sơ sở hữu, có quyền nguồn và quyền khai thác |
| Signer – hỗ trợ | Xem đúng tài liệu/lượt/phiên bản và phần chứng cứ liên quan được phép | Không mặc nhiên tải toàn bộ hồ sơ hoặc export |
| Administrator – quản trị | Quản trị cấu hình/kỹ thuật | Không mặc nhiên có quyền nghiệp vụ, ký thay hoặc sửa/xóa chứng cứ |
| Hệ thống Sign / hệ thống nguồn | Tự động tiếp nhận kết quả, cập nhật tiến trình, lưu và trả kết quả khi có tích hợp | Kiểm tra quyền/trạng thái/version tại máy chủ; không đánh dấu đồng bộ thành công thiếu ACK |

Vai trò người dùng không thay thế kiểm tra cụ thể theo hồ sơ, phiên bản và công ty. Từ chối mặc định; không dựa vào ẩn nút giao diện. Người dùng phải có quyền để xem hoặc tải đúng dữ liệu qua mọi đường truy cập, kể cả URL trực tiếp, RPC/API, export và job.

Reviewer Nguyễn Thiên Phúc là reviewer tài liệu, không mặc định có quyền truy cập dữ liệu nghiệp vụ trong hệ thống.

## 4. Trigger, điều kiện và kết quả

| Nội dung | Yêu cầu |
|---|---|
| Trigger nghiệp vụ | Một lượt ký hoàn tất và kết quả đã xác nhận được tiếp nhận (MF-04); kết quả lượt mới tiếp tục đánh giá tuyến. |
| Trigger người dùng | Manager/Requester mở hồ sơ được phép để theo dõi, xem/tải kết quả hoặc kiểm tra hash; có thể tra cứu sau Completed. |
| Preconditions | Có hồ sơ/phiên bản đã phát hành và tuyến bắt buộc xác định; đối với cập nhật tiến độ có kết quả lượt đã xác nhận; đối với tra cứu có quyền trên hồ sơ/dữ liệu cụ thể. |
| Postcondition khi còn lượt | Người dùng thấy hồ sơ chưa Completed, biết lượt còn thiếu hoặc lượt tiếp theo; không xuất bản kết quả hoàn chỉnh giả. |
| Khi đủ điều kiện | Hồ sơ còn hiệu lực, đủ lượt bắt buộc đã ký và xác minh trên cùng phiên bản, không có từ chối hay trạng thái kết thúc khác. Sau khi lưu thành công file kết quả, các giá trị SHA-256 và bộ chứng cứ liên kết đúng hồ sơ, hệ thống chuyển sang `Completed` (DEC-07). |
| Postcondition ngoại lệ | Giữ lịch sử quyết định hợp lệ, phân biệt lỗi hoàn tất và lỗi đồng bộ, hiển thị lý do/trạng thái có thể đối soát; không báo thành công giả. |

## 5. Kết quả người dùng mong đợi

### 5.1. Theo dõi tiến trình

Người quản lý xem đúng hồ sơ và phiên bản trong phạm vi được giao. Mỗi lượt hiển thị thứ tự, người ký hoặc vai trò, trạng thái và thời điểm quyết định nếu có. Chỉ tính quyết định hợp lệ trên cùng phiên bản. Sự kiện lặp không làm tăng tiến độ.

| Trạng thái lượt ký | Ý nghĩa đối với người theo dõi |
|---|---|
| Chưa đến lượt | Lượt bắt buộc trước đó chưa ký hợp lệ. Người ký ở lượt này chưa được xem hoặc quyết định với tư cách người ký. |
| Sẵn sàng | Đây là lượt duy nhất đang mở. Người ký còn phải đáp ứng điều kiện về quyền, phiên bản và xác minh trước khi quyết định. |
| Đã ký | Hệ thống đã ghi nhận và xác minh quyết định ký của lượt này. Nếu còn lượt bắt buộc, chỉ mở lượt hợp lệ kế tiếp. |
| Từ chối | Người ký đúng lượt đã từ chối và nêu lý do. Hồ sơ chuyển sang `Rejected`, giữ lịch sử và chặn các lượt sau. |

Ví dụ với tuyến A → B → C, sau khi A ký hợp lệ, A hiển thị **Đã ký**, B **Sẵn sàng** và C **Chưa đến lượt**. Nếu B từ chối, C không được mở lượt. Nếu B ký, hệ thống kiểm tra lại kết quả rồi mới mở C theo S03 → S01 của PMP-36. Người quản lý không thể bỏ qua lượt bắt buộc.

### 5.2. Nhận biết trạng thái và lý do

| Trạng thái / tình huống | Người dùng cần nhận biết |
|---|---|
| Draft | Hồ sơ đang chuẩn bị, chưa thuộc tuyến hoàn tất MF-04. |
| Waiting | Đã phát hành, chờ chữ ký hợp lệ đầu tiên. Gửi lời mời thành công (`Sent`) chỉ là thông tin gửi. |
| Signing | Đã có chữ ký hợp lệ. Hồ sơ còn lượt bắt buộc hoặc đang chờ lưu đủ file và chứng cứ. |
| Completed | Đã đáp ứng đủ DEC-07. Người có quyền có thể tra cứu kết quả và chứng cứ đúng phiên bản. Không thu hồi hoặc sửa lịch sử. |
| Rejected / Expired / Revoked / Cancelled | Kết thúc không thành công; biết lý do theo quyền, không Completed, giữ quyết định đã xảy ra; MF-05 phụ trách. |
| Đủ chữ ký nhưng chưa lưu đủ file hoặc chứng cứ | Giữ `Signing`, không mở thêm lượt hoặc yêu cầu ký lại. Hiển thị nguyên nhân để đối soát và xử lý lại phần còn thiếu khi hồ sơ còn hiệu lực. |
| Đồng bộ lỗi hoặc chưa có phản hồi (ACK) | Hiển thị trạng thái đồng bộ riêng. Không báo đã trả kết quả cho phân hệ nguồn khi chưa có xác nhận. ACK từ hệ thống nguồn không phải điều kiện chuyển Completed nếu đủ điều kiện DEC-07 và hồ sơ còn hiệu lực. Lỗi hoặc thiếu ACK được theo dõi riêng theo DEC-11. |

Theo DEC-06/07/09, hồ sơ `Signing` đã đủ chữ ký nhưng còn thiếu file hoặc chứng cứ vẫn có thể bị thu hồi hợp lệ trước hạn. Đến hạn mà chưa đủ điều kiện hoàn tất thì chuyển sang `Expired`. Cả hai trường hợp đều giữ quyết định đã ghi nhận. `Cancelled` chỉ áp dụng khi hủy nháp.

### 5.3. Tra cứu đúng tài liệu và bộ chứng cứ

Người có quyền cần tra được từ một hồ sơ/phiên bản đến các thông tin sau; không bắt buộc toàn bộ actor thấy mọi dữ liệu.

| Nội dung tra cứu | Kết quả mong đợi | Thành phần PMP-36 |
|---|---|---|
| Hồ sơ / nguồn | Đúng mã hồ sơ, version, trạng thái, thời điểm hoàn tất nếu có; file nguồn giữ nguyên, kiểm được SHA-256 | EV-04-01/02 |
| Tuyến và quyết định | Xác định người ký, vai trò, thứ tự, lượt bắt buộc, quyết định đã xác nhận và thời điểm | EV-04-03/04 |
| Xác minh | Thấy phương thức/kết quả xác minh liên kết quyết định theo quyền; không thấy OTP dạng rõ/token/secret | EV-04-05 |
| File kết quả | Truy xuất file mới đúng hồ sơ/phiên bản; kiểm tra được SHA-256, không ghi đè file gốc | EV-04-06 |
| Audit | Lịch sử sự kiện, actor/role, UTC (hiển thị múi giờ rõ), trước/sau, kết quả/lý do theo quyền | EV-04-07 |
| Liên kết hồ sơ nguồn | Mã nguồn, request/event, version, trạng thái/ACK nếu có tích hợp | EV-04-08 |

Người có quyền có thể tải file và bộ chứng cứ, kiểm tra hash tương ứng (Match/Mismatch/Unavailable theo PMP-36). Nếu không khớp hoặc không kiểm được, cần cảnh báo rõ để đối soát; không tự cập nhật hash nhằm che sai lệch hoặc sửa lịch sử Completed. Append-only ở tầng nghiệp vụ; không tuyên bố bất biến tuyệt đối. Quy cách xuất và thời gian lưu thực tế chờ xác nhận; không mặc định giá trị pháp lý.

**Đề xuất Pending theo DEC-07:** Sau Completed, thông báo kết quả cho các bên có quyền; người ký ngoài có thể nhận liên kết xem/tải file hoàn tất riêng, có thời hạn, phạm vi và xác minh danh tính rõ ràng. Không tái kích hoạt liên kết ký, không cấp quyền ký, sửa hoặc xem chứng cứ ngoài phạm vi. Đây là đề xuất chờ xác nhận, không phải điều kiện nghiệm thu bắt buộc hoặc chính sách đã chốt.

### 5.4. Thông báo ngoại lệ từ góc nhìn người dùng

| Tình huống | Phản hồi mong đợi | Hướng xử lý nghiệp vụ |
|---|---|---|
| Chưa đủ lượt | Biết còn lượt bắt buộc; không thấy Completed | Chờ lượt đúng thứ tự |
| Sai version hoặc kết quả chưa hợp lệ | Biết kết quả không được sử dụng, không lộ dữ liệu trái quyền | Kiểm tra hồ sơ/lượt hiện hành; chuyển người có quyền đối soát |
| Có từ chối/thu hồi/hết hạn/hủy | Biết hồ sơ không hoàn tất và lý do trong phạm vi quyền | Theo MF-05; không cho ký tiếp trên trạng thái terminal |
| Callback lặp | Không xuất hiện chữ ký, lời mời, file hoặc chứng cứ trùng; tiến độ không tăng sai | Kết quả đã xử lý được giữ, cùng key khác payload báo xung đột |
| Xung đột đồng thời | Kết quả hợp lệ đầu tiên được bảo toàn; thao tác không còn hợp lệ bị từ chối | Theo DEC-09, đối soát trạng thái mới nhất |
| Thiếu chứng cứ hoặc lỗi tạo, lưu file khi đã đủ chữ ký | Giữ `Signing` và nêu phần còn thiếu | Chỉ xử lý lại phần lỗi khi còn hiệu lực, không ký lại hoặc tạo lượt mới |
| Đồng bộ không phản hồi | Biết chưa được xác nhận từ hệ thống nguồn, không coi lỗi như hoàn tất tích hợp | Theo dõi ID/trạng thái, đối soát theo hợp đồng PMP-55 |
| Tính năng Sign bị tạm ngưng | Chặn thao tác mới thuộc phạm vi bị tắt và hiển thị lý do theo quyền | Giữ trạng thái, lịch sử và mã tác vụ đang chạy để đối soát khi tính năng được mở lại |
| Phân hệ phụ thuộc bị tắt hoặc gặp lỗi | Chặn thao tác mới cần phân hệ đã tắt. Khi gặp lỗi, nêu rõ bước chưa hoàn thành và tình trạng gửi, nhận | Giữ mã nguồn, mã sự kiện và phiên bản để đối soát. Không tạo bản trùng hoặc báo thành công khi chưa được xác nhận (BRR-35, DEC-11) |
| Truy cập không có quyền | Không tải/xem/export được dữ liệu; thông báo không lộ thông tin nhạy cảm | Yêu cầu quyền theo quy trình nghiệp vụ, không bypass |
| Hash không khớp sau Completed | Cảnh báo toàn vẹn, giữ dấu vết và không sửa lịch sử | Báo người có thẩm quyền điều tra |

Không yêu cầu gửi thêm email/SMS mặc định trong UR này; hình thức hiển thị/thông báo, retry và đối soát chi tiết sẽ được xác định theo FR/NFR/thiết kế và hợp đồng tích hợp.

## 6. Tiêu chí chấp nhận ở góc nhìn người dùng

**Tiêu chí gốc SIG-AC-04:** Chỉ hồ sơ đủ các lượt bắt buộc mới được coi hoàn tất.

CORE-04 còn yêu cầu đủ chứng cứ, không hoàn tất khi có từ chối, tải chứng cứ theo quyền và hash có thể kiểm tra. Bảng dưới là điều kiện quan sát mong đợi để đối chiếu UR với AC hiện hữu, không tạo bộ AC mới, không phải kết quả kiểm thử.

| Bối cảnh | Khi | Kết quả mong đợi | AC PMP-36 |
|---|---|---|---|
| Hồ sơ A → B → C, chỉ A đã ký hợp lệ | Manager xem tiến độ | A đã ký, B sẵn sàng, C chưa đến lượt. Hồ sơ đang `Signing` | AC-04-04, 05 |
| Kết quả sai phiên bản hoặc chưa xác minh | Manager xem sau khi nhận kết quả | Không tính thêm lượt hợp lệ, không mở vượt lượt | AC-04-01–03 |
| A, B, C đủ hợp lệ, không từ chối, file/chứng cứ đã lưu và đủ điều kiện bắt buộc | Manager xem hồ sơ | Completed, có kết quả đúng phiên bản và truy được quyết định | AC-04-08, 10, 13 |
| Một người ký từ chối hợp lệ | Manager xem trạng thái | Lượt đó hiển thị Từ chối. Hồ sơ `Rejected`, lịch sử được giữ và không mở lượt sau | AC-04-07 |
| Đủ lượt nhưng file hoặc chứng cứ còn thiếu | Manager xem kết quả khi hồ sơ còn hiệu lực | Hiển thị `Signing` và nguyên nhân, không mở thêm lượt | AC-04-09, 12, 16 |
| Một sự kiện được gửi lại | Manager tra cứu tiến độ/chứng cứ | Không tăng lượt/file/chứng cứ hoặc lời mời trùng | AC-04-14, 15 |
| Người dùng được cấp quyền | Tra cứu/tải/kiểm hash | Đúng file và version; thông tin trong phạm vi quyền | AC-04-11, 18 |
| Người dùng khác công ty hoặc không quyền | Thử URL/API/export | Không lộ tài liệu hoặc chứng cứ | AC-04-19 |
| Kết quả tích hợp chưa được xác nhận | Manager theo dõi đồng bộ | Không báo đồng bộ thành công, có thông tin đối soát | AC-04-17 |
| Sign hoặc phân hệ cần thiết bị tắt | Người dùng yêu cầu thao tác phụ thuộc | Chặn thao tác mới bị ảnh hưởng, nêu lý do, giữ lịch sử và trạng thái có thể đối soát | BRR-35 của PMP-56, REQUIREMENTS §3 và §7. AC-04-17 liên quan lỗi tích hợp |
| File đã Completed có dấu hiệu thay đổi hoặc không kiểm được | Người có quyền kiểm hash | Cảnh báo Mismatch/Unavailable, audit, không sửa hash/lịch sử | AC-04-20, 23 |
| Chỉ có ký ảnh + OTP theo PoC | Xem kết quả/chứng cứ | Không mô tả thành chữ ký số pháp lý hoặc chứng thư số | AC-04-21 |

Các kịch bản minh họa yêu cầu, chưa được chạy trên Odoo. DEC-03 giới hạn PoC ở ký tuần tự. Giữ tham chiếu AC-04-06 của PMP-36 cho phạm vi ký song song khi đối chiếu SRS, không dùng để nghiệm thu PoC.

## 7. Requirements Traceability Matrix

Chuỗi chính: **SIG-BR-03 (PMP-19) → SIG-UR-04 (PMP-25) → SIG-FR-04 / SIG-MF-04 (PMP-36) → SIG-RQ-CORE-04 / SIG-AC-04**.

Các hàng đều thuộc chuỗi trên. Mã BRR/DEC dưới đây viết tắt SIG-G0-BRR/DEC từ PMP-56; FR/AC viết tắt các mã SIG-FR-04-xx/SIG-AC-04-xx hiện hữu của PMP-36.

| Nhu cầu | Căn cứ BRR / DEC | MF / FR chi tiết PMP-36 | AC chi tiết PMP-36 |
|---|---|---|---|
| Biết kết quả lượt đúng người/lượt/version | BRR-19; DEC-03/05 | S01; FR-04-01, 06, 09 | AC-04-01–03 |
| Biết còn lượt và điều kiện hoàn tất | BRR-20/27, DEC-03/06/07 | S02–S03, FR-04-02, 03, 07, 09 | AC-04-04, 05, 07, 13 |
| Tra cứu file kết quả và chứng cứ | BRR-21/22; DEC-07 | S04–S05; FR-04-04–07, 11 | AC-04-08–13, 18 |
| Nhận biết trùng/xung đột và giữ lịch sử | BRR-23/29; DEC-09 | S01–S05; FR-04-08, 09 | AC-04-14, 15 |
| Biết lỗi lưu, lỗi đồng bộ và thao tác bị tạm ngưng | BRR-24/32/35, DEC-07/11 | S05, FR-04-07–10 | AC-04-16, 17. Tạm ngưng theo REQUIREMENTS §3, §7 |
| Tra cứu theo quyền, audit, bí mật, kiểm hash | BRR-30/31/33; DEC-07/08 | S01–S05, sau S05; FR-04-06, 11, 12 | AC-04-18–20, 22, 23 |
| Nhận biết giới hạn về chứng cứ/ký | BRR-34; DEC-10 | S04–S05; FR-04-04, 06, 12 | AC-04-21 |

**Phần giao với MF-05.** BRR-27 bảo toàn quyết định cũ khi thu hồi. BRR-29 yêu cầu xử lý nguyên tử xung đột giữa ký và thu hồi. MF-05 xử lý sự kiện kết thúc. MF-04 dùng kết quả đã xác nhận để hiển thị tiến độ và chứng cứ, không tự thay đổi quyết định.

Tài liệu PMP-36 mục 10–15 là nơi đặc tả FR, các bước, alternative/exception flow, dữ liệu, AC chi tiết, sơ đồ và test scenarios. UR chỉ xác nhận nhu cầu; không thay thế các artifact đó.

## 8. Đối chiếu baseline và giới hạn

| Nguồn/chênh lệch | Quy tắc áp dụng trong PMP-25 | Việc cần làm tiếp |
|---|---|---|
| PMP-56 trên `main` (PR #20, `9297bb8`, 30/12/2026) | Dùng chính sách nhóm thống nhất cho phân tích và thiết kế PoC. Tham chiếu v0.6 trong mô tả Jira là căn cứ trước khi merge. | Chờ xác nhận của chủ nghiệp vụ trước khi triển khai chính thức. G0 chưa Passed. |
| PMP-36 S03/AF-04-05/AC-04-06 có ký song song | Chỉ ký tuần tự theo DEC-03; không đưa nhánh song song vào phạm vi PoC | Ghi rõ scope khi hợp nhất RTM/SRS; owner/reviewer quyết định đồng bộ đặc tả |
| PMP-36 AC-04-13 và AF-04-12 còn chưa đồng bộ điều kiện tích hợp/ACK | Theo DEC-07/11 của PMP-56, chỉ điều kiện hoàn tất ký (đủ các lượt bắt buộc hợp lệ trên cùng phiên bản, không từ chối/trạng thái kết thúc khác, hồ sơ còn hiệu lực, file kết quả mới và bộ chứng cứ lưu đủ, hash/link đúng) quyết định Completed; ACK nguồn không phải điều kiện bắt buộc. Không báo đồng bộ thành công khi thiếu ACK. | Ghi nhận chênh lệch để owner cập nhật PMP-36 riêng và đối chiếu PMP-55; không thay đổi artifact đã merge trong phạm vi PMP-25. |
| PMP-36 còn nêu một số điểm G0 về quyền, hash và lưu trữ | DEC-07/08/09/11 quy định SHA-256, chứng cứ ghi nối tiếp, kiểm tra quyền tại máy chủ và chống trùng trong thiết kế PoC. | Chưa có kết quả kiểm thử các cơ chế này. |
| Documents là đích lưu theo yêu cầu nguồn | Lưu nội bộ qua `ir.attachment` chưa chứng minh đã chuyển file sang Documents. Theo dõi trạng thái trả kết quả riêng theo DEC-11. | PMP-55 làm rõ liên kết, ACK và xử lý lại. Không tự đặt thêm điều kiện ACK cho `Completed`. |
| PMP-36 PR #26 đã merged ngày 27/12/2026 | Sử dụng artifact đã tích hợp làm căn cứ đối chiếu | Bảo đảm nhất quán khi review PMP-25 |
| Chính sách lưu/định dạng xuất/backup chưa xác nhận | Tra cứu theo quyền và kiểm toàn vẹn là nhu cầu; không tự chọn retention pháp lý | Chủ nghiệp vụ/quản trị dữ liệu, NFR PMP-54 xác nhận |
| Đề xuất nhận file hoàn tất theo DEC-07 | Pending: thông báo kết quả và liên kết đọc/tải riêng cho người ký ngoài; không tái dùng liên kết ký | Chờ xác nhận trước khi đưa vào yêu cầu triển khai. |
| Ký ảnh, OTP và bằng chứng không đồng nghĩa ký số | Người dùng được thông tin đúng mức xác minh; không tuyên bố chứng thư/tuân thủ | DEC-10; ký số ngoài phạm vi PoC |

## 9. Căn cứ và tài liệu tham chiếu

- [Jira PMP-25](https://dinhthanh413.atlassian.net/browse/PMP-25) và [PMP-19](https://dinhthanh413.atlassian.net/browse/PMP-19). Bản SIG-BR-03 v0.3 Revised for Review trên branch `PMP-19-sig-br-03`, [commit `79a8ad2`](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/79a8ad2ec4924fc3a5f10edceba8a0cf40d5d5d1/docs/SRS/PMP-19-SIG-BR-03.md), [PR #43](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/43) đang mở; chưa coi là baseline đã nghiệm thu.
- Odoo.zip: Odoo/Sign/REQUIREMENTS.md, bản chuyển thể 16/12/2026: mục 3–4, 6 SIG-MF-04 và SIG-AC-04, mục 7–8, 12 SIG-RQ-CORE-04.
- [PMP-56 · 30/12/2026 · `9297bb8`](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/9297bb8c1cc4ac29ef986c76f402a6aecf20a759/docs/SRS/PMP-56-Business-Policy-G0.md), [PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20) đã merge vào `main`. Đối chiếu DEC-03/05–11, BRR-19–24, BRR-27/29 và BRR-30–35. Các nguồn tham khảo doanh nghiệp được liệt kê ở mục 11 của PMP-56.
- [PMP-36 v0.1, commit c00ddcb](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/c00ddcb74a741f286d72b1b5f45008e7c6494ba7/docs/SRS/PMP-36-SIG-UR-04.md): mục 6–7, 10–16; [PR #26](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/26), cùng sơ đồ .drawio/.svg; review Approve đã quan sát trên GitHub.
- CNPM_2026_MASTER_WORKING_STANDARD_v3.docx, quy chuẩn tách BR/UR/MF và quy trình review.

## 10. Checklist review và bàn giao

- [x] Soạn actor, user story, giá trị, trigger, pre/postcondition, quyền theo hồ sơ.
- [x] Đối chiếu trạng thái, đủ lượt/chứng cứ, file/hash, ngoại lệ và AC gốc.
- [x] Đối chiếu BR → UR → FR/MF/RQ/AC với PMP-36 và PMP-56 tại `9297bb8`, ghi rõ phần giao với MF-05.
- [x] Tạo branch, commit và PR riêng cho PMP-25.
- [x] Cập nhật liên kết PR và thông tin bàn giao trên Jira.
- [ ] Đồng bộ căn cứ PMP-56 trên Jira sau khi nhóm xác nhận bản chỉnh. Mô tả hiện vẫn dẫn v0.6.
- [ ] Thành xác nhận nhu cầu phù hợp nghiệp vụ; đối chiếu lại PMP-19 khi PR #43 nghiệm thu.
- [ ] Reviewer Nguyễn Thiên Phúc xác nhận tài liệu UR nhất quán và không lặp PMP-36.
- [ ] Tích hợp theo quy trình và chỉ chuyển Done khi đạt điều kiện bàn giao.

**Thông tin bàn giao:**

- Branch: `PMP-25-sig-ur-04`
- PR: [#44](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/44)
- Jira: [PMP-25](https://dinhthanh413.atlassian.net/browse/PMP-25)
- Reviewer: Nguyễn Thiên Phúc.
- Jira ngày 02/01/2027 đang ở In Progress. Chưa có nghiệm thu bản chỉnh này.

## 11. Change Log

| Version | Ngày | Thay đổi | Trạng thái |
|---|---|---|---|
| v0.1 | 27/12/2026 | Bản nháp UR dựa trên PMP-19, yêu cầu nguồn, PMP-56 v0.6 và PMP-36 v0.1; RTM và chênh lệch baseline | Draft for Review |
| v0.2 | 28/12/2026 | Cập nhật metadata, trạng thái Jira/PR, thông tin tích hợp PMP-36 và chuẩn hóa dẫn chiếu baseline PMP-56 v0.6; không thay đổi phạm vi yêu cầu nghiệp vụ | In Review |
| v0.2 | 31/12/2026 | Chỉnh theo review của Phúc. Bổ sung bốn trạng thái lượt, ngoại lệ BRR-35, ranh giới với MF-05 và tham chiếu PMP-19. Đồng bộ điều kiện hoàn tất, trạng thái đồng bộ và baseline PMP-56 đã merge. | Bản nháp chờ review lại |
| v0.2 | 01/01/2027 | Cập nhật dẫn chiếu PMP-19 v0.3, ranh giới Pending nhận file hoàn tất theo DEC-07 và trạng thái G0 theo PMP-56 đã merge; giữ phạm vi UR và mã truy vết. | Revised for Review |
| v0.2 | 02/01/2027 | Làm rõ Completed độc lập ACK, ghi chênh lệch PMP-36 AC-04-13/AF-04-12 và sửa tham chiếu AC-04-19/21 tại mục 6 theo feedback. | Revised for Review |

Tài liệu chỉ đặc tả yêu cầu người dùng và đối chiếu baseline thiết kế PoC. Chưa thực hiện kiểm thử trên Odoo, chưa xác nhận kết quả runtime, chưa có xác nhận chính thức của chủ nghiệp vụ hoặc phê duyệt reviewer.


