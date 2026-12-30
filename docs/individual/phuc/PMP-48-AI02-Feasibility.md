# PMP-48 – KHẢO SÁT NGUỒN DỮ LIỆU VÀ ĐÁNH GIÁ TÍNH KHẢ THI TẠI G0 CỦA SIG-AI-02

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Phân hệ | Sign |
| Mã nhiệm vụ | PMP-48 |
| Chức năng | SIG-AI-02 – Đánh dấu sai khác điều khoản so với Playbook đã duyệt |
| Yêu cầu liên quan | SIG-FR-07, SIG-MF-07, SIG-AC-07, SIG-AI-02-RQ-01 đến RQ-10 |
| Người thực hiện ban đầu | Nguyễn Huỳnh Thiên Phúc |
| Người tiếp nhận bàn giao | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Phiên bản | v0.2 |
| Trạng thái tài liệu | Draft for Review |
| Gate | G0 – Conditional Go cho thiết kế và chuẩn bị dữ liệu; G0 AI chưa Passed |
| Ngày cập nhật | 30/12/2026 |
| Tài liệu phụ thuộc | PMP-38, PMP-40, PMP-56, AI_REQUIREMENTS_STANDARD.md, REQUIREMENTS.md |
| Nhiệm vụ tiếp theo | PMP-49 |

> **Quy ước:** “Đã kiểm chứng” là thông tin có căn cứ từ nguồn được dẫn chiếu. “Đề xuất” là phương án kỹ thuật chưa được phê duyệt. “Pending Confirmation” là nội dung cần Leader hoặc chủ nhiệm dự án xác nhận. Tài liệu này đánh giá tính khả thi tại G0, không công bố kết quả huấn luyện hoặc hiệu năng mô hình chưa được thực nghiệm.

---

## 2. Mục tiêu, phạm vi và nguyên tắc đánh giá G0

### 2.1. Mục tiêu

Tài liệu đánh giá tính khả thi của SIG-AI-02 – chức năng hỗ trợ phát hiện sai khác giữa điều khoản hợp đồng và điều kiện trong Playbook đã được phê duyệt.

Nội dung khảo sát bao gồm:

- Đối chiếu SIG-FR-07, SIG-MF-07, SIG-AC-07 và 10 yêu cầu SIG-AI-02-RQ-01 đến RQ-10.
- Khảo sát nguồn dữ liệu hợp đồng công khai và khả năng hình thành dữ liệu nội bộ tiếng Việt.
- Xác định đơn vị dữ liệu, quy mô mục tiêu, phân bố nhãn và yêu cầu chống rò rỉ dữ liệu.
- Đề xuất quy trình gán nhãn, kiểm tra chất lượng và xử lý bất đồng.
- Đề xuất kiến trúc mô hình tự fine-tune, Baseline, Ablation và protocol EXP-01.
- Đánh giá sơ bộ phần cứng, thời gian, môi trường vận hành nội bộ và giới hạn nghiệp vụ.
- Đưa ra kết luận đề xuất cho G0 và các điều kiện cần hoàn thành ở G1, G2 và các gate tiếp theo.

### 2.2. Phạm vi thực hiện

| Nội dung | Phạm vi trong PMP-48 |
|---|---|
| Đối chiếu yêu cầu AI-02 | Thực hiện |
| Khảo sát dataset công khai | Thực hiện |
| Kiểm tra dữ liệu nội bộ | Ghi nhận theo bằng chứng hiện có |
| Định nghĩa đơn vị dữ liệu | Đề xuất và chờ đối chiếu DATA-04 |
| Xây dựng quy tắc phân lớp | Đề xuất |
| Đề xuất Group Splitting | Thực hiện ở mức thiết kế |
| Thiết kế Baseline và Ablation | Đề xuất |
| Xây dựng protocol EXP-01 | Đề xuất |
| Benchmark phần cứng | Chưa thực hiện |
| Thu thập đủ 2.000 mẫu | Không thuộc phạm vi PMP-48 |
| Gán nhãn toàn bộ dataset | Không thuộc phạm vi PMP-48 |
| Huấn luyện mô hình thực tế | Không thuộc phạm vi PMP-48 |
| Công bố kết quả Macro-F1/ECE | Không thực hiện khi chưa có thực nghiệm |
| Phê duyệt G0 chính thức | Thuộc thẩm quyền Leader/chủ nhiệm dự án |

### 2.3. Nguyên tắc đánh giá

1. Không tạo số liệu dữ liệu, kết quả thực nghiệm hoặc bằng chứng kỹ thuật chưa tồn tại.
2. Phân biệt rõ số liệu dataset công khai với dữ liệu hợp lệ của dự án.
3. Không xem dữ liệu tiếng Anh là dữ liệu tiếng Việt tương đương.
4. Không tính các mẫu sinh từ cùng một nguồn thành nhiều đối tượng độc lập nếu chưa đáp ứng quy tắc độc lập.
5. Không sử dụng tập Test để huấn luyện, điều chỉnh tham số hoặc chọn checkpoint.
6. Không tự hạ chỉ tiêu DATA-04 để phù hợp với lượng dữ liệu đang có.
7. Không tự quyết định các chính sách còn Pending trong PMP-56.
8. AI-02 chỉ hỗ trợ người có thẩm quyền xem xét, không thay thế quyết định nghiệp vụ hoặc tư vấn pháp lý.

### 2.4. Ranh giới nghiệp vụ với MF-02

SIG-AI-02 tập trung vào việc đánh giá mức độ phù hợp của điều khoản hợp đồng với Playbook đã được phê duyệt.

Các nghiệp vụ phát hành hồ sơ, phát hành lời mời ký, xác minh danh tính, quản lý token và quyền ký thuộc luồng nghiệp vụ tương ứng, không thuộc chức năng trực tiếp của AI-02.

Kết quả AI không được dùng để:

- Tự cấp quyền ký hoặc thay đổi người ký.
- Bỏ qua bước xác minh danh tính.
- Tự động từ chối hoặc hủy hợp đồng.
- Tự sửa đổi chứng từ gốc.
- Đưa ra kết luận pháp lý thay người có thẩm quyền.

---

## 3. Tài liệu nguồn và căn cứ chuẩn mực

| Mã | Tài liệu | Vai trò |
|---|---|---|
| SRC-01 | `REQUIREMENTS.md` | Căn cứ yêu cầu chức năng, Main Flow, Acceptance Criteria và RQ của SIG-AI-02 |
| SRC-02 | `AI_REQUIREMENTS_STANDARD.md` | Căn cứ DATA-01..04, EXP-01..04, SYS-01..05 và LOCAL-01..03 |
| SRC-03 | `PMP-38` | Đặc tả SIG-UR-07/SIG-FR-07, nhãn nghiệp vụ, cảnh báo và Main Flow |
| SRC-04 | `PMP-40` | Kết quả Fit-Gap Odoo Community 19.0 |
| SRC-05 | `PMP-56` | Chính sách nghiệp vụ G0, quản lý Playbook và các quyết định còn Pending |
| SRC-06 | Jira PMP-48 | Phạm vi nhiệm vụ và yêu cầu bàn giao |
| SRC-07 | PR #32 | Bản báo cáo gốc và nhận xét review |
| SRC-08 | ContractNLI | Dataset tham khảo cho bài toán NLI trên hợp đồng |
| SRC-09 | MAUD v1 | Dataset tham khảo cho đọc hiểu và phân tích hợp đồng M&A |
| SRC-10 | CUAD v1 | Dataset tham khảo cho nhận diện và trích xuất điều khoản |

**Lưu ý về căn cứ nội bộ:** Các mã tài liệu trên là danh mục truy vết. Phiên bản chuẩn được dùng để chốt yêu cầu phải là phiên bản thực tế trong repository và được Leader xác nhận. Không mặc định bản dự thảo PMP-56 là chính sách đã được phê duyệt cuối cùng.

---

## 4. Đối chiếu SIG-AI-02 với yêu cầu hệ thống

### 4.1. Bảng đối chiếu 10 yêu cầu kỹ thuật

| Mã yêu cầu | Nội dung chính | Đánh giá tại G0 | Trạng thái |
|---|---|---|---|
| RQ-01 | Input Clause, Playbook có phiên bản, target 4 nhãn, rationale và source span | Đã có hướng thiết kế schema; chưa có dataset tiếng Việt được xác nhận | Đặc tả một phần |
| RQ-02 | Mô hình tự học, fine-tune, calibration và abstain | Có phương án kiến trúc; chưa huấn luyện | Đề xuất |
| RQ-03 | Quy mô dữ liệu và chia tập chống leakage | Chưa có dữ liệu tiếng Việt hợp lệ được xác minh đáp ứng quy mô sàn | Chưa đáp ứng |
| RQ-04 | Output, confidence, evidence span, snapshot và version | Có thể thiết kế theo PMP-38; cần kiểm tra tính nhất quán schema | Đặc tả |
| RQ-05 | Xử lý phủ định, ngoại lệ, diễn đạt tương đương, Playbook hết hiệu lực và thiếu ngữ cảnh | Đã xác định các nhóm tình huống khó; chưa có tập kiểm thử thực tế | Đã thiết kế |
| RQ-06 | Hai Baseline và tối thiểu hai Ablation theo chuẩn | Đã đề xuất; cần tách cấu hình trùng lặp | Đề xuất |
| RQ-07 | Macro-F1, Recall từng lớp, Delta Improvement và ECE | Có khung chỉ số; chưa có kết quả thực nghiệm | Chưa đo |
| RQ-08 | Tích hợp nghiệp vụ, người review quyết định cuối cùng | Có thể triển khai theo luồng review; chưa phải bằng chứng tích hợp hoàn chỉnh | Đặc tả |
| RQ-09 | Vận hành nội bộ, không phụ thuộc Cloud API, quản lý Job và Model Registry | Đã xác định nguyên tắc; chưa có bằng chứng triển khai allowlist/deny-egress | Đề xuất |
| RQ-10 | Kiểm thử tích hợp, phân tích lỗi và khả năng tái lập | Chưa có mô hình và tập Test độc lập để nghiệm thu | Chưa thực hiện |

### 4.2. Đối chiếu SIG-FR-07

SIG-FR-07 yêu cầu hệ thống hỗ trợ phát hiện sai khác giữa điều khoản hợp đồng và Playbook, có khả năng giải thích, truy xuất nguồn và phân quyền.

Đánh giá:

- Phần nghiệp vụ có thể được đặc tả trong Odoo.
- Phần AI cần một mô hình tự huấn luyện hoặc fine-tune có checkpoint và bằng chứng thay đổi trọng số.
- Cần lưu lại nguồn dữ liệu, phiên bản Playbook, phiên bản mô hình và bằng chứng điều khoản.
- Chưa đủ căn cứ xác nhận khả năng đạt các ngưỡng chất lượng khi chưa có dữ liệu và thực nghiệm.

### 4.3. Đối chiếu SIG-MF-07

Luồng xử lý dự kiến:

1. Chốt snapshot hợp đồng và Playbook.
2. Kiểm tra tính hợp lệ, quyền truy cập và phiên bản dữ liệu.
3. Tạo yêu cầu xử lý AI.
4. Worker thực hiện suy luận bằng mô hình nội bộ.
5. Kiểm tra kết quả, confidence và điều kiện abstain.
6. Hiển thị kết quả cùng bằng chứng cho người review.
7. Người có thẩm quyền xem xét và đưa ra quyết định.
8. Lưu quyết định, phiên bản dữ liệu và thông tin truy vết.

**Đánh giá:** Luồng trên có thể được thiết kế trong kiến trúc Odoo, nhưng khả năng vận hành thực tế cần được kiểm chứng qua các giai đoạn triển khai và kiểm thử.

### 4.4. Đối chiếu SIG-AC-07

SIG-AC-07 cần được đánh giá theo từng gate, không gộp điều kiện khảo sát, dữ liệu, huấn luyện và nghiệm thu thành một bước.

Tại PMP-48, chưa có bằng chứng để xác nhận Macro-F1, Recall, ECE, kiểm thử tích hợp hoặc phân tích lỗi. Những nội dung này phải được thực hiện tại các giai đoạn tương ứng.

---

## 5. Khảo sát nguồn dữ liệu và đánh giá khoảng thiếu

### 5.1. Định nghĩa đơn vị dữ liệu

Đối với bài toán SIG-AI-02, đơn vị đánh giá dự kiến là một trường hợp đối chiếu giữa:

- Một hợp đồng nguồn.
- Một phiên bản Playbook đã được xác nhận.
- Một điều kiện hoặc quy tắc trong Playbook.
- Một điều khoản liên quan trong hợp đồng, nếu tồn tại.
- Một nhãn kết quả và bằng chứng giải thích.

Schema đề xuất:

| Trường | Ý nghĩa |
|---|---|
| `Contract_ID` | Định danh hợp đồng nguồn |
| `Source_ID` | Định danh nguồn gốc tài liệu |
| `Template_ID` | Định danh mẫu hợp đồng nếu có |
| `Playbook_ID` | Định danh Playbook |
| `Playbook_Version` | Phiên bản Playbook |
| `PolicyCondition_ID` | Điều kiện được đối chiếu |
| `Clause_ID` | Điều khoản tương ứng, có thể rỗng nếu thiếu |
| `Label` | Nhãn kết quả |
| `Rationale` | Lý do gán nhãn |
| `Clause_Span` | Vị trí bằng chứng trong hợp đồng |
| `Policy_Span` | Vị trí điều kiện trong Playbook |
| `Source_Permission` | Căn cứ quyền sử dụng |
| `Data_Version` | Phiên bản dữ liệu |
| `SHA256` | Hash kiểm tra tính toàn vẹn |

**Nguyên tắc độc lập:**

1. Không mặc định mỗi cặp Clause–Policy từ cùng một hợp đồng là một đối tượng độc lập.
2. Các bản sao, thay đổi định dạng, paraphrase hoặc biến thể từ cùng một hợp đồng gốc không được tự động tính thành mẫu mới.
3. Các mẫu cùng `Source_ID` hoặc `Template_ID` cần được xem xét chung khi chia tập.
4. Việc tính số lượng đối tượng hợp lệ phải căn cứ vào định nghĩa DATA-04 được xác nhận.
5. Mỗi mẫu phải có nguồn, quyền sử dụng, phiên bản và bằng chứng truy vết.

**Điểm cần xác nhận:** Định nghĩa trên là phương án vận hành đề xuất. Cần đối chiếu chính xác với định nghĩa “independent object” trong DATA-04 trước khi chính thức chốt số lượng dataset. Không tự khẳng định 2.000 cặp Clause–Policy đồng nghĩa với 2.000 đối tượng độc lập.

### 5.2. Khảo sát dataset công khai

| Dataset | Quy mô và nội dung | Mức độ phù hợp | Hạn chế |
|---|---|---|---|
| ContractNLI | 607 NDA, 17 giả thuyết; bài toán NLI trên hợp đồng và xác định evidence span | Cao về phương pháp đối chiếu hợp đồng – điều kiện | Tiếng Anh, 3 nhãn NLI, không tương đương trực tiếp 4 nhãn của dự án |
| MAUD v1 | 152 hợp đồng M&A, 92 câu hỏi, hơn 47.000 nhãn/annotations | Hữu ích cho đọc hiểu điều khoản và cấu trúc câu hỏi nghiệp vụ | Tiếng Anh, tập trung M&A, không trực tiếp tương đương bài toán Clause–Playbook tiếng Việt |
| CUAD v1 | 510 hợp đồng thương mại, 41 loại điều khoản, hơn 13.000 nhãn | Hữu ích cho nhận diện và trích xuất điều khoản | Chủ yếu là bài toán extraction, không trực tiếp giải quyết đối chiếu với Playbook |
| Hợp đồng và Playbook nội bộ | Chưa có mẫu tiếng Việt được xác minh trong phạm vi khảo sát | Phù hợp nhất với nghiệp vụ đích | Thiếu dữ liệu, quyền sử dụng và nhãn đã kiểm tra |
| Dữ liệu tổng hợp | Có thể tạo tình huống bổ sung phục vụ phát triển | Hữu ích cho stress test và phát triển ban đầu | Không được tự xem là dữ liệu Test độc lập hoặc thay thế dữ liệu thực tế |

**Nguồn tham khảo chính thức:**

- ContractNLI – Stanford: https://stanfordnlp.github.io/contract-nli/
- ContractNLI – Findings of EMNLP 2021: https://aclanthology.org/2021.findings-emnlp.164/
- MAUD v1 – Zenodo: https://zenodo.org/records/7500064
- MAUD – The Atticus Project: https://www.atticusprojectai.org/maud/
- CUAD – The Atticus Project: https://www.atticusprojectai.org/cuad/

**Căn cứ giấy phép:**

- MAUD v1 và CUAD được Atticus Project công bố theo CC BY 4.0. Khi sử dụng phải lưu nguồn, phiên bản và tuân thủ điều kiện ghi công.
- ContractNLI có điều khoản sử dụng dataset riêng. Không tự ghi CC BY 4.0 cho ContractNLI; cần kiểm tra và lưu lại điều khoản sử dụng đi kèm dataset trước khi đưa vào pipeline.
- Quyền sử dụng dữ liệu công khai không đồng nghĩa với quyền sử dụng dữ liệu hợp đồng nội bộ của dự án.
- Trước khi đưa bất kỳ dữ liệu nào vào huấn luyện, phải kiểm tra giấy phép, điều khoản sử dụng, nguồn gốc và quyền xử lý.

### 5.3. Đánh giá DATA-04 và phương án phân bổ dữ liệu

Theo nội dung review PMP-48, các chỉ tiêu cần đối chiếu gồm:

- Tối thiểu 2.000 đối tượng độc lập.
- Tối thiểu 100 đối tượng cho mỗi lớp.
- Tối thiểu 30 đối tượng mỗi lớp trong tập Test.

Bốn nhãn đầu ra được sử dụng trong thiết kế SIG-AI-02:

| Nhãn | Định nghĩa nghiệp vụ |
|---|---|
| `compliant` | Điều khoản phù hợp với điều kiện trong Playbook đã duyệt |
| `deviation` | Điều khoản tồn tại nhưng có nội dung khác hoặc vi phạm điều kiện trong Playbook |
| `missing` | Không tìm thấy điều khoản bắt buộc sau khi đã kiểm tra phạm vi hợp đồng và phụ lục |
| `insufficient-context` | Thiếu tài liệu, ngữ cảnh hoặc thông tin cần thiết để đưa ra kết luận đáng tin cậy |

Bốn nhãn trên là **nhãn đầu ra của bài toán**, không phải bốn loại hợp đồng. Cần phân biệt chúng với nhóm nghiệp vụ hoặc loại hợp đồng dùng để kiểm tra độ bao phủ dữ liệu.

#### Phương án phân bổ mục tiêu

Để tránh trường hợp có đủ tổng số mẫu nhưng thiếu mẫu ở một nhãn, đề xuất phân bổ cân bằng như sau:

| Nhãn | Tổng mục tiêu | Train 70% | Validation 15% | Test 15% |
|---|---:|---:|---:|---:|
| `compliant` | 500 | 350 | 75 | 75 |
| `deviation` | 500 | 350 | 75 | 75 |
| `missing` | 500 | 350 | 75 | 75 |
| `insufficient-context` | 500 | 350 | 75 | 75 |
| **Tổng** | **2.000** | **1.400** | **300** | **300** |

Phương án này đáp ứng về mặt số học các mức mục tiêu 2.000 tổng thể, 100 mỗi lớp và 30 mỗi lớp Test.

Tuy nhiên:

- Đây là **phân bổ mục tiêu đề xuất**, không phải số liệu dữ liệu đã thu thập.
- Không được chia nhỏ các nhóm nguồn chỉ để đạt đủ số lượng từng tập.
- Nếu Group Splitting làm cho phân bố thực tế khác bảng, phải báo cáo chênh lệch và xin xác nhận phương án xử lý.
- Không được kết luận DATA-04 đạt chỉ vì tổng Test có 300 mẫu; phải kiểm tra riêng từng lớp.
- Cần xác nhận liệu DATA-04 có yêu cầu bổ sung về nhóm nghiệp vụ, loại hợp đồng hoặc tiêu chí độc lập khác hay không.

### 5.4. Gap Analysis

| Chỉ tiêu | Mục tiêu | Hiện trạng khảo sát | Khoảng thiếu |
|---|---:|---:|---|
| Đối tượng độc lập | 2.000 | 0 mẫu tiếng Việt được xác minh | 2.000 |
| `compliant` | 500 theo phương án đề xuất | Chưa có dữ liệu được xác minh | Chưa đáp ứng |
| `deviation` | 500 theo phương án đề xuất | Chưa có dữ liệu được xác minh | Chưa đáp ứng |
| `missing` | 500 theo phương án đề xuất | Chưa có dữ liệu được xác minh | Chưa đáp ứng |
| `insufficient-context` | 500 theo phương án đề xuất | Chưa có dữ liệu được xác minh | Chưa đáp ứng |
| Test từng lớp | Tối thiểu 30/lớp | Chưa có Test độc lập | Chưa đáp ứng |
| Quyền sử dụng | Có căn cứ cho từng nguồn | Chưa có bộ dữ liệu nội bộ được xác nhận | Pending |

**Kết luận:** Dataset công khai có giá trị tham khảo phương pháp và hỗ trợ phát triển, nhưng không chứng minh dự án đã có đủ 2.000 đối tượng hợp lệ theo yêu cầu DATA-04. Dữ liệu nội bộ tiếng Việt vẫn là khoảng thiếu quan trọng.

---

## 6. Quy trình gán nhãn và kiểm soát chất lượng

### 6.1. Schema nhãn

Mỗi mẫu cần có tối thiểu:

- Input Clause và Policy Condition.
- Nhãn cuối cùng.
- Lý do gán nhãn.
- Bằng chứng trong hợp đồng.
- Bằng chứng trong Playbook.
- Người gán nhãn và thời điểm gán.
- Phiên bản Labeling Guideline.
- Trạng thái xác nhận hoặc phân xử.

Không được suy ra nhãn chuẩn từ kết quả dự đoán của mô hình.

### 6.2. Kiểm tra nhãn chủ quan

Đề xuất quy trình:

1. Hai người gán nhãn độc lập trên một tập mẫu được chọn.
2. Không để người gán nhãn nhìn thấy kết quả của người còn lại trước khi hoàn tất.
3. Tính tỷ lệ đồng thuận và Cohen’s Kappa đối với dữ liệu phân loại phù hợp.
4. Lưu danh sách mẫu bất đồng.
5. Chuyển mẫu bất đồng cho người có chuyên môn xem xét.
6. Cập nhật Labeling Guideline đối với trường hợp dễ nhầm lẫn.

Công thức Cohen’s Kappa:

\[
\kappa = \frac{P_o-P_e}{1-P_e}
\]

Trong đó:

- \(P_o\): tỷ lệ đồng thuận quan sát.
- \(P_e\): tỷ lệ đồng thuận kỳ vọng do ngẫu nhiên.

Tỷ lệ 20% gán nhãn kép được giữ như phương án kiểm soát chất lượng đề xuất từ bản gốc, nhưng cần đối chiếu DATA-02 trước khi xem là yêu cầu bắt buộc. Với dataset mục tiêu 2.000 mẫu, 20% tương ứng 400 mẫu.

Không tự đặt ngưỡng Kappa bắt buộc 0,70 nếu chưa có căn cứ trong chuẩn hoặc quyết định của Leader.

**Trạng thái G0:** Chưa có kết quả Kappa thực tế vì chưa có dataset tiếng Việt được gán nhãn độc lập.

---

## 7. Phương án chia dữ liệu và phòng chống rò rỉ

### 7.1. Group Splitting

Đề xuất chia dữ liệu theo tỷ lệ mục tiêu:

- Train: 70%.
- Validation: 15%.
- Test: 15%.

Khóa nhóm cần xem xét:

- `Contract_ID`: hợp đồng nguồn.
- `Source_ID`: nguồn tài liệu.
- `Template_ID`: mẫu hợp đồng.
- `Playbook_ID` và `Playbook_Version`: phiên bản điều kiện đối chiếu.

Các mẫu có quan hệ nguồn gốc phải được gom nhóm trước khi chia. Không để bản sao hoặc biến thể gần giống của cùng một hợp đồng xuất hiện đồng thời trong Train và Test.

Việc chọn Group Key cuối cùng phải dựa trên cấu trúc dataset và định nghĩa độc lập được xác nhận.

### 7.2. Kiểm soát Leakage

1. Deduplication trước khi chia dữ liệu.
2. Sử dụng SHA-256 để kiểm tra tệp và snapshot dữ liệu.
3. Kiểm tra trùng lặp chính xác và, khi có điều kiện, kiểm tra văn bản gần giống.
4. Chia nhóm nguồn trước khi thực hiện augmentation hoặc paraphrasing.
5. Chỉ fit các bước tiền xử lý có học tham số trên Train.
6. Không dùng Test để điều chỉnh threshold, hyperparameter hoặc checkpoint.
7. Lưu manifest của từng tập.
8. Khóa Test sau khi xác nhận phân chia.
9. Lưu phiên bản dataset, script chia dữ liệu và seed.
10. Kiểm tra không có Group Key trùng giữa Train, Validation và Test.

### 7.3. Manifest đề xuất

| Trường | Ý nghĩa |
|---|---|
| `Sample_ID` | Mã mẫu |
| `Contract_ID` | Mã hợp đồng |
| `Source_ID` | Nguồn gốc |
| `Template_ID` | Mẫu văn bản |
| `Playbook_Version` | Phiên bản Playbook |
| `Label` | Nhãn |
| `Split` | Train/Validation/Test |
| `SHA256` | Hash dữ liệu |
| `Permission_Status` | Trạng thái quyền sử dụng |
| `Dataset_Version` | Phiên bản dataset |

**Trạng thái G0:** Đây là phương án thiết kế; chưa có manifest hoặc kết quả audit leakage thực tế.

---

## 8. Kiến trúc mô hình, Baseline, Ablation và protocol thực nghiệm

### 8.1. Phương án mô hình tự huấn luyện

Bài toán được đề xuất theo hướng Clause–Policy Pair Classification, tham khảo Natural Language Inference.

**Input:**

- Clause trong hợp đồng.
- Policy Condition trong Playbook.
- Thông tin loại hợp đồng và phiên bản Playbook khi được phép sử dụng.

**Output:**

- Một trong bốn nhãn nghiệp vụ.
- Confidence Score.
- Source Clause Span.
- Policy Span.
- Rationale.
- Trạng thái Abstain nếu không đủ điều kiện kết luận.

#### Backbone ứng viên

| Mô hình | Đặc điểm | Đánh giá |
|---|---|---|
| PhoBERT | Mô hình pretrained chuyên cho tiếng Việt | Ứng viên phù hợp để khảo sát dữ liệu tiếng Việt; cần kiểm tra license, giới hạn đầu vào và tài nguyên |
| XLM-RoBERTa | Mô hình pretrained đa ngôn ngữ | Ứng viên đối chứng; cần kiểm tra hiệu năng thực tế trên hợp đồng tiếng Việt |

Chưa chốt mô hình chính thức tại G0. Việc lựa chọn phải căn cứ vào thực nghiệm cùng dữ liệu, cùng split và cùng tiêu chí đánh giá.

Không được coi việc tải pretrained model là hoàn thành yêu cầu tự học. Giai đoạn huấn luyện phải có mã train, cấu hình, loss, seed, checkpoint/adapter và checksum chứng minh trọng số đã thay đổi.

### 8.2. Baseline

**Baseline 1 – Keyword & Rule Engine**

- Dùng Regex và quy tắc đối chiếu từ khóa.
- Kiểm tra các giá trị như thời hạn, tỷ lệ phần trăm, nghĩa vụ, điều kiện chấm dứt và các cụm từ quan trọng.
- Không yêu cầu huấn luyện mô hình.
- Mục đích: tạo mốc so sánh đơn giản, dễ giải thích.

**Baseline 2 – Frozen Encoder + Trained Classification Head**

- Sử dụng pretrained encoder.
- Đóng băng trọng số encoder.
- Chỉ huấn luyện classification head.
- Mục đích: đánh giá hiệu năng khi không cập nhật trọng số backbone.

Hai Baseline phải sử dụng cùng dữ liệu, cùng split, cùng target và cùng quy tắc đánh giá.

### 8.3. Ablation Study

Để không tính trùng cấu hình với Baseline 2, thiết kế Ablation được chỉnh như sau:

**Ablation 1 – Without Domain Fine-tuning (Pending Design Confirmation)**

- Chỉ được triển khai nếu phương pháp đề xuất có một bước domain fine-tuning riêng biệt so với Baseline 2.
- Nếu cấu hình thực tế vẫn là Frozen Encoder + Trained Classification Head thì đó chính là Baseline 2, không được ghi nhận thành một thí nghiệm Ablation độc lập.
- Trước khi chạy cần ghi rõ thành phần bị loại bỏ, cấu hình đối chứng và giả thuyết cần kiểm tra.

**Ablation 2 – Without Calibration**

- Giữ nguyên mô hình và dữ liệu.
- Loại bỏ bước hiệu chỉnh xác suất.
- So sánh ảnh hưởng đến ECE, Brier Score và độ tin cậy dự đoán.

**Ablation 3 – Without Abstain**

- Giữ nguyên mô hình.
- Loại bỏ cơ chế từ chối dự đoán.
- So sánh Coverage và chất lượng dự đoán so với mô hình có Abstain.

Chỉ các thí nghiệm thực sự khác biệt về cấu hình mới được tính là Baseline hoặc Ablation riêng.

### 8.4. Protocol EXP-01 đề xuất

| Thành phần | Thiết kế đề xuất |
|---|---|
| Mục tiêu | Phân loại mức độ phù hợp giữa Clause và Policy Condition |
| Input | Clause, Policy Condition, metadata hợp lệ |
| Target | 4 nhãn nghiệp vụ |
| Feature | Nội dung Clause, nội dung Policy, thông tin phiên bản và metadata đã được phép |
| Cutoff | Snapshot dữ liệu và Playbook tại thời điểm đánh giá; không dùng thông tin phát sinh sau cutoff |
| Split | Group Split 70/15/15 |
| Hash | SHA-256 cho dataset, manifest, checkpoint và artifact |
| Baseline 1 | Keyword & Rule Engine |
| Baseline 2 | Frozen Encoder + Trained Classification Head |
| Proposed Model | Fine-tune backbone theo thiết kế được chốt |
| Ablation | Without Calibration; Without Abstain; Ablation 1 chỉ khi có cấu hình khác biệt được xác nhận |
| Metric chính | Macro-F1 |
| Metric phụ | Precision, Recall, F1 từng lớp, PR-AUC, Brier Score, ECE, Coverage |
| Kiểm định | Confusion Matrix, CI 95%, hard slices |
| Seed | Tối thiểu 3 seed khi quy trình có yếu tố ngẫu nhiên và tài nguyên cho phép |
| Tuning | Chỉ sử dụng Train và Validation |
| Test | Khóa trước khi đánh giá cuối cùng |
| Reviewer | Reviewer/Leader được dự án chỉ định |
| Deployment threshold | Chọn trên Validation, ghi rõ tiêu chí và được reviewer xác nhận |
| Tái lập | Lưu mã nguồn, cấu hình, manifest, seed, checkpoint và môi trường |

#### Không gian tuning đề xuất

Các tham số cần khảo sát:

- Learning rate.
- Batch size.
- Epoch.
- Maximum sequence length.
- Weight decay.
- Warm-up ratio.
- Classification threshold.
- Calibration temperature.
- Abstain threshold.

Không điều chỉnh các tham số trên bằng tập Test.

#### Ngân sách tài nguyên và thời gian

Chưa có benchmark đủ căn cứ để đưa ra thời gian huấn luyện hoặc cấu hình GPU bắt buộc.

Trước khi thực nghiệm cần:

1. Xác định máy hoặc máy chủ được phép sử dụng.
2. Ghi nhận CPU, RAM, GPU/VRAM và dung lượng lưu trữ.
3. Chạy thử quy mô nhỏ để đo thời gian và mức tiêu thụ tài nguyên.
4. Xác định giới hạn thời gian và số lần chạy được Leader chấp thuận.
5. Ghi nhận cấu hình thực tế trong báo cáo thực nghiệm.

Không mặc định Google Colab, Kaggle hoặc Cloud GPU là môi trường được phép.

### 8.5. Quy tắc báo cáo kết quả

Báo cáo thực nghiệm phải có:

- Macro-F1 tổng thể.
- Precision, Recall và F1 theo từng lớp.
- Confusion Matrix.
- CI 95%.
- PR-AUC, đặc biệt đối với lớp hiếm.
- Brier Score và ECE.
- Coverage khi sử dụng Abstain.
- Hard slices: phủ định kép, ngoại lệ, điều khoản tương đương, Playbook hết hiệu lực, thiếu ngữ cảnh và các trường hợp khó kết hợp.
- Thời gian suy luận và mức sử dụng tài nguyên.
- So sánh Baseline và Proposed Model trên cùng điều kiện.

Nếu sử dụng Bootstrap để ước lượng CI 95%, phải lưu phương pháp lấy mẫu và seed. Không báo cáo số liệu giả định như kết quả thực tế.

---

## 9. Chỉ số chất lượng và khả năng đạt ngưỡng

### 9.1. Các chỉ số chính

**Macro-F1**

\[
Macro\text{-}F1=\frac{1}{C}\sum_{c=1}^{C}F1_c
\]

Mục tiêu đối chiếu: Macro-F1 ≥ 0,75.

**Per-class Recall**

\[
Recall_c=\frac{TP_c}{TP_c+FN_c}
\]

Mục tiêu đối chiếu: Recall ≥ 0,60 cho từng nhãn.

**Delta Improvement**

\[
\Delta F1=F1_{Proposed}-F1_{BestBaseline}
\]

Mục tiêu đối chiếu: cải thiện tối thiểu 0,05 nếu yêu cầu được xác nhận theo chuẩn.

**Expected Calibration Error**

\[
ECE=\sum_{m=1}^{M}\frac{|B_m|}{N}|acc(B_m)-conf(B_m)|
\]

Mục tiêu đối chiếu: ECE ≤ 0,10 nếu xuất xác suất.

Các ngưỡng trên là mục tiêu đánh giá theo yêu cầu được trích dẫn trong tài liệu dự án, không phải kết quả mô hình đã đạt.

### 9.2. Đánh giá khả năng đạt ngưỡng

Hiện chưa đủ bằng chứng để kết luận SIG-AI-02 có thể đạt các chỉ số mục tiêu vì:

- Chưa có dataset tiếng Việt được xác nhận.
- Chưa có nhãn chuẩn được kiểm tra chất lượng.
- Chưa có manifest và split độc lập.
- Chưa có Baseline chạy thực tế.
- Chưa có checkpoint mô hình đã fine-tune.
- Chưa có benchmark phần cứng.

Dataset quốc tế chỉ giúp tham khảo phương pháp, không thể dùng để dự báo trực tiếp Macro-F1 trên dữ liệu hợp đồng tiếng Việt.

**Kết luận:** Khả năng đạt ngưỡng kỹ thuật hiện ở trạng thái chưa đủ bằng chứng để kết luận.

---

## 10. Hạ tầng phần cứng và vận hành nội bộ

### 10.1. Đánh giá phần cứng

Bản gốc ghi nhận một cấu hình khảo sát gồm:

| Thành phần | Thông tin được ghi trong bản gốc | Nhận xét |
|---|---|---|
| CPU | Intel Core i3-1125G4 | Có thể phục vụ phát triển và kiểm thử quy mô nhỏ |
| RAM | 12 GB DDR4 | Cần theo dõi nếu chạy đồng thời Odoo, PostgreSQL và AI |
| GPU | Intel UHD Graphics, bộ nhớ dùng chung | Không có GPU rời; cần benchmark trước khi kết luận khả năng fine-tune |
| Storage | Khoảng 89 GB trống | Cần tính dung lượng dữ liệu, checkpoint, môi trường và backup |

**Lưu ý:** Đây là cấu hình được ghi trong báo cáo gốc của Phúc, chưa được xác nhận là hạ tầng chính thức của dự án hoặc máy của Tuấn. Cần kiểm tra lại nguồn và thời điểm ghi nhận trước khi dùng làm căn cứ lựa chọn môi trường huấn luyện.

Không kết luận máy không thể fine-tune chỉ từ cấu hình. Phải có benchmark thực tế.

### 10.2. Yêu cầu LOCAL-01 đến LOCAL-03

Nguyên tắc vận hành:

1. Huấn luyện, suy luận và đánh giá phải được nhóm tự vận hành trên hạ tầng nội bộ được xác định và phê duyệt.
2. Không gửi nội dung hợp đồng nội bộ, dữ liệu cá nhân hoặc thông tin mật đến Cloud API bên thứ ba.
3. Không mặc định Google Colab, Kaggle hoặc dịch vụ Cloud là môi trường được phép.
4. Mọi ngoại lệ về môi trường phải được phê duyệt trước khi sử dụng.
5. Phải có allowlist để giới hạn kết nối ra ngoài theo chính sách.
6. Phải có deny-egress đối với các kết nối không được phép.
7. Lưu bằng chứng kiểm tra kết nối mạng ở giai đoạn triển khai.
8. Lưu log phục vụ truy vết nhưng không làm lộ nội dung hợp đồng nhạy cảm.
9. Khi AI Job lỗi, phải có trạng thái lỗi, mã theo dõi và cơ chế retry có giới hạn.
10. Lỗi AI không được làm gián đoạn luồng xem hợp đồng và luồng ký gốc.

### 10.3. Bằng chứng vận hành cần có ở giai đoạn triển khai

| Bằng chứng | Nội dung cần chứng minh |
|---|---|
| Environment Inventory | Danh sách máy và dịch vụ được phép |
| Network Allowlist | Danh sách endpoint được phép |
| Deny-egress Test | Kết nối ngoài danh sách bị chặn |
| Network Test Log | Kết quả kiểm tra kết nối thực tế |
| Deployment Configuration | Cấu hình môi trường nội bộ |
| Job Log | Trạng thái xử lý, timeout, retry và failed |
| Model Registry | Phiên bản model và checkpoint |
| Data Provenance | Nguồn, phiên bản và checksum dữ liệu |

**Trạng thái G0:** Mới xác định yêu cầu và phương án kiểm soát. Chưa có bằng chứng allowlist/deny-egress hoặc triển khai air-gapped được nghiệm thu.

---

## 11. Kết luận G0 và kế hoạch chuyển gate

### 11.1. Kết luận đề xuất

Căn cứ phạm vi khảo sát, dữ liệu hiện có và nhận xét review, đề xuất kết luận:

**CONDITIONAL GO – CHO PHÉP TIẾP TỤC THIẾT KẾ VÀ CHUẨN BỊ DỮ LIỆU.**

Đồng thời:

**G0 AI CHƯA PASSED – NO-GO ĐỐI VỚI HUẤN LUYỆN MÔ HÌNH CHÍNH THỨC.**

Hai trạng thái trên không mâu thuẫn:

- Conditional Go cho phép tiếp tục hoàn thiện đặc tả, schema, Labeling Guideline, khảo sát nguồn và chuẩn bị kế hoạch dữ liệu.
- G0 AI chưa Passed có nghĩa chưa đủ điều kiện để bắt đầu huấn luyện chính thức.
- Không được xem Conditional Go là phê duyệt dữ liệu hoặc cho phép sử dụng nguồn dữ liệu chưa rõ quyền.

Đây là kết luận đề xuất trong PMP-48, không thay thế quyết định chính thức của Leader hoặc chủ nhiệm dự án.

### 11.2. Phân biệt các gate

| Gate | Mục tiêu | Điều kiện chính | Trạng thái trong PMP-48 |
|---|---|---|---|
| G0 | Chốt bài toán, phạm vi, chính sách và tính khả thi ban đầu | Rõ yêu cầu, nguồn dữ liệu, quyền sử dụng, rủi ro và điều kiện dừng | Đề xuất Conditional Go; AI chưa Passed |
| G1 | Chuẩn bị dữ liệu | Có nguồn hợp lệ, manifest, quy trình gán nhãn, kiểm tra chất lượng và split plan | Chưa hoàn thành |
| G2 | Huấn luyện và đánh giá mô hình | Dataset hợp lệ, protocol được duyệt, môi trường được phép, Baseline và thực nghiệm | Chưa được phép bắt đầu chính thức |
| G3–G4 | Tích hợp và nghiệm thu | Kiểm thử, phân tích lỗi, bằng chứng tích hợp và tái lập | Ngoài phạm vi hoàn thành PMP-48 |

Không yêu cầu hoàn thành thực nghiệm G2 trước khi chuyển sang G1.

### 11.3. Điều kiện cần xác nhận

| Nội dung | Người/nhóm cần xác nhận | Trạng thái |
|---|---|---|
| Định nghĩa chính thức đối tượng độc lập DATA-04 | Leader/nhóm AI | Pending |
| Cách tính 100 mẫu mỗi lớp và 30 mẫu mỗi lớp Test | Leader/nhóm AI | Pending |
| Phạm vi loại hợp đồng và Playbook sử dụng | Chủ nhiệm nghiệp vụ | Pending |
| Số lượng Playbook cần thiết | Leader/chủ nhiệm nghiệp vụ | Pending |
| Quyền sử dụng dữ liệu nội bộ | Chủ sở hữu dữ liệu | Pending |
| Tỷ lệ gán nhãn kép | Nhóm AI/Reviewer | Cần đối chiếu DATA-02 |
| Cấu hình hạ tầng huấn luyện | Leader/nhóm kỹ thuật | Pending |
| Allowlist và deny-egress | Nhóm hạ tầng/bảo mật | Pending |
| Protocol EXP-01 chính thức | Reviewer/Leader | Pending |

### 11.4. Kế hoạch tiếp theo

**G1 – Chuẩn bị dữ liệu**

- Xác nhận nguồn và quyền sử dụng.
- Chốt định nghĩa đối tượng độc lập.
- Xây dựng manifest.
- Hoàn thiện Labeling Guideline.
- Chuẩn bị kế hoạch gán nhãn và xử lý bất đồng.
- Kiểm tra phân bố lớp và khả năng đáp ứng DATA-04.

**G2 – Huấn luyện**

Chỉ thực hiện sau khi có phê duyệt phù hợp:

- Chốt môi trường nội bộ.
- Hoàn thiện protocol EXP-01.
- Chạy Baseline.
- Fine-tune mô hình.
- Thực hiện Ablation.
- Đánh giá trên Test độc lập.
- Lưu checkpoint, cấu hình, seed và kết quả.

**G3–G4 – Tích hợp và nghiệm thu**

- Tích hợp vào luồng nghiệp vụ.
- Kiểm thử quyền, trạng thái lỗi và khả năng phục hồi.
- Kiểm thử các tình huống khó.
- Phân tích lỗi mô hình.
- Kiểm tra khả năng tái lập và bằng chứng vận hành nội bộ.

---

## 12. Bàn giao và truy vết GitHub/Jira

### 12.1. Thông tin file

| Thuộc tính | Giá trị |
|---|---|
| File | `PMP-48-AI02-Feasibility.md` |
| Đường dẫn thực tế theo PR #32 | `docs/individual/phuc/PMP-48-AI02-Feasibility.md` |
| Repository đích | `dinhthanh413-sys/project_management_plan_cnpm_2026` |
| PR | #32 |
| Branch nguồn hiện tại | `PMP-48-AI02-Feasibility-at-G0` |
| Branch đích hiện tại | `PMP-48-AI02-Feasibility` |
| Tác giả bản gốc | Nguyễn Huỳnh Thiên Phúc |
| Người tiếp nhận chỉnh sửa | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |

### 12.2. Nguyên tắc bàn giao

- Giữ nguyên ghi nhận tác giả bản gốc của Phúc.
- Ghi nhận Tuấn là người tiếp nhận và cập nhật nội dung sau review.
- Không đổi đường dẫn file thành `docs/report/` hoặc `docs/SRS/` nếu PR hiện tại vẫn dùng đường dẫn `docs/individual/phuc/`.
- Không tạo PR thay thế khi PR #32 vẫn là PR đang được review.
- Không merge trước khi reviewer chấp thuận.
- Sau khi cập nhật, kiểm tra lại PR description để bảo đảm đường dẫn file khớp với repository.
- Jira PMP-48 chỉ được chuyển Done sau khi reviewer nghiệm thu và quy trình dự án cho phép.

### 12.3. Trạng thái bàn giao

Bản v0.2 là bản cập nhật nội dung đề xuất để xử lý các nhận xét Request Changes trong PR #32.

Trạng thái GitHub cần được cập nhật sau khi người thực hiện thay nội dung file và commit. Không xem nội dung được soạn trong báo cáo này là bằng chứng đã push hoặc đã được merge.

---

## 13. Change Log

| Phiên bản | Ngày | Người cập nhật | Nội dung |
|---|---|---|---|
| v0.1 | 21/12/2026 | Nguyễn Huỳnh Thiên Phúc | Bản khảo sát nguồn dữ liệu và đánh giá tính khả thi ban đầu |
| v0.2 | 30/12/2026 | Nguyễn Quốc Tuấn – tiếp nhận cập nhật | Sửa quy mô ContractNLI/MAUD; bổ sung nguồn tham chiếu; làm rõ DATA-04 và phương án phân bổ; loại bỏ cấu hình Baseline/Ablation trùng; bổ sung EXP-01; làm rõ LOCAL-01..03; phân biệt G0, G1, G2; chuẩn hóa bàn giao và trạng thái |

---

## 14. Kết luận cuối cùng

PMP-48 đã xác định được hướng tiếp cận kỹ thuật phù hợp cho SIG-AI-02 ở mức khảo sát: sử dụng Clause–Policy Pair Classification, tham khảo NLI, xây dựng bốn nhãn nghiệp vụ, áp dụng Group Splitting, có Baseline/Ablation, đánh giá bằng các chỉ số phân loại và calibration, đồng thời duy trì cơ chế con người xem xét kết quả.

Tuy nhiên, khoảng thiếu lớn nhất hiện nay là dữ liệu hợp đồng tiếng Việt có quyền sử dụng rõ ràng, nhãn được kiểm tra chất lượng và khả năng đáp ứng DATA-04. Các dataset công khai chỉ đóng vai trò tham khảo phương pháp, không thay thế dữ liệu hợp lệ của dự án.

Vì vậy, kết luận phù hợp là **Conditional Go cho thiết kế và chuẩn bị dữ liệu; G0 AI chưa Passed và chưa cho phép huấn luyện chính thức**. Các bước tiếp theo phải được thực hiện theo đúng thứ tự gate, có xác nhận chính sách và lưu đầy đủ bằng chứng.

PMP-48 không tuyên bố đã thu thập đủ 2.000 mẫu, không tuyên bố đã huấn luyện mô hình và không công bố kết quả thực nghiệm chưa được xác minh.
