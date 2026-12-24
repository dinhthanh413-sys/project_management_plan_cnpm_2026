
# PMP-56 – Xác nhận chính sách nghiệp vụ và phạm vi triển khai G0

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Học phần | Công nghệ phần mềm – 122005 |
| Mã nhiệm vụ | PMP-56 |
| Tên nhiệm vụ | SIG-G0 – Xác nhận chính sách nghiệp vụ và phạm vi triển khai |
| Sprint | Sprint 2 |
| Người thực hiện | Trần Đình Thành |
| Reviewer | Nguyễn Quốc Tuấn  |
| Ngày lập | 18/12/2026 |
| Ngày cập nhật | 25/12/2026 |
| Phiên bản | v0.4 |
| Trạng thái tài liệu | Draft |
| Trạng thái Gate G0 | Pending |
| Baseline kỹ thuật | Odoo 19.0 Community |
| Add-on dự kiến | erp_sign_student |
| Repository | project_management_plan_cnpm_2026 |
| Branch | PMP-56-business-policy-g0 |

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

Tài liệu nhằm xác định, phân loại và quản lý các quy tắc nghiệp vụ, chính sách và quyết định cần được xác nhận tại Gate G0 trước khi triển khai phân hệ Sign trên Odoo 19 Community.

Việc xác nhận chính sách tại G0 nhằm bảo đảm:

- Các thành viên có cách hiểu thống nhất về nghiệp vụ.
- Các yêu cầu chức năng được xây dựng trên căn cứ rõ ràng.
- Các quy tắc nghiệp vụ có khả năng truy vết đến tài liệu nguồn.
- Những chính sách chưa được xác nhận không bị mặc định thành yêu cầu triển khai.
- Các quyết định ảnh hưởng đến thiết kế, lập trình và kiểm thử được quản lý tập trung.
- Phạm vi triển khai phù hợp với khả năng của Odoo Community và nguồn lực thực tế của nhóm.
- Hai chức năng AI được triển khai đúng ranh giới nghiệp vụ và tiêu chuẩn AI của đề bài.

### 2.2. Phạm vi nghiệp vụ

Tài liệu bao quát năm luồng nghiệp vụ cốt lõi và hai luồng AI của phân hệ Sign.

| STT | User Requirement | Functional Requirement | Main Flow | Nội dung |
|---|---|---|---|---|
| 1 | SIG-UR-01 | SIG-FR-01 | SIG-MF-01 | Chuẩn bị hồ sơ và tuyến ký |
| 2 | SIG-UR-02 | SIG-FR-02 | SIG-MF-02 | Phát hành lời mời và xác minh người ký |
| 3 | SIG-UR-03 | SIG-FR-03 | SIG-MF-03 | Xem và thực hiện quyết định ký |
| 4 | SIG-UR-04 | SIG-FR-04 | SIG-MF-04 | Hoàn thành tuyến và lưu bộ chứng cứ |
| 5 | SIG-UR-05 | SIG-FR-05 | SIG-MF-05 | Từ chối, hết hạn hoặc thu hồi hồ sơ ký |
| 6 | SIG-UR-06 | SIG-FR-06 | SIG-MF-06 | Trích điều khoản và thông tin quan trọng trước ký |
| 7 | SIG-UR-07 | SIG-FR-07 | SIG-MF-07 | Đánh dấu sai khác điều khoản so với playbook đã duyệt |

Các mã FR và MF được giữ nguyên theo REQUIREMENTS.md của phân hệ Sign. Các mã UR được sử dụng theo quy ước phân tích yêu cầu của dự án.

### 2.3. Ngoài phạm vi

PMP-56 không bao gồm:

- Lập trình add-on Sign.
- Thiết kế chi tiết cơ sở dữ liệu, API hoặc giao diện.
- Tích hợp thực tế nhà cung cấp chữ ký số.
- Huấn luyện và đánh giá thực nghiệm hai model AI.
- Kiểm thử end-to-end hệ thống.
- Chứng nhận giá trị pháp lý của chữ ký.
- Tự phê duyệt các chính sách thay chủ nghiệp vụ.

Các nội dung trên được thực hiện tại những nhiệm vụ và giai đoạn tương ứng sau khi có đủ căn cứ.

## 3. Tài liệu nguồn và nhiệm vụ liên quan

### 3.1. Danh mục tài liệu nguồn

| Mã nguồn | Tài liệu | Phạm vi sử dụng |
|---|---|---|
| SRC-01 | REQUIREMENTS.md – Odoo Sign | Nguồn đặc tả nghiệp vụ chính |
| SRC-02 | CUSTOMIZATION.md – Odoo Sign | Định hướng custom phân hệ |
| SRC-03 | CUSTOMIZATION_GUIDE.md | Quy chuẩn triển khai Odoo |
| SRC-04 | AI_REQUIREMENTS_STANDARD.md | Quy chuẩn dữ liệu, model, đánh giá và vận hành AI |
| SRC-05 | REFERENCE_SOURCES.md | Danh mục nguồn tham khảo |
| SRC-06 | EXAMPLES.md – Odoo Sign | Ví dụ nghiệp vụ và tình huống kiểm thử |
| SRC-07 | Jira PMP-56 | Phạm vi nhiệm vụ và điều kiện nghiệm thu |
| SRC-08 | Jira PMP-29 và PMP-40 | Khảo sát Fit-Gap |
| SRC-09 | Jira PMP-32 và PMP-49 | Đánh giá khả thi AI tại G0 |
| SRC-10 | Jira PMP-33 đến PMP-39 | Phân tích chi tiết các User Requirements |
| SRC-11 | FPT.eContract – Hướng dẫn ký tài liệu | Phương thức ký ảnh có xác thực OTP qua SMS hoặc email; phân biệt với ký số |
| SRC-12 | FPT.eContract – Chính sách xử lý dữ liệu cá nhân, mục 3.2 | Điều kiện sử dụng SMS OTP và Email OTP |
| SRC-13 | Nestlé Việt Nam – FPT.eContract: Xem xét/Ký/Điều phối luồng ký | Minh chứng hướng dẫn người dùng và thao tác OTP trong quy trình triển khai thực tế |

SRC-01 là căn cứ trực tiếp để xây dựng Business Rules Register trong phiên bản v0.1.

Các tài liệu bổ sung và sản phẩm của nhiệm vụ liên quan phải được đối chiếu trước khi cập nhật trạng thái quyết định.

Việc liệt kê tài liệu trong danh mục nguồn không đồng nghĩa toàn bộ tài liệu hoặc kết quả khảo sát đã được nghiệm thu.

### 3.2. Nguồn tham khảo phần mềm

- Odoo Sign: https://www.odoo.com/documentation/18.0/applications/productivity/sign.html
- Odoo Community source code: https://github.com/odoo/odoo
- Odoo 19 Developer Documentation: https://www.odoo.com/documentation/19.0/developer.html
- Docusign AI-Assisted Review: https://www.docusign.com/products/ai-assisted-review

Tài liệu Odoo 18 Sign được sử dụng làm nguồn tham khảo hành vi nghiệp vụ theo REQUIREMENTS.md, không phải bằng chứng rằng toàn bộ tính năng Sign có sẵn trong Odoo 19 Community.

Nguồn tham khảo Docusign không đồng nghĩa nhóm được phép sử dụng API hoặc model của Docusign để thay thế yêu cầu tự huấn luyện AI.

### 3.3. Nhiệm vụ Jira liên quan

| Mã nhiệm vụ | Nội dung liên quan | Liên kết |
|---|---|---|
| PMP-29 | Khảo sát Fit-Gap | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-29) |
| PMP-32 | Đánh giá khả thi AI | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-32) |
| PMP-33 | SIG-UR-01 | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-33) |
| PMP-34 | SIG-UR-02 | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-34) |
| PMP-35 | SIG-UR-03 | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-35) |
| PMP-36 | SIG-UR-04 | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-36) |
| PMP-37 | SIG-UR-05 | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-37) |
| PMP-38 | SIG-UR-07 | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-38) |
| PMP-39 | SIG-UR-06 | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-39) |
| PMP-40 | Fit-Gap Odoo Community | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-40) |
| PMP-47 | Khả thi SIG-AI-01 | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-47) |
| PMP-48 | Khả thi SIG-AI-02 | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-48) |
| PMP-49 | Tổng hợp đánh giá AI tại G0 | [Jira](https://dinhthanh413.atlassian.net/browse/PMP-49) |

### 3.4. Nguồn tham khảo bổ sung cho DEC-01

| Mã nguồn | Tài liệu | Nội dung có thể đối chiếu | Giới hạn sử dụng |
|---|---|---|---|
| SRC-11 | [FPT.eContract – Ký tài liệu](https://econtract.fpt.com/bai-huong-dan/ky-tai-lieu/) | Mô tả ký ảnh có xác thực OTP qua SMS hoặc email; đồng thời liệt kê riêng USB Token, ký số từ xa và chứng thư số một lần. | Chứng minh hành vi và phương thức được sản phẩm FPT công bố, không chứng minh mọi phương thức có giá trị pháp lý như nhau. |
| SRC-12 | [FPT.eContract – Chính sách xử lý dữ liệu cá nhân, mục 3.2](https://econtract.fpt.com/chinh-sach-xu-ly-du-lieu-ca-nhan/) | Nêu điều kiện sử dụng SMS OTP và Email OTP; SMS gắn với số điện thoại của người ký trong luồng, Email OTP gắn với email của người ký trong luồng. | Là điều kiện dịch vụ của FPT.eContract, không mặc nhiên là chính sách bắt buộc của dự án. |
| SRC-13 | [Nestlé Việt Nam – FPT.eContract: Xem xét/Ký/Điều phối luồng ký (PDF)](https://www.nestle.com.vn/sites/g/files/pydnoa216/files/2022-07/3-FPT.eContract-Xem-xet-Ky-va-%C4%90ieu-phoi-luong-ky-tai-lieu.pdf) | Hướng dẫn thao tác ký có OTP qua email/SMS và phân biệt quy trình ký ảnh với ký số USB Token/FPT.eSignCloud. | Là tài liệu hướng dẫn sử dụng được công khai trên website Nestlé; không coi là toàn bộ quy chế nội bộ hoặc căn cứ pháp lý độc lập. |

**Ghi nhận trải nghiệm sử dụng:** Người phụ trách PMP-56 cho biết đã từng sử dụng eContract với xác thực OTP qua SMS/Email. Thông tin này được dùng làm đầu vào tham khảo trải nghiệm người dùng và định hướng lựa chọn phương thức PoC; không thay thế tài liệu sản phẩm, xác nhận của chủ nghiệp vụ hoặc đánh giá pháp lý.

**Nguyên tắc đối chiếu:** OTP SMS/Email trong luồng ký ảnh phải được phân biệt với OTP dùng để đăng nhập/xác thực tài khoản và với OTP được sử dụng trong quy trình ký số bằng chứng thư số. Việc một thao tác có OTP không tự động biến chữ ký ảnh thành chữ ký số.

## 4. Quy ước quản lý quy tắc và quyết định

### 4.1. Business Rule

Business Rule là quy tắc hoặc ràng buộc chi phối cách hệ thống thực hiện nghiệp vụ.

Ví dụ: chỉ người đúng lượt và đủ mức xác minh mới được thực hiện quyết định ký.

Business Rule xác định điều kiện phải tuân thủ, không nhất thiết quy định toàn bộ cách hiện thực kỹ thuật.

### 4.2. Business Policy

Business Policy là chính sách cụ thể do chủ nghiệp vụ hoặc người có thẩm quyền xác nhận.

Ví dụ: phương thức xác minh người ký được sử dụng, thời hạn lời mời và điều kiện cho phép ký song song.

Một Business Rule có thể đã được đặc tả nhưng vẫn cần Business Policy để xác định các tham số hoặc điều kiện chi tiết.

### 4.3. Decision Log

Decision Log là danh sách quản lý các vấn đề cần quyết định, phương án đề xuất, căn cứ, người có thẩm quyền và kết quả xác nhận.

Decision Log không thay thế Business Rules Register mà bổ sung thông tin về quá trình xác nhận chính sách.

### 4.4. Quy ước mã định danh

| Đối tượng | Quy ước | Ví dụ |
|---|---|---|
| Business Rule | SIG-G0-BRR-xx | SIG-G0-BRR-01 |
| Decision | SIG-G0-DEC-xx | SIG-G0-DEC-01 |
| Pending Item | SIG-G0-PEN-xx | SIG-G0-PEN-01 |
| Source | SRC-xx | SRC-01 |

Các mã trên là mã quản lý nội bộ được đề xuất tại PMP-56, không thay thế các mã BR, UR, FR, MF, RQ và AC đã được sử dụng trong dự án.

Khi tích hợp với tài liệu phân tích chi tiết của PMP-33 đến PMP-39, cần ánh xạ các Business Rule tương ứng, tránh tạo nhiều quy tắc có cùng nội dung nhưng khác ý nghĩa.

### 4.5. Trạng thái quản lý

| Trạng thái | Ý nghĩa |
|---|---|
| Specified | Quy tắc đã được nêu trong tài liệu nguồn |
| Proposed | Phương án do nhóm đề xuất, chưa được phê duyệt |
| Pending | Chưa đủ căn cứ hoặc chưa có quyết định chính thức |
| Confirmed | Đã được người có thẩm quyền xác nhận và có minh chứng |
| Rejected | Phương án đã bị từ chối, có ghi nhận lý do |
| Superseded | Quyết định hoặc quy tắc đã được thay thế bởi phiên bản mới |

Specified không đồng nghĩa Confirmed.

Một quy tắc được ghi trong tài liệu nguồn có thể được sử dụng làm căn cứ phân tích, nhưng các chính sách chi tiết liên quan vẫn phải được xác nhận tại G0.

## 5. Business Rules Register

### 5.1. Quy tắc chuẩn bị hồ sơ và tuyến ký

| Mã quy tắc | Nội dung | Nguồn | UR/FR/MF liên quan | Trạng thái | Quyết định liên quan |
|---|---|---|---|---|---|
| SIG-G0-BRR-01 | Người khởi tạo phải có quyền sử dụng tài liệu và phiên bản được chọn. | SRC-01, mục 3, 6/MF-01 | UR-01 / FR-01 / MF-01 | Specified | DEC-08 |
| SIG-G0-BRR-02 | Hồ sơ ký phải gắn với phiên bản và checksum xác định. | SRC-01, mục 4, 6/MF-01, 12/CORE-01 | UR-01 / FR-01 / MF-01 | Specified | DEC-05 |
| SIG-G0-BRR-03 | Không thay đổi file gốc của hồ sơ đang ký; thay nội dung phải tạo hồ sơ hoặc phiên bản mới. | SRC-01, mục 5, 12/CORE-01 | UR-01, UR-05 / FR-01, FR-05 / MF-01, MF-05 | Specified | DEC-05 |
| SIG-G0-BRR-04 | Tuyến ký phải xác định người ký, vai trò, thứ tự và vị trí hoặc phần cần xác nhận. | SRC-01, mục 4, 6/MF-01 | UR-01 / FR-01 / MF-01 | Specified | DEC-03 |
| SIG-G0-BRR-05 | Người ký không hợp lệ phải được yêu cầu chỉnh sửa trước khi lưu hồ sơ hợp lệ. | SRC-01, mục 6/MF-01 | UR-01 / FR-01 / MF-01 | Specified | DEC-02, DEC-08 |
| SIG-G0-BRR-06 | Hồ sơ phải có phương thức xác minh và hạn ký theo chính sách được chốt. | SRC-01, mục 6/MF-01, mục 9 | UR-01 / FR-01 / MF-01 | Specified | DEC-02, DEC-04 |

### 5.2. Quy tắc phát hành lời mời và xác minh

| Mã quy tắc | Nội dung | Nguồn | UR/FR/MF liên quan | Trạng thái | Quyết định liên quan |
|---|---|---|---|---|---|
| SIG-G0-BRR-07 | Chỉ phát hành hồ sơ khi đủ dữ liệu bắt buộc, đúng quyền và có phương thức xác minh đã cấu hình. | SRC-01, mục 6/MF-02 | UR-02 / FR-02 / MF-02 | Specified | DEC-02, DEC-08 |
| SIG-G0-BRR-08 | Lời mời hoặc liên kết phải có thời hạn. | SRC-01, mục 6/MF-02, 12/CORE-02 | UR-02 / FR-02 / MF-02 | Specified | DEC-04 |
| SIG-G0-BRR-09 | Biết URL hồ sơ không đủ để thực hiện ký trái danh tính. | SRC-01, SIG-AC-02 | UR-02 / FR-02 / MF-02 | Specified | DEC-02 |
| SIG-G0-BRR-10 | Xác minh thất bại phải bị giới hạn số lần thử và không được cấp quyền thao tác. | SRC-01, mục 6/MF-02 | UR-02 / FR-02 / MF-02 | Specified | DEC-02 |
| SIG-G0-BRR-11 | Token hết hạn hoặc đã sử dụng không được dùng để ký lại; không ghi secret vào log. | SRC-01, mục 12/CORE-02 | UR-02 / FR-02 / MF-02 | Specified | DEC-04, DEC-05 |
| SIG-G0-BRR-12 | Cấp lại lời mời phải đúng quyền và không tạo người ký trùng. | SRC-01, mục 6/MF-02, 12/CORE-02 | UR-02 / FR-02 / MF-02 | Specified | DEC-05 |

### 5.3. Quy tắc thực hiện quyết định ký

| Mã quy tắc | Nội dung | Nguồn | UR/FR/MF liên quan | Trạng thái | Quyết định liên quan |
|---|---|---|---|---|---|
| SIG-G0-BRR-13 | Chỉ người đúng lượt và đủ xác minh mới được thực hiện quyết định ký. | SRC-01, mục 5, 6/MF-03 | UR-03 / FR-03 / MF-03 | Specified | DEC-02, DEC-03 |
| SIG-G0-BRR-14 | Quyết định ký phải gắn với đúng người ký và phiên bản tài liệu. | SRC-01, mục 6/MF-03, 12/CORE-03 | UR-03 / FR-03 / MF-03 | Specified | DEC-01, DEC-02 |
| SIG-G0-BRR-15 | Không cho ký khi thiếu trường bắt buộc hoặc checksum tài liệu thay đổi. | SRC-01, mục 6/MF-03, 12/CORE-03 | UR-03 / FR-03 / MF-03 | Specified | DEC-01, DEC-05 |
| SIG-G0-BRR-16 | Gửi lại cùng quyết định không được tạo thêm lượt ký hoặc hiệu ứng nghiệp vụ trùng. | SRC-01, SIG-AC-03, 12/CORE-03 | UR-03 / FR-03 / MF-03 | Specified | DEC-09 |
| SIG-G0-BRR-17 | Khi chưa rõ kết quả từ nhà cung cấp, hồ sơ phải chờ xác minh, không tự coi thành công hoặc ký lại mù. | SRC-01, mục 6/MF-03, mục 7 | UR-03 / FR-03 / MF-03 | Specified | DEC-10 |
| SIG-G0-BRR-18 | Giao diện phải thể hiện loại ký và mức xác minh, không đánh đồng giá trị pháp lý của các phương thức ký. | SRC-01, mục 5, mục 9 | UR-03 / FR-03 / MF-03 | Specified | DEC-01, DEC-10 |

### 5.4. Quy tắc hoàn thành tuyến và lưu chứng cứ

| Mã quy tắc | Nội dung | Nguồn | UR/FR/MF liên quan | Trạng thái | Quyết định liên quan |
|---|---|---|---|---|---|
| SIG-G0-BRR-19 | Kết quả lượt ký phải được xác minh trước khi mở lượt tiếp theo hoặc hoàn thành tuyến. | SRC-01, mục 6/MF-04 | UR-04 / FR-04 / MF-04 | Specified | DEC-03 |
| SIG-G0-BRR-20 | Chỉ hoàn thành hồ sơ khi đủ các lượt bắt buộc và chứng cứ; hồ sơ có người ký từ chối không được coi hoàn tất. | SRC-01, SIG-AC-04, 12/CORE-04 | UR-04 / FR-04 / MF-04 | Specified | DEC-03, DEC-06 |
| SIG-G0-BRR-21 | Bộ chứng cứ phải truy vết được phiên bản, quyết định, thời điểm, kết quả xác minh và file kết quả. | SRC-01, mục 4, 12/CORE-04 | UR-04 / FR-04 / MF-04 | Specified | DEC-07 |
| SIG-G0-BRR-22 | Chứng cứ phải được ghi nối tiếp và bảo toàn tính bất biến theo chính sách. | SRC-01, mục 4 | UR-04 / FR-04 / MF-04 | Specified | DEC-07 |
| SIG-G0-BRR-23 | Callback lặp không được tạo thêm chứng cứ hoặc gửi lại lượt tiếp theo. | SRC-01, mục 6/MF-04 | UR-04 / FR-04 / MF-04 | Specified | DEC-09 |
| SIG-G0-BRR-24 | File kết quả phải truy vết về hồ sơ nguồn; kết quả tích hợp chưa xác nhận không được coi thành công. | SRC-01, mục 6/MF-04, mục 7 | UR-04 / FR-04 / MF-04 | Specified | DEC-11 |

### 5.5. Quy tắc từ chối, hết hạn và thu hồi

| Mã quy tắc | Nội dung | Nguồn | UR/FR/MF liên quan | Trạng thái | Quyết định liên quan |
|---|---|---|---|---|---|
| SIG-G0-BRR-25 | Từ chối, hết hạn hoặc thu hồi phải ghi nhận lý do, tác nhân và trạng thái liên quan. | SRC-01, mục 4, 6/MF-05 | UR-05 / FR-05 / MF-05 | Specified | DEC-06 |
| SIG-G0-BRR-26 | Khi thu hồi có hiệu lực, các lượt chưa hoàn thành không được tiếp tục ký. | SRC-01, mục 6/MF-05, SIG-AC-05 | UR-05 / FR-05 / MF-05 | Specified | DEC-06 |
| SIG-G0-BRR-27 | Thu hồi không được làm mất các quyết định ký đã xảy ra hoặc sửa lịch sử hồ sơ đã hoàn tất. | SRC-01, mục 6/MF-05 | UR-05 / FR-05 / MF-05 | Specified | DEC-06, DEC-07 |
| SIG-G0-BRR-28 | Hồ sơ thay thế phải có liên kết với hồ sơ gốc; lượt ký đến muộn không được áp dụng sang hồ sơ thay thế. | SRC-01, mục 4, 6/MF-05 | UR-05 / FR-05 / MF-05 | Specified | DEC-05, DEC-06 |
| SIG-G0-BRR-29 | Xung đột ký và thu hồi phải được xử lý nguyên tử, bảo đảm một kết quả cuối cùng nhất quán theo chính sách. | SRC-01, mục 12/CORE-05 | UR-05 / FR-05 / MF-05 | Specified | DEC-09 |

### 5.6. Quy tắc dùng chung

| Mã quy tắc | Nội dung | Nguồn | UR/FR/MF liên quan | Trạng thái | Quyết định liên quan |
|---|---|---|---|---|---|
| SIG-G0-BRR-30 | Mọi thao tác phải được kiểm tra quyền tại máy chủ, kể cả URL trực tiếp, tải file, export và tác vụ nền. | SRC-01, mục 3, mục 8 | UR-01..07 / FR-01..07 / MF-01..07 | Specified | DEC-08 |
| SIG-G0-BRR-31 | Hành động nhạy cảm phải truy vết được người thao tác, thời điểm, trạng thái trước/sau và lý do. | SRC-01, mục 8 | UR-01..07 / FR-01..07 / MF-01..07 | Specified | DEC-07 |
| SIG-G0-BRR-32 | Trao đổi liên phân hệ phải có mã nguồn, mã yêu cầu hoặc sự kiện, phiên bản và cơ chế chống xử lý trùng. | SRC-01, mục 7 | UR-01, UR-04, UR-05 / FR-01, FR-04, FR-05 / MF-01, MF-04, MF-05 | Specified | DEC-11 |
| SIG-G0-BRR-33 | Không đưa mật khẩu, token hoặc khóa tích hợp vào giao diện hay bản xuất; triển khai sử dụng HTTPS/TLS. | SRC-01, mục 8 | UR-01..07 / FR-01..07 / MF-01..07 | Specified | DEC-08, DEC-10 |
| SIG-G0-BRR-34 | Không tuyên bố quy trình review hoặc ảnh chữ ký là chữ ký số có chứng thư khi chưa có căn cứ xác nhận. | SRC-01, mục 9, mục 11 | UR-01..05 / FR-01..05 / MF-01..05 | Specified | DEC-01, DEC-10 |
| SIG-G0-BRR-35 | Khi tính năng hoặc phân hệ phụ thuộc bị tắt, phải chặn thao tác mới phù hợp và giữ trạng thái có thể truy vết. | SRC-01, mục 3, mục 7 | UR-01..07 / FR-01..07 / MF-01..07 | Specified | DEC-11 |

### 5.7. Quy tắc nghiệp vụ liên quan đến AI

| Mã quy tắc | Nội dung | Nguồn | UR/FR/MF liên quan | Trạng thái | Quyết định liên quan |
|---|---|---|---|---|---|
| SIG-G0-BRR-36 | AI-01 phải sử dụng tài liệu đúng phiên bản, schema được duyệt và dữ liệu có quyền sử dụng. | SRC-01, mục 13.1, AI-01-RQ-01 | UR-06 / FR-06 / MF-06 | Specified | DEC-12 |
| SIG-G0-BRR-37 | Kết quả AI-01 phải có trường hoặc điều khoản, page/span, confidence và khả năng từ chối dự đoán khi thiếu căn cứ. | SRC-01, AI-01-RQ-04 | UR-06 / FR-06 / MF-06 | Specified | DEC-12 |
| SIG-G0-BRR-38 | AI-02 phải sử dụng playbook có phiên bản và điều kiện kiểm tra được người có thẩm quyền xác nhận. | SRC-01, AI-02-RQ-01 | UR-07 / FR-07 / MF-07 | Specified | DEC-13 |
| SIG-G0-BRR-39 | AI-02 phải phân biệt compliant, deviation, missing và insufficient-context; kết quả phải có nguồn và confidence. | SRC-01, AI-02-RQ-01, RQ-04 | UR-07 / FR-07 / MF-07 | Specified | DEC-13 |
| SIG-G0-BRR-40 | AI chỉ tạo đề nghị; không tự ký, tự thêm người ký, tự từ chối hợp đồng hoặc kết luận pháp lý. | SRC-01, mục 12/CORE-01, CORE-03, AI-01/02-RQ-08 | UR-01, UR-03, UR-06, UR-07 / FR-01, FR-03, FR-06, FR-07 / MF-01, MF-03, MF-06, MF-07 | Specified | DEC-12, DEC-13 |
| SIG-G0-BRR-41 | Áp dụng kết quả AI phải qua kiểm tra quyền, phiên bản, validator và xác nhận của con người. | SRC-01, AI-01/02-RQ-08 | UR-06, UR-07 / FR-06, FR-07 / MF-06, MF-07 | Specified | DEC-08, DEC-12, DEC-13 |
| SIG-G0-BRR-42 | Nguồn thay đổi hoặc quyền bị thu hồi phải làm kết quả AI cũ hết hiệu lực. | SRC-01, AI-01/02-RQ-09 | UR-06, UR-07 / FR-06, FR-07 / MF-06, MF-07 | Specified | DEC-08, DEC-12, DEC-13 |
| SIG-G0-BRR-43 | Model phải do nhóm tự huấn luyện hoặc fine-tune và vận hành nội bộ; không sử dụng API ngoài thay phần học. | SRC-01, mục 13, AI-01/02-RQ-02, RQ-09 | UR-06, UR-07 / FR-06, FR-07 / MF-06, MF-07 | Specified | DEC-12, DEC-13 |
| SIG-G0-BRR-44 | Thiếu dữ liệu đủ điều kiện phải dừng G0; không dựng dữ liệu test ngẫu nhiên để đạt số lượng. | SRC-01, AI-01/02-RQ-03 | UR-06, UR-07 / FR-06, FR-07 / MF-06, MF-07 | Specified | DEC-12, DEC-13 |
| SIG-G0-BRR-45 | Khi AI lỗi, timeout hoặc không đủ căn cứ, luồng nghiệp vụ gốc vẫn phải sử dụng được. | SRC-01, mục 13/MF-06, MF-07 | UR-06, UR-07 / FR-06, FR-07 / MF-06, MF-07 | Specified | DEC-12, DEC-13 |

### 5.8. Tổng hợp Business Rules Register

| Nhóm quy tắc | Số lượng |
|---|---:|
| Chuẩn bị hồ sơ và tuyến ký | 6 |
| Phát hành lời mời và xác minh | 6 |
| Thực hiện quyết định ký | 6 |
| Hoàn thành tuyến và lưu chứng cứ | 6 |
| Từ chối, hết hạn và thu hồi | 5 |
| Quy tắc dùng chung | 6 |
| Quy tắc liên quan đến AI | 10 |
| Tổng cộng | 45 |

Các quy tắc trên được tổng hợp từ đặc tả nguồn, không phải 45 yêu cầu chức năng mới.

Toàn bộ 45 quy tắc được ghi nhận ở trạng thái Specified trong bản Draft v0.1 và tiếp tục được duy trì tại phiên bản v0.2. Các chính sách chi tiết liên quan vẫn cần được xác nhận tại G0.
## 6. Phân tích các chính sách nghiệp vụ cần xác nhận

### 6.1. Phương thức ký – SIG-G0-DEC-01

#### Căn cứ

- SRC-01, mục 1, mục 5, mục 9 và mục 11.
- SRC-11 – FPT.eContract, hướng dẫn ký tài liệu.
- SRC-12 – FPT.eContract, điều kiện sử dụng SMS OTP và Email OTP.
- SRC-13 – Nestlé Việt Nam, hướng dẫn xem xét/ký/điều phối luồng ký.
- SIG-FR-03, SIG-MF-03 và SIG-RQ-CORE-03.

#### Vấn đề cần xác nhận

Hệ thống cần xác định rõ phương thức thể hiện quyết định ký, phương thức xác thực người ký và phạm vi giá trị của từng phương thức.

Tài liệu FPT.eContract công khai phân biệt ký ảnh thông thường, ký ảnh có xác thực OTP qua SMS/email, ký số USB Token, ký số từ xa và ký số sử dụng chứng thư số một lần. Vì vậy, không được gom các phương thức này thành một loại duy nhất chỉ vì đều xuất hiện trong quy trình eContract.

Người phụ trách PMP-56 đã có trải nghiệm sử dụng eContract với xác thực OTP SMS/Email. Trải nghiệm này phù hợp để tham khảo luồng thao tác người dùng, nhưng không được xem là bằng chứng độc lập về danh tính pháp lý, tính toàn vẹn hoặc giá trị pháp lý của mọi giao dịch.

#### Phân biệt phương thức

| Phương thức | Cách hiểu trong PMP-56 | Giới hạn cần lưu ý |
|---|---|---|
| Ký ảnh thông thường | Người ký chọn chữ ký ảnh đã lưu, tải ảnh hoặc vẽ chữ ký lên tài liệu. | Không mặc nhiên có bước xác thực OTP và không được gọi là chữ ký số. |
| Ký ảnh có xác thực SMS OTP | Người ký xác nhận thao tác ký bằng mã OTP gửi đến số điện thoại đã khai báo trong luồng ký. | OTP hỗ trợ xác thực quyền kiểm soát kênh SMS tại thời điểm giao dịch; không tự chứng minh đầy đủ danh tính pháp lý. |
| Ký ảnh có xác thực Email OTP | Người ký xác nhận thao tác ký bằng mã OTP gửi đến email đã khai báo trong luồng ký. | OTP hỗ trợ xác thực quyền kiểm soát hộp thư tại thời điểm giao dịch; không tự chứng minh đầy đủ danh tính pháp lý. |
| Ký số USB Token/Remote CA/Cloud CA | Sử dụng chứng thư và dịch vụ ký số phù hợp với phương thức được cung cấp. | Là phạm vi khác với ký ảnh có OTP; cần xác minh chứng thư, nhà cung cấp và điều kiện pháp lý tương ứng. |

#### Phương án đề xuất

Đối với PoC eContract của nhóm, chọn **ký ảnh có xác thực OTP SMS hoặc Email** làm phương thức ký cần ưu tiên khảo sát và triển khai.

Định hướng nghiệp vụ:

1. Người khởi tạo chọn phương thức xác thực cho từng người ký theo thông tin liên hệ đã được xác nhận.
2. Hệ thống phải hỗ trợ cấu hình SMS OTP hoặc Email OTP; không tự chuyển kênh nếu chưa có quy tắc và sự đồng ý phù hợp.
3. Mã OTP phải gắn với đúng hồ sơ, phiên bản tài liệu, người ký và hành động ký.
4. Chỉ ghi nhận quyết định ký sau khi OTP hợp lệ và các điều kiện quyền/trạng thái được kiểm tra.
5. OTP phải có thời hạn, chỉ sử dụng một lần, giới hạn số lần thử và có cơ chế gửi lại an toàn.
6. Không lưu OTP dạng rõ trong log hoặc bộ chứng cứ; chỉ lưu dữ liệu sự kiện cần thiết để truy vết.
7. Giao diện và bộ chứng cứ phải thể hiện rõ đây là ký ảnh có xác thực OTP, không hiển thị hoặc quảng bá thành ký số nếu chưa có chứng thư số và cơ chế ký số tương ứng.
8. Nếu môi trường PoC chưa có SMS gateway hoặc thông tin tích hợp hợp lệ, nhóm chỉ được nghiệm thu kênh SMS sau khi có kiểm thử thật; không khai báo SMS đã hoạt động dựa trên mock hoặc ảnh giao diện. Email OTP và SMS OTP phải có kết quả kiểm chứng riêng.

Việc lựa chọn OTP SMS/Email cho PoC là **phương án đề xuất của nhóm**, chưa phải chính sách đã được chủ nghiệp vụ hoặc giảng viên xác nhận. Chi tiết số lần thử, thời hạn OTP, thời gian chờ gửi lại, nhà cung cấp SMS và điều kiện xác minh người ký được quản lý liên kết với DEC-02 và các yêu cầu bảo mật tương ứng.

#### Nội dung còn Pending

- Xác nhận chính thức ký ảnh có OTP SMS/Email là phương thức PoC được chấp nhận.
- Xác định loại hồ sơ và đối tượng ký được phép sử dụng từng kênh.
- Chọn kênh mặc định hay cho phép người khởi tạo lựa chọn theo từng người ký.
- Xác định chính sách thời hạn OTP, số lần thử, thời gian khóa và gửi lại; không tự sao chép thông số của nhà cung cấp.
- Xác định nhà cung cấp SMS, chi phí, sender ID, giới hạn gửi và điều kiện tích hợp.
- Xác định yêu cầu đối với email gửi OTP và khả năng kiểm soát gửi thư trong môi trường triển khai.
- Xác nhận ranh giới giữa xác thực OTP, ký ảnh điện tử và chữ ký số trong phạm vi báo cáo.
- Xác định phương thức ký số/chứng thư số nếu có yêu cầu mở rộng ngoài PoC.

Trạng thái: Proposed; Pending G0.

### 6.2. Mức xác minh người ký – SIG-G0-DEC-02

#### Căn cứ

- SRC-01, mục 3, SIG-MF-01, SIG-MF-02 và SIG-MF-03.
- SIG-AC-02.
- SIG-RQ-CORE-02.

#### Vấn đề cần xác nhận

Hệ thống phải bảo đảm người thực hiện quyết định ký là người có quyền trong hồ sơ và đáp ứng mức xác minh đã được quy định.

Các phương án xác minh có thể xem xét:

- Tài khoản nội bộ đã xác thực.
- Liên kết mời có thời hạn kết hợp xác minh danh tính.
- Mã xác minh một lần.
- Cơ chế xác minh do nhà cung cấp ký hỗ trợ.

#### Phương án đề xuất

Đối với phạm vi PoC nội bộ, xem xét sử dụng tài khoản đã xác thực kết hợp kiểm tra quyền trên từng hồ sơ và lượt ký.

Không sử dụng việc sở hữu URL như điều kiện duy nhất để cho phép ký.

#### Nội dung còn Pending

- Phương thức xác minh chính thức.
- Tiêu chí xác định người ký hợp lệ.
- Điều kiện xác minh lại.
- Số lần xác minh thất bại được phép.
- Thời gian khóa hoặc giới hạn thử.
- Chính sách xác minh người dùng bên ngoài.

Trạng thái: Pending G0.

### 6.3. Thứ tự ký và ký song song – SIG-G0-DEC-03

#### Căn cứ

- SRC-01, mục 4, SIG-MF-01, SIG-MF-03 và SIG-MF-04.
- SIG-AC-04.
- SIG-RQ-CORE-01 và SIG-RQ-CORE-04.

#### Vấn đề cần xác nhận

Tuyến ký có thể gồm nhiều người ký với vai trò và thứ tự khác nhau.

Các hình thức cần xem xét:

- Ký tuần tự: lượt tiếp theo chỉ được mở khi lượt trước đáp ứng điều kiện.
- Ký song song: nhiều lượt được mở trong cùng một nhóm.
- Ký kết hợp: tuyến gồm các nhóm tuần tự, trong mỗi nhóm có thể có nhiều lượt song song.

#### Phương án đề xuất

Sử dụng thứ tự ký và nhóm lượt ký làm căn cứ phân tích.

Đối với các lượt bắt buộc, hồ sơ chỉ hoàn tất khi toàn bộ điều kiện bắt buộc được đáp ứng.

Không tự động bỏ qua người ký bắt buộc.

#### Ví dụ minh họa

Ví dụ ký tuần tự:

Người ký A → Người ký B → Người ký C → Hoàn tất.

Ví dụ ký kết hợp:

Người ký A → Nhóm ký song song B và C → Người ký D → Hoàn tất.

Các ví dụ chỉ minh họa phương án nghiệp vụ, chưa phải chính sách đã được phê duyệt.

#### Nội dung còn Pending

- Trường hợp được phép ký song song.
- Cách xác định lượt bắt buộc.
- Điều kiện mở nhóm ký tiếp theo.
- Xử lý khi một người trong nhóm từ chối.
- Quyền thay đổi tuyến ký sau khi phát hành.

Trạng thái: Pending G0.

### 6.4. Thời hạn ký và lời mời – SIG-G0-DEC-04

#### Căn cứ

- SRC-01, SIG-MF-01, SIG-MF-02 và SIG-MF-05.
- SIG-RQ-CORE-01 và SIG-RQ-CORE-02.

#### Vấn đề cần xác nhận

Cần phân biệt:

- Thời hạn của hồ sơ ký.
- Thời hạn của từng lời mời hoặc token.
- Thời hạn thực hiện của từng lượt ký nếu được áp dụng.

Token hết hạn không được tiếp tục sử dụng để ký.

#### Phương án đề xuất

Quản lý thời hạn dưới dạng chính sách có thể cấu hình và kiểm tra tại máy chủ.

Không mặc định một số ngày cố định khi chưa có căn cứ nghiệp vụ.

#### Nội dung còn Pending

- Thời hạn mặc định.
- Thời hạn tối đa.
- Điều kiện gia hạn.
- Quyền thay đổi thời hạn.
- Quan hệ giữa hết hạn lời mời và hết hạn hồ sơ.
- Chính sách thông báo trước khi hết hạn.

Trạng thái: Pending G0.

### 6.5. Phát hành lại lời mời và hồ sơ – SIG-G0-DEC-05

#### Căn cứ

- SRC-01, mục 5, SIG-MF-02 và SIG-MF-05.
- SIG-RQ-CORE-01 và SIG-RQ-CORE-02.

#### Vấn đề cần xác nhận

Cần phân biệt ba tình huống:

1. Gửi lại lời mời cho cùng hồ sơ và người ký.
2. Cấp lại quyền truy cập hoặc token khi lời mời hết hạn.
3. Phát hành hồ sơ mới khi nội dung tài liệu thay đổi.

Không được áp dụng quyết định ký của phiên bản cũ sang phiên bản mới.

#### Phương án đề xuất

Khi chỉ cần cấp lại lời mời, giữ liên kết với hồ sơ và người ký hiện tại, không tạo người ký trùng.

Khi tài liệu thay đổi, tạo hồ sơ hoặc phiên bản mới theo quy trình được xác nhận.

Đề xuất vô hiệu hóa token cũ khi phát hành token thay thế, đồng thời giữ lịch sử phát hành để truy vết.

#### Nội dung còn Pending

- Người có quyền cấp lại.
- Điều kiện cấp lại lời mời.
- Số lần cấp lại được phép.
- Quy trình vô hiệu hóa token cũ.
- Điều kiện tạo hồ sơ thay thế.
- Cách xử lý các lượt đã ký của hồ sơ gốc.

Trạng thái: Pending G0.

### 6.6. Thu hồi hồ sơ – SIG-G0-DEC-06

#### Căn cứ

- SRC-01, mục 4, SIG-MF-05.
- SIG-AC-05.
- SIG-RQ-CORE-05.

#### Vấn đề cần xác nhận

Hệ thống cần xác định người có quyền yêu cầu thu hồi, điều kiện thu hồi và trường hợp phải được phê duyệt.

Thu hồi không được xóa lịch sử hoặc làm mất các quyết định đã xảy ra.

#### Phương án đề xuất

Mọi yêu cầu thu hồi phải ghi nhận tác nhân, thời điểm và lý do.

Sau khi thu hồi có hiệu lực, các lượt chưa hoàn thành bị chặn.

Đối với hồ sơ đã hoàn tất, không chỉnh sửa hoặc xóa lịch sử ký. Nếu có yêu cầu xử lý tiếp theo, cần sử dụng quy trình nghiệp vụ được xác nhận riêng.

#### Nội dung còn Pending

- Người có quyền yêu cầu thu hồi.
- Người có quyền phê duyệt.
- Trường hợp cần phê duyệt bổ sung.
- Điều kiện thu hồi khi đã có một số lượt ký.
- Quy trình xử lý hồ sơ đã hoàn tất.
- Điều kiện tạo hồ sơ thay thế.

Trạng thái: Pending G0.

### 6.7. Lưu trữ bộ chứng cứ – SIG-G0-DEC-07

#### Căn cứ

- SRC-01, mục 4, mục 8, mục 9.
- SIG-MF-04.
- SIG-RQ-CORE-04.

#### Vấn đề cần xác nhận

Bộ chứng cứ phải hỗ trợ truy vết quyết định ký và kiểm tra tính toàn vẹn của hồ sơ.

Thông tin tối thiểu theo đặc tả bao gồm:

- Phiên bản tài liệu.
- Checksum tài liệu gốc.
- Người ký và quyết định ký.
- Thời điểm thực hiện.
- Kết quả xác minh.
- File kết quả và hash tương ứng.
- Thông tin truy vết các hành động nhạy cảm.

#### Phương án đề xuất

Quản lý bộ chứng cứ theo từng hồ sơ và phiên bản.

Lưu các sự kiện theo cơ chế ghi nối tiếp, hạn chế sửa trực tiếp lịch sử đã xác nhận.

Quyền tải hoặc xuất chứng cứ phải được kiểm tra tại máy chủ.

#### Nội dung còn Pending

- Thời gian lưu trữ.
- Định dạng bộ chứng cứ.
- Chính sách lưu trữ dài hạn.
- Chính sách xóa hoặc ẩn dữ liệu.
- Quyền tải và xuất chứng cứ.
- Yêu cầu chứng cứ bổ sung từ nhà cung cấp.

Trạng thái: Pending G0.

### 6.8. Phân quyền và truy cập – SIG-G0-DEC-08

#### Căn cứ

- SRC-01, mục 3, mục 8.
- SIG-MF-01 đến SIG-MF-07.

#### Các tác nhân theo tài liệu nguồn

| Tác nhân | Trách nhiệm |
|---|---|
| Người khởi tạo | Chuẩn bị hồ sơ và mời người ký theo quyền |
| Người ký/Người duyệt | Kiểm tra và quyết định trên đúng phiên bản |
| Quản lý hồ sơ | Theo dõi, thu hồi và lưu chứng cứ theo chính sách |

#### Ma trận phân quyền đề xuất

| Thao tác | Người khởi tạo | Người ký/Người duyệt | Quản lý hồ sơ |
|---|---|---|---|
| Tạo hồ sơ nháp | Theo quyền | Không mặc định | Theo quyền được cấp |
| Chỉnh sửa hồ sơ nháp | Theo phạm vi | Không mặc định | Theo quyền được cấp |
| Phát hành lời mời | Theo quyền | Không mặc định | Cần xác nhận |
| Xem tài liệu | Theo phạm vi | Hồ sơ được cấp quyền | Theo phạm vi quản lý |
| Thực hiện quyết định ký | Chỉ khi có lượt ký hợp lệ | Đúng lượt và đủ xác minh | Chỉ khi có lượt ký hợp lệ |
| Yêu cầu thu hồi | Cần xác nhận | Cần xác nhận | Theo chính sách |
| Phê duyệt thu hồi | Không mặc định | Không mặc định | Cần xác nhận |
| Tải bộ chứng cứ | Cần xác nhận | Cần xác nhận | Theo chính sách |
| Yêu cầu AI hỗ trợ | Theo quyền | Theo quyền | Theo quyền được cấp |

Ma trận trên là phương án phân tích ban đầu, chưa phải ma trận ACL được phê duyệt.

#### Nguyên tắc bắt buộc

- Kiểm tra quyền tại máy chủ.
- Không chỉ ẩn nút trên giao diện.
- Kiểm tra quyền khi truy cập URL trực tiếp.
- Kiểm tra quyền khi tải file và export.
- Kiểm tra lại quyền khi tác vụ nền thực hiện.
- Không cấp quyền ký chỉ vì người dùng có vai trò quản lý.
- Không áp dụng kết quả AI khi người dùng không còn quyền.

#### Nội dung còn Pending

- Danh sách nhóm quyền chính thức.
- Phạm vi truy cập theo hồ sơ và công ty.
- Quyền người dùng bên ngoài.
- Quyền tải và xuất chứng cứ.
- Quyền yêu cầu và phê duyệt thu hồi.
- Quyền yêu cầu, xem và chấp nhận kết quả AI.

Trạng thái: Pending G0.

### 6.9. Xung đột ký và thu hồi – SIG-G0-DEC-09

#### Căn cứ

- SRC-01, mục 4, mục 8.
- SIG-RQ-CORE-03 và SIG-RQ-CORE-05.

#### Vấn đề cần xác nhận

Có thể xảy ra tình huống người ký gửi quyết định trong khi người quản lý thực hiện thu hồi hồ sơ.

Nếu hai thao tác được xử lý độc lập mà không kiểm tra trạng thái, hệ thống có thể phát sinh dữ liệu mâu thuẫn.

#### Phương án đề xuất

Sử dụng nguyên tắc xử lý giao dịch nhất quán:

- Kiểm tra quyền, trạng thái và phiên bản tại thời điểm thực hiện.
- Chỉ ghi nhận quyết định hợp lệ.
- Kiểm tra lại trạng thái khi phát sinh thao tác đồng thời.
- Không cho phép tạo hai hiệu ứng nghiệp vụ từ cùng một yêu cầu.
- Lưu lịch sử xử lý để giải thích kết quả cuối cùng.

#### Các tình huống cần kiểm chứng

| Tình huống | Kết quả mong đợi theo nguyên tắc |
|---|---|
| Thu hồi đã có hiệu lực trước khi xử lý ký | Không cho ký thêm |
| Ký hợp lệ được ghi nhận trước yêu cầu thu hồi | Giữ quyết định đã xảy ra; xử lý thu hồi theo chính sách |
| Hai thao tác xảy ra đồng thời | Kết quả cuối cùng nhất quán và có thể giải thích |
| Gửi lại cùng yêu cầu ký | Không tạo quyết định trùng |
| Callback đến sau khi hồ sơ bị thu hồi | Không áp dụng vào hồ sơ thay thế; xử lý đối soát theo chính sách |

#### Nội dung còn Pending

- Quy tắc xác định thứ tự hiệu lực.
- Điều kiện thu hồi sau khi đã ghi nhận một lượt ký.
- Cách xử lý callback từ nhà cung cấp đến muộn.
- Quy trình đối soát giao dịch chưa xác nhận.

Cơ chế transaction, khóa dữ liệu và kiểm tra phiên bản cụ thể được xác định trong giai đoạn thiết kế và lập trình.

Trạng thái: Pending G0.

### 6.10. Giới hạn pháp lý và nhà cung cấp – SIG-G0-DEC-10

#### Căn cứ

- SRC-01, mục 1, mục 5, mục 9 và mục 11.

#### Phân biệt phạm vi

| Khái niệm | Phạm vi |
|---|---|
| Quy trình review/tuyến ký | Điều phối người tham gia, xác nhận, trạng thái và lịch sử xử lý |
| Ký điện tử | Phương thức điện tử thể hiện quyết định ký theo cơ chế và điều kiện áp dụng |
| Chữ ký số | Cơ chế chữ ký dựa trên kỹ thuật mật mã và các điều kiện chứng thực tương ứng |
| Chứng cứ nghiệp vụ | Dữ liệu hỗ trợ truy vết người thao tác, tài liệu và quyết định |

Việc có checksum, audit trail hoặc ảnh chữ ký không tự chứng minh rằng hệ thống đáp ứng đầy đủ điều kiện pháp lý của chữ ký số.

#### Phương án đề xuất

Trong phạm vi đồ án, ưu tiên kiểm chứng quy trình review/tuyến ký nội bộ.

Không tuyên bố hệ thống đã được chứng nhận pháp lý.

Chỉ tích hợp nhà cung cấp chữ ký số khi phạm vi, điều kiện sử dụng, khả năng kỹ thuật và trách nhiệm được xác nhận.

#### Nội dung còn Pending

- Phạm vi pháp lý áp dụng.
- Loại hồ sơ được phép sử dụng.
- Yêu cầu chứng thư và xác minh.
- Nhà cung cấp được lựa chọn.
- Điều kiện và quyền sử dụng API.
- Chi phí tích hợp.
- Chính sách xử lý dữ liệu gửi đến nhà cung cấp.
- Quy trình đối soát và xử lý lỗi.

Trạng thái: Pending G0.

### 6.11. Giới hạn Odoo Community – SIG-G0-DEC-11

#### Căn cứ

- SRC-01, phần mở đầu, mục 11 và mục 14.
- Kết quả khảo sát PMP-29 và PMP-40 cần được bổ sung.

Theo REQUIREMENTS.md, module sign không có trong kho Community public đã được kiểm tra tại thời điểm lập đặc tả.

Add-on custom được đề xuất là erp_sign_student, với dependencies public đã được xác minh trong tài liệu nguồn là base và mail.

Thông tin trên là kết quả được ghi nhận trong tài liệu nguồn, chưa phải kết quả kiểm chứng runtime của nhóm tại PMP-56.

#### Phân loại phạm vi sơ bộ

| Thành phần | Phân loại dự kiến | Trạng thái |
|---|---|---|
| Odoo ORM | Native framework | Cần đối chiếu Fit-Gap |
| User, group, ACL, record rule | Native framework | Cần đối chiếu Fit-Gap |
| Attachment và mail framework | Native framework | Cần đối chiếu Fit-Gap |
| Hồ sơ review/tuyến ký | Custom dự kiến | Pending |
| Lượt ký và thứ tự ký | Custom dự kiến | Pending |
| Xác minh và quản lý lời mời | Custom hoặc tích hợp | Pending |
| Workflow ký và thu hồi | Custom dự kiến | Pending |
| Bộ chứng cứ nghiệp vụ | Custom dự kiến | Pending |
| Tích hợp Documents | Phụ thuộc khả năng module và hợp đồng tích hợp | Pending |
| Tích hợp Employees/Sales/Purchase | Native kết hợp Custom tùy kết quả Fit-Gap | Pending |
| Tích hợp nhà cung cấp ký | External integration nếu được duyệt | Pending |
| SIG-AI-01 | AI tự huấn luyện và tích hợp Custom | Pending G0 |
| SIG-AI-02 | AI tự huấn luyện và tích hợp Custom | Pending G0 |

#### Phương án đề xuất

Sử dụng Odoo Community làm nền tảng triển khai.

Tận dụng các thành phần framework có sẵn và phát triển add-on custom cho nghiệp vụ chưa được đáp ứng.

Không tuyên bố module Sign hoặc Documents đã cài đặt và hoạt động nếu chưa có bằng chứng kiểm chứng.

Không sử dụng việc cài app AI thương mại để thay thế yêu cầu tự huấn luyện model.

#### Nội dung còn Pending

- Danh sách tính năng Native được xác minh.
- Danh sách chức năng cần Custom.
- Dependencies thực tế.
- Khả năng tích hợp Documents.
- Giới hạn edition và license.
- Phạm vi PoC có thể kiểm chứng.

Trạng thái: Pending G0.

### 6.12. Chính sách AI-01 – SIG-G0-DEC-12

#### Tên chức năng

SIG-AI-01 – Trích điều khoản và thông tin quan trọng trước ký.

#### Căn cứ

- SRC-01, mục 13.1.
- SIG-FR-06, SIG-MF-06, SIG-AC-06.
- SIG-AI-01-RQ-01 đến SIG-AI-01-RQ-10.

#### Phạm vi nghiệp vụ

AI-01 hỗ trợ người dùng trích xuất và kiểm tra thông tin quan trọng của hợp đồng trước khi gửi hoặc thực hiện quyết định ký.

Thông tin có thể bao gồm:

- Các bên tham gia.
- Vai trò của các bên.
- Ngày và thời hạn.
- Giá trị hợp đồng.
- Nghĩa vụ và điều khoản quan trọng.
- Thông tin thiếu hoặc mâu thuẫn.

Schema cụ thể phải được xác nhận trước khi xây dựng dữ liệu và huấn luyện model.

#### Yêu cầu dữ liệu theo đặc tả

| Nội dung | Yêu cầu |
|---|---|
| Đầu vào | Hợp đồng PDF/DOCX đúng phiên bản |
| Quy mô dữ liệu | Tối thiểu 500 tài liệu/record |
| Biến thể | Tối thiểu 20 biến thể |
| Test độc lập | Tối thiểu 100 đối tượng |
| Biến thể chưa thấy trong test | Tối thiểu 5 biến thể |
| Ground truth | Span/field do người đọc hợp đồng gán |
| Trường không tồn tại | Có nhãn absent |
| Chia dữ liệu | Theo tài liệu gốc/hồ sơ, trước augment |
| Đầu ra | Field/clause, page/span, confidence |
| Model | Do nhóm tự huấn luyện hoặc fine-tune |
| Đánh giá | Hai baseline, hai ablation và metric theo chuẩn AI |
| Kiểm thử tích hợp | Tối thiểu 30 ca |

Các số liệu trên là yêu cầu đầu vào và nghiệm thu, không phải số lượng dữ liệu nhóm đã thu thập hoặc kết quả thực nghiệm.

#### Ranh giới nghiệp vụ

- Không tự thêm người ký.
- Không tự thực hiện quyết định ký.
- Không kết luận chữ ký thật.
- Không kết luận hợp đồng có hiệu lực.
- Không tự thay đổi chứng từ gốc.
- Phải có khả năng abstain khi không đủ căn cứ.
- Kết quả chỉ được áp dụng sau khi người có quyền xác nhận.

#### Nội dung còn Pending

- Loại hợp đồng được hỗ trợ.
- Schema trích xuất chính thức.
- Nguồn dữ liệu và quyền sử dụng.
- Khả năng đáp ứng quy mô dữ liệu.
- Người có trách nhiệm gán nhãn và kiểm tra nhãn.
- Ngưỡng chất lượng được khóa tại G0.
- Tài nguyên phần cứng.
- Phương án model và đánh giá thực nghiệm.

Kết quả đánh giá khả thi được bổ sung từ PMP-47 và PMP-49.

Trạng thái: Pending G0.

### 6.13. Chính sách AI-02 và playbook – SIG-G0-DEC-13

#### Tên chức năng

SIG-AI-02 – Đánh dấu sai khác điều khoản so với playbook đã duyệt.

#### Căn cứ

- SRC-01, mục 13.2.
- SIG-FR-07, SIG-MF-07, SIG-AC-07.
- SIG-AI-02-RQ-01 đến SIG-AI-02-RQ-10.

#### Phạm vi nghiệp vụ

AI-02 hỗ trợ đối chiếu điều khoản hợp đồng với các điều kiện trong playbook được phê duyệt.

Playbook là tập hợp các chính sách hoặc tiêu chí nghiệp vụ được sử dụng làm căn cứ đánh giá điều khoản.

Playbook phải có phiên bản và được người có thẩm quyền xác nhận.

#### Các nhãn nghiệp vụ

| Nhãn | Ý nghĩa |
|---|---|
| Compliant | Điều khoản đáp ứng điều kiện kiểm tra |
| Deviation | Điều khoản có sai khác so với điều kiện |
| Missing | Thiếu nội dung cần có |
| Insufficient-context | Không đủ ngữ cảnh để đưa ra kết luận |

#### Yêu cầu dữ liệu theo đặc tả

| Nội dung | Yêu cầu |
|---|---|
| Đầu vào | Clause và playbook có phiên bản |
| Quy mô dữ liệu | Tối thiểu 2.000 đối tượng độc lập |
| Phân bố lớp | Theo DATA-04 của chuẩn AI |
| Ground truth | Nhãn trên từng điều kiện, có rationale/source |
| Chia dữ liệu | Theo đối tượng nguồn, chống leakage |
| Đầu ra | Điều kiện, nhãn, source clause, playbook span và confidence |
| Model | Clause–policy pair classifier/NLI tự fine-tune |
| Đánh giá | Hai baseline, hai ablation và metric Classification |
| Kiểm thử tích hợp | Tối thiểu 30 ca |

#### Ranh giới nghiệp vụ

- Không tự tạo chính sách doanh nghiệp rồi coi là playbook đã duyệt.
- Không tự từ chối hợp đồng.
- Không tự đưa tư vấn pháp lý.
- Không áp dụng playbook hết hiệu lực.
- Không áp dụng kết quả trên phiên bản tài liệu khác.
- Phải trả trạng thái abstained khi không đủ căn cứ.
- Kết quả phải được người có quyền xem xét.

#### Nội dung còn Pending

- Nguồn playbook.
- Người có thẩm quyền phê duyệt playbook.
- Loại hợp đồng áp dụng.
- Danh sách điều kiện kiểm tra.
- Quy trình quản lý phiên bản playbook.
- Nguồn dữ liệu và quyền sử dụng.
- Khả năng đáp ứng quy mô dữ liệu.
- Ngưỡng chất lượng tại G0.
- Tài nguyên phần cứng và phương án model.

Kết quả đánh giá khả thi được bổ sung từ PMP-48 và PMP-49.

Trạng thái: Pending G0.

## 7. Decision Log

### 7.1. Nguyên tắc quản lý

Mỗi quyết định cần ghi nhận:

- Mã quyết định.
- Vấn đề cần xác nhận.
- Phương án đề xuất.
- Căn cứ và nhiệm vụ liên quan.
- Vai trò có thẩm quyền xác nhận.
- Trạng thái.
- Ngày xác nhận.
- Minh chứng xác nhận.
- Ảnh hưởng đến các yêu cầu liên quan.

Reviewer của PMP-56 có trách nhiệm kiểm tra chất lượng tài liệu, tính đầy đủ và khả năng truy vết.

Việc reviewer chấp thuận Pull Request không mặc nhiên đồng nghĩa chủ nghiệp vụ đã phê duyệt toàn bộ chính sách G0.

### 7.2. Danh sách quyết định

| Mã quyết định | Vấn đề | Phương án đề xuất | Vai trò cần xác nhận | Căn cứ | Trạng thái |
|---|---|---|---|---|---|
| SIG-G0-DEC-01 | Phương thức ký | Ưu tiên ký ảnh có xác thực OTP SMS/Email cho PoC; phân biệt với chữ ký số và chỉ mở rộng khi đủ căn cứ | Chủ nghiệp vụ; người phụ trách phạm vi đồ án | SRC-01, SRC-11, SRC-12, SRC-13; SIG-FR-03 | Pending |
| SIG-G0-DEC-02 | Mức xác minh | Xác thực tài khoản và kiểm tra quyền theo hồ sơ cho PoC nội bộ | Chủ nghiệp vụ; người phụ trách bảo mật | SRC-01, MF-02, CORE-02 | Pending |
| SIG-G0-DEC-03 | Thứ tự ký | Xem xét tuần tự, song song và kết hợp | Chủ nghiệp vụ | SRC-01, MF-01, MF-04 | Pending |
| SIG-G0-DEC-04 | Thời hạn | Quản lý theo chính sách cấu hình, không tự đặt số ngày | Chủ nghiệp vụ | SRC-01, MF-01, MF-02 | Pending |
| SIG-G0-DEC-05 | Phát hành lại | Phân biệt cấp lại lời mời và tạo phiên bản/hồ sơ mới | Chủ nghiệp vụ; người phụ trách kỹ thuật | SRC-01, CORE-01, CORE-02 | Pending |
| SIG-G0-DEC-06 | Thu hồi | Ghi lý do, kiểm tra quyền, giữ lịch sử và chặn lượt chưa hoàn thành | Chủ nghiệp vụ | SRC-01, MF-05, CORE-05 | Pending |
| SIG-G0-DEC-07 | Lưu chứng cứ | Ghi nối tiếp, bảo toàn chứng cứ, xác định thời gian lưu theo chính sách | Chủ nghiệp vụ; người phụ trách dữ liệu | SRC-01, mục 4, CORE-04 | Pending |
| SIG-G0-DEC-08 | Phân quyền | Kiểm tra quyền server-side và phạm vi từng hồ sơ | Chủ nghiệp vụ; người phụ trách bảo mật | SRC-01, mục 3, 8 | Pending |
| SIG-G0-DEC-09 | Xung đột ký–thu hồi | Xử lý nguyên tử, kiểm tra trạng thái và phiên bản | Chủ nghiệp vụ; người phụ trách kỹ thuật | SRC-01, CORE-05 | Pending |
| SIG-G0-DEC-10 | Pháp lý và nhà cung cấp | Không tuyên bố chứng nhận; chỉ tích hợp khi đủ căn cứ | Đơn vị có trách nhiệm; nhà cung cấp nếu áp dụng | SRC-01, mục 9, 11 | Pending |
| SIG-G0-DEC-11 | Native/Custom Odoo | Odoo Community kết hợp add-on custom theo Fit-Gap | Trưởng nhóm về kỹ thuật; người có thẩm quyền xác nhận phạm vi | SRC-01, mục 14; PMP-29, PMP-40 | Pending |
| SIG-G0-DEC-12 | Chính sách AI-01 | Trích xuất có nguồn, schema được duyệt, model nội bộ | Chủ nghiệp vụ; người phụ trách dữ liệu và AI | SRC-01, mục 13.1; PMP-47, PMP-49 | Pending |
| SIG-G0-DEC-13 | Chính sách AI-02 | Đối chiếu playbook được duyệt, model nội bộ | Chủ nghiệp vụ; người phê duyệt playbook; người phụ trách AI | SRC-01, mục 13.2; PMP-48, PMP-49 | Pending |

Các vai trò xác nhận trong bảng là đề xuất phân công thẩm quyền, chưa phải danh sách cá nhân đã được chỉ định chính thức.

Đối với phạm vi học phần, cần xác định giảng viên hoặc người được giao vai trò chủ nghiệp vụ có thẩm quyền xác nhận những nội dung nào.

Trưởng nhóm không tự phê duyệt các vấn đề pháp lý hoặc chính sách doanh nghiệp nằm ngoài thẩm quyền.


#### 7.2.1. Phân định thẩm quyền xác nhận chính sách

Bảng dưới đây xác định vai trò dự kiến tham gia phân tích, đề xuất và xác nhận từng nhóm chính sách tại G0.

| Mã quyết định | Nhóm chính sách | Người phụ trách đề xuất dự kiến | Vai trò có thẩm quyền xác nhận dự kiến | Trạng thái |
| --- | --- | --- | --- | --- |
| SIG-G0-DEC-01 | Phương thức ký (ký ảnh OTP SMS/Email cho PoC) | Trần Đình Thành | Chủ nghiệp vụ hoặc người được ủy quyền | Pending |
| SIG-G0-DEC-02 | Mức xác minh người ký | Trần Đình Thành | Chủ nghiệp vụ và người phụ trách an toàn thông tin | Pending |
| SIG-G0-DEC-03 | Thứ tự ký và ký song song | Trần Đình Thành | Chủ nghiệp vụ | Pending |
| SIG-G0-DEC-04 | Thời hạn ký và lời mời | Trần Đình Thành | Chủ nghiệp vụ | Pending |
| SIG-G0-DEC-05 | Phát hành lại lời mời và hồ sơ | Trần Đình Thành | Chủ nghiệp vụ | Pending |
| SIG-G0-DEC-06 | Thu hồi hồ sơ | Trần Đình Thành | Chủ nghiệp vụ | Pending |
| SIG-G0-DEC-07 | Lưu trữ bộ chứng cứ | Trần Đình Thành | Chủ nghiệp vụ và người phụ trách quản trị dữ liệu | Pending |
| SIG-G0-DEC-08 | Phân quyền và truy cập | Trần Đình Thành, Nguyễn Quốc Tuấn | Chủ nghiệp vụ và người phụ trách an toàn thông tin | Pending |
| SIG-G0-DEC-09 | Xung đột ký và thu hồi | Trần Đình Thành, Nguyễn Quốc Tuấn | Chủ nghiệp vụ xác nhận quy tắc; nhóm kỹ thuật đánh giá giải pháp | Pending |
| SIG-G0-DEC-10 | Giới hạn pháp lý và nhà cung cấp | Trần Đình Thành | Người có thẩm quyền về pháp lý và chủ nghiệp vụ | Pending |
| SIG-G0-DEC-11 | Phạm vi Native/Custom Odoo | Nguyễn Quốc Tuấn, Trần Đình Thành | Trưởng nhóm về kỹ thuật; người có thẩm quyền xác nhận phạm vi | Pending |
| SIG-G0-DEC-12 | Chính sách AI-01 | Nguyễn Huỳnh Thiên Phúc | Chủ nghiệp vụ xác nhận schema; nhóm kỹ thuật đánh giá tính khả thi AI | Pending |
| SIG-G0-DEC-13 | Chính sách AI-02 và playbook | Nguyễn Huỳnh Thiên Phúc | Chủ nghiệp vụ hoặc người được giao phê duyệt playbook; nhóm kỹ thuật đánh giá tính khả thi AI | Pending |

**Nguyên tắc phân định thẩm quyền:**

- Phân công thành viên trong bảng là phương án đề xuất dựa trên phạm vi nhiệm vụ hiện tại và cần được nhóm thống nhất.
- Người phụ trách phân tích và đề xuất không mặc nhiên có quyền phê duyệt chính sách nghiệp vụ.
- Các vai trò chủ nghiệp vụ, an toàn thông tin, quản trị dữ liệu và pháp lý chưa được chỉ định chính thức trong phạm vi dự án.
- Giảng viên chỉ xác nhận những nội dung thuộc thẩm quyền và phạm vi học phần.
- Trưởng nhóm chịu trách nhiệm điều phối, tổng hợp quyết định và quản lý phạm vi kỹ thuật.
- Reviewer chịu trách nhiệm kiểm tra chất lượng tài liệu, không thay thế người có thẩm quyền phê duyệt chính sách.
- Các quyết định chưa có căn cứ xác nhận chính thức tiếp tục giữ trạng thái Pending.
- Chỉ chuyển quyết định sang Confirmed khi đã xác định được người có thẩm quyền và có minh chứng xác nhận thực tế.




### 7.3. Hồ sơ xác nhận và ảnh hưởng

| Mã quyết định | Ảnh hưởng đến yêu cầu | Người xác nhận | Ngày xác nhận | Minh chứng |
|---|---|---|---|---|
| SIG-G0-DEC-01 | SIG-FR-01..05; SIG-MF-01..05 | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-02 | SIG-FR-02; SIG-MF-02; SIG-AC-02; SIG-RQ-CORE-02 | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-03 | SIG-FR-01, SIG-FR-04; SIG-MF-01, SIG-MF-04 | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-04 | SIG-FR-01, SIG-FR-02; SIG-MF-01, SIG-MF-02, SIG-MF-05 | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-05 | SIG-FR-01, SIG-FR-02; SIG-RQ-CORE-01, SIG-RQ-CORE-02 | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-06 | SIG-FR-05; SIG-MF-05; SIG-AC-05; SIG-RQ-CORE-05 | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-07 | SIG-FR-04; SIG-MF-04; SIG-AC-04; SIG-RQ-CORE-04 | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-08 | SIG-FR-01..07 (kiểm tra quyền server-side) | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-09 | SIG-FR-03, SIG-FR-05; SIG-MF-03, SIG-MF-05; SIG-RQ-CORE-05 | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-10 | SIG-FR-04; REQUIREMENTS.md mục 9 và 11 | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-11 | SIG-FR-01..07; SIG-MF-01..07; SIG-RQ-CORE-01..05 | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-12 | SIG-FR-01, 03, 06; SIG-MF-01, 03, 06; SIG-AI-01-RQ-01..10; SIG-AC-01, 03, 06 | Chưa xác định | — | Chưa có |
| SIG-G0-DEC-13 | SIG-FR-01, 03, 07; SIG-MF-01, 03, 07; SIG-AI-02-RQ-01..10; SIG-AC-01, 03, 07 | Chưa xác định | — | Chưa có |



## 8. Requirements Traceability Matrix

### 8.1. Truy vết chính sách đến yêu cầu

#### Quy ước truy vết yêu cầu

Ma trận sử dụng các mã viết tắt để bảo đảm khả năng đọc và quản lý tài liệu. Các mã đầy đủ được xác định như sau:

| Mã viết tắt | Mã định danh đầy đủ | Nguồn quản lý |
| --- | --- | --- |
| DEC-xx | SIG-G0-DEC-xx | Decision Log tại Mục 7 |
| BRR-xx | SIG-G0-BRR-xx | Business Rules Register tại Mục 5 |
| UR-xx | SIG-UR-xx | User Requirements và các nhiệm vụ phân tích trên Jira |
| FR-xx | SIG-FR-xx | REQUIREMENTS.md của phân hệ Sign |
| MF-xx | SIG-MF-xx | REQUIREMENTS.md của phân hệ Sign |
| CORE-xx | SIG-RQ-CORE-xx | REQUIREMENTS.md, nhóm yêu cầu nghiệp vụ cốt lõi |
| AI-01-RQ-xx | SIG-AI-01-RQ-xx | REQUIREMENTS.md, mục 13.1 |
| AI-02-RQ-xx | SIG-AI-02-RQ-xx | REQUIREMENTS.md, mục 13.2 |
| AC-xx | SIG-AC-xx | REQUIREMENTS.md, tiêu chí chấp nhận nghiệp vụ |

Các mã DEC và BRR là mã quản lý chi tiết được xây dựng trong phạm vi PMP-56, không phải mã yêu cầu gốc của tài liệu nguồn.

Các mã UR được quản lý thông qua Jira và tài liệu phân tích yêu cầu của nhóm. Các mã FR, MF, RQ và AC phải được đối chiếu với REQUIREMENTS.md của phân hệ Sign.

Ký hiệu 01..05 biểu thị phạm vi từ mã 01 đến mã 05. Ký hiệu AI-01/02 biểu thị cả hai nhóm yêu cầu AI-01 và AI-02.

Ma trận thể hiện phạm vi ảnh hưởng của từng chính sách, không mặc nhiên khẳng định mọi yêu cầu liên quan đã được xác nhận, triển khai hoặc kiểm thử thành công.
---

| Decision | Business Rules | UR | FR | MF | RQ | AC |
| --- | --- | --- | --- | --- | --- | --- |
| DEC-01 | BRR-14, 15, 18, 34 | UR-03, 04 | FR-03, 04 | MF-03, 04 | CORE-03, 04 | AC-03, 04 |
| DEC-02 | BRR-05, 06, 07, 09, 10, 13, 14 | UR-01, 02, 03 | FR-01, 02, 03 | MF-01, 02, 03 | CORE-01, 02, 03 | AC-01, 02, 03 |
| DEC-03 | BRR-04, 13, 19, 20 | UR-01, 03, 04 | FR-01, 03, 04 | MF-01, 03, 04 | CORE-01, 03, 04 | AC-01, 03, 04 |
| DEC-04 | BRR-06, 08, 11 | UR-01, 02, 05 | FR-01, 02, 05 | MF-01, 02, 05 | CORE-01, 02, 05 | AC-01, 02, 05 |
| DEC-05 | BRR-02, 03, 11, 12, 15, 28 | UR-01, 02, 03, 05 | FR-01, 02, 03, 05 | MF-01, 02, 03, 05 | CORE-01, 02, 03, 05 | AC-01, 02, 03, 05 |
| DEC-06 | BRR-20, 25, 26, 27, 28 | UR-04, 05 | FR-04, 05 | MF-04, 05 | CORE-04, 05 | AC-04, 05 |
| DEC-07 | BRR-21, 22, 27, 31 | UR-04, 05 | FR-04, 05 | MF-04, 05 | CORE-04, 05 | AC-04, 05 |
| DEC-08 | BRR-01, 05, 07, 30, 33, 41, 42 | UR-01..07 | FR-01..07 | MF-01..07 | CORE-01..05; AI-01/02-RQ-08, 09 | AC-01..07 |
| DEC-09 | BRR-16, 23, 29 | UR-03, 04, 05 | FR-03, 04, 05 | MF-03, 04, 05 | CORE-03, 04, 05 | AC-03, 04, 05 |
| DEC-10 | BRR-17, 18, 33, 34 | UR-01..05 | FR-01..05 | MF-01..05 | CORE-01..05 | AC-01..05 |
| DEC-11 | BRR-24, 32, 35 | UR-01..07 | FR-01..07 | MF-01..07 | CORE-01..05; AI-01/02-RQ-08, 09 | AC-01..07 |
| DEC-12 | BRR-36, 37, 40..45 | UR-01, 03, 06 | FR-01, 03, 06 | MF-01, 03, 06 | CORE-01, 03; AI-01-RQ-01..10 | AC-01, 03, 06 |
| DEC-13 | BRR-38..45 | UR-01, 03, 07 | FR-01, 03, 07 | MF-01, 03, 07 | CORE-01, 03; AI-02-RQ-01..10 | AC-01, 03, 07 |

#### Căn cứ truy vết và phạm vi ảnh hưởng

- SIG-RQ-CORE-01 đến SIG-RQ-CORE-05 được đối chiếu với REQUIREMENTS.md, mục 12.
- SIG-AI-01-RQ-01 đến SIG-AI-01-RQ-10 được đối chiếu với REQUIREMENTS.md, mục 13.1.
- SIG-AI-02-RQ-01 đến SIG-AI-02-RQ-10 được đối chiếu với REQUIREMENTS.md, mục 13.2.
- DEC-01 và DEC-10 liên quan đến giới hạn pháp lý và yêu cầu không tự tuyên bố giá trị pháp lý của chữ ký theo SIG-RQ-CORE-04.
- DEC-12 liên quan trực tiếp đến SIG-MF-06 và có ảnh hưởng đến SIG-MF-01, SIG-MF-03 theo SIG-AI-01-RQ-08.
- DEC-13 liên quan trực tiếp đến SIG-MF-07 và có ảnh hưởng đến SIG-MF-01, SIG-MF-03 theo SIG-AI-02-RQ-08.
- Các liên kết mở rộng thể hiện phạm vi ảnh hưởng của chính sách, không thay thế ma trận truy vết chi tiết của từng User Requirement.
- Các liên kết UR cần tiếp tục được đồng bộ với tài liệu phân tích PMP-33 đến PMP-39 sau khi các tài liệu tương ứng được nghiệm thu.
- Việc đối chiếu mã yêu cầu không đồng nghĩa các chính sách đã được xác nhận hoặc Gate G0 đã đạt.


Ma trận thể hiện phạm vi ảnh hưởng của từng quyết định đến yêu cầu. Một quyết định có thể ảnh hưởng đến nhiều luồng và tiêu chí chấp nhận.

Việc có liên kết truy vết không đồng nghĩa yêu cầu đã được hiện thực hoặc kiểm thử thành công.

### 8.2. Tiêu chí chấp nhận cần bảo toàn

| Mã AC | Nội dung cần bảo toàn |
|---|---|
| SIG-AC-01 | Tuyến ký luôn gắn với một phiên bản/checksum xác định |
| SIG-AC-02 | Biết URL hồ sơ không đủ để thực hiện ký trái danh tính |
| SIG-AC-03 | Gửi lại cùng quyết định không tạo hai lượt ký cho một người và phiên bản |
| SIG-AC-04 | Chỉ hồ sơ đủ các lượt bắt buộc mới được coi hoàn tất |
| SIG-AC-05 | Liên kết cũ không cho ký thêm sau khi hồ sơ bị thu hồi |
| SIG-AC-06 | AI-01 đáp ứng các RQ, ngưỡng Extraction được khóa tại G0 và yêu cầu nghiệm thu AI |
| SIG-AC-07 | AI-02 đáp ứng các RQ, ngưỡng Classification được khóa tại G0 và yêu cầu nghiệm thu AI |

Các tiêu chí AC-06 và AC-07 được trình bày tóm tắt. Nội dung đầy đủ phải đối chiếu mục 13 của REQUIREMENTS.md và chuẩn AI chung.

## 9. Liên kết Fit-Gap và đánh giá khả thi AI

### 9.1. PMP-29 và PMP-40 – Fit-Gap Odoo Community

PMP-40 đã hoàn thành khảo sát Fit-Gap Odoo 19 Community và được reviewer xác nhận đạt yêu cầu nghiệm thu tài liệu ngày 21/12/2026.

Pull Request #24 đã được Approve và Merge.

Báo cáo PMP-40 phiên bản v0.4 tổng hợp kết quả kiểm chứng E1–E10, bao gồm:

- Xác minh phiên bản Odoo Server 19.0-20261203.
- Kiểm tra trạng thái module Sign native và các module liên quan.
- Khảo sát module OCA sign_oca phiên bản 19.0.1.0.1, license AGPL-3 và dependency portal.
- Kiểm tra ir.attachment và checksum SHA-1.
- Khảo sát mail tracking, ACL và quyền truy cập trong phạm vi thử nghiệm.
- Kiểm tra Scheduled Actions.
- Tạo Sign Request Draft và kiểm tra khả năng duy trì dữ liệu sau khi khởi động lại Docker.
- Thực hiện kiểm tra BEGIN/ROLLBACK trên database thử nghiệm riêng.

Các kết quả có giới hạn cần được giữ nguyên khi sử dụng làm căn cứ. Chưa có kết luận rằng toàn bộ luồng ký, phân quyền hồ sơ, concurrency, idempotency và tích hợp đã được kiểm chứng đầy đủ.

Đối với PMP-29, Nguyễn Quốc Tuấn đã tổng hợp kết quả E1–E10 từ PMP-40, xây dựng báo cáo SIG-POC-01, FR Traceability và Fit-Gap Matrix, đồng thời đối chiếu các quan hệ FR–DEC–PEN–BRR.

Pull Request #33 đã được tạo và nhiệm vụ PMP-29 đang ở trạng thái In Review. Sản phẩm này chưa được reviewer xác nhận nghiệm thu.

Kết quả PMP-40 và PMP-29 cung cấp căn cứ kỹ thuật để rà soát các quyết định SIG-G0-DEC-01, DEC-02, DEC-07, DEC-08, DEC-10 và DEC-11.

Các kết quả khảo sát chỉ phục vụ phân tích khả năng đáp ứng và đề xuất phạm vi kỹ thuật. Không được tự chuyển các quyết định chính sách sang Confirmed khi chưa có người có thẩm quyền xác nhận và minh chứng thực tế.

PMP-29 không thay thế PMP-40 và không đồng nghĩa với việc đã triển khai hoàn chỉnh phân hệ Sign. Phạm vi phát triển add-on thuộc các nhiệm vụ triển khai tương ứng.

### 9.2. PMP-32, PMP-47, PMP-48 và PMP-49 – Đánh giá khả thi AI

Kết quả đánh giá AI cần cung cấp căn cứ về:

- Nguồn dữ liệu và quyền sử dụng.
- Quy mô dữ liệu thực tế.
- Schema và phương pháp gán nhãn.
- Chất lượng dữ liệu.
- Phương án model.
- Tài nguyên phần cứng.
- Phương án huấn luyện và vận hành nội bộ.
- Baseline và ablation.
- Ngưỡng đánh giá.
- Rủi ro và khả năng hoàn thành.

| Nhiệm vụ | Đầu vào cần cung cấp cho G0 |
|---|---|
| PMP-47 | Báo cáo khả thi SIG-AI-01 |
| PMP-48 | Báo cáo khả thi SIG-AI-02 |
| PMP-49 | Tổng hợp kết quả đánh giá khả thi AI |
| PMP-32 | Kết quả quản lý và đánh giá phạm vi AI tại G0 |

Các quyết định chịu ảnh hưởng trực tiếp:

- SIG-G0-DEC-12.
- SIG-G0-DEC-13.

Nếu chưa có dữ liệu hoặc điều kiện đáp ứng chuẩn AI, không được tuyên bố G0 đạt.

Mọi đề xuất điều chỉnh ngưỡng hoặc phạm vi phải được xác nhận theo quy trình của đề bài trước khi huấn luyện.

### 9.3. Trạng thái thực tế của các nhiệm vụ phụ thuộc

Cập nhật ngày 22/12/2026 theo trạng thái nhiệm vụ trên Jira.

| Mã nhiệm vụ | Nội dung | Người phụ trách | Trạng thái Jira | Trạng thái tích hợp vào G0 |
|---|---|---|---|---|
| PMP-29 | Khảo sát khả năng custom Sign trên Odoo 19 Community | Nguyễn Quốc Tuấn | In Review | Đã gửi PR #33, chờ reviewer nghiệm thu |
| PMP-40 | Khảo sát Fit-Gap Odoo 19 Community | Nguyễn Quốc Tuấn | Done | Đã nghiệm thu tài liệu, PR #24 đã merge; kết quả được sử dụng làm căn cứ kỹ thuật |
| PMP-32 | Đánh giá tính khả thi hai chức năng AI | Nguyễn Thiên Phúc | To Do | Pending |
| PMP-47 | Khảo sát nguồn dữ liệu và tính khả thi AI-01 | Nguyễn Thiên Phúc | In Review | Chờ nghiệm thu |
| PMP-48 | Khảo sát nguồn dữ liệu và tính khả thi AI-02 | Nguyễn Thiên Phúc | In Review | Chờ nghiệm thu |
| PMP-49 | Đánh giá tài nguyên, tích hợp AI và kết luận Go/No-Go G0 | Nguyễn Thiên Phúc | In Progress | Đang thực hiện, chưa có kết luận cuối cùng |

Trạng thái Jira phản ánh tiến độ thực hiện nhiệm vụ. Trạng thái tích hợp G0 phản ánh mức độ kết quả đã được kiểm tra và sử dụng làm căn cứ xác nhận chính sách.

PMP-40 đã được nghiệm thu tài liệu và Pull Request #24 đã merge. Các kết quả E1–E10 được sử dụng làm căn cứ kỹ thuật trong phạm vi đã kiểm chứng.

PMP-29 đã hoàn thiện báo cáo tổng hợp và gửi Pull Request #33. Kết quả đang chờ reviewer kiểm tra, chưa được ghi nhận là nghiệm thu cuối cùng.

PMP-47 và PMP-48 đang ở In Review, chưa mặc định là đã nghiệm thu. PMP-49 đang tiếp tục tổng hợp kết quả đánh giá AI. PMP-32 chưa bắt đầu theo trạng thái Jira hiện tại.

Các nhiệm vụ chưa có kết quả nghiệm thu tiếp tục được theo dõi. Những quyết định chưa đủ căn cứ xác nhận vẫn giữ trạng thái Pending.


### 9.4. Kế hoạch tiếp nhận và tích hợp kết quả

| Nguồn kết quả | Nội dung cần tiếp nhận | Quyết định cần rà soát |
| --- | --- | --- |
| PMP-29, PMP-40 | Khả năng đáp ứng nghiệp vụ của Odoo Community, giới hạn edition, phân loại Native/Custom và dependencies | DEC-01, DEC-02, DEC-07, DEC-08, DEC-10, DEC-11 |
| PMP-47 | Nguồn dữ liệu, schema, phương án model và tính khả thi AI-01 | DEC-12 |
| PMP-48 | Nguồn dữ liệu, playbook, phương án model và tính khả thi AI-02 | DEC-13 |
| PMP-32, PMP-49 | Tổng hợp tính khả thi, tài nguyên, phương án tích hợp, rủi ro và đề xuất Go/No-Go | DEC-12, DEC-13 |

Quy trình cập nhật:

1. Tiếp nhận sản phẩm bàn giao từ các nhiệm vụ liên quan.
2. Kiểm tra trạng thái nghiệm thu và minh chứng trên Jira, GitHub.
3. Đối chiếu kết quả thực tế với Business Rules Register và Decision Log.
4. Ghi nhận những nội dung đáp ứng, chưa đáp ứng hoặc cần điều chỉnh.
5. Bổ sung nguồn tham chiếu và liên kết sản phẩm bàn giao vào quyết định tương ứng.
6. Trình người có thẩm quyền xác nhận các chính sách chịu ảnh hưởng.
7. Cập nhật Decision Log, RTM, danh sách Pending G0 và Change Log.

Trần Đình Thành chịu trách nhiệm điều phối và tổng hợp kết quả vào tài liệu PMP-56.

Việc hoàn thành các nhiệm vụ khảo sát không mặc nhiên đồng nghĩa toàn bộ chính sách G0 đã được xác nhận.

Nếu chưa có đủ căn cứ, tiếp tục giữ trạng thái Pending và không tự tuyên bố Gate G0 đạt.

---


## 10. Danh sách nội dung Pending G0

| Mã Pending | Nội dung chưa đủ căn cứ | Điều kiện cần bổ sung | Decision liên quan |
|---|---|---|---|
| SIG-G0-PEN-01 | Phương thức ký chính thức | Xác nhận phạm vi nghiệp vụ | DEC-01 |
| SIG-G0-PEN-02 | Mức xác minh và người ký hợp lệ | Chính sách xác thực được duyệt | DEC-02 |
| SIG-G0-PEN-03 | Quy tắc ký song song | Điều kiện mở lượt và hoàn thành nhóm | DEC-03 |
| SIG-G0-PEN-04 | Thời hạn hồ sơ và lời mời | Chính sách thời hạn, gia hạn | DEC-04 |
| SIG-G0-PEN-05 | Cấp lại lời mời và hồ sơ | Quyền và điều kiện phát hành lại | DEC-05 |
| SIG-G0-PEN-06 | Thu hồi hồ sơ | Thẩm quyền và điều kiện thu hồi | DEC-06 |
| SIG-G0-PEN-07 | Lưu chứng cứ | Thời gian lưu và chính sách bảo toàn | DEC-07 |
| SIG-G0-PEN-08 | Phân quyền chi tiết | Ma trận quyền được xác nhận | DEC-08 |
| SIG-G0-PEN-09 | Xung đột ký–thu hồi | Quy tắc xác định hiệu lực và đối soát | DEC-09 |
| SIG-G0-PEN-10 | Giới hạn pháp lý | Xác nhận từ đơn vị có trách nhiệm | DEC-10 |
| SIG-G0-PEN-11 | Nhà cung cấp ký | Kết quả khảo sát và phạm vi được duyệt | DEC-10 |
| SIG-G0-PEN-12 | Fit-Gap Odoo Community | Kết quả PMP-29 và PMP-40 | DEC-11 |
| SIG-G0-PEN-13 | Dữ liệu và schema AI-01 | Kết quả PMP-47 và xác nhận nghiệp vụ | DEC-12 |
| SIG-G0-PEN-14 | Dữ liệu và playbook AI-02 | Kết quả PMP-48 và playbook được duyệt | DEC-13 |
| SIG-G0-PEN-15 | Ngưỡng, model và tài nguyên AI | Kết quả PMP-49 và xác nhận G0 | DEC-12, DEC-13 |
| SIG-G0-PEN-16 | Thẩm quyền phê duyệt chính sách | Xác định cá nhân hoặc đơn vị chịu trách nhiệm | DEC-01..13 |

Tổng cộng: 16 nội dung Pending được ghi nhận tại phiên bản v0.1 và tiếp tục được duy trì tại phiên bản v0.2 do chưa có đủ căn cứ xác nhận.
### 10.1. Cập nhật trạng thái Pending sau nghiệm thu lần 1

Cập nhật ngày 19/12/2026 theo feedback của reviewer tại PMP-56 và Pull Request #20.

| Nhóm nội dung | Căn cứ còn thiếu | Hướng xử lý | Trạng thái |
| --- | --- | --- | --- |
| Chính sách nghiệp vụ | Xác nhận chính thức của chủ nghiệp vụ hoặc người được ủy quyền | Thảo luận và xác nhận từng quyết định tại Mục 7 | Pending |
| Thẩm quyền xác nhận | Chưa xác định chính thức người có thẩm quyền đối với từng nhóm chính sách | Thống nhất phương án phân công tại Mục 7.2.1 | Pending |
| Giới hạn pháp lý | Chưa có căn cứ xác nhận phạm vi pháp lý và nhà cung cấp chữ ký | Giữ giới hạn trong phạm vi học phần, không tự tuyên bố giá trị pháp lý | Pending |
| Fit-Gap Odoo Community | Chưa có kết quả nghiệm thu PMP-29 và PMP-40 | Tiếp nhận và đối chiếu kết quả theo Mục 9 | Pending |
| Chính sách AI-01 | Chưa có kết quả nghiệm thu PMP-47 và xác nhận schema | Tiếp tục đánh giá dữ liệu và tính khả thi | Pending |
| Chính sách AI-02 | Chưa có kết quả nghiệm thu PMP-48 và xác nhận playbook | Tiếp tục đánh giá dữ liệu và tính khả thi | Pending |
| Tài nguyên và tích hợp AI | Chưa có kết quả tổng hợp PMP-32 và PMP-49 | Đánh giá tài nguyên, phương án tích hợp và đề xuất Go/No-Go | Pending |
| Biên bản xác nhận chính sách | Chưa có biên bản họp xác nhận chính thức | Tổ chức họp và lưu minh chứng sau khi cuộc họp thực tế diễn ra | Pending |

Bảng trên tổng hợp trạng thái của các nhóm nội dung Pending hiện có, không tạo thêm mã Pending mới.

### 10.2. Nguyên tắc đóng nội dung Pending

Một nội dung Pending chỉ được xác nhận hoàn thành khi đáp ứng đầy đủ các điều kiện phù hợp:

- Có kết quả khảo sát hoặc căn cứ nghiệp vụ tương ứng.
- Xác định được người có thẩm quyền xác nhận.
- Có quyết định hoặc minh chứng xác nhận thực tế.
- Cập nhật nguồn tham chiếu và kết quả vào Decision Log.
- Đồng bộ các yêu cầu và tài liệu chịu ảnh hưởng.
- Ghi nhận nội dung thay đổi trong Change Log.

Việc reviewer chấp thuận tài liệu PMP-56 không mặc nhiên làm thay đổi trạng thái của các chính sách Pending.

Tại phiên bản v0.2, giữ nguyên 16 nội dung Pending G0 và 13 quyết định chưa được xác nhận chính thức.

Gate G0 tiếp tục ở trạng thái Pending.

---
## 11. Đánh giá rủi ro

| Mã rủi ro | Nội dung | Ảnh hưởng | Biện pháp đề xuất |
|---|---|---|---|
| G0-RISK-01 | Chưa xác định phương thức ký | Sai phạm vi chức năng | Chốt loại ký trước khi thiết kế chi tiết |
| G0-RISK-02 | Xác minh không phù hợp | Truy cập hoặc ký trái danh tính | Xác nhận authentication policy và kiểm thử phân quyền |
| G0-RISK-03 | Thay đổi tài liệu đang ký | Mất tính toàn vẹn | Quản lý version và checksum |
| G0-RISK-04 | Xử lý đồng thời không nhất quán | Trạng thái ký và thu hồi mâu thuẫn | Thiết kế transaction, version check và kiểm thử race condition |
| G0-RISK-05 | Chứng cứ không đầy đủ | Không truy vết được quyết định | Chốt schema chứng cứ và chính sách lưu |
| G0-RISK-06 | Nhầm tính năng Enterprise với Community | Thiết kế vượt khả năng nền tảng | Đối chiếu Fit-Gap và kiểm chứng runtime |
| G0-RISK-07 | Tuyên bố pháp lý thiếu căn cứ | Sai phạm vi và trách nhiệm | Giới hạn tuyên bố, yêu cầu xác nhận phù hợp |
| G0-RISK-08 | Không đủ dữ liệu AI | Không đáp ứng điều kiện huấn luyện | Khảo sát dữ liệu tại G0, không tạo test giả |
| G0-RISK-09 | Playbook chưa được duyệt | AI đánh giá sai căn cứ | Quản lý phiên bản và thẩm quyền phê duyệt |
| G0-RISK-10 | Kết quả khảo sát đến sau deadline PMP-56 | Chưa thể chốt chính sách | Bàn giao Draft có Pending và cập nhật sau khảo sát |
| G0-RISK-11 | Nhầm review tài liệu với phê duyệt G0 | Đóng Gate khi chưa đủ điều kiện | Tách trạng thái PR, Jira và Gate G0 |

Các rủi ro trên là đánh giá phân tích ban đầu, không phải sự cố đã xảy ra trong hệ thống.

## 12. Quy trình xác nhận và cập nhật G0

### 12.1. Quy trình đề xuất

1. Xác định quy tắc từ tài liệu nguồn.
2. Ghi nhận quy tắc trong Business Rules Register.
3. Xác định chính sách còn thiếu.
4. Tạo quyết định trong Decision Log.
5. Thu thập kết quả khảo sát và căn cứ liên quan.
6. Xác định người có thẩm quyền xác nhận.
7. Trình bày các phương án và ảnh hưởng.
8. Ghi nhận quyết định thực tế.
9. Cập nhật trạng thái và minh chứng.
10. Đồng bộ thay đổi vào các tài liệu yêu cầu liên quan.
11. Review và quản lý phiên bản tài liệu.

### 12.2. Điều kiện chuyển quyết định sang Confirmed

Một quyết định chỉ được chuyển sang Confirmed khi:

- Có nội dung quyết định cụ thể.
- Có căn cứ phù hợp.
- Xác định được người có thẩm quyền.
- Có ngày xác nhận.
- Có minh chứng xác nhận: biên bản tại `docs/meetings/` và liên kết biên bản
  tại Confluence (02. Meeting Minutes).
- Xác định được yêu cầu chịu ảnh hưởng.
- Không mâu thuẫn với các yêu cầu bắt buộc của đề bài.

### 12.3. Quản lý thay đổi sau xác nhận

Khi một chính sách đã xác nhận cần thay đổi:

- Ghi nhận yêu cầu thay đổi.
- Phân tích lý do và ảnh hưởng.
- Đối chiếu các UR, FR, MF, RQ và AC liên quan.
- Yêu cầu xác nhận lại theo thẩm quyền.
- Lưu lịch sử quyết định cũ.
- Cập nhật phiên bản tài liệu.
- Không xóa lịch sử quyết định đã được sử dụng.

### 12.4. Phân biệt trạng thái nghiệm thu

| Đối tượng | Ý nghĩa |
|---|---|
| Pull Request Approved | Reviewer chấp thuận nội dung thay đổi trong PR |
| Pull Request Merged | Tài liệu được tích hợp vào repository chính |
| Jira PMP-56 Done | Nhiệm vụ đáp ứng điều kiện nghiệm thu đã thống nhất |
| Decision Confirmed | Chính sách cụ thể được người có thẩm quyền xác nhận |
| Gate G0 Passed | Các điều kiện bắt buộc của G0 được đáp ứng và xác nhận |

Các trạng thái trên không được sử dụng thay thế cho nhau. Ví dụ, một PR có thể
đã Merged trong khi 13/13 quyết định vẫn Pending và Gate G0 chưa đạt.

Việc hoàn thành bản Draft hoặc merge PR không đủ để tuyên bố Gate G0 đã đạt.

## 13. Tổng hợp trạng thái tại phiên bản v0.4

Hai bộ trạng thái được dùng trong mục này: quy tắc nghiệp vụ (BRR) đi từ
Specified đến Confirmed; quyết định chính sách (DEC) đi từ Pending đến Confirmed.

### 13.1. Business Rules Register

| Trạng thái | Số lượng |
|---|---:|
| Specified | 45 |
| Confirmed | 0 |
| Tổng số quy tắc | 45 |

### 13.2. Decision Log

| Trạng thái | Số lượng |
|---|---:|
| Confirmed | 0 |
| Pending | 13 |
| **Tổng số quyết định** | **13** |

Chưa có quyết định nào được người có thẩm quyền xác nhận. Cả 13 quyết định
(DEC-01 đến DEC-13) ở trạng thái Pending, kèm phương án đề xuất.

### 13.3. Chỉ số xác nhận chính sách

Tỷ lệ xác nhận chính sách được tính theo công thức:

Tỷ lệ xác nhận chính sách = (Số quyết định có trạng thái Confirmed / Tổng số quyết định cần xác nhận) × 100%.

Tại thời điểm cập nhật phiên bản v0.4 ngày 25/12/2026, Decision Log ghi nhận:

| Chỉ số | Giá trị |
|---|---:|
| Tổng số quyết định | 13 |
| Confirmed | 0 |
| Pending | 13 |
| Rejected | 0 |
| Superseded | 0 |
| Tỷ lệ xác nhận chính sách | 0% |

Kết quả tính toán:

(0 / 13) × 100% = 0%.

Như vậy, tỷ lệ xác nhận chính sách hiện tại là 0%, với 13/13 quyết định vẫn ở trạng thái Pending.

Chỉ số này phản ánh trạng thái xác nhận chính sách, không phản ánh tiến độ hoàn thành tài liệu hoặc trạng thái nghiệm thu Pull Request.

Các quyết định chỉ được chuyển sang Confirmed khi có đầy đủ căn cứ, người có thẩm quyền, ngày xác nhận và minh chứng thực tế theo Mục 12.2.

### 13.4. Trạng thái Gate G0

| Điều kiện | Trạng thái |
|---|---|
| Xác định danh sách quy tắc nghiệp vụ | Đã ghi nhận trong Draft |
| Xác định chính sách cần xác nhận | Đã ghi nhận trong Draft |
| Xây dựng Decision Log | Đã ghi nhận trong Draft |
| Truy vết yêu cầu (RTM) | Đã xây dựng bản Draft |
| Đồng bộ mã BRR/DEC với PMP-33, PMP-34, PMP-35 | Chưa hoàn thành |
| Xác nhận chính sách nghiệp vụ | Pending |
| Xác nhận thẩm quyền | Pending |
| Biên bản xác nhận tại `docs/meetings/` | Chưa có |
| Kết quả Fit-Gap (PMP-29, PMP-40) | PMP-40 đã nghiệm thu và tích hợp kết quả E1–E10 trong giới hạn báo cáo; PMP-29 đang In Review, chờ reviewer |
| Kết quả đánh giá khả thi AI (PMP-32, PMP-49) | PMP-47/PMP-48 In Review; PMP-49 In Progress; PMP-32 To Do; chưa có kết luận Go/No-Go được nghiệm thu |
| Minh chứng phê duyệt | Chưa có |
| Gate G0 | Pending |

## 14. Minh chứng và liên kết sản phẩm bàn giao
### 14.1. Thông tin bàn giao

| Nội dung | Liên kết hoặc trạng thái |
|---|---|
| Jira PMP-56 | [PMP-56](https://dinhthanh413.atlassian.net/browse/PMP-56) |
| Repository | [GitHub Repository](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026) |
| Người thực hiện | Trần Đình Thành |
| Reviewer | Nguyễn Quốc Tuấn |
| Branch | `PMP-56-business-policy-g0` |
| Tài liệu kỹ thuật | `docs/SRS/PMP-56-Business-Policy-G0.md` |
| Phiên bản tài liệu | v0.4 - Draft |
| Commit bàn giao lần đầu | `ee24917` |
| Pull Request | [PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20) |
| Trạng thái Pull Request | Open - Chưa merge |
| Bàn giao lần đầu | 18/12/2026 |
| Cập nhật gần nhất | 22/12/2026 |
| Trạng thái nghiệm thu | Chờ reviewer kiểm tra lại |
| Kết quả Fit-Gap (PMP-29, PMP-40) | PMP-40 đã nghiệm thu và được tích hợp làm căn cứ kỹ thuật trong phạm vi E1–E10; PMP-29 đang In Review |
| Kết quả đánh giá khả thi AI (PMP-32, PMP-49) | PMP-47 và PMP-48 In Review; PMP-49 In Progress; PMP-32 To Do |
| Minh chứng xác nhận chính sách | Pending |
| Biên bản họp xác nhận | Pending - Chưa có biên bản xác nhận thực tế |
| 13 quyết định chính sách | Pending |
| Gate G0 | Pending |

Thông tin bàn giao được cập nhật theo trạng thái Jira và GitHub tại ngày 22/12/2026. Các kết quả chưa được nghiệm thu hoặc chưa có minh chứng thực tế tiếp tục được ghi nhận là Pending.

### 14.2. Minh chứng nghiệm thu và phản hồi

- Feedback trên Jira: [PMP-56](https://dinhthanh413.atlassian.net/browse/PMP-56).
- Feedback trên GitHub: [Review PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20#pullrequestreview-6422552184).

Các nội dung chỉnh sửa được tiếp tục cập nhật trên branch và Pull Request hiện tại.

Sau khi hoàn thành chỉnh sửa, người thực hiện gửi lại reviewer để kiểm tra và nghiệm thu.

### 14.3. Biên bản họp xác nhận chính sách

Tại thời điểm cập nhật ngày 19/12/2026, chưa có biên bản họp xác nhận chính thức các chính sách nghiệp vụ G0.

Sau khi cuộc họp thực tế diễn ra, biên bản cần ghi nhận:

- Thời gian và thành viên tham dự.
- Người có thẩm quyền xác nhận.
- Các chính sách được đưa ra thảo luận.
- Phương án được thống nhất.
- Các quyết định đã được xác nhận.
- Các nội dung tiếp tục Pending.
- Người chịu trách nhiệm và thời hạn xử lý.
- Liên kết đến Decision Log và các nhiệm vụ liên quan.

Biên bản được lưu theo quy trình quản lý tài liệu của nhóm. Vị trí lưu cần đáp ứng yêu cầu bàn giao trên Jira hoặc được thống nhất điều chỉnh.

Liên kết biên bản sẽ được bổ sung vào tài liệu PMP-56 và Jira sau khi có minh chứng thực tế.

Không tạo biên bản giả, không ghi nhận quyết định chưa được xác nhận và không sử dụng việc approve Pull Request thay cho xác nhận chính sách nghiệp vụ.

---

## 15. Checklist nghiệm thu tài liệu

### 15.1. Kiểm tra nội dung và chất lượng tài liệu

- [ ] Business Rules Register được đối chiếu đầy đủ với tài liệu nguồn.
- [ ] Các mã quy tắc không trùng hoặc mâu thuẫn với tài liệu liên quan.
- [x] Các chính sách chưa được xác nhận được ghi Pending.
- [x] Phương án đề xuất được phân biệt với quyết định chính thức.
- [x] Có cấu trúc truy vết đến UR, FR, MF, RQ và AC.
- [ ] Hoàn tất kiểm tra tính chính xác của toàn bộ liên kết truy vết.
- [x] Có phân biệt ký nội bộ, ký điện tử và chữ ký số.
- [x] Không tuyên bố giá trị pháp lý thiếu căn cứ.
- [x] Có ghi nhận giới hạn Odoo Community.
- [x] Có ghi nhận điều kiện dữ liệu và playbook của AI.
- [x] Có Business Rules Register, Decision Log và danh sách Pending.
- [x] Có phương án đề xuất phân định thẩm quyền xác nhận.
- [x] Có quy trình cập nhật quyết định sau khảo sát.

### 15.2. Kiểm tra nội dung chỉnh sửa theo feedback

- [x] Bổ sung phương án phân định thẩm quyền xác nhận tại Mục 7.
- [x] Bổ sung quy ước và căn cứ truy vết tại Mục 8.
- [x] Cập nhật trạng thái nhiệm vụ phụ thuộc tại Mục 9.
- [x] Bổ sung kế hoạch tiếp nhận kết quả Fit-Gap và đánh giá khả thi AI.
- [x] Cập nhật nguyên tắc quản lý Pending G0 tại Mục 10.
- [x] Cập nhật thông tin bàn giao và Pull Request tại Mục 14.
- [ ] Reviewer xác nhận nội dung sau chỉnh sửa.

### 15.3. Kiểm tra sản phẩm bàn giao

- [x] Có liên kết Jira PMP-56.
- [x] Có liên kết repository GitHub.
- [x] Có branch và Pull Request chứa mã PMP-56.
- [x] Có liên kết các nhiệm vụ phụ thuộc.
- [x] Hoàn thành commit cập nhật phiên bản v0.3.
- [x] Kiểm tra nội dung phiên bản v0.3 trên branch GitHub.
- [ ] Gửi lại sản phẩm bàn giao sau chỉnh sửa trên Jira.
- [ ] Reviewer xác nhận nội dung tài liệu.

### 15.4. Điều kiện xác nhận chính sách và Gate G0

- [ ] Xác định chính thức người có thẩm quyền xác nhận từng nhóm chính sách.
- [ ] Có biên bản họp xác nhận chính sách thực tế.
- [x] Tích hợp kết quả PMP-40 đã nghiệm thu trong phạm vi E1–E10.
- [ ] Tích hợp kết quả PMP-29 sau khi PR #33 được reviewer nghiệm thu.
- [ ] Tích hợp kết quả PMP-47 và PMP-48 sau khi hoàn tất review nghiệm thu.
- [ ] Tích hợp kết quả PMP-49 sau khi hoàn thành và được kiểm tra; PMP-32 hiện vẫn To Do.
- [ ] Có minh chứng xác nhận cho từng quyết định đủ điều kiện.
- [ ] Cập nhật trạng thái các nội dung Pending theo kết quả thực tế.
- [ ] Có kết luận Gate G0 được xác nhận theo đúng thẩm quyền.

### 15.5. Nguyên tắc đánh giá checklist

Các mục được đánh dấu hoàn thành phản ánh nội dung đã được thể hiện trong tài liệu hoặc đã có căn cứ kiểm tra tương ứng.

Các mục chưa hoàn thành tiếp tục được theo dõi cho đến khi có đủ sản phẩm, minh chứng và xác nhận cần thiết.

Checklist nghiệm thu chất lượng tài liệu được quản lý độc lập với checklist xác nhận chính sách và Gate G0.

Việc hoàn thành chỉnh sửa tài liệu, tạo commit hoặc được reviewer chấp thuận Pull Request không đồng nghĩa các chính sách nghiệp vụ đã được xác nhận hoặc Gate G0 đã đạt.


## 16. Kết luận

Tài liệu PMP-56 phiên bản v0.3 - Draft được cập nhật trên cơ sở phiên bản v0.2 và feedback review tại Jira PMP-56 và GitHub PR #20.

### 16.1. Nội dung được duy trì

Tài liệu tiếp tục duy trì các nội dung:

- 45 quy tắc nghiệp vụ và ràng buộc liên quan.
- 13 quyết định chính sách cần xác nhận.
- 16 nội dung Pending G0.
- 11 rủi ro phân tích ban đầu.
- Ma trận truy vết đến bảy luồng chức năng của phân hệ Sign.
- Các điều kiện phụ thuộc vào Fit-Gap và đánh giá khả thi AI.
- Quy trình xác nhận và quản lý thay đổi chính sách.

### 16.2. Kết quả chỉnh sửa sau feedback

Phiên bản v0.3 tập trung hoàn thiện khả năng quản lý, truy vết và đánh giá trạng thái chính sách:

- Bổ sung phương án phân định thẩm quyền xác nhận từng nhóm chính sách.
- Hoàn thiện quy ước mã định danh và căn cứ truy vết yêu cầu.
Cập nhật trạng thái nhiệm vụ phụ thuộc theo Jira tại ngày 22/12/2026.
- Làm rõ cách tiếp nhận kết quả Fit-Gap và đánh giá khả thi AI.
- Bổ sung công thức và chỉ số xác nhận chính sách tại Mục 13.
- Bổ sung yêu cầu về biên bản họp và minh chứng thực tế tại Mục 12.2 và 14.3. 
- Bổ sung thông tin bàn giao, trạng thái Pull Request và reviewer tại Mục 14.1.
- Rà soát checklist nghiệm thu tài liệu và điều kiện xác nhận Gate G0 tại Mục 15.

Các nội dung trên là kết quả cập nhật tài liệu, không được hiểu là các chính sách đã được phê duyệt.

### 16.3. Nội dung tiếp tục theo dõi

Các nội dung chưa đủ căn cứ xác nhận bao gồm:

- Người có thẩm quyền xác nhận chính thức từng nhóm chính sách.
- Biên bản họp xác nhận chính sách nghiệp vụ tại `docs/meetings/` và Confluence.
- Đồng bộ mã BRR/DEC, nội dung và nguồn tham chiếu với PMP-33, PMP-34 và PMP-35.
- Tiếp tục khai thác kết quả PMP-40 đã nghiệm thu trong phạm vi E1–E10; không suy rộng kết quả kiểm chứng ngoài phạm vi báo cáo.
- Theo dõi nghiệm thu PMP-29 (PR #33), hiện đang In Review.
- Theo dõi PMP-32, hiện ở trạng thái To Do và chưa có kết quả đánh giá khả thi AI để tích hợp.
- Kết quả nghiệm thu PMP-47 và PMP-48.
- Kết quả thực hiện PMP-49.
- Tính nhất quán của toàn bộ liên kết truy vết với các tài liệu phân tích yêu cầu liên quan.
- Minh chứng xác nhận cho từng quyết định chính sách.
- Kết quả nghiệm thu lại tài liệu PMP-56.

Các nội dung này chỉ được cập nhật khi có sản phẩm, dữ liệu và minh chứng thực tế.

### 16.4. Kết luận trạng thái G0

| Nội dung | Trạng thái |
|---|---|
| Phiên bản tài liệu | v0.4 - Draft |
| Phân tích quy tắc nghiệp vụ | Đã đặc tả |
| Phân định thẩm quyền | Proposed |
| 13 quyết định chính sách | 0/13 Confirmed - 13/13 Pending |
| 16 nội dung cần xác nhận | Pending |
| Tỷ lệ xác nhận chính sách | 0% |
| Kết quả Fit-Gap | PMP-40 Done; kết quả E1–E10 đã được tích hợp làm căn cứ kỹ thuật có giới hạn |
| Kết quả đánh giá khả thi AI | PMP-47/PMP-48 In Review; PMP-49 In Progress; PMP-32 To Do |
| Biên bản xác nhận chính sách | Pending |
| Đồng bộ mã BRR/DEC | Chưa hoàn thành |
| Nghiệm thu tài liệu | Chờ reviewer kiểm tra lại |
| Gate G0 | Pending |

Tài liệu PMP-56 là cơ sở quản lý quy tắc nghiệp vụ, quyết định chính sách và các điều kiện phụ thuộc trong quá trình phát triển phân hệ Sign.

Tài liệu được sử dụng làm đầu vào cho quá trình phân tích yêu cầu, thiết kế, lập trình và kiểm thử. Các nội dung chưa được xác nhận phải tiếp tục được quản lý ở trạng thái Pending.

Việc hoàn thành chỉnh sửa tài liệu hoặc được reviewer chấp thuận Pull Request không đồng nghĩa toàn bộ chính sách đã được phê duyệt.

Gate G0 chỉ được xác nhận đạt khi đáp ứng đầy đủ các điều kiện theo tài liệu nguồn và có minh chứng xác nhận từ người có thẩm quyền.

## 17. Change Log

| Phiên bản | Ngày | Người phụ trách | Nội dung |
|---|---|---|---|
| v0.1 | 18/12/2026 | Trần Đình Thành | Khởi tạo bản Draft Business Rules Register, Decision Log, ma trận truy vết và danh sách Pending G0. |
| v0.2 | 19/12/2026 | Trần Đình Thành | Cập nhật tài liệu theo feedback lần 1 tại PMP-56 và PR #20. Bổ sung phân định thẩm quyền, quy ước truy vết, trạng thái nhiệm vụ phụ thuộc, kế hoạch tích hợp kết quả khảo sát, quản lý Pending G0, thông tin bàn giao và checklist nghiệm thu. |
| v0.3 | 22/12/2026 | Trần Đình Thành | Cập nhật theo feedback review PR #20. Hoàn thiện mục 9.3 về trạng thái nhiệm vụ phụ thuộc; cập nhật thông tin bàn giao tại mục 14.1; rà soát checklist nghiệm thu tại mục 15; bổ sung chỉ số xác nhận chính sách tại mục 13; cập nhật kết luận trạng thái G0 tại mục 16. Giữ nguyên 13 quyết định ở trạng thái Pending do chưa có minh chứng xác nhận thực tế. |
| v0.4 | 25/12/2026 | Trần Đình Thành | Bổ sung nguồn FPT.eContract và hướng dẫn sử dụng công khai tại Nestlé Việt Nam; cập nhật SIG-G0-DEC-01 theo phương án ký ảnh có xác thực OTP SMS/Email cho PoC; phân biệt ký ảnh OTP với ký số; bổ sung điều kiện, giới hạn và các nội dung Pending; đồng bộ Decision Log và cập nhật trạng thái tài liệu. Không chuyển quyết định nào sang Confirmed. |

**Nguyên tắc quản lý phiên bản:** Các phiên bản tài liệu chỉ phản ánh lịch sử chỉnh sửa và cập nhật nội dung. Việc tăng phiên bản không đồng nghĩa các quyết định chính sách hoặc Gate G0 đã được phê duyệt.
