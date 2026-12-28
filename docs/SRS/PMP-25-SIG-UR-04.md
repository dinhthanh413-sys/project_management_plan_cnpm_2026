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
| Phiên bản | v0.2 – In Review |
| Ngày lập | 27/12/2026 |
| Business Requirement | SIG-BR-03 (PMP-19, bản nháp v0.1 đồng hành) |
| User Requirement | SIG-UR-04 |
| FR / MF / RQ / AC | SIG-FR-04 / SIG-MF-04 / SIG-RQ-CORE-04 / SIG-AC-04 (PMP-36) |
| Baseline | Odoo 19 Community; custom Sign dự kiến |
| Gate G0 | Conditional Go cho Software Design; implementation Pending; quyết định Adopted for PoC, chưa Confirmed |
| Bàn giao dự kiến | docs/SRS/PMP-25-SIG-UR-04.md |
| Trạng thái thực tế | Jira In Review; PR #44 Open; chờ reviewer nghiệm thu |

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
| Postcondition khi đủ điều kiện | Hồ sơ Completed khi đủ lượt hợp lệ, không từ chối/terminal bất thường và file/chứng cứ bắt buộc đã lưu hợp lệ; người có quyền truy được kết quả và kiểm tra hash. |
| Postcondition ngoại lệ | Giữ lịch sử quyết định hợp lệ, phân biệt lỗi hoàn tất và lỗi đồng bộ, hiển thị lý do/trạng thái có thể đối soát; không báo thành công giả. |

## 5. Kết quả người dùng mong đợi

### 5.1. Theo dõi tiến trình

Người quản lý có thể nhận biết hồ sơ/phiên bản đang xem, trạng thái, lượt ký bắt buộc đã hoàn thành và còn lại; thấy đúng người/lượt hoặc vai trò trong phạm vi quyền. Hệ thống chỉ tính quyết định hợp lệ, không tính sự kiện lặp hay sai phiên bản thành một lượt bổ sung.

Baseline v0.6 chỉ hỗ trợ ký tuần tự. Khi lượt trước hoàn thành hợp lệ, lượt kế được mở; nếu chưa đủ, vẫn chờ lượt ký. Người quản lý không tự bỏ qua lượt, không bấm hoàn tất để thay thế điều kiện nghiệp vụ. Sự kiện lượt mới đưa luồng trở lại xác nhận kết quả, phù hợp S03 → S01 của PMP-36.

### 5.2. Nhận biết trạng thái và lý do

| Trạng thái / tình huống | Người dùng cần nhận biết |
|---|---|
| Draft | Hồ sơ đang chuẩn bị, chưa thuộc tuyến hoàn tất MF-04. |
| Waiting/Sent | Chờ người ký thực hiện lượt hiện tại; không Completed. |
| Signing | Đang tiến hành; biết còn lượt hoặc bước hoàn tất chưa đáp ứng. |
| Completed | Đủ lượt hợp lệ và chứng cứ bắt buộc đã lưu; truy được kết quả đúng version, không thu hồi lịch sử. |
| Rejected / Expired / Revoked / Cancelled | Kết thúc không thành công; biết lý do theo quyền, không Completed, giữ quyết định đã xảy ra; MF-05 phụ trách. |
| Thiếu chứng cứ / lỗi lưu kết quả | Chưa hoàn tất nếu điều kiện bắt buộc chưa đạt; hiển thị lý do và hướng đối soát, không công nhận bản lỗi là kết quả. |
| Tích hợp lỗi/chưa ACK | Trạng thái đồng bộ tách biệt; không báo thành công. Nếu ACK là điều kiện bắt buộc thì chưa Completed. Nếu không, vẫn bảo toàn kết quả nghiệp vụ đã xác nhận và đối soát riêng. Điều kiện cụ thể chờ PMP-55/chủ nghiệp vụ. |

Waiting/Sent thể hiện thuật ngữ baseline PMP-56; PMP-36 v0.1 gọi Waiting và chưa liệt kê Cancelled. Không tạo thêm state kỹ thuật cho lỗi lưu/tích hợp tại UR; thiết kế trạng thái chi tiết thuộc PMP-36/SWD.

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

### 5.4. Thông báo ngoại lệ từ góc nhìn người dùng

| Tình huống | Phản hồi mong đợi | Hướng xử lý nghiệp vụ |
|---|---|---|
| Chưa đủ lượt | Biết còn lượt bắt buộc; không thấy Completed | Chờ lượt đúng thứ tự |
| Sai version hoặc kết quả chưa hợp lệ | Biết kết quả không được sử dụng, không lộ dữ liệu trái quyền | Kiểm tra hồ sơ/lượt hiện hành; chuyển người có quyền đối soát |
| Có từ chối/thu hồi/hết hạn/hủy | Biết hồ sơ không hoàn tất và lý do trong phạm vi quyền | Theo MF-05; không cho ký tiếp trên trạng thái terminal |
| Callback lặp | Không xuất hiện chữ ký, lời mời, file hoặc chứng cứ trùng; tiến độ không tăng sai | Kết quả đã xử lý được giữ, cùng key khác payload báo xung đột |
| Xung đột đồng thời | Kết quả hợp lệ đầu tiên được bảo toàn; thao tác không còn hợp lệ bị từ chối | Theo DEC-09, đối soát trạng thái mới nhất |
| Thiếu bằng chứng hoặc tạo/lưu file lỗi | Không công bố hồ sơ Completed; hiển thị lý do và khả năng đối soát | Báo người có quyền xử lý/khôi phục; không bắt người ký ký lại nếu chưa có căn cứ |
| Đồng bộ không phản hồi | Biết chưa được xác nhận từ hệ thống nguồn, không coi lỗi như hoàn tất tích hợp | Theo dõi ID/trạng thái, đối soát theo hợp đồng PMP-55 |
| Truy cập không có quyền | Không tải/xem/export được dữ liệu; thông báo không lộ thông tin nhạy cảm | Yêu cầu quyền theo quy trình nghiệp vụ, không bypass |
| Hash không khớp sau Completed | Cảnh báo toàn vẹn, giữ dấu vết và không sửa lịch sử | Báo người có thẩm quyền điều tra |

Không yêu cầu gửi thêm email/SMS mặc định trong UR này; hình thức hiển thị/thông báo, retry và đối soát chi tiết sẽ được xác định theo FR/NFR/thiết kế và hợp đồng tích hợp.

## 6. Tiêu chí chấp nhận ở góc nhìn người dùng

**Tiêu chí gốc SIG-AC-04:** Chỉ hồ sơ đủ các lượt bắt buộc mới được coi hoàn tất.

CORE-04 còn yêu cầu đủ chứng cứ, không hoàn tất khi có từ chối, tải chứng cứ theo quyền và hash có thể kiểm tra. Bảng dưới là điều kiện quan sát mong đợi để đối chiếu UR với AC hiện hữu, không tạo bộ AC mới, không phải kết quả kiểm thử.

| Bối cảnh | Khi | Kết quả mong đợi | AC PMP-36 |
|---|---|---|---|
| Hồ sơ A → B → C, chỉ A đã ký hợp lệ | Manager xem tiến độ | Thấy B là lượt kế/đang chờ; chưa Completed | AC-04-04, 05 |
| Kết quả sai phiên bản hoặc chưa xác minh | Manager xem sau khi nhận kết quả | Không tính thêm lượt hợp lệ, không mở vượt lượt | AC-04-01–03 |
| A, B, C đủ hợp lệ, không từ chối, file/chứng cứ đã lưu và đủ điều kiện bắt buộc | Manager xem hồ sơ | Completed, có kết quả đúng phiên bản và truy được quyết định | AC-04-08, 10, 13 |
| Một ký từ chối hoặc hồ sơ terminal bất thường | Manager xem trạng thái | Không Completed; lý do/lịch sử được bảo toàn theo quyền | AC-04-07, 15 |
| Đủ lượt nhưng file/chứng cứ thiếu hoặc lỗi lưu | Manager xem kết quả | Chưa Completed; có lý do để xử lý | AC-04-09, 12, 16 |
| Một sự kiện được gửi lại | Manager tra cứu tiến độ/chứng cứ | Không tăng lượt/file/chứng cứ hoặc lời mời trùng | AC-04-14, 15 |
| Người dùng được cấp quyền | Tra cứu/tải/kiểm hash | Đúng file và version; thông tin trong phạm vi quyền | AC-04-11, 18 |
| Người dùng khác công ty hoặc không quyền | Thử URL/API/export | Không lộ tài liệu hoặc chứng cứ | AC-04-19, 22 |
| Kết quả tích hợp chưa được xác nhận | Manager theo dõi đồng bộ | Không báo đồng bộ thành công; có thông tin đối soát | AC-04-17 |
| File đã Completed có dấu hiệu thay đổi hoặc không kiểm được | Người có quyền kiểm hash | Cảnh báo Mismatch/Unavailable, audit, không sửa hash/lịch sử | AC-04-20, 23 |
| Chỉ có ký ảnh + OTP theo PoC | Xem kết quả/chứng cứ | Không mô tả thành chữ ký số pháp lý hoặc chứng thư số | AC-04-21, 22 |

Kịch bản A/B/C chỉ là dữ liệu minh họa, không phải ca test đã thực hiện. Không dùng AC-04-06 (ký song song) làm tiêu chí PoC vì DEC-03 v0.6 đã giới hạn tuần tự; giữ truy vết phạm vi nguồn cho SRS master.

## 7. Requirements Traceability Matrix

Chuỗi chính: **SIG-BR-03 (PMP-19) → SIG-UR-04 (PMP-25) → SIG-FR-04 / SIG-MF-04 (PMP-36) → SIG-RQ-CORE-04 / SIG-AC-04**.

Các hàng đều thuộc chuỗi trên. Mã BRR/DEC dưới đây viết tắt SIG-G0-BRR/DEC từ PMP-56; FR/AC viết tắt các mã SIG-FR-04-xx/SIG-AC-04-xx hiện hữu của PMP-36.

| Nhu cầu | Căn cứ BRR / DEC | MF / FR chi tiết PMP-36 | AC chi tiết PMP-36 |
|---|---|---|---|
| Biết kết quả lượt đúng người/lượt/version | BRR-19; DEC-03/05 | S01; FR-04-01, 06, 09 | AC-04-01–03 |
| Biết còn lượt và điều kiện hoàn tất | BRR-20/27; DEC-03/06 | S02–S03; FR-04-02, 03, 07, 09 | AC-04-04, 05, 07, 13 |
| Tra cứu file kết quả và chứng cứ | BRR-21/22; DEC-07 | S04–S05; FR-04-04–07, 11 | AC-04-08–13, 18 |
| Nhận biết trùng/xung đột và giữ lịch sử | BRR-23/29; DEC-09 | S01–S05; FR-04-08, 09 | AC-04-14, 15 |
| Biết lỗi lưu, lỗi đồng bộ và kết quả nguồn | BRR-24/32/35; DEC-11 | S05; FR-04-07–10 | AC-04-16, 17 |
| Tra cứu theo quyền, audit, bí mật, kiểm hash | BRR-30/31/33; DEC-07/08 | S01–S05, sau S05; FR-04-06, 11, 12 | AC-04-18–20, 22, 23 |
| Nhận biết giới hạn về chứng cứ/ký | BRR-34; DEC-10 | S04–S05; FR-04-04, 06, 12 | AC-04-21 |

Tài liệu PMP-36 mục 10–15 là nơi đặc tả FR, các bước, alternative/exception flow, dữ liệu, AC chi tiết, sơ đồ và test scenarios. UR chỉ xác nhận nhu cầu; không thay thế các artifact đó.


## 8. Đối chiếu baseline và giới hạn

| Nguồn/chênh lệch | Quy tắc áp dụng trong PMP-25 | Việc cần làm tiếp |
|---|---|---|
| PMP-56 v0.6 (commit fd430e1) | Sử dụng làm baseline thiết kế PoC | Adopted for PoC chưa đồng nghĩa với Confirmed bởi chủ nghiệp vụ |
| PMP-36 S03/AF-04-05/AC-04-06 có ký song song | Chỉ ký tuần tự theo DEC-03; không đưa nhánh song song vào phạm vi PoC | Ghi rõ scope khi hợp nhất RTM/SRS; owner/reviewer quyết định đồng bộ đặc tả |
| PMP-36 Pending G0 cho quyền/hash/lưu trữ | DEC-07/08/09/11 đã có lựa chọn thiết kế: SHA-256, append-only, 4 role, default deny, chống trùng, custom Sign | Chưa được phép implementation chính sách, chưa xác nhận ACL/hash/race; giữ Pending/Deferred cho phần chưa xác nhận |
| Documents là đích yêu cầu nguồn | Gap/Pending trên Community; ir.attachment chỉ là phương án thiết kế lưu nội bộ | PMP-55 làm rõ tích hợp, ACK, retry, điều kiện kết thúc; không xem mock là E2E |
| PMP-36 PR #26 đã merged ngày 27/12/2026 | Sử dụng artifact đã tích hợp làm căn cứ đối chiếu | Bảo đảm nhất quán khi review PMP-25 |
| Chính sách lưu/định dạng xuất/backup chưa xác nhận | Tra cứu theo quyền và kiểm toàn vẹn là nhu cầu; không tự chọn retention pháp lý | Chủ nghiệp vụ/quản trị dữ liệu, NFR PMP-54 xác nhận |
| Ký ảnh, OTP và bằng chứng không đồng nghĩa ký số | Người dùng được thông tin đúng mức xác minh; không tuyên bố chứng thư/tuân thủ | DEC-10; ký số ngoài phạm vi PoC |

## 9. Căn cứ và tài liệu tham chiếu

- [Jira PMP-25](https://dinhthanh413.atlassian.net/browse/PMP-25) và [PMP-19](https://dinhthanh413.atlassian.net/browse/PMP-19); BR đồng hành v0.1 dự kiến docs/SRS/PMP-19-SIG-BR-03.md.
- Odoo.zip: Odoo/Sign/REQUIREMENTS.md, bản chuyển thể 16/12/2026: mục 3–4, 6 SIG-MF-04 và SIG-AC-04, mục 7–8, 12 SIG-RQ-CORE-04.
- [PMP-56 v0.6, commit fd430e1](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/fd430e1512a3707039ab9a7440146ce12e10b847/docs/SRS/PMP-56-Business-Policy-G0.md): BRR-19–24, 27, 30–32; DEC-03/07–09/11, 7.4; [PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20). Các doanh nghiệp/sản phẩm tham chiếu giữ theo PMP-56 mục 3.5 và PMP-19 (FPT IS, Nestlé Việt Nam, Odoo).
- [PMP-36 v0.1, commit c00ddcb](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/blob/c00ddcb74a741f286d72b1b5f45008e7c6494ba7/docs/SRS/PMP-36-SIG-UR-04.md): mục 6–7, 10–16; [PR #26](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/26), cùng sơ đồ .drawio/.svg; review Approve đã quan sát trên GitHub.
- CNPM_2026_MASTER_WORKING_STANDARD_v3.docx, quy chuẩn tách BR/UR/MF và quy trình review.

## 10. Checklist review và bàn giao

- [x] Soạn actor, user story, giá trị, trigger, pre/postcondition, quyền theo hồ sơ.
- [x] Đối chiếu trạng thái, đủ lượt/chứng cứ, file/hash, ngoại lệ và AC gốc.
- [x] Truy vết BR → UR → FR/MF/RQ/AC, đối chiếu PMP-36 và chênh lệch v0.6.
- [x] Tạo branch, commit và PR riêng cho PMP-25.
- [x] Cập nhật liên kết PR và thông tin bàn giao trên Jira.
- [x] Đồng bộ thông tin phiên bản v0.2 và baseline PMP-56 trên Jira.
- [ ] Thành xem và xác nhận nhu cầu phù hợp nghiệp vụ, đồng bộ bản PMP-19 sau review.
- [ ] Reviewer Nguyễn Thiên Phúc xác nhận tài liệu UR nhất quán và không lặp PMP-36.
- [ ] Tích hợp theo quy trình và chỉ chuyển Done khi đạt điều kiện bàn giao.

**Thông tin bàn giao:**

- Branch: `PMP-25-sig-ur-04`
- PR: [#44](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/44)
- Jira: [PMP-25](https://dinhthanh413.atlassian.net/browse/PMP-25)
- Reviewer: Nguyễn Thiên Phúc.
- Trạng thái: In Review – chờ nghiệm thu.

## 11. Change Log

| Version | Ngày | Thay đổi | Trạng thái |
|---|---|---|---|
| v0.1 | 27/12/2026 | Bản nháp UR dựa trên PMP-19, yêu cầu nguồn, PMP-56 v0.6 và PMP-36 v0.1; RTM và chênh lệch baseline | Draft for Review |
| v0.2 | 28/12/2026 | Cập nhật metadata, trạng thái Jira/PR, thông tin tích hợp PMP-36 và chuẩn hóa dẫn chiếu baseline PMP-56 v0.6; không thay đổi phạm vi yêu cầu nghiệp vụ | In Review |

Tài liệu chỉ đặc tả yêu cầu người dùng và đối chiếu baseline thiết kế PoC. Chưa thực hiện kiểm thử trên Odoo, chưa xác nhận kết quả runtime, chưa có xác nhận chính thức của chủ nghiệp vụ hoặc phê duyệt reviewer.
