# PMP-27 – SIG-UR-07: AI phát hiện sai khác điều khoản

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo ERP |
| Phân hệ | Sign |
| Mã nhiệm vụ | PMP-27 |
| Loại tài liệu | Đặc tả yêu cầu cha |
| Business Requirement | SIG-BR-05 |
| User Requirement | SIG-UR-07 |
| Functional Requirement | SIG-FR-07 |
| Main Flow | SIG-MF-07 |
| Acceptance Criteria | SIG-AC-07 |
| Yêu cầu chi tiết | SIG-AI-02-RQ-01 đến SIG-AI-02-RQ-10 |
| Phiên bản | v0.2 |
| Trạng thái | Draft – chờ review |
| Gate | G0 – Pending |
| Tài liệu liên quan | PMP-38, PMP-48, PMP-49, PMP-56 |

> Phạm vi: đặc tả yêu cầu cha PMP-27. Không thay đổi tài liệu phụ thuộc hoặc khẳng định đã triển khai runtime.

## 2. Mục tiêu và phạm vi

### 2.1. User Story gốc

Là người review được ủy quyền, tôi muốn AI hỗ trợ phát hiện điều khoản sai khác so với playbook đã duyệt, cung cấp nguồn đối chiếu để xem xét rủi ro trước khi ký.

### 2.2. Mục tiêu nghiệp vụ

- Phát hiện điều khoản phù hợp, sai khác, thiếu hoặc không đủ ngữ cảnh.
- Cung cấp nguồn clause, playbook span và phiên bản để đối chiếu.
- Hỗ trợ review trước khi ký; con người quyết định cuối cùng.
- Lưu quyết định và truy vết.

### 2.3. Trong phạm vi

- Chọn hồ sơ, clause và playbook phù hợp.
- Kiểm tra quyền, nguồn, phiên bản và dữ liệu.
- Đặc tả model AI-02, output, confidence và abstain.
- Review, sửa, chấp nhận hoặc từ chối đề nghị.
- Đặc tả đánh giá, bảo mật, vận hành và truy vết.

### 2.4. Ngoài phạm vi

- AI tự ký, từ chối hợp đồng hoặc tư vấn pháp lý.
- AI tự tạo/phê duyệt playbook.
- Thay chứng từ gốc chỉ vì model đề xuất.
- Khẳng định đã huấn luyện, đạt metric hoặc Passed G0 khi chưa có bằng chứng.

## 3. Tác nhân, dữ liệu và trạng thái

### 3.1. Tác nhân

| Tác nhân | Vai trò |
|---|---|
| Người chuẩn bị hợp đồng | Yêu cầu gợi ý theo quyền |
| Người review được ủy quyền | Kiểm tra nguồn, sửa/chấp nhận/từ chối đề nghị |
| Người ký có quyền xem | Xem theo quyền, không mặc định được chấp nhận |
| Hệ thống / AI worker | Kiểm tra quyền, xử lý job, trả đề nghị |

### 3.2. Input

- Clause hợp đồng, snapshot và phiên bản hồ sơ.
- Playbook đã duyệt, phiên bản, hiệu lực, loại hợp đồng và điều kiện.
- Quyền truy cập và quyền thao tác.
- Schema, cutoff, source version và model version.

### 3.3. Output

- Điều kiện playbook, nhãn dự đoán và nguồn đối chiếu.
- Confidence cho dự đoán có nhãn; lý do abstain khi không đưa ra dự đoán.
- Job ID, snapshot, cutoff, schema/model/source version.
- Quyết định reviewer, lý do sửa/từ chối và lịch sử xử lý.

### 3.4. Nhãn nghiệp vụ

| Nhãn | Ý nghĩa |
|---|---|
| compliant | Điều khoản phù hợp |
| deviation | Điều khoản sai khác |
| missing | Đã kiểm tra đủ phạm vi nhưng không tìm thấy nội dung bắt buộc |
| insufficient-context | Có dữ liệu nhưng không đủ ngữ cảnh để kết luận |

Không dùng missing khi chưa kiểm tra đủ phạm vi hoặc thiếu dữ kiện.

### 3.5. Trạng thái xử lý

| Trạng thái | Ý nghĩa |
|---|---|
| proposed | Đề nghị hợp lệ để review |
| abstained | Model không đủ căn cứ hoặc playbook không áp dụng; trả lý do |
| failed | Job lỗi/timeout/down; có mã theo dõi |
| accepted | Người có quyền chấp nhận sau kiểm tra |
| rejected | Người review từ chối đề nghị, có lý do |
| expired | Nguồn, playbook hoặc quyền thay đổi |

Nhãn nghiệp vụ khác trạng thái xử lý. Abstained không phải missing hoặc rejected.

## 4. Business Requirement và Business Rules

### 4.1. SIG-BR-05

AI hỗ trợ đánh dấu sai khác so với playbook đã duyệt, cung cấp nguồn để người review được ủy quyền xem xét trước khi ký.

### 4.2. Business Rules Register

| Mã | Nội dung | Trạng thái |
|---|---|---|
| BR-27-01 | Chỉ dùng playbook có phiên bản và phạm vi hợp lệ | Bắt buộc |
| BR-27-02 | Có nhãn, nguồn clause, playbook span; không bịa nguồn | Bắt buộc |
| BR-27-03 | Không đủ căn cứ hoặc playbook không áp dụng thì abstain | Bắt buộc |
| BR-27-04 | AI chỉ đề nghị, không tự từ chối hợp đồng | Bắt buộc |
| BR-27-05 | Chấp nhận phải kiểm tra quyền, version, validator và xác nhận con người | Bắt buộc |
| BR-27-06 | Nguồn/quyền thay đổi thì kết quả cũ expired | Bắt buộc |
| BR-27-07 | Feedback chỉ vào bộ dữ liệu phiên bản sau review | Bắt buộc |
| BR-27-08 | Ngưỡng, rubric, nguồn dữ liệu và quyền chi tiết cần xác nhận | Pending G0 |

BR-27 là mã phân rã cục bộ, không thay thế mã nguồn. Chính sách áp dụng: SIG-G0-DEC-13 và SIG-G0-BRR-38 đến SIG-G0-BRR-45 theo PMP-56 v0.7. Các chính sách chưa được xác nhận giữ trạng thái Pending G0.

## 5. User Requirement – SIG-UR-07

### 5.1. User Story

Là người review được ủy quyền, tôi muốn AI hỗ trợ phát hiện điều khoản sai khác so với playbook đã duyệt, cung cấp nguồn đối chiếu để xem xét rủi ro trước khi ký.

### 5.2. Nhu cầu

- Yêu cầu kiểm tra trước gửi/ký theo quyền.
- Biết playbook và phiên bản đang dùng.
- Xem nhãn, nguồn, confidence hoặc lý do abstain.
- Phân biệt thiếu điều khoản và thiếu ngữ cảnh.
- Sửa, từ chối hoặc chấp nhận đề nghị theo quyền.
- Tiếp tục nghiệp vụ gốc khi AI lỗi.

### 5.3. Kết quả mong đợi

Reviewer kiểm chứng được đề nghị qua nguồn và lưu quyết định có truy vết.

## 6. Main Flow và Alternative Flow – SIG-MF-07

### 6.1. Thông tin luồng

| Thuộc tính | Nội dung |
|---|---|
| Tác nhân | Người chuẩn bị, reviewer được ủy quyền |
| Kích hoạt | Yêu cầu gợi ý tại SIG-MF-01/03 |
| Tiền điều kiện | Quyền, nguồn, playbook và dữ liệu hợp lệ; triển khai thực tế phụ thuộc gate |
| Hậu điều kiện | Proposed/abstained/failed hoặc accepted/rejected có truy vết |

### 6.2. Luồng chính

| Bước | Thực hiện | Kết quả |
|---|---|---|
| S01 | Chọn hồ sơ, kiểm tra quyền, chốt snapshot clause và playbook | Snapshot hợp lệ |
| S02 | Kiểm tra schema, chất lượng dữ liệu và cutoff | Input hợp lệ hoặc trả lý do |
| S03 | Tạo job có idempotency key và version | Job ID |
| S04 | Worker kiểm tra lại quyền, chạy model nội bộ | Dự đoán hoặc failed/abstained |
| S05 | Validate output, áp ngưỡng đã khóa | Proposed hoặc abstained |
| S06 | Hiển thị nguồn, nhãn, confidence; reviewer xem/sửa/từ chối | Quyết định hoặc yêu cầu sửa |
| S07 | Chấp nhận sau kiểm tra quyền, version, validator và xác nhận con người | Accepted hoặc conflict/expired |
| S08 | Lưu quyết định, trace và feedback đã review | Kết quả có truy vết |

### 6.3. Luồng thay thế, ngoại lệ và cảnh báo

| Mã | Điều kiện | Xử lý |
|---|---|---|
| SIG-EX-07-01 | Không có quyền | Từ chối tại server |
| SIG-EX-07-02 | Thiếu nguồn/phiên bản hoặc playbook không hợp lệ | Trả lý do, không bịa nhãn |
| SIG-AF-07-01 / SIG-WRN-07-01 | Ca khó, phủ định kép, ngoại lệ | Cảnh báo hoặc abstain |
| SIG-AF-07-01 / SIG-WRN-07-02 | Playbook hết hiệu lực | Không so sánh |
| SIG-AF-07-02 / SIG-WRN-07-02 | Nguồn/quyền thay đổi | Kết quả cũ expired |
| SIG-EX-07-03 / SIG-WRN-07-05/06 | Không đủ căn cứ, confidence dưới ngưỡng hoặc không áp dụng | Abstained, trả lý do |
| SIG-AF-07-03 | Model lỗi/timeout | Failed, có mã theo dõi |
| SIG-EX-07-05 | Reviewer từ chối | Rejected, có lý do, lưu S08 |
| SIG-AF-07-04 | Retry trùng/chấp nhận đồng thời | Kiểm tra idempotency/version |
| SIG-EX-07-04 / SIG-WRN-07-04 | Nhiều clause hoặc mâu thuẫn | Liệt kê nguồn, reviewer lựa chọn |

Nguồn mã: bản PMP-27 gốc tham chiếu REQUIREMENTS.md và PMP-38. Cần đối chiếu bản PMP-38 mới nhất trước khi chốt mã.

- Missing: kiểm tra đủ phạm vi nhưng không có điều khoản.
- Insufficient-context: dữ liệu không đủ ngữ cảnh để kết luận.
- Abstained: hệ thống không đưa ra dự đoán, trả lý do; không chuyển thành missing.
- Rejected: reviewer từ chối đề nghị, lưu riêng quyết định AI ban đầu và quyết định cuối cùng.

### 6.4. Sơ đồ Main Flow

![SIG-MF-07 – AI phát hiện sai khác điều khoản](diagrams/PMP-27-SIG-MF-07.svg)

**Hình 1.** Main Flow Diagram – SIG-MF-07.

Nguồn chỉnh sửa: `diagrams/PMP-27-SIG-MF-07.drawio`. Đã cập nhật và xuất lại SVG/PNG để đồng bộ với sơ đồ nguồn.

## 7. Functional Requirement – SIG-FR-07

| Mã đề xuất | Chức năng | Luồng |
|---|---|---|
| SIG-FR-07-01 | Chọn phạm vi, kiểm tra quyền và snapshot | S01 |
| SIG-FR-07-02 | Kiểm tra schema, dữ liệu, cutoff và hiệu lực | S02 |
| SIG-FR-07-03 | Tạo job có idempotency key và version | S03 |
| SIG-FR-07-04 | Chạy model nội bộ, kiểm tra quyền và nguồn | S04 |
| SIG-FR-07-05 | Validate output, áp ngưỡng, trả nhãn/nguồn hoặc abstain | S05 |
| SIG-FR-07-06 | Hiển thị dữ liệu gốc và hỗ trợ reviewer sửa/từ chối | S06 |
| SIG-FR-07-07 | Chấp nhận sau kiểm tra quyền/version/validator | S07 |
| SIG-FR-07-08 | Lưu quyết định, artifact, trace, expired và feedback | S08 |
| SIG-FR-07-09 | Xử lý lỗi/retry, chống trùng và không gián đoạn nghiệp vụ gốc | S03–S08 |

FR-09 là đề xuất từ bản cha; cần đối chiếu phạm vi FR-09 của PMP-38 trước khi phát hành, không tự đổi mã nguồn.

## 8. Yêu cầu chi tiết SIG-AI-02-RQ-01 đến RQ-10

| Mã | Nội dung | Bằng chứng |
|---|---|---|
| RQ-01 | Clause, playbook version, ground truth bốn nhãn, rationale/source do người gán | Schema, manifest, rubric |
| RQ-02 | Fine-tune classifier/NLI, calibration, reject khi không áp dụng | Train code, seed, checkpoint |
| RQ-03 | Tối thiểu 2.000 đối tượng độc lập; ≥100 mỗi lớp; ≥30 mỗi lớp trong test; split theo nguồn trước augmentation | Manifest, split, thống kê |
| RQ-04 | Nhãn, clause, playbook span, confidence/uncertainty, snapshot, cutoff, version, abstain_reason | Output schema |
| RQ-05 | Ca khó, phủ định kép, phụ lục, thiếu ngữ cảnh | Expected result |
| RQ-06 | Hai baseline: keyword và frozen NLI/model nền; ít nhất hai ablation | Bảng so sánh |
| RQ-07 | Macro-F1 ≥0.75; recall từng lớp ≥0.60; cải thiện ≥5 điểm phần trăm so với baseline mạnh nhất; ECE ≤0.10 khi công bố xác suất | Báo cáo metric, CI/slices |
| RQ-08 | Gắn trước gửi/ký, không tự từ chối/tư vấn pháp lý, tách chứng từ gốc | Test nghiệp vụ |
| RQ-09 | Train/infer/evaluate nội bộ; retry, timeout, idempotency, stale source/ACL | Log/test queue, registry |
| RQ-10 | ≥30 ca tích hợp SYS-05; phân tích ≥20 lỗi; test độc lập, chạy lại từ checkout sạch | Test matrix, artifact |

Các ngưỡng trên là tiêu chí cần đối chiếu chuẩn AI/PMP-38, không phải kết quả đã đạt.

**Chính sách triển khai AI theo SIG-G0-BRR-43 (PMP-56 v0.7):** Nhóm phải tự xây dựng giải pháp AI, tự huấn luyện hoặc fine-tune mô hình và vận hành toàn bộ quy trình trên hạ tầng nội bộ được xác định. Không sử dụng API AI bên thứ ba hoặc dịch vụ AI đám mây trong huấn luyện, suy luận, đánh giá và xử lý dữ liệu hợp đồng. Mô hình phải có checkpoint hợp lệ và đáp ứng các Gate tương ứng trước khi đưa vào sử dụng. Các yêu cầu này là chính sách bắt buộc, không phải bằng chứng cho thấy mô hình đã được huấn luyện hoặc đạt Gate.

## 9. Acceptance Criteria – SIG-AC-07

### 9.1. Nghiệm thu tài liệu

| Mã | Tiêu chí |
|---|---|
| AC-27-DOC-01 | Đủ BR, UR, MF, FR, AC và truy vết 10 RQ |
| AC-27-DOC-02 | Sơ đồ đủ tám bước, quyền/version và nhánh ngoại lệ |
| AC-27-DOC-03 | Phân biệt bốn nhãn và trạng thái xử lý |
| AC-27-DOC-04 | Có nguồn, confidence và ranh giới quyết định con người |
| AC-27-DOC-05 | Phân biệt chính sách đã chốt và Pending G0 |
| AC-27-DOC-06 | Đồng bộ tài liệu, sơ đồ và yêu cầu gốc |

### 9.2. Nghiệm thu chức năng/model

Cần đủ 10 RQ, tiêu chí Classification đã khóa, ca khó, 30 ca tích hợp, checkpoint và bằng chứng baseline/ablation. Không nghiệm thu bằng screenshot hoặc output ghi cứng.

Hoàn thành tài liệu không đồng nghĩa model đạt hoặc G0 Passed.

### 9.3. Test matrix đề xuất

| Mã | Tình huống | Kết quả mong đợi | Truy vết |
|---|---|---|---|
| TC-27-01 | Người có quyền, nguồn hợp lệ | Proposed có nguồn, nhãn, confidence | RQ-01/04 |
| TC-27-02 | Không có quyền | Từ chối, không lộ dữ liệu | RQ-09 |
| TC-27-03 | Playbook không áp dụng | Abstained có lý do | RQ-02/04 |
| TC-27-04 | Phủ định kép và ngoại lệ phụ lục | Có nguồn, cảnh báo phù hợp | RQ-05 |
| TC-27-05 | Reviewer từ chối | Rejected có lý do, không áp kết quả | RQ-08 |
| TC-27-06 | Chấp nhận còn hiệu lực | Kiểm tra quyền/version/validator, lưu trace | RQ-08 |
| TC-27-07 | Nguồn/quyền thay đổi | Expired, không áp snapshot cũ | RQ-09 |
| TC-27-08 | Model down/retry đồng thời | Failed có mã theo dõi, chống trùng | RQ-09/10 |
| TC-27-09 | Đủ phạm vi nhưng không có điều khoản | Missing có căn cứ phạm vi | RQ-01/04 |
| TC-27-10 | Thiếu ngữ cảnh | Insufficient-context hoặc abstain theo căn cứ; không gán missing | RQ-04/05 |

Đây là test minh họa, không thay thế 30 ca tích hợp.

## 10. Bảo mật và yêu cầu phi chức năng

- Kiểm tra quyền khi tạo job, chạy, trả và áp kết quả.
- Lưu snapshot, version, người thực hiện, thời điểm và lý do.
- Queue có idempotency, timeout, retry, failed state.
- Model registry phải quản lý version và checksum; mô hình được huấn luyện hoặc fine-tune, lưu checkpoint hợp lệ và vận hành trên hạ tầng nội bộ được xác định.
- Không sử dụng API AI bên thứ ba, dịch vụ AI đám mây hoặc cloud fallback cho huấn luyện, suy luận, đánh giá và xử lý dữ liệu hợp đồng.
- Chỉ đưa mô hình vào sử dụng sau khi có checkpoint hợp lệ và đáp ứng các Gate tương ứng theo SIG-G0-BRR-43.
- Không công khai hợp đồng/playbook hạn chế khi chưa có quyền.
- Không gián đoạn nghiệp vụ gốc khi model lỗi.

## 11. Phụ thuộc và chính sách Pending G0

| Phụ thuộc | Nội dung | Trạng thái |
|---|---|---|
| PMP-38 | Đặc tả con FR/MF/AC | Cần đối chiếu bản mới nhất |
| PMP-48 | Dữ liệu và khả thi AI-02 | Cần đối chiếu |
| PMP-56 v0.7 | DEC-13, BRR-38..45 và chính sách playbook | Cần đối chiếu xác nhận |
| Playbook | Nội dung, phiên bản, hiệu lực, người duyệt | Pending G0 nếu chưa xác nhận |
| Nhãn/rubric | Bốn nhãn và kiểm tra nhãn | Pending G0 nếu chưa xác nhận |
| Ngưỡng | Classification, abstain, timeout/retry | Cần xác nhận theo chuẩn |
| Quyền | Reviewer, truy cập nguồn và thao tác | Cần xác nhận |
| Dữ liệu | Nguồn, giấy phép, manifest, quy mô | Cần xác nhận |
| Hạ tầng | Tài nguyên, kiến trúc nội bộ | Cần xác nhận |
| PMP-49 | Tổng hợp đề xuất Go/No-Go | Phụ thuộc quyết định |

Theo PMP-56 v0.7, AI-02 ở trạng thái Conditional Go cho thiết kế và chuẩn bị dữ liệu; No-Go cho huấn luyện khi chưa đáp ứng đủ điều kiện. Gate G0 toàn dự án chưa Passed. PMP-27 không tự phê duyệt G0.

## 12. Ma trận truy vết yêu cầu cha – con

| Yêu cầu cha | Nội dung | Yêu cầu con | Bằng chứng |
|---|---|---|---|
| SIG-BR-05 | Mục tiêu nghiệp vụ | SIG-UR-07, PMP-38 | User Story, BRR |
| SIG-UR-07 | Nhu cầu reviewer | PMP-38 mục 5 | Input/output, quyền |
| SIG-MF-07 | Tám bước và ngoại lệ | PMP-38 mục 6–7 | S01–S08, AF/EX/WRN, sơ đồ |
| SIG-FR-07 | Chức năng AI | PMP-38 mục 8 | FR→MF→AC |
| SIG-AC-07 | Nghiệm thu 10 RQ, metric, ca khó, tích hợp | PMP-38 mục 9 | Test, checkpoint, baseline |
| SIG-AI-02-RQ-01..10 | Dữ liệu, model, output, đánh giá, vận hành | PMP-38, PMP-48, PMP-56 | Manifest, code, metric, log |
| SIG-G0-DEC-13 | Chính sách AI-02/playbook | PMP-56 BRR-38..45 | Quyết định có thẩm quyền |

Cần đối chiếu số mục và mã phân rã với PMP-38 mới nhất trước PR.

## 13. Tài liệu tham chiếu

- Jira PMP-27 – SIG-UR-07.
- REQUIREMENTS.md – Sign, mục 5 và 13.2.
- AI_REQUIREMENTS_STANDARD.md – chuẩn AI chung.
- PMP-38-SIG-UR-07.md – đặc tả con.
- PMP-56-Business-Policy-G0.md v0.7 – DEC-13.
- PMP-48 – dữ liệu và khả thi AI-02.
- PMP-49 – tổng hợp đề xuất Go/No-Go.

## 14. Checklist review và Change Log

### 14.1. Checklist

| Nội dung | Trạng thái |
|---|---|
| Đối chiếu đề bài và REQUIREMENTS.md | Đã soạn Draft |
| Đối chiếu 10 RQ và tám bước MF | Đã cập nhật Draft |
| Sơ đồ drawio, SVG, PNG | Đã cập nhật và đồng bộ |
| Đối chiếu PMP-56 v0.7 | Đã đối chiếu DEC-13 và BRR-38–45 |
| Đối chiếu PMP-38 và chuẩn AI | Cần xác nhận mã/ngưỡng |
| Reviewer xác nhận | Pending |
| Huấn luyện, test, G0 Passed | Không khẳng định |

### 14.2. Change Log

| Phiên bản | Nội dung | Trạng thái |
|---|---|---|
| v0.1 | Bản đặc tả ban đầu | Draft |
| v0.2 | Làm rõ nhãn/trạng thái, đồng bộ luồng ngoại lệ, bổ sung tiêu chí AI và test, làm rõ phụ thuộc G0, cập nhật truy vết và đường dẫn sơ đồ | Draft – chờ review |

**Kết luận:** PMP-27 đặc tả yêu cầu cha AI-02. AI chỉ hỗ trợ đối chiếu; reviewer được ủy quyền quyết định cuối cùng. Hoàn thành tài liệu không thay thế bằng chứng triển khai, đánh giá model hoặc phê duyệt G0.
