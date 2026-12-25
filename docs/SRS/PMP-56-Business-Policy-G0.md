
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
| Phiên bản | v0.5 |
| Trạng thái tài liệu | Updated Draft – PoC decision baseline adopted |
| Trạng thái Gate G0 | Conditional Go – core Sign PoC; AI training No-Go pending eligible data |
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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Xác nhận chính thức ký ảnh có OTP SMS/Email là phương thức PoC được chấp nhận.
- Xác định loại hồ sơ và đối tượng ký được phép sử dụng từng kênh.
- Chọn kênh mặc định hay cho phép người khởi tạo lựa chọn theo từng người ký.
- Xác định chính sách thời hạn OTP, số lần thử, thời gian khóa và gửi lại; không tự sao chép thông số của nhà cung cấp.
- Xác định nhà cung cấp SMS, chi phí, sender ID, giới hạn gửi và điều kiện tích hợp.
- Xác định yêu cầu đối với email gửi OTP và khả năng kiểm soát gửi thư trong môi trường triển khai.
- Xác nhận ranh giới giữa xác thực OTP, ký ảnh điện tử và chữ ký số trong phạm vi báo cáo.
- Xác định phương thức ký số/chứng thư số nếu có yêu cầu mở rộng ngoài PoC.

Trạng thái: Adopted for PoC by project lead; formal legal confirmation is outside PoC.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Phương thức xác minh chính thức.
- Tiêu chí xác định người ký hợp lệ.
- Điều kiện xác minh lại.
- Số lần xác minh thất bại được phép.
- Thời gian khóa hoặc giới hạn thử.
- Chính sách xác minh người dùng bên ngoài.

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Trường hợp được phép ký song song.
- Cách xác định lượt bắt buộc.
- Điều kiện mở nhóm ký tiếp theo.
- Xử lý khi một người trong nhóm từ chối.
- Quyền thay đổi tuyến ký sau khi phát hành.

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Thời hạn mặc định.
- Thời hạn tối đa.
- Điều kiện gia hạn.
- Quyền thay đổi thời hạn.
- Quan hệ giữa hết hạn lời mời và hết hạn hồ sơ.
- Chính sách thông báo trước khi hết hạn.

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Người có quyền cấp lại.
- Điều kiện cấp lại lời mời.
- Số lần cấp lại được phép.
- Quy trình vô hiệu hóa token cũ.
- Điều kiện tạo hồ sơ thay thế.
- Cách xử lý các lượt đã ký của hồ sơ gốc.

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Người có quyền yêu cầu thu hồi.
- Người có quyền phê duyệt.
- Trường hợp cần phê duyệt bổ sung.
- Điều kiện thu hồi khi đã có một số lượt ký.
- Quy trình xử lý hồ sơ đã hoàn tất.
- Điều kiện tạo hồ sơ thay thế.

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Thời gian lưu trữ.
- Định dạng bộ chứng cứ.
- Chính sách lưu trữ dài hạn.
- Chính sách xóa hoặc ẩn dữ liệu.
- Quyền tải và xuất chứng cứ.
- Yêu cầu chứng cứ bổ sung từ nhà cung cấp.

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Danh sách nhóm quyền chính thức.
- Phạm vi truy cập theo hồ sơ và công ty.
- Quyền người dùng bên ngoài.
- Quyền tải và xuất chứng cứ.
- Quyền yêu cầu và phê duyệt thu hồi.
- Quyền yêu cầu, xem và chấp nhận kết quả AI.

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Quy tắc xác định thứ tự hiệu lực.
- Điều kiện thu hồi sau khi đã ghi nhận một lượt ký.
- Cách xử lý callback từ nhà cung cấp đến muộn.
- Quy trình đối soát giao dịch chưa xác nhận.

Cơ chế transaction, khóa dữ liệu và kiểm tra phiên bản cụ thể được xác định trong giai đoạn thiết kế và lập trình.

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Phạm vi pháp lý áp dụng.
- Loại hồ sơ được phép sử dụng.
- Yêu cầu chứng thư và xác minh.
- Nhà cung cấp được lựa chọn.
- Điều kiện và quyền sử dụng API.
- Chi phí tích hợp.
- Chính sách xử lý dữ liệu gửi đến nhà cung cấp.
- Quy trình đối soát và xử lý lỗi.

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Danh sách tính năng Native được xác minh.
- Danh sách chức năng cần Custom.
- Dependencies thực tế.
- Khả năng tích hợp Documents.
- Giới hạn edition và license.
- Phạm vi PoC có thể kiểm chứng.

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

- Loại hợp đồng được hỗ trợ.
- Schema trích xuất chính thức.
- Nguồn dữ liệu và quyền sử dụng.
- Khả năng đáp ứng quy mô dữ liệu.
- Người có trách nhiệm gán nhãn và kiểm tra nhãn.
- Ngưỡng chất lượng được khóa tại G0.
- Tài nguyên phần cứng.
- Phương án model và đánh giá thực nghiệm.

Kết quả đánh giá khả thi được bổ sung từ PMP-47 và PMP-49.

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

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

#### Giới hạn ngoài phạm vi PoC hoặc điều kiện giai đoạn sau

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

Trạng thái: Adopted for PoC by project lead; implementation verification is tracked in later tasks.

### 6.14. Hiệu lực của quyết định PoC v0.5

Các phương án tại Mục 6.1–6.13 được chốt thành baseline nghiệp vụ cho phạm vi PoC theo Decision Log tại Mục 7.4, do Trần Đình Thành – Trưởng nhóm dự án quyết định ngày 25/12/2026 theo chỉ đạo trực tiếp của trưởng nhóm.

Trạng thái Adopted for PoC cho phép nhóm dùng các lựa chọn này làm đầu vào thống nhất để phân tích, thiết kế, lập trình và kiểm thử trong phạm vi đồ án. Trạng thái này không phải xác nhận pháp lý, phê duyệt chính sách của một doanh nghiệp bên ngoài hoặc xác nhận của giảng viên.

Các giới hạn về dữ liệu AI, nhà cung cấp chữ ký số, thời hạn lưu trữ pháp lý và tích hợp thực tế vẫn được quản lý như điều kiện ngoài phạm vi PoC; chúng không chặn việc triển khai luồng Sign cốt lõi theo baseline đã chốt.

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
| SIG-G0-DEC-01 | Phương thức ký | Ưu tiên ký ảnh có xác thực OTP SMS/Email cho PoC; phân biệt với chữ ký số và chỉ mở rộng khi đủ căn cứ | Chủ nghiệp vụ; người phụ trách phạm vi đồ án | SRC-01, SRC-11, SRC-12, SRC-13; SIG-FR-03 | Adopted for PoC |
| SIG-G0-DEC-02 | Mức xác minh | Xác thực tài khoản và kiểm tra quyền theo hồ sơ cho PoC nội bộ | Chủ nghiệp vụ; người phụ trách bảo mật | SRC-01, MF-02, CORE-02 | Adopted for PoC |
| SIG-G0-DEC-03 | Thứ tự ký | Xem xét tuần tự, song song và kết hợp | Chủ nghiệp vụ | SRC-01, MF-01, MF-04 | Adopted for PoC |
| SIG-G0-DEC-04 | Thời hạn | Quản lý theo chính sách cấu hình, không tự đặt số ngày | Chủ nghiệp vụ | SRC-01, MF-01, MF-02 | Adopted for PoC |
| SIG-G0-DEC-05 | Phát hành lại | Phân biệt cấp lại lời mời và tạo phiên bản/hồ sơ mới | Chủ nghiệp vụ; người phụ trách kỹ thuật | SRC-01, CORE-01, CORE-02 | Adopted for PoC |
| SIG-G0-DEC-06 | Thu hồi | Ghi lý do, kiểm tra quyền, giữ lịch sử và chặn lượt chưa hoàn thành | Chủ nghiệp vụ | SRC-01, MF-05, CORE-05 | Adopted for PoC |
| SIG-G0-DEC-07 | Lưu chứng cứ | Ghi nối tiếp, bảo toàn chứng cứ, xác định thời gian lưu theo chính sách | Chủ nghiệp vụ; người phụ trách dữ liệu | SRC-01, mục 4, CORE-04 | Adopted for PoC |
| SIG-G0-DEC-08 | Phân quyền | Kiểm tra quyền server-side và phạm vi từng hồ sơ | Chủ nghiệp vụ; người phụ trách bảo mật | SRC-01, mục 3, 8 | Adopted for PoC |
| SIG-G0-DEC-09 | Xung đột ký–thu hồi | Xử lý nguyên tử, kiểm tra trạng thái và phiên bản | Chủ nghiệp vụ; người phụ trách kỹ thuật | SRC-01, CORE-05 | Adopted for PoC |
| SIG-G0-DEC-10 | Pháp lý và nhà cung cấp | Không tuyên bố chứng nhận; chỉ tích hợp khi đủ căn cứ | Đơn vị có trách nhiệm; nhà cung cấp nếu áp dụng | SRC-01, mục 9, 11 | Adopted for PoC |
| SIG-G0-DEC-11 | Native/Custom Odoo | Odoo Community kết hợp add-on custom theo Fit-Gap | Trưởng nhóm về kỹ thuật; người có thẩm quyền xác nhận phạm vi | SRC-01, mục 14; PMP-29, PMP-40 | Adopted for PoC |
| SIG-G0-DEC-12 | Chính sách AI-01 | Trích xuất có nguồn, schema được duyệt, model nội bộ | Chủ nghiệp vụ; người phụ trách dữ liệu và AI | SRC-01, mục 13.1; PMP-47, PMP-49 | Adopted for PoC |
| SIG-G0-DEC-13 | Chính sách AI-02 | Đối chiếu playbook được duyệt, model nội bộ | Chủ nghiệp vụ; người phê duyệt playbook; người phụ trách AI | SRC-01, mục 13.2; PMP-48, PMP-49 | Adopted for PoC |

Các vai trò xác nhận trong bảng là đề xuất phân công thẩm quyền, chưa phải danh sách cá nhân đã được chỉ định chính thức.

Đối với phạm vi học phần, cần xác định giảng viên hoặc người được giao vai trò chủ nghiệp vụ có thẩm quyền xác nhận những nội dung nào.

Trưởng nhóm không tự phê duyệt các vấn đề pháp lý hoặc chính sách doanh nghiệp nằm ngoài thẩm quyền.


#### 7.2.1. Phân định thẩm quyền xác nhận chính sách

Bảng dưới đây ghi nhận người đề xuất và phạm vi quyết định PoC đã được Trưởng nhóm chốt ngày 25/12/2026. Trưởng nhóm quyết định phạm vi kỹ thuật/nghiệp vụ của đồ án; không đại diện chủ doanh nghiệp, chuyên gia pháp lý hoặc giảng viên.

| Mã quyết định | Nhóm chính sách | Người phụ trách đề xuất dự kiến | Vai trò / phạm vi xác nhận | Trạng thái quyết định PoC |
| --- | --- | --- | --- | --- |
| SIG-G0-DEC-01 | Phương thức ký (ký ảnh OTP SMS/Email cho PoC) | Trần Đình Thành | Chủ nghiệp vụ hoặc người được ủy quyền | Adopted for PoC |
| SIG-G0-DEC-02 | Mức xác minh người ký | Trần Đình Thành | Chủ nghiệp vụ và người phụ trách an toàn thông tin | Adopted for PoC |
| SIG-G0-DEC-03 | Thứ tự ký và ký song song | Trần Đình Thành | Chủ nghiệp vụ | Adopted for PoC |
| SIG-G0-DEC-04 | Thời hạn ký và lời mời | Trần Đình Thành | Chủ nghiệp vụ | Adopted for PoC |
| SIG-G0-DEC-05 | Phát hành lại lời mời và hồ sơ | Trần Đình Thành | Chủ nghiệp vụ | Adopted for PoC |
| SIG-G0-DEC-06 | Thu hồi hồ sơ | Trần Đình Thành | Chủ nghiệp vụ | Adopted for PoC |
| SIG-G0-DEC-07 | Lưu trữ bộ chứng cứ | Trần Đình Thành | Chủ nghiệp vụ và người phụ trách quản trị dữ liệu | Adopted for PoC |
| SIG-G0-DEC-08 | Phân quyền và truy cập | Trần Đình Thành, Nguyễn Quốc Tuấn | Chủ nghiệp vụ và người phụ trách an toàn thông tin | Adopted for PoC |
| SIG-G0-DEC-09 | Xung đột ký và thu hồi | Trần Đình Thành, Nguyễn Quốc Tuấn | Chủ nghiệp vụ xác nhận quy tắc; nhóm kỹ thuật đánh giá giải pháp | Adopted for PoC |
| SIG-G0-DEC-10 | Giới hạn pháp lý và nhà cung cấp | Trần Đình Thành | Người có thẩm quyền về pháp lý và chủ nghiệp vụ | Adopted for PoC |
| SIG-G0-DEC-11 | Phạm vi Native/Custom Odoo | Nguyễn Quốc Tuấn, Trần Đình Thành | Trưởng nhóm về kỹ thuật; người có thẩm quyền xác nhận phạm vi | Adopted for PoC |
| SIG-G0-DEC-12 | Chính sách AI-01 | Nguyễn Huỳnh Thiên Phúc | Chủ nghiệp vụ xác nhận schema; nhóm kỹ thuật đánh giá tính khả thi AI | Adopted for PoC |
| SIG-G0-DEC-13 | Chính sách AI-02 và playbook | Nguyễn Huỳnh Thiên Phúc | Chủ nghiệp vụ hoặc người được giao phê duyệt playbook; nhóm kỹ thuật đánh giá tính khả thi AI | Adopted for PoC |

**Nguyên tắc phân định thẩm quyền sau khi chốt PoC:**

- Phân công thành viên trong bảng là đầu mối phân tích và triển khai theo phân công dự án.
- Người phụ trách phân tích và đề xuất không mặc nhiên có quyền phê duyệt chính sách nghiệp vụ.
- Các vai trò chủ nghiệp vụ doanh nghiệp, pháp lý và quản trị dữ liệu bên ngoài không thuộc phạm vi phê duyệt của trưởng nhóm đồ án.
- Giảng viên chỉ xác nhận những nội dung thuộc thẩm quyền và phạm vi học phần.
- Trưởng nhóm Trần Đình Thành chốt baseline PoC và quản lý phạm vi kỹ thuật của đồ án.
- Reviewer chịu trách nhiệm kiểm tra chất lượng tài liệu, không thay thế người có thẩm quyền phê duyệt chính sách.
- Các vấn đề ngoài PoC được chuyển thành điều kiện/deferred item tại Mục 10, không giữ trạng thái Pending đối với baseline PoC.
- Adopted for PoC không được đổi tên thành Confirmed; Confirmed chỉ dùng khi có xác nhận của chủ thể có thẩm quyền bên ngoài và minh chứng thực tế.




### 7.3. Hồ sơ quyết định phạm vi PoC

| Mã quyết định | Người quyết định trong phạm vi PoC | Ngày chốt | Minh chứng và giới hạn |
|---|---|---|---|
| SIG-G0-DEC-01 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Baseline PoC tại Mục 7.4; không phải phê duyệt pháp lý |
| SIG-G0-DEC-02 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Baseline xác thực tại Mục 7.4; không khẳng định định danh pháp lý |
| SIG-G0-DEC-03 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Chỉ triển khai ký tuần tự trong PoC |
| SIG-G0-DEC-04 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Chốt mặc định cấu hình 7/30 ngày cho PoC |
| SIG-G0-DEC-05 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Chốt quy tắc gửi lại và tạo hồ sơ mới |
| SIG-G0-DEC-06 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Chốt quy tắc hủy hồ sơ chưa hoàn tất |
| SIG-G0-DEC-07 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Chốt cấu trúc chứng cứ PoC; thời hạn lưu pháp lý ngoài phạm vi |
| SIG-G0-DEC-08 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Chốt ma trận vai trò PoC; ACL cần được kiểm thử ở task triển khai |
| SIG-G0-DEC-09 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Chốt nguyên tắc transaction/idempotency; cần kiểm thử kỹ thuật |
| SIG-G0-DEC-10 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Chốt giới hạn tuyên bố pháp lý và không tích hợp nhà cung cấp ký số |
| SIG-G0-DEC-11 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Chọn Odoo 19 Community + custom addon; không đưa OCA AGPL vào baseline |
| SIG-G0-DEC-12 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Conditional Go cho thiết kế; No-Go cho huấn luyện khi dữ liệu 0/500 |
| SIG-G0-DEC-13 | Trần Đình Thành – Trưởng nhóm | 25/12/2026 | Conditional Go cho thiết kế; No-Go cho huấn luyện khi dữ liệu 0/2.000 và chưa có playbook |

Minh chứng quyết định nội bộ là nội dung baseline tại Mục 7.4 được ghi nhận trong phiên bản v0.5 và commit GitHub của PMP-56. Đây là quyết định của Trưởng nhóm đối với phạm vi đồ án/PoC, không phải biên bản họp doanh nghiệp, phê duyệt pháp lý hoặc xác nhận của giảng viên.

### 7.4. Baseline quyết định nghiệp vụ được chốt cho PoC

Ngày 25/12/2026, Trần Đình Thành – Trưởng nhóm dự án chốt các phương án sau để nhóm thống nhất triển khai. Các quyết định này có hiệu lực trong phạm vi đồ án và được ưu tiên hơn các phương án dự kiến trước đây trong tài liệu PMP-56.

| Mã | Quyết định được chốt | Phạm vi áp dụng và điều kiện |
|---|---|---|
| DEC-01 | Chọn ký ảnh có xác thực OTP SMS hoặc Email làm phương thức ký của PoC. | Người khởi tạo chọn kênh theo thông tin liên hệ của người ký. Hai kênh phải được kiểm thử riêng. Không tự động chuyển kênh. SMS chỉ được báo hoạt động sau khi tích hợp và kiểm thử gateway thật; nếu chưa có gateway, demo kênh Email OTP và ghi rõ giới hạn SMS. Không gọi đây là chữ ký số. |
| DEC-02 | Người dùng nội bộ phải đăng nhập Odoo và được kiểm tra quyền trên từng hồ sơ. Người ký bên ngoài dùng lời mời gắn với hồ sơ/người ký kết hợp OTP gửi đến kênh đã khai báo. | OTP mặc định PoC: hiệu lực 5 phút, tối đa 5 lần nhập sai, gửi lại cách nhau tối thiểu 60 giây; các giá trị cấu hình được và phải kiểm thử. OTP gắn với người ký, hồ sơ, phiên bản tài liệu và hành động ký. OTP chỉ chứng minh quyền kiểm soát kênh tại thời điểm xác minh, không thay thế KYC hoặc xác nhận danh tính pháp lý. |
| DEC-03 | PoC chỉ hỗ trợ ký tuần tự theo thứ tự đã cấu hình. | Lượt sau chỉ mở khi lượt trước hoàn thành hợp lệ. Ký song song và tuyến kết hợp được hoãn ngoài PoC; không tự bỏ qua người ký bắt buộc. |
| DEC-04 | Thời hạn mặc định PoC: lời mời 7 ngày và hồ sơ ký 30 ngày kể từ khi phát hành. | Giá trị cấu hình được. Người khởi tạo hoặc quản lý được phân quyền có thể gia hạn trước khi hết hạn; mọi thay đổi phải ghi audit. Token OTP có thời hạn riêng theo DEC-02. |
| DEC-05 | Gửi lại lời mời trên cùng hồ sơ không tạo người ký mới; token cũ bị vô hiệu khi cấp token mới. | Nếu nội dung tài liệu thay đổi, tạo phiên bản/hồ sơ mới và phát hành lại tuyến ký. Chữ ký của phiên bản cũ không được chuyển sang phiên bản mới. |
| DEC-06 | Người khởi tạo hoặc quản lý được phân quyền có thể hủy hồ sơ đang Draft/Sent nhưng chưa hoàn tất; bắt buộc nhập lý do. | Hủy sẽ chặn các lượt chưa hoàn thành, vô hiệu liên kết còn hiệu lực và thông báo người tham gia. Hồ sơ đã hoàn tất không bị sửa/xóa; cần lập hồ sơ mới nếu phát sinh thay đổi. |
| DEC-07 | Bộ chứng cứ PoC được lưu theo hồ sơ và phiên bản, theo cơ chế append-only ở tầng nghiệp vụ. | Ghi người thao tác, vai trò, sự kiện, thời điểm UTC, phiên bản, SHA-256 của file nguồn/kết quả, phương thức và kết quả OTP; không ghi OTP dạng rõ. Dùng dữ liệu demo/tổng hợp hoặc dữ liệu có quyền sử dụng. Thời hạn lưu pháp lý dài hạn không thuộc PoC; dữ liệu thử nghiệm được giữ trong thời gian làm đồ án và dọn theo quy trình bàn giao. |
| DEC-08 | Áp dụng bốn vai trò PoC: Requester, Signer, Manager và Administrator. | Requester quản lý hồ sơ do mình tạo; Signer chỉ xem và thao tác trên lượt được giao; Manager quản lý trong phạm vi công ty/được phân công; Administrator quản trị cấu hình kỹ thuật nhưng không mặc nhiên có quyền ký thay. Mọi quyền phải kiểm tra server-side bằng ACL/record rules. |
| DEC-09 | Với thao tác ký, hủy và callback, giao dịch hợp lệ được commit đầu tiên quyết định trạng thái; thao tác cạnh tranh sau đó phải kiểm tra lại trạng thái và bị từ chối nếu không còn hợp lệ. | Thiết kế dùng transaction, khóa bản ghi/version check và idempotency key. Không tạo hiệu ứng trùng từ retry/callback. Đây là quy tắc thiết kế cần được kiểm thử race condition; chưa tuyên bố đã kiểm chứng runtime. |
| DEC-10 | PoC chỉ chứng minh quy trình review/tuyến ký điện tử nội bộ bằng ảnh chữ ký và OTP. | Không tuyên bố chữ ký số, chứng thư số, tính hợp pháp hoặc chứng nhận tuân thủ. Không tích hợp nhà cung cấp chữ ký số bên ngoài trong PoC. Yêu cầu pháp lý/nhà cung cấp thực tế là phạm vi mở rộng riêng. |
| DEC-11 | Dùng Odoo 19.0 Community làm nền tảng và phát triển addon erp_sign_student; ưu tiên dependency base và mail theo định hướng dự án. | Tận dụng framework Odoo đã được PMP-40 kiểm chứng trong giới hạn E1–E10. Không chọn OCA sign_oca làm dependency baseline vì module mang AGPL-3, phụ thuộc portal và luồng nghiệp vụ cốt lõi chưa được kiểm chứng đầy đủ; không suy rộng kết quả khảo sát thành chức năng đã triển khai. Custom checksum SHA-256 riêng; không coi SHA-1 của ir.attachment là bằng chứng toàn vẹn duy nhất. |
| DEC-12 | AI-01 được phép tiếp tục thiết kế schema, pipeline và chuẩn bị dữ liệu; chưa được huấn luyện model hoặc tuyên bố đạt metric. | Quyết định hiện tại: No-Go cho huấn luyện tại G0 vì PMP-47 ghi nhận 0/500 tài liệu hợp đồng tiếng Việt có nhãn và quyền sử dụng đã xác minh. Chỉ xem xét Go khi có tối thiểu 500 tài liệu độc lập đủ quyền, 20 biến thể, 100 test độc lập, 5 biến thể chưa thấy trong train, schema/nhãn được duyệt, protocol và tài nguyên được kiểm chứng. Không hạ ngưỡng, không dùng API AI bên thứ ba. |
| DEC-13 | AI-02 được phép tiếp tục thiết kế schema, pipeline và chuẩn bị playbook; chưa được huấn luyện model hoặc tự động đưa ra quyết định nghiệp vụ. | Quyết định hiện tại: No-Go cho huấn luyện tại G0 vì PMP-48/PMP-49 ghi nhận 0/2.000 cặp dữ liệu đủ điều kiện và chưa có playbook tiếng Việt được phê duyệt. Chỉ xem xét Go khi có tối thiểu 2.000 đối tượng độc lập có quyền sử dụng, playbook có phiên bản và người phê duyệt, nhãn bốn lớp, quy trình gán nhãn độc lập, split chống leakage, protocol và tài nguyên được kiểm chứng. AI chỉ gợi ý; người có quyền quyết định cuối cùng. |

**Kết quả chốt:** 13/13 quyết định đã được Adopted for PoC. Không còn quyết định nghiệp vụ nào chưa có phương án trong phạm vi PoC đã xác định. Các điều kiện về dữ liệu AI, pháp lý, lưu trữ dài hạn và nhà cung cấp được phân loại thành điều kiện ngoài phạm vi hoặc điều kiện chuyển giai đoạn, không phải lý do giữ toàn bộ luồng Sign cốt lõi ở trạng thái Pending.

**Giới hạn xác nhận:** Trạng thái Adopted for PoC là quyết định quản lý phạm vi đồ án của Trưởng nhóm. Không thay thế trạng thái Confirmed của chủ nghiệp vụ bên ngoài, không tạo biên bản họp chưa diễn ra và không xác nhận các kiểm thử kỹ thuật chưa chạy.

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

Cập nhật ngày 25/12/2026 theo dữ liệu Jira và GitHub đã kiểm tra.

| Mã nhiệm vụ | Nội dung | Người phụ trách | Trạng thái Jira | Trạng thái tích hợp vào PMP-56 |
|---|---|---|---|---|
| PMP-29 | Khảo sát khả năng custom Sign trên Odoo 19 Community | Nguyễn Quốc Tuấn | In Review | PR #33 đang mở; feedback review đã có, chưa xác nhận nghiệm thu cuối |
| PMP-40 | Khảo sát Fit-Gap Odoo 19 Community | Nguyễn Quốc Tuấn | Done | PR #24 đã merge; báo cáo v0.4 được nghiệm thu; chỉ sử dụng kết quả E1–E10 trong phạm vi đã kiểm chứng |
| PMP-32 | Đánh giá tính khả thi hai chức năng AI | Nguyễn Thiên Phúc | To Do | Chưa bắt đầu; không có kết luận tổng hợp độc lập được nghiệm thu |
| PMP-47 | Khảo sát nguồn dữ liệu và tính khả thi AI-01 | Nguyễn Thiên Phúc | In Review | PR #30 đang mở; báo cáo nêu 0/500 tài liệu tiếng Việt đủ điều kiện đã xác minh |
| PMP-48 | Khảo sát nguồn dữ liệu và tính khả thi AI-02 | Nguyễn Thiên Phúc | In Review | PR #32 đang mở; chưa có dữ liệu đủ điều kiện hoặc playbook tiếng Việt được duyệt |
| PMP-49 | Đánh giá tài nguyên, tích hợp AI và kết luận Go/No-Go G0 | Nguyễn Thiên Phúc | In Review | PR #34 đang mở; báo cáo đề xuất Pending G0 cho cả hai chức năng, 0 dữ liệu đủ điều kiện |

PMP-40 là căn cứ Fit-Gap đã nghiệm thu. Báo cáo ghi nhận E1–E4 có kết quả đầy đủ trong phạm vi đã nêu; E5–E10 mới kiểm chứng một phần. OCA sign_oca đã cài được trong môi trường khảo sát nhưng chưa kiểm chứng đầy đủ luồng ký, có license AGPL-3 và dependency portal. Vì vậy, DEC-11 chọn phương án custom addon làm baseline, không mặc định dùng OCA.

PMP-29 đang In Review và PR #33 chưa merge. Kết quả này được theo dõi để bổ sung chi tiết Fit-Gap, nhưng không chặn quyết định kiến trúc PoC bảo thủ dựa trên PMP-40.

PMP-47, PMP-48 và PMP-49 đang In Review; không xem các báo cáo Draft là kết quả nghiệm thu. Các số liệu 0/500 và 0/2.000 được dùng để quyết định No-Go cho huấn luyện AI tại thời điểm này, không được diễn giải thành kết quả huấn luyện hoặc kiểm thử model.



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

Với baseline PoC đã chốt, các điều kiện chưa đáp ứng được chuyển thành điều kiện deferred hoặc điều kiện kiểm chứng ở task tiếp theo. Không giữ toàn bộ luồng Sign core ở Pending chỉ vì các nội dung ngoài phạm vi PoC chưa có.

---


## 10. Điều kiện ngoài phạm vi PoC và theo dõi chuyển giai đoạn

Phiên bản v0.5 phân biệt quyết định đã chốt cho PoC với các điều kiện cần xử lý khi mở rộng. Mã PEN-01 đến PEN-16 được giữ lại để bảo toàn truy vết lịch sử, nhưng không còn được hiểu là 16 quyết định chưa được chốt trong phạm vi PoC.

| Mã | Nội dung theo dõi | Quyết định PoC / cách xử lý | Trạng thái sau khi chốt |
|---|---|---|---|
| SIG-G0-PEN-01 | Phương thức ký chính thức | Chốt ký ảnh OTP SMS/Email cho PoC; chữ ký số/chứng thư số nằm ngoài phạm vi | Resolved for PoC; legal scope deferred |
| SIG-G0-PEN-02 | Mức xác minh và người ký hợp lệ | Tài khoản Odoo + quyền hồ sơ cho nội bộ; lời mời + OTP cho người ký ngoài; không tuyên bố KYC | Resolved for PoC |
| SIG-G0-PEN-03 | Quy tắc ký song song | Chọn ký tuần tự; ký song song hoãn ngoài PoC | Resolved for PoC |
| SIG-G0-PEN-04 | Thời hạn hồ sơ và lời mời | Mặc định 7 ngày cho lời mời, 30 ngày cho hồ sơ; cấu hình được | Resolved for PoC |
| SIG-G0-PEN-05 | Cấp lại lời mời và hồ sơ | Gửi lại cùng request với token mới; tài liệu đổi thì tạo version/request mới | Resolved for PoC |
| SIG-G0-PEN-06 | Thu hồi hồ sơ | Cho phép hủy hồ sơ chưa hoàn tất theo quyền, bắt buộc lý do; giữ lịch sử | Resolved for PoC |
| SIG-G0-PEN-07 | Lưu chứng cứ | Chốt append-only, metadata và SHA-256 cho PoC; thời hạn lưu pháp lý dài hạn để ngoài phạm vi | Resolved for PoC; retention policy deferred |
| SIG-G0-PEN-08 | Phân quyền chi tiết | Chốt bốn vai trò Requester, Signer, Manager, Administrator; triển khai ACL/record rules ở task kỹ thuật | Resolved for PoC; implementation test tracked |
| SIG-G0-PEN-09 | Xung đột ký–thu hồi | Chốt first-valid-commit, transaction, version check và idempotency; cần kiểm thử ở giai đoạn triển khai | Resolved for PoC; runtime verification tracked |
| SIG-G0-PEN-10 | Giới hạn pháp lý | Không tuyên bố chữ ký số/giá trị pháp lý; không làm sản phẩm pháp lý trong PoC | Resolved for PoC; external legal review out of scope |
| SIG-G0-PEN-11 | Nhà cung cấp ký | Không tích hợp nhà cung cấp chữ ký số trong PoC; SMS gateway chỉ báo hoạt động sau kiểm thử thật | Resolved for PoC; provider integration deferred |
| SIG-G0-PEN-12 | Fit-Gap Odoo Community | PMP-40 Done/PR #24 merged; dùng kết quả có giới hạn. PMP-29/PR #33 đang In Review | Resolved for PoC baseline; detailed Fit-Gap follow-up |
| SIG-G0-PEN-13 | Dữ liệu và schema AI-01 | No-Go huấn luyện do 0/500 dữ liệu đủ điều kiện; tiếp tục chuẩn bị schema/pipeline | Deferred; blocks AI training only |
| SIG-G0-PEN-14 | Dữ liệu và playbook AI-02 | No-Go huấn luyện do 0/2.000 dữ liệu đủ điều kiện và chưa có playbook được duyệt | Deferred; blocks AI training only |
| SIG-G0-PEN-15 | Ngưỡng, model và tài nguyên AI | Giữ nguyên ngưỡng; chưa benchmark/huấn luyện; chỉ khóa protocol khi dữ liệu và máy được xác minh | Deferred; blocks AI training only |
| SIG-G0-PEN-16 | Thẩm quyền phê duyệt chính sách | Trưởng nhóm quyết định phạm vi PoC của đồ án; thẩm quyền doanh nghiệp/pháp lý bên ngoài không được giả định | Resolved for PoC; external authority out of scope |

**Tổng hợp:** 11/16 mục đã được xử lý ở cấp quyết định PoC; 5/16 mục được chuyển thành điều kiện ngoài phạm vi hoặc điều kiện chuyển giai đoạn (PEN-07, PEN-10, PEN-13, PEN-14, PEN-15). Các điều kiện này không chặn phát triển luồng Sign cốt lõi.

### 10.1. Quy tắc đóng và theo dõi

Một PEN được đóng trong phạm vi PoC khi đã có lựa chọn rõ ràng, phạm vi áp dụng, giới hạn và đầu ra cần kiểm chứng ở task tiếp theo. Việc đóng PEN ở cấp quyết định không đồng nghĩa chức năng đã được lập trình hoặc kiểm thử.

Các mục Deferred chỉ được mở lại khi phạm vi dự án thay đổi hoặc có dữ liệu/điều kiện mới. Không yêu cầu nhóm chờ dữ liệu AI hoặc xác nhận pháp lý bên ngoài mới được triển khai luồng Sign cốt lõi.

### 10.2. Điều kiện chuyển giai đoạn

1. Sign core: được phép chuyển sang Software Design và implementation theo 13 quyết định tại Mục 7.4.
2. OTP SMS: chỉ nghiệm thu sau khi gateway thật được cấu hình và kiểm thử riêng; Email OTP cũng phải có kết quả kiểm thử riêng.
3. ACL, concurrency, idempotency, checksum và audit: phải có test case và kết quả thực tế trong các task triển khai/kiểm thử; tài liệu này không tuyên bố đã Pass.
4. AI-01: chỉ chuyển sang huấn luyện khi có tối thiểu 500 tài liệu độc lập có quyền sử dụng, schema/nhãn, split và tài nguyên được xác minh.
5. AI-02: chỉ chuyển sang huấn luyện khi có tối thiểu 2.000 đối tượng độc lập có quyền sử dụng, playbook được phê duyệt, nhãn và tài nguyên được xác minh.
6. Mọi thay đổi vượt ngoài baseline PoC phải có Change Request và cập nhật Decision Log.

Pull Request được reviewer Approve/Merge, Jira PMP-56 Done và quyết định Adopted for PoC là ba trạng thái khác nhau. Không sử dụng trạng thái này thay thế trạng thái khác.



## 11. Đánh giá rủi ro

| Mã rủi ro | Nội dung | Ảnh hưởng | Biện pháp đề xuất |
|---|---|---|---|
| G0-RISK-01 | Phương thức ký chưa được xác nhận ngoài phạm vi PoC | Sai phạm vi chức năng | Chốt loại ký trước khi thiết kế chi tiết |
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

### 12.2. Phân biệt Adopted for PoC và Confirmed

**Adopted for PoC** là trạng thái quyết định trong phạm vi đồ án do Trưởng nhóm xác lập. Trạng thái này cần có nội dung quyết định cụ thể, phạm vi, giới hạn, người quyết định và ngày chốt. Đây là trạng thái được sử dụng cho 13 quyết định tại Mục 7.4.

**Confirmed** chỉ được sử dụng khi:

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
| Adopted for PoC | Trưởng nhóm đã chốt lựa chọn áp dụng trong phạm vi đồ án/PoC |\n| Gate G0 Passed | Các điều kiện bắt buộc của G0 được đáp ứng và xác nhận |

Các trạng thái trên không được sử dụng thay thế cho nhau. Ở v0.5, 13/13 quyết định đã Adopted for PoC, nhưng chưa có xác nhận pháp lý/doanh nghiệp bên ngoài và Gate G0 không được hiểu là phê duyệt triển khai production.

Việc hoàn thành bản Draft hoặc merge PR không đủ để tuyên bố Gate G0 đã đạt.

## 13. Tổng hợp trạng thái tại phiên bản v0.5

### 13.1. Business Rules Register

| Trạng thái | Số lượng |
|---|---:|
| Specified | 45 |
| Confirmed bởi chủ nghiệp vụ bên ngoài | 0 |
| Tổng số quy tắc | 45 |

45 quy tắc tiếp tục được duy trì theo trạng thái Specified từ tài liệu nguồn. Việc nhóm dùng các quy tắc làm baseline PoC không biến chúng thành chính sách doanh nghiệp đã Confirmed.

### 13.2. Decision Log

| Trạng thái | Số lượng |
|---|---:|
| Adopted for PoC | 13 |
| Chưa có phương án trong phạm vi PoC | 0 |
| Formal external/business confirmation | 0 |
| Tổng số quyết định | 13 |

Cả 13 quyết định SIG-G0-DEC-01 đến SIG-G0-DEC-13 đã được Trưởng nhóm chốt cho phạm vi PoC tại Mục 7.4 ngày 25/12/2026. Không còn quyết định nào thiếu phương án áp dụng trong phạm vi PoC.

Việc Adopted for PoC không đồng nghĩa đã có xác nhận từ chủ nghiệp vụ doanh nghiệp, đơn vị pháp lý hoặc giảng viên. Những xác nhận ngoài phạm vi đồ án không được ghi nhận giả.

### 13.3. Chỉ số chốt quyết định PoC

Tỷ lệ chốt quyết định PoC = (Số quyết định Adopted for PoC / Tổng số quyết định) × 100%.

| Chỉ số | Giá trị |
|---|---:|
| Tổng số quyết định | 13 |
| Adopted for PoC | 13 |
| Chưa có phương án trong phạm vi PoC | 0 |
| Tỷ lệ chốt quyết định PoC | 100% |
| Xác nhận chính thức từ chủ thể bên ngoài | 0/13 |

Kết quả: (13 / 13) × 100% = 100%.

Chỉ số 100% phản ánh việc Trưởng nhóm đã chốt đủ phương án cho phạm vi PoC. Không được diễn giải thành 100% xác nhận pháp lý hoặc 100% kiểm thử thành công.

### 13.4. Kết luận Gate G0 theo phạm vi

| Hạng mục | Quyết định / trạng thái |
|---|---|
| Baseline nghiệp vụ Sign core | GO – được chuyển sang Software Design và implementation trong phạm vi PoC |
| 13 quyết định DEC | 13/13 Adopted for PoC |
| Ký ảnh OTP SMS/Email | GO có điều kiện kiểm thử riêng từng kênh |
| Odoo 19 Community + custom addon | GO theo baseline; PMP-40 đã nghiệm thu trong giới hạn E1–E10 |
| OCA sign_oca | Không chọn làm dependency baseline |
| AI-01 thiết kế/schema/pipeline | Conditional Go |
| AI-01 huấn luyện model | NO-GO tại thời điểm này: 0/500 dữ liệu đủ điều kiện |
| AI-02 thiết kế/schema/playbook workflow | Conditional Go |
| AI-02 huấn luyện model | NO-GO tại thời điểm này: 0/2.000 đối tượng và chưa có playbook được duyệt |
| Tích hợp nhà cung cấp chữ ký số / tuyên bố pháp lý | Ngoài phạm vi PoC |
| Kiểm thử ACL, concurrency, OTP, checksum | Theo task implementation/testing; chưa được tuyên bố Pass |
| Trạng thái tổng thể | CONDITIONAL GO cho Sign core PoC; không phải production approval hoặc xác nhận pháp lý |

**Kết luận:** Nhóm không cần tiếp tục chờ để bắt đầu thiết kế và triển khai luồng Sign cốt lõi. Hai chức năng AI được tiếp tục ở mức thiết kế và chuẩn bị dữ liệu; huấn luyện chỉ bắt đầu khi đủ dữ liệu, quyền sử dụng, playbook/schema, tài nguyên và protocol theo yêu cầu.

## 14. Minh chứng và liên kết sản phẩm bàn giao
### 14.1. Thông tin bàn giao

| Nội dung | Liên kết hoặc trạng thái |
|---|---|
| Jira PMP-56 | [PMP-56](https://dinhthanh413.atlassian.net/browse/PMP-56) |
| Repository | [GitHub Repository](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026) |
| Người thực hiện | Trần Đình Thành |
| Reviewer | Nguyễn Quốc Tuấn |
| Branch | PMP-56-business-policy-g0 |
| Tài liệu kỹ thuật | docs/SRS/PMP-56-Business-Policy-G0.md |
| Phiên bản tài liệu | v0.5 – Updated Draft / PoC decision baseline |
| Pull Request | [PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20) |
| Trạng thái Pull Request | Open – cập nhật commit mới, chờ reviewer |
| Bàn giao ban đầu | 18/12/2026 |
| Cập nhật | 25/12/2026 |
| PMP-40 | Done; PR #24 merged |
| PMP-29 | In Review; PR #33 open |
| PMP-47 | In Review; PR #30 open; 0/500 dữ liệu đủ điều kiện đã xác minh |
| PMP-48 | In Review; PR #32 open; chưa có playbook được duyệt và 0/2.000 dữ liệu đủ điều kiện |
| PMP-49 | In Review; PR #34 open; đề xuất No-Go cho huấn luyện AI |
| 13 quyết định PoC | 13/13 Adopted for PoC |
| Điều kiện deferred | PEN-07, PEN-10, PEN-13, PEN-14, PEN-15 |
| Gate G0 | Conditional Go cho Sign core PoC; AI training No-Go cho đến khi đủ điều kiện |

Thông tin Jira/GitHub được đối chiếu ngày 25/12/2026. Các báo cáo PMP-29, PMP-47, PMP-48 và PMP-49 chưa được coi là nghiệm thu cuối vì Jira/PR tương ứng vẫn đang In Review.

### 14.2. Minh chứng nghiệm thu và phản hồi

- Feedback trên Jira: [PMP-56](https://dinhthanh413.atlassian.net/browse/PMP-56).
- Feedback trên GitHub: [Review PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20#pullrequestreview-6422552184).

Các nội dung chỉnh sửa được tiếp tục cập nhật trên branch và Pull Request hiện tại.

Sau khi hoàn thành chỉnh sửa, người thực hiện gửi lại reviewer để kiểm tra và nghiệm thu.

### 14.3. Biên bản họp và hồ sơ quyết định PoC

Phiên bản v0.5 ghi nhận quyết định trực tiếp của Trưởng nhóm Trần Đình Thành ngày 25/12/2026 đối với phạm vi đồ án/PoC tại Mục 7.4. Đây là hồ sơ quyết định trong tài liệu PMP-56, không phải biên bản một cuộc họp đã diễn ra.

Không tạo biên bản họp giả, không tự ghi tên người tham dự và không ghi nhận giảng viên/chủ doanh nghiệp đã phê duyệt khi chưa có xác nhận thực tế.

Do 13 quyết định đã có phương án trong phạm vi PoC, nhóm có thể tiếp tục thiết kế và triển khai Sign core. Nếu sau này tổ chức cuộc họp với chủ nghiệp vụ hoặc giảng viên để xin xác nhận ngoài phạm vi đồ án, biên bản thực tế sẽ được ghi riêng tại Confluence – 02. Meeting Minutes và liên kết bổ sung sau cuộc họp.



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
- [x] Hoàn thành commit cập nhật phiên bản v0.5.
- [x] Kiểm tra nội dung phiên bản v0.5 trên branch GitHub.
- [ ] Gửi lại sản phẩm bàn giao sau chỉnh sửa trên Jira.
- [ ] Reviewer xác nhận nội dung tài liệu.

### 15.4. Điều kiện xác nhận chính sách và Gate G0

- [x] Xác định Trưởng nhóm là người quyết định baseline PoC trong phạm vi đồ án; phân biệt với thẩm quyền doanh nghiệp/pháp lý.
- [ ] Có biên bản họp xác nhận chính sách thực tế.
- [x] Tích hợp kết quả PMP-40 đã nghiệm thu trong phạm vi E1–E10.
- [ ] Tích hợp kết quả PMP-29 sau khi PR #33 được reviewer nghiệm thu.
- [x] Tích hợp kết quả hiện có của PMP-47/PMP-48 ở mức dữ liệu khả thi; không coi báo cáo In Review là nghiệm thu cuối.
- [x] Tích hợp kết luận hiện có của PMP-49: No-Go cho huấn luyện AI; tiếp tục theo dõi nghiệm thu.
- [ ] Có minh chứng xác nhận cho từng quyết định đủ điều kiện.
- [x] Phân loại 16 PEN thành 11 mục đã xử lý ở PoC và 5 điều kiện deferred.
- [x] Có quyết định Conditional Go cho Sign core PoC; Gate G0 production/legal không được tuyên bố Passed.

### 15.5. Nguyên tắc đánh giá checklist

Các mục được đánh dấu hoàn thành phản ánh nội dung đã được thể hiện trong tài liệu hoặc đã có căn cứ kiểm tra tương ứng.

Những mục chưa hoàn thành về chất lượng tài liệu hoặc kiểm thử kỹ thuật tiếp tục được theo dõi tại task tương ứng; chúng không tự động chặn quyết định PoC đã chốt.

Checklist nghiệm thu chất lượng tài liệu được quản lý độc lập với checklist xác nhận chính sách và Gate G0.

Việc hoàn thành chỉnh sửa tài liệu, tạo commit hoặc được reviewer chấp thuận Pull Request không đồng nghĩa các chính sách nghiệp vụ đã được xác nhận hoặc Gate G0 đã đạt.


## 16. Kết luận

Tài liệu PMP-56 phiên bản v0.5 đã chốt baseline nghiệp vụ cho phạm vi PoC để nhóm chuyển sang Software Design và implementation.

### 16.1. Nội dung đã chốt

- 45 Business Rules được duy trì theo đặc tả nguồn.
- 13/13 DEC đã Adopted for PoC.
- 11/16 mã PEN đã được xử lý ở cấp quyết định PoC.
- 5 mã PEN được chuyển thành điều kiện ngoài phạm vi hoặc điều kiện chuyển giai đoạn.
- Baseline ký ảnh OTP SMS/Email, xác minh, ký tuần tự, thời hạn, cấp lại, thu hồi, chứng cứ, phân quyền, xử lý xung đột và kiến trúc Odoo Community đã được chốt.
- AI-01 và AI-02 được phân loại rõ Conditional Go cho thiết kế/chuẩn bị; No-Go cho huấn luyện khi chưa có dữ liệu đủ điều kiện.

### 16.2. Việc được phép triển khai ngay

Nhóm có thể tiếp tục thiết kế và lập trình luồng Sign cốt lõi theo Mục 7.4 mà không cần chờ thêm một vòng xác nhận cho các quyết định PoC đã chốt. Các task implementation cần có branch, commit, PR, test case và minh chứng runtime tương ứng.

### 16.3. Các điều kiện không được tuyên bố đã hoàn thành

- Chưa có phê duyệt pháp lý hoặc xác nhận của chủ doanh nghiệp bên ngoài.
- Chưa kiểm thử thực tế SMS gateway nếu chưa có kết nối thật.
- Chưa xác nhận giá trị pháp lý của chữ ký.
- Chưa hoàn tất test ACL, concurrency, idempotency và toàn vẹn chứng cứ.
- Chưa có 500 tài liệu AI-01 hoặc 2.000 đối tượng AI-02 đủ điều kiện.
- Chưa có playbook AI-02 được phê duyệt.
- PMP-29, PMP-47, PMP-48 và PMP-49 còn In Review; PMP-32 còn To Do.
- PR #20 chưa được reviewer Approve/Merge tại thời điểm cập nhật.

### 16.4. Kết luận trạng thái

| Nội dung | Trạng thái |
|---|---|
| Phiên bản tài liệu | v0.5 |
| 13 quyết định PoC | 13/13 Adopted for PoC |
| Tỷ lệ chốt quyết định PoC | 100% |
| Sign core PoC | GO – chuyển Software Design/implementation |
| Odoo 19 Community + erp_sign_student | Baseline đã chốt |
| OTP SMS/Email | Chọn cho PoC; kiểm thử từng kênh trước khi tuyên bố hoạt động |
| AI-01 | Conditional Go cho thiết kế; No-Go cho huấn luyện tại thời điểm này |
| AI-02 | Conditional Go cho thiết kế; No-Go cho huấn luyện tại thời điểm này |
| Legal/provider/retention production | Ngoài phạm vi PoC |
| Nghiệm thu tài liệu PMP-56 | Chờ reviewer kiểm tra PR #20 |
| Gate G0 tổng thể | Conditional Go cho Sign core PoC; không phải production/legal Passed |

**Kết luận cuối:** Không còn lý do để giữ toàn bộ công việc Sign core ở trạng thái Pending. Nhóm được phép triển khai theo baseline đã chốt. Những điều kiện còn thiếu được giới hạn đúng phạm vi: kiểm thử kỹ thuật trong các task tương ứng, dữ liệu AI trước khi huấn luyện và xác nhận pháp lý chỉ khi mở rộng ngoài PoC.

## 17. Change Log

| Phiên bản | Ngày | Người phụ trách | Nội dung |
|---|---|---|---|
| v0.1 | 18/12/2026 | Trần Đình Thành | Khởi tạo bản Draft Business Rules Register, Decision Log, ma trận truy vết và danh sách Pending G0. |
| v0.2 | 19/12/2026 | Trần Đình Thành | Cập nhật tài liệu theo feedback lần 1 tại PMP-56 và PR #20. |
| v0.3 | 22/12/2026 | Trần Đình Thành | Cập nhật theo feedback review PR #20; bổ sung trạng thái nhiệm vụ phụ thuộc, chỉ số và checklist. |
| v0.4 | 25/12/2026 | Trần Đình Thành | Bổ sung nguồn FPT.eContract; đề xuất ký ảnh OTP SMS/Email cho PoC; phân biệt ký ảnh OTP với ký số. |
| v0.5 | 25/12/2026 | Trần Đình Thành | Chốt 13/13 quyết định PoC; chọn ký ảnh OTP, xác minh, ký tuần tự, thời hạn, cấp lại, thu hồi, chứng cứ, ACL, concurrency, giới hạn pháp lý, kiến trúc Odoo Community; quyết định No-Go huấn luyện AI-01/02 do chưa đủ dữ liệu; phân loại 16 PEN thành 11 mục đã xử lý trong PoC và 5 điều kiện deferred; cập nhật trạng thái Jira/GitHub và điều kiện chuyển sang Software Design/implementation. |

**Nguyên tắc quản lý phiên bản:** Adopted for PoC là quyết định phạm vi của Trưởng nhóm, không phải phê duyệt pháp lý/doanh nghiệp bên ngoài. Việc tăng phiên bản không chứng minh chức năng đã được lập trình, kiểm thử hoặc Gate G0 production đã Passed.
