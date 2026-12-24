# PMP-38 – Đặc tả yêu cầu đánh dấu sai khác điều khoản so với playbook đã duyệt (SIG-AI-02)

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Phân hệ | Sign |
| Mã nhiệm vụ | PMP-38 |
| Sprint | Sprint 2 |
| Business Requirement | SIG-BR-05 |
| User Requirement | SIG-UR-07 |
| Functional Requirement | SIG-FR-07 |
| Main Flow | SIG-MF-07 |
| Acceptance Criteria | SIG-AC-07 |
| Yêu cầu bổ sung | SIG-AI-02-RQ-01 đến SIG-AI-02-RQ-10 |
| Người thực hiện | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Trần Đình Thành |
| Deadline | 20/12/2026 |
| Phiên bản | v0.1 |
| Trạng thái | Draft |
| Baseline kỹ thuật | Odoo 19.0 Community |
| Gate | G0 — Pending |
| Phụ thuộc | PMP-48 (dữ liệu và khả thi AI-02), PMP-56 (chính sách nghiệp vụ G0); là đầu vào cho PMP-49 |

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

Chức năng này giúp người review đối chiếu nhanh từng điều khoản của hợp đồng với playbook đã được duyệt. Với mỗi điều kiện của playbook, AI đề nghị một trong bốn nhãn (compliant, deviation, missing, insufficient-context), kèm điều khoản nguồn và mức chắc chắn. Người review kiểm tra và quyết định cuối cùng.

Phân tích và đặc tả yêu cầu cho chức năng AI đánh dấu sai khác điều khoản của hợp đồng so với playbook đã được duyệt (SIG-AI-02), gồm người review được ủy quyền, tài liệu đầu vào, playbook có phiên bản, nhãn nghiệp vụ (compliant, deviation, missing, insufficient-context), cảnh báo, nguồn đối chiếu, cách xử lý kết quả sai hoặc không đủ tin cậy, cơ chế người review xác nhận, bảo mật và tiêu chí đánh giá.

Model AI chỉ đưa ra đề nghị kèm nguồn clause, playbook span và mức chắc chắn. Người review có quyền xem lại, sửa, từ chối hoặc chấp nhận. Chức năng không tự từ chối hợp đồng và không đưa tư vấn pháp lý.

Xây dựng cơ sở cho khảo sát dữ liệu (PMP-48), kết luận G0 (PMP-49), thiết kế và kiểm thử, đồng thời bảo đảm truy vết giữa Business Requirements, Business Rules, User Requirements, Main Flow, Functional Requirements, Acceptance Criteria và mười yêu cầu SIG-AI-02-RQ-01 đến RQ-10.

### 2.2. Phạm vi thực hiện (In Scope)

| STT | Nội dung |
|---|---|
| 1 | Xác định tác nhân, quyền và điều kiện kích hoạt chức năng kiểm tra điều khoản. |
| 2 | Xác định tài liệu đầu vào (clause của hợp đồng) và playbook đã duyệt có phiên bản, loại hợp đồng, điều kiện kiểm tra. |
| 3 | Đặc tả nhãn nghiệp vụ và loại sai khác theo từng điều kiện kiểm tra. |
| 4 | Đặc tả đầu ra: nhãn dự đoán, source clause, playbook span, confidence, cảnh báo, trạng thái và phiên bản. |
| 5 | Xử lý dữ liệu thiếu, playbook hết hiệu lực, kết quả không đủ tin cậy và người review từ chối đề xuất. |
| 6 | Cơ chế người review xem lại, sửa, từ chối và chấp nhận. |
| 7 | Yêu cầu bảo mật, phân quyền, vận hành nền và hết hiệu lực kết quả. |
| 8 | Phân tích luồng chính, luồng thay thế và ngoại lệ; vẽ Main Flow Diagram. |
| 9 | Phân rã yêu cầu chức năng và tiêu chí chấp nhận. |
| 10 | Tiêu chí đánh giá AI-02 liên kết với PMP-48 và PMP-49; xây dựng ma trận truy vết. |

### 2.3. Ngoài phạm vi (Out of Scope)

| STT | Nội dung | Yêu cầu liên quan |
|---|---|---|
| 1 | Huấn luyện, fine-tune và triển khai model AI. | Giai đoạn G1–G3 |
| 2 | Thu thập dữ liệu hợp đồng và playbook, kiểm tra giấy phép, khảo sát khả thi. | PMP-48 |
| 3 | Kết luận Go/No-Go và đánh giá tài nguyên phần cứng. | PMP-49 |
| 4 | Trích xuất thông tin và điều khoản quan trọng của hợp đồng. | SIG-FR-06, PMP-39 |
| 5 | Soạn, sửa hoặc phê duyệt nội dung playbook (là chính sách của người có thẩm quyền). | Chính sách G0 |
| 6 | Chuẩn bị hồ sơ, phát hành lời mời, thực hiện ký, hoàn thành, từ chối/thu hồi. | SIG-FR-01 đến SIG-FR-05 |
| 7 | Thiết kế cơ sở dữ liệu, lập trình Custom Addon. | Giai đoạn thiết kế và lập trình |
| 8 | Tư vấn pháp lý hoặc xác nhận giá trị pháp lý của hợp đồng và chữ ký. | Chính sách G0 |

## 3. Tác nhân, vai trò, Input và Output

### 3.1. Tác nhân và vai trò

| Tác nhân | Phân loại | Vai trò và trách nhiệm |
|---|---|---|
| Người chuẩn bị hợp đồng | Chính | Yêu cầu kiểm tra điều khoản khi chuẩn bị hồ sơ (SIG-MF-01) và xem lại kết quả. |
| Người review được ủy quyền | Chính | So sánh, sửa, từ chối hoặc chấp nhận đề nghị của AI theo quyền. |
| Người ký có quyền xem | Liên quan | Xem kết quả tại bước xem xét trước ký (SIG-MF-03) theo quyền được cấp. |
| Người có thẩm quyền duyệt playbook | Liên quan | Xác nhận playbook, phiên bản, loại hợp đồng và điều kiện kiểm tra. AI không thay thế vai trò này. |
| Model AI nội bộ | Hệ thống | Tạo đề nghị so sánh clause với playbook; không tự từ chối hợp đồng, không sửa playbook. |

Quyền được áp dụng theo từng thao tác, không cấp toàn bộ quyền cho mọi tác nhân. Batch chỉ chạy theo lịch và phạm vi đã duyệt.

### 3.2. Dữ liệu đầu vào (Input)

| STT | Dữ liệu | Mô tả | Ràng buộc |
|---|---|---|---|
| 1 | Clause của hợp đồng | Điều khoản trích từ hợp đồng đúng phiên bản, kèm text và page spans. | Xác định đúng phiên bản và checksum; scan kém là ca khó. |
| 2 | Playbook đã duyệt | Tập điều kiện kiểm tra theo loại hợp đồng. | Có phiên bản, còn hiệu lực, do người có thẩm quyền xác nhận. |
| 3 | Loại hợp đồng | Loại hợp đồng để chọn playbook áp dụng. | Phải khớp phạm vi áp dụng của playbook. |
| 4 | Điều kiện kiểm tra | Từng điều kiện của playbook cần đối chiếu. | Gắn với playbook span và phiên bản. |
| 5 | Hồ sơ/phạm vi yêu cầu | Hồ sơ hoặc tập hồ sơ được yêu cầu kiểm tra. | Server kiểm tra quyền của người yêu cầu. |
| 6 | Người yêu cầu | Người kích hoạt chức năng. | Còn quyền tại thời điểm yêu cầu và khi chấp nhận. |
| 7 | Idempotency key | Khóa chống tạo job trùng. | Gắn với input, source và model version. |
| 8 | Phiên bản model | Checkpoint nội bộ đã qua G2. | Có model registry và checksum. |

### 3.3. Dữ liệu đầu ra (Output)

| STT | Dữ liệu | Mô tả |
|---|---|---|
| 1 | Danh sách điều kiện kiểm tra | Mỗi điều kiện kèm nhãn dự đoán: compliant, deviation, missing hoặc insufficient-context. |
| 2 | Nguồn đối chiếu | Source clause (trang/đoạn trong hợp đồng) và playbook span tương ứng. |
| 3 | Confidence | Mức chắc chắn của từng nhãn. |
| 4 | Cảnh báo | Cảnh báo ca khó, playbook hết hiệu lực hoặc thiếu ngữ cảnh. |
| 5 | Trạng thái kết quả | proposed, abstained, failed, accepted, rejected, expired. |
| 6 | Thông tin truy vết | input_snapshot, cutoff, model_version, source version, playbook version, schema version. |
| 7 | Quyết định người review | Chấp nhận, sửa hoặc từ chối kèm lý do và người thực hiện. |
| 8 | Mã theo dõi job | Mã theo dõi tiến trình xử lý nền. |

### 3.4. Điều kiện trước (Preconditions)

- Kích hoạt: Người dùng yêu cầu gợi ý tại SIG-MF-01 hoặc SIG-MF-03; batch chỉ được chạy theo lịch và phạm vi đã duyệt.
- G0 và G1 đã chốt; model đã qua G2 và có checkpoint nội bộ.
- Nguồn và người yêu cầu còn quyền; dữ liệu đáp ứng schema và cutoff.
- Playbook đã được người có thẩm quyền xác nhận, có phiên bản và còn hiệu lực.

### 3.5. Điều kiện sau (Postconditions)

- Có kết quả proposed, abstained hoặc failed; hoặc quyết định accepted/rejected có truy vết.
- Không thay chứng từ khi model lỗi hoặc người dùng chưa chấp nhận.
- Đề nghị cũ chuyển expired khi nguồn đổi, playbook đổi phiên bản hoặc quyền bị thu hồi.

### 3.6. Nhãn nghiệp vụ và loại sai khác

Với mỗi điều kiện kiểm tra của playbook, model đề nghị đúng một trong bốn nhãn (SIG-AI-02-RQ-01, RQ-04). Nhãn do người có thẩm quyền gán khi chuẩn bị dữ liệu huấn luyện; model không tự tạo nhãn mới.

| Nhãn | Ý nghĩa | Khi nào gán | Người review làm gì |
|---|---|---|---|
| compliant | Điều khoản của hợp đồng phù hợp với điều kiện playbook. | Tìm thấy clause tương ứng và nội dung đáp ứng điều kiện. | Xem lại nguồn, chấp nhận nếu đúng. |
| deviation | Có điều khoản tương ứng nhưng sai khác so với điều kiện playbook. | Tìm thấy clause tương ứng nhưng nội dung không đáp ứng điều kiện. | Đối chiếu clause với playbook, chấp nhận hoặc sửa. |
| missing | Hợp đồng không có điều khoản tương ứng với điều kiện playbook. | Không tìm thấy clause nào tương ứng điều kiện. | Kiểm tra lại toàn văn (kể cả phụ lục) trước khi chấp nhận. |
| insufficient-context | Không đủ ngữ cảnh để kết luận phù hợp hay sai khác. | Clause tham chiếu nội dung không có trong dữ liệu đầu vào hoặc quá mơ hồ. | Bổ sung ngữ cảnh hoặc xử lý thủ công. |

**Ví dụ minh họa** (điều kiện giả định, không phải playbook thật): điều kiện "Hợp đồng áp dụng pháp luật Việt Nam".

| Nội dung hợp đồng | Nhãn đề nghị |
|---|---|
| "Hợp đồng này được điều chỉnh bởi pháp luật Việt Nam." | compliant |
| "Hợp đồng này được điều chỉnh bởi pháp luật Singapore." | deviation |
| Hợp đồng không có điều khoản nào về luật áp dụng. | missing |
| "Luật áp dụng theo Điều khoản chung của bên cung cấp" nhưng Điều khoản chung không có trong dữ liệu đầu vào. | insufficient-context |

Chỉ dùng bốn nhãn trên đúng như REQUIREMENTS.md. Nhãn nghiệp vụ của từng điều kiện khác với trạng thái của đề nghị (proposed, abstained, ... ở mục 11). Khi model không đủ căn cứ, kết quả là trạng thái abstained, không phải nhãn thứ năm.

### 3.7. Trường dữ liệu đầu ra

Tên trường là tên logic phục vụ phân tích (SIG-AI-02-RQ-04), không phải tên field Odoo đã được thiết kế.

**Trường của từng điều kiện kiểm tra:**

| Trường | Ý nghĩa | Kiểu logic | Bắt buộc |
|---|---|---|---|
| condition_id | Mã điều kiện kiểm tra của playbook. | text | Có |
| playbook_version | Phiên bản playbook đang so sánh. | text | Có |
| playbook_span | Đoạn playbook chứa điều kiện. | vị trí/đoạn trích | Có |
| source_clause | Điều khoản hợp đồng được đối chiếu (trang, vị trí). | vị trí/đoạn trích | Có, trừ nhãn missing |
| predicted_label | Nhãn đề nghị: compliant, deviation, missing, insufficient-context. | enum | Có, trừ khi abstained |
| confidence | Mức độ chắc chắn của nhãn dự đoán. Chỉ sử dụng làm căn cứ đánh giá đối với kết quả có trạng thái proposed; không dùng làm căn cứ kết luận khi trạng thái abstained. | số | Có khi proposed |
| status | proposed hoặc abstained. | enum | Có |
| abstain_reason | Lý do hệ thống không đưa ra nhãn dự đoán (không đủ căn cứ, confidence dưới ngưỡng hoặc playbook không áp dụng). | text | Bắt buộc khi abstained |
| warnings | Danh sách cảnh báo kèm theo (mục 3.8). | danh sách | Không |
| review | Thông tin người review, quyết định, nhãn cuối cùng và lý do từ chối hoặc chỉnh sửa. | nhóm trường | Sau khi review |
| reviewer_id | Mã người review thực hiện quyết định. | text | Khi review |
| reviewed_at | Thời điểm người review thực hiện quyết định. | datetime | Khi review |
| reviewer_label | Nhãn cuối cùng do người review xác nhận hoặc chỉnh sửa. | enum | Khi review và chấp nhận |
| reviewer_reason | Lý do người review chỉnh sửa hoặc từ chối đề xuất. | text | Bắt buộc khi chỉnh sửa hoặc từ chối |

**Trường của cả lần chạy:**

| Trường | Ý nghĩa |
|---|---|
| job_id | Mã theo dõi job. |
| input_snapshot | Bản chụp đầu vào gắn với hợp đồng và playbook. |
| cutoff | Mốc thời điểm của dữ liệu. |
| model_version | Phiên bản model/checkpoint. |
| source_version | Phiên bản hợp đồng. |
| playbook_version | Phiên bản playbook. |
| schema_version | Phiên bản schema điều kiện kiểm tra. |
| run_status | requested, queued, running, proposed, abstained, failed, expired. |
| requester | Người yêu cầu. |
| permission_snapshot | Quyền của người yêu cầu tại thời điểm tạo job. |
| tokenizer_version | Phiên bản tokenizer của model. |
| input_hash | Hash của đầu vào (hợp đồng và playbook). |
| requested_at, finished_at | Thời điểm yêu cầu và hoàn tất. |

Với nhãn missing, `source_clause` để trống vì không có điều khoản tương ứng; hệ thống cần ghi rõ phạm vi đã tìm kiếm (toàn văn, kể cả phụ lục).

### 3.8. Các loại cảnh báo

| Mã | Loại cảnh báo | Khi nào phát sinh | Hệ thống xử lý | Liên quan |
|---|---|---|---|---|
| SIG-WRN-07-01 | Ca khó nghiệp vụ | Phủ định kép; ngoại lệ trong phụ lục; điều khoản tương đương dùng từ khác. | Gắn cảnh báo vào điều kiện, giảm niềm tin hoặc abstain; không tự bỏ guardrail. | SIG-AF-07-01, RQ-05 |
| SIG-WRN-07-02 | Playbook hết hiệu lực | Playbook quá hạn hiệu lực khi kiểm tra dữ liệu (S02); hoặc playbook đổi phiên bản sau khi đã chốt snapshot. | Playbook quá hạn: không so sánh, trả lý do và yêu cầu playbook hợp lệ. Playbook đổi phiên bản sau snapshot: kết quả cũ chuyển expired. | SIG-AF-07-01, SIG-AF-07-02, RQ-05 |
| SIG-WRN-07-03 | Thiếu ngữ cảnh | Clause tham chiếu nội dung không có trong dữ liệu. | Đề nghị insufficient-context kèm lý do. | SIG-AF-07-01, RQ-05 |
| SIG-WRN-07-04 | Nhiều clause ứng viên | Có nhiều clause cùng tương ứng một điều kiện, hoặc mâu thuẫn nhau. | Liệt kê các clause ứng viên kèm nguồn; người review chọn. | SIG-EX-07-04 |
| SIG-WRN-07-05 | Độ tin cậy thấp | Confidence dưới ngưỡng đã khóa. | Trạng thái abstained; yêu cầu xem lại thủ công. | SIG-EX-07-03, RQ-04 |
| SIG-WRN-07-06 | Playbook không áp dụng | Loại hợp đồng nằm ngoài phạm vi áp dụng của playbook. | Hệ thống không thực hiện phân loại; chuyển trạng thái abstained và lưu lý do. | SIG-EX-07-03, RQ-02 |


Các mã SIG-WRN-07-xx là mã phân rã đề xuất của nhóm.

**Nguồn tham chiếu:** REQUIREMENTS.md – Phân hệ Sign, bản chuyển thể ngày 16/12/2026, mục 5, mục 13.2, SIG-MF-07, SIG-AC-07 và SIG-AI-02-RQ-01 đến RQ-10.

## 4. Business Requirements và Business Rules

### 4.1. Business Requirement – SIG-BR-05

**Tên yêu cầu:** Hỗ trợ đánh dấu sai khác điều khoản của hợp đồng so với playbook đã duyệt bằng AI.

**Mô tả đề xuất:**

Hệ thống cần hỗ trợ người review được ủy quyền phát hiện nhanh các điều khoản của hợp đồng phù hợp, sai khác, thiếu hoặc chưa đủ ngữ cảnh so với playbook đã được duyệt, bằng model do nhóm tự huấn luyện, có nguồn đối chiếu và mức chắc chắn, trong đó con người luôn là bên xác nhận cuối cùng.

**Mục tiêu nghiệp vụ:**

- Giảm thời gian đối chiếu thủ công giữa hợp đồng và playbook trước khi gửi hoặc ký.
- Bảo đảm mỗi nhận định của AI kiểm chứng được qua source clause và playbook span.
- Hạn chế sai sót của AI bằng cơ chế abstain, cảnh báo và xác nhận của người review.
- Không tự từ chối hợp đồng, không đưa tư vấn pháp lý và không làm thay đổi chứng từ gốc khi chưa có xác nhận hợp lệ.

**Truy vết:** SIG-BR-05 → SIG-UR-07 → SIG-MF-07 → SIG-FR-07 → SIG-AC-07.

Mã SIG-BR-05 theo mô tả nhiệm vụ PMP-38 trên Jira (dùng chung với PMP-39 cho hai chức năng AI), cần đối chiếu với Business Requirement tương ứng trước khi xác nhận.

### 4.2. Business Rules Register

Quy ước trạng thái:

- Specified: Quy tắc đã được nêu trong tài liệu nguồn.
- Derived: Quy tắc được phân tích từ các yêu cầu hoặc chuẩn liên quan.
- Pending G0: Nội dung hoặc chính sách chi tiết chưa được xác nhận.
- Confirmed: Quy tắc đã được người có thẩm quyền xác nhận.

| Mã BRR | Tên quy tắc | Nội dung quy tắc | Nguồn tham chiếu | Trạng thái xác nhận |
|---|---|---|---|---|
| SIG-BRR-07-01 | AI chỉ đề nghị | Kết quả của AI chỉ là đề nghị. Người review là người xem, sửa, từ chối hoặc chấp nhận. Hệ thống không được dùng prompt, ảnh chụp màn hình hay kết quả ghi cứng để chứng minh AI đạt yêu cầu. | SIG-AI-02-RQ-08, SIG-AC-07 | Specified |
| SIG-BRR-07-02 | Nguồn và độ chắc chắn | Mỗi điều kiện phải kèm nhãn, source clause, playbook span và confidence. | SIG-AI-02-RQ-04 | Specified |
| SIG-BRR-07-03 | Playbook đã duyệt | Chỉ so sánh với playbook có phiên bản, loại hợp đồng và điều kiện kiểm tra do người có thẩm quyền xác nhận. | SIG-AI-02-RQ-01, SIG-MF-07 bước 1 | Specified |
| SIG-BRR-07-04 | AI không tạo policy | AI không tạo, sửa hoặc coi playbook đề xuất là chính sách thật; không dùng output model làm ground truth. | SIG-AI-02-RQ-01, Project Context | Derived |
| SIG-BRR-07-05 | Nhãn nghiệp vụ | Mỗi điều kiện được gán một trong bốn nhãn: compliant, deviation, missing, insufficient-context. | SIG-AI-02-RQ-01, RQ-04 | Specified |
| SIG-BRR-07-06 | Thiếu dữ kiện và abstain | Khi thiếu dữ liệu, hệ thống báo rõ lý do và không tự đoán nhãn. Khi AI không đủ chắc chắn, hoặc playbook không áp dụng được cho loại hợp đồng này, kết quả ở trạng thái abstained. | SIG-MF-07 bước 2, 5; RQ-02, RQ-04 | Specified |
| SIG-BRR-07-07 | Hết hiệu lực | Kết quả cũ mất hiệu lực (expired) khi hợp đồng đổi phiên bản, playbook hết hiệu lực hoặc đổi phiên bản, hoặc khi quyền bị thu hồi. Hệ thống không áp kết quả của bản cũ vào bản mới. | SIG-AI-02-RQ-05, RQ-09, SIG-MF-07 bước 8 | Specified |
| SIG-BRR-07-08 | Tách đề nghị khỏi chứng từ | Giữ trạng thái đề nghị và chứng từ gốc riêng. Áp dụng kết quả phải qua quyền, version check, validator và xác nhận con người. | SIG-AI-02-RQ-08 | Specified |
| SIG-BRR-07-09 | Không tự từ chối, không tư vấn pháp lý | AI không được tự từ chối hợp đồng và không đưa tư vấn pháp lý. Người phụ trách xem xét kết quả trước khi gửi hoặc ký. | SIG-AI-02-RQ-08, SIG-MF-07 bước 7 | Specified |
| SIG-BRR-07-10 | Model tự học, vận hành nội bộ | Model do nhóm tự huấn luyện, vận hành nội bộ; không dùng API ngoài để thay phần học. | SIG-AI-02-RQ-02, RQ-09 | Specified |
| SIG-BRR-07-11 | Feedback và nhãn | Feedback chỉ vào bộ dữ liệu phiên bản sau khi đã review; nhãn chuẩn do người gán, không suy từ output model. | SIG-MF-07 bước 8, RQ-01 | Specified |
| SIG-BRR-07-12 | Nội dung và phê duyệt playbook | Nội dung playbook, người duyệt, phạm vi loại hợp đồng và hiệu lực. | SIG-AI-02-RQ-01 | Pending G0 |
| SIG-BRR-07-13 | Ngưỡng và abstain | Ngưỡng nhóm Classification và ngưỡng abstain được khóa từ G0 trước khi huấn luyện; không hạ sau khi mở test. | SIG-AI-02-RQ-07 | Pending G0 |
| SIG-BRR-07-14 | Quyền xem và chấp nhận | Quyền xem, sửa, chấp nhận kết quả AI theo group và vai trò. | SIG-AI-02-RQ-08, RQ-09 | Pending G0 |

Các mã SIG-BRR-07-01 đến SIG-BRR-07-14 là mã phân rã đề xuất của nhóm, đánh số theo phạm vi SIG-UR-07, cần đồng bộ với Business Rules Register chung của dự án (PMP-56).

### 4.3. Chính sách nghiệp vụ cần xác nhận tại G0

| Mã | Chính sách | Nội dung cần xác nhận | Liên quan PMP-56 | Trạng thái |
|---|---|---|---|---|
| G0-AI02-01 | Playbook | Nội dung, phiên bản, loại hợp đồng áp dụng, hiệu lực và người duyệt playbook. | Có mục playbook AI-02, DEC-13, PEN-14 | Pending |
| G0-AI02-02 | Nhãn nghiệp vụ | Định nghĩa bốn nhãn, rubric gán nhãn và cách kiểm tra nhãn chủ quan. | DEC-13; rubric và kiểm tra nhãn chưa có trong danh sách Pending của DEC-13 (đề xuất bổ sung) | Pending |
| G0-AI02-03 | Ngưỡng và abstain | Ngưỡng Classification, ngưỡng abstain, quy tắc reject khi playbook không áp dụng, timeout và số lần retry. | DEC-13, PEN-15 | Pending |
| G0-AI02-04 | Quyền với kết quả AI | Ai là người review được ủy quyền; ai được xem và chấp nhận. | DEC-08, PEN-08 | Pending |
| G0-AI02-05 | Dữ liệu huấn luyện | Nguồn, giấy phép và quyền sử dụng hợp đồng và playbook. | DEC-13, PEN-14; khảo sát tại PMP-48 | Pending |
| G0-AI02-06 | Phần cứng và kiến trúc | RAM/VRAM/CPU và kiến trúc model chạy nội bộ. | DEC-13, PEN-15; Kết luận tại PMP-49 | Pending |
| G0-AI02-07 | Thẩm quyền xác nhận G0 | Người có thẩm quyền xác nhận trước khi huấn luyện. | PEN-16 | Pending |

### 4.4. Ánh xạ sang Business Rules Register của PMP-56

| Mã BRR cục bộ | Quy tắc tương ứng trong PMP-56 |
|---|---|
| SIG-BRR-07-01, 07-09 | SIG-G0-BRR-40 |
| SIG-BRR-07-02, 07-05 | SIG-G0-BRR-39 |
| SIG-BRR-07-03, 07-04, 07-12 | SIG-G0-BRR-38 |
| SIG-BRR-07-06 | SIG-G0-BRR-45 |
| SIG-BRR-07-07 | SIG-G0-BRR-42 |
| SIG-BRR-07-08, 07-14 | SIG-G0-BRR-41 |
| SIG-BRR-07-10 | SIG-G0-BRR-43 |
| SIG-BRR-07-11, 07-13 | Chưa có quy tắc tương ứng trực tiếp; chính sách xử lý tại SIG-G0-DEC-13 |

Mã SIG-G0-BRR-xx của PMP-56 là mã quản lý chung; mã SIG-BRR-07-xx là mã phân rã cục bộ của tài liệu này. Quy tắc dừng G0 khi thiếu dữ liệu (SIG-G0-BRR-44) được thể hiện tại SIG-FR-07-09.

Các chính sách trên cần được đối chiếu và thống nhất với PMP-56. Không tự đặt giá trị mặc định hoặc xem các chính sách đề xuất là đã được phê duyệt.

## 5. User Requirements

### 5.1. SIG-UR-07 – Đánh dấu sai khác điều khoản so với playbook đã duyệt

| Thuộc tính | Nội dung |
|---|---|
| Mã yêu cầu | SIG-UR-07 |
| Tên yêu cầu | Đánh dấu sai khác điều khoản so với playbook đã duyệt |
| Business Requirement | SIG-BR-05 |
| Tác nhân chính | Người chuẩn bị hợp đồng; Người review được ủy quyền |
| Main Flow | SIG-MF-07 |
| Functional Requirement | SIG-FR-07 |
| Acceptance Criteria | SIG-AC-07 |
| Yêu cầu bổ sung | SIG-AI-02-RQ-01 đến SIG-AI-02-RQ-10 |
| Trạng thái | Draft |

### 5.2. User Story

Là người review được ủy quyền, tôi muốn hệ thống đánh dấu các điều khoản của hợp đồng phù hợp, sai khác, thiếu hoặc chưa đủ ngữ cảnh so với playbook đã duyệt, kèm điều khoản nguồn, đoạn playbook và mức chắc chắn để tôi kiểm tra nhanh, sửa hoặc từ chối trước khi hợp đồng được gửi hoặc ký.

### 5.3. Nhu cầu người dùng

Người review cần có khả năng:

- Yêu cầu kiểm tra điều khoản tại màn hình chuẩn bị hoặc xem xét trước ký.
- Biết playbook nào, phiên bản nào đang được dùng để so sánh.
- Xem từng điều kiện kèm nhãn, điều khoản nguồn, đoạn playbook và mức chắc chắn.
- Biết điều kiện nào AI không đủ căn cứ hoặc playbook không áp dụng.
- Sửa, từ chối (kèm lý do) hoặc chấp nhận từng đề nghị.
- Theo dõi tiến trình xử lý nền và vẫn làm việc bình thường khi AI lỗi.

### 5.4. Kết quả mong đợi

Người review có kết quả kiểm tra kiểm chứng được qua nguồn, rõ điều kiện nào sai khác, thiếu hoặc không chắc, và quyết định cuối cùng được lưu có truy vết mà không làm thay đổi chứng từ gốc khi chưa chấp nhận.

User Story và nội dung SIG-UR-07 là bản diễn giải đề xuất, cần đối chiếu với User Requirement tương ứng trên Jira.

## 6. Main Flow và Alternative Flow

### 6.1. Main Flow – SIG-MF-07

| Thuộc tính | Nội dung |
|---|---|
| Mã luồng | SIG-MF-07 |
| Tên luồng | Đánh dấu sai khác điều khoản so với playbook đã duyệt |
| Tác nhân chính | Người chuẩn bị hợp đồng, người review được ủy quyền, người ký có quyền xem |
| Kích hoạt | Người dùng yêu cầu gợi ý tại SIG-MF-01/03; batch chỉ chạy theo lịch và phạm vi đã duyệt |
| Tiền điều kiện | G0/G1 đã chốt; model qua G2, có checkpoint nội bộ; nguồn và người yêu cầu còn quyền; dữ liệu đáp ứng schema/cutoff |
| Yêu cầu liên quan | SIG-FR-07, SIG-AI-02-RQ-01 đến RQ-10 và chuẩn AI chung |
| Hậu điều kiện | Có kết quả proposed/abstained/failed hoặc quyết định accepted/rejected có truy vết; không thay chứng từ khi model lỗi hoặc người dùng chưa chấp nhận |

### 6.2. Chi tiết luồng chính

| Bước | Nội dung theo REQUIREMENTS.md | Thao tác người dùng | Phản hồi hệ thống |
|---|---|---|---|
| S01 | Chọn hồ sơ/phạm vi; server xác minh quyền và chốt snapshot của clause và playbook có phiên bản, loại hợp đồng, điều kiện kiểm tra do người có thẩm quyền xác nhận. | Chọn hồ sơ hoặc phạm vi cần kiểm tra. | Kiểm tra quyền tại máy chủ; chốt snapshot clause và playbook gắn với phiên bản. |
| S02 | Kiểm tra schema/chất lượng dữ liệu, tính feature tại cutoff; thiếu dữ kiện thì trả reason, không bịa target. | Không có (hệ thống xử lý). | Xác nhận dữ liệu và playbook hợp lệ hoặc trả lý do thiếu dữ kiện. |
| S03 | Tạo prediction request với idempotency key, input/source/model version; đưa job vào queue và trả mã theo dõi. | Yêu cầu kiểm tra và theo dõi tiến trình. | Tạo request chống trùng, đưa job vào queue, trả mã theo dõi. |
| S04 | Worker kiểm tra lại nguồn/quyền rồi chạy checkpoint do sinh viên huấn luyện (clause–policy pair classifier/NLI, calibration, reject khi playbook không áp dụng). | Không có (xử lý nền). | Kiểm tra lại quyền và nguồn; chạy model nội bộ. |
| S05 | Validate kết quả và ngưỡng đã khóa; tạo đề nghị gồm danh sách điều kiện, nhãn dự đoán, source clause, playbook span, confidence; không đủ chắc thì abstain. | Không có. | Tạo đề nghị ở trạng thái proposed hoặc abstained, kèm cảnh báo. |
| S06 | Hiển thị dữ liệu gốc, gợi ý, bằng chứng, mức chắc chắn; người dùng so sánh, sửa hoặc từ chối với lý do. | Xem, so sánh, sửa hoặc từ chối kèm lý do; hoặc chấp nhận. | Hiển thị đầy đủ; ghi nhận lựa chọn; từ chối thì ghi trạng thái rejected. |
| S07 | Khi chấp nhận, kiểm tra lại quyền/version/validator; đúng ranh giới SIG-MF-01/03: người phụ trách xem xét trước gửi/ký, không tự từ chối hợp đồng hoặc đưa tư vấn pháp lý. | Xác nhận chấp nhận. | Kiểm tra lại quyền, version, validator; ghi accepted với một hiệu ứng duy nhất. |
| S08 | Lưu quyết định (accepted hoặc rejected) và artifact/source trace; đổi nguồn hoặc thu hồi quyền làm đề nghị cũ expired; feedback vào dữ liệu phiên bản sau khi đã review. | Không có. | Lưu quyết định và truy vết; đánh dấu expired khi cần. |

### 6.3. Alternative Flow

#### SIG-AF-07-01 – Ca khó nghiệp vụ

| Thuộc tính | Nội dung |
|---|---|
| Bước phát sinh | S02, S04, S05 |
| Điều kiện | Phủ định kép; ngoại lệ trong phụ lục; điều khoản tương đương dùng từ khác; playbook hết hiệu lực; thiếu ngữ cảnh. |
| Xử lý hệ thống | Trả cảnh báo, unknown hoặc đề nghị phù hợp; playbook hết hiệu lực thì không so sánh và trả lý do; không bỏ guardrail. |
| Xử lý người dùng | Xem lại kỹ, chọn nhãn đúng hoặc nhập thủ công. |
| Điểm quay lại | S06 (hoặc kết thúc khi playbook hết hiệu lực) |
| Kết quả | Người review quyết định trên dữ liệu có cảnh báo rõ ràng. |
| Business Rule | SIG-BRR-07-06, SIG-BRR-07-07 |

#### SIG-AF-07-02 – Nguồn, quyền hoặc playbook đã thay đổi

| Thuộc tính | Nội dung |
|---|---|
| Bước phát sinh | S04, S07, S08 |
| Điều kiện | Nguồn đổi phiên bản, playbook đổi phiên bản hoặc quyền bị thu hồi, kể cả khi job đang chạy. |
| Xử lý hệ thống | Dừng hoặc đánh dấu expired; không áp kết quả từ snapshot cũ vào bản mới. |
| Xử lý người dùng | Yêu cầu chạy lại trên bản mới nếu còn quyền. |
| Điểm quay lại | S01 |
| Kết quả | Không có kết quả cũ nào được áp dụng. |
| Business Rule | SIG-BRR-07-07 |

#### SIG-AF-07-03 – Model timeout, down hoặc OOM

| Thuộc tính | Nội dung |
|---|---|
| Bước phát sinh | S04 |
| Điều kiện | Model timeout, ngừng hoạt động hoặc hết bộ nhớ. |
| Xử lý hệ thống | Job ở trạng thái failed có mã theo dõi; retry chống trùng; luồng nghiệp vụ gốc vẫn dùng được. |
| Xử lý người dùng | Đối chiếu thủ công hoặc yêu cầu lại. |
| Điểm quay lại | S03 (khi yêu cầu lại) |
| Kết quả | Chứng từ gốc không bị thay đổi. |
| Business Rule | SIG-BRR-07-08, SIG-BRR-07-10 |

#### SIG-AF-07-04 – Chấp nhận đồng thời hoặc gửi lại

| Thuộc tính | Nội dung |
|---|---|
| Bước phát sinh | S03, S07 |
| Điều kiện | Hai người cùng chấp nhận hoặc request bị gửi lại. |
| Xử lý hệ thống | Chỉ tạo một hiệu ứng nghiệp vụ duy nhất; người còn lại nhận conflict hoặc kết quả đã áp. |
| Xử lý người dùng | Tải lại để xem kết quả hiện hành. |
| Điểm quay lại | S06 |
| Kết quả | Không có kết quả trùng. |
| Business Rule | SIG-BRR-07-08 |

### 6.4. Ngoại lệ bổ sung

| Mã | Điều kiện | Xử lý đề xuất | Nguồn |
|---|---|---|---|
| SIG-EX-07-01 | Người yêu cầu không có quyền với hồ sơ. | Từ chối thao tác tại máy chủ, kể cả khi gọi trực tiếp. | S01, RQ-09 |
| SIG-EX-07-02 | Thiếu dữ kiện: thiếu clause, playbook không có phiên bản hoặc không khớp loại hợp đồng. | Trả lý do thiếu dữ kiện; không bịa nhãn; cho phép đối chiếu thủ công. | S02, RQ-01 |
| SIG-EX-07-03 | Confidence dưới ngưỡng, không đủ căn cứ hoặc playbook không áp dụng cho loại hợp đồng này. | Trạng thái abstained kèm lý do; yêu cầu xem lại thủ công. | S05, RQ-02, RQ-04 |
| SIG-EX-07-04 | Nhiều clause cùng là ứng viên cho một điều kiện, hoặc các clause mâu thuẫn nhau. | Cảnh báo, liệt kê các clause ứng viên kèm nguồn; người review chọn. | S05, RQ-04, RQ-05 |
| SIG-EX-07-05 | Người review từ chối đề nghị. | Trạng thái rejected, bắt buộc có lý do; không áp dụng kết quả; vẫn lưu truy vết. | S06 |

Các mã AF và EX là mã phân rã đề xuất. Bốn nhánh AF được lấy trực tiếp từ SIG-MF-07 trong REQUIREMENTS.md; các mã EX là phân tích bổ sung. Các loại cảnh báo được gom tại mục 3.8.

## 7. Main Flow Diagram

Sơ đồ thể hiện tám bước chính của SIG-MF-07 và các nhánh xử lý khi không có quyền, thiếu dữ kiện hoặc playbook hết hiệu lực, nguồn/quyền/playbook thay đổi, model lỗi, không đủ căn cứ, người review từ chối và xung đột khi chấp nhận. Nhánh REJECTED và ACCEPTED được tách riêng và cùng đi vào bước S08 để lưu quyết định.

![Main Flow Diagram - SIG-MF-07](diagrams/PMP-38-SIG-MF-07.svg)

**Hình 1. Main Flow Diagram – SIG-MF-07: Đánh dấu sai khác điều khoản so với playbook đã duyệt.**

Sơ đồ kết thúc khi quyết định được lưu kèm truy vết, không bao gồm việc huấn luyện model, soạn playbook hoặc quyết định ký.

Các điểm kiểm tra lại quyền, version, playbook và validator khi chấp nhận là chi tiết phân tích bổ sung từ các ràng buộc của tài liệu nguồn.

## 8. Functional Requirements

### 8.1. Yêu cầu chức năng tổng quát

**SIG-FR-07:** Hệ thống phải hỗ trợ đánh dấu sai khác điều khoản so với playbook đã duyệt bằng model sinh viên tự huấn luyện, có nguồn, đánh giá và kiểm tra quyền theo mục 13.

Nguồn: REQUIREMENTS.md, mục 5.

### 8.2. Phân rã Functional Requirements

| Mã FR | Tên chức năng | Main Flow | Business Rules |
|---|---|---|---|
| SIG-FR-07-01 | Chốt phạm vi, kiểm tra quyền và snapshot clause, playbook | S01 | SIG-BRR-07-03, 07-08, 07-14 |
| SIG-FR-07-02 | Kiểm tra schema, chất lượng dữ liệu và hiệu lực playbook | S02 | SIG-BRR-07-03, 07-06, 07-07 |
| SIG-FR-07-03 | Tạo request và job xử lý nền chống trùng | S03 | SIG-BRR-07-10 |
| SIG-FR-07-04 | Phân loại clause–policy bằng checkpoint tự huấn luyện | S04 | SIG-BRR-07-05, 07-10 |
| SIG-FR-07-05 | Validate kết quả, tạo đề nghị, abstain và reject | S05 | SIG-BRR-07-02, 07-05, 07-06, 07-13 |
| SIG-FR-07-06 | Hiển thị và xử lý quyết định của người review | S06 | SIG-BRR-07-01, 07-08, 07-09 |
| SIG-FR-07-07 | Kiểm tra lại và áp dụng kết quả đã chấp nhận | S07 | SIG-BRR-07-04, 07-08, 07-09 |
| SIG-FR-07-08 | Lưu quyết định, truy vết, hết hiệu lực và feedback | S08 | SIG-BRR-07-07, 07-11 |
| SIG-FR-07-09 | Đánh giá và bằng chứng nghiệm thu AI | Nghiệm thu | SIG-BRR-07-01, 07-11, 07-12, 07-13 |

### 8.3. SIG-FR-07-01 – Chốt phạm vi, kiểm tra quyền và snapshot

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Xác định đúng hồ sơ, người yêu cầu có quyền, bản hợp đồng và playbook cụ thể mà AI sẽ so sánh. |
| Tác nhân | Người chuẩn bị hợp đồng; hệ thống. |
| Input | Hồ sơ hoặc phạm vi, người yêu cầu, clause của hợp đồng, playbook, loại hợp đồng. |
| Output | Snapshot gắn với phiên bản và checksum hợp đồng, phiên bản playbook, điều kiện kiểm tra. |
| Tham số nghiệp vụ | Mã hồ sơ, mã phiên bản, checksum, mã playbook, phiên bản playbook, mã người yêu cầu. |
| Tiền điều kiện | Có hợp đồng và playbook đã duyệt; người yêu cầu còn quyền. |
| Quy tắc xử lý | Kiểm tra quyền tại máy chủ; chốt snapshot gắn đúng phiên bản. |
| Hậu điều kiện | Có snapshot làm đầu vào cho các bước sau. |
| Ngoại lệ | Không có quyền; nguồn hoặc playbook đang thay đổi. |
| Xử lý ngoại lệ | Từ chối thao tác không có quyền; yêu cầu chọn phiên bản ổn định. |
| Acceptance Criteria | SIG-AC-07-01, SIG-AC-07-09 |
| Nguồn | SIG-MF-07 bước 1; SIG-AI-02-RQ-01, RQ-04, RQ-09 |

### 8.4. SIG-FR-07-02 – Kiểm tra schema, chất lượng dữ liệu và hiệu lực playbook

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Bảo đảm dữ liệu và playbook đủ điều kiện xử lý, không suy đoán khi thiếu dữ kiện. |
| Tác nhân | Hệ thống. |
| Input | Snapshot, schema điều kiện kiểm tra, cutoff. |
| Output | Kết quả hợp lệ hoặc lý do thiếu dữ kiện / playbook hết hiệu lực. |
| Tham số nghiệp vụ | Phiên bản schema, cutoff, hiệu lực playbook, loại hợp đồng. |
| Tiền điều kiện | Có snapshot. |
| Quy tắc xử lý | Kiểm tra schema và chất lượng; playbook không có phiên bản, hết hiệu lực hoặc không khớp loại hợp đồng thì trả lý do; không bịa target. |
| Hậu điều kiện | Chỉ dữ liệu hợp lệ mới được đưa vào xử lý. |
| Ngoại lệ | Thiếu clause, playbook hết hiệu lực, văn bản rỗng hoặc scan kém. |
| Xử lý ngoại lệ | Trả lý do và cảnh báo; cho phép đối chiếu thủ công. |
| Acceptance Criteria | SIG-AC-07-02, SIG-AC-07-06 |
| Nguồn | SIG-MF-07 bước 2; SIG-AI-02-RQ-01, RQ-05 |

### 8.5. SIG-FR-07-03 – Tạo request và job xử lý nền chống trùng

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Chạy xử lý lâu ở nền, không tạo kết quả trùng khi gửi lại. |
| Tác nhân | Người yêu cầu; hệ thống. |
| Input | Snapshot hợp lệ, idempotency key. |
| Output | Prediction request, mã theo dõi, trạng thái chờ/đang chạy/hoàn tất/thất bại. |
| Tham số nghiệp vụ | Idempotency key, input/source/model version, timeout, số lần retry. |
| Tiền điều kiện | Dữ liệu hợp lệ. |
| Quy tắc xử lý | Tạo request gắn phiên bản; đưa job vào queue; trả mã theo dõi. |
| Hậu điều kiện | Có job được theo dõi. |
| Ngoại lệ | Gửi lại cùng khóa; timeout. |
| Xử lý ngoại lệ | Không tạo job hoặc hiệu ứng trùng; timeout chuyển failed. |
| Acceptance Criteria | SIG-AC-07-03, SIG-AC-07-10 |
| Nguồn | SIG-MF-07 bước 3; SIG-AI-02-RQ-09 |

Giá trị timeout và số lần retry là Pending G0 (G0-AI02-03).

### 8.6. SIG-FR-07-04 – Phân loại clause–policy bằng checkpoint tự huấn luyện

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Gán nhãn từng điều kiện bằng model nhóm tự huấn luyện, chạy nội bộ. |
| Tác nhân | Worker và model nội bộ. |
| Input | Snapshot clause, điều kiện playbook, phiên bản model. |
| Output | Với mỗi điều kiện: nhãn compliant/deviation/missing/insufficient-context, source clause, playbook span; kết quả reject khi playbook không áp dụng. |
| Tham số nghiệp vụ | Model version, checkpoint checksum, phiên bản playbook, schema version. |
| Tiền điều kiện | Nguồn, quyền và playbook còn hiệu lực; model đã qua G2. |
| Quy tắc xử lý | Worker kiểm tra lại nguồn/quyền rồi chạy checkpoint nội bộ (clause–policy pair classifier/NLI, calibration); không gọi API ngoài thay phần học. Mã huấn luyện, objective/loss, cấu hình, seed, checksum artifact và checkpoint/adapter thay đổi phải được lưu để tái lập. |
| Hậu điều kiện | Có kết quả thô chờ validate. |
| Ngoại lệ | Nguồn/quyền/playbook đã đổi; model timeout, down hoặc OOM. |
| Xử lý ngoại lệ | Dừng hoặc expired; job failed có mã theo dõi, retry chống trùng. |
| Acceptance Criteria | SIG-AC-07-04, SIG-AC-07-09, SIG-AC-07-10, SIG-AC-07-11 |
| Nguồn | SIG-MF-07 bước 4; SIG-AI-02-RQ-02, RQ-09 |

### 8.7. SIG-FR-07-05 – Validate kết quả, tạo đề nghị, abstain và reject

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Tạo đề nghị có nguồn và độ chắc chắn; không đủ căn cứ hoặc playbook không áp dụng thì abstain. |
| Tác nhân | Hệ thống. |
| Input | Kết quả thô của model, ngưỡng đã khóa. |
| Output | Danh sách điều kiện kèm nhãn, source clause, playbook span và confidence theo cấu trúc tại mục 3.7; cảnh báo theo mục 3.8; trạng thái proposed hoặc abstained. |
| Tham số nghiệp vụ | Ngưỡng Classification, ngưỡng abstain, input_snapshot, cutoff, model/source/playbook/schema version. |
| Tiền điều kiện | Có kết quả thô. |
| Quy tắc xử lý | Validate theo ngưỡng; gắn nguồn và confidence cho từng điều kiện; phát hiện ca khó và clause ứng viên mâu thuẫn; không đủ chắc thì abstained. |
| Hậu điều kiện | Có đề nghị ở trạng thái proposed hoặc abstained. |
| Ngoại lệ | Confidence thấp; playbook không áp dụng; ca khó; nhiều clause ứng viên. |
| Xử lý ngoại lệ | Abstained hoặc cảnh báo; không bỏ guardrail. |
| Acceptance Criteria | SIG-AC-07-05, SIG-AC-07-06 |
| Nguồn | SIG-MF-07 bước 5; SIG-AI-02-RQ-04, RQ-05, RQ-07 |

### 8.8. SIG-FR-07-06 – Hiển thị và xử lý quyết định của người review

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Cho phép người review so sánh, sửa, từ chối hoặc chấp nhận đề nghị. |
| Tác nhân | Người review được ủy quyền; người chuẩn bị hợp đồng. |
| Input | Đề nghị, dữ liệu gốc, lựa chọn của người dùng. |
| Output | Quyết định của người review, nhãn dự đoán ban đầu của AI, nhãn cuối cùng sau review và thông tin truy vết gồm người thực hiện, thời điểm, lý do chỉnh sửa hoặc từ chối. |
| Tham số nghiệp vụ | Mã đề nghị, mã người review, quyết định review, nhãn dự đoán ban đầu, nhãn cuối cùng, thời điểm review và lý do chỉnh sửa hoặc từ chối. |
| Tiền điều kiện | Có đề nghị; người dùng có quyền xem. |
| Quy tắc xử lý | Hiển thị dữ liệu gốc, gợi ý, bằng chứng và mức chắc chắn; giữ đề nghị tách khỏi chứng từ gốc. Khi người review chỉnh sửa, lưu riêng predicted_label và reviewer_label, không ghi đè kết quả AI ban đầu; ghi nhận reviewer_id, reviewed_at và reviewer_reason. Từ chối bắt buộc có lý do. |
| Hậu điều kiện | Quyết định được ghi nhận, chứng từ gốc chưa bị thay đổi. |
| Ngoại lệ | Người dùng từ chối; không có quyền. |
| Xử lý ngoại lệ | Ghi trạng thái rejected kèm lý do và không áp dụng kết quả; từ chối thao tác không có quyền. |
| Acceptance Criteria | SIG-AC-07-07, SIG-AC-07-11 |
| Nguồn | SIG-MF-07 bước 6; SIG-AI-02-RQ-08 |

### 8.9. SIG-FR-07-07 – Kiểm tra lại và áp dụng kết quả đã chấp nhận

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Chỉ áp dụng kết quả khi còn hợp lệ, đúng ranh giới nghiệp vụ. |
| Tác nhân | Người review được ủy quyền; hệ thống. |
| Input | Quyết định chấp nhận. |
| Output | Kết quả accepted hoặc thông báo conflict/expired. |
| Tham số nghiệp vụ | Phiên bản nguồn, phiên bản playbook, quyền hiện hành, validator. |
| Tiền điều kiện | Có đề nghị được người dùng chọn chấp nhận. |
| Quy tắc xử lý | Kiểm tra lại quyền, version và validator; áp dụng trong ranh giới SIG-MF-01/03 là người phụ trách xem xét trước khi gửi hoặc ký; không tự từ chối hợp đồng, không đưa tư vấn pháp lý. |
| Hậu điều kiện | Có đúng một hiệu ứng nghiệp vụ duy nhất. |
| Ngoại lệ | Nguồn/quyền/playbook đổi; chấp nhận đồng thời. |
| Xử lý ngoại lệ | Conflict hoặc expired; không áp kết quả. |
| Acceptance Criteria | SIG-AC-07-08, SIG-AC-07-09 |
| Nguồn | SIG-MF-07 bước 7; SIG-AI-02-RQ-08, RQ-09 |

### 8.10. SIG-FR-07-08 – Lưu quyết định, truy vết, hết hiệu lực và feedback

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Lưu vết quyết định (accepted hoặc rejected) và quản lý vòng đời kết quả. |
| Tác nhân | Hệ thống. |
| Input | Quyết định, artifact/source trace. |
| Output | Bản ghi quyết định, trạng thái cuối, feedback cho dataset phiên bản sau. |
| Tham số nghiệp vụ | Người quyết định, thời điểm, nhãn cũ/mới, mã snapshot, phiên bản playbook. |
| Tiền điều kiện | Có quyết định accepted hoặc rejected. |
| Quy tắc xử lý | Lưu truy vết cho cả accepted và rejected; đánh dấu expired khi nguồn, playbook đổi hoặc quyền bị thu hồi; feedback chỉ vào bộ dữ liệu phiên bản sau khi đã review. |
| Hậu điều kiện | Truy ngược được ai quyết định gì trên snapshot nào. |
| Ngoại lệ | Nguồn, playbook đổi hoặc quyền bị thu hồi sau khi lưu. |
| Xử lý ngoại lệ | Đề nghị cũ chuyển expired. |
| Acceptance Criteria | SIG-AC-07-09 |
| Nguồn | SIG-MF-07 bước 8; SIG-AI-02-RQ-01, RQ-09 |

### 8.11. SIG-FR-07-09 – Đánh giá và bằng chứng nghiệm thu AI

| Thuộc tính | Đặc tả |
|---|---|
| Mục tiêu | Chứng minh model đạt yêu cầu bằng dữ liệu và đánh giá độc lập. |
| Tác nhân | Nhóm thực hiện; Reviewer. |
| Input | Tập dữ liệu, tập test độc lập, baseline, ablation, checkpoint. |
| Output | Báo cáo metric, so sánh baseline/ablation, phân tích lỗi, ca tích hợp. |
| Tham số nghiệp vụ | Ngưỡng Classification, quy mô dữ liệu, số ca tích hợp. |
| Tiền điều kiện | G0 chốt; có checkpoint. |
| Quy tắc xử lý | Áp dụng chuẩn AI chung: split chống leakage, hai baseline, hai ablation, metric/slices/CI, 30 ca tích hợp, tối thiểu 20 lỗi được phân tích. |
| Hậu điều kiện | Có bằng chứng nghiệm thu chạy lại được từ checkout sạch. |
| Ngoại lệ | Chưa đủ dữ liệu hoặc thiếu artifact. |
| Xử lý ngoại lệ | Dừng tại G0, ghi No-Go hoặc Pending; không dựng dataset/test để đạt số lượng. |
| Acceptance Criteria | SIG-AC-07-12 |
| Nguồn | SIG-AI-02-RQ-03, RQ-06, RQ-07, RQ-10 |

### 8.12. Ràng buộc triển khai

- Kiểm tra quyền tại máy chủ, không chỉ giới hạn thao tác trên giao diện, kể cả RPC, tải file, export và job.
- Kết quả AI gắn với phiên bản nguồn, phiên bản playbook, schema và model xác định.
- Không áp dụng kết quả của snapshot cũ cho phiên bản nguồn hoặc playbook mới.
- Model AI không tự từ chối hợp đồng, không sửa playbook và không đưa tư vấn pháp lý.
- Xử lý nền có idempotency, timeout, retry và trạng thái failed.
- Không tự triển khai chính sách nghiệp vụ chưa được xác nhận tại G0.
- Không dùng API ngoài để thay phần học của model.

Các tham số trong mục 8 là tham số nghiệp vụ ở mức phân tích yêu cầu, không phải tên trường hoặc kiểu dữ liệu Odoo đã được thiết kế chính thức.

## 9. Acceptance Criteria

### 9.1. Tiêu chí chấp nhận tổng quát

**SIG-AC-07:** Đáp ứng mười RQ của SIG-AI-02, ngưỡng nhóm Classification đã khóa từ G0, các ca khó có dữ liệu thật/benchmark thích hợp và 30 ca tích hợp; có checkpoint học được và bằng chứng so sánh baseline/ablation. Không nghiệm thu bằng prompt, screenshot hoặc output ghi cứng.

Nguồn: REQUIREMENTS.md, SIG-MF-07.

### 9.2. Tiêu chí chấp nhận chi tiết

| Mã AC | Given – Điều kiện | When – Thao tác | Then – Kết quả mong đợi |
|---|---|---|---|
| SIG-AC-07-01 | Người yêu cầu không có quyền với hồ sơ. | Yêu cầu kiểm tra, kể cả gọi trực tiếp. | Hệ thống từ chối tại máy chủ. |
| SIG-AC-07-02 | Thiếu clause, hoặc playbook không có phiên bản/không khớp loại hợp đồng. | Yêu cầu kiểm tra. | Hệ thống trả lý do thiếu dữ kiện; không bịa nhãn. |
| SIG-AC-07-03 | Một yêu cầu đã được tạo. | Gửi lại cùng idempotency key. | Không tạo job hoặc hiệu ứng trùng. |
| SIG-AC-07-04 | Có checkpoint do nhóm huấn luyện và artifact huấn luyện (mã, cấu hình, seed, checksum). | Chạy phân loại. | Dùng checkpoint nội bộ; không có lời gọi dịch vụ AI bên ngoài thay phần học. |
| SIG-AC-07-05 | Model có kết quả. | Tạo đề nghị. | Mỗi điều kiện có nhãn, source clause, playbook span, confidence và thông tin phiên bản; không đủ căn cứ hoặc playbook không áp dụng thì abstained. |
| SIG-AC-07-06 | Có ca khó: phủ định kép, ngoại lệ trong phụ lục, điều khoản tương đương từ khác, playbook hết hiệu lực, thiếu ngữ cảnh. | Chạy phân loại. | Trả cảnh báo/unknown hoặc đề nghị phù hợp; có kết quả mong đợi cho từng nhóm và cho ít nhất hai điều kiện khó cùng xuất hiện. |
| SIG-AC-07-07 | Có đề nghị hiển thị. | Người review sửa, từ chối hoặc chấp nhận. | Hiển thị dữ liệu gốc, gợi ý, bằng chứng, độ chắc chắn; từ chối bắt buộc có lý do và không áp dụng kết quả; không tự từ chối hợp đồng hay đưa tư vấn pháp lý. |
| SIG-AC-07-08 | Có người chấp nhận. | Chấp nhận đề nghị (kể cả hai người đồng thời). | Kiểm tra lại quyền, version, validator; chỉ một hiệu ứng duy nhất; người còn lại nhận conflict. |
| SIG-AC-07-09 | Nguồn đổi phiên bản, playbook đổi phiên bản hoặc quyền bị thu hồi. | Chấp nhận hoặc xem kết quả cũ. | Kết quả cũ expired và không được áp dụng. |
| SIG-AC-07-10 | Model timeout, down hoặc OOM. | Chạy job. | Job failed có mã theo dõi; retry chống trùng; luồng nghiệp vụ gốc vẫn dùng được. |
| SIG-AC-07-11 | Hồ sơ có dùng kết quả hỗ trợ từ AI. | Model đưa ra đề nghị. | Model không tự từ chối hợp đồng, không sửa playbook, không đưa tư vấn pháp lý. |
| SIG-AC-07-12 | Hoàn thành chuẩn bị nghiệm thu AI. | Đánh giá theo mục 9.6. | Đạt ngưỡng Classification, hơn baseline, có 30 ca tích hợp, ≥20 lỗi được phân tích, chạy lại được từ checkout sạch. |

### 9.3. Nghiệm thu tài liệu PMP-38 (phạm vi của nhiệm vụ này)

Tài liệu PMP-38 được xem là hoàn thành bản nháp khi có đủ và nhất quán:

- Business Rules có mã và nguồn tham chiếu; chính sách chưa chốt giữ Pending.
- Main Flow Diagram và mô tả chi tiết từng bước SIG-MF-07; tiền điều kiện và hậu điều kiện.
- Functional Requirements có Input, Output, tham số, ràng buộc và Acceptance Criteria.
- Đầu vào, đầu ra, nguồn đối chiếu, tiêu chí đánh giá và cơ chế xác nhận của con người.
- Ma trận truy vết và đối chiếu đủ SIG-AI-02-RQ-01 đến RQ-10.
- Version và Change Log; reviewer kiểm tra trước khi chuyển Done.
- Không cam kết độ chính xác chưa được kiểm chứng.

### 9.4. Nghiệm thu AI theo các gate G0–G4 (ngoài phạm vi PMP-38)

SIG-AC-07, SIG-AC-07-04 và SIG-AC-07-12 chỉ được xem là đạt khi hoàn thành các gate huấn luyện và đánh giá thực tế (dữ liệu, checkpoint, baseline, ablation, đánh giá độc lập, ca tích hợp). Các nội dung này thuộc các nhiệm vụ sau (PMP-48, PMP-49 và giai đoạn triển khai), không thuộc nghiệm thu tài liệu PMP-38. Thiếu artifact hoặc một gate G0..G4 thì AI chưa đạt.

| Cổng | Bằng chứng bắt buộc |
|---|---|
| G0 – Chốt bài toán | FR/MF/RQ, nguồn cụ thể, chính sách chưa chốt, data feasibility, protocol, ngưỡng và hardware được Leader duyệt. |
| G1 – Dữ liệu | Dataset và hướng dẫn gán nhãn, manifest/checksum, split IDs, leakage audit, phân bố, agreement. |
| G2 – Model | Mã train/infer/eval, checkpoint, cấu hình, seed, 2 baseline, 2 ablation, CI/slice/phân tích lỗi. |
| G3 – Tích hợp | Migration/API/UI/queue, 30 ca, quyền/version/idempotency, model down, vận hành. |
| G4 – Nghiệm thu | Demo end-to-end 7 luồng, tái lập từ checkout sạch, rollback, bằng chứng mạng chỉ nội bộ; Leader tích hợp repo gốc. |

### 9.5. Trạng thái kiểm thử

| Nội dung | Trạng thái |
|---|---|
| Phân tích tiêu chí chấp nhận | Draft |
| Xác nhận chính sách G0 | Pending |
| Thiết kế test case | Chưa thực hiện |
| Huấn luyện và đánh giá model | Chưa thực hiện |
| Kiểm thử trên Odoo | Chưa thực hiện |
| Kết quả nghiệm thu thực tế | Chưa có |

PMP-38 thuộc giai đoạn phân tích yêu cầu. Các kết quả mong đợi trên không phải kết quả kiểm thử thực tế.

### 9.6. Tiêu chí đánh giá AI-02 (nhóm Classification)

Các ngưỡng là yêu cầu đề bài, chưa phải kết quả đo. Chỉ được điều chỉnh qua G0 trước khi huấn luyện, không hạ sau khi mở tập test.

| Tiêu chí | Yêu cầu | Nguồn |
|---|---|---|
| Quy mô dữ liệu | Tối thiểu 2.000 đối tượng độc lập | SIG-AI-02-RQ-03 |
| Phân bố lớp | Tối thiểu 100 mẫu mỗi lớp nghiệp vụ và 30 mẫu test mỗi lớp (DATA-04) | SIG-AI-02-RQ-03; Project Context |
| Chia dữ liệu | Mặc định train 70%, validation 15%, test 15%; cùng hợp đồng hoặc playbook ở một split; chia trước augmentation; bản trùng hash hoặc paraphrase cùng nguồn không chia sang cả train và test; không tune ngưỡng hay chọn checkpoint bằng tập test | SIG-AI-02-RQ-03; DATA-03 |
| Nhãn | Nhãn và rationale do người có thẩm quyền gán; không suy nhãn từ output model; tối thiểu 20% mẫu có hai người gán độc lập, báo cáo agreement và cách xử lý bất đồng; tập test do người đánh giá xác nhận | SIG-AI-02-RQ-01; DATA-02 |
| Baseline | 2: rule keyword và frozen NLI/model nền; cùng split, input, candidate pool | SIG-AI-02-RQ-06 |
| Ablation | Tối thiểu 2 (EXP-03) | SIG-AI-02-RQ-06 |
| Chất lượng | Macro F1 ≥ 0,75; recall từng lớp ≥ 0,60; cải thiện baseline mạnh nhất ≥ 5 điểm phần trăm; nộp metric chính/phụ, CI/slices; báo cáo PR-AUC cho lớp hiếm, Brier/ECE và coverage khi abstain | SIG-AI-02-RQ-07; Project Context mục 8 |
| Hiệu chỉnh | ECE ≤ 0,10 nếu model xuất xác suất | Project Context mục 8 |
| Ca tích hợp | Tối thiểu 30 ca, gồm đủ: happy path, thiếu dữ liệu, OOD/cold-start, mâu thuẫn, score thấp/abstain, không có quyền, nguồn đổi version, retry trùng, lỗi model, người dùng từ chối; hai ca khó phải có test data và kết quả mong đợi (SYS-05) | SIG-AI-02-RQ-10 |
| Phân tích lỗi | Tối thiểu 20 lỗi model | SIG-AI-02-RQ-10 |
| Vận hành nội bộ | Chạy offline, không API ngoài; áp dụng SYS-01..04 và LOCAL-01..03 | SIG-AI-02-RQ-09 |
| Thiếu dữ liệu | Dừng G0, ghi No-Go/Pending; không dựng test để đạt số lượng | SIG-AI-02-RQ-03 |
| Dữ liệu tổng hợp | Chỉ bổ sung train, stress test và fixture; không dùng tập test toàn dữ liệu tự sinh theo chính rule mà model đang học | DATA-01 |
| Ca khó và OOD | Test gồm nhóm mới, nhãn hiếm, dữ liệu thiếu, thay đổi phân bố và unknown/OOD khi cần | DATA-04 |
| Báo cáo | Metric overall và theo slice khó, confusion matrix, CI 95% bootstrap, ba seed khi có ngẫu nhiên; nộp experiment_protocol.md trước khi chạy | EXP-01, EXP-04 |

Ngưỡng và các mã DATA, EXP, SYS, LOCAL đã được đối chiếu với AI_REQUIREMENTS_STANDARD.md, mục 3 đến mục 7.

**Liên kết với nhiệm vụ khác:** PMP-48 khảo sát có đủ dữ liệu, quyền sử dụng, playbook, nhãn và schema để đạt các ngưỡng trên hay không, đồng thời đề xuất protocol đánh giá. PMP-49 tổng hợp kết quả PMP-47 và PMP-48 cùng tài nguyên, kiến trúc và tích hợp để đề xuất Go/No-Go G0. Tài liệu này xác định nội dung cần đo; PMP-48 và PMP-49 xác định có đo được và đạt được hay không.

## 10. Requirements Traceability Matrix

### 10.1. Ma trận truy vết tổng quát

| BR | UR | MF | FR | RQ | AC |
|---|---|---|---|---|---|
| SIG-BR-05 | SIG-UR-07 | SIG-MF-07 | SIG-FR-07 | SIG-AI-02-RQ-01 đến RQ-10 | SIG-AC-07 |

### 10.2. Ma trận truy vết chi tiết

| Business Rule | User Requirement | Main Flow/Step | Functional Requirement | Acceptance Criteria |
|---|---|---|---|---|
| SIG-BRR-07-01 | SIG-UR-07 | SIG-MF-07/S06 | SIG-FR-07-06, SIG-FR-07-09 | SIG-AC-07-07, SIG-AC-07-12 |
| SIG-BRR-07-02 | SIG-UR-07 | SIG-MF-07/S05 | SIG-FR-07-05 | SIG-AC-07-05 |
| SIG-BRR-07-03 | SIG-UR-07 | SIG-MF-07/S01, S02 | SIG-FR-07-01, SIG-FR-07-02 | SIG-AC-07-01, SIG-AC-07-02 |
| SIG-BRR-07-04 | SIG-UR-07 | SIG-MF-07/S07 | SIG-FR-07-07 | SIG-AC-07-11 |
| SIG-BRR-07-05 | SIG-UR-07 | SIG-MF-07/S04, S05 | SIG-FR-07-04, SIG-FR-07-05 | SIG-AC-07-05 |
| SIG-BRR-07-06 | SIG-UR-07 | SIG-MF-07/S02, S05 | SIG-FR-07-02, SIG-FR-07-05 | SIG-AC-07-02, SIG-AC-07-05 |
| SIG-BRR-07-07 | SIG-UR-07 | SIG-MF-07/S02, S07, S08 | SIG-FR-07-02, 07-07, 07-08 | SIG-AC-07-06, SIG-AC-07-09 |
| SIG-BRR-07-08 | SIG-UR-07 | SIG-MF-07/S01, S06, S07 | SIG-FR-07-01, 07-06, 07-07 | SIG-AC-07-01, 07-07, 07-08 |
| SIG-BRR-07-09 | SIG-UR-07 | SIG-MF-07/S06, S07 | SIG-FR-07-06, SIG-FR-07-07 | SIG-AC-07-07, SIG-AC-07-11 |
| SIG-BRR-07-10 | SIG-UR-07 | SIG-MF-07/S03, S04 | SIG-FR-07-03, SIG-FR-07-04 | SIG-AC-07-03, SIG-AC-07-04 |
| SIG-BRR-07-11 | SIG-UR-07 | SIG-MF-07/S08 | SIG-FR-07-08, SIG-FR-07-09 | SIG-AC-07-09, SIG-AC-07-12 |
| SIG-BRR-07-12 | SIG-UR-07 | SIG-MF-07/S01, S02 | SIG-FR-07-01, SIG-FR-07-02 | SIG-AC-07-02 |
| SIG-BRR-07-13 | SIG-UR-07 | SIG-MF-07/S05 | SIG-FR-07-05, SIG-FR-07-09 | SIG-AC-07-05, SIG-AC-07-12 |
| SIG-BRR-07-14 | SIG-UR-07 | SIG-MF-07/S01, S06 | SIG-FR-07-01, SIG-FR-07-06 | SIG-AC-07-01, SIG-AC-07-07 |

### 10.3. Đối chiếu SIG-AI-02-RQ-01 đến RQ-10

| Mã RQ | Nội dung | Functional Requirement phủ | Acceptance Criteria |
|---|---|---|---|
| SIG-AI-02-RQ-01 | Dữ liệu và nhãn: clause, playbook có phiên bản, điều kiện kiểm tra, nhãn bốn loại do người gán | SIG-FR-07-01, 07-02, 07-08 | SIG-AC-07-02 |
| SIG-AI-02-RQ-02 | Model tự học: pair classifier/NLI, calibration, reject, artifact huấn luyện | SIG-FR-07-04, 07-05 | SIG-AC-07-04 |
| SIG-AI-02-RQ-03 | Quy mô và split | SIG-FR-07-09 | SIG-AC-07-12 |
| SIG-AI-02-RQ-04 | Output và giải thích | SIG-FR-07-01, 07-05 | SIG-AC-07-05 |
| SIG-AI-02-RQ-05 | Độ khó bắt buộc | SIG-FR-07-02, 07-05 | SIG-AC-07-06 |
| SIG-AI-02-RQ-06 | So sánh công bằng | SIG-FR-07-09 | SIG-AC-07-12 |
| SIG-AI-02-RQ-07 | Chất lượng định lượng | SIG-FR-07-05, 07-09 | SIG-AC-07-12 |
| SIG-AI-02-RQ-08 | Gắn vào nghiệp vụ | SIG-FR-07-06, 07-07 | SIG-AC-07-07, 07-08, 07-11 |
| SIG-AI-02-RQ-09 | Chạy nội bộ và vận hành | SIG-FR-07-01, 07-03, 07-04, 07-07, 07-08 | SIG-AC-07-03, 07-09, 07-10 |
| SIG-AI-02-RQ-10 | Bằng chứng nghiệm thu | SIG-FR-07-09 | SIG-AC-07-12 |

### 10.4. Truy vết Alternative Flow, ngoại lệ và cảnh báo

| Mã luồng | Main Flow | Functional Requirement | Acceptance Criteria |
|---|---|---|---|
| SIG-AF-07-01 | SIG-MF-07/S02, S04, S05 | SIG-FR-07-02, SIG-FR-07-05 | SIG-AC-07-06 |
| SIG-AF-07-02 | SIG-MF-07/S04, S07, S08 | SIG-FR-07-04, 07-07, 07-08 | SIG-AC-07-09 |
| SIG-AF-07-03 | SIG-MF-07/S04 | SIG-FR-07-03, SIG-FR-07-04 | SIG-AC-07-10 |
| SIG-AF-07-04 | SIG-MF-07/S03, S07 | SIG-FR-07-03, SIG-FR-07-07 | SIG-AC-07-03, SIG-AC-07-08 |
| SIG-EX-07-01 | SIG-MF-07/S01 | SIG-FR-07-01 | SIG-AC-07-01 |
| SIG-EX-07-02 | SIG-MF-07/S02 | SIG-FR-07-02 | SIG-AC-07-02 |
| SIG-EX-07-03 | SIG-MF-07/S05 | SIG-FR-07-05 | SIG-AC-07-05 |
| SIG-EX-07-04 | SIG-MF-07/S05 | SIG-FR-07-05 | SIG-AC-07-06 |
| SIG-EX-07-05 | SIG-MF-07/S06 | SIG-FR-07-06 | SIG-AC-07-07 |
| SIG-WRN-07-01 | SIG-MF-07/S05 | SIG-FR-07-05 | SIG-AC-07-06 |
| SIG-WRN-07-02 | SIG-MF-07/S02, S04 | SIG-FR-07-02, SIG-FR-07-04 | SIG-AC-07-06, SIG-AC-07-09 |
| SIG-WRN-07-03 | SIG-MF-07/S05 | SIG-FR-07-05 | SIG-AC-07-06 |
| SIG-WRN-07-04 | SIG-MF-07/S05 | SIG-FR-07-05 | SIG-AC-07-06 |
| SIG-WRN-07-05 | SIG-MF-07/S05 | SIG-FR-07-05 | SIG-AC-07-05 |
| SIG-WRN-07-06 | SIG-MF-07/S05 | SIG-FR-07-05 | SIG-AC-07-05 |

### 10.5. Thống kê yêu cầu

| Thành phần | Số lượng |
|---|---:|
| Business Requirement | 1 |
| Business Rules phân rã | 14 |
| User Requirement | 1 |
| Main Flow | 1 |
| Bước trong Main Flow | 8 |
| Alternative Flow | 4 |
| Ngoại lệ bổ sung | 5 |
| Functional Requirement tổng quát | 1 |
| Functional Requirements phân rã | 9 |
| Acceptance Criteria tổng quát | 1 |
| Acceptance Criteria phân rã | 12 |
| Yêu cầu bảo mật và vận hành | 9 |
| Yêu cầu SIG-AI-02-RQ được đối chiếu | 10 |
| Chính sách cần xác nhận G0 | 7 |
| Nhãn nghiệp vụ | 4 |
| Loại cảnh báo | 6 |

### 10.6. Đánh giá khả năng truy vết

Ma trận được xây dựng nhằm bảo đảm mỗi Business Rule có liên kết với User Requirement, bước nghiệp vụ, Functional Requirement và Acceptance Criteria tương ứng, và mỗi yêu cầu SIG-AI-02-RQ-01 đến RQ-10 được phủ bởi ít nhất một Functional Requirement.

Các yêu cầu phụ thuộc chính sách G0 cần được cập nhật sau khi chính sách được xác nhận. Các mã phân rã cần được đồng bộ với Software Requirements Specification chung của dự án.

Khả năng truy vết ở giai đoạn này mới được thể hiện trong tài liệu phân tích, chưa xác nhận truy vết đến thiết kế, mã nguồn hoặc kết quả kiểm thử.

## 11. Trạng thái và vòng đời kết quả AI

| Trạng thái | Ý nghĩa | Phát sinh tại |
|---|---|---|
| requested | Người dùng đã gửi yêu cầu; server đã kiểm tra quyền. | S01 |
| queued | Request đã vào hàng đợi, có mã theo dõi. | S03 |
| running | Worker đang chạy checkpoint. | S04 |
| proposed | AI đã tạo đề nghị, chờ người review xem lại. | S05 |
| abstained | AI không đủ căn cứ hoặc playbook không áp dụng; không đưa nhãn, yêu cầu xử lý thủ công. | S05 |
| failed | Job lỗi (timeout, down, OOM); có mã theo dõi. | S04 |
| accepted | Người review chấp nhận (có thể sau khi sửa), đã qua kiểm tra lại quyền/version/validator. | S07 |
| rejected | Người review từ chối, bắt buộc có lý do; không áp dụng kết quả. | S06 |
| expired | Nguồn, playbook đổi phiên bản hoặc quyền bị thu hồi; kết quả không còn hiệu lực. | S04, S07, S08 |

Nhãn nghiệp vụ của từng điều kiện (compliant, deviation, missing, insufficient-context) khác với trạng thái của đề nghị ở bảng trên. Một đề nghị accepted không đồng nghĩa hợp đồng được chấp thuận về mặt pháp lý hay đã được ký.

Đây là các trạng thái logic phục vụ phân tích; chưa xác định chúng được lưu thành field riêng hay suy ra từ dữ liệu.

## 12. Yêu cầu bảo mật và vận hành

| Mã | Yêu cầu | Nguồn |
|---|---|---|
| SIG-SEC-07-01 | Kiểm tra quyền tại máy chủ, kể cả RPC, tải file, export và job. | Mục 3, 8; SIG-AI-02-RQ-09 |
| SIG-SEC-07-02 | Xử lý nội bộ; không gửi nội dung hợp đồng và playbook sang dịch vụ AI bên ngoài. | SIG-AI-02-RQ-02, RQ-09 |
| SIG-SEC-07-03 | Kết quả AI gắn với phiên bản nguồn và phiên bản playbook; không áp snapshot cũ cho bản mới. | SIG-AI-02-RQ-09 |
| SIG-SEC-07-04 | Không ghi secret hoặc nội dung nhạy cảm thừa vào log. | Mục 8 |
| SIG-SEC-07-05 | Idempotency và transaction chống tác động nghiệp vụ trùng. | SIG-AI-02-RQ-09 |
| SIG-SEC-07-06 | Dữ liệu huấn luyện (hợp đồng, playbook) có quyền sử dụng và được ghi trong manifest. | SIG-AI-02-RQ-01, RQ-03 |
| SIG-SEC-07-07 | Lưu truy vết quyết định: người thực hiện, thời điểm, lý do, snapshot, phiên bản playbook. | SIG-MF-07 bước 8 |
| SIG-SEC-07-08 | Không đưa hợp đồng và playbook hạn chế lên repo công khai khi chưa có quyền. | Project Context mục 11 |
| SIG-SEC-07-09 | Kiểm tra quyền lúc tạo job, khi chạy và trước khi trả hoặc áp kết quả; kiểm tra IDOR, đơn vị khác, cache/export, nguồn bị thu hồi, hai người cùng chấp nhận và retry sau timeout. | SYS-02 |
| SIG-SEC-07-10 | Queue có timeout, failed state, retry chống trùng; model registry có version và checksum; kiểm tra 1 và 5 job đồng thời, model down/timeout, worker restart, OOM có kiểm soát, rollback checkpoint; có phát hiện data drift cơ bản. | SYS-04 |
| SIG-SEC-07-11 | Chỉ chạy nội bộ: allowlist đích nội bộ, chặn Internet khi runtime (DNS, IPv4, IPv6, proxy), không cloud fallback hay telemetry gửi tài liệu; train và evaluate cũng không dùng API ngoài; nộp network trace và deny logs. | LOCAL-01, 02, 03 |

Các yêu cầu trên đã được đối chiếu với `AI_REQUIREMENTS_STANDARD.md`, mục 6 và mục 7.

## 13. Phụ thuộc và liên kết nhiệm vụ

| Task | Nội dung | Quan hệ với PMP-38 |
|---|---|---|
| PMP-33 | Chuẩn bị hồ sơ và tuyến ký (SIG-MF-01) | Điểm kích hoạt kiểm tra điều khoản. |
| PMP-35 | Xem hồ sơ và quyết định ký (SIG-MF-03) | Điểm kích hoạt; AI không ký hay từ chối thay. |
| PMP-39 | Đặc tả AI-01 (SIG-MF-06) | Cùng khung vận hành AI; AI-01 trích xuất, AI-02 so sánh với playbook. |
| PMP-48 | Dữ liệu và khả thi AI-02 | Dùng đặc tả này để khảo sát dữ liệu, playbook, nhãn và ngưỡng. |
| PMP-49 | Tài nguyên, tích hợp, Go/No-Go G0 | Tổng hợp kết luận dựa trên PMP-47 và PMP-48. |
| PMP-56 | Chính sách nghiệp vụ G0 | Cung cấp căn cứ chính sách, trong đó có playbook AI-02. |
| PMP-40 | Fit-Gap Odoo Community | Căn cứ phân loại Native/Custom. |
| PMP-52 | Kiểm thử tích hợp PoC (Sprint 3) | Sử dụng đặc tả làm đầu vào kiểm thử. |

Các quan hệ trên phục vụ phối hợp và truy vết yêu cầu, không tự xác lập quan hệ phụ thuộc cứng trên Jira.

## 14. Phân loại triển khai dự kiến

| Thành phần | Phân loại dự kiến | Ghi chú |
|---|---|---|
| Người dùng và quyền nền tảng | Native/Custom | Cần khảo sát tại PMP-40. |
| Playbook có phiên bản và điều kiện kiểm tra | Custom | Do người có thẩm quyền quản lý; chưa chốt thiết kế. |
| Snapshot, đề nghị, quyết định | Custom | Model mới (ví dụ erp.sign.ai.proposal) là gợi ý tên của đồ án, chưa chốt thiết kế. |
| Màn hình xem lại và xác nhận | Custom | Gắn với màn hình chuẩn bị và xem xét trước ký. |
| Xử lý nền (queue, retry, timeout) | Custom/Integration | Cần kiểm chứng phương án trên Community 19. |
| Model phân loại clause–policy | AI | Do nhóm tự huấn luyện, chạy nội bộ, có checkpoint. |
| Lưu truy vết | Native/Custom | Cần thiết kế. |

Baseline: Odoo 19.0 Community. Addon đề xuất từ nguồn: `erp_sign_student`, phụ thuộc public: `base`, `mail`. Chưa xác nhận khả năng triển khai đầy đủ của từng thành phần; kết quả phân loại phải đối chiếu với PMP-40.

## 15. Rủi ro

| STT | Rủi ro | Ảnh hưởng | Hướng xử lý đề xuất |
|---|---|---|---|
| 1 | Không có playbook đã duyệt hoặc playbook chỉ là bản đề xuất. | Không có căn cứ so sánh hợp lệ; nguy cơ coi đề xuất là policy thật. | Chốt playbook tại G0; ghi Pending, không tự tạo policy. |
| 2 | Không đủ dữ liệu có quyền sử dụng (2.000 đối tượng, ≥100 mỗi lớp, ≥30 test mỗi lớp). | Không đạt SIG-AI-02-RQ-03. | Báo tại PMP-48/PMP-49; kết luận No-Go hoặc Pending có căn cứ. |
| 3 | Lớp hiếm (missing, insufficient-context) ít mẫu. | Recall từng lớp thấp. | Báo cáo slice hiếm; không dựng test ngẫu nhiên để đạt số lượng. |
| 4 | Nhãn chủ quan không nhất quán giữa người gán. | Ground truth thiếu tin cậy. | Rubric rõ; kiểm tra khoảng 20% nhãn bởi hai người độc lập. |
| 5 | Rò rỉ dữ liệu giữa tập train và test (cùng hợp đồng gốc hoặc cùng playbook). | Số liệu đánh giá sai lệch. | Chia theo đối tượng nguồn, trước augment. |
| 6 | Ca khó nhiều điều kiện cùng lúc (phủ định kép kèm ngoại lệ ở phụ lục). | Sai nhãn ở ca phức tạp. | Có dữ liệu và kết quả mong đợi cho tổ hợp ≥2 điều kiện khó; giữ abstain. |
| 7 | Người dùng hiểu nhầm nhãn AI là tư vấn pháp lý. | Sai phạm vi sản phẩm. | Hiển thị rõ AI chỉ đề nghị; không tự từ chối hợp đồng. |
| 8 | Phần cứng không đủ để huấn luyện hoặc chạy nội bộ. | Không khả thi. | Đánh giá tại PMP-49; ghi giới hạn. |
| 9 | Odoo 19 Community có thể không có Sign native. | Cần custom model/view. | Đối chiếu Fit-Gap (PMP-40); không tuyên bố native khi chưa kiểm chứng. |

## 16. Thuật ngữ

| Thuật ngữ | Định nghĩa |
|---|---|
| Playbook | Tập điều kiện kiểm tra điều khoản do người có thẩm quyền duyệt, có phiên bản và áp dụng theo loại hợp đồng. |
| Clause | Điều khoản của hợp đồng. |
| Compliant | Điều khoản phù hợp với điều kiện của playbook. |
| Deviation | Điều khoản có sai khác so với điều kiện của playbook. |
| Missing | Hợp đồng không có điều khoản tương ứng với điều kiện của playbook. |
| Insufficient-context | Không đủ ngữ cảnh để kết luận phù hợp hay sai khác. |
| NLI | Bài toán suy luận quan hệ giữa hai đoạn văn (ở đây: clause và điều kiện playbook). |
| Confidence | Mức chắc chắn của model về một nhãn. |
| Abstain | Model từ chối đưa nhãn khi không đủ căn cứ. |
| Calibration | Hiệu chỉnh để confidence phản ánh đúng xác suất đúng. |
| ECE | Sai số hiệu chỉnh kỳ vọng. |
| Macro F1 / recall từng lớp | Chỉ số trung bình theo lớp kết hợp độ chính xác và độ phủ / tỷ lệ phát hiện đúng của từng lớp. |
| Ground truth | Nhãn đúng do người gán, dùng để đánh giá; không lấy từ output model. |
| Snapshot | Bản chụp bất biến của hợp đồng, playbook và quyền tại thời điểm yêu cầu. |
| Idempotency key | Khóa bảo đảm gửi lại cùng yêu cầu không tạo kết quả trùng. |
| Baseline / Ablation | Phương án đối chứng đơn giản hơn / thí nghiệm bỏ một thành phần để đo đóng góp. |
| Leakage | Dữ liệu tập test lọt vào tập huấn luyện làm số liệu đánh giá sai lệch. |
| Expired | Kết quả hết hiệu lực do nguồn, playbook hoặc quyền đã thay đổi. |

## 17. Tài liệu tham chiếu

| STT | Tài liệu | Nội dung tham chiếu |
|---|---|---|
| 1 | REQUIREMENTS.md – Phân hệ Sign, ngày 16/12/2026 | Nguồn chính cho yêu cầu nghiệp vụ và chức năng. |
| 2 | REQUIREMENTS.md – Mục 5 | SIG-FR-07. |
| 3 | REQUIREMENTS.md – Mục 13.2 | SIG-AI-02, SIG-AI-02-RQ-01 đến RQ-10, SIG-MF-07, SIG-AC-07. |
| 4 | CUSTOMIZATION.md – Phân hệ Sign, mục 4 | Hai task AI phải huấn luyện, input/nhãn, output và tích hợp. |
| 5 | EXAMPLES.md – Mục 4 | Giới hạn phần AI; không thay checkpoint đã học. |
| 6 | AI_REQUIREMENTS_STANDARD.md | Chuẩn AI chung: DATA, EXP, SYS, LOCAL, metric, G0–G4. Đã đối chiếu. |
| 7 | Project Context & AI Working Guide, v1.0, 18/12/2026 | Bối cảnh nhóm, ngưỡng ban đầu, phối hợp nhiệm vụ. |
| 8 | PMP-33, PMP-34, PMP-39 | Cấu trúc và quy ước mã của tài liệu SRS của nhóm. |
| 9 | PMP-48, PMP-49 | Khảo sát dữ liệu, khả thi và kết luận G0 của AI-02. |
| 10 | PMP-56 | Business Rules Register và chính sách G0, cần đồng bộ. |
| 11 | Docusign IAM – AI-Assisted Review | Nguồn tham khảo hành vi được dẫn trong REQUIREMENTS.md. |

### Liên kết tham chiếu

- Jira PMP-38: https://dinhthanh413.atlassian.net/browse/PMP-38
- Jira PMP-48: https://dinhthanh413.atlassian.net/browse/PMP-48
- Jira PMP-49: https://dinhthanh413.atlassian.net/browse/PMP-49
- Jira PMP-56: https://dinhthanh413.atlassian.net/browse/PMP-56
- GitHub: https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026
- Docusign AI-Assisted Review: https://www.docusign.com/products/ai-assisted-review

Tài liệu Docusign được dùng làm nguồn tham khảo hành vi theo REQUIREMENTS.md, không phải bằng chứng xác nhận chức năng tương đương đã có hoặc đã chạy thành công trên Odoo 19 Community.

## 18. Checklist nghiệm thu tài liệu

| Nội dung | Trạng thái |
|---|---|
| Xác định mục tiêu và phạm vi | Draft |
| Xác định tác nhân, Input, Output, điều kiện trước và sau | Draft |
| Business Rules Register | Draft |
| User Requirement | Draft |
| Đặc tả SIG-MF-07 (8 bước) | Draft |
| Alternative Flow và ngoại lệ | Draft |
| Main Flow Diagram Draw.io | Hoàn thành bản Draft |
| Main Flow Diagram SVG | Hoàn thành bản Draft |
| Functional Requirements | Draft |
| Acceptance Criteria (tách nghiệm thu tài liệu và nghiệm thu AI G0–G4) | Draft |
| Tiêu chí đánh giá AI-02 liên kết PMP-48, PMP-49 | Draft |
| Requirements Traceability Matrix và đối chiếu 10 RQ | Draft |
| Chính sách Pending G0 | Draft |
| Đối chiếu Jira PMP-38 (Description, Acceptance Criteria) | Pending |
| Đối chiếu mã chính sách và playbook AI-02 với PMP-56 | Pending |
| Đối chiếu ngưỡng, DATA, EXP, SYS, LOCAL với AI_REQUIREMENTS_STANDARD.md | Đã đối chiếu |
| Người thực hiện tự đọc và hiệu chỉnh | Đang thực hiện |
| Reviewer xác nhận | Pending |
| Runtime, huấn luyện model | Ngoài phạm vi |
| Gate G0 Passed | Chưa xác nhận |
| Nhãn nghiệp vụ, trường dữ liệu và loại cảnh báo (mục 3.6–3.8) | Draft |

Hoàn thành bản nháp không đồng nghĩa với việc đã được nghiệm thu hoặc xác nhận G0 Passed.

## 19. Change Log

| Phiên bản | Ngày | Người thực hiện | Nội dung thay đổi | Trạng thái |
|---|---|---|---|---|
| v0.1 | 20/12/2026 | Nguyễn Huỳnh Thiên Phúc | Khởi tạo tài liệu và xây dựng bản nháp đặc tả yêu cầu đánh dấu sai khác điều khoản so với playbook đã duyệt (SIG-AI-02) với sự hỗ trợ của AI. | Draft |

### 19.1. Nội dung cần xác nhận trước khi phát hành

- Đối chiếu SIG-BR-05 và SIG-UR-07 với Business Requirement và User Requirement tương ứng trên Jira.
- Đồng bộ Business Rules Register và các chính sách G0-AI02-xx với PMP-56, đặc biệt mục playbook AI-02.
- Xác nhận với Leader quy ước mã BRR: tài liệu này đánh số theo phạm vi UR (SIG-BRR-07-xx, như PMP-34), cần thống nhất với PMP-39 hiện đặt SIG-BRR-05-xx.
- Xác nhận quy ước AF/EX và mã chính sách Pending giữa PMP-33 và PMP-34.
- Kiểm tra tính nhất quán giữa Main Flow Diagram, Functional Requirements và Acceptance Criteria.
- Tiếp nhận nhận xét của Reviewer và cập nhật Change Log theo thay đổi thực tế.
