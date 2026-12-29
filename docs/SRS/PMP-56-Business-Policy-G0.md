
# PMP-56 – Xác nhận chính sách nghiệp vụ và phạm vi triển khai G0

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Học phần | Công nghệ phần mềm – 122005 |
| Mã nhiệm vụ | PMP-56 |
| Tên nhiệm vụ | SIG-G0 – Xác nhận chính sách nghiệp vụ và phạm vi triển khai |
| Sprint | Sprint 3 (Jira, snapshot 26/12/2026) |
| Người thực hiện | Trần Đình Thành |
| Reviewer | Nguyễn Quốc Tuấn  |
| Ngày lập | 18/12/2026 |
| Ngày cập nhật | 29/12/2026 |
| Phiên bản | v0.7 |
| Trạng thái tài liệu | v0.7 – nhóm đã thống nhất nghiệp vụ ngày 29/12/2026; bản sửa chờ Tuấn review và merge; Jira In Progress tại lúc kiểm tra |
| Trạng thái Gate G0 | Core: Go về chính sách/phạm vi PoC, Software Design Go; implementation theo kế hoạch và điều kiện kỹ thuật sau review/merge; AI training No-Go; G0 tổng thể chưa Passed |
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
- Phê duyệt thay doanh nghiệp thực tế, cấp quyền dữ liệu của bên thứ ba hoặc xác nhận tuân thủ pháp lý ngoài phạm vi đồ án.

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
| SRC-11 | FPT IS (Tập đoàn FPT) – FPT.eContract: Hướng dẫn ký tài liệu | Phương thức ký ảnh có xác thực OTP qua SMS hoặc email; phân biệt với ký số |
| SRC-12 | FPT IS – FPT.eContract: Chính sách xử lý dữ liệu cá nhân, mục 3.2 | Điều kiện sử dụng SMS OTP và Email OTP |
| SRC-13 | Nestlé Việt Nam – FPT.eContract: Xem xét/Ký/Điều phối luồng ký | Tài liệu hướng dẫn thao tác được công bố trên website doanh nghiệp |
| SRC-14 | Odoo – Sign, tài liệu nghiệp vụ 18.0 | Tuyến và vai trò ký, yêu cầu xác thực bổ sung; nguồn gốc FR/MF-01..05 trong SRC-01 |
| SRC-15 | Odoo – Kho Community và Developer Documentation 19.0 | Căn cứ kiểm tra nền tảng, Fit-Gap và ranh giới native/custom; đối chiếu PMP-29/40 |
| SRC-16 | Docusign – AI-Assisted Signing (DOCUSIGN-EXTRACT) | Hành vi trích xuất/tóm tắt thông tin trước ký; SRC-01 mục 13.1 |
| SRC-17 | Docusign – AI-Assisted Review (DOCUSIGN-REVIEW) | Rà soát điều khoản theo playbook; SRC-01 mục 13.2 |
| SRC-18 | Nestlé Việt Nam – Electronic Contract Guideline | Doanh nghiệp công bố dự án eContract, hướng dẫn giao dịch hợp đồng điện tử và ký số với đối tác |

SRC-01 là căn cứ trực tiếp để xây dựng Business Rules Register trong phiên bản v0.1. Đối chiếu bản nguồn chuyển thể ngày 16/12/2026 từ Odoo.zip được cấp cho nhóm, không sao chép tài liệu nguồn riêng lên repo public.

| Nguồn | Đường dẫn trong gói nguồn | SHA-256 |
|---|---|---|
| SRC-01 | `Odoo/Sign/REQUIREMENTS.md` | `8d4c67ab8dafb5f62385b768fa4f2eb9be7f14d68517eeb399818211550f665d` |
| SRC-04 | `Odoo/AI_REQUIREMENTS_STANDARD.md` | `73525acea41a36cb935c1a1c158f695a290ae7d6ef9fb3557619b7208297efa5` |
| SRC-02 | `Odoo/Sign/CUSTOMIZATION.md` | `49cd5e83ac593a8cd127dd9a3fcbe1add835b87235cece6b00c44f28b2d3e3f4` |

Các tài liệu bổ sung và sản phẩm của nhiệm vụ liên quan phải được đối chiếu trước khi cập nhật trạng thái quyết định.

Việc liệt kê tài liệu trong danh mục nguồn không đồng nghĩa toàn bộ tài liệu hoặc kết quả khảo sát đã được nghiệm thu.

### 3.2. Nguồn tham khảo phần mềm

- **SRC-14 – Odoo:** [Odoo Sign 18.0](https://www.odoo.com/documentation/18.0/applications/productivity/sign.html), [bản tiếng Việt](https://www.odoo.com/documentation/18.0/vi/applications/productivity/sign.html). Đối chiếu mục thứ tự ký, vai trò và xác thực bổ sung.
- **SRC-15 – Odoo:** [Odoo Community 19.0](https://github.com/odoo/odoo/tree/19.0), [Odoo 19 Developer Documentation](https://www.odoo.com/documentation/19.0/developer.html). Nguồn kỹ thuật, không thay thế kiểm chứng runtime của nhóm.
- **SRC-16 – Docusign:** [Use Docusign AI-Assisted Signing Features](https://support.docusign.com/s/document-item?bundleId=yca1573855023892&language=en_US&topicId=dvd1751051359819.html) (dẫn chiếu gốc trong SRC-01 mục 13.1 và SRC-05; trang hỗ trợ không đọc được đầy đủ ở lần đối chiếu này). Đối chiếu thêm [bài hướng dẫn của nhân viên Docusign đăng ngày 24/08/2026](https://community.docusign.com/tips-from-docusign-155/trainer-tip-simplify-your-signing-tasks-with-docusign-ai-assisted-signing-features-27609), mô tả khả năng trích xuất/tóm tắt nội dung quan trọng cho người ký.
- **SRC-17 – Docusign:** [Docusign AI-Assisted Review](https://www.docusign.com/products/ai-assisted-review) – tham khảo hành vi so sánh hợp đồng với playbook và gợi ý rà soát.

Nguồn doanh nghiệp trong nước và doanh nghiệp ứng dụng thực tế được trình bày riêng tại Mục 3.4–3.5.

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
| SRC-13 | [Nestlé Việt Nam – FPT.eContract: Xem xét/Ký/Điều phối luồng ký (PDF)](https://www.nestle.com.vn/sites/g/files/pydnoa216/files/2022-07/3-FPT.eContract-Xem-xet-Ky-va-%C4%90ieu-phoi-luong-ky-tai-lieu.pdf) | Tài liệu hướng dẫn thao tác ký, điều phối và các phương thức ký; đối chiếu phần trích dẫn được lập chỉ mục của tài liệu công khai. | Không tải/đọc được toàn bộ PDF trong lần rà soát bổ sung; không coi các màn hình minh họa là toàn bộ quy chế nội bộ hoặc chứng cứ Nestlé chấp nhận ký ảnh + OTP thay cho ký số. |
| SRC-18 | [Nestlé Việt Nam – Hướng dẫn liên quan đến hợp đồng điện tử](https://www.nestle.com.vn/vi/electronic-contract-guideline) | Nestlé công bố triển khai eContract nhằm số hóa ký kết hồ sơ/hợp đồng bằng chữ ký số; hướng dẫn nhà cung cấp/khách hàng và đề cập email thông báo FPT.eContract khi có tài liệu mới, chỉnh sửa, hủy hoặc hoàn thành. | Là bằng chứng công khai về việc triển khai và hướng dẫn giao dịch với đối tác; không chứng minh mọi policy nội bộ, không cấp quyền sử dụng dữ liệu, không xác nhận mô hình ký ảnh + OTP của PoC có giá trị pháp lý tương đương ký số. |

**Ghi nhận trải nghiệm sử dụng:** Người phụ trách PMP-56 cho biết đã từng sử dụng eContract với xác thực OTP qua SMS/Email. Thông tin này được dùng làm đầu vào tham khảo trải nghiệm người dùng và định hướng lựa chọn phương thức PoC; không thay thế tài liệu sản phẩm, xác nhận của chủ nghiệp vụ hoặc đánh giá pháp lý.

**Nguyên tắc đối chiếu:** OTP SMS/Email trong luồng ký ảnh phải được phân biệt với OTP dùng để đăng nhập/xác thực tài khoản và với OTP được sử dụng trong quy trình ký số bằng chứng thư số. Việc một thao tác có OTP không tự động biến chữ ký ảnh thành chữ ký số.

### 3.5. Doanh nghiệp tham chiếu và phạm vi áp dụng (Business Benchmark)

**Đối tượng tham chiếu chính:** đối chiếu sản phẩm FPT.eContract của FPT IS và trường hợp ứng dụng eContract được công bố bởi Nestlé Việt Nam; kết hợp đặc tả gốc của dự án dựa trên Odoo Sign và các chức năng AI của Docusign. Các nguồn này phục vụ phân tích quy trình nghiệp vụ, không phải xác nhận đã khảo sát/phỏng vấn trực tiếp doanh nghiệp.

| Doanh nghiệp / tổ chức | Vai trò đối với PMP-56 | Sản phẩm hoặc trường hợp tham chiếu | Nội dung tham chiếu và phạm vi áp dụng vào thiết kế |
|---|---|---|---|
| **FPT IS – Công ty TNHH FPT IS (Tập đoàn FPT)** | Nhà cung cấp giải pháp hợp đồng điện tử tại Việt Nam; benchmark chính cho phương thức ký | FPT.eContract (SRC-11, SRC-12) | Luồng ký qua liên kết/tài khoản, phân biệt ký ảnh có OTP SMS/email và các phương thức ký số. Tham khảo cách tổ chức xác minh, kênh nhận OTP và lựa chọn phương thức ký; không tích hợp FPT hoặc sao chép policy dịch vụ vào PoC. |
| **Nestlé Việt Nam** | Doanh nghiệp công bố ứng dụng hợp đồng điện tử trong thực tế | Dự án eContract, bộ hướng dẫn FPT.eContract cho người dùng/đối tác (SRC-13, SRC-18) | Tham khảo việc số hóa ký hồ sơ hợp đồng, thông báo cho đối tác và điều phối xử lý nội bộ/ngoài. Nestlé công bố ký kết bằng chữ ký số; PoC ký ảnh có OTP của nhóm là phương án riêng, không khẳng định Nestlé dùng hoặc phê duyệt phương án này. |
| **Odoo** | Nhà phát triển nền tảng ERP và nguồn đặc tả hành vi nghiệp vụ | Odoo Sign 18.0; Odoo Community và tài liệu developer 19.0 (SRC-14, SRC-15) | Tham khảo vai trò, tuyến ký, thứ tự nhận đề nghị ký và xác thực bổ sung; đối chiếu kiến trúc native/custom trên Community. Không đồng nhất tính năng sản phẩm Sign với chức năng có sẵn của Community. |
| **Docusign** | Nhà cung cấp giải pháp quản lý thỏa thuận; benchmark cho AI | eSignature/IAM – AI-Assisted Signing và AI-Assisted Review (SRC-16, SRC-17) | AI-01: trích/tóm tắt nội dung quan trọng trước ký. AI-02: so sánh điều khoản với playbook. Chỉ tham khảo hành vi; không dùng API/model thương mại thay cho yêu cầu AI nội bộ của đồ án. |

**Truy vết benchmark tới các quyết định nghiệp vụ và flow:** các mã dưới đây viết rút gọn theo SIG-G0-DEC, SIG-MF và SIG-FR. Căn cứ chính cho yêu cầu của nhóm vẫn là SRC-01; benchmark là chứng cứ hỗ trợ, không thay thế yêu cầu hoặc phê duyệt chính sách.

| Quyết định | Flow/yêu cầu liên quan | Nguồn benchmark | Nội dung được nguồn hỗ trợ / nội dung do nhóm lựa chọn |
|---|---|---|---|
| DEC-01, DEC-02 | MF-02, MF-03; FR-02, FR-03 | FPT IS (SRC-11/12), Nestlé (SRC-13/18), Odoo (SRC-14) | Có các hình thức xác thực/ký khác nhau. Bắt buộc OTP ở hành động ký của cả nội bộ và ngoài; OTP 5 phút, 5 lần thử, gửi lại sau 60 giây là baseline đề xuất riêng, không gán cho FPT/Nestlé/Odoo. |
| DEC-03 | MF-01, MF-03, MF-04 | Odoo (SRC-14); Nestlé (SRC-13) | Có tuyến, vai trò và thứ tự ký; nhóm chọn chỉ ký tuần tự trong PoC. |
| DEC-04, DEC-05, DEC-06 | MF-01, MF-02, MF-05 | Nestlé (SRC-18); FPT IS (SRC-11) | Minh họa gửi liên kết và thông báo thay đổi/hủy/hoàn thành. Lời mời 7 ngày, hồ sơ 30 ngày, cấp lại token, gia hạn, version và điều kiện thu hồi/từ chối là chính sách đề xuất của nhóm từ đặc tả, chưa được nguồn doanh nghiệp xác nhận. |
| DEC-07, DEC-09 | MF-03, MF-04, MF-05; CORE-03/04/05 | SRC-01, SRC-15 và kết quả Fit-Gap | Append-only audit, SHA-256, first-valid-commit, idempotency và xử lý cạnh tranh là yêu cầu/thiết kế kỹ thuật riêng; không tuyên bố doanh nghiệp benchmark thực hiện đúng cơ chế này. |
| DEC-08 | MF-01..07 | Odoo (SRC-14), FPT IS (SRC-11) | Nguồn hỗ trợ khái niệm vai trò và luồng nội bộ/ngoài; ma trận bốn vai trò, quyền cấp bản ghi/công ty và mặc định từ chối là chính sách riêng của nhóm. |
| DEC-10 | FR-03, MF-03 | FPT IS (SRC-11/12), Nestlé (SRC-18) | Phân biệt phương thức ký ảnh với ký số/chứng thư. Không tích hợp nhà cung cấp ký số và không kết luận hiệu lực pháp lý trong PoC. |
| DEC-11 | FR/MF-01..05 | Odoo (SRC-14/15), PMP-29/40 | Nguồn nghiệp vụ 18.0 và nền tảng 19.0; các khoảng trống phải custom/kiểm chứng runtime. |
| DEC-12 | FR-06, MF-06; AI-01 | Docusign (SRC-16) | Tham khảo trích xuất/tóm tắt trước ký; schema, sàn dữ liệu, đánh giá và No-Go training hiện tại là điều kiện của dự án. |
| DEC-13 | FR-07, MF-07; AI-02 | Docusign (SRC-17) | Tham khảo review theo playbook; playbook, nhãn, sàn dữ liệu và cơ chế human review là phạm vi đề xuất của dự án. |

**Giới hạn minh chứng và hiệu lực:** rà soát bổ sung ngày 26/12/2026 dựa trên đặc tả nguồn và tài liệu công khai/đoạn được lập chỉ mục; không có hồ sơ khảo sát nội bộ, phỏng vấn, thỏa thuận hợp tác hoặc xác nhận chủ nghiệp vụ của các doanh nghiệp trên. Không suy diễn các ngưỡng định lượng hoặc quyền triển khai từ tài liệu hướng dẫn. Nhóm tự phân tích, lựa chọn và phê duyệt chính sách PoC trong thẩm quyền đồ án; doanh nghiệp là nguồn tham chiếu, không phải bên đặt hàng hay chủ thể phải ký duyệt chính sách nội bộ. Không suy rộng sang production, dữ liệu thực hoặc hiệu lực pháp lý.

## 4. Quy ước quản lý quy tắc và quyết định

### 4.1. Business Rule

Business Rule là quy tắc hoặc ràng buộc chi phối cách hệ thống thực hiện nghiệp vụ.

Ví dụ: chỉ người đúng lượt và đủ mức xác minh mới được thực hiện quyết định ký.

Business Rule xác định điều kiện phải tuân thủ, không nhất thiết quy định toàn bộ cách hiện thực kỹ thuật.

### 4.2. Business Policy

Business Policy là chính sách cụ thể được chủ thể có thẩm quyền trong phạm vi tương ứng xác nhận. Với PoC đồ án tự chủ, nhóm thống nhất và Trưởng nhóm chốt chính sách; với hệ thống doanh nghiệp thực tế, thẩm quyền thuộc chủ nghiệp vụ phù hợp.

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
| Specified | Quy tắc có căn cứ trong tài liệu nguồn; không đồng nghĩa chính sách đã xác nhận hoặc test Pass |
| Derived | Quy tắc phân rã/suy ra từ yêu cầu nguồn; cần review về tính phù hợp |
| Adopted for PoC | Trạng thái lịch sử v0.1–v0.6: phương án được Trưởng nhóm chọn cho PoC |
| Approved for PoC | Nhóm đồng thuận về chính sách/phạm vi đồ án và Trưởng nhóm ghi nhận quyết định; không phải approval PR, nghiệm thu kỹ thuật hoặc xác nhận pháp lý |
| Proposed | Phương án do nhóm đề xuất, chưa được phê duyệt |
| Pending | Chưa đủ căn cứ hoặc chưa có quyết định chính thức |
| Confirmed | Xác nhận riêng bởi chủ thể có thẩm quyền, có minh chứng và phạm vi rõ; không dùng để giả định doanh nghiệp/giảng viên đã duyệt PoC |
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
| SIG-G0-BRR-17 | Khi chưa rõ kết quả giao dịch, hồ sơ phải chờ xác minh, không tự coi thành công hoặc ký lại mù; nhánh nhà cung cấp ký số chỉ áp dụng nếu được mở rộng ngoài PoC. | SRC-01, mục 6/MF-03, mục 7 | UR-03 / FR-03 / MF-03 | Specified | DEC-10 |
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
| SIG-G0-BRR-25 | Từ chối, hết hạn hoặc thu hồi phải ghi nhận lý do, tác nhân và trạng thái liên quan; không mở lượt mới sau khi hồ sơ ở trạng thái terminal. | SRC-01, mục 4, 6/MF-05 | UR-05 / FR-05 / MF-05 | Specified | DEC-06 |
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
| SIG-G0-BRR-44 | Thiếu dữ liệu đủ điều kiện phải dừng G0 của chức năng AI tương ứng, không huấn luyện và không dựng dữ liệu test ngẫu nhiên để đạt số lượng. | SRC-01, AI-01/02-RQ-03 | UR-06, UR-07 / FR-06, FR-07 / MF-06, MF-07 | Specified | DEC-12, DEC-13 |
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

45/45 quy tắc được ghi nhận Specified từ Draft v0.1, duy trì đến v0.6 và tiếp tục bảo toàn tại v0.7. Chính sách áp dụng cho PoC được nhóm thống nhất tại Mục 7; Specified không đồng nghĩa đã hiện thực hoặc kiểm thử.
## 6. Phân tích các chính sách nghiệp vụ cần xác nhận

### 6.1. Phương thức ký – SIG-G0-DEC-01

#### Căn cứ

- SRC-01, mục 1, mục 5, mục 9 và mục 11.
- SRC-11 – FPT.eContract, hướng dẫn ký tài liệu.
- SRC-12 – FPT.eContract, điều kiện sử dụng SMS OTP và Email OTP.
- SRC-13, SRC-18 – Nestlé Việt Nam, hướng dẫn thao tác và công bố triển khai eContract bằng chữ ký số; đối chiếu phạm vi benchmark tại Mục 3.5.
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

#### Quyết định PoC và điều kiện áp dụng (DEC-01)

Chọn ký ảnh có OTP qua SMS **hoặc** Email cho cả người ký nội bộ và bên ngoài. Đăng nhập Odoo là bước xác thực tài khoản, không thay thế OTP xác nhận hành động ký. Kênh được chọn theo thông tin liên hệ đã được xác minh; không tự chuyển kênh.

1. Kiểm tra quyền, đúng lượt, đúng hồ sơ/phiên bản và trường bắt buộc trước khi tạo/kiểm tra OTP.
2. OTP gắn với người ký, hồ sơ, phiên bản, hành động ký và kênh đã chọn; chỉ dùng một lần. Thời hạn, giới hạn thử và gửi lại theo DEC-02.
3. Chỉ ghi nhận giao dịch khi xác minh thành công; không lưu OTP rõ, token hay secret trong log hoặc chứng cứ.
4. Hiển thị đúng loại ký ảnh và mức xác minh; không tuyên bố chữ ký số, chứng thư hoặc giá trị pháp lý.
5. SMS và Email được kiểm thử riêng. Chỉ demo Email OTP khi đã kiểm thử thực tế thành công và có minh chứng; SMS chỉ demo thật sau khi gateway SMS được kiểm thử thành công. Mock chỉ phục vụ test hợp đồng, không chứng minh kênh nào hoạt động.

**Thiết kế chi tiết/kiểm chứng còn mở:** phương thức và tham số PoC đã được nhóm chốt; trước demo/kiểm thử nghiệm thu cần kiểm chứng nhà cung cấp SMS, cấu hình email, giới hạn gửi và kết quả test từng kênh ở task triển khai. Chữ ký số và chứng thư số ngoài phạm vi PoC.

**Trạng thái:** Approved for PoC theo quyết định nhóm tại §7.3–7.4; việc triển khai và kiểm chứng kỹ thuật theo các nhiệm vụ tương ứng.


### 6.2. Mức xác minh người ký – SIG-G0-DEC-02

#### Căn cứ

- SRC-01, mục 3, SIG-MF-01, SIG-MF-02 và SIG-MF-03.
- SRC-11, SRC-12 (FPT IS) và SRC-14 (Odoo): tham khảo cơ chế xác thực; ngưỡng OTP do nhóm đề xuất, không lấy làm policy doanh nghiệp.
- SIG-AC-02.
- SIG-RQ-CORE-02.

#### Vấn đề cần xác nhận

Hệ thống phải bảo đảm người thực hiện quyết định ký là người có quyền trong hồ sơ và đáp ứng mức xác minh đã được quy định.

Các phương án xác minh có thể xem xét:

- Tài khoản nội bộ đã xác thực.
- Liên kết mời có thời hạn kết hợp xác minh danh tính.
- Mã xác minh một lần.
- Cơ chế xác minh do nhà cung cấp ký hỗ trợ.

#### Quyết định PoC và điều kiện áp dụng (DEC-02)

- Nội bộ: đăng nhập Odoo, kiểm tra ACL/record rules theo hồ sơ và đúng lượt. Khi thực hiện hành động Đồng ý/ký ảnh, vẫn phải xác minh OTP theo DEC-01; phiên đăng nhập không thay OTP.
- Bên ngoài: liên kết mời có thời hạn gắn đúng hồ sơ, phiên bản và người ký; xác minh OTP theo kênh được khai báo trước khi cấp thao tác đúng lượt. Biết URL không đủ để ký.
- OTP mặc định thiết kế: 5 phút, tối đa 5 lần nhập sai, gửi lại cách nhau ít nhất 60 giây; mã cũ mất hiệu lực khi cấp mã mới, dùng một lần, mọi thông số cấu hình được; giá trị mặc định là baseline nhóm, cần kiểm thử và quản lý thay đổi.
- Với quyết định từ chối: vẫn kiểm tra đúng người, đúng lượt, quyền và mức xác minh định danh tương ứng; không bắt nhập trường ký ảnh. Luồng OTP riêng cho từ chối (nếu yêu cầu thêm ngoài mức xác minh đã có) cần nhóm chốt thiết kế chi tiết nếu phát sinh yêu cầu, không suy từ OTP ký ảnh.
- Không lưu secret; xác minh thất bại, token hết hạn/đã dùng/bị thu hồi hoặc vượt giới hạn không cấp quyền. OTP không thay thế KYC/xác minh danh tính pháp lý.

**Thiết kế chi tiết/kiểm chứng còn mở:** quy trình xác nhận thông tin liên hệ, chính sách reset/khóa chi tiết, giới hạn theo tài khoản và test chống replay/brute force.

**Trạng thái:** Approved for PoC theo quyết định nhóm tại §7.3–7.4; việc triển khai và kiểm chứng kỹ thuật theo các nhiệm vụ tương ứng.


### 6.3. Thứ tự ký và ký song song – SIG-G0-DEC-03

#### Căn cứ

- SRC-01, mục 4, SIG-MF-01, SIG-MF-03 và SIG-MF-04.
- SRC-14 (Odoo Sign 18.0, thứ tự ký) và SRC-13 (tài liệu điều phối của Nestlé Việt Nam).
- SIG-AC-04.
- SIG-RQ-CORE-01 và SIG-RQ-CORE-04.

#### Vấn đề cần xác nhận

Tuyến ký có thể gồm nhiều người ký với vai trò và thứ tự khác nhau.

Các hình thức cần xem xét:

- Ký tuần tự: lượt tiếp theo chỉ được mở khi lượt trước đáp ứng điều kiện.
- Ký song song: nhiều lượt được mở trong cùng một nhóm.
- Ký kết hợp: tuyến gồm các nhóm tuần tự, trong mỗi nhóm có thể có nhiều lượt song song.

#### Quyết định PoC và điều kiện áp dụng (DEC-03)

PoC chỉ chọn ký tuần tự. Mỗi lượt bắt buộc chỉ mở sau khi lượt trước hoàn tất hợp lệ; không bỏ qua người ký bắt buộc. Từ chối một lượt bắt buộc kết thúc hồ sơ theo DEC-06. Chỉ complete khi đủ lượt và chứng cứ theo CORE-04.

Ví dụ áp dụng: A → B → C → Hoàn tất. Phương án nhóm ký song song B/C hoặc tuyến kết hợp là phương án tham khảo lịch sử, không nằm trong thiết kế baseline.

**Thiết kế chi tiết/kiểm chứng còn mở:** nhóm đã chốt ký tuần tự; kiểm tra thứ tự và chính sách người ký khi thiết kế/kiểm thử; ký song song/kết hợp và thay đổi tuyến đã phát hành ngoài baseline. Mọi thay đổi nội dung đã gửi phải theo DEC-05.

**Trạng thái:** Approved for PoC theo quyết định nhóm tại §7.3–7.4; việc triển khai và kiểm chứng kỹ thuật theo các nhiệm vụ tương ứng.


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

#### Quyết định PoC và điều kiện áp dụng (DEC-04)

- Hạn lời mời mặc định 7 ngày; hạn hồ sơ mặc định 30 ngày từ lúc phát hành. OTP có thời hạn riêng 5 phút theo DEC-02; hết hạn OTP không đồng nghĩa hồ sơ hết hạn.
- Chủ hồ sơ hoặc Manager được phân quyền có thể gia hạn trước khi hết hạn hồ sơ; kiểm tra quyền, trạng thái và ghi audit. Lời mời không được có hiệu lực vượt hạn hồ sơ.
- Lời mời hết hạn nhưng hồ sơ còn hiệu lực: cấp lại theo DEC-05; hồ sơ hết hạn chuyển Expired, chặn các lượt còn lại, giữ lịch sử. Không tự hồi sinh hồ sơ terminal.
- Các giá trị mặc định có thể cấu hình và là baseline PoC đã chốt; thay đổi giá trị qua quy trình quản lý thay đổi của nhóm.

**Thiết kế chi tiết/kiểm chứng còn mở:** mức tối đa, chính sách nhắc hạn và thiết kế cron/timezone; kiểm thử các mốc hết hạn cạnh tranh với ký/thu hồi.

**Trạng thái:** Approved for PoC theo quyết định nhóm tại §7.3–7.4; việc triển khai và kiểm chứng kỹ thuật theo các nhiệm vụ tương ứng.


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

#### Quyết định PoC và điều kiện áp dụng (DEC-05)

- Cấp lại lời mời khi hồ sơ còn hiệu lực theo quyền Requester/Manager (DEC-08), giữ nguyên hồ sơ, phiên bản, người ký và lượt ký; token cũ bị vô hiệu khi token mới được cấp, lưu audit; không nhân đôi người ký hoặc quyết định.
- Nội dung/file gốc thay đổi sau phát hành: tạo hồ sơ/phiên bản mới có liên kết bản gốc, tuyến ký mới và lời mời mới; không chuyển chữ ký/chứng cứ áp dụng sang phiên bản mới. Hồ sơ cũ kết thúc theo DEC-06 khi cần và không xóa lịch sử.
- Token đã tiêu thụ, bị thu hồi hoặc quá hạn không dùng để ký; kết quả của retry cùng giao dịch được xử lý theo DEC-09.

**Thiết kế chi tiết/kiểm chứng còn mở:** giới hạn gửi lại lời mời và cách triển khai token/transaction; không nhầm với khoảng cách gửi lại OTP tại DEC-02.

**Trạng thái:** Approved for PoC theo quyết định nhóm tại §7.3–7.4; việc triển khai và kiểm chứng kỹ thuật theo các nhiệm vụ tương ứng.


### 6.6. Thu hồi hồ sơ – SIG-G0-DEC-06

#### Căn cứ

- SRC-01, mục 4, SIG-MF-05.
- SRC-18 (Nestlé Việt Nam) minh họa thông báo hủy/hoàn thành tài liệu; điều kiện và quyền thu hồi của nhóm là baseline riêng.
- SIG-AC-05.
- SIG-RQ-CORE-05.

#### Vấn đề cần xác nhận

Hệ thống cần xác định người có quyền yêu cầu thu hồi, điều kiện thu hồi và trường hợp phải được phê duyệt.

Thu hồi không được xóa lịch sử hoặc làm mất các quyết định đã xảy ra.

#### Quyết định PoC và điều kiện áp dụng (DEC-06)

| Trạng thái hồ sơ | Quy tắc hủy/thu hồi/từ chối thiết kế |
|---|---|
| Draft | Requester sở hữu hoặc Manager có quyền hủy nháp với lý do; lưu audit. |
| Waiting/Sent | Requester sở hữu hoặc Manager có quyền thu hồi với lý do; chặn lượt chưa hoàn thành, vô hiệu lời mời còn hiệu lực, thông báo người liên quan. |
| Signing (đang ký, có thể đã có lượt ký) | Cho phép thu hồi trước khi Completed theo cùng quyền và lý do; giữ nguyên tất cả quyết định/chứng cứ đã commit, chặn lượt sau. Áp dụng DEC-09 cho race. |
| Rejected | Người ký đúng lượt từ chối có lý do; hồ sơ chuyển Rejected (terminal), chặn mọi lượt còn lại, giữ lịch sử; không gọi là Revoked. Không yêu cầu trường ký ảnh đối với từ chối. |
| Expired | Khi hạn hồ sơ đến, chuyển Expired (terminal), ghi nguyên nhân, thời điểm, tác nhân hệ thống; chặn lượt còn lại. |
| Revoked/Cancelled | Terminal; vô hiệu token, không mở lại; tạo hồ sơ mới nếu hợp lệ và có liên kết bản gốc. |
| Completed | Không thu hồi để sửa/xóa lịch sử; thay đổi tạo hồ sơ mới. |

Tên trạng thái chuẩn hóa ở bảng là trạng thái **nghiệp vụ**, không khẳng định Odoo đã có field/state tương ứng; map sang state thực ở thiết kế. Không có bước phê duyệt thu hồi bổ sung bắt buộc trong baseline PoC. Nhóm chốt quyền, lý do và quy trình theo DEC-06/08; thiết kế chi tiết và kiểm chứng ở các task tương ứng. Độ dài/danh mục lý do từ chối cần chốt; không tự đặt tham số. Giao dịch cạnh tranh được phân xử theo DEC-09; chứng cứ append-only theo DEC-07.

**Ngoài phạm vi:** phê duyệt thu hồi nhiều cấp, đảo ngược ký đã hoàn tất, xử lý pháp lý sau ký. Test runtime cần kiểm tra cả thu hồi trước ký, đang ký một phần, từ chối, hết hạn và thu hồi đồng thời.

**Trạng thái:** Approved for PoC theo quyết định nhóm tại §7.3–7.4; việc triển khai và kiểm chứng kỹ thuật theo các nhiệm vụ tương ứng.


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

#### Quyết định PoC và điều kiện áp dụng (DEC-07)

Bộ chứng cứ theo hồ sơ/phiên bản, append-only ở tầng nghiệp vụ: actor/role, loại sự kiện, trạng thái trước/sau, lý do, UTC, version, SHA-256 file nguồn và kết quả nếu có, phương thức/kết quả xác minh OTP, liên kết quyết định và file kết quả. Không lưu OTP dạng rõ, token/secret. Kiểm tra hash phục vụ toàn vẹn không tự chứng minh giá trị pháp lý.

Requester/Manager chỉ tải hoặc xuất trong phạm vi được cấp quyền; Signer chỉ xem tài liệu/lượt và phần chứng cứ được phép; quyền cụ thể theo DEC-08 và ma trận quyền PoC. Administrator không có quyền sửa/xóa chứng cứ nghiệp vụ mặc định. Dùng dữ liệu demo/tổng hợp hoặc đủ quyền, không đẩy hợp đồng thật lên repo public. Lưu trong phạm vi đồ án và dọn dữ liệu theo quy trình bàn giao; retention pháp lý dài hạn nằm ngoài phạm vi PoC.

**Thiết kế chi tiết/kiểm chứng còn mở:** định dạng xuất, mức hiển thị theo vai trò, sao lưu/khôi phục, retention thực tế; kiểm chứng append-only, ACL và hash trong các task tương ứng.

**Trạng thái:** Approved for PoC theo quyết định nhóm tại §7.3–7.4; việc triển khai và kiểm chứng kỹ thuật theo các nhiệm vụ tương ứng.


### 6.8. Phân quyền và truy cập – SIG-G0-DEC-08

#### Căn cứ

- SRC-01, mục 3, mục 8.
- SRC-14 (Odoo, vai trò ký) và SRC-11 (FPT IS, luồng truy cập); ma trận quyền do nhóm thiết kế.
- SIG-MF-01 đến SIG-MF-07.

#### Các tác nhân theo tài liệu nguồn

| Tác nhân | Trách nhiệm |
|---|---|
| Người khởi tạo | Chuẩn bị hồ sơ và mời người ký theo quyền |
| Người ký/Người duyệt | Kiểm tra và quyết định trên đúng phiên bản |
| Quản lý hồ sơ | Theo dõi, thu hồi và lưu chứng cứ theo chính sách |

#### Ma trận phân quyền baseline thiết kế (DEC-08)

| Thao tác | Requester | Signer | Manager | Administrator |
|---|---|---|---|---|
| Tạo/chỉnh Draft | Hồ sơ do mình tạo | Không (trừ vai trò Requester riêng) | Trong phạm vi được phân công | Không mặc định |
| Phát hành/gia hạn/cấp lại | Hồ sơ sở hữu đủ điều kiện | Không | Trong phạm vi công ty/được phân công | Không mặc định |
| Xem tài liệu | Hồ sơ mình tạo, có quyền nguồn | Lượt được giao và đúng phiên bản | Phạm vi công ty/được phân công, có quyền nguồn | Không mặc định; cần quyền nghiệp vụ riêng |
| Đồng ý/ký hoặc từ chối | Chỉ khi đồng thời là Signer đúng lượt, đủ xác minh | Đúng lượt, quyền và xác minh; OTP theo DEC-01/02 | Chỉ khi được giao lượt riêng | Không ký thay/bypass |
| Hủy/thu hồi | Hồ sơ mình tạo, chưa hoàn tất, lý do | Không; được từ chối lượt của mình | Hồ sơ thuộc phạm vi quản lý, chưa hoàn tất, lý do | Không mặc định |
| Tải/xuất chứng cứ | Hồ sơ sở hữu trong phạm vi được phép | Chỉ phần chứng cứ được phép cho lượt của mình; không export toàn bộ mặc định | Hồ sơ thuộc phạm vi quản lý và quyền xuất | Không mặc định |
| Yêu cầu AI | Có quyền nguồn và quyền yêu cầu | Có quyền nguồn và thao tác được cấp | Trong phạm vi quản lý, có quyền nguồn | Chỉ cấu hình kỹ thuật, không mặc định đọc nguồn |
| Xem/sửa/accept đề nghị AI | Người review được ủy quyền; recheck ACL/version/validator | Chỉ xem khi được phép; accept chỉ khi được ủy quyền riêng | Người review được ủy quyền trong phạm vi quản lý | Không mặc định accept |
| Quản trị cấu hình hệ thống | Không | Không | Không mặc định | Có quyền cấu hình kỹ thuật; không bypass policy nghiệp vụ |

Ma trận là quyền tối đa đề xuất cho thiết kế, **không phải ACL đã triển khai**. Default deny; kết hợp role không bỏ điều kiện đúng lượt/phiên bản/công ty. Tất cả URL trực tiếp, RPC/API, tải file, export, tác vụ nền, yêu cầu AI và apply kết quả phải kiểm tra server-side; không dựa vào ẩn nút. Khi quyền hoặc phiên bản thay đổi, kết quả AI hết hiệu lực.

**Điều kiện triển khai kỹ thuật:** áp dụng phạm vi role/ủy quyền đã chốt (đặc biệt quyền chứng cứ/AI và người ký ngoài); làm rõ quyền chi tiết trong thiết kế; PMP-54/55 làm rõ NFR và tích hợp; kiểm thử ordinary user, cross-company, trực tiếp URL/RPC, export, quyền tác vụ nền và quyền bị thu hồi ở task triển khai.

**Trạng thái:** Approved for PoC; ma trận quyền là baseline nhóm, chưa xác nhận ACL thực tế.

### 6.9. Xung đột ký và thu hồi – SIG-G0-DEC-09

#### Căn cứ

- SRC-01, mục 4, mục 8.
- SIG-RQ-CORE-03 và SIG-RQ-CORE-05.

#### Vấn đề cần xác nhận

Có thể xảy ra tình huống người ký gửi quyết định trong khi người quản lý thực hiện thu hồi hồ sơ.

Nếu hai thao tác được xử lý độc lập mà không kiểm tra trạng thái, hệ thống có thể phát sinh dữ liệu mâu thuẫn.

#### Quyết định PoC và điều kiện áp dụng (DEC-09)

Giao dịch hợp lệ **commit đầu tiên** chi phối trạng thái; giao dịch cạnh tranh phải kiểm tra lại quyền, trạng thái, version và tính hợp lệ trước khi commit. Nếu ký commit trước nhưng chưa đủ tuyến, thu hồi hợp lệ tiếp theo vẫn được phép theo DEC-06, giữ dấu vết lượt đã ký; nếu đã Completed, không thu hồi lịch sử. Nếu thu hồi/từ chối/hết hạn commit trước, chặn thao tác ký sau.

| Tình huống | Kết quả mong đợi (chưa chạy test) |
|---|---|
| Thu hồi/từ chối/hết hạn commit trước | Không ghi quyết định ký mới; trả lỗi trạng thái có thể truy vết. |
| Ký hợp lệ commit trước, còn lượt bắt buộc | Giữ lượt đã ký; xử lý thu hồi tiếp theo nếu trạng thái/quyền hợp lệ. |
| Lượt cuối cùng commit và hoàn tất trước | Giữ Completed và bộ chứng cứ; chặn thu hồi lịch sử. |
| Cùng idempotency key, cùng payload | Trả kết quả trước đó; không lặp hiệu ứng. |
| Cùng key, payload khác | Từ chối conflict; không ghi đè quyết định. |
| Callback đến muộn hoặc lặp | Đối chiếu đúng nguồn/version/event, audit; không áp cho hồ sơ terminal hoặc hồ sơ thay thế. |

Thiết kế transaction nguyên tử, khóa bản ghi/version check, unique key/idempotency và audit. Cơ chế kỹ thuật phải được review, kiểm thử race/rollback trong nhiệm vụ triển khai theo kế hoạch. Kênh nhà cung cấp chữ ký số ngoài PoC, callback nội bộ vẫn theo nguyên tắc chống trùng.

**Thiết kế chi tiết/kiểm chứng còn mở:** giới hạn retry/đối soát, quyền xử lý bất định và kết quả test concurrency; không tuyên bố Pass.

**Trạng thái:** Approved for PoC theo quyết định nhóm tại §7.3–7.4; việc triển khai và kiểm chứng kỹ thuật theo các nhiệm vụ tương ứng.


### 6.10. Giới hạn pháp lý và nhà cung cấp – SIG-G0-DEC-10

#### Căn cứ

- SRC-01, mục 1, mục 5, mục 9 và mục 11.
- SRC-11/12 (FPT IS) và SRC-18 (Nestlé Việt Nam): phân biệt các phương thức, không dùng làm kết luận pháp lý.

#### Phân biệt phạm vi

| Khái niệm | Phạm vi |
|---|---|
| Quy trình review/tuyến ký | Điều phối người tham gia, xác nhận, trạng thái và lịch sử xử lý |
| Ký điện tử | Phương thức điện tử thể hiện quyết định ký theo cơ chế và điều kiện áp dụng |
| Chữ ký số | Cơ chế chữ ký dựa trên kỹ thuật mật mã và các điều kiện chứng thực tương ứng |
| Chứng cứ nghiệp vụ | Dữ liệu hỗ trợ truy vết người thao tác, tài liệu và quyết định |

Việc có checksum, audit trail hoặc ảnh chữ ký không tự chứng minh rằng hệ thống đáp ứng đầy đủ điều kiện pháp lý của chữ ký số.

#### Quyết định PoC và điều kiện áp dụng (DEC-10)

Chỉ thiết kế và sau khi được xác nhận mới kiểm chứng quy trình review/tuyến ký bằng ảnh chữ ký có OTP; không đưa nhà cung cấp chữ ký số bên ngoài vào baseline PoC. OTP, hash và audit không phải xác nhận chứng thư hoặc giá trị pháp lý. SMS gateway/email (nếu sử dụng) là kênh gửi OTP, không phải nhà cung cấp chữ ký số.

**Ngoài phạm vi:** hiệu lực pháp lý, hồ sơ thực có hệ quả pháp lý, chứng thư/CA, nhà cung cấp ký số, hợp đồng API và retention pháp lý. Bất kỳ mở rộng nào phải có phạm vi và xác nhận riêng; không thực hiện trong PMP-56.

**Trạng thái:** Approved for PoC theo quyết định nhóm tại §7.3–7.4; việc triển khai và kiểm chứng kỹ thuật theo các nhiệm vụ tương ứng.


### 6.11. Giới hạn Odoo Community – SIG-G0-DEC-11

#### Căn cứ

- SRC-01, phần mở đầu, mục 11 và mục 14.
- SRC-14/15 – Odoo, phân biệt nguồn hành vi Sign 18.0 với kho Community và tài liệu kỹ thuật 19.0.
- Kết quả khảo sát PMP-29 và PMP-40 cần được bổ sung.

Theo REQUIREMENTS.md, module sign không có trong kho Community public đã được kiểm tra tại thời điểm lập đặc tả.

Add-on custom được đề xuất là erp_sign_student, với dependencies public đã được xác minh trong tài liệu nguồn là base và mail.

Thông tin trên là kết quả được ghi nhận trong tài liệu nguồn, chưa phải kết quả kiểm chứng runtime của nhóm tại PMP-56.

#### Phân loại phạm vi theo PMP-40 và baseline thiết kế (DEC-11)

| Thành phần | Phân loại | Căn cứ / giới hạn |
|---|---|---|
| ORM, user/group, ACL/record rules | Native framework + custom authorization | E6 thử trên crm.tag, chưa có ACL Sign; E10 chỉ SQL rollback, chưa kiểm ORM race. |
| Attachment, mail framework | Native + custom | E4 xác minh SHA-1; SHA-256 phải custom; E5 tracking một phần. |
| ReportLab/PDF | Native library đã quan sát | E3 kiểm tra ReportLab; thư viện khác chưa kiểm. |
| Hồ sơ, tuyến, lượt, lời mời, OTP, workflow, chứng cứ | Custom dự kiến `erp_sign_student` | Chọn Odoo Community, dependency baseline `base, mail`; chưa có kết quả install/runtime addon. |
| OCA `sign_oca` | Khảo sát tham khảo, không chọn dependency | E7/E9 cài và tạo Draft một phần; AGPL-3, portal, chưa test luồng ký đầy đủ. |
| Scheduled Actions | Native framework + custom | E8 chỉ quan sát danh sách, chưa kiểm chạy/retry. |
| Documents | Gap/Pending khả năng tích hợp | Instance PMP-40 không có module; thiết kế lưu file mới qua `ir.attachment` làm phương án tạm, không tuyên bố tích hợp Documents đã đạt. |
| Employees/Sales/Purchase | Native kết hợp Custom, hợp đồng tích hợp cần xác nhận | PMP-55 xác định khả năng module, contract và minh chứng; không tạo shadow record. |
| Nhà cung cấp chữ ký số | Ngoài PoC | DEC-10; không nhầm SMS gateway/email. |
| AI-01 / AI-02 | Model tự huấn luyện, local-only, Custom | Thiết kế có điều kiện; No-Go train, G0 AI chưa đạt. |

#### Hợp đồng tích hợp cần bảo toàn (SRC-01 mục 7)

| Hệ thống nguồn/đích | Trao đổi thiết kế | Trạng thái và điều kiện nghiệm thu |
|---|---|---|
| Documents | Tham chiếu file/version/hash nguồn; lưu file kết quả mới | Gap/Pending; không đánh dấu success bằng mock. `ir.attachment` là phương án lưu nội bộ, không thay thế AC tích hợp thực tế. |
| Employees / Sales / Purchase | Nhận hồ sơ theo mã nguồn, gửi trạng thái/kết quả theo request/event ID và version | Phạm vi/khả năng module, chủ dữ liệu, quyền, mapping, error contract và đối soát do PMP-55 xác nhận trước implementation. |
| AI nội bộ | Request snapshot/version/control, response đề nghị có source/confidence, quyền và human review | Không phụ thuộc AI để hoàn tất core; model lỗi/timeout → failed/abstained, nguồn hoặc ACL đổi → expired. No-Go huấn luyện. |
| Nhà cung cấp chữ ký số | Không thực hiện trong PoC | Nếu mở rộng phải có quyết định mới, công bố rõ scope và minh chứng. |

Mọi trao đổi cần ID nguồn, request/event, version, idempotency và kiểm tra quyền; lỗi/tắt phân hệ giữ trạng thái có thể đối soát. PMP-55 hoàn thiện thiết kế contract; mock chỉ để kiểm hợp đồng, không đủ bằng chứng end-to-end. PMP-41–46, PMP-52 kiểm chứng theo kế hoạch kỹ thuật. Báo cáo cài đặt bootstrap PMP-41 chưa chứng minh các MF/AI đã chạy end-to-end.

**Trạng thái:** Approved for PoC; triển khai theo thiết kế, contract tích hợp và kết quả kiểm chứng kỹ thuật tương ứng.

### 6.12. Chính sách AI-01 – SIG-G0-DEC-12

#### Tên chức năng

SIG-AI-01 – Trích điều khoản và thông tin quan trọng trước ký.

#### Căn cứ

- SRC-01, mục 13.1.
- SRC-16 – Docusign AI-Assisted Signing, nguồn tham khảo chức năng; không phải xác nhận model/dữ liệu của nhóm.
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
| Chia dữ liệu | Group theo tài liệu gốc/hồ sơ trước augment. Phương án protocol nếu đủ đúng 500: 70/10/20 = 350/50/100; giữ ít nhất 5 biến thể chưa thấy ở test; phải khóa trước train, không tự hạ sàn. |
| Đầu ra | Field/clause, page/span, confidence |
| Model | Do nhóm tự huấn luyện hoặc fine-tune |
| Đánh giá | Keyword/regex và model nền chưa fine-tune; hai ablation theo EXP-03; Macro field/span F1 ≥ 0,85; nếu có bảng nhiều dòng cell F1 ≥ 0,75 và row alignment accuracy; validator độc lập; báo cáo CI/slices, calibration/coverage, cải thiện ≥5 điểm phần trăm so baseline mạnh nhất đã khóa theo chuẩn. Các ngưỡng chưa đo. |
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

#### Điều kiện cần đáp ứng trước khi huấn luyện

- Loại hợp đồng được hỗ trợ.
- Schema trích xuất chính thức.
- Nguồn dữ liệu và quyền sử dụng.
- Khả năng đáp ứng quy mô dữ liệu.
- Người có trách nhiệm gán nhãn và kiểm tra nhãn.
- Ngưỡng chất lượng được khóa tại G0.
- Tài nguyên phần cứng.
- Phương án model và đánh giá thực nghiệm.

Kết quả draft PR #30/#34: 0/500 tài liệu đủ điều kiện được xác minh. PMP-47 và PMP-49 hiện In Review, chưa phải nghiệm thu dữ liệu; trạng thái AI-01: Conditional Go thiết kế và chuẩn bị dữ liệu, No-Go huấn luyện. Tuấn chủ trì, Phúc bàn giao/hỗ trợ QA. Chưa khóa schema, quyền dữ liệu, ngưỡng, máy hoặc protocol; xem Mục 9.5.

### 6.13. Chính sách AI-02 và playbook – SIG-G0-DEC-13

#### Tên chức năng

SIG-AI-02 – Đánh dấu sai khác điều khoản so với playbook đã duyệt.

#### Căn cứ

- SRC-01, mục 13.2.
- SRC-17 – Docusign AI-Assisted Review, nguồn tham khảo rà soát dựa trên playbook; không phải xác nhận playbook nhóm.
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
| Phân bố lớp | Theo DATA-04: tối thiểu 100 đối tượng mỗi lớp nghiệp vụ, 30 mỗi lớp trong test; xác nhận định nghĩa lớp, đơn vị đối tượng và phân bố bốn nhãn trước train. |
| Ground truth | Nhãn trên từng điều kiện, có rationale/source |
| Chia dữ liệu | Theo đối tượng nguồn, chống leakage |
| Đầu ra | Điều kiện, nhãn, source clause, playbook span và confidence |
| Model | Clause–policy pair classifier/NLI tự fine-tune |
| Đánh giá | Rule keyword và frozen NLI/model nền; ít nhất hai ablation; Macro-F1 ≥ 0,75, recall từng lớp nghiệp vụ ≥ 0,60, PR-AUC lớp hiếm, Brier/ECE và coverage khi abstain; ECE ≤ 0,10 nếu công bố xác suất; CI/slices và ≥5 điểm phần trăm so baseline mạnh nhất đã khóa. Chưa đo. |
| Kiểm thử tích hợp | Tối thiểu 30 ca |

#### Ranh giới nghiệp vụ

- Không tự tạo chính sách doanh nghiệp rồi coi là playbook đã duyệt.
- Không tự từ chối hợp đồng.
- Không tự đưa tư vấn pháp lý.
- Không áp dụng playbook hết hiệu lực.
- Không áp dụng kết quả trên phiên bản tài liệu khác.
- Phải trả trạng thái abstained khi không đủ căn cứ.
- Kết quả phải được người có quyền xem xét.

#### Điều kiện cần đáp ứng trước khi huấn luyện

- Nguồn playbook.
- Người có thẩm quyền phê duyệt playbook.
- Loại hợp đồng áp dụng.
- Danh sách điều kiện kiểm tra.
- Quy trình quản lý phiên bản playbook.
- Nguồn dữ liệu và quyền sử dụng.
- Khả năng đáp ứng quy mô dữ liệu.
- Ngưỡng chất lượng tại G0.
- Tài nguyên phần cứng và phương án model.

Kết quả draft PR #32/#34: 0/2.000 đối tượng đủ điều kiện được xác minh; chưa có playbook tiếng Việt được duyệt. PMP-48/49 In Review; Conditional Go thiết kế và chuẩn bị, No-Go huấn luyện. Tuấn chủ trì; Phúc bàn giao/hỗ trợ QA. Chưa khóa lớp, playbook, permission, protocol và compute; xem Mục 9.5.

### 6.14. Hiệu lực quyết định PoC tại v0.7

Ngày 25/12/2026 Trưởng nhóm ghi nhận 13 lựa chọn PoC. V0.6 giữ baseline thiết kế và điều kiện xác nhận theo feedback cũ. Ngày 28/12/2026, Trưởng nhóm xác nhận các thành viên đã đồng thuận và làm rõ cách tổ chức học phần: nhóm tự nghiên cứu, tham chiếu doanh nghiệp, quyết định nghiệp vụ/phạm vi, chịu trách nhiệm giải trình; giảng viên không phải phê duyệt từng DEC và doanh nghiệp tham chiếu không phải bên đặt hàng. Tại buổi họp nội bộ tối 29/12/2026, theo xác nhận trực tiếp của Trưởng nhóm sau họp, cả ba thành viên đã nắm và đồng ý PMP-56. V0.7 ghi nhận 13/13 **Approved for PoC** trong thẩm quyền đồ án, không thay mặt doanh nghiệp hoặc cơ quan pháp lý.

**Sign core:** Go về quyết định chính sách/phạm vi, Go cho Software Design. Triển khai nghiệp vụ PoC theo kế hoạch, sau khi tài liệu được review/merge và các điều kiện thiết kế/kỹ thuật liên quan đủ; không còn chờ xác nhận của doanh nghiệp bên ngoài. Điều này không chứng minh runtime hay cho phép bỏ qua SRS, AC, NFR, ACL, tích hợp hoặc kiểm thử.

**AI-01/02:** Conditional Go thiết kế/schema/pipeline và chuẩn bị dữ liệu; No-Go huấn luyện vì chưa đủ dữ liệu/permission/schema/playbook/protocol/compute. G0 tổng thể chưa Passed; quyết định nội bộ không hạ chuẩn thực nghiệm AI. Các điều kiện ngoài PoC giữ nguyên.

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

Quyết định nhóm tại §7.3–7.4 và approval Pull Request là hai trạng thái riêng. Reviewer xác nhận chất lượng tài liệu, không thay chứng cứ runtime, quyền dữ liệu của bên thứ ba hoặc xác nhận pháp lý.

### 7.2. Danh sách quyết định

| Mã quyết định | Vấn đề | Baseline PoC | Thẩm quyền nội bộ / phạm vi | Căn cứ | Trạng thái |
|---|---|---|---|---|---|
| SIG-G0-DEC-01 | Phương thức ký | Ký ảnh có SMS/Email OTP cho hành động ký của cả nội bộ và ngoài; không gọi chữ ký số | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | SRC-01, SRC-11–13/18; FR-03 | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-02 | Mức xác minh | Nội bộ Odoo + quyền hồ sơ + OTP khi ký; ngoài lời mời + OTP; 5 phút/5 lần/60 giây | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | SRC-01, SRC-11/12/14; MF-02, CORE-02 | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-03 | Thứ tự ký | Chỉ tuần tự; lượt sau mở sau lượt trước hợp lệ | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | SRC-01, SRC-13/14; MF-01, MF-04 | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-04 | Thời hạn | Lời mời 7 ngày; hồ sơ 30 ngày; gia hạn trước khi hết hạn theo quyền, audit | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | SRC-01, SRC-11/18 (tham khảo luồng); MF-01, MF-02, MF-05 | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-05 | Phát hành lại | Cùng request/signer; token cũ vô hiệu; file đổi tạo version/request mới | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | SRC-01, SRC-11/18 (tham khảo luồng); CORE-01, CORE-02 | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-06 | Thu hồi và từ chối | Hủy/thu hồi Draft, Waiting/Sent, Signing chưa hoàn tất theo quyền; từ chối đúng lượt kết thúc Rejected; giữ chứng cứ | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | SRC-01, SRC-18; MF-05, CORE-04/05 | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-07 | Lưu chứng cứ | Append-only, SHA-256, metadata/audit; retention pháp lý ngoài PoC | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | SRC-01, mục 4, CORE-04 | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-08 | Phân quyền | 4 vai trò; default deny, quyền server-side theo hồ sơ/phiên bản/công ty, AI human review | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | SRC-01, mục 3, 8; SRC-11/14 | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-09 | Xung đột ký–thu hồi | First-valid-commit; kiểm lại state/version/quyền; idempotency và audit | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | SRC-01, CORE-03/05 | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-10 | Pháp lý và nhà cung cấp | Không tích hợp nhà cung cấp ký số hoặc tuyên bố pháp lý trong PoC | Nhóm thống nhất giới hạn PoC; pháp lý production ngoài phạm vi | SRC-01, mục 9, 11; SRC-11/12/18 | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-11 | Native/Custom Odoo | Odoo 19 Community + erp_sign_student, base/mail; không chọn sign_oca; tích hợp chưa kiểm chứng theo PMP-55 | Nhóm thống nhất; Trưởng nhóm chốt phạm vi, kỹ thuật kiểm chứng | SRC-01, mục 14; SRC-14/15; PMP-29/40 | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-12 | Chính sách AI-01 | Thiết kế/schema/pipeline có điều kiện; No-Go train; cần ≥500 tài liệu độc lập và toàn bộ điều kiện G0 | Nhóm thống nhất chính sách AI; điều kiện dữ liệu/schema/playbook/protocol cần kiểm chứng trước train | SRC-01, mục 13.1; SRC-16; PMP-47/49 | Approved for PoC; Conditional Go thiết kế, No-Go train |
| SIG-G0-DEC-13 | Chính sách AI-02 | Thiết kế/schema/playbook có điều kiện; No-Go train; cần ≥2.000 đối tượng độc lập, playbook duyệt, các điều kiện G0 | Nhóm thống nhất chính sách AI; điều kiện dữ liệu/schema/playbook/protocol cần kiểm chứng trước train | SRC-01, mục 13.2; SRC-17; PMP-48/49 | Approved for PoC; Conditional Go thiết kế, No-Go train |

Mục 7.3 lưu lịch sử chốt phương án ngày 25/12, ghi nhận đồng thuận ngày 28/12 và xác nhận sau cuộc họp thật ngày 29/12 theo thông tin của Trưởng nhóm. Mục 7.4 xác lập baseline v0.7; approval tài liệu vẫn chờ reviewer. Không ghi nhận xác nhận thay doanh nghiệp hoặc pháp lý.

#### 7.2.1. Phân định thẩm quyền xác nhận chính sách

Bảng ghi nhận các đầu mối phân tích theo phân công gốc và thẩm quyền quyết định nội bộ đã được Trưởng nhóm làm rõ 28/12/2026. Nhóm tự nghiên cứu và chốt phạm vi nghiệp vụ/kỹ thuật; không đại diện chủ doanh nghiệp, chuyên gia pháp lý hoặc giảng viên.

| Mã quyết định | Nhóm chính sách | Người phụ trách đề xuất dự kiến | Vai trò / phạm vi xác nhận | Trạng thái quyết định PoC |
| --- | --- | --- | --- | --- |
| SIG-G0-DEC-01 | Phương thức ký (ký ảnh OTP SMS/Email cho PoC) | Trần Đình Thành | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-02 | Mức xác minh người ký | Trần Đình Thành | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-03 | Thứ tự ký và ký song song | Trần Đình Thành | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-04 | Thời hạn ký và lời mời | Trần Đình Thành | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-05 | Phát hành lại lời mời và hồ sơ | Trần Đình Thành | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-06 | Thu hồi hồ sơ | Trần Đình Thành | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-07 | Lưu trữ bộ chứng cứ | Trần Đình Thành | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-08 | Phân quyền và truy cập | Trần Đình Thành, Nguyễn Quốc Tuấn | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-09 | Xung đột ký và thu hồi | Trần Đình Thành, Nguyễn Quốc Tuấn | Nhóm thống nhất; Trưởng nhóm chốt phạm vi PoC | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-10 | Giới hạn pháp lý và nhà cung cấp | Trần Đình Thành | Nhóm thống nhất giới hạn PoC; pháp lý production ngoài phạm vi | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-11 | Phạm vi Native/Custom Odoo | Nguyễn Quốc Tuấn, Trần Đình Thành | Nhóm thống nhất; Trưởng nhóm chốt phạm vi, kỹ thuật kiểm chứng | Approved for PoC; triển khai theo kế hoạch/điều kiện kỹ thuật |
| SIG-G0-DEC-12 | Chính sách AI-01 | Nguyễn Quốc Tuấn (tiếp nhận); Nguyễn Thiên Phúc (bàn giao) | Nhóm thống nhất chính sách AI; điều kiện dữ liệu/schema/playbook/protocol cần kiểm chứng trước train | Approved for PoC; Conditional Go thiết kế, No-Go train |
| SIG-G0-DEC-13 | Chính sách AI-02 và playbook | Nguyễn Quốc Tuấn (tiếp nhận); Nguyễn Thiên Phúc (bàn giao) | Nhóm thống nhất chính sách AI; điều kiện dữ liệu/schema/playbook/protocol cần kiểm chứng trước train | Approved for PoC; Conditional Go thiết kế, No-Go train |

**Nguyên tắc phân định thẩm quyền sau khi chốt PoC:**

- Nhóm là chủ thể phân tích và lựa chọn quy tắc nghiệp vụ phù hợp đề bài, tham chiếu doanh nghiệp công khai; Trưởng nhóm ghi nhận quyết định thống nhất.
- Giảng viên đánh giá học phần và kết quả giải trình; không phải xin phê duyệt từng chính sách khi nhóm được giao tự chủ.
- Reviewer kiểm tra nội dung, truy vết, chất lượng, phạm vi và điều kiện; PR chỉ Approved khi reviewer thực sự chấp thuận.
- Quyền dữ liệu, license/consent, tư vấn pháp lý, production và dịch vụ bên ngoài không thuộc quyền phê duyệt thay của nhóm.
- Approved for PoC không đồng nghĩa Confirmed bởi doanh nghiệp, Gate G0 tổng thể Passed, test Pass hoặc huấn luyện AI được phép.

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

Minh chứng lịch sử: baseline v0.5 và các commit GitHub PMP-56 ghi nhận lựa chọn nội bộ ngày 25/12/2026.

**Ghi nhận quyết định nhóm ngày 28/12/2026 (v0.7):** Trưởng nhóm Trần Đình Thành xác nhận cả nhóm đã thống nhất 13 DEC, tự quyết định chính sách theo phạm vi đồ án nghiên cứu tham chiếu doanh nghiệp. Kết quả ghi nhận: 13/13 Approved for PoC; không có thay đổi phương án so với v0.6, chỉ điều chỉnh thẩm quyền, trạng thái và bốn góp ý reviewer. Nguồn xác nhận: thông tin trực tiếp do Trưởng nhóm cung cấp ngày 28/12/2026; đây không phải biên bản cuộc họp đã tổ chức, không giả chữ ký hoặc approval của thành viên khác. Bổ sung minh chứng sau cuộc họp 29/12 bên dưới; khi được phép, ghi liên kết xác nhận vào Jira/PR #20 để truy vết. Review tài liệu vẫn mở theo [comment của Tuấn ngày 28/12](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20#issuecomment-8155097463).

**Xác nhận sau cuộc họp nội bộ ngày 29/12/2026:** Trưởng nhóm Trần Đình Thành trực tiếp thông báo cuộc họp đã kết thúc, các thành viên đã nắm và đồng ý PMP-56. Nhóm gồm Thành, Nguyễn Quốc Tuấn, Nguyễn Thiên Phúc. Ghi nhận 13 DEC Approved for PoC nội bộ; không có yêu cầu thay đổi chính sách cụ thể được cung cấp sau cuộc họp. Không suy diễn rằng từng người đã ký biên bản, đã approve PR hoặc đã xác nhận kết quả triển khai. Tài liệu lời dẫn đã được người dùng cập nhật ghi chú nguyện vọng Tuấn: cung cấp một ngữ cảnh dự án đầy đủ và nhất quán để dùng với ChatGPT. Đây là ghi nhận của trưởng nhóm sau họp, không phải bản ghi âm hay biên bản ký xác nhận. Cần đưa bản sửa vào PR #20 và gửi Tuấn review đúng commit.

### 7.4. Baseline quyết định nghiệp vụ được chốt cho PoC

Ngày 25/12/2026 Trưởng nhóm ghi nhận 13 lựa chọn PoC; v0.6 đồng bộ feedback cũ. V0.7 ghi nhận đồng thuận toàn nhóm theo xác nhận của Trưởng nhóm ngày 28/12/2026 và xác nhận lại sau cuộc họp 29/12/2026, bảo toàn các lựa chọn và phạm vi. Baseline dùng cho phân tích, thiết kế và triển khai PoC theo điều kiện kỹ thuật sau review/merge; không phải biên bản họp hoặc xác nhận doanh nghiệp.

| Mã | Quyết định được chốt | Phạm vi áp dụng và điều kiện |
|---|---|---|
| DEC-01 | Chọn ký ảnh có OTP SMS hoặc Email cho hành động ký, cả nội bộ và bên ngoài. | Theo Mục 6.1. Nội bộ vẫn cần OTP khi ký, không tự chuyển kênh. Kiểm thử thực tế riêng từng kênh. Chỉ được demo Email OTP **sau khi kênh Email đã được kiểm thử thực tế thành công** và có minh chứng; nếu chưa kiểm thử, không demo như chức năng thật. SMS chỉ được demo thật sau kiểm thử gateway SMS; mock không chứng minh SMS/Email hoạt động. Không gọi chữ ký số. |
| DEC-02 | Nội bộ đăng nhập Odoo + kiểm quyền/đúng lượt + OTP khi ký; ngoài lời mời gắn hồ sơ/người ký/version + OTP theo kênh đã khai báo. | OTP mặc định 5 phút, tối đa 5 lần sai, gửi lại ≥60 giây, một lần dùng, mã cũ vô hiệu khi cấp mới; tham số cấu hình đã chốt cho PoC, kiểm thử riêng. Từ chối cần đúng quyền/lượt/mức xác minh, không nhập trường ký ảnh; nếu phát sinh yêu cầu OTP riêng cho từ chối, nhóm chốt trong thiết kế chi tiết; không suy diễn tự động. Không thay KYC. |
| DEC-03 | PoC chỉ hỗ trợ ký tuần tự theo thứ tự đã cấu hình. | Lượt sau chỉ mở khi lượt trước hoàn thành hợp lệ. Ký song song và tuyến kết hợp ngoài PoC; không bỏ qua lượt bắt buộc; một lượt bắt buộc từ chối kết thúc Rejected theo DEC-06. |
| DEC-04 | Thời hạn mặc định PoC: lời mời 7 ngày và hồ sơ ký 30 ngày kể từ khi phát hành. | Giá trị mặc định đã chốt, có thể cấu hình và quản lý thay đổi. Requester/Manager gia hạn trước khi hồ sơ hết hạn theo quyền, audit; hạn lời mời không vượt hạn hồ sơ. Lời mời hết hạn có thể cấp lại nếu hồ sơ còn hạn; hết hạn hồ sơ → Expired. OTP có hạn riêng DEC-02. |
| DEC-05 | Gửi lại lời mời trên cùng hồ sơ không tạo người ký mới; token cũ bị vô hiệu khi cấp token mới. | Nếu nội dung tài liệu thay đổi, tạo phiên bản/hồ sơ mới và phát hành lại tuyến ký. Chữ ký của phiên bản cũ không được chuyển sang phiên bản mới. |
| DEC-06 | Requester sở hữu hoặc Manager được phân quyền hủy/thu hồi Draft, Waiting/Sent, Signing chưa hoàn tất, bắt buộc lý do; Signer đúng lượt từ chối có lý do → Rejected. | Giữ quyết định/chứng cứ đã commit, chặn lượt còn lại, vô hiệu token và thông báo; Expired/Rejected/Revoked/Cancelled là terminal; Completed không thu hồi lịch sử. Không có bước duyệt thu hồi bổ sung mặc định; race theo DEC-09. Xem bảng lifecycle Mục 6.6. |
| DEC-07 | Bộ chứng cứ PoC được lưu theo hồ sơ và phiên bản, theo cơ chế append-only ở tầng nghiệp vụ. | Ghi người thao tác, vai trò, sự kiện, thời điểm UTC, phiên bản, SHA-256 của file nguồn/kết quả, phương thức và kết quả OTP; không ghi OTP dạng rõ. Dùng dữ liệu demo/tổng hợp hoặc dữ liệu có quyền sử dụng. Thời hạn lưu pháp lý dài hạn không thuộc PoC; dữ liệu thử nghiệm được giữ trong thời gian làm đồ án và dọn theo quy trình bàn giao. |
| DEC-08 | Áp dụng bốn vai trò PoC: Requester, Signer, Manager và Administrator. | Requester quản lý hồ sơ do mình tạo; Signer chỉ xem và thao tác trên lượt được giao; Manager quản lý trong phạm vi công ty/được phân công; Administrator quản trị cấu hình kỹ thuật nhưng không mặc nhiên có quyền ký thay. Default deny; vai trò quản trị không ký thay, quyền theo hồ sơ/công ty; chứng cứ và AI theo ma trận Mục 6.8, kiểm tra server-side kể cả URL/API/export/job. Quyền chi tiết được nhóm rà soát trong SRS/thiết kế, kiểm thử trước nghiệm thu. |
| DEC-09 | Với thao tác ký, hủy và callback, giao dịch hợp lệ được commit đầu tiên quyết định trạng thái; thao tác cạnh tranh sau đó phải kiểm tra lại trạng thái và bị từ chối nếu không còn hợp lệ. | Thiết kế dùng transaction, khóa bản ghi/version check và idempotency key. Không tạo hiệu ứng trùng từ retry/callback, cùng key khác payload bị conflict. Nếu ký trước nhưng hồ sơ chưa hoàn tất, thu hồi hợp lệ sau được phép, giữ lượt đã commit; nếu Completed thì không thu hồi. Đây là quy tắc thiết kế, chưa kiểm chứng race/runtime.  |
| DEC-10 | PoC chỉ chứng minh quy trình review/tuyến ký điện tử nội bộ bằng ảnh chữ ký và OTP. | Không tuyên bố chữ ký số, chứng thư số, tính hợp pháp hoặc chứng nhận tuân thủ. Không tích hợp nhà cung cấp chữ ký số bên ngoài trong PoC. Yêu cầu pháp lý/nhà cung cấp thực tế là phạm vi mở rộng riêng. |
| DEC-11 | Dùng Odoo 19.0 Community làm nền tảng và phát triển addon erp_sign_student; ưu tiên dependency base và mail theo định hướng dự án. | Tận dụng framework Odoo đã được PMP-40 kiểm chứng trong giới hạn E1–E10. Không chọn OCA sign_oca làm dependency baseline vì module mang AGPL-3, phụ thuộc portal và luồng nghiệp vụ cốt lõi chưa được kiểm chứng đầy đủ; không suy rộng kết quả khảo sát thành chức năng đã triển khai. Custom checksum SHA-256 riêng; SHA-1 của ir.attachment không là bằng chứng toàn vẹn duy nhất. Documents là Gap/Pending, Employees/Sales/Purchase và hợp đồng tích hợp theo PMP-55; mock không chứng minh tích hợp end-to-end. |
| DEC-12 | AI-01 được phép tiếp tục thiết kế schema, pipeline và chuẩn bị dữ liệu; chưa được huấn luyện model hoặc tuyên bố đạt metric. | Quyết định hiện tại: No-Go cho huấn luyện tại G0 vì PMP-47 ghi nhận 0/500 tài liệu hợp đồng tiếng Việt có nhãn và quyền sử dụng đã xác minh. Chỉ xem xét Go khi có tối thiểu 500 tài liệu độc lập đủ quyền, 20 biến thể, 100 test độc lập, 5 biến thể chưa thấy trong train, schema/nhãn được duyệt, protocol và tài nguyên được kiểm chứng. Không hạ ngưỡng, không dùng API AI bên thứ ba. |
| DEC-13 | AI-02 được phép tiếp tục thiết kế schema, pipeline và chuẩn bị playbook; chưa được huấn luyện model hoặc tự động đưa ra quyết định nghiệp vụ. | Quyết định hiện tại: No-Go cho huấn luyện tại G0 vì PMP-48/PMP-49 ghi nhận 0/2.000 đối tượng dữ liệu đủ điều kiện và chưa có playbook tiếng Việt được phê duyệt. Chỉ xem xét Go khi có tối thiểu 2.000 đối tượng độc lập có quyền sử dụng, playbook có phiên bản và người phê duyệt, nhãn bốn lớp, quy trình gán nhãn độc lập (≥20% mẫu chủ quan có hai người gán), phân bố ≥100/lớp nghiệp vụ và ≥30/lớp trong test, định nghĩa lớp và đơn vị mẫu được xác nhận, split chống leakage, protocol và tài nguyên được kiểm chứng. AI chỉ gợi ý; người có quyền quyết định cuối cùng. |

**Kết quả chốt chính sách PoC:** 13/13 Approved for PoC theo xác nhận Trưởng nhóm sau họp ngày 29/12/2026. Core Go về chính sách/phạm vi và Software Design; triển khai theo kế hoạch sau review/merge và đáp ứng điều kiện kỹ thuật. AI No-Go huấn luyện. PEN-13/14/15 Deferred không chặn công việc core.

**Giới hạn:** Không cần phê duyệt từng DEC từ doanh nghiệp tham chiếu trong đồ án tự chủ; không tuyên bố xác nhận pháp lý, quyền dữ liệu bên thứ ba hoặc runtime đã được kiểm chứng. G0 tổng thể chưa Passed; review tài liệu chưa hoàn tất.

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

### 8.3. Bảng ánh xạ mã tài liệu con về register chung

Đối chiếu trực tiếp PMP-33 PR #19 (60c66ee), PMP-34 PR #21 (61a66c3) và PMP-35 trên PR #28 đã merge (341e383). Mã BRR cục bộ của từng MF là phân rã, không xóa hoặc đổi mã lịch sử. Mã BRR/DEC viết tắt dưới đây dùng tiền tố SIG-G0-; mapping có thể một-nhiều theo ý nghĩa, không ép ánh xạ nếu nguồn không có quy tắc tương đương. Các hàng G0/PENDING là decision/policy, không phải Business Rule. Tài liệu con chưa được sửa trong PR PMP-56 v0.7; snapshot ánh xạ giữ nguyên.

| Tài liệu | Mã được dùng trong tài liệu con | Register chuẩn / nguồn | Ý nghĩa và yêu cầu đồng bộ |
|---|---|---|---|
| PMP-33 | SIG-BRR-01-01 | BRR-01, 30 | Quyền sử dụng tài liệu/server |
| PMP-33 | SIG-BRR-01-02 | BRR-02 | Phiên bản/checksum |
| PMP-33 | SIG-BRR-01-03 | BRR-03 | Bảo toàn file |
| PMP-33 | SIG-BRR-01-04 | BRR-05 | Signer hợp lệ |
| PMP-33 | SIG-BRR-01-05, 01-06 | BRR-04 | Tuyến và vị trí ký |
| PMP-33 | SIG-BRR-01-07, 01-08 | BRR-06 | Xác minh/hạn ký, DEC-02/04 |
| PMP-33 | SIG-BRR-01-09 | MF-01/S05, FR-01 | Lưu Draft; không ép gán BRR G0 độc lập |
| PMP-33 | SIG-BRR-01-10 | BRR-40 | AI không tự thêm signer/ký |
| PMP-34 | SIG-BRR-02-01, 02-02 | BRR-07, 30 | Phát hành đúng quyền/đủ dữ liệu |
| PMP-34 | SIG-BRR-02-03 | BRR-02, 09, 12 | Lời mời đúng hồ sơ/version/signer (derived) |
| PMP-34 | SIG-BRR-02-04 | MF-02 bước 2 | Chờ ký là chuyển trạng thái nguồn, không có BRR riêng |
| PMP-34 | SIG-BRR-02-05 | BRR-08 | Thời hạn lời mời |
| PMP-34 | SIG-BRR-02-06, 02-07 | BRR-09, 13 | Xác minh đúng người/lượt, URL không đủ |
| PMP-34 | SIG-BRR-02-08 | BRR-10 | Giới hạn thất bại |
| PMP-34 | SIG-BRR-02-09, 02-10 | BRR-08, 11 | Token hết hạn/đã dùng |
| PMP-34 | SIG-BRR-02-11, 02-12 | BRR-12, 16 | Cấp lại đúng quyền, không trùng |
| PMP-34 | SIG-BRR-02-13 | BRR-11, 33 | Không log secret |
| PMP-34 | SIG-BRR-02-14 | BRR-13 | Đúng lượt và xác minh |
| PMP-34 | SIG-BRR-02-15 | BRR-30 | Server-side |
| PMP-34 | SIG-BRR-02-16 | BRR-02, 03, 14 | Không dùng token/quyết định bản cũ (derived) |
| PMP-34 | SIG-BRR-02-17 | BRR-16, 32 | Chống trùng |
| PMP-34 | SIG-BRR-02-18 | BRR-31 | Audit (proposed ở tài liệu con) |
| PMP-34 | SIG-BRR-02-19 | BRR-18, 34 | Không đánh đồng giá trị pháp lý |
| PMP-35 | SIG-BRR-03-01, 03-12 | BRR-30 | ACL trên mọi kênh |
| PMP-35 | SIG-BRR-03-02 | BRR-14 | Người ký/lượt/version |
| PMP-35 | SIG-BRR-03-03 | BRR-13 | Đúng lượt, đủ xác minh |
| PMP-35 | SIG-BRR-03-04 | BRR-15, DEC-06 | Đồng ý cần trường ký; từ chối không cần trường ký |
| PMP-35 | SIG-BRR-03-05 | BRR-03 | Bảo toàn file gốc; tài liệu con đang dẫn BRR-05 sai, cần sửa có kiểm soát |
| PMP-35 | SIG-BRR-03-06 | BRR-02, 15 | Checksum/version |
| PMP-35 | SIG-BRR-03-07 | BRR-16 | Idempotency |
| PMP-35 | SIG-BRR-03-08 | BRR-17 | Kết quả chưa rõ không coi thành công |
| PMP-35 | SIG-BRR-03-09 | BRR-40 | AI không tự ký (derived) |
| PMP-35 | SIG-BRR-03-10 | BRR-18, 34 | Loại ký/xác minh |
| PMP-35 | SIG-BRR-03-11 | BRR-11 | Token/lời mời |
| PMP-33 | G0-SIG-01, G0-SIG-03 | DEC-02 | Mức xác minh/giới hạn |
| PMP-33 | G0-SIG-02 | DEC-03 | Ký tuần tự |
| PMP-33 | G0-SIG-04 | DEC-04 | Hạn/gia hạn |
| PMP-33 | G0-SIG-05 | DEC-05 | Cấp lại/version |
| PMP-33 | G0-SIG-06 | DEC-01, 10 | Loại ký/pháp lý |
| PMP-34 | SIG-P34-P01, P10 | DEC-01, 02 | Loại ký/kênh |
| PMP-34 | SIG-P34-P02, P07 | DEC-02 | Mức xác minh/giới hạn |
| PMP-34 | SIG-P34-P03 | DEC-03 | Thứ tự |
| PMP-34 | SIG-P34-P04 | DEC-04 | Hạn |
| PMP-34 | SIG-P34-P05, P06 | DEC-05 | Cấp lại/token cũ |
| PMP-34 | SIG-P34-P08, P09 | DEC-08 | Quyền xem/phát hành |
| PMP-34 | SIG-P34-P11 | DEC-10 | Kênh xác minh/nhà cung cấp ký số ngoài scope |
| PMP-34 | SIG-P34-P12 | DEC-11 | Native/Custom/Integration |
| PMP-34 | SIG-P34-P13 | DEC-07 | Audit/retention |
| PMP-35 | PENDING-02 | DEC-06 | Lý do từ chối bắt buộc và Rejected; độ dài cần xác nhận |
| PMP-35 | PENDING-03..07 | DEC-01, 02, 03, 11, 04/05 | Theo thứ tự loại ký, xác minh, tuần tự, kiến trúc, thời hạn/cấp lại |
| PMP-35 | PENDING-09 | DEC-09 | Race/callback: chính sách đã chọn cho thiết kế, runtime chưa kiểm |
| PMP-35 | PENDING-01, 08 | DEC-03/06, DEC-09 | Thời điểm Waiting→Signing và quy trình đối soát chi tiết cần xác nhận thiết kế; không tự ghi Confirmed |

**Theo dõi sau review:** PMP-33 #19 và PMP-34 #21 chưa merge; PMP-35 #28 đã merge nhưng sai tham chiếu BRR-05 cho bảo toàn file gốc và còn một số Pending cũ; cập nhật có kiểm soát trong vòng đồng bộ SRS của PMP-51, không đổi tác giả hoặc nghiệm thu cũ. PMP-36/37/38/39 cần đối chiếu DEC hiện hành và mã cục bộ trước khi tích hợp SRS. Mọi tài liệu phải phân biệt Approved for PoC (quyết định nội bộ), Confirmed ngoài phạm vi và test thực tế. Không thay đổi AC nguồn.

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

Theo snapshot 26/12, PR #33 Open, Request Changes, PMP-29 In Progress (lịch sử). Theo email ngày 28/12, Tuấn đã cập nhật v0.7 của PMP-29 đồng bộ PMP-56 v0.6 và gửi review lại; tài liệu chưa được reviewer nghiệm thu. Cần đồng bộ thay đổi thẩm quyền PMP-56 v0.7 ở vòng review kế tiếp.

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

Snapshot Jira ngày 29/12/2026 sau họp; thông tin các PR phụ thuộc giữ theo lần rà ngày 29/12 trước họp nếu chưa kiểm lại. Các PR chưa merge chỉ là bản tham khảo, không phải baseline main.

| Mã nhiệm vụ | Người phụ trách hiện tại | Jira | GitHub / trạng thái sử dụng |
|---|---|---|---|
| PMP-29 | Nguyễn Quốc Tuấn | In Review | [PR #33](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/33) Open, Request Changes; chưa nghiệm thu |
| PMP-40 | Nguyễn Quốc Tuấn | Done | [PR #24](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/24) Merged; báo cáo v0.4, E1–E4 trong giới hạn, E5–E10 một phần |
| PMP-32 | Nguyễn Quốc Tuấn | To Do | Chưa có kết luận tổng hợp độc lập đã nghiệm thu |
| PMP-47 | Nguyễn Quốc Tuấn (tiếp nhận) | In Progress | [PR #47](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/47) và [PR #30](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/30) Open, Request Changes; báo cáo gốc của Phúc: 0/500 dữ liệu tiếng Việt đủ điều kiện đã xác minh |
| PMP-48 | Nguyễn Quốc Tuấn (tiếp nhận) | In Progress | [PR #32](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/32) Open; báo cáo gốc của Phúc: 0/2.000 đối tượng đủ điều kiện và chưa có playbook được duyệt |
| PMP-49 | Nguyễn Quốc Tuấn (tiếp nhận) | In Progress | [PR #34](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/34) Open; báo cáo gốc Phúc đề xuất Pending G0, No-Go train khi thiếu dữ liệu; còn trùng phạm vi PR handover |
| PMP-33/34/35 | Thành / Thành / Tuấn | In Review / In Review / Done | #19 và #21 chưa merge; #28 merged; xem mapping 8.3, không tự suy từ Jira Done rằng file đã trên main |
| PMP-36/37/38/39 | Thành / Tuấn / Phúc / Phúc | Done / In Progress / Done / Done | #26 merged/#29 open, #27/#23 merged; kiểm tra đồng bộ policy trước PMP-51 |
| PMP-54 | Thành | In Review | NFR cần chốt với ma trận policy/access và kế hoạch test |
| PMP-55 | Phúc | To Do | Integration contract và giới hạn module cần làm rõ |
| PMP-51 | Thành | To Do | Tích hợp SRS và RTM, theo dõi cập nhật DEC/BRR |
 
PMP-40 là nguồn Fit-Gap đã nghiệm thu. E1 phiên bản được xác minh nhưng edition chưa in trực tiếp; E2 module, E3 ReportLab, E4 SHA-1 attachment có kết quả trong phạm vi báo cáo; E5 mail tracking và E6 ACL trên model khác chưa kiểm Sign; E7 OCA cài một phần (thiếu log); E8 danh sách cron; E9 Draft/upload/persistence chưa ký end-to-end; E10 SQL rollback chưa kiểm race/ORM. Các kết quả E1–E10 là báo cáo thành viên đã merge, không phải kiểm thử độc lập trong PMP-56.

Theo email 28/12, PMP-29 đã cập nhật theo feedback và cần reviewer kiểm tra lại. Kiến trúc Odoo Community + addon custom đã được chọn. Báo cáo bootstrap PMP-41 đang In Review; chưa chứng minh toàn bộ addon Sign hoặc luồng MF chạy end-to-end. PMP-47/48/49 giữ tác giả gốc và lịch sử, Tuấn tiếp nhận theo Jira; không coi PR mở là nghiệm thu. Số 0 là số lượng đối tượng **đã xác minh đủ đồng thời** điều kiện quyền sử dụng, phù hợp bài toán và nhãn; không kết luận mọi nguồn dữ liệu đều không tồn tại. Không có kết quả huấn luyện/metric.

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

Baseline v0.7 cho phép Software Design và triển khai core theo kế hoạch sau review/merge và điều kiện kỹ thuật. Điều kiện AI và nội dung ngoài PoC không chặn core; không dùng báo cáo draft làm bằng chứng Pass.

---


### 9.5. Kế hoạch dữ liệu AI và điều kiện mở lại Gate

| Bước | AI-01 | AI-02 | Owner / đầu ra |
|---|---|---|---|
| 1. Xác định phạm vi và quyền | Loại hợp đồng, schema field/span/absent, nguồn và license/consent | Loại hợp đồng, playbook phiên bản, điều kiện được duyệt, định nghĩa đối tượng/lớp và nguồn/permission | Tuấn đề xuất; Thành điều phối nhóm duyệt phạm vi/schema/playbook; quyền dữ liệu xác minh với chủ sở hữu hoặc license/consent hợp lệ; manifest ID/hash/source/license; không đưa tài liệu thật lên repo public |
| 2. Kiểm tra dữ liệu sàn | ≥500 tài liệu độc lập, ≥20 biến thể, ≥100 test độc lập, ≥5 biến thể chưa thấy | ≥2.000 đối tượng độc lập, ≥100 mỗi lớp nghiệp vụ và ≥30 mỗi lớp test; xác nhận mapping bốn nhãn | Tuấn, Phúc hỗ trợ QA; report inventory, distribution, số thực đã xác minh |
| 3. Nhãn và chất lượng | Span/page/field, absent; nhiều điều kiện khó | Compliant/deviation/missing/insufficient-context, rationale và source/playbook span; 20% mẫu chủ quan gán đôi độc lập và agreement/adjudication | Tuấn xây rubric; Phúc/Thành kiểm tra chéo theo phân công được xác nhận; lưu labeling guide |
| 4. Chia dữ liệu | Đề xuất 70/10/20 nếu đúng 500 → 350/50/100, group tài liệu gốc, giữ biến thể holdout | Đề xuất 70/15/15 nếu đủ 2.000 → 1.400/300/300, group contract/source, kiểm từng lớp; thay đổi nếu không đáp ứng sàn | Tuấn khóa protocol trước train, dedup hash/near-duplicate, split ID/checksum; không tune theo test |
| 5. Model và đối chứng | Clause/span extractor + entity linker; regex và model nền chưa fine-tune; ablation tách thành phần, PR #34 đề xuất bỏ entity linker ở ablation 2 | Pair classifier/NLI + calibration/reject; keyword rule và frozen NLI; hai ablation xác định trước train | Tuấn chốt EXP-01/02/03/04, objective/loss/seed, checkpoint, budget và config; không gọi API ngoài |
| 6. Ngưỡng và tài nguyên | Extraction tại Mục 6.12; 30 ca tích hợp; ≥20 lỗi phân tích sau có model | Classification tại Mục 6.13; 30 ca tích hợp; ≥20 lỗi phân tích sau có model | Tuấn đo thực tế CPU/RAM/VRAM, p50/p95 queue/inference, storage, baseline; chưa có benchmark, không tuyên bố đạt |
| 7. Gate | No-Go train hiện tại 0/500 | No-Go train hiện tại 0/2.000, chưa có playbook | PMP-32/47/48/49 cung cấp bằng chứng; Leader/chủ nhiệm chốt protocol và scope theo thẩm quyền trước train; G1 dữ liệu, G2 model, G3/G4 theo chuẩn |

Tỷ lệ chia trên là **phương án đề xuất**, không phải split đã tạo. Không tự sinh test để đủ số; dữ liệu tổng hợp chỉ bổ trợ train/stress/fixture có ghi riêng. Trước training, xác minh licence/consent, sampling, nhãn, manifest/split/leakage audit, protocol, ngưỡng và compute; chỉ chuyển Go khi có đủ bằng chứng và phê duyệt theo chuẩn G0. Không đặt ngày/estimate khi dữ liệu còn thiếu.

## 10. Điều kiện ngoài phạm vi PoC và theo dõi chuyển giai đoạn

Mã PEN-01..16 giữ nguyên lịch sử. Phân loại theo trạng thái **quyết định thiết kế** (không phải mức hoàn thành implementation): Resolved for PoC = có phương án/ranh giới; Deferred = thiếu điều kiện AI để đi tiếp; điều kiện pháp lý/retention/provider ngoài phạm vi không được đếm thêm như một PEN deferred.

| Mã | Nội dung theo dõi | Quyết định/cách xử lý | Trạng thái PEN |
|---|---|---|---|
| SIG-G0-PEN-01 | Phương thức ký | DEC-01: ký ảnh OTP SMS/Email; chữ ký số ngoài scope | Resolved for PoC |
| SIG-G0-PEN-02 | Mức xác minh và signer hợp lệ | DEC-02: tài khoản + ACL + OTP khi ký nội bộ; ngoài lời mời + OTP | Resolved for PoC |
| SIG-G0-PEN-03 | Ký song song | DEC-03: chọn tuần tự, song song ngoài scope | Resolved for PoC |
| SIG-G0-PEN-04 | Hạn hồ sơ và lời mời | DEC-04: 30/7 ngày, quyền gia hạn; OTP riêng | Resolved for PoC |
| SIG-G0-PEN-05 | Cấp lại lời mời và hồ sơ | DEC-05: token mới, vô hiệu token cũ; thay file tạo version/request mới | Resolved for PoC |
| SIG-G0-PEN-06 | Thu hồi/từ chối | DEC-06: Draft/Waiting/Sent/Signing chưa hoàn tất; quyền/lý do; Rejected khi từ chối hợp lệ, giữ lịch sử | Resolved for PoC |
| SIG-G0-PEN-07 | Lưu chứng cứ | DEC-07: append-only, metadata/SHA-256; retention pháp lý dài hạn ngoài scope | Resolved for PoC |
| SIG-G0-PEN-08 | Phân quyền | DEC-08: bốn vai trò, quyền server-side và ma trận 6.8; test và xác nhận quyền chi tiết còn mở | Resolved for PoC |
| SIG-G0-PEN-09 | Xung đột ký–thu hồi | DEC-09: first-valid-commit, state/version check, idempotency; race test chưa chạy | Resolved for PoC |
| SIG-G0-PEN-10 | Giới hạn pháp lý | DEC-10: không tuyên bố giá trị pháp lý; mở rộng cần xác nhận riêng | Resolved for PoC |
| SIG-G0-PEN-11 | Nhà cung cấp ký | DEC-10: không tích hợp provider ký số; gateway OTP chỉ nghiệm thu sau test thật | Resolved for PoC |
| SIG-G0-PEN-12 | Fit-Gap Odoo | DEC-11, PMP-40 Done/PR #24 merged; PMP-29 In Review, PR #33 open; PMP-55 integration Pending | Resolved for PoC |
| SIG-G0-PEN-13 | Dữ liệu/schema AI-01 | DEC-12: 0/500 xác minh; chưa đủ dữ liệu/schema, No-Go train | Deferred |
| SIG-G0-PEN-14 | Dữ liệu/playbook AI-02 | DEC-13: 0/2.000 xác minh và chưa có playbook; No-Go train | Deferred |
| SIG-G0-PEN-15 | Ngưỡng, model, protocol, compute | DEC-12/13, Mục 9.5; giữ sàn và ngưỡng, chưa có đủ căn cứ khóa/train | Deferred |
| SIG-G0-PEN-16 | Thẩm quyền xác nhận | Nhóm thống nhất và Trưởng nhóm chốt trong phạm vi đồ án; review/merge riêng; quyền bên thứ ba/pháp lý ngoài scope | Resolved for PoC |

**Tổng hợp:** 13 Resolved for PoC (PEN-01..12 và PEN-16); 3 Deferred (PEN-13, 14, 15); tổng 16. PEN-07 và PEN-10 đã có lựa chọn PoC rõ ràng nên không thuộc nhóm Deferred mặc dù retention/pháp lý production nằm ngoài phạm vi. 13/16 Resolved là trạng thái xử lý PEN; 13/13 DEC Approved for PoC là trạng thái quyết định nội bộ; không đồng nghĩa test Pass hay xác nhận pháp lý.

### 10.1. Quy tắc đóng và theo dõi

Một PEN Resolved for PoC khi có lựa chọn và giới hạn rõ ràng ở thiết kế. Các việc chưa kiểm chứng vẫn theo dõi bằng quyết định liên quan và task kỹ thuật; việc lưu link xác nhận sau họp là việc cần bổ sung minh chứng truy vết nội bộ (PEN-16), không tạo một PEN mới hoặc yêu cầu doanh nghiệp duyệt. Khi có dữ liệu hoặc thay đổi phạm vi, review/update PEN tương ứng, không xóa lịch sử.

### 10.2. Điều kiện chuyển giai đoạn

1. Sign core: Go về chính sách/phạm vi PoC; Software Design Go. Sau review/merge, triển khai theo kế hoạch, kiểm tra thiết kế, SRS/RTM, AC nguồn, các dependency kỹ thuật và điều kiện tương ứng trước code; không yêu cầu xác nhận doanh nghiệp tham chiếu. Leader quản lý Gate theo phạm vi, lưu minh chứng quyết định nhóm.
2. PMP-54/55 và SRS/RTM PMP-51 đối chiếu ma trận quyền, hợp đồng tích hợp, source/version và chính sách; xác nhận scope trước code. Task khảo sát sẵn có không bị ghi thành nghiệm thu implementation.
3. OTP, ACL, concurrency, idempotency, checksum, audit và integration trong các task triển khai phải có test case, actual, evidence; test SMS/Email riêng. Mock không thay nghiệm thu end-to-end.
4. AI-01/02: Conditional Go cho thiết kế/chuẩn bị dữ liệu; No-Go train cho tới đủ DATA-01..04, schema/playbook, permission, phương án hai baseline/hai ablation được khóa trong protocol, ngưỡng và tài nguyên, phê duyệt G0 theo chuẩn. Theo Mục 9.5.
5. Đề xuất ngoài scope (ký song song, legal/provider/retention production) chỉ mở bằng Change Request, quyết định và thẩm quyền đúng phạm vi.

PR Approved/Merged, Jira Done, Approved for PoC, Confirmed ngoài phạm vi, Gate G0 và test Pass là trạng thái riêng.

## 11. Đánh giá rủi ro

| Mã rủi ro | Nội dung | Ảnh hưởng | Biện pháp đề xuất |
|---|---|---|---|
| G0-RISK-01 | Nhầm phương thức ký PoC với ký số/production | Sai phạm vi chức năng | Giữ DEC-01/10 và kiểm chứng OTP từng kênh |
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

### 12.2. Phân biệt Adopted for PoC, Approved for PoC và Confirmed

- **Adopted for PoC:** trạng thái lịch sử v0.1–v0.6, ghi nhận lựa chọn nội bộ của Trưởng nhóm.
- **Approved for PoC:** nhóm thống nhất chính sách và Trưởng nhóm ghi nhận phạm vi, ngày, căn cứ và giới hạn. V0.7 dùng trạng thái này cho 13 DEC; phê duyệt nội bộ không yêu cầu doanh nghiệp tham chiếu hoặc giảng viên duyệt từng quyết định.
- **Confirmed ngoài phạm vi:** chỉ sử dụng khi có xác nhận thực tế của chủ thể có thẩm quyền đúng phạm vi (ví dụ chủ sở hữu dữ liệu, doanh nghiệp đặt hàng hoặc phạm vi pháp lý), nội dung, ngày, bằng chứng và yêu cầu chịu ảnh hưởng. Không giả lập thẩm quyền, không yêu cầu xác nhận doanh nghiệp để đóng chính sách nội bộ PoC.

Hồ sơ quyết định nội bộ có thể lưu tại Decision Log, Jira/PR hoặc biên bản thực tế tại `docs/meetings/` nếu có; không tạo biên bản hoặc approval không có thật. Mọi thay đổi vẫn phải tuân thủ yêu cầu bắt buộc của đề bài.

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
| Pull Request Approved | Reviewer chấp thuận thay đổi; chưa xảy ra với v0.7 |
| Pull Request Merged | Tài liệu tích hợp vào repository chính |
| Jira PMP-56 Done | Nhiệm vụ xác định chính sách/phạm vi hoàn tất theo DoD: 45 BRR, 13 DEC, 16 PEN, minh chứng, RTM, review và bàn giao |
| Approved for PoC | Nhóm thống nhất quyết định trong thẩm quyền đồ án; không phải test Pass |
| Confirmed ngoài phạm vi | Xác nhận thực tế của chủ thể có thẩm quyền bên ngoài, nếu phạm vi mở rộng cần đến |
| Gate G0 core – chính sách/phạm vi | Go theo quyết định nhóm; baseline được tích hợp sau review/merge |
| Gate G0 tổng thể / AI | Chưa Passed toàn bộ; điều kiện AI training chưa đạt, không suy từ approval tài liệu |
| Runtime Pass | Có test thực hiện, actual và evidence tương ứng |

Các trạng thái này độc lập. PMP-56 có thể Done sau review/merge và hồ sơ bàn giao mà không cần huấn luyện AI hoặc có nghiệm thu runtime. Không chuyển Done, ghi approve/merge hoặc Pass trước khi thực tế xảy ra.

## 13. Tổng hợp trạng thái tại phiên bản v0.7

### 13.1. Business Rules Register

| Chỉ số | Giá trị |
|---|---:|
| Quy tắc có căn cứ nguồn (Specified) | 45/45 |
| Tổng số quy tắc | 45 |

45 quy tắc nguồn được giữ nguyên. Việc nhóm áp dụng làm baseline không biến chúng thành chính sách doanh nghiệp thực tế hoặc kết quả kiểm thử.

### 13.2. Decision Log

| Trạng thái | Số lượng |
|---|---:|
| Approved for PoC (theo xác nhận Trưởng nhóm sau họp 29/12) | 13 |
| Chưa có phương án trong phạm vi PoC | 0 |
| Tổng số quyết định | 13 |

Không đặt tỷ lệ xác nhận doanh nghiệp bên ngoài làm KPI nghiệm thu đồ án tự chủ. Không có bằng chứng xác nhận doanh nghiệp/pháp lý bên ngoài và không tuyên bố có.

### 13.3. Chỉ số chốt quyết định PoC

Tỷ lệ chốt quyết định PoC = (Số quyết định Approved for PoC / Tổng số quyết định) × 100% = 13/13 × 100% = **100%**.

Chỉ số đo quyết định nội bộ, không đo approval PR, mức hoàn thành code, dữ liệu AI, kiểm thử hoặc tuân thủ pháp lý.

### 13.4. Kết luận Gate G0 theo phạm vi

| Hạng mục | Quyết định / trạng thái |
|---|---|
| Sign core – chính sách và phạm vi | Go; 13/13 Approved for PoC |
| Sign core – phân tích/Software Design | Go dùng baseline §7.4 |
| Sign core – implementation | Go về nghiệp vụ trong PoC; thực hiện theo kế hoạch sau review/merge và đủ điều kiện thiết kế/kỹ thuật từng task |
| 13 quyết định DEC | 13/13 Approved for PoC theo xác nhận Trưởng nhóm |
| PEN | 13/16 Resolved for PoC; 3/16 Deferred (13, 14, 15) |
| Ký ảnh OTP SMS/Email | Baseline PoC; chỉ demo từng kênh sau khi kiểm thử thực tế có minh chứng |
| Odoo 19 Community + custom addon | Baseline; PMP-40 khảo sát giới hạn; PMP-41 báo cáo bootstrap cài mới/nâng cấp thành công, đang chờ reviewer |
| OCA sign_oca | Không chọn dependency baseline |
| AI-01/02 thiết kế, schema/pipeline/playbook | Conditional Go chuẩn bị |
| AI-01 huấn luyện | No-Go: 0/500 dữ liệu đủ điều kiện được xác minh theo báo cáo draft |
| AI-02 huấn luyện | No-Go: 0/2.000 đối tượng đủ điều kiện và chưa có playbook được duyệt theo báo cáo draft |
| Provider ký số/giá trị pháp lý/retention production | Ngoài phạm vi PoC |
| ACL, concurrency, OTP, checksum, tích hợp | Chưa có kết quả test đầy đủ từ implementation/testing |
| Gate G0 tổng thể | Chưa Passed toàn bộ; core Go về chính sách/phạm vi; AI No-Go training |
| PR #20/Jira PMP-56 | Open/In Progress tại snapshot 29/12; chờ nộp v0.7, reviewer xác nhận và merge |

Các điều kiện kỹ thuật, dữ liệu và thử nghiệm giữ nguyên; không bắt AI phải huấn luyện để đóng task phân tích chính sách. Không coi G0 tổng thể Passed cho tới khi đủ điều kiện theo phạm vi yêu cầu nguồn.

## 14. Minh chứng và liên kết sản phẩm bàn giao
### 14.1. Thông tin bàn giao

| Nội dung | Liên kết hoặc trạng thái |
|---|---|
| Jira PMP-56 | [PMP-56](https://dinhthanh413.atlassian.net/browse/PMP-56) – Sprint 3 theo snapshot; In Progress; due 26/12/2026 tại lần kiểm tra 29/12 |
| Repository | [GitHub Repository](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026) |
| Người thực hiện | Trần Đình Thành |
| Reviewer | Nguyễn Quốc Tuấn; Phúc đã góp ý trước đó |
| Branch | PMP-56-business-policy-g0 |
| Tài liệu kỹ thuật | docs/SRS/PMP-56-Business-Policy-G0.md |
| Phiên bản | v0.7 – chờ reviewer |
| Pull Request | [PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20) – Open; chưa approve/merge |
| Bàn giao ban đầu | 18/12/2026 |
| Cập nhật | 29/12/2026 |
| PMP-40 | Done; PR #24 merged; giới hạn E1–E10 |
| PMP-29 | In Review; PR #33 open, chờ re-review |
| PMP-47/48/49 | In Progress; #30/#47/#32/#34 open theo lần rà trước họp, chưa nghiệm thu; Tuấn tiếp nhận, Phúc bàn giao |
| PMP-32 | To Do; Tuấn |
| DEC | 13/13 Approved for PoC theo xác nhận Trưởng nhóm |
| PEN | 13 Resolved / 3 Deferred (13, 14, 15) |
| Gate G0 | Core Go về chính sách/phạm vi; triển khai theo kế hoạch sau review/merge và các điều kiện kỹ thuật; AI No-Go training; tổng thể chưa Passed |

Trạng thái Jira trong bảng cập nhật ngày 29/12/2026 sau họp; thông báo 28/12 bên dưới là lịch sử. Ngày 27/12/2026 đã kiểm tra bản v0.6 trên [commit 005802d](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/commit/005802d32df1e7e640bd7f8f092bbb35cbc6a09c) khớp bản nháp đã bàn giao. Jira PMP-56 đã cập nhật Description và có comment yêu cầu reviewer kiểm tra ngày 26/12/2026. PR #20 tiếp tục Open, chưa có approval hoặc merge phiên bản v0.6. Kiểm tra trực tiếp đầu nhánh ngày 29/12 sau họp: commit fd430e1512a3707039ab9a7440146ce12e10b847, PR Open; file vẫn v0.6. Bản v0.7 này chưa được push.

**Cập nhật theo thông báo email 28/12/2026:** PMP-29 v0.7/PR #33 được Tuấn báo cập nhật theo PMP-56 v0.6, Jira chuyển In Review; PMP-47 PR #47 cập nhật khảo sát AI-01, In Review; PMP-41 PR #49 báo fresh install/upgrade thành công và In Review chờ Thành kiểm tra. Đây là thông báo thành viên, không phải nghiệm thu của PMP-56. Cần đối chiếu Jira/PR thực tế ở vòng review tương ứng.

### 14.2. Minh chứng nghiệm thu và phản hồi

- Feedback trên Jira: [PMP-56](https://dinhthanh413.atlassian.net/browse/PMP-56).
- Feedback trên GitHub: [Review PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20#pullrequestreview-6422552184).
- Feedback Tuấn 28/12/2026: [comment PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20#issuecomment-8155097463), BRR–DEC cơ bản đạt, 4 điểm cần sửa trước Approve.

| Góp ý | Xử lý v0.7 |
|---|---|
| §5.8 cập nhật phiên bản | Cập nhật từ Draft v0.1 đến v0.6 và v0.7, duy trì 45/45 BRR |
| §6.12–6.13 đổi tiêu đề | Điều kiện cần đáp ứng trước khi huấn luyện; giữ nguyên ngưỡng và No-Go |
| §7.4 DEC-01 Email OTP | Chỉ demo sau kiểm thử Email OTP thực tế thành công, có minh chứng; SMS kiểm độc lập |
| §8.1 đoạn lặp | Xóa đoạn lặp về phạm vi ảnh hưởng, giữ ma trận RTM và cảnh báo test |

Các chỉnh sửa trong bản này đã được soạn để đưa lên branch và Pull Request hiện tại; chưa commit/push.

Sau khi hoàn thành chỉnh sửa, người thực hiện gửi lại reviewer để kiểm tra và nghiệm thu.

### 14.3. Hồ sơ xác nhận và bước tiếp theo

V0.5 ghi nhận lựa chọn nội bộ của Trưởng nhóm ngày 25/12; v0.6 sửa theo feedback 25/12. V0.7 chuẩn bị ngày 28/12, hoàn thiện ngày 29/12 sau họp, ghi nhận xác nhận đồng thuận cả nhóm do Trưởng nhóm cung cấp (§7.3), bổ sung 4 góp ý reviewer và làm rõ thẩm quyền PoC. Không giả biên bản hoặc chữ ký; không ghi nhận doanh nghiệp hay giảng viên đã phê duyệt.

Bước tiếp theo: đưa v0.7 vào branch hiện tại, ghi nhận quyết định nhóm tại Jira/PR #20, reviewer kiểm tra lại; sau approve/merge và hoàn thành bàn giao, chuyển PMP-56 Done. Đồng bộ BR/UR/MF, SRS/RTM PMP-51 và backlog phụ thuộc; điều kiện thiết kế/kỹ thuật/AI tiếp tục theo dõi tại các task tương ứng. Chưa có commit/push/approve/merge hoặc thay đổi Jira do việc chuẩn bị v0.7 này.

## 15. Checklist nghiệm thu tài liệu

### 15.1. Kiểm tra nội dung và chất lượng tài liệu (tự kiểm tra tài liệu)

- [x] Duy trì đủ 45 BRR, 13 DEC, 16 PEN; mã nội bộ không thay mã nguồn.
- [x] Phân biệt doanh nghiệp ứng dụng thực tế và nhà cung cấp giải pháp; truy vết benchmark FPT IS, Nestlé Việt Nam, Odoo và Docusign tới DEC/MF tại Mục 3.5, ghi rõ giới hạn minh chứng và policy đề xuất.
- [x] Đối chiếu bộ FR/MF/CORE/AI RQ và AC từ gói Odoo.zip; bổ sung nguồn và SHA-256.
- [x] Có bảng ánh xạ mã cục bộ PMP-33/34/35 tại Mục 8.3, nêu lỗi BRR-05 của PMP-35; không sửa tài liệu khác trong PR này.
- [x] Phân biệt Specified, Derived, Adopted for PoC (lịch sử), Approved for PoC, Pending và Confirmed.
- [x] Đồng bộ Mục 6 với Mục 7: OTP nội bộ/ngoài, tuần tự, thời hạn, cấp lại, thu hồi khi Signing, từ chối, chứng cứ, quyền, race và Odoo.
- [x] Bổ sung ma trận bốn vai trò và contract tích hợp; phân biệt nguồn/gap/test.
- [x] Sửa bảng trạng thái, chỉ số PEN, Mục 13.3 và lỗi trình bày.
- [x] Có kế hoạch dữ liệu AI, sàn, ngưỡng, quyền, protocol và No-Go.
- [x] Xử lý 4 góp ý reviewer 28/12 tại §5.8, §6.12–6.13, §7.4 và §8.1; đối chiếu nhất quán trạng thái nội bộ.
- [ ] Reviewer đối chiếu nội dung/RTM v0.7 và xác nhận thay đổi; các tài liệu con chưa đồng bộ hoàn toàn.
 
### 15.2. Kiểm tra feedback và sản phẩm bàn giao

- [x] Ghi rõ trạng thái Jira/PR phụ thuộc, PMP-29 In Review, PMP-40 Done và hạn chế; PMP-47/48/49 Tuấn tiếp nhận, giữ tác giả gốc.
- [x] Bảng 7.3 đủ DEC-01..13; nêu minh chứng nội bộ và giới hạn xác nhận.
- [x] Tách Core Go về chính sách/phạm vi, triển khai theo kế hoạch/điều kiện kỹ thuật, AI No-Go training và G0 tổng thể chưa Passed.
- [x] Có branch/PR #20, link Jira và phiên bản/changelog nhất quán.
- [x] Commit/push v0.6 và kiểm tra file trên PR #20 (commit 005802d; đối chiếu 27/12/2026).
- [x] Cập nhật thông tin bàn giao Jira và gửi lại reviewer (Description và comment tại PMP-56 ngày 26/12/2026).
- [ ] Commit/push v0.7 vào PR #20, cập nhật Jira và gửi lại reviewer.
- [ ] Reviewer chấp thuận v0.7, Leader merge và bàn giao theo quy trình; sau đó chuyển PMP-56 Done.
 
### 15.3. Điều kiện quyết định, G0 và runtime (theo dõi riêng)

- [x] 13/13 Approved for PoC theo xác nhận đồng thuận của Trưởng nhóm; 13 Resolved/3 Deferred.
- [ ] Lưu liên kết xác nhận quyết định nhóm vào Jira/PR hoặc biên bản họp thực tế; không yêu cầu doanh nghiệp tham chiếu phê duyệt.
- [ ] Đồng bộ SRS/RTM và tài liệu con theo baseline đã merge; kiểm tra điều kiện thiết kế/kỹ thuật theo kế hoạch triển khai.
- [ ] PMP-29/32/47/48/49 nghiệm thu theo nhiệm vụ tương ứng; PMP-55 xác định contract; không chặn đóng task phân tích chính sách vì AI thiếu dữ liệu.
- [ ] AI-01/02 đủ dữ liệu/permission (sàn, biến thể/lớp, test), schema/playbook, nhãn, protocol, ngưỡng và compute; G0 AI được chốt trước training.
- [ ] Các task triển khai kiểm thử từng kênh OTP, quyền, retry/race, checksum, chứng cứ, tích hợp và hồi quy, có actual/evidence.
- [ ] Không tuyên bố Gate G0 tổng thể Passed khi chưa đủ điều kiện bắt buộc.

Checklist quyết định, nghiệm thu tài liệu, merge và runtime tách riêng. PMP-56 hiện In Progress theo Jira rà sau họp 29/12; PR #20 Open, reviewer chưa approve v0.7. Sau khi nộp bản sửa, chuyển In Review theo quy trình khi được phép.

## 16. Kết luận

### 16.1. Nội dung được rà soát

V0.7 bảo toàn 45 BRR, 13 DEC, 16 PEN và RTM; 13/13 Approved for PoC theo xác nhận đồng thuận của Trưởng nhóm sau họp ngày 29/12, 13 Resolved/3 Deferred. Sửa bốn điểm Tuấn nêu trong review. Không đổi phương án nghiệp vụ, không hạ chuẩn AI, không giả xác nhận của doanh nghiệp/giảng viên hoặc kết quả test.

### 16.2. Công việc được tiếp tục

- **Sign core:** Go về chính sách/phạm vi PoC và Software Design; SRS/RTM, mô hình/luồng, quyền, test plan và contract tích hợp theo baseline.
- **Implementation nghiệp vụ:** Go về quyết định nội bộ, thực hiện theo kế hoạch sau review/merge và đáp ứng điều kiện thiết kế/kỹ thuật từng task; không chờ doanh nghiệp tham chiếu duyệt từng chính sách.
- **AI-01/02:** Conditional Go thiết kế/chuẩn bị dữ liệu; No-Go huấn luyện cho đến khi đủ điều kiện nguồn.
- Các task khảo sát/technical bootstrap hiện có giữ nguyên phạm vi; không tuyên bố MF/AI đã chạy end-to-end.

### 16.3. Điều kiện còn mở

- Ghi nhận liên kết quyết định nhóm, reviewer kiểm tra v0.7, merge và cập nhật PMP-56 đúng DoD.
- Chưa hoàn tất kiểm thử OTP từng kênh, ACL, race, idempotency, checksum, chứng cứ và tích hợp.
- 0/500 và 0/2.000 dữ liệu đủ điều kiện được xác minh theo báo cáo draft; schema, playbook, protocol, tài nguyên cần đánh giá.
- Các task phụ thuộc tiếp tục nghiệm thu riêng; đồng bộ SRS/RTM và backlog sau khi v0.7 được tích hợp.

### 16.4. Kết luận trạng thái

| Nội dung | Trạng thái |
|---|---|
| Phiên bản | v0.7 |
| Baseline quyết định nội bộ | 13/13 Approved for PoC |
| PEN | 13 Resolved / 3 Deferred |
| Xác nhận doanh nghiệp bên ngoài | Không bắt buộc đối với phạm vi đồ án tự chủ; không tuyên bố đã có |
| Sign core Software Design | Go |
| Sign core Implementation | Go về chính sách/phạm vi; theo kế hoạch sau review/merge và điều kiện kỹ thuật |
| AI-01 và AI-02 | Conditional Go thiết kế/chuẩn bị; No-Go train |
| Gate G0 | Core Go về chính sách/phạm vi; G0 tổng thể chưa Passed |
| Nghiệm thu tài liệu | Chờ reviewer Tuấn; PR #20 Open, Jira In Progress tại snapshot 29/12 |

**Kết luận cuối:** Chính sách PoC đã được nhóm thống nhất, đủ cơ sở đóng PMP-56 sau review/merge và hoàn thành bàn giao; không phụ thuộc xác nhận từng chính sách từ doanh nghiệp tham chiếu hoặc việc đã huấn luyện AI. Những công việc kiểm chứng kỹ thuật, dữ liệu/AI, tuân thủ và phạm vi production được quản lý theo nhiệm vụ/giai đoạn riêng.

## 17. Change Log

| Phiên bản | Ngày | Người phụ trách | Nội dung |
|---|---|---|---|
| v0.1 | 18/12/2026 | Trần Đình Thành | Khởi tạo bản Draft Business Rules Register, Decision Log, ma trận truy vết và danh sách Pending G0. |
| v0.2 | 19/12/2026 | Trần Đình Thành | Cập nhật tài liệu theo feedback lần 1 tại PMP-56 và PR #20. |
| v0.3 | 22/12/2026 | Trần Đình Thành | Cập nhật theo feedback review PR #20; bổ sung trạng thái nhiệm vụ phụ thuộc, chỉ số và checklist. |
| v0.4 | 25/12/2026 | Trần Đình Thành | Bổ sung nguồn FPT.eContract; đề xuất ký ảnh OTP SMS/Email cho PoC; phân biệt ký ảnh OTP với ký số. |
| v0.5 | 25/12/2026 | Trần Đình Thành | Chốt 13/13 quyết định PoC; chọn ký ảnh OTP, xác minh, ký tuần tự, thời hạn, cấp lại, thu hồi, chứng cứ, ACL, concurrency, giới hạn pháp lý, kiến trúc Odoo Community; quyết định No-Go huấn luyện AI-01/02 do chưa đủ dữ liệu; phân loại 16 PEN thành 11 mục đã xử lý trong PoC và 5 điều kiện deferred; cập nhật trạng thái Jira/GitHub và điều kiện chuyển sang Software Design/implementation. |
| v0.6 | 26/12/2026 | Trần Đình Thành | Hiệu chỉnh theo feedback ngày 25/12: Core Conditional Go cho thiết kế, implementation Pending xác nhận nghiệp vụ; OTP nội bộ/ngoài, lifecycle thu hồi/từ chối, ma trận quyền, 13 PEN Resolved/3 Deferred; đối chiếu RTM và source, snapshot Jira/PR, hợp đồng tích hợp và data plan AI; bỏ tham chiếu lưu Confluence theo quy trình hiện hành, giữ nguyên minh chứng và lịch sử. Bổ sung benchmark FPT IS, Nestlé Việt Nam, Odoo, Docusign và truy vết DEC/MF tại Mục 3.5; không đổi quyết định hoặc trạng thái G0. Ngày 27/12/2026 bổ sung minh chứng bàn giao thực tế và đánh dấu hai mục checklist đã thực hiện; giữ nguyên v0.6 và trạng thái chờ review. |
| v0.7 | 29/12/2026 | Trần Đình Thành | Hoàn thiện sau họp 29/12 (bản nháp 28/12); sửa 4 góp ý Tuấn tại PR #20 (§5.8, §6.12–6.13, §7.4 DEC-01, §8.1); ghi nhận đồng thuận nhóm theo xác nhận Trưởng nhóm, xác lập 13 Approved for PoC thay trạng thái Adopted lịch sử, làm rõ thẩm quyền nội bộ, Core Go về chính sách/phạm vi và điều kiện triển khai; không đổi nội dung 45 BRR, 13 DEC, 16 PEN hoặc ngưỡng AI; AI training No-Go, tổng thể G0 chưa Passed; chờ review/merge. |

**Nguyên tắc quản lý phiên bản:** Approved for PoC là quyết định nội bộ có phạm vi và căn cứ, không thay quyền dữ liệu, xác nhận pháp lý hoặc nghiệm thu. Tăng phiên bản không chứng minh code, test, PR approval/merge hoặc Gate G0 tổng thể Passed.
