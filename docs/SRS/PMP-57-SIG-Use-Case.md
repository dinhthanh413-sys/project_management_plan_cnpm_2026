# PMP-57 – Mô hình và đặc tả Use Case phân hệ Sign

| Thuộc tính | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-57 |
| Người thực hiện | Trần Đình Thành |
| Phiên bản | v0.1 – Draft for Review |
| Phạm vi | SIG-MF-01 đến SIG-MF-07 |
| Căn cứ | Odoo/Sign/REQUIREMENTS.md; PMP-56 baseline trên main (9297bb8); các BR/UR/MF tương ứng |

## 1. Mục tiêu và ranh giới

Mô hình hóa mục tiêu của người dùng khi tương tác với Sign. Phạm vi gồm điều phối ký tuần tự bằng ảnh chữ ký xác thực OTP, tra cứu chứng cứ, xử lý kết thúc hồ sơ và hai chức năng AI hỗ trợ trước ký. Sign Core Go cho phân tích/thiết kế PoC; AI Conditional Go cho thiết kế và chuẩn bị dữ liệu, No-Go cho huấn luyện khi chưa đủ điều kiện; G0 chưa Passed. Không khẳng định đã triển khai, kiểm thử hoặc phê duyệt nghiệp vụ chính thức.

Biên hệ thống là phân hệ Sign trong Odoo, gồm xử lý tự động, queue, worker và AI nội bộ theo phạm vi yêu cầu; chúng không phải actor. Documents, Employees, Sales, Purchase và dịch vụ email/SMS là hệ thống hỗ trợ ngoài biên khi có tích hợp xác định; chi tiết interface thuộc PMP-55, không mặc định đã tích hợp. Không đưa người duyệt PR GitHub vào actor nghiệp vụ.

## 2. Tác nhân

| Actor | Mục tiêu và giới hạn |
|---|---|
| Requester | Tạo/sửa nháp, phát hành, cấp lại, gia hạn, hủy/thu hồi và tra cứu trong phạm vi hồ sơ mình sở hữu và quyền nguồn. |
| Manager | Quản lý trong phạm vi được phân công; không ký thay; xuất chứng cứ cần quyền tương ứng. |
| Signer | Xem, ký hoặc từ chối đúng lượt, đúng người và phiên bản. |
| Signer nội bộ | Chuyên biệt hóa Signer: đăng nhập Odoo, kiểm quyền; OTP khi ký, không OTP bổ sung khi từ chối. |
| Signer bên ngoài | Chuyên biệt hóa Signer: lời mời hợp lệ và OTP trước xem; khi ký/từ chối cần kết quả OTP còn hiệu lực. |
| Người yêu cầu AI | Có quyền nguồn và quyền yêu cầu AI; vai trò có thể do Requester/Signer/Manager đảm nhận nếu được cấp quyền. |
| Reviewer AI | Được ủy quyền review, sửa, chấp nhận hoặc từ chối đề nghị; không ký thay. |
| Administrator | Cấu hình kỹ thuật, không mặc định có quyền đọc/ký/xuất; mục tiêu vận hành cấu hình không nằm trong 7 luồng đang mô hình hóa. |

## 3. Use Case cấp 1

![Use Case tổng quan](diagrams/PMP-57-UC-L1.svg)

Bảy UC tổng quan là nhóm mục tiêu, không biểu diễn thứ tự xử lý. Generalization đi từ Signer nội bộ/bên ngoài tới Signer. Association là đường tương tác, không biểu diễn luồng dữ liệu. Việc tự động chuyển trạng thái, hết hạn, kiểm tra toàn tuyến hoặc gửi thông báo được mô tả trong đặc tả, không vẽ System tự làm actor của chính nó.

## 4. Use Case cấp 2 và đặc tả

UC-03.2 «include» UC-03.3 vì mỗi quyết định ký đều phải kiểm tra xác minh hợp lệ (không đồng nghĩa nhập OTP lần nữa). UC-04.2 «extend» UC-04.1 tại điểm người dùng chọn tải; tra cứu có thể hoàn tất không tải. Association không có mũi tên.

### 4.1. UC-01 – Chuẩn bị hồ sơ và tuyến ký

![UC cấp 2 MF-01](diagrams/PMP-57-UC-MF-01.svg)

Truy vết chính: SIG-BR-01 → SIG-UR-01 → SIG-FR-01 / SIG-MF-01 / SIG-AC-01; PMP-17, PMP-22, PMP-33; DEC-03, DEC-05, DEC-08; BRR-01–06, 30, 31.

#### UC-01.1 – Tạo hoặc sửa hồ sơ nháp

- **Tác nhân:** Requester; Manager có quyền.
- **Mục tiêu:** Tạo hoặc sửa hồ sơ nháp.
- **Kích hoạt:** Có tài liệu cần ký.
- **Tiền điều kiện:** Có quyền tạo/sửa Draft và dùng tài liệu nguồn.
- **Luồng chính:** Chọn đúng phiên bản; ghi SHA-256, mục đích và người khởi tạo; khai báo người ký, vai trò, thứ tự, vị trí, trường bắt buộc, phương thức OTP và thời hạn; kiểm tra và lưu nháp.
- **Hậu điều kiện:** Draft gắn phiên bản và tuyến ký; chưa mở lượt.
- **Ngoại lệ:** File thay đổi: chọn lại bản ổn định; người ký lỗi: yêu cầu sửa; sai quyền: chặn.

### 4.2. UC-02 – Phát hành lời mời và xác minh

![UC cấp 2 MF-02](diagrams/PMP-57-UC-MF-02.svg)

Truy vết chính: SIG-BR-02 → SIG-UR-02 → SIG-FR-02 / SIG-MF-02 / SIG-AC-02; PMP-18, PMP-23, PMP-34; DEC-01, DEC-02, DEC-03, DEC-04, DEC-05, DEC-08; BRR-07–14, 30, 31.

#### UC-02.1 – Phát hành hồ sơ và lời mời

- **Tác nhân:** Requester; Manager có quyền.
- **Mục tiêu:** Phát hành hồ sơ và lời mời.
- **Kích hoạt:** Người có quyền chọn phát hành.
- **Tiền điều kiện:** Draft đầy đủ, đúng quyền, tuyến hợp lệ, phương thức xác minh và hạn đã cấu hình.
- **Luồng chính:** Kiểm tra dữ liệu, quyền, phiên bản và checksum; chuyển Waiting, chỉ mở lượt đầu; phát hành lời mời đúng người/lượt/phiên bản; gửi theo kênh và ghi audit.
- **Hậu điều kiện:** Waiting; một lượt sẵn sàng; lời mời có hạn không vượt hạn hồ sơ.
- **Ngoại lệ:** Không đủ điều kiện: không phát hành; lỗi gửi: ghi nhận, cho phép cấp lại; Sent chỉ là trạng thái gửi.

#### UC-02.2 – Xác minh quyền truy cập lượt ký

- **Tác nhân:** Signer nội bộ; Signer bên ngoài.
- **Mục tiêu:** Xác minh quyền truy cập lượt ký.
- **Kích hoạt:** Mở yêu cầu ký.
- **Tiền điều kiện:** Hồ sơ và lượt còn hiệu lực, người đúng lượt.
- **Luồng chính:** Nội bộ: đăng nhập Odoo, kiểm quyền và phiên bản; bên ngoài: kiểm lời mời và OTP thành công trước khi cấp quyền xem; gắn kết quả xác minh với người, hồ sơ, phiên bản, lượt.
- **Hậu điều kiện:** Cấp quyền xem đúng phạm vi hoặc từ chối.
- **Ngoại lệ:** OTP sai/hết hạn: không cấp quyền; OTP dùng một lần; mặc định 5 phút, 5 lần sai, gửi lại cách ít nhất 60 giây; đề xuất giới hạn bổ sung và phiên xem 30 phút vẫn Pending.

#### UC-02.3 – Cấp lại lời mời

- **Tác nhân:** Requester; Manager có quyền.
- **Mục tiêu:** Cấp lại lời mời.
- **Kích hoạt:** Lời mời bị mất, hết hạn hoặc gửi lỗi.
- **Tiền điều kiện:** Hồ sơ còn hiệu lực, đúng lượt đang mở, người yêu cầu có quyền.
- **Luồng chính:** Kiểm lại quyền và trạng thái; vô hiệu token cũ; cấp lời mời mới cho cùng lượt, người và phiên bản; ghi audit.
- **Hậu điều kiện:** Lời mời cũ không dùng được; không tạo lượt hoặc quyết định mới.
- **Ngoại lệ:** Hồ sơ đã kết thúc hoặc sai quyền: chặn; hết hạn OTP/lời mời không tự làm hồ sơ Expired.

### 4.3. UC-03 – Xem và thực hiện quyết định ký

![UC cấp 2 MF-03](diagrams/PMP-57-UC-MF-03.svg)

Truy vết chính: SIG-BR-02 → SIG-UR-03 → SIG-FR-03 / SIG-MF-03 / SIG-AC-03; PMP-18, PMP-24, PMP-35; DEC-01, DEC-02, DEC-03, DEC-05, DEC-06, DEC-09; BRR-09, 13–18, 25, 30, 31.

#### UC-03.1 – Xem tài liệu được giao

- **Tác nhân:** Signer.
- **Mục tiêu:** Xem tài liệu được giao.
- **Kích hoạt:** Mở hồ sơ được giao.
- **Tiền điều kiện:** Đúng người, quyền, lượt, phiên bản và điều kiện xem theo UC-02.2.
- **Luồng chính:** Kiểm quyền tại máy chủ; hiển thị đúng tài liệu, vị trí, phương thức ký ảnh xác thực OTP và mức xác minh.
- **Hậu điều kiện:** Hiển thị đúng phạm vi; không ghi quyết định ký.
- **Ngoại lệ:** Token hết hạn, quyền bị thu hồi hoặc nguồn thay đổi: chặn; không cấp quyền chỉ vì biết URL.

#### UC-03.2 – Xác nhận ký

- **Tác nhân:** Signer.
- **Mục tiêu:** Xác nhận ký.
- **Kích hoạt:** Chọn đồng ý ký.
- **Tiền điều kiện:** Đúng lượt, hồ sơ còn hiệu lực, đúng phiên bản, đủ trường bắt buộc.
- **Luồng chính:** Kiểm tra kết quả OTP hợp lệ theo DEC-01/02 (nội bộ xác minh khi ký; bên ngoài có thể dùng kết quả còn hiệu lực, không nhập lại mã đã dùng); kiểm checksum, quyền, trạng thái; ghi một quyết định và chứng cứ trong giao dịch; vô hiệu quyền của lượt khi quyết định được ghi.
- **Hậu điều kiện:** Signed trên đúng phiên bản; chuyển kiểm tra toàn tuyến theo MF-04.
- **Ngoại lệ:** Thiếu trường/sai hash/OTP hết hiệu lực: chặn hoặc xác minh lại; trùng: trả kết quả đã ghi; chưa rõ commit: đối soát, không báo thành công.

#### UC-03.3 – Kiểm tra xác minh quyết định ký

- **Tác nhân:** Signer.
- **Mục tiêu:** Kiểm tra xác minh quyết định ký.
- **Kích hoạt:** Được dùng bởi UC-03.2.
- **Tiền điều kiện:** Đã có lượt hợp lệ.
- **Luồng chính:** Kiểm danh tính, liên kết xác minh và thời hạn; thực hiện OTP nếu chưa có kết quả phù hợp; không tái sử dụng mã OTP đã dùng.
- **Hậu điều kiện:** Chỉ cho phép ký nếu kết quả hợp lệ, đúng người/hồ sơ/phiên bản/lượt.
- **Ngoại lệ:** Xác minh thất bại hoặc hết hạn: không ký.

**Từ chối ký:** thuộc mục tiêu kết thúc UC-05.1 (MF-05), đồng thời là nhánh thay thế của MF-03; không nhân đôi quyết định.

### 4.4. UC-04 – Theo dõi hoàn tất và tra cứu chứng cứ

![UC cấp 2 MF-04](diagrams/PMP-57-UC-MF-04.svg)

Truy vết chính: SIG-BR-03 → SIG-UR-04 → SIG-FR-04 / SIG-MF-04 / SIG-AC-04; PMP-19, PMP-25, PMP-36; DEC-07, DEC-08, DEC-09, DEC-11; BRR-19–24, 30–35.

#### UC-04.1 – Tra cứu tiến độ và bộ chứng cứ

- **Tác nhân:** Requester; Manager có quyền; Signer trong phạm vi lượt.
- **Mục tiêu:** Tra cứu tiến độ và bộ chứng cứ.
- **Kích hoạt:** Người dùng chọn hồ sơ.
- **Tiền điều kiện:** Có quyền truy cập đúng hồ sơ, nguồn và phạm vi.
- **Luồng chính:** Kiểm quyền; hiển thị trạng thái, lượt, phiên bản, quyết định và chứng cứ được phép; khi đủ mọi lượt, file kết quả được lưu và bộ chứng cứ đầy đủ, hệ thống mới ghi Completed; trước đó trả tiến độ thực tế.
- **Hậu điều kiện:** Người dùng thấy đúng tình trạng và dữ liệu được phép; không sửa lịch sử.
- **Ngoại lệ:** Thiếu file/chứng cứ sau đủ lượt: giữ Signing, đối soát phần thiếu, không mở lượt hay ký lại; sai hash: báo lỗi toàn vẹn; ACK tích hợp độc lập Completed.

#### UC-04.2 – Tải bộ chứng cứ được phép

- **Tác nhân:** Requester; Manager có quyền; Signer trong phạm vi được cấp.
- **Mục tiêu:** Tải bộ chứng cứ được phép.
- **Kích hoạt:** Người dùng chọn tải khi tra cứu.
- **Tiền điều kiện:** Có quyền tải/xuất riêng nếu cần; dữ liệu tồn tại và đúng phiên bản.
- **Luồng chính:** Kiểm quyền tại máy chủ; đối chiếu SHA-256, trả file/chứng cứ trong phạm vi và ghi nhật ký; loại bỏ secret.
- **Hậu điều kiện:** Dữ liệu được tải đúng quyền, không sửa bản gốc/chứng cứ.
- **Ngoại lệ:** Thiếu file hoặc sai hash: báo lỗi và đối soát; liên kết nhận kết quả bên ngoài theo đề xuất Pending, không dùng lại token ký.

**Xử lý tự động MF-04:** Sau một quyết định hợp lệ, hệ thống kiểm lượt bắt buộc; nếu còn lượt, chỉ mở lượt kế tiếp. Khi đủ chữ ký, file kết quả lưu thành công và bộ chứng cứ đầy đủ, hồ sơ còn hiệu lực mới Completed. Giữ file gốc và SHA-256 riêng từng file. Nếu thiếu/lỗi lưu, giữ Signing, đối soát phần thiếu; không ký lại. Trả trạng thái tích hợp độc lập.

### 4.5. UC-05 – Xử lý kết thúc hồ sơ

![UC cấp 2 MF-05](diagrams/PMP-57-UC-MF-05.svg)

Truy vết chính: SIG-BR-04 → SIG-UR-05 → SIG-FR-05 / SIG-MF-05 / SIG-AC-05; PMP-20, PMP-26, PMP-37; DEC-02, DEC-04, DEC-05, DEC-06, DEC-07, DEC-08, DEC-09; BRR-25–32.

#### UC-05.1 – Từ chối ký

- **Tác nhân:** Signer.
- **Mục tiêu:** Từ chối ký.
- **Kích hoạt:** Chọn từ chối.
- **Tiền điều kiện:** Waiting/Signing, đúng lượt, quyền và phiên bản; nội bộ đăng nhập Odoo không cần OTP bổ sung; bên ngoài lời mời hợp lệ và kết quả OTP còn hiệu lực.
- **Luồng chính:** Ghi lý do; không yêu cầu ảnh chữ ký/trường chỉ dành cho đồng ý ký; kiểm lại trạng thái và quyền; commit quyết định Rejected, vô hiệu liên kết, chặn lượt còn lại, giữ lịch sử và thông báo sau commit.
- **Hậu điều kiện:** Rejected; giữ mọi quyết định trước đó.
- **Ngoại lệ:** Thiếu lý do/sai quyền/xung đột: chặn hoặc đối soát; OTP ngoài hết hiệu lực: xác minh lại.

#### UC-05.2 – Hủy hồ sơ nháp

- **Tác nhân:** Requester; Manager có quyền.
- **Mục tiêu:** Hủy hồ sơ nháp.
- **Kích hoạt:** Chọn hủy nháp.
- **Tiền điều kiện:** Draft, có quyền, có lý do.
- **Luồng chính:** Kiểm quyền/trạng thái; lưu lý do; commit Cancelled và ghi audit.
- **Hậu điều kiện:** Cancelled; không phát hành hay mở lại.
- **Ngoại lệ:** Sai trạng thái hoặc quyền: chặn; không dùng Revoke cho Draft.

#### UC-05.3 – Thu hồi hồ sơ đang ký

- **Tác nhân:** Requester; Manager có quyền.
- **Mục tiêu:** Thu hồi hồ sơ đang ký.
- **Kích hoạt:** Có yêu cầu dừng hồ sơ đã phát hành.
- **Tiền điều kiện:** Waiting/Signing còn hiệu lực, đúng quyền, có lý do.
- **Luồng chính:** Kiểm quyền, phiên bản, trạng thái và giao dịch cạnh tranh; commit Revoked; giữ lượt đã ký; chặn lượt còn lại; vô hiệu liên kết; thông báo sau commit.
- **Hậu điều kiện:** Revoked; lịch sử được bảo toàn.
- **Ngoại lệ:** Completed hoặc terminal: chặn; chưa rõ commit: đối soát; thay nội dung phải tạo phiên bản mới và hồ sơ thay thế.

#### UC-05.4 – Gia hạn hồ sơ

- **Tác nhân:** Requester; Manager có quyền.
- **Mục tiêu:** Gia hạn hồ sơ.
- **Kích hoạt:** Có nhu cầu kéo dài hạn.
- **Tiền điều kiện:** Waiting/Signing chưa đến hạn, đúng quyền.
- **Luồng chính:** Cập nhật hạn hồ sơ; lưu hạn cũ/mới, người và thời điểm; không tự gia hạn lời mời.
- **Hậu điều kiện:** Hồ sơ tiếp tục với hạn thực tế mới.
- **Ngoại lệ:** Quá hạn/sai quyền: chặn; cấp lại lời mời riêng theo UC-02.3.

**Xử lý tự động hết hạn:** Khi thời điểm hiện tại đến/vượt expires_at thực tế của Waiting/Signing, hệ thống ghi Expired, lý do, thời điểm, vô hiệu liên kết và chặn lượt; không làm đổi trạng thái terminal hoặc coi hết hạn lời mời là hết hạn hồ sơ. Giao dịch hợp lệ commit đầu tiên có hiệu lực; giao dịch sau kiểm tra lại trạng thái, quyền và phiên bản.

### 4.6. UC-06 – Trích xuất thông tin hợp đồng bằng AI

![UC cấp 2 MF-06](diagrams/PMP-57-UC-MF-06.svg)

Truy vết chính: SIG-BR-05 → SIG-UR-06 → SIG-FR-06 / SIG-MF-06 / SIG-AC-06; PMP-21, PMP-28, PMP-39; DEC-08, DEC-12; BRR-36–45.

#### UC-06.1 – Yêu cầu trích xuất thông tin

- **Tác nhân:** Người có quyền yêu cầu AI.
- **Mục tiêu:** Yêu cầu trích xuất thông tin.
- **Kích hoạt:** Yêu cầu gợi ý trước gửi/ký.
- **Tiền điều kiện:** Có quyền nguồn và quyền yêu cầu; phiên bản nguồn ổn định; vận hành chỉ khi đủ gate.
- **Luồng chính:** Chốt snapshot; kiểm dữ liệu; tạo job chống trùng; model nội bộ trích xuất trường/điều khoản và nguồn; kiểm output, cảnh báo, confidence hoặc abstain; trả đề nghị.
- **Hậu điều kiện:** Đề nghị có nguồn, version/model và trạng thái; không sửa chứng từ gốc.
- **Ngoại lệ:** Thiếu dữ kiện, model lỗi/timeout: trả lý do, luồng nghiệp vụ gốc vẫn dùng; nguồn/quyền thay đổi: expired.

#### UC-06.2 – Review đề nghị trích xuất

- **Tác nhân:** Reviewer AI được ủy quyền.
- **Mục tiêu:** Review đề nghị trích xuất.
- **Kích hoạt:** Mở đề nghị AI.
- **Tiền điều kiện:** Có quyền review, đề nghị còn hiệu lực.
- **Luồng chính:** Đối chiếu trường, trang/đoạn, nguồn và độ tin cậy; chỉnh đề nghị hoặc từ chối có lý do; khi chấp nhận kiểm lại quyền, version, validator, xác nhận người; lưu trace.
- **Hậu điều kiện:** Quyết định của người review được lưu riêng với kết quả AI và chứng từ gốc.
- **Ngoại lệ:** Nguồn/quyền thay đổi, không hợp lệ: không áp; feedback chỉ vào dữ liệu phiên bản sau review.

### 4.7. UC-07 – Đối chiếu điều khoản với playbook

![UC cấp 2 MF-07](diagrams/PMP-57-UC-MF-07.svg)

Truy vết chính: SIG-BR-05 → SIG-UR-07 → SIG-FR-07 / SIG-MF-07 / SIG-AC-07; PMP-21, PMP-27, PMP-38; DEC-08, DEC-13; BRR-38–45.

#### UC-07.1 – Yêu cầu đối chiếu điều khoản

- **Tác nhân:** Người có quyền yêu cầu AI.
- **Mục tiêu:** Yêu cầu đối chiếu điều khoản.
- **Kích hoạt:** Yêu cầu rà soát trước gửi/ký.
- **Tiền điều kiện:** Có quyền nguồn, playbook đã duyệt còn hiệu lực và áp dụng; vận hành chỉ khi đủ gate.
- **Luồng chính:** Chốt clause và playbook version; kiểm schema/cutoff; tạo job chống trùng; model nội bộ phân loại compliant, deviation, missing hoặc insufficient-context; validate nguồn, ngưỡng và confidence; trả đề nghị hoặc abstain.
- **Hậu điều kiện:** Đề nghị có nguồn hai phía và version; không tự quyết định hợp đồng.
- **Ngoại lệ:** Playbook không áp dụng/hết hạn, thiếu căn cứ: dừng/abstain có lý do; missing chỉ khi đã kiểm đủ phạm vi; model lỗi không cản nghiệp vụ gốc.

#### UC-07.2 – Review đề nghị đối chiếu

- **Tác nhân:** Reviewer AI được ủy quyền.
- **Mục tiêu:** Review đề nghị đối chiếu.
- **Kích hoạt:** Mở đề nghị đối chiếu.
- **Tiền điều kiện:** Có quyền review, kết quả còn hiệu lực.
- **Luồng chính:** Đọc clause và playbook span, nhãn/cảnh báo; sửa hoặc từ chối có lý do; chấp nhận chỉ sau kiểm quyền, version, validator và xác nhận người; lưu trace.
- **Hậu điều kiện:** Quyết định review tách riêng với kết quả AI và chứng từ gốc.
- **Ngoại lệ:** Mâu thuẫn, nguồn/quyền đổi: không áp bản cũ; feedback phải được review trước khi dùng cho dữ liệu sau.

**Ràng buộc AI chung (MF-06/07):** Tự xây dựng, tự huấn luyện hoặc fine-tune, vận hành nội bộ; không dùng API AI bên ngoài hoặc dịch vụ AI đám mây cho huấn luyện, suy luận, đánh giá và xử lý dữ liệu hợp đồng. Người review quyết định; AI không tự ký, tự thêm signer, tự từ chối hợp đồng hay tư vấn pháp lý. Các yêu cầu chi tiết và gate xem SIG-AI-01/02-RQ-01…10, PMP-56.

## 5. Ma trận truy vết

| Use Case | BR | UR | FR | MF | RQ | AC | PMP nguồn |
|---|---|---|---|---|---|---|---|
| UC-01; UC-01.1 | SIG-BR-01 | SIG-UR-01 | SIG-FR-01 | SIG-MF-01 | SIG-RQ-CORE-01 | SIG-AC-01 | PMP-17, 22, 33 |
| UC-02; UC-02.1, UC-02.2, UC-02.3 | SIG-BR-02 | SIG-UR-02 | SIG-FR-02 | SIG-MF-02 | SIG-RQ-CORE-02 | SIG-AC-02 | PMP-18, 23, 34 |
| UC-03; UC-03.1, UC-03.2, UC-03.3 | SIG-BR-02 | SIG-UR-03 | SIG-FR-03 | SIG-MF-03 | SIG-RQ-CORE-03 | SIG-AC-03 | PMP-18, 24, 35 |
| UC-04; UC-04.1, UC-04.2 | SIG-BR-03 | SIG-UR-04 | SIG-FR-04 | SIG-MF-04 | SIG-RQ-CORE-04 | SIG-AC-04 | PMP-19, 25, 36 |
| UC-05; UC-05.1, UC-05.2, UC-05.3, UC-05.4 | SIG-BR-04 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | SIG-RQ-CORE-05 | SIG-AC-05 | PMP-20, 26, 37 |
| UC-06; UC-06.1, UC-06.2 | SIG-BR-05 | SIG-UR-06 | SIG-FR-06 | SIG-MF-06 | SIG-AI-01-RQ-01…10 | SIG-AC-06 | PMP-21, 28, 39 |
| UC-07; UC-07.1, UC-07.2 | SIG-BR-05 | SIG-UR-07 | SIG-FR-07 | SIG-MF-07 | SIG-AI-02-RQ-01…10 | SIG-AC-07 | PMP-21, 27, 38 |
| UC-05.1 (nhánh MF-03) | SIG-BR-02 / 04 | SIG-UR-03 / 05 | SIG-FR-03 / 05 | SIG-MF-03 / 05 | SIG-RQ-CORE-03 / 05 | SIG-AC-03 / 05 | PMP-35, 37 |

## 6. Các điểm cần đối chiếu trước khi chốt

- Các BR/UR/MF Sprint 2 còn In Review không được tự coi là đã nghiệm thu; cập nhật truy vết khi baseline thay đổi.
- PMP-55 đặc tả tích hợp; PMP-54 đặc tả NFR; PMP-51 tổng hợp SRS/RTM.
- Các đề xuất Pending trong PMP-56 không tự trở thành quy tắc bắt buộc.
- Cấp 2 tách theo bảy MF để dễ đọc; xem 8 trang trong `diagrams/PMP-57-SIG-Use-Case.drawio`.
- Tài liệu không thay thế ERD, activity diagram, DFD, thiết kế kỹ thuật hoặc test runtime.
