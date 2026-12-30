# PMP-56 – Chính sách và quy tắc nghiệp vụ Odoo Sign

Phạm vi áp dụng gồm ký tuần tự bằng ảnh chữ ký có xác minh OTP, quản lý chứng cứ và hai chức năng AI hỗ trợ rà soát hợp đồng. Mỗi hồ sơ chỉ áp dụng cho đúng phiên bản tài liệu đã chọn.

**Hồ sơ** quản lý toàn bộ tuyến ký. **Lượt ký** là phần việc của một người theo thứ tự đã định. **Lời mời** cấp đường dẫn tới một lượt. **OTP** là mã xác minh dùng một lần. Hết hạn lời mời hoặc OTP chỉ ảnh hưởng đến phương tiện xác minh tương ứng.

[Tra theo luồng MF và nguồn yêu cầu](#nguon) · [Tra theo mã quy tắc](#brr)

| Cần tra cứu | Chính sách | Quy tắc |
|---|---|---|
| Ai được xem, ký, thu hồi hoặc tải chứng cứ? | [Phân quyền](#quyen) · DEC-08 | BRR-30–35 |
| Hồ sơ cần gì để phát hành? Ai ký trước? | [Tuyến ký](#tuyen) · DEC-03 | BRR-01–06 |
| Xác minh bằng cách nào? Lời mời có hạn bao lâu? | [Xác minh và thời hạn](#otp) · DEC-01, 02, 04 | BRR-07–15 |
| Gửi lại lời mời hay tạo hồ sơ mới? | [Cấp lại và thay đổi tài liệu](#caplai) · DEC-05 | BRR-02, 03, 11, 12, 28 |
| Khi nào hồ sơ đổi trạng thái hoặc kết thúc? | [Vòng đời hồ sơ](#vongdoi) · DEC-06 | BRR-25–29 |
| Khi nào được hoàn tất? Cần lưu gì? | [Hoàn tất và chứng cứ](#chungcu) · DEC-07 | BRR-19–24, 31 |
| Hai thao tác xảy ra cùng lúc hoặc gửi lặp thì xử lý ra sao? | [Xung đột và chống trùng](#trung) · DEC-09 | BRR-16, 17, 23, 29, 32 |
| Kết quả ký được sử dụng và trao đổi thế nào? | [Giới hạn và tích hợp](#tichhop) · DEC-10, 11 | BRR-18, 24, 32–35 |
| AI được đề xuất gì? Ai quyết định? | [AI hỗ trợ trước ký](#ai) · DEC-12, 13 | BRR-36–45 |

DEC là mã chính sách. BRR là mã quy tắc nghiệp vụ. Khi tra cứu, có thể dùng mã ngắn như `DEC-06` hoặc `BRR-25`.

<a id="quyen"></a>

## 1. Phân quyền theo hồ sơ

### SIG-G0-DEC-08 · Vai trò và phạm vi truy cập

Mặc định từ chối nếu không có quyền phù hợp. Máy chủ kiểm tra vai trò, công ty, hồ sơ, phiên bản, lượt ký và phạm vi ủy quyền cho từng thao tác. Quy tắc này áp dụng cả khi truy cập bằng liên kết trực tiếp, gọi API, tải file, xuất dữ liệu hoặc chạy tác vụ nền.

| Thao tác | Người khởi tạo (Requester) | Người ký (Signer) | Quản lý hồ sơ (Manager) | Quản trị viên (Administrator) |
|---|---|---|---|---|
| Tạo và sửa nháp | Hồ sơ mình tạo | Không | Trong phạm vi phân công | Không mặc định |
| Phát hành, gia hạn, cấp lại lời mời | Hồ sơ mình sở hữu, đủ điều kiện | Không | Trong phạm vi được giao | Không mặc định |
| Xem tài liệu | Hồ sơ mình tạo và có quyền với tài liệu nguồn | Đúng lượt được giao và phiên bản | Có quyền với tài liệu nguồn trong phạm vi quản lý | Cần quyền nghiệp vụ riêng |
| Ký hoặc từ chối | Khi được giao lượt ký riêng | Đúng lượt, đủ quyền và xác minh | Khi được giao lượt ký riêng | Không được ký thay |
| Hủy nháp hoặc thu hồi | Hồ sơ mình sở hữu, có lý do | Không | Trong phạm vi quản lý, có lý do | Không mặc định |
| Tải hoặc xuất chứng cứ | Trong phạm vi được phép của hồ sơ mình sở hữu | Chỉ phần được phép của lượt mình | Phải có quyền xuất trên hồ sơ được quản lý | Không mặc định |
| Yêu cầu AI phân tích | Có quyền nguồn và quyền yêu cầu | Theo quyền được cấp | Có quyền nguồn trong phạm vi quản lý | Không mặc định |
| Xem, sửa hoặc chấp nhận gợi ý AI | Theo ủy quyền rà soát | Xem theo quyền, chấp nhận cần ủy quyền riêng | Theo ủy quyền rà soát | Không mặc định |
| Quản trị cấu hình kỹ thuật | Không | Không | Không mặc định | Có |

Người kiêm nhiều vai trò vẫn phải đáp ứng điều kiện của thao tác đang thực hiện. Quyền quản trị kỹ thuật không tự cấp quyền đọc hợp đồng, ký thay hay sửa chứng cứ.

<a id="tuyen"></a>

## 2. Chuẩn bị hồ sơ và mở lượt ký

### SIG-G0-DEC-03 · Ký tuần tự

1. Người khởi tạo chọn tài liệu có quyền sử dụng. Hồ sơ ghi mục đích, người khởi tạo, phiên bản và SHA-256 của file gốc.
2. Với mỗi lượt, xác định người ký, vai trò, thứ tự, vị trí hoặc nội dung cần xác nhận và các trường bắt buộc. Sửa thông tin người ký không hợp lệ trước khi phát hành.
3. Chỉ phát hành khi đủ dữ liệu, tuyến ký hợp lệ, phương thức xác minh và thời hạn. Chỉ mở lượt đầu tiên. Mỗi thời điểm có tối đa một lượt sẵn sàng. Các lượt khác phải chờ.
4. Trước khi ghi quyết định, kiểm tra đúng người, hồ sơ, lượt, phiên bản, thời hạn và quyền. Mỗi lượt chỉ có một quyết định cuối cùng. Chỉ mở lượt kế tiếp sau khi xác nhận lượt trước đã ký hợp lệ. Không bỏ qua lượt bắt buộc.
5. Nếu người ký từ chối, áp dụng DEC-06. Nếu đã đủ lượt, áp dụng DEC-07.

Phạm vi ký tuần tự loại trừ ký song song, tuyến kết hợp và thay đổi tuyến đã phát hành.

<a id="otp"></a>

## 3. Xác minh và thời hạn

### SIG-G0-DEC-01 · Phương thức ký

Người ký dùng ảnh chữ ký và xác nhận bằng OTP qua SMS hoặc email theo kênh đã khai báo. Cả người nội bộ và bên ngoài đều phải xác minh OTP khi ký. Hệ thống hiển thị rõ phương thức và mức xác minh, không tự chuyển kênh. Chỉ sử dụng từng kênh để trình diễn giao dịch thật sau khi đã kiểm thử thành công chính kênh đó và có minh chứng.

### SIG-G0-DEC-02 · Xác minh người ký

| Đối tượng | Điều kiện xem tài liệu | Điều kiện thực hiện quyết định ký |
|---|---|---|
| Người nội bộ | Đăng nhập Odoo, có quyền trên hồ sơ, đúng lượt và phiên bản. | Đáp ứng điều kiện xem và xác minh OTP thành công khi ký. |
| Người bên ngoài | Có lời mời còn hiệu lực, đúng người, hồ sơ, phiên bản, lượt ký và đã xác minh OTP thành công. | Đáp ứng điều kiện xem và có kết quả xác minh OTP còn hiệu lực, gắn đúng lượt ký. |

Đối với người ký bên ngoài, chỉ cấp quyền xem tài liệu sau khi xác minh thành công. Kết quả xác minh có thể được sử dụng để thực hiện một quyết định trên đúng lượt nếu còn hiệu lực. Không yêu cầu nhập lại cùng mã OTP đã sử dụng. Nếu kết quả xác minh hết hiệu lực hoặc thông tin hồ sơ thay đổi, phải xác minh lại.

**Đề xuất chờ xác nhận:** Tách phiên xem tài liệu khỏi hiệu lực xác minh quyết định ký. Phiên xem có thời hạn tối đa 30 phút kể từ khi xác minh thành công, không vượt quá hạn lời mời hoặc hồ sơ. Khi thực hiện quyết định ký hoặc từ chối, nếu kết quả xác minh OTP đã hết hiệu lực thì phải xác minh lại. Phiên xem bị vô hiệu khi quyền bị thu hồi, phiên bản tài liệu thay đổi hoặc lượt ký kết thúc.

Máy chủ chặn ký nếu thiếu trường bắt buộc, file thay đổi, xác minh thất bại hoặc hồ sơ đã kết thúc. Khi từ chối, áp dụng DEC-06.

OTP và kết quả xác minh phải gắn với đúng người, hồ sơ, phiên bản và lượt ký. Sau khi ghi quyết định, đóng lượt, vô hiệu liên kết và quyền xác minh tương ứng.
### SIG-G0-DEC-04 · Thời hạn và gia hạn

| Đối tượng | Giá trị mặc định | Khi hết hạn hoặc vượt giới hạn |
|---|---|---|
| Hồ sơ ký | 30 ngày từ lúc phát hành | Chuyển `Expired`, chặn ký và vô hiệu liên kết. |
| Lời mời | 7 ngày từ lúc phát hành lời mời, tối đa đến hạn hồ sơ | Chặn liên kết cũ. Có thể cấp lại nếu hồ sơ còn hiệu lực. |
| OTP | 5 phút, dùng một lần | Mã hết hạn hoặc đã dùng không còn giá trị. |
| Nhập sai OTP | Tối đa 5 lần | Chặn xác minh bằng mã đó, không cấp quyền ký. |
| Gửi lại OTP | Cách lần gửi trước ít nhất 60 giây | Chưa đủ thời gian thì từ chối gửi lại. Cấp mã mới làm mã cũ mất hiệu lực. |
| Kết quả xác minh OTP | Không vượt quá thời hạn hiệu lực của OTP tương ứng | Yêu cầu xác minh lại nếu hết hiệu lực; vô hiệu sau khi ghi nhận quyết định hoặc khi người, hồ sơ, phiên bản hoặc lượt ký thay đổi. |

Các giá trị mặc định có thể cấu hình. Chỉ chủ hồ sơ hoặc quản lý có quyền được gia hạn khi hồ sơ đang ở `Waiting` hoặc `Signing` và chưa đến hạn. Ghi thời hạn cũ, mới, người thực hiện và thời điểm. Gia hạn hồ sơ không tự gia hạn lời mời. Tại hoặc sau mốc hết hạn, chặn thao tác ngay cả khi tác vụ cập nhật trạng thái chưa chạy. Hết hạn OTP hoặc lời mời không tự làm hồ sơ hết hạn.

**Đề xuất chờ xác nhận:** Giới hạn gửi lại OTP tối đa 3 lần trong 15 phút, mỗi lần cách nhau ít nhất 60 giây. Giới hạn nhập sai tính cộng dồn tối đa 5 lần trong 15 phút trên cùng người ký, hồ sơ, phiên bản và lượt ký. Việc cấp mã hoặc liên kết mới không được đặt lại bộ đếm. Khi vượt giới hạn, tạm khóa xác minh cho đến khi đủ điều kiện thử lại. Chính sách này cần được xác nhận trước khi triển khai.
<a id="caplai"></a>

## 4. Cấp lại lời mời và thay đổi tài liệu

### SIG-G0-DEC-05 · Phân biệt cấp lại và phát hành mới

| Tình huống | Cách xử lý | Dữ liệu cần bảo toàn |
|---|---|---|
| Người ký làm mất liên kết hoặc lời mời hết hạn, hồ sơ còn hiệu lực và đúng lượt đang mở | Chủ hồ sơ hoặc quản lý có quyền cấp lại lời mời, vô hiệu token cũ và ghi nhật ký. | Giữ nguyên hồ sơ, phiên bản, người ký và lượt. Không tạo quyết định mới. |
| File gốc thay đổi sau khi phát hành | Chặn ký khi giá trị băm sai. Nếu cần thay nội dung, thu hồi hồ sơ còn hiệu lực theo DEC-06. Tạo phiên bản mới và hồ sơ thay thế liên kết bản gốc, thiết lập lại tuyến và phát hành lời mời mới. | Giữ lịch sử hồ sơ cũ. Không chuyển chữ ký hoặc dùng chứng cứ cũ để xác nhận bản mới. |
| Hồ sơ đã kết thúc | Chặn mọi liên kết cũ. Nếu cần ký lại, lập hồ sơ mới có liên kết bản gốc. | Giữ nguyên trạng thái và quyết định đã ghi nhận. |

<a id="vongdoi"></a>

## 5. Vòng đời hồ sơ và quyền kết thúc
**Trạng thái chính sách G0:** 13 quyết định từ DEC-01 đến DEC-13 được sử dụng làm baseline thiết kế PoC trên cơ sở thống nhất nội bộ nhóm, chưa thay thế phê duyệt chính thức của chủ nghiệp vụ. Thiết kế Sign Core được thực hiện theo Conditional Go; triển khai nghiệp vụ chính thức còn chờ xác nhận. Các đề xuất bổ sung sau review chưa được thống nhất phải giữ trạng thái Pending. Gate G0 chưa Passed.
### SIG-G0-DEC-06 · Trạng thái và quyền xử lý

| Trạng thái trước | Sự kiện và điều kiện | Trạng thái sau |
|---|---|---|
| `Draft` — nháp | Phát hành hợp lệ theo DEC-03, mở lượt đầu | `Waiting` — chờ quyết định đầu tiên |
| `Waiting` | Ghi nhận chữ ký hợp lệ đầu tiên | `Signing` — đã có chữ ký, chưa hoàn tất |
| `Signing` | Còn lượt bắt buộc | Giữ `Signing`, chỉ mở lượt kế tiếp |
| `Signing` | Đủ chữ ký nhưng chưa lưu đủ file hoặc chứng cứ | Giữ `Signing`, không mở thêm lượt. Đối soát và chỉ xử lý lại phần còn thiếu. |
| `Signing` | Đủ mọi điều kiện DEC-07 và hồ sơ còn hiệu lực | `Completed` — hoàn tất |

`Sent` chỉ biểu thị đã gửi lời mời. Gửi lỗi, gửi lại, mở liên kết hoặc xác minh OTP không làm đổi trạng thái hồ sơ. Nếu gửi lỗi, ghi nhận lỗi và cho phép cấp lại theo DEC-05. Hồ sơ một người ký có thể đi từ `Waiting` qua `Signing` đến `Completed` trong cùng giao dịch.

**Các trường hợp kết thúc khác**

| Tình huống | Ai được thực hiện? | Kết quả |
|---|---|---|
| Hủy hồ sơ nháp `Draft` | Người khởi tạo sở hữu hồ sơ hoặc quản lý có quyền, bắt buộc có lý do | `Cancelled` — đã hủy nháp. |
| Thu hồi hồ sơ `Waiting` hoặc `Signing` | Người khởi tạo sở hữu hồ sơ hoặc quản lý có quyền, bắt buộc có lý do | `Revoked` — chặn các lượt còn lại, giữ các lượt đã ký và thông báo người liên quan. |
| Từ chối khi hồ sơ ở `Waiting` hoặc `Signing` | Người ký đúng lượt, đủ quyền và mức xác minh, bắt buộc có lý do | `Rejected` — kết thúc hồ sơ, giữ lịch sử và chặn lượt tiếp theo. Không yêu cầu nhập ảnh chữ ký. |
| Đến hạn khi đang ở `Waiting` hoặc `Signing` | Hệ thống | `Expired` — ghi nguyên nhân và thời điểm hết hạn. |
| Yêu cầu thu hồi hồ sơ `Completed` | Không vai trò nào được thu hồi để sửa lịch sử | Giữ `Completed` và toàn bộ chứng cứ. Nếu sửa nội dung, áp dụng DEC-05. |

Không có bước duyệt thu hồi bổ sung mặc định. Khi **từ chối**, người nội bộ phải đăng nhập Odoo, có quyền và đúng lượt trên đúng phiên bản, không cần OTP bổ sung. Người ngoài phải có lời mời hợp lệ và xác minh OTP cho đúng lượt trước khi từ chối. Cả hai phải nêu lý do. Không yêu cầu điền trường dành riêng cho việc đồng ý ký.

Với cả năm trạng thái kết thúc, vô hiệu liên kết ký còn hiệu lực, chặn lượt mới và lưu lịch sử. Ghi rõ tác nhân, thời điểm, lý do và thay đổi trạng thái. Thông báo kết quả cho các bên liên quan theo quyền. Không mở lại hồ sơ đã kết thúc. Hết hạn sau đó không làm đổi trạng thái đã ghi.

**Ví dụ.** B đã ký, C chưa ký. Nếu chủ hồ sơ phát hiện sai giá và thu hồi hợp lệ, hồ sơ chuyển `Revoked`. Nếu C đến lượt và từ chối vì không đồng ý giá, hồ sơ chuyển `Rejected`. Cả hai trường hợp đều giữ quyết định của B.

<a id="chungcu"></a>

## 6. Hoàn thành tuyến và lưu chứng cứ

### SIG-G0-DEC-07 · Điều kiện hoàn tất và bảo toàn dữ liệu

Chỉ chuyển hồ sơ sang **`Completed`** khi đồng thời thỏa các điều kiện sau.

1. Tất cả lượt bắt buộc đã ký và được xác minh trên cùng phiên bản. Không có quyết định từ chối hoặc trạng thái kết thúc khác.
2. Hệ thống tạo và lưu thành công file kết quả mới, giữ nguyên file gốc và tính SHA-256 riêng cho từng file.
3. Bộ chứng cứ đã được lưu, liên kết đúng hồ sơ, phiên bản, các quyết định ký và file kết quả.

Nếu còn lượt bắt buộc, chỉ mở lượt kế tiếp hợp lệ. Nếu thiếu chứng cứ, sai giá trị băm hoặc lưu file thất bại, chặn hoàn tất và ghi nguyên nhân để đối soát.

| Thành phần | Nội dung cần truy vết |
|---|---|
| Hồ sơ và tài liệu | Mã hồ sơ, phiên bản, tham chiếu file gốc và SHA-256 của file gốc. |
| Quyết định từng lượt | Người ký, vai trò, thứ tự, quyết định, thời điểm UTC, phương thức và kết quả xác minh. |
| Kết quả | File kết quả và SHA-256 tương ứng khi có. |
| Nhật ký | Tác nhân, sự kiện, thời điểm UTC, trạng thái trước và sau, lý do và liên kết hồ sơ. |

Chứng cứ được **ghi nối tiếp**. Không sửa đè hoặc xóa các quyết định đã ghi nhận, kể cả khi hồ sơ kết thúc giữa chừng. Không lưu OTP dạng rõ, token, mật khẩu hoặc khóa tích hợp trong chứng cứ hay nhật ký. Khi tra cứu hoặc xuất, kiểm tra quyền theo DEC-08 và cho phép đối chiếu SHA-256 với file tương ứng. Nếu sai lệch, báo lỗi toàn vẹn, ghi nhật ký và giữ nguyên chứng cứ. Không tự đổi trạng thái hồ sơ đã kết thúc.

Chỉ dùng dữ liệu được phép sử dụng hoặc dữ liệu tổng hợp. Không đưa hợp đồng thật lên kho công khai. Dữ liệu thử nghiệm được giữ trong phạm vi đồ án và dọn theo quy định quản lý dữ liệu. Thời hạn lưu trữ pháp lý dài hạn nằm ngoài phạm vi này.
**Đề xuất chờ xác nhận về nhận file hoàn tất:** Khi hồ sơ chuyển `Completed`, hệ thống thông báo kết quả cho các bên được phép nhận. Người ký bên ngoài nhận liên kết xem hoặc tải file hoàn tất riêng, có thời hạn, phạm vi truy cập cụ thể và yêu cầu xác minh danh tính. Không tái sử dụng hoặc kích hoạt lại liên kết ký đã bị vô hiệu. Liên kết nhận kết quả chỉ cấp quyền đọc hoặc tải tài liệu được phép, không cấp quyền ký, chỉnh sửa hoặc truy cập chứng cứ ngoài phạm vi được phân quyền.


<a id="trung"></a>

## 7. Xử lý đồng thời và chống trùng

### SIG-G0-DEC-09 · Quyết định khi nhiều thao tác cùng đến

Hệ thống lấy trạng thái từ giao dịch hợp lệ đầu tiên được ghi nhận thành công. Mỗi giao dịch tiếp theo phải kiểm tra lại quyền, trạng thái và phiên bản trước khi ghi. Việc kiểm tra và cập nhật phải diễn ra trong cùng giao dịch để tránh ghi đè.

| Tình huống | Kết quả bắt buộc |
|---|---|
| Thu hồi, từ chối hoặc hết hạn đã có hiệu lực trước khi ký | Chặn quyết định đến sau và ghi nhận xung đột. |
| Một lượt ký thành công trước, vẫn còn lượt bắt buộc | Giữ quyết định đã ký. Cho phép thu hồi tiếp theo nếu đáp ứng DEC-06. | Đã đủ chữ ký nhưng chưa lưu thành công file kết quả hoặc chứng cứ | Giữ `Signing`, không mở thêm lượt và không yêu cầu ký lại. Cho phép đối soát và xử lý lại phần còn thiếu khi hồ sơ còn hiệu lực. Nếu có yêu cầu thu hồi hợp lệ trước khi hết hạn, chuyển `Revoked`. Nếu đến hạn mà chưa đáp ứng DEC-07, chuyển `Expired`. Giữ nguyên các quyết định ký và chứng cứ đã ghi nhận. |
| Một lượt ký thành công trước, vẫn còn lượt bắt buộc | Giữ quyết định đã ký. Cho phép thu hồi tiếp theo nếu đáp ứng DEC-06. |
| Đã đủ chữ ký nhưng chưa lưu thành công file kết quả hoặc chứng cứ | Giữ `Signing`, không mở thêm lượt và không yêu cầu ký lại. Cho phép đối soát và xử lý lại phần còn thiếu khi hồ sơ còn hiệu lực. Nếu có yêu cầu thu hồi hợp lệ trước khi hết hạn, chuyển `Revoked`. Nếu đến hạn mà chưa đáp ứng DEC-07, chuyển `Expired`. Giữ nguyên các quyết định ký và chứng cứ đã ghi nhận. |
| Gửi lại cùng mã chống trùng và cùng nội dung đã xử lý sau khi kiểm tra quyền | Trả kết quả đã ghi nhận trong phạm vi được xem. Dù đổi mã gửi, một lượt đã quyết định không được ghi lần hai. |
| Cùng mã chống trùng nhưng nội dung khác | Báo xung đột, không ghi đè kết quả. |
| Thông báo kết quả đến muộn, lặp hoặc chưa rõ kết quả giao dịch | Đối chiếu mã sự kiện, nguồn và phiên bản. Chờ xác minh nếu chưa đủ căn cứ. Không tự ký lại hoặc áp dụng kết quả cho hồ sơ thay thế. |

<a id="tichhop"></a>

## 8. Giới hạn phương thức ký và trao đổi dữ liệu

### SIG-G0-DEC-10 · Giới hạn xác nhận

Chỉ mô tả đúng phương thức ký ảnh có OTP. Không tuyên bố đã định danh pháp lý, xác thực chữ ký số có chứng thư hoặc chứng nhận tuân thủ. Phạm vi này không bao gồm tích hợp nhà cung cấp chữ ký số.

### SIG-G0-DEC-11 · Lưu file và trả kết quả về hồ sơ nguồn

- **Lưu file.** Trên Odoo 19 Community, phân hệ Sign dùng `erp_sign_student` với `base` và `mail`. Có thể lưu file nội bộ qua `ir.attachment`. Lưu file nội bộ không tự xác nhận đã chuyển file cho Documents. Dùng SHA-256 riêng để kiểm tra toàn vẹn, không dựa duy nhất vào SHA-1 của tệp đính kèm.
- **Trao đổi với phân hệ nguồn.** Khi liên kết Employees, Sales hoặc Purchase, mỗi kết quả phải gắn mã hồ sơ nguồn, mã yêu cầu hoặc sự kiện và phiên bản dữ liệu. Kiểm tra quyền và chống xử lý trùng ở bên nhận.
- **Lỗi tích hợp.** Theo dõi riêng trạng thái hoàn tất ký và trạng thái gửi kết quả. Nếu chưa có xác nhận từ bên nhận, không báo đồng bộ thành công. Giữ dữ liệu đối soát và lý do lỗi. Khi phân hệ bị tắt, chặn thao tác mới phụ thuộc vào phân hệ đó.
Việc lưu file nội bộ qua `ir.attachment` là phương án trong phạm vi PoC. Yêu cầu tích hợp Documents được đặc tả riêng tại PMP-55. Không coi việc lưu tệp nội bộ là đã đáp ứng đầy đủ yêu cầu tích hợp Documents khi chưa có căn cứ kiểm chứng.
<a id="ai"></a>

## 9. AI hỗ trợ rà soát trước khi gửi hoặc ký

**Giới hạn chung.** AI chỉ đưa ra gợi ý. Không tự sửa chứng từ gốc, thêm người ký, ký, từ chối hợp đồng, xác nhận chữ ký thật hoặc kết luận pháp lý. Người có thẩm quyền xem xét, sửa hoặc từ chối đề nghị. Trước khi áp dụng, kiểm tra lại quyền, phiên bản nguồn và tính hợp lệ của dữ liệu.
**Điều kiện đánh giá và đưa AI vào sử dụng:** Áp dụng các cổng đánh giá theo mục 8 của `AI_REQUIREMENTS_STANDARD.md`.

| Gate | Điều kiện bắt buộc |
|---|---|
| G0 — Chốt bài toán | Xác định FR/MF/RQ, nguồn dữ liệu, chính sách chưa chốt, tính khả thi dữ liệu, protocol, ngưỡng đánh giá và hardware được Leader/chủ nhiệm duyệt. |
| G1 — Dữ liệu | Có dataset, hướng dẫn gán nhãn, manifest/checksum, split IDs, kiểm tra leakage, phân bố dữ liệu và agreement. |
| G2 — Model | Có code train/infer/eval, checkpoints, configs, seeds, baselines, tối thiểu hai ablation, kết quả đánh giá và phân tích CI, slice, error. |

Không bắt đầu huấn luyện khi chưa đáp ứng điều kiện G0 và G1. Không nghiệm thu mô hình khi chưa đáp ứng G2. Việc tích hợp và nghiệm thu toàn bộ phân hệ tiếp tục tuân theo G3 và G4 của chuẩn AI.

Hiện tại, AI Training ở trạng thái No-Go pending eligible data. Việc nghiệm thu tài liệu chính sách nghiệp vụ không đồng nghĩa với việc AI đã đủ điều kiện huấn luyện hoặc triển khai.

### SIG-G0-DEC-12 · AI-01 — Trích xuất thông tin

Chỉ phân tích đúng bản tài liệu được phép sử dụng, theo cấu trúc trường và nhãn đã duyệt. Mỗi kết quả phải nêu trường hoặc điều khoản và độ tin cậy. Khi tìm thấy nội dung, bắt buộc chỉ rõ trang và đoạn nguồn. Nếu không có đoạn trích, nêu phạm vi đã kiểm tra và lý do. Phân biệt trường không tồn tại (`absent`) với trường hợp thiếu căn cứ để dự đoán (`abstained`).

### SIG-G0-DEC-13 · AI-02 — Đối chiếu bộ quy tắc hợp đồng

Chỉ dùng bộ quy tắc đối chiếu (playbook) đã được người có thẩm quyền duyệt, còn hiệu lực, có phiên bản và phù hợp loại hợp đồng. Từng nhận định phải nêu điều kiện kiểm tra, căn cứ từ playbook, đoạn hợp đồng khi có và độ tin cậy.

| Nhãn | Ý nghĩa |
|---|---|
| `compliant` | Nội dung đáp ứng điều kiện. |
| `deviation` | Có nội dung nhưng khác điều kiện đã duyệt. |
| `missing` | Có đủ căn cứ để xác định thiếu điều khoản cần có. |
| `insufficient-context` | Thiếu ngữ cảnh để kết luận. Không suy diễn thành vi phạm. |

Khi tài liệu nguồn hoặc phiên bản playbook áp dụng thay đổi, hoặc quyền bị thu hồi, kết quả cũ mất hiệu lực. Nếu AI lỗi, quá thời gian hoặc không đủ căn cứ, hiển thị lý do và cho phép tiếp tục quy trình ký thủ công theo quyền.

**Điều kiện dữ liệu trước huấn luyện.** Cả hai chức năng phải dùng dữ liệu có quyền sử dụng, chia tập theo nguồn độc lập, có bộ nhãn, quy trình và ngưỡng đánh giá được duyệt, đủ tài nguyên. Không để cùng một tài liệu gốc hoặc biến thể của nó xuất hiện ở cả tập huấn luyện và kiểm thử. Dữ liệu tổng hợp không được dùng để bù số lượng kiểm thử độc lập. Nếu thiếu điều kiện thì dừng huấn luyện chức năng tương ứng.

| Chức năng | Ngưỡng tối thiểu |
|---|---|
| AI-01 | 500 tài liệu độc lập, 20 biến thể, 100 tài liệu kiểm thử độc lập và ít nhất 5 biến thể kiểm thử chưa xuất hiện trong tập huấn luyện. |
| AI-02 | 2.000 đối tượng độc lập, 100 mẫu mỗi lớp nghiệp vụ và 30 mẫu mỗi lớp trong tập kiểm thử. |

Theo DATA-02 của `AI_REQUIREMENTS_STANDARD.md`, đối với nhãn chủ quan, tối thiểu 20% mẫu kiểm thử phải được hai người gán nhãn độc lập. Phải báo cáo mức độ đồng thuận (agreement), xử lý bất đồng và giữ tập kiểm thử do người đánh giá xác nhận. Nhãn do mô hình tạo ra nhưng chưa được con người kiểm tra không được xem là ground truth độc lập.

<a id="brr"></a>

## 10. Tra cứu quy tắc theo mã

### Chuẩn bị hồ sơ và tuyến ký

| Mã quy tắc | Nội dung áp dụng | Chính sách |
|---|---|---|
| SIG-G0-BRR-01 | Người khởi tạo phải có quyền sử dụng tài liệu và phiên bản được chọn. | DEC-08 |
| SIG-G0-BRR-02 | Hồ sơ ký phải gắn với phiên bản và checksum xác định. | DEC-05 |
| SIG-G0-BRR-03 | Không thay đổi file gốc của hồ sơ đang ký. Đổi nội dung sau phát hành phải tạo cả phiên bản mới và hồ sơ thay thế, không chuyển chữ ký cũ. | DEC-05 |
| SIG-G0-BRR-04 | Tuyến ký phải xác định người ký, vai trò, thứ tự và vị trí hoặc phần cần xác nhận. | DEC-03 |
| SIG-G0-BRR-05 | Người ký không hợp lệ phải được yêu cầu chỉnh sửa trước khi lưu hồ sơ hợp lệ. | DEC-02, DEC-08 |
| SIG-G0-BRR-06 | Hồ sơ phải có phương thức xác minh và hạn ký theo DEC-02 và DEC-04. | DEC-02, DEC-04 |

### Phát hành lời mời và xác minh

| Mã quy tắc | Nội dung áp dụng | Chính sách |
|---|---|---|
| SIG-G0-BRR-07 | Chỉ phát hành hồ sơ khi đủ dữ liệu bắt buộc, đúng quyền và có phương thức xác minh đã cấu hình. | DEC-02, DEC-08 |
| SIG-G0-BRR-08 | Lời mời hoặc liên kết phải có thời hạn. | DEC-04 |
| SIG-G0-BRR-09 | Biết URL hồ sơ không đủ để được cấp quyền xem hoặc thực hiện quyết định ký. Người ký phải đáp ứng điều kiện xác minh và quyền truy cập theo DEC-02. | DEC-02, DEC-08 |
| SIG-G0-BRR-10 | Xác minh thất bại phải bị giới hạn số lần thử theo DEC-04 và không được cấp quyền thao tác. | DEC-02, DEC-04 |
| SIG-G0-BRR-11 | Token hết hạn hoặc đã sử dụng không được dùng để ký lại. Không ghi thông tin bí mật vào log. | DEC-04, DEC-05 |
| SIG-G0-BRR-12 | Cấp lại lời mời phải đúng quyền và không tạo người ký trùng. | DEC-05 |

### Thực hiện quyết định ký

| Mã quy tắc | Nội dung áp dụng | Chính sách |
|---|---|---|
| SIG-G0-BRR-13 | Chỉ người đúng lượt, đúng phiên bản, có quyền và đáp ứng điều kiện xác minh theo loại quyết định mới được thực hiện quyết định ký hoặc từ chối. | DEC-02, DEC-03, DEC-06 |
| SIG-G0-BRR-14 | Quyết định ký phải gắn với đúng người ký và phiên bản tài liệu. | DEC-01, DEC-02 |
| SIG-G0-BRR-15 | Không cho ký khi thiếu trường bắt buộc hoặc checksum tài liệu thay đổi. | DEC-01, DEC-05 |
| SIG-G0-BRR-16 | Gửi lại cùng quyết định không được tạo thêm lượt ký hoặc hiệu ứng nghiệp vụ trùng. | DEC-09 |
| SIG-G0-BRR-17 | Khi chưa rõ kết quả giao dịch, hồ sơ phải chờ xác minh, không tự coi thành công hoặc thực hiện lại khi chưa đối soát. | DEC-09, DEC-11 |
| SIG-G0-BRR-18 | Giao diện phải thể hiện loại ký và mức xác minh, không đánh đồng giá trị pháp lý của các phương thức ký. | DEC-01, DEC-10 |

### Hoàn thành tuyến và lưu chứng cứ

| Mã quy tắc | Nội dung áp dụng | Chính sách |
|---|---|---|
| SIG-G0-BRR-19 | Kết quả lượt ký phải được xác minh trước khi mở lượt tiếp theo hoặc hoàn thành tuyến. | DEC-03 |
| SIG-G0-BRR-20 | Chỉ hoàn thành hồ sơ khi đủ các lượt bắt buộc và chứng cứ. Hồ sơ có người ký từ chối không được coi hoàn tất. | DEC-03, DEC-06, DEC-07 |
| SIG-G0-BRR-21 | Bộ chứng cứ phải truy vết được phiên bản, quyết định, thời điểm, kết quả xác minh và file kết quả. | DEC-07 |
| SIG-G0-BRR-22 | Chứng cứ phải được ghi nối tiếp và bảo toàn tính bất biến theo chính sách. | DEC-07 |
| SIG-G0-BRR-23 | Callback lặp không được tạo thêm chứng cứ hoặc gửi lại lượt tiếp theo. | DEC-09 |
| SIG-G0-BRR-24 | File kết quả phải truy vết về hồ sơ nguồn. Kết quả tích hợp chưa xác nhận không được coi thành công. | DEC-11 |

### Từ chối, hết hạn và thu hồi

| Mã quy tắc | Nội dung áp dụng | Chính sách |
|---|---|---|
| SIG-G0-BRR-25 | Hủy nháp, từ chối, hết hạn hoặc thu hồi phải ghi nhận lý do, tác nhân và trạng thái liên quan. Không mở lượt mới sau khi hồ sơ ở trạng thái kết thúc. | DEC-06 |
| SIG-G0-BRR-26 | Khi thu hồi có hiệu lực, các lượt chưa hoàn thành không được tiếp tục ký. | DEC-06 |
| SIG-G0-BRR-27 | Thu hồi không được làm mất các quyết định ký đã xảy ra hoặc sửa lịch sử hồ sơ đã hoàn tất. | DEC-06, DEC-07 |
| SIG-G0-BRR-28 | Hồ sơ thay thế phải có liên kết với hồ sơ gốc. Lượt ký đến muộn không được áp dụng sang hồ sơ thay thế. | DEC-05, DEC-06 |
| SIG-G0-BRR-29 | Xung đột ký và thu hồi phải được xử lý nguyên tử, bảo đảm một kết quả cuối cùng nhất quán theo chính sách. | DEC-09 |

### Quy tắc dùng chung

| Mã quy tắc | Nội dung áp dụng | Chính sách |
|---|---|---|
| SIG-G0-BRR-30 | Mọi thao tác phải được kiểm tra quyền tại máy chủ, kể cả URL trực tiếp, tải file, export và tác vụ nền. | DEC-08 |
| SIG-G0-BRR-31 | Hành động nhạy cảm phải truy vết được người thao tác, thời điểm, trạng thái trước/sau và lý do. | DEC-07 |
| SIG-G0-BRR-32 | Trao đổi liên phân hệ phải có mã nguồn, mã yêu cầu hoặc sự kiện, phiên bản và cơ chế chống xử lý trùng. | DEC-11 |
| SIG-G0-BRR-33 | Không đưa mật khẩu, token hoặc khóa tích hợp vào giao diện hay bản xuất. Triển khai sử dụng HTTPS/TLS. | DEC-08, DEC-10 |
| SIG-G0-BRR-34 | Không tuyên bố quy trình review hoặc ảnh chữ ký là chữ ký số có chứng thư khi chưa có căn cứ xác nhận. | DEC-01, DEC-10 |
| SIG-G0-BRR-35 | Khi tính năng hoặc phân hệ phụ thuộc bị tắt, phải chặn thao tác mới phù hợp và giữ trạng thái có thể truy vết. | DEC-11 |

### AI hỗ trợ rà soát hợp đồng

| Mã quy tắc | Nội dung áp dụng | Chính sách |
|---|---|---|
| SIG-G0-BRR-36 | AI-01 phải sử dụng tài liệu đúng phiên bản, cấu trúc dữ liệu được duyệt và dữ liệu có quyền sử dụng. | DEC-12 |
| SIG-G0-BRR-37 | Kết quả AI-01 phải có trường hoặc điều khoản, độ tin cậy và căn cứ theo DEC-12. Ghi trang và đoạn nguồn khi tìm thấy, phân biệt vắng mặt với thiếu căn cứ. | DEC-12 |
| SIG-G0-BRR-38 | AI-02 phải sử dụng playbook có phiên bản và điều kiện kiểm tra được người có thẩm quyền xác nhận. | DEC-13 |
| SIG-G0-BRR-39 | AI-02 phải phân biệt compliant, deviation, missing và insufficient-context. Kết quả phải có nguồn và độ tin cậy. | DEC-13 |
| SIG-G0-BRR-40 | AI chỉ tạo đề nghị. Không tự ký, tự thêm người ký, tự từ chối hợp đồng hoặc kết luận pháp lý. | DEC-12, DEC-13 |
| SIG-G0-BRR-41 | Áp dụng kết quả AI phải qua kiểm tra quyền, phiên bản, tính hợp lệ của dữ liệu và xác nhận của con người. | DEC-08, DEC-12, DEC-13 |
| SIG-G0-BRR-42 | Nguồn thay đổi hoặc quyền bị thu hồi phải làm kết quả AI cũ hết hiệu lực. | DEC-08, DEC-12, DEC-13 |
| SIG-G0-BRR-43 | Model phải do nhóm tự huấn luyện hoặc fine-tune và vận hành nội bộ, có checkpoint hợp lệ và đáp ứng các gate tương ứng trước khi đưa vào sử dụng. Không sử dụng API ngoài thay phần học. | DEC-12, DEC-13 |
| SIG-G0-BRR-44 | Thiếu dữ liệu đủ điều kiện thì dừng huấn luyện chức năng AI tương ứng. Không tạo dữ liệu kiểm thử ngẫu nhiên để đạt số lượng. | DEC-12, DEC-13 |
| SIG-G0-BRR-45 | Khi AI lỗi, quá thời gian xử lý hoặc không đủ căn cứ, luồng nghiệp vụ gốc vẫn phải sử dụng được. | DEC-12, DEC-13 |

<a id="nguon"></a>

## 11. Đối chiếu theo luồng nghiệp vụ và nguồn tham khảo

Mã luồng và yêu cầu lấy từ `Odoo/Sign/REQUIREMENTS.md`. Mỗi dòng áp dụng thêm BRR-30–35 về quyền, nhật ký và trao đổi dữ liệu.

| Luồng chính | Yêu cầu nguồn | Quy tắc chính |
|---|---|---|
| SIG-MF-01 · Chuẩn bị hồ sơ | SIG-FR-01 / SIG-RQ-CORE-01 | BRR-01–06 |
| SIG-MF-02 · Mời và xác minh | SIG-FR-02 / SIG-RQ-CORE-02 | BRR-07–12 |
| SIG-MF-03 · Xem và quyết định ký | SIG-FR-03 / SIG-RQ-CORE-03 | BRR-13–18, 25 |
| SIG-MF-04 · Hoàn tất và lưu chứng cứ | SIG-FR-04 / SIG-RQ-CORE-04 | BRR-19–24 |
| SIG-MF-05 · Từ chối, hết hạn, thu hồi | SIG-FR-05 / SIG-RQ-CORE-05 | BRR-25–29 |
| SIG-MF-06 · Trích xuất nội dung | SIG-FR-06 / SIG-AI-01-RQ-01–10 | BRR-36–37, 40–45 |
| SIG-MF-07 · Đối chiếu điều khoản | SIG-FR-07 / SIG-AI-02-RQ-01–10 | BRR-38–45 |

| Nguồn tham khảo | Nội dung đối chiếu |
|---|---|
| [FPT.eContract – Ký tài liệu](https://econtract.fpt.com/bai-huong-dan/ky-tai-lieu/) · [Kênh OTP, mục 3.2](https://econtract.fpt.com/chinh-sach-xu-ly-du-lieu-ca-nhan/) | DEC-01, 02, 10 · Ký ảnh có xác minh qua SMS hoặc email và phân biệt với ký số. |
| [Nestlé Việt Nam – Hướng dẫn hợp đồng điện tử](https://www.nestle.com.vn/vi/electronic-contract-guideline) | DEC-04–06 · Thông báo tài liệu mới, chỉnh sửa, hủy hoặc hoàn thành cho đối tác. |
| [Odoo Sign – Hướng dẫn nghiệp vụ](https://www.odoo.com/documentation/18.0/applications/productivity/sign.html) | DEC-03, 07, 08 · Người ký, thứ tự ký và tài liệu kết quả. |
| [Docusign – AI hỗ trợ ký](https://support.docusign.com/s/document-item?bundleId=yca1573855023892&language=en_US&topicId=dvd1751051359819.html) · [AI hỗ trợ rà soát](https://www.docusign.com/products/ai-assisted-review) | DEC-12, 13 · Trích xuất thông tin và đối chiếu điều khoản. |

**Quy định riêng của dự án** gồm các mốc 5 phút, 5 lần sai, 60 giây, 7 ngày và 30 ngày, xác minh khi từ chối, ký tuần tự, ma trận quyền, chuyển trạng thái, bảo toàn chứng cứ, xử lý đồng thời, tích hợp và ngưỡng dữ liệu AI. Các nguồn trên chỉ dùng để tham khảo quy trình.
