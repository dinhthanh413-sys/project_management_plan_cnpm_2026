# PMP-27 – SIG-UR-07: AI phát hiện sai khác điều khoản


## 1. Thông tin tài liệu

| Thuộc tính             | Nội dung                                                                      |
|------------------------|-------------------------------------------------------------------------------|
| Dự án                  | CNPM 2026 – Odoo ERP                                                          |
| Phân hệ                | Sign                                                                          |
| Mã nhiệm vụ            | PMP-27                                                                        |
| Loại tài liệu          | Đặc tả yêu cầu cha                                                            |
| Business Requirement   | SIG-BR-05                                                                     |
| User Requirement       | SIG-UR-07                                                                     |
| Functional Requirement | SIG-FR-07                                                                     |
| Main Flow              | SIG-MF-07                                                                     |
| Acceptance Criteria    | SIG-AC-07                                                                     |
| Yêu cầu chi tiết       | SIG-AI-02-RQ-01 đến SIG-AI-02-RQ-10                                           |
| Phiên bản              | v0.1                                                                         |
| Trạng thái             | Draft v0.1                                                            |
| Gate                   | G0 – Pending                                                                  |
| Tài liệu con liên quan | PMP-38 – SIG-UR-07; PMP-48 – dữ liệu và khả thi AI-02; PMP-56 – chính sách G0; PMP-49 – quyết định Go/No-Go G0 |

> Phạm vi: yêu cầu cha PMP-27. PMP-38, PMP-48, PMP-49 và PMP-56 chỉ là tài liệu tham chiếu/phụ thuộc; không sửa các tài liệu đó trong nhiệm vụ này.
## 2. Mục tiêu và phạm vi

### 2.1. User Story gốc

Là người review được ủy quyền, tôi muốn AI hỗ trợ phát hiện điều khoản sai khác so với playbook đã duyệt, cung cấp nguồn đối chiếu để xem xét rủi ro trước khi ký.

### 2.2. Mục tiêu nghiệp vụ

- Hỗ trợ người review được ủy quyền phát hiện điều khoản phù hợp, sai khác, thiếu hoặc không đủ ngữ cảnh so với playbook đã duyệt.
- Cung cấp điều khoản hợp đồng, đoạn playbook, phiên bản nguồn và mức chắc chắn để người review tự kiểm tra.
- Giảm thời gian đối chiếu thủ công trước khi gửi hoặc ký hợp đồng.
- Lưu quyết định và truy vết để kiểm tra lại.
- Giữ con người là người quyết định cuối cùng; AI chỉ đưa ra đề nghị.

### 2.3. Trong phạm vi

- Chọn hồ sơ, điều khoản và playbook có phiên bản phù hợp với loại hợp đồng.
- Kiểm tra quyền, chất lượng dữ liệu, nguồn và phiên bản.
- Chạy model AI-02 do nhóm tự huấn luyện; phân loại theo từng điều kiện playbook.
- Hiển thị nhãn, nguồn clause, playbook span, confidence và cảnh báo.
- Hỗ trợ người review xem, sửa, từ chối hoặc chấp nhận đề nghị.
- Lưu quyết định, lý do và truy vết; xử lý kết quả hết hiệu lực hoặc model lỗi.
- Đặc tả yêu cầu dữ liệu, đánh giá, bảo mật và vận hành theo chuẩn AI.

### 2.4. Ngoài phạm vi

- AI tự ký, tự từ chối hợp đồng hoặc thay thế người review.
- AI tự tạo hoặc phê duyệt playbook, tự đưa tư vấn pháp lý.
- Thay đổi chứng từ gốc chỉ vì model đưa ra đề nghị.
- Khẳng định đã triển khai, huấn luyện hoặc đạt chỉ tiêu AI khi chưa có bằng chứng.
- Chốt ngưỡng, chính sách hoặc quyền đang Pending G0 mà chưa được phê duyệt.

## 3. Tác nhân, dữ liệu và trạng thái

### 3.1. Tác nhân

| Tác nhân                   | Vai trò                                                                 |
|----------------------------|-------------------------------------------------------------------------|
| Người chuẩn bị hợp đồng    | Yêu cầu gợi ý trong phạm vi quyền khi chuẩn bị hồ sơ.                   |
| Người review được ủy quyền | Xem nguồn, đánh giá rủi ro và sửa/chấp nhận/từ chối đề nghị theo quyền. |
| Người ký có quyền xem      | Xem thông tin theo quyền; không mặc định có quyền chấp nhận đề nghị AI. |
| Hệ thống / AI worker       | Kiểm tra quyền, xử lý job, chạy model nội bộ và trả đề nghị có nguồn.   |

### 3.2. Input

- Clause hợp đồng và snapshot/phiên bản hồ sơ.
- Playbook đã duyệt, phiên bản, hiệu lực, loại hợp đồng và các điều kiện kiểm tra.
- Quyền truy cập nguồn và quyền thao tác của người yêu cầu.
- Schema, cutoff, source version và model version theo cấu hình được phê duyệt.

### 3.3. Output

- Danh sách điều kiện playbook và nhãn dự đoán trên từng điều kiện.
- Source clause, playbook span, confidence/uncertainty và lý do cảnh báo hoặc abstain.
- Mã theo dõi job, trạng thái đề nghị và truy vết snapshot, cutoff, schema, model/source version.
- Quyết định của người review, lý do khi từ chối/sửa và lịch sử xử lý.

### 3.4. Nhãn nghiệp vụ

| Nhãn                 | Ý nghĩa                                        |
|----------------------|------------------------------------------------|
| compliant            | Điều khoản phù hợp với điều kiện playbook.     |
| deviation            | Điều khoản sai khác so với điều kiện playbook. |
| missing              | Thiếu nội dung cần có theo điều kiện playbook. |
| insufficient-context | Không đủ ngữ cảnh để kết luận.                 |

### 3.5. Trạng thái xử lý

| Trạng thái | Ý nghĩa                                                                    |
|------------|----------------------------------------------------------------------------|
| proposed   | Có đề nghị hợp lệ để người có quyền xem xét.                               |
| abstained  | Model không đủ căn cứ hoặc không áp dụng được; trả lý do, không tự đoán.   |
| failed     | Job lỗi/timeout/down; có mã theo dõi và cơ chế retry phù hợp.              |
| accepted   | Người có quyền chấp nhận sau kiểm tra quyền, version và validator.         |
| rejected   | Người review từ chối đề nghị, có lý do và lưu truy vết.                    |
| expired    | Nguồn, playbook hoặc quyền thay đổi; kết quả cũ không được áp vào bản mới. |

Nhãn nghiệp vụ và trạng thái xử lý là hai khái niệm khác nhau; không dùng nhãn `insufficient-context` để thay cho trạng thái `abstained`.

## 4. Business Requirement và Business Rules

### 4.1. SIG-BR-05

Hệ thống hỗ trợ đánh dấu sai khác điều khoản so với playbook đã duyệt bằng AI, cung cấp nguồn đối chiếu để người review được ủy quyền xem xét rủi ro trước khi ký.

### 4.2. Business Rules Register

| Mã quy tắc | Nội dung                                                                                                                  | Nguồn               | Trạng thái |
|------------|---------------------------------------------------------------------------------------------------------------------------|---------------------|------------|
| SIG-BR-05  | AI hỗ trợ người review, không thay thế quyết định cuối cùng.                                                              | Đề bài PMP-27       | Đề bài     |
| BR-27-01   | Chỉ dùng playbook có phiên bản, điều kiện và phạm vi loại hợp đồng được người có thẩm quyền xác nhận.                     | RQ-01; MF-07 bước 1 | Bắt buộc   |
| BR-27-02   | Mỗi điều kiện có nhãn, nguồn clause, playbook span và confidence; không bịa nguồn hoặc target.                            | RQ-01, RQ-04        | Bắt buộc   |
| BR-27-03   | Không đủ căn cứ hoặc playbook không áp dụng thì abstain, trả lý do.                                                       | RQ-02, RQ-04        | Bắt buộc   |
| BR-27-04   | Kết quả chỉ là đề nghị; không tự từ chối hợp đồng, không tư vấn pháp lý; giữ riêng chứng từ gốc.                          | RQ-08               | Bắt buộc   |
| BR-27-05   | Chấp nhận phải kiểm tra lại quyền, phiên bản, validator và xác nhận con người.                                            | MF-07 bước 7; RQ-08 | Bắt buộc   |
| BR-27-06   | Khi nguồn/quyền thay đổi, kết quả cũ expired; không áp snapshot cũ vào bản mới.                                           | MF-07 bước 8; RQ-09 | Bắt buộc   |
| BR-27-07   | Feedback chỉ đưa vào bộ dữ liệu phiên bản sau khi review; ground truth do người gán, không lấy từ output model.           | RQ-01; MF-07 bước 8 | Bắt buộc   |
| BR-27-08   | Ngưỡng Classification/abstain, rubric, nguồn dữ liệu, người duyệt và quyền chi tiết cần xác nhận trước khi coi G0 là đạt. | PMP-56; RQ-07       | Pending G0 |

Các mã BR-27-xx là mã phân rã cục bộ đề xuất cho tài liệu cha, không thay thế mã BRR chung của PMP-56. Cần đối chiếu trước khi phát hành. PMP-56 xác định SIG-G0-DEC-13 ảnh hưởng BRR-38..45, UR-01/03/07, FR-01/03/07, MF-01/03/07 và AI-02-RQ-01..10.

## 5. User Requirement – SIG-UR-07

### 5.1. User Story

Là người review được ủy quyền, tôi muốn AI hỗ trợ phát hiện điều khoản sai khác so với playbook đã duyệt, cung cấp nguồn đối chiếu để xem xét rủi ro trước khi ký.

### 5.2. Nhu cầu người dùng

- Yêu cầu kiểm tra tại màn hình chuẩn bị hoặc xem xét trước gửi/ký theo quyền.
- Biết playbook và phiên bản nào đang được dùng.
- Xem từng điều kiện cùng nhãn, nguồn hợp đồng, nguồn playbook và confidence.
- Biết điều kiện thiếu, không đủ ngữ cảnh hoặc không áp dụng được.
- Sửa, từ chối có lý do hoặc chấp nhận đề nghị theo quyền.
- Theo dõi job và tiếp tục nghiệp vụ gốc khi AI lỗi.

### 5.3. Kết quả mong đợi

Người review có thể kiểm chứng từng đề nghị qua nguồn, nhận diện điều kiện cần xem lại và lưu quyết định có truy vết mà không để AI tự quyết định ký hoặc từ chối hợp đồng.

## 6. Main Flow và Alternative Flow – SIG-MF-07

### 6.1. Thông tin luồng

| Thuộc tính     | Nội dung                                                                                                                                             |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tác nhân chính | Người chuẩn bị hợp đồng, người review được ủy quyền, người ký có quyền xem theo từng thao tác.                                                       |
| Kích hoạt      | Người dùng yêu cầu gợi ý tại SIG-MF-01/03; batch chỉ chạy theo lịch và phạm vi đã duyệt.                                                             |
| Tiền điều kiện | G0/G1 đã chốt; model qua G2 và có checkpoint nội bộ; nguồn và người yêu cầu còn quyền; dữ liệu đáp ứng schema/cutoff.                                |
| Hậu điều kiện  | Có kết quả proposed/abstained/failed hoặc quyết định accepted/rejected có truy vết; không thay chứng từ khi model lỗi hoặc chưa có chấp nhận hợp lệ. |

### 6.2. Luồng chính

| Bước | Thực hiện                                                                                                                                         | Kết quả                                                 |
|------|---------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| S01  | Chọn hồ sơ/phạm vi; server kiểm tra quyền, chốt snapshot clause và playbook có phiên bản, loại hợp đồng, điều kiện đã xác nhận.                   | Snapshot hợp lệ hoặc từ chối truy cập.                  |
| S02  | Kiểm tra schema/chất lượng dữ liệu, tính feature tại cutoff; thiếu dữ kiện thì trả lý do, không bịa target.                                       | Input hợp lệ hoặc cảnh báo/thiếu dữ kiện.               |
| S03  | Tạo prediction request với idempotency key, input/source/model version; đưa job vào queue.                                                        | Mã theo dõi job.                                        |
| S04  | Worker kiểm tra lại nguồn/quyền và chạy checkpoint fine-tuned clause–policy classifier/NLI, calibration và reject khi playbook không áp dụng.     | Kết quả dự đoán hoặc trạng thái lỗi/abstain.            |
| S05  | Validate kết quả và ngưỡng đã khóa; tạo đề nghị gồm điều kiện, nhãn, source clause, playbook span, confidence.                                    | proposed hoặc abstained có lý do.                       |
| S06  | Hiển thị dữ liệu gốc, gợi ý, bằng chứng và confidence; người dùng so sánh, sửa hoặc từ chối có lý do.                                             | Quyết định của người review hoặc yêu cầu kiểm tra thêm. |
| S07  | Khi chấp nhận, kiểm tra lại quyền, version, validator và xác nhận con người; giữ ranh giới nghiệp vụ trước gửi/ký.                                | accepted hoặc conflict/expired.                         |
| S08  | Lưu quyết định, artifact/source trace; thu hồi quyền hoặc đổi nguồn làm đề nghị cũ expired; feedback chỉ vào bộ dữ liệu phiên bản sau khi review. | Kết quả có truy vết.                                    |

Lưu ý: `rationale/source` của ground truth là do người gán trong dữ liệu đánh giá, không phải target do model tự tạo.

### 6.3. Luồng thay thế, ngoại lệ và cảnh báo

| Mã tham chiếu | Điều kiện | Xử lý |
|---|---|---|
| SIG-EX-07-01 | Không có quyền truy cập hồ sơ | Từ chối tại máy chủ, không trả dữ liệu vượt quyền. |
| SIG-EX-07-02 | Thiếu clause, playbook thiếu phiên bản hoặc không khớp loại hợp đồng | Trả lý do, không bịa nhãn; cho phép đối chiếu thủ công. |
| SIG-AF-07-01 / SIG-WRN-07-01 | Ca khó: phủ định kép, ngoại lệ phụ lục, tương đương từ khác | Gắn cảnh báo, giảm niềm tin hoặc abstain; không tự bỏ guardrail. |
| SIG-AF-07-01 / SIG-WRN-07-02 | Playbook quá hạn | Không so sánh, trả lý do và yêu cầu playbook hợp lệ. |
| SIG-AF-07-02 / SIG-WRN-07-02 | Nguồn, playbook hoặc quyền thay đổi | Kết quả cũ expired; không áp snapshot cũ vào bản mới. |
| SIG-EX-07-03 / SIG-WRN-07-05/06 | Confidence dưới ngưỡng, không đủ căn cứ hoặc playbook không áp dụng | Abstained, trả lý do và yêu cầu xem lại thủ công. |
| SIG-AF-07-03 | Model lỗi/timeout | Job failed, có mã theo dõi; nghiệp vụ gốc vẫn dùng được. |
| SIG-EX-07-05 | Người review từ chối | Rejected, bắt buộc có lý do; không áp kết quả; lưu truy vết tại S08. |
| SIG-AF-07-04 | Retry trùng hoặc chấp nhận đồng thời | Kiểm tra idempotency/version; không tạo hiệu ứng trùng. |
| SIG-EX-07-04 | Nhiều clause ứng viên hoặc mâu thuẫn | Cảnh báo, liệt kê nguồn; người review lựa chọn. |

Nguồn: REQUIREMENTS.md – SIG-MF-07; PMP-38 mục 3, 6 và 10. Mã AF/EX/WRN là mã phân rã của PMP-38; không tự đặt lại mã cho PMP-27.

### 6.4. Sơ đồ Main Flow

![SIG-MF-07 – AI phát hiện sai khác điều khoản](PMP-27-SIG-MF-07.svg)

**Hình 1.** Main Flow Diagram – SIG-MF-07. File nguồn chỉnh sửa: `PMP-27-SIG-MF-07.drawio`.

Sơ đồ là bản nháp đặc tả, thể hiện tám bước chính và các nhánh ngoại lệ; không phải bằng chứng runtime. Accepted và rejected đều được lưu tại S08.

## 7. Functional Requirement – SIG-FR-07

Hệ thống phải hỗ trợ đánh dấu sai khác điều khoản so với playbook đã duyệt bằng model sinh viên tự huấn luyện, có nguồn, đánh giá và kiểm tra quyền theo mục 13 của tài liệu yêu cầu.

| Mã phân rã đề xuất | Chức năng                                                                              | Luồng                |
|--------------------|----------------------------------------------------------------------------------------|----------------------|
| SIG-FR-07-01       | Chọn phạm vi, kiểm tra quyền và chốt snapshot.                                         | S01                  |
| SIG-FR-07-02       | Kiểm tra schema, chất lượng dữ liệu, cutoff và hiệu lực nguồn.                         | S02                  |
| SIG-FR-07-03       | Tạo job có idempotency key và version, trả mã theo dõi.                                | S03                  |
| SIG-FR-07-04       | Chạy model tự fine-tune nội bộ, kiểm tra quyền và nguồn.                               | S04                  |
| SIG-FR-07-05       | Validate output, áp ngưỡng đã khóa, trả nhãn và nguồn hoặc abstain.                    | S05                  |
| SIG-FR-07-06       | Hiển thị dữ liệu gốc, gợi ý và hỗ trợ người review sửa/từ chối.                        | S06                  |
| SIG-FR-07-07       | Chấp nhận sau kiểm tra quyền, version, validator và xác nhận con người.                | S07                  |
| SIG-FR-07-08       | Lưu quyết định, artifact, source trace, trạng thái hết hiệu lực và feedback đã review. | S08                  |
| SIG-FR-07-09       | Xử lý lỗi, retry chống trùng và không làm gián đoạn nghiệp vụ gốc.                     | S03–S08; AF-27-05/07 |

Các mã FR phân rã trên là đề xuất truy vết cho tài liệu cha; cần đồng bộ với PMP-38 trước khi phát hành.

## 8. Yêu cầu chi tiết SIG-AI-02-RQ-01 đến RQ-10

| Mã    | Nội dung bắt buộc                                                                                                                                                                                         | Đầu ra/bằng chứng cần có                                                                     |
|-------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| RQ-01 | Clause, playbook có phiên bản, loại hợp đồng, điều kiện đã xác nhận; ground truth gồm bốn nhãn trên từng điều kiện, rationale/source do người gán; schema, cutoff/horizon, nguồn và quyền trong manifest. | Data schema, manifest, rubric/nhãn do người gán; không suy nhãn từ model.                    |
| RQ-02 | Fine-tune clause–policy pair classifier/NLI, calibration, reject khi playbook không áp dụng.                                                                                                              | Train code, objective/loss, cấu hình, seed, artifact checksum, checkpoint/adapter thay đổi.  |
| RQ-03 | Tối thiểu 2.000 đối tượng độc lập; phân bố lớp và positive/test theo DATA-04; group theo nguồn, chống leakage; split thời gian/horizon khi cần; báo cáo rare/unknown/cold-start.                          | Manifest, split, thống kê lớp/slices; thiếu dữ liệu thì dừng G0, không dựng test ngẫu nhiên. |
| RQ-04 | Danh sách điều kiện, predicted label, source clause, playbook span, confidence/uncertainty, input_snapshot, cutoff, model/source/schema version, abstained.                                               | Output schema và test kiểm chứng nguồn/abstain.                                              |
| RQ-05 | Phủ định kép, ngoại lệ phụ lục, tương đương từ khác, playbook hết hiệu lực, thiếu ngữ cảnh; ít nhất hai điều kiện khó cùng xuất hiện.                                                                     | Dữ liệu thật/benchmark thích hợp, expected result cho từng nhóm và ca kết hợp.               |
| RQ-06 | Hai baseline tối thiểu: rule keyword và frozen NLI/model nền; cùng split/input/candidate pool; ít nhất hai ablation theo EXP-03.                                                                          | Bảng so sánh công bằng, cấu hình baseline/ablation và kết quả.                               |
| RQ-07 | Metric nhóm Classification, metric chính/phụ, CI/slices, calibration/coverage nếu có; cải thiện so baseline mạnh nhất đã khóa; không hạ ngưỡng sau mở test.                                               | Ngưỡng khóa G0, báo cáo metric và CI/slices; không coi ngưỡng là kết quả đo.                 |
| RQ-08 | Gắn vào SIG-MF-01/03 trước gửi/ký; không tự từ chối, không tư vấn pháp lý; tách đề nghị khỏi chứng từ gốc; kiểm tra quyền/version/validator/xác nhận con người.                                           | Test nghiệp vụ, phân quyền, version check, xác nhận người review.                            |
| RQ-09 | Train/infer/evaluate nội bộ; không dùng API ngoài thay phần học; idempotency, retry/timeout/failed, registry/checksum; stale source/ACL hết hiệu lực; SYS-01..04, LOCAL-01..03.                           | Cấu hình vận hành, log/test queue, quyền, registry, kiểm tra chạy nội bộ.                    |
| RQ-10 | Ít nhất 30 ca tích hợp SYS-05; phân tích ≥20 lỗi model; test độc lập, chạy lại từ checkout sạch; demo chấp nhận/từ chối và model down; test matrix FR→MF→AC.                                              | Bộ test, báo cáo lỗi, artifact, hướng dẫn chạy lại và bằng chứng G0–G4.                      |

Nguồn: `REQUIREMENTS.md`, mục 13.2; `AI_REQUIREMENTS_STANDARD.md` (ngưỡng và mã DATA/EXP/SYS/LOCAL cần đối chiếu bản chuẩn nhóm).

## 9. Acceptance Criteria – SIG-AC-07

### 9.1. Tiêu chí nghiệm thu tài liệu đặc tả PMP-27

| Mã           | Tiêu chí                                                                                                              |
|--------------|-----------------------------------------------------------------------------------------------------------------------|
| AC-27-DOC-01 | Có đầy đủ BR, UR, MF, FR, AC và truy vết 10 RQ.                                                                       |
| AC-27-DOC-02 | Sơ đồ SIG-MF-07 thể hiện tám bước, điểm kiểm tra quyền/version, nhánh abstain, rejected, expired, failed và conflict. |
| AC-27-DOC-03 | Đặc tả phân biệt bốn nhãn nghiệp vụ và các trạng thái xử lý.                                                          |
| AC-27-DOC-04 | Có nguồn đối chiếu, confidence, ranh giới AI chỉ đề nghị và người review quyết định cuối cùng.                        |
| AC-27-DOC-05 | Có danh sách chính sách Pending G0 và liên kết PMP-38, PMP-48, PMP-56; không tự coi Pending là Confirmed.             |
| AC-27-DOC-06 | Reviewer kiểm tra tính nhất quán giữa tài liệu, sơ đồ và yêu cầu gốc; các điểm chưa chốt được ghi rõ.                 |

### 9.2. Tiêu chí nghiệm thu chức năng/model thực tế

SIG-AC-07 yêu cầu đáp ứng mười RQ của SIG-AI-02, ngưỡng nhóm Classification đã khóa từ G0, các ca khó có dữ liệu thật/benchmark thích hợp và 30 ca tích hợp; có checkpoint học được và bằng chứng so sánh baseline/ablation. Không nghiệm thu bằng prompt, screenshot hoặc output ghi cứng.

Chỉ được kết luận chức năng/model đạt khi có đủ artifact và các gate G0..G4 theo tài liệu chuẩn. Tài liệu PMP-27 hoàn thành không đồng nghĩa với model đã được huấn luyện hoặc G0 Passed.

### 9.3. Test matrix tối thiểu đề xuất

| Mã test  | Tình huống                                                   | Kết quả mong đợi                                                   | Truy vết               |
|----------|--------------------------------------------------------------|--------------------------------------------------------------------|------------------------|
| TC-27-01 | Người có quyền yêu cầu kiểm tra hợp đồng và playbook hợp lệ. | Tạo job và trả đề nghị có nguồn, nhãn, confidence.                 | FR-07; MF-07; RQ-01/04 |
| TC-27-02 | Người không có quyền truy cập hồ sơ/nguồn.                   | Từ chối, không lộ dữ liệu vượt quyền.                              | MF-07; RQ-09           |
| TC-27-03 | Thiếu ngữ cảnh hoặc playbook không áp dụng.                  | Trả lý do và abstain, không bịa target.                            | MF-07; RQ-02/04/05     |
| TC-27-04 | Phủ định kép kết hợp ngoại lệ trong phụ lục.                 | Trả cảnh báo/đề nghị phù hợp, có nguồn; không tự bỏ guardrail.     | RQ-05                  |
| TC-27-05 | Người review từ chối đề nghị.                                | rejected có lý do, không áp kết quả.                               | MF-07 bước 6/8; RQ-08  |
| TC-27-06 | Người có quyền chấp nhận đề nghị còn hiệu lực.               | Kiểm tra quyền/version/validator; accepted và lưu trace.           | MF-07 bước 7/8; RQ-08  |
| TC-27-07 | Playbook hoặc quyền thay đổi trước khi áp.                   | Kết quả cũ expired, không áp snapshot cũ.                          | MF-07; RQ-09           |
| TC-27-08 | Model down/timeout; retry hoặc chấp nhận đồng thời.          | failed có mã theo dõi; retry chống trùng; nghiệp vụ gốc dùng được. | MF-07; RQ-09/10        |

Đây là test matrix minh họa cho đặc tả, không thay thế yêu cầu tối thiểu 30 ca tích hợp và các bằng chứng đánh giá model.

## 10. Bảo mật và yêu cầu phi chức năng

- Kiểm tra quyền truy cập nguồn và thao tác theo vai trò; không cấp mọi quyền cho mọi tác nhân.
- Kiểm tra lại quyền khi tạo job, khi chạy, trước khi trả hoặc áp kết quả; không áp dữ liệu stale.
- Lưu snapshot, version, người thực hiện, thời điểm, lý do và model/source trace.
- Queue có idempotency, timeout, retry chống trùng, failed state và mã theo dõi.
- Model registry có version/checksum; train/infer/evaluate nội bộ, không dùng API ngoài thay phần học.
- Áp dụng SYS-01..04 và LOCAL-01..03 theo chuẩn AI; không đưa hợp đồng/playbook hạn chế lên nơi công khai khi chưa có quyền.
- Không làm gián đoạn nghiệp vụ gốc khi model lỗi; kiểm tra concurrency, conflict và rollback theo phạm vi test được phê duyệt.

## 11. Phụ thuộc và chính sách Pending G0

| Phụ thuộc/chính sách | Nội dung                                                                 | Trạng thái                      |
|----------------------|--------------------------------------------------------------------------|---------------------------------|
| PMP-38               | Đặc tả con SIG-UR-07, MF-07, FR, AC và sơ đồ chi tiết.                   | Tham chiếu bản Draft            |
| PMP-48               | Dữ liệu, quy mô, nguồn, quyền sử dụng và khả thi AI-02.                  | Cần đối chiếu kết luận mới nhất |
| PMP-56               | Business Rules Register và chính sách playbook AI-02 (SIG-G0-DEC-13; BRR-38..45).    | Cần đối chiếu/duyệt             |
| Playbook             | Nội dung, phiên bản, loại hợp đồng, hiệu lực, người duyệt.               | Pending G0                      |
| Nhãn/rubric          | Định nghĩa bốn nhãn, rubric gán nhãn và kiểm tra nhãn.                   | Pending G0                      |
| Ngưỡng               | Ngưỡng Classification, abstain, reject khi không áp dụng; timeout/retry. | Pending G0                      |
| Quyền                | Người review được ủy quyền, quyền xem/sửa/chấp nhận và truy cập nguồn.   | Pending G0                      |
| Dữ liệu              | Nguồn, giấy phép, quyền sử dụng, manifest và đủ quy mô.                  | Pending G0                      |
| Hạ tầng              | Phần cứng, kiến trúc model nội bộ, khả năng vận hành.                    | Pending G0                      |
| Thẩm quyền G0        | Người có quyền xác nhận G0 trước khi huấn luyện.                         | Pending G0                      |

Không tự chốt các giá trị hoặc trạng thái chưa có phê duyệt. Nếu chưa đủ dữ liệu theo RQ-03 thì dừng G0 theo yêu cầu gốc. PMP-49 là nơi tổng hợp kết quả PMP-47/PMP-48, tài nguyên, kiến trúc và tích hợp để đề xuất Go/No-Go G0; tài liệu này không thay thế quyết định đó.

## 12. Ma trận truy vết yêu cầu cha – con

| Yêu cầu cha            | Nội dung                                                    | Yêu cầu con / phần đặc tả         | Bằng chứng cần kiểm tra                     |
|------------------------|-------------------------------------------------------------|-----------------------------------|---------------------------------------------|
| SIG-BR-05              | Mục tiêu nghiệp vụ                                          | SIG-UR-07; PMP-38 mục 4–5         | User Story, BRR                             |
| SIG-UR-07              | Nhu cầu người review                                        | PMP-38 mục 5                      | Input/output, tác nhân, quyền               |
| SIG-MF-07              | Tám bước và ngoại lệ                                        | PMP-38 mục 6–7; sơ đồ draw.io     | S01–S08, AF, nhánh lỗi                      |
| SIG-FR-07              | Chức năng AI có nguồn, đánh giá, quyền                      | PMP-38 mục 8; FR phân rã          | FR→MF→AC                                    |
| SIG-AC-07              | Nghiệm thu đủ 10 RQ, Classification, ca khó, 30 ca tích hợp | PMP-38 mục 9; test matrix         | Test độc lập, checkpoint, baseline/ablation |
| SIG-AI-02-RQ-01..10    | Dữ liệu, model, output, đánh giá, vận hành                  | PMP-38 ma trận RQ; PMP-48, PMP-56 | Manifest, code, metric, logs, artifacts     |
| PMP-56 / SIG-G0-DEC-13 | Chính sách AI-02 và playbook                                | BRR và Pending G0                 | Quyết định có thẩm quyền                    |

Lưu ý: cần đối chiếu số mục và mã phân rã chính xác với phiên bản PMP-38 mới nhất trước khi đưa vào PR.

## 13. Tài liệu tham chiếu

- Đề bài Jira PMP-27 – SIG-UR-07: AI phát hiện sai khác điều khoản (nội dung người dùng cung cấp).
- `REQUIREMENTS.md` – phân hệ Sign, mục 5 và 13.2: SIG-FR-07, SIG-MF-07, SIG-AC-07, SIG-AI-02-RQ-01 đến RQ-10.
- `AI_REQUIREMENTS_STANDARD.md` – chuẩn AI chung, ngưỡng Classification, DATA, EXP, SYS, LOCAL.
- `PMP-38-SIG-UR-07.md` – đặc tả con AI-02, bản Draft.
- `PMP-56-Business-Policy-G0.md` – chính sách G0, mục SIG-G0-DEC-13.
- PMP-48 – khảo sát dữ liệu và khả thi AI-02 (cần đối chiếu phiên bản mới nhất).
- PMP-49 – tổng hợp kết quả PMP-47/PMP-48, tài nguyên và tích hợp để đề xuất Go/No-Go G0.

## 14. Checklist review và Change Log

### 14.1. Checklist

| Nội dung                                   | Trạng thái                                   |
|--------------------------------------------|----------------------------------------------|
| Đối chiếu đề bài PMP-27 và REQUIREMENTS.md | Đã soạn bản Draft                            |
| Đối chiếu 10 RQ và tám bước MF             | Đã soạn bản Draft                            |
| Sơ đồ draw.io và SVG                       | Đã tạo bản Draft                             |
| Đối chiếu chính sách G0 với PMP-56         | Cần reviewer/Leader xác nhận                 |
| Đối chiếu chuẩn AI và ngưỡng đã khóa       | Cần kiểm tra phiên bản mới nhất              |
| Đối chiếu PMP-38, PMP-48 và mã truy vết    | Cần kiểm tra phiên bản mới nhất              |
| Reviewer xác nhận tài liệu                 | Pending                                      |
| Huấn luyện model, chạy test, G0 Passed     | Không khẳng định; ngoài kết quả tài liệu này |

### 14.2. Change Log

| Phiên bản | Nội dung                                                                                   | Trạng thái         |
|-----------|--------------------------------------------------------------------------------------------|--------------------|
| v0.1 | Rà soát theo REQUIREMENTS.md, PMP-38 và PMP-56; chuẩn hóa mã AF/EX/WRN, làm rõ DEC-13, bổ sung PMP-49 và sửa luồng rejected vào S08. |

**Kết luận:** PMP-27 mô tả yêu cầu cha của chức năng AI-02 phát hiện sai khác điều khoản so với playbook đã duyệt. AI chỉ hỗ trợ đối chiếu và cung cấp nguồn; người review được ủy quyền quyết định cuối cùng. Việc hoàn thành tài liệu không thay thế bằng chứng triển khai, đánh giá model hoặc phê duyệt G0.
