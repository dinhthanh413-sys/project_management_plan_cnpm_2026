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
| Người tiếp nhận và cập nhật | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Phiên bản | **v0.4** |
| Trạng thái tài liệu | Draft for Review |
| Gate | Conditional Go cho thiết kế và chuẩn bị dữ liệu; G0 AI chưa Passed |
| Ngày cập nhật | **31/12/2026** |
| Tài liệu phụ thuộc | PMP-38, PMP-40, PMP-56, `AI_REQUIREMENTS_STANDARD.md`, `REQUIREMENTS.md` |
| Pull Request | PR #32 |
| Nhiệm vụ liên quan tiếp theo | PMP-49 |

**Quy ước trạng thái và căn cứ**

- **Đã kiểm chứng:** Có căn cứ từ tài liệu hoặc nguồn được dẫn chiếu.
- **Đề xuất:** Phương án kỹ thuật được đưa ra để tiếp tục thiết kế, chưa phải quyết định đã được phê duyệt.
- **Pending:** Nội dung chưa có đủ căn cứ hoặc chưa được người có thẩm quyền xác nhận.
- **Chưa thực hiện:** Chưa có kết quả hoặc bằng chứng thực nghiệm.
- **Không áp dụng:** Nội dung nằm ngoài phạm vi thực hiện của PMP-48.

Tài liệu này đánh giá tính khả thi tại G0. Không tuyên bố đã thu thập đủ dữ liệu, huấn luyện mô hình, đạt chỉ số đánh giá hoặc hoàn thành kiểm thử runtime khi chưa có bằng chứng.

---

## 2. Mục tiêu, phạm vi và nguyên tắc đánh giá G0

### 2.1. Mục tiêu

PMP-48 đánh giá tính khả thi của SIG-AI-02 – chức năng hỗ trợ phát hiện sai khác giữa điều khoản hợp đồng và điều kiện trong Playbook đã được phê duyệt.

Các mục tiêu cụ thể:

- Đối chiếu SIG-FR-07, SIG-MF-07, SIG-AC-07 và 10 yêu cầu SIG-AI-02-RQ-01 đến RQ-10.
- Khảo sát các nguồn dữ liệu hợp đồng công khai và khả năng hình thành dữ liệu nội bộ tiếng Việt.
- Làm rõ đơn vị dữ liệu, điều kiện độc lập, ngưỡng dữ liệu và yêu cầu phân bố theo lớp nghiệp vụ.
- Xác định bốn nhãn đầu ra của AI-02 và tránh nhầm lẫn giữa nhãn đầu ra với lớp nghiệp vụ.
- Đề xuất quy trình gán nhãn, kiểm tra chất lượng và xử lý bất đồng.
- Đề xuất phương án chia tập, kiểm soát rò rỉ dữ liệu và lưu vết nguồn.
- Đề xuất kiến trúc mô hình, Baseline, Ablation và protocol EXP-01.
- Đánh giá sơ bộ phần cứng, môi trường vận hành nội bộ và các giới hạn triển khai.
- Đưa ra kết luận đề xuất tại G0 và điều kiện cần đáp ứng ở các gate tiếp theo.

### 2.2. Phạm vi thực hiện

| Nội dung | Phạm vi trong PMP-48 |
|---|---|
| Đối chiếu yêu cầu AI-02 | Thực hiện |
| Khảo sát dataset công khai | Thực hiện |
| Kiểm tra dữ liệu nội bộ | Ghi nhận theo bằng chứng hiện có |
| Đánh giá DATA-04 | Đối chiếu theo PMP-56 |
| Xác định taxonomy lớp nghiệp vụ | Chưa có danh sách lớp được xác định đầy đủ trong nội dung DATA-04 đã đối chiếu |
| Đề xuất schema dữ liệu | Thực hiện |
| Đề xuất quy trình gán nhãn | Thực hiện |
| Đề xuất Group Splitting | Thực hiện ở mức thiết kế |
| Thiết kế Baseline và Ablation | Đề xuất |
| Xây dựng protocol EXP-01 | Đề xuất |
| Benchmark phần cứng | Chưa thực hiện |
| Thu thập đủ 2.000 đối tượng | Không thuộc phạm vi hoàn thành PMP-48 |
| Gán nhãn toàn bộ dataset | Không thuộc phạm vi hoàn thành PMP-48 |
| Huấn luyện mô hình thực tế | Không thuộc phạm vi hoàn thành PMP-48 |
| Công bố kết quả Macro-F1/ECE | Chưa thực hiện |
| Phê duyệt G0 chính thức | Thuộc thẩm quyền Leader/chủ nhiệm dự án và quy trình nghiệm thu |

### 2.3. Nguyên tắc đánh giá

1. Không tạo số liệu dữ liệu, kết quả thực nghiệm hoặc bằng chứng kỹ thuật chưa tồn tại.
2. Phân biệt dữ liệu công khai với dữ liệu hợp lệ của dự án.
3. Không xem dữ liệu tiếng Anh là dữ liệu tiếng Việt tương đương.
4. Không tính các bản sao hoặc biến thể cùng nguồn thành nhiều đối tượng độc lập khi chưa đáp ứng điều kiện độc lập.
5. Không sử dụng tập Test để huấn luyện, điều chỉnh tham số hoặc lựa chọn checkpoint.
6. Không tự hạ ngưỡng DATA-04 để phù hợp với lượng dữ liệu đang có.
7. Không tự tạo danh sách lớp nghiệp vụ hoặc tự coi bốn nhãn đầu ra là bốn lớp nghiệp vụ.
8. Không tự chuyển các quyết định Pending trong PMP-56 thành quyết định đã được phê duyệt nếu không có căn cứ tương ứng.
9. AI-02 chỉ hỗ trợ người có thẩm quyền xem xét, không thay thế quyết định nghiệp vụ hoặc tư vấn pháp lý.
10. Mọi dữ liệu sử dụng phải có nguồn gốc, quyền sử dụng, phiên bản và khả năng truy vết.

### 2.4. Ranh giới nghiệp vụ với MF-02

SIG-AI-02 tập trung đánh giá mức độ phù hợp giữa điều khoản hợp đồng và điều kiện trong Playbook đã được người có thẩm quyền phê duyệt.

Các nghiệp vụ phát hành hồ sơ, phát hành lời mời ký, xác minh danh tính, quản lý token và quyền ký thuộc các luồng nghiệp vụ tương ứng, không thuộc chức năng trực tiếp của AI-02.

Kết quả AI không được dùng để:

- Tự cấp quyền ký hoặc thay đổi người ký.
- Bỏ qua bước xác minh danh tính.
- Tự động từ chối hoặc hủy hợp đồng.
- Tự sửa đổi chứng từ gốc.
- Tự xác nhận chữ ký hợp lệ.
- Đưa ra kết luận pháp lý thay người có thẩm quyền.

---

## 3. Tài liệu nguồn và căn cứ chuẩn mực

| Mã | Tài liệu | Vai trò |
|---|---|---|
| SRC-01 | `REQUIREMENTS.md` | Căn cứ yêu cầu chức năng, Main Flow, Acceptance Criteria và RQ của SIG-AI-02 |
| SRC-02 | `AI_REQUIREMENTS_STANDARD.md` | Căn cứ DATA-01..04, EXP-01..04, SYS-01..05 và LOCAL-01..03 |
| SRC-03 | PMP-38 | Đặc tả SIG-UR-07/SIG-FR-07, nhãn nghiệp vụ, cảnh báo và Main Flow |
| SRC-04 | PMP-40 | Kết quả Fit-Gap Odoo Community 19.0 |
| SRC-05 | PMP-56 | Chính sách nghiệp vụ G0, điều kiện AI-02 và yêu cầu dữ liệu |
| SRC-06 | Jira PMP-48 | Phạm vi nhiệm vụ và yêu cầu bàn giao |
| SRC-07 | GitHub PR #32 | Bản báo cáo gốc và nhận xét review |
| SRC-08 | ContractNLI | Dataset tham khảo cho bài toán NLI trên hợp đồng |
| SRC-09 | MAUD v1 | Dataset tham khảo cho đọc hiểu và phân tích hợp đồng M&A |
| SRC-10 | CUAD v1 | Dataset tham khảo cho nhận diện và trích xuất điều khoản |

**Căn cứ PMP-56:** Tại mục 9, chính sách AI-02 quy định tối thiểu 2.000 đối tượng độc lập, 100 mẫu mỗi lớp nghiệp vụ và 30 mẫu mỗi lớp trong tập kiểm thử. Đối với nhãn chủ quan, tối thiểu 20% mẫu kiểm thử phải được hai người gán nhãn độc lập.

PMP-56 cũng xác định bốn nhãn đầu ra của AI-02 gồm `compliant`, `deviation`, `missing` và `insufficient-context`.

**Nguyên tắc áp dụng:** Các yêu cầu trên được sử dụng làm căn cứ thiết kế và đánh giá. Không tự suy diễn thêm số lượng lớp nghiệp vụ, tên lớp hoặc cách phân bổ mà tài liệu nguồn chưa quy định rõ.

---

## 4. Đối chiếu SIG-AI-02 với yêu cầu hệ thống

### 4.1. Bảng đối chiếu 10 yêu cầu kỹ thuật

| Mã yêu cầu | Nội dung chính | Đánh giá tại G0 | Trạng thái |
|---|---|---|---|
| RQ-01 | Input Clause, Playbook có phiên bản, nhãn kết quả, rationale và source span | Có hướng thiết kế schema; chưa có dataset tiếng Việt được xác nhận | Đặc tả một phần |
| RQ-02 | Mô hình tự học/fine-tune, calibration và abstain | Có phương án kiến trúc; chưa huấn luyện | Đề xuất |
| RQ-03 | Quy mô dữ liệu và chia tập chống leakage | Chưa có dữ liệu tiếng Việt hợp lệ được xác minh đáp ứng DATA-04 | Chưa đáp ứng |
| RQ-04 | Output, confidence, evidence span, snapshot và version | Có thể thiết kế theo PMP-38; cần kiểm tra schema khi triển khai | Đặc tả |
| RQ-05 | Xử lý phủ định, ngoại lệ, diễn đạt tương đương, Playbook hết hiệu lực và thiếu ngữ cảnh | Đã xác định các nhóm tình huống khó; chưa có tập kiểm thử thực tế | Đã thiết kế |
| RQ-06 | Hai Baseline và Ablation theo chuẩn | Đã đề xuất; cần bảo đảm cấu hình thí nghiệm không trùng lặp | Đề xuất |
| RQ-07 | Macro-F1, Recall từng lớp, Delta Improvement và ECE | Có khung chỉ số; chưa có kết quả thực nghiệm | Chưa đo |
| RQ-08 | Tích hợp nghiệp vụ, người review quyết định cuối cùng | Có thể triển khai theo luồng review; chưa có bằng chứng tích hợp hoàn chỉnh | Đặc tả |
| RQ-09 | Vận hành nội bộ, không phụ thuộc Cloud API, quản lý Job và Model Registry | Đã xác định nguyên tắc; chưa có bằng chứng allowlist/deny-egress | Đề xuất |
| RQ-10 | Kiểm thử tích hợp, phân tích lỗi và khả năng tái lập | Chưa có mô hình và tập Test độc lập để nghiệm thu | Chưa thực hiện |

### 4.2. Đối chiếu SIG-FR-07

SIG-FR-07 yêu cầu hệ thống hỗ trợ phát hiện sai khác giữa điều khoản hợp đồng và Playbook, có khả năng giải thích, truy xuất nguồn và phân quyền.

Đánh giá:

- Phần nghiệp vụ có thể được đặc tả trong Odoo.
- Phần AI cần mô hình tự huấn luyện hoặc fine-tune, có checkpoint và bằng chứng thay đổi trọng số.
- Cần lưu nguồn dữ liệu, phiên bản Playbook, phiên bản mô hình và bằng chứng điều khoản.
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

**Đánh giá:** Luồng trên có thể được thiết kế trong kiến trúc Odoo, nhưng khả năng vận hành thực tế cần được kiểm chứng qua triển khai và kiểm thử.

### 4.4. Đối chiếu SIG-AC-07

SIG-AC-07 cần được đánh giá theo từng gate, không gộp điều kiện khảo sát, dữ liệu, huấn luyện và nghiệm thu thành một bước.

Tại PMP-48, chưa có bằng chứng để xác nhận Macro-F1, Recall, ECE, kiểm thử tích hợp hoặc phân tích lỗi. Những nội dung này phải được thực hiện ở giai đoạn tương ứng.

---

## 5. Khảo sát nguồn dữ liệu và đánh giá khoảng thiếu

### 5.1. Định nghĩa đơn vị dữ liệu

Đối với bài toán SIG-AI-02, đơn vị dữ liệu cần phản ánh một trường hợp đối chiếu giữa nội dung hợp đồng và điều kiện trong Playbook.

Schema đề xuất:

| Trường | Ý nghĩa |
|---|---|
| `Sample_ID` | Định danh mẫu đối chiếu |
| `Contract_ID` | Định danh hợp đồng nguồn |
| `Source_ID` | Định danh nguồn gốc tài liệu |
| `Template_ID` | Định danh mẫu hợp đồng nếu có |
| `Playbook_ID` | Định danh Playbook |
| `Playbook_Version` | Phiên bản Playbook |
| `PolicyCondition_ID` | Điều kiện được đối chiếu |
| `Clause_ID` | Điều khoản tương ứng, có thể rỗng nếu thiếu |
| `Label` | Nhãn đầu ra AI-02 |
| `Rationale` | Lý do gán nhãn |
| `Clause_Span` | Vị trí bằng chứng trong hợp đồng |
| `Policy_Span` | Vị trí điều kiện trong Playbook |
| `Source_Permission` | Căn cứ quyền sử dụng |
| `Annotator_ID` | Người gán nhãn |
| `Labeling_Guideline_Version` | Phiên bản hướng dẫn gán nhãn |
| `Data_Version` | Phiên bản dữ liệu |
| `SHA256` | Hash kiểm tra tính toàn vẹn |

**Nguyên tắc độc lập:**

1. Không mặc định mỗi cặp Clause–Policy từ cùng một hợp đồng là một đối tượng độc lập.
2. Các bản sao, thay đổi định dạng, paraphrase hoặc biến thể từ cùng hợp đồng gốc không được tự động tính thành mẫu độc lập mới.
3. Các mẫu có chung nguồn gốc cần được xem xét theo `Source_ID`, `Contract_ID` và `Template_ID` trước khi tính quy mô.
4. Việc xác định một đối tượng có đủ điều kiện tính vào DATA-04 phải căn cứ vào nguồn gốc, cấu trúc và quy tắc độc lập được áp dụng.
5. Mỗi mẫu phải có nguồn, quyền sử dụng, phiên bản và bằng chứng truy vết.

**Giới hạn của định nghĩa:** Schema trên là phương án tổ chức dữ liệu phục vụ thiết kế. Không tự tuyên bố một cặp Clause–Policy mặc nhiên tương đương một đối tượng độc lập theo DATA-04. Cách tính cuối cùng phải được đối chiếu với cấu trúc dataset và phạm vi lớp nghiệp vụ được sử dụng.

### 5.2. Khảo sát dataset công khai

| Dataset | Quy mô và nội dung | Mức độ phù hợp | Hạn chế |
|---|---|---|---|
| ContractNLI | 607 NDA, 17 giả thuyết; bài toán NLI trên hợp đồng và xác định evidence span | Cao về phương pháp đối chiếu hợp đồng – điều kiện | Tiếng Anh, 3 nhãn NLI, không tương đương trực tiếp bốn nhãn dự án |
| MAUD v1 | 152 hợp đồng M&A, 92 câu hỏi, hơn 47.000 nhãn/annotations | Hữu ích cho đọc hiểu điều khoản và cấu trúc câu hỏi nghiệp vụ | Tiếng Anh, tập trung M&A, không trực tiếp tương đương bài toán Clause–Playbook tiếng Việt |
| CUAD v1 | 510 hợp đồng thương mại, 41 loại điều khoản, hơn 13.000 nhãn | Hữu ích cho nhận diện và trích xuất điều khoản | Chủ yếu là bài toán extraction, không trực tiếp giải quyết đối chiếu với Playbook |
| Hợp đồng và Playbook nội bộ | Chưa có mẫu tiếng Việt được xác minh trong phạm vi khảo sát | Phù hợp nhất với nghiệp vụ đích | Thiếu dữ liệu, quyền sử dụng và nhãn đã kiểm tra |
| Dữ liệu tổng hợp | Có thể tạo tình huống bổ sung phục vụ phát triển | Hữu ích cho phát triển và stress test | Không được tự xem là dữ liệu Test độc lập hoặc thay thế dữ liệu thực tế |

**Nguồn tham khảo:**

- ContractNLI – Stanford: https://stanfordnlp.github.io/contract-nli/
- ContractNLI – Findings of EMNLP 2021: https://aclanthology.org/2021.findings-emnlp.164/
- MAUD v1 – Zenodo: https://zenodo.org/records/7500064
- MAUD – The Atticus Project: https://www.atticusprojectai.org/maud/
- CUAD – The Atticus Project: https://www.atticusprojectai.org/cuad/

**Căn cứ giấy phép:**

- MAUD v1 và CUAD được Atticus Project công bố theo CC BY 4.0. Khi sử dụng phải lưu nguồn, phiên bản và tuân thủ điều kiện ghi công.
- ContractNLI có điều khoản sử dụng dataset riêng. Không tự ghi CC BY 4.0 cho ContractNLI; cần kiểm tra điều khoản sử dụng đi kèm dataset trước khi đưa vào pipeline.
- Quyền sử dụng dữ liệu công khai không đồng nghĩa với quyền sử dụng dữ liệu hợp đồng nội bộ của dự án.
- Trước khi đưa dữ liệu vào huấn luyện, phải kiểm tra giấy phép, điều khoản sử dụng, nguồn gốc và quyền xử lý.

### 5.3. Đánh giá DATA-04 theo PMP-56

Theo mục 9 của PMP-56, điều kiện dữ liệu tối thiểu cho AI-02 trước khi huấn luyện gồm:

| Tiêu chí | Điều kiện yêu cầu |
|---|---|
| Tổng quy mô | Tối thiểu 2.000 đối tượng độc lập |
| Phân bố theo lớp nghiệp vụ | Tối thiểu 100 mẫu mỗi lớp nghiệp vụ |
| Tập kiểm thử | Tối thiểu 30 mẫu mỗi lớp nghiệp vụ trong Test |
| Gán nhãn kép (DATA-02) | Đối với nhãn chủ quan, tối thiểu 20% mẫu kiểm thử phải được hai người gán nhãn độc lập |

Các ngưỡng này được sử dụng làm điều kiện đánh giá dữ liệu, không phải số lượng đã thu thập hoặc kết quả đã đạt.

#### Phân biệt lớp nghiệp vụ và nhãn đầu ra

PMP-56 xác định bốn nhãn đầu ra của AI-02:

| Nhãn | Ý nghĩa |
|---|---|
| `compliant` | Nội dung đáp ứng điều kiện trong Playbook đã duyệt |
| `deviation` | Có nội dung nhưng khác điều kiện đã duyệt |
| `missing` | Có đủ căn cứ để xác định thiếu điều khoản cần có |
| `insufficient-context` | Thiếu ngữ cảnh để kết luận; không suy diễn thành vi phạm |

Bốn nhãn trên là **nhãn kết quả phân loại của AI-02**, không mặc nhiên là bốn lớp nghiệp vụ dùng để tính định mức DATA-04.

Vì vậy:

- Không được lấy 2.000 chia đều thành 500 mẫu cho mỗi nhãn rồi kết luận đã đáp ứng 100 mẫu mỗi lớp nghiệp vụ.
- Không được lấy 300 mẫu Test tổng thể làm căn cứ kết luận đã đủ 30 mẫu mỗi lớp nghiệp vụ.
- Không tự đặt tên hoặc số lượng lớp nghiệp vụ khi chưa có căn cứ trong phạm vi nghiệp vụ và tài liệu nguồn.
- Phải theo dõi đồng thời phân bố nhãn đầu ra và độ bao phủ lớp nghiệp vụ; hai chiều này không thay thế cho nhau.

#### Phương án theo dõi phân bố dữ liệu

Ở giai đoạn chuẩn bị dataset, cần lập bảng phân bố theo hai chiều:

| Chiều theo dõi | Nội dung | Mục đích |
|---|---|---|
| Nhãn đầu ra | `compliant`, `deviation`, `missing`, `insufficient-context` | Kiểm tra khả năng học và đánh giá từng nhãn |
| Lớp nghiệp vụ | Nhóm nghiệp vụ/loại hợp đồng được xác định trong phạm vi dự án | Kiểm tra ngưỡng 100 mẫu mỗi lớp và 30 mẫu mỗi lớp trong Test |
| Nguồn dữ liệu | Hợp đồng, nguồn, template và phiên bản | Kiểm tra tính độc lập và leakage |
| Quyền sử dụng | Căn cứ và trạng thái quyền | Loại dữ liệu không đủ điều kiện |
| Gán nhãn | Người gán, hướng dẫn và trạng thái phân xử | Kiểm soát chất lượng nhãn |

Danh sách lớp nghiệp vụ và cách ánh xạ từng mẫu vào lớp phải được xác định từ phạm vi hợp đồng/Playbook thực tế. Không suy diễn từ bốn nhãn đầu ra.

#### Đánh giá khả năng đáp ứng

| Điều kiện | Yêu cầu PMP-56 | Hiện trạng trong PMP-48 | Kết luận |
|---|---|---|---|
| Tổng đối tượng độc lập | ≥ 2.000 | Chưa có 2.000 đối tượng tiếng Việt được xác minh | Chưa đáp ứng |
| Số mẫu theo lớp nghiệp vụ | ≥ 100/lớp | Chưa có bảng phân bố theo lớp nghiệp vụ được xác minh | Chưa chứng minh |
| Test theo lớp nghiệp vụ | ≥ 30/lớp | Chưa có Test độc lập và bảng phân bố theo lớp | Chưa chứng minh |
| Gán nhãn kép theo DATA-02 | Tối thiểu 20% mẫu kiểm thử phải được hai người gán nhãn độc lập đối với nhãn chủ quan | Chưa có dữ liệu và log gán nhãn thực tế; tập Test và tỷ lệ mẫu được chọn chưa được reviewer xác nhận | Chưa chứng minh |
| Quyền sử dụng | Có căn cứ cho từng nguồn | Chưa có bộ dữ liệu nội bộ được xác nhận | Pending |
| Chống leakage | Nguồn độc lập giữa các tập | Mới có phương án Group Splitting | Chưa thực hiện |

**Kết luận DATA-04:** Chưa có bằng chứng để kết luận dữ liệu hiện tại đáp ứng DATA-04. Cần hoàn thiện danh sách lớp nghiệp vụ, thu thập dữ liệu hợp lệ, lập manifest và kiểm tra riêng từng lớp trong tập Test trước khi xác nhận đạt điều kiện.

### 5.4. Gap Analysis

| Hạng mục | Mục tiêu | Hiện trạng khảo sát | Khoảng thiếu |
|---|---|---|---|
| Đối tượng độc lập | 2.000 | Chưa có dataset tiếng Việt được xác minh | Chưa đáp ứng |
| Lớp nghiệp vụ | ≥ 100 mẫu/lớp | Chưa có phân bố được xác minh | Chưa chứng minh |
| Test theo lớp nghiệp vụ | ≥ 30 mẫu/lớp | Chưa có Test độc lập được xác minh | Chưa đáp ứng |
| Nhãn đầu ra | Có đủ bốn nhãn theo nghiệp vụ | Chưa có phân bố dữ liệu được xác minh | Chưa chứng minh |
| Gán nhãn kép đối với nhãn chủ quan | Tối thiểu 20% mẫu kiểm thử phải được hai người gán nhãn độc lập theo DATA-02 | Chưa có log gán nhãn thực tế và xác nhận tập Test | Chưa chứng minh |
| Quyền sử dụng | Có căn cứ cho từng nguồn | Chưa có bộ dữ liệu nội bộ được xác nhận | Pending |
| Chống leakage | Có manifest và Group Split | Mới ở mức thiết kế | Chưa thực hiện |

**Kết luận:** Dataset công khai có giá trị tham khảo phương pháp và hỗ trợ phát triển, nhưng không chứng minh dự án đã có đủ 2.000 đối tượng hợp lệ theo DATA-04. Dữ liệu nội bộ tiếng Việt, quyền sử dụng, phân bố lớp nghiệp vụ và chất lượng nhãn vẫn là các khoảng thiếu quan trọng.

---

## 6. Quy trình gán nhãn và kiểm soát chất lượng

### 6.1. Schema nhãn

Mỗi mẫu cần có tối thiểu:

- Input Clause và Policy Condition.
- Nhãn đầu ra.
- Lý do gán nhãn.
- Bằng chứng trong hợp đồng.
- Bằng chứng trong Playbook.
- Người gán nhãn và thời điểm gán.
- Phiên bản Labeling Guideline.
- Trạng thái xác nhận hoặc phân xử.
- Thông tin lớp nghiệp vụ nếu mẫu thuộc lớp đã được xác định.
- Nguồn dữ liệu và quyền sử dụng.

Không được suy ra nhãn chuẩn từ kết quả dự đoán của mô hình.

### 6.2. Quy tắc gán nhãn

| Nhãn | Điều kiện gán nhãn |
|---|---|
| `compliant` | Có đủ căn cứ cho thấy điều khoản đáp ứng điều kiện tương ứng trong Playbook |
| `deviation` | Có điều khoản liên quan nhưng nội dung khác điều kiện trong Playbook đã duyệt |
| `missing` | Đã kiểm tra phạm vi hợp đồng và tài liệu liên quan, có đủ căn cứ xác định điều khoản cần thiết bị thiếu |
| `insufficient-context` | Thiếu tài liệu, ngữ cảnh hoặc thông tin cần thiết để kết luận đáng tin cậy |

Nguyên tắc:

1. Không gán `missing` chỉ vì không tìm thấy từ khóa.
2. Không gán `deviation` khi chưa có căn cứ về điều kiện Playbook áp dụng.
3. Không suy diễn `insufficient-context` thành vi phạm.
4. Phải lưu đoạn bằng chứng từ hợp đồng và điều kiện tương ứng trong Playbook khi có.
5. Phải kiểm tra phiên bản Playbook có hiệu lực tại thời điểm đánh giá.
6. Các trường hợp không rõ phải được chuyển cho người có chuyên môn xem xét.

### 6.3. Gán nhãn kép đối với mẫu chủ quan

Theo DATA-02 trong PMP-56: **Đối với nhãn chủ quan, tối thiểu 20% mẫu kiểm thử phải được hai người gán nhãn độc lập.**

Việc áp dụng yêu cầu này phải thực hiện trên tập Test đã được khóa trước khi đánh giá cuối cùng. Reviewer/người đánh giá phải xác nhận tập Test và tỷ lệ mẫu được chọn.

Quy trình đề xuất:

1. Khóa tập Test trước khi thực hiện đánh giá cuối cùng.
Xác định tỷ lệ mẫu kiểm thử thuộc phạm vi nhãn chủ quan cần được gán nhãn độc lập bởi hai người, bảo đảm tối thiểu 20% mẫu kiểm thử theo yêu cầu DATA-02 của PMP-56. Reviewer/người đánh giá phải xác nhận tập Test và tỷ lệ mẫu được chọn trước khi đánh giá cuối cùng.
3. Hai người thực hiện gán nhãn độc lập, không xem nhãn của người còn lại trước khi hoàn tất.
4. Lưu riêng kết quả gán nhãn ban đầu của từng người và thông tin người gán nhãn.
5. Tính tỷ lệ đồng thuận và chỉ số phù hợp, chẳng hạn Cohen’s Kappa khi điều kiện áp dụng phù hợp.
6. Lập danh sách các mẫu bất đồng và ghi nhận nguyên nhân.
7. Chuyển các mẫu bất đồng cho người có chuyên môn phân xử; lưu lại kết quả phân xử.
8. Cập nhật Labeling Guideline nếu phát hiện cách hiểu chưa thống nhất.

Công thức Cohen’s Kappa:

\[
\kappa=\frac{P_o-P_e}{1-P_e}
\]

Trong đó:

- \(P_o\): tỷ lệ đồng thuận quan sát.
- \(P_e\): tỷ lệ đồng thuận kỳ vọng do ngẫu nhiên.

Không tự đặt ngưỡng Kappa bắt buộc nếu chưa có căn cứ trong chuẩn hoặc quyết định của Leader.

**Trạng thái G0:** Chưa có kết quả Kappa thực tế vì chưa có dataset tiếng Việt được gán nhãn độc lập.

---

## 7. Phương án chia dữ liệu và phòng chống rò rỉ

### 7.1. Group Splitting

Đề xuất tỷ lệ chia dữ liệu:

| Tập dữ liệu | Tỷ lệ mục tiêu | Mục đích |
|---|---:|---|
| Train | 70% | Huấn luyện mô hình |
| Validation | 15% | Điều chỉnh tham số, threshold và lựa chọn checkpoint |
| Test | 15% | Đánh giá cuối cùng trên dữ liệu độc lập |

Các Group Key cần xem xét:

- `Contract_ID`: hợp đồng nguồn.
- `Source_ID`: nguồn tài liệu.
- `Template_ID`: mẫu hợp đồng.
- `Playbook_ID` và `Playbook_Version`: phiên bản điều kiện đối chiếu.

Các mẫu có quan hệ nguồn gốc phải được gom nhóm trước khi chia. Không để bản sao hoặc biến thể gần giống của cùng hợp đồng xuất hiện đồng thời trong Train và Test.

Tỷ lệ 70/15/15 là phương án chia dữ liệu do nhóm đề xuất, không phải tỷ lệ được PMP-56 quy định trực tiếp. Sau khi áp dụng Group Splitting, phải kiểm tra số lượng thực tế theo từng lớp nghiệp vụ và nhãn đầu ra, đồng thời đánh giá khả năng đáp ứng DATA-04: tối thiểu 2.000 đối tượng độc lập, 100 mẫu mỗi lớp nghiệp vụ và 30 mẫu mỗi lớp nghiệp vụ trong tập Test.

Nếu phương án chia nhóm không đáp ứng các ngưỡng trên, phải ghi nhận rõ phần thiếu hụt và đánh giá lại tính khả thi. Không được tự ý chuyển mẫu giữa các tập hoặc điều chỉnh dữ liệu chỉ để đạt ngưỡng trên bảng.

### 7.2. Kiểm soát Leakage

1. Deduplication trước khi chia dữ liệu.
2. Sử dụng SHA-256 để kiểm tra tệp và snapshot dữ liệu.
3. Kiểm tra trùng lặp chính xác và, khi có điều kiện, kiểm tra văn bản gần giống.
4. Chia nhóm nguồn trước khi thực hiện augmentation hoặc paraphrasing.
5. Chỉ fit các bước tiền xử lý có học tham số trên Train.
6. Không dùng Test để điều chỉnh threshold, hyperparameter hoặc checkpoint.
7. Lưu manifest của từng tập.
8. Khóa tập Test sau khi xác nhận phân chia; tập Test và tỷ lệ mẫu được chọn để gán nhãn kép phải được reviewer/người đánh giá xác nhận trước khi thực hiện đánh giá cuối cùng.
9. Lưu phiên bản dataset, script chia dữ liệu và seed.
10. Kiểm tra không có Group Key trùng giữa Train, Validation và Test.
11. Báo cáo số lượng theo cả lớp nghiệp vụ và nhãn đầu ra.
12. Không dùng dữ liệu tổng hợp để bù số lượng Test độc lập.
13. Theo DATA-02 của PMP-56, đối với nhãn chủ quan, tối thiểu 20% mẫu kiểm thử phải được hai người gán nhãn độc lập. Reviewer/người đánh giá xác nhận tập Test và tỷ lệ mẫu được chọn.
14. Lưu kết quả gán nhãn độc lập, mức độ đồng thuận, các trường hợp bất đồng và kết quả phân xử để phục vụ kiểm tra, truy vết.

### 7.3. Manifest đề xuất

| Trường | Ý nghĩa |
|---|---|
| `Sample_ID` | Mã mẫu |
| `Contract_ID` | Mã hợp đồng |
| `Source_ID` | Nguồn gốc |
| `Template_ID` | Mẫu văn bản |
| `Playbook_ID` | Mã Playbook |
| `Playbook_Version` | Phiên bản Playbook |
| `Business_Class` | Lớp nghiệp vụ đã được xác định |
| `Label` | Nhãn đầu ra AI-02 |
| `Split` | Train/Validation/Test |
| `SHA256` | Hash dữ liệu |
| `Permission_Status` | Trạng thái quyền sử dụng |
| `Annotator_ID` | Người gán nhãn |
| `Double_Annotated` | Có/không gán nhãn kép |
| `Dataset_Version` | Phiên bản dataset |
| `Annotator_1_ID` | Người gán nhãn thứ nhất |
| `Annotator_2_ID` | Người gán nhãn thứ hai |
| `Annotation_Agreement` | Kết quả hoặc mức độ đồng thuận giữa hai người |
| `Disagreement_Status` | Trạng thái bất đồng giữa hai người gán nhãn |
| `Adjudication_Result` | Kết quả phân xử đối với mẫu bất đồng |
| `Annotation_Timestamp` | Thời điểm hoàn tất gán nhãn |
| `Adjudicator_ID` | Người thực hiện phân xử mẫu bất đồng |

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

- Một trong bốn nhãn: `compliant`, `deviation`, `missing`, `insufficient-context`.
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

**Ablation 1 – Without Domain Fine-tuning**

- Chỉ triển khai nếu mô hình đề xuất có bước domain fine-tuning riêng biệt so với Baseline 2.
- Nếu cấu hình thực tế vẫn là Frozen Encoder + Trained Classification Head thì đó chính là Baseline 2, không được ghi nhận thành Ablation độc lập.
- Trước khi chạy phải ghi rõ thành phần bị loại bỏ, cấu hình đối chứng và giả thuyết cần kiểm tra.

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
| Target | Bốn nhãn đầu ra của AI-02 |
| Business Class | Nhóm nghiệp vụ được xác định theo phạm vi dữ liệu thực tế |
| Feature | Nội dung Clause, nội dung Policy, thông tin phiên bản và metadata đã được phép |
| Cutoff | Snapshot dữ liệu và Playbook tại thời điểm đánh giá; không dùng thông tin phát sinh sau cutoff |
| Split | Group Splitting; tỷ lệ 70/15/15 là phương án do nhóm đề xuất tại mục 7.1, không phải tỷ lệ bắt buộc theo PMP-56 |
| Hash | SHA-256 cho dataset, manifest, checkpoint và artifact |
| Baseline 1 | Keyword & Rule Engine |
| Baseline 2 | Frozen Encoder + Trained Classification Head |
| Proposed Model | Fine-tune backbone theo thiết kế được chốt |
| Ablation | Without Calibration; Without Abstain; Ablation 1 chỉ khi có cấu hình khác biệt được xác nhận |
| Metric chính | Macro-F1 |
| Metric phụ | Precision, Recall, F1 từng nhãn, PR-AUC, Brier Score, ECE, Coverage |
| Kiểm định | Confusion Matrix, CI 95%, hard slices |
| Seed | Tối thiểu 3 seed khi quy trình có yếu tố ngẫu nhiên. Nếu tài nguyên không đủ để thực hiện, phải ghi nhận rõ blocker, cấu hình đã thử và ảnh hưởng đến khả năng tái lập; không tự ý hạ yêu cầu. |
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

Toàn bộ hoạt động huấn luyện, suy luận, đánh giá mô hình và xử lý tài liệu phải thực hiện trên hạ tầng nội bộ được dự án xác định. Nghiêm cấm sử dụng API AI của bên thứ ba hoặc dịch vụ AI đám mây cho các hoạt động này, bao gồm Google Colab, Kaggle và Cloud AI. Không đặt ra ngoại lệ thông qua phê duyệt riêng. Việc sử dụng máy chủ hoặc GPU phải tuân thủ LOCAL-01 và các kiểm soát bảo mật liên quan.

Yêu cầu tối thiểu ba seed là yêu cầu của protocol khi quy trình có yếu tố ngẫu nhiên. Trường hợp không đủ tài nguyên, nhóm phải ghi nhận blocker và báo cáo reviewer/Leader; không được tự coi việc chạy một seed là đã đáp ứng EXP-01.

### 8.5. Quy tắc báo cáo kết quả

Báo cáo thực nghiệm phải có:

- Macro-F1 tổng thể.
- Precision, Recall và F1 theo từng nhãn.
- Confusion Matrix.
- CI 95%.
- PR-AUC, đặc biệt đối với nhãn hiếm.
- Brier Score và ECE.
- Coverage khi sử dụng Abstain.
- Phân tích theo lớp nghiệp vụ khi dữ liệu có taxonomy được xác định.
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

Mục tiêu đối chiếu: Recall ≥ 0,60 cho từng nhãn đầu ra.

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

Các ngưỡng trên là mục tiêu kỹ thuật đề xuất để phục vụ đánh giá mô hình, không phải kết quả mô hình đã đạt và không được xem là ngưỡng nghiệm thu chính thức của PMP-56 nếu chưa có quyết định xác nhận từ Leader/reviewer. Hiện chưa có kết quả thực nghiệm để kết luận mô hình đáp ứng các ngưỡng này.

### 9.2. Đánh giá khả năng đạt ngưỡng

Hiện chưa đủ bằng chứng để kết luận SIG-AI-02 có thể đạt các chỉ số mục tiêu vì:

- Chưa có dataset tiếng Việt được xác nhận.
- Chưa có nhãn chuẩn được kiểm tra chất lượng.
- Chưa có bảng phân bố theo lớp nghiệp vụ.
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

1. Toàn bộ hoạt động huấn luyện, suy luận, đánh giá mô hình và xử lý tài liệu phải được thực hiện trên hạ tầng nội bộ được dự án xác định.
2. Nghiêm cấm sử dụng API AI của bên thứ ba hoặc dịch vụ AI đám mây cho hoạt động huấn luyện, suy luận, đánh giá mô hình và xử lý tài liệu.
3. Không gửi hợp đồng, điều khoản, Playbook, dữ liệu cá nhân hoặc dữ liệu dự án đến các dịch vụ AI bên ngoài.
4. Không sử dụng Google Colab, Kaggle hoặc dịch vụ Cloud AI cho các hoạt động nêu trên.
5. Không đặt ra ngoại lệ cho việc sử dụng API AI bên thứ ba hoặc Cloud AI thông qua phê duyệt riêng.
6. Phải có allowlist để giới hạn kết nối ra ngoài theo chính sách vận hành nội bộ.
7. Phải có deny-egress đối với các kết nối không được phép.
8. Lưu bằng chứng kiểm tra kết nối mạng ở giai đoạn triển khai.
9. Lưu log phục vụ truy vết nhưng không làm lộ nội dung hợp đồng nhạy cảm.
10. Khi AI Job lỗi, phải có trạng thái lỗi, mã theo dõi và cơ chế retry có giới hạn.
11. Lỗi AI không được làm gián đoạn luồng xem hợp đồng và luồng ký gốc.

**Trạng thái G0:** Mới xác định yêu cầu và phương án kiểm soát. Chưa có bằng chứng allowlist/deny-egress hoặc triển khai môi trường nội bộ được nghiệm thu.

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

**Trạng thái G0:** Mới xác định yêu cầu và phương án kiểm soát. Chưa có bằng chứng allowlist/deny-egress hoặc môi trường nội bộ được nghiệm thu.

---

## 11. Kết luận G0 và kế hoạch chuyển gate

### 11.1. Kết luận đề xuất

Căn cứ phạm vi khảo sát, dữ liệu hiện có và yêu cầu PMP-56, đề xuất kết luận:

**CONDITIONAL GO – CHO PHÉP TIẾP TỤC THIẾT KẾ VÀ CHUẨN BỊ DỮ LIỆU.**

Đồng thời:

**G0 AI CHƯA PASSED – CHƯA ĐỦ ĐIỀU KIỆN HUẤN LUYỆN MÔ HÌNH CHÍNH THỨC.**

Hai trạng thái trên không mâu thuẫn:

- Conditional Go cho phép tiếp tục hoàn thiện đặc tả, schema, Labeling Guideline, khảo sát nguồn và chuẩn bị kế hoạch dữ liệu.
- G0 AI chưa Passed có nghĩa chưa đủ điều kiện để bắt đầu huấn luyện chính thức.
- Không được xem Conditional Go là phê duyệt dữ liệu hoặc cho phép sử dụng nguồn dữ liệu chưa rõ quyền.
- Không được xem việc hoàn thiện báo cáo PMP-48 là bằng chứng DATA-04 đã đạt.

Đây là kết luận đề xuất trong PMP-48, không thay thế quyết định chính thức của Leader hoặc chủ nhiệm dự án.

### 11.2. Phân biệt các gate

| Gate | Mục tiêu | Điều kiện chính | Trạng thái trong PMP-48 |
|---|---|---|---|
| G0 | Chốt bài toán, phạm vi, chính sách và tính khả thi ban đầu | Rõ yêu cầu, nguồn dữ liệu, quyền sử dụng, rủi ro và điều kiện dừng | Đề xuất Conditional Go; AI chưa Passed |
| G1 | Chuẩn bị dữ liệu | Có nguồn hợp lệ, manifest, quy trình gán nhãn, kiểm tra chất lượng và split plan | Chưa hoàn thành |
| G2 | Huấn luyện và đánh giá mô hình | Dataset hợp lệ, protocol được duyệt, môi trường được phép, Baseline và thực nghiệm | Chưa đủ điều kiện bắt đầu chính thức |
| G3–G4 | Tích hợp và nghiệm thu | Kiểm thử, phân tích lỗi, bằng chứng tích hợp và tái lập | Ngoài phạm vi hoàn thành PMP-48 |

Không yêu cầu hoàn thành thực nghiệm G2 trước khi chuyển sang G1.

### 11.3. Các điều kiện cần theo dõi trước khi huấn luyện

| Nội dung | Căn cứ | Trạng thái |
|---|---|---|
| Tổng số đối tượng độc lập | DATA-04 – ≥ 2.000 | Chưa đáp ứng/chưa có bằng chứng |
| Phân bố theo lớp nghiệp vụ | DATA-04 – ≥ 100 mẫu/lớp | Chưa có bảng phân bố được xác minh |
| Test theo lớp nghiệp vụ | DATA-04 – ≥ 30 mẫu/lớp | Chưa có bằng chứng |
| Gán nhãn kép | DATA-02 – Đối với nhãn chủ quan, tối thiểu 20% mẫu kiểm thử phải được hai người gán nhãn độc lập | Chưa có log thực tế; tập Test và tỷ lệ mẫu được chọn chưa được reviewer xác nhận |
| Danh sách lớp nghiệp vụ | Phạm vi hợp đồng và Playbook áp dụng | Cần xác định từ phạm vi dữ liệu |
| Quyền sử dụng dữ liệu | Chính sách dữ liệu dự án | Pending |
| Labeling Guideline | Quy trình gán nhãn được duyệt | Đề xuất, chưa nghiệm thu |
| Group Split và leakage audit | DATA-04/EXP-01 | Chưa thực hiện |
| Cấu hình hạ tầng huấn luyện | LOCAL-01..03 | Pending |
| Allowlist và deny-egress | LOCAL-01..03 | Chưa có bằng chứng |
| Protocol EXP-01 chính thức | EXP-01 | Đề xuất, chờ review |

### 11.4. Kế hoạch tiếp theo

**G1 – Chuẩn bị dữ liệu**

- Xác nhận nguồn và quyền sử dụng.
- Xác định danh sách lớp nghiệp vụ theo phạm vi hợp đồng/Playbook thực tế.
- Chốt quy tắc tính đối tượng độc lập.
- Xây dựng manifest.
- Hoàn thiện Labeling Guideline.
- Chuẩn bị kế hoạch gán nhãn và xử lý bất đồng.
- Thực hiện gán nhãn kép tối thiểu theo DATA-02.
- Kiểm tra phân bố theo lớp nghiệp vụ và nhãn đầu ra.
- Kiểm tra khả năng đáp ứng DATA-04.
- Thực hiện Group Split và audit leakage.

**G2 – Huấn luyện**

Chỉ thực hiện sau khi có phê duyệt phù hợp:

- Chốt môi trường nội bộ.
- Hoàn thiện protocol EXP-01.
- Chạy Baseline.
- Fine-tune mô hình.
- Thực hiện Ablation.
- Đánh giá trên Test độc lập.
- Lưu checkpoint, cấu hình, seed và kết quả.
- Báo cáo đầy đủ các chỉ số và phân tích lỗi.

**G3–G4 – Tích hợp và nghiệm thu**

- Tích hợp vào luồng nghiệp vụ.
- Kiểm thử quyền, trạng thái lỗi và khả năng phục hồi.
- Kiểm thử các tình huống khó.
- Phân tích lỗi mô hình.
- Kiểm tra khả năng tái lập và bằng chứng vận hành nội bộ.
- Xác nhận người review vẫn là người đưa ra quyết định cuối cùng.

---

## 12. Bàn giao và truy vết GitHub/Jira

### 12.1. Thông tin file

| Thuộc tính | Giá trị |
|---|---|
| File | `PMP-48-AI02-Feasibility.md` |
| Đường dẫn thực tế theo PR #32 | `docs/individual/phuc/PMP-48-AI02-Feasibility.md` |
| Repository đích | `dinhthanh413-sys/project_management_plan_cnpm_2026` |
| PR | #32 |
| Branch nguồn | `PMP-48-AI02-Feasibility-at-G0` |
| Branch đích | `PMP-48-AI02-Feasibility` |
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

Bản v0.4 là bản cập nhật tiếp theo của tài liệu PMP-48, kế thừa nội dung v0.3 và tiếp tục đồng bộ các yêu cầu dữ liệu, thực nghiệm và vận hành theo PMP-56 cùng feedback review.

Các nội dung được cập nhật trong v0.4 gồm:

- Đồng bộ DATA-02 theo đúng cách diễn đạt trong PMP-56 và làm rõ mẫu số áp dụng trên tập Test.
- Bổ sung yêu cầu reviewer/người đánh giá xác nhận tập Test và tỷ lệ mẫu được gán nhãn kép.
- Chuẩn hóa yêu cầu LOCAL-01 đến LOCAL-03, nghiêm cấm sử dụng API AI bên thứ ba và Cloud AI cho huấn luyện, suy luận, đánh giá mô hình và xử lý tài liệu.
- Điều chỉnh EXP-01: yêu cầu tối thiểu ba seed khi quy trình có yếu tố ngẫu nhiên; trường hợp thiếu tài nguyên phải ghi nhận blocker.
- Làm rõ tỷ lệ Group Splitting 70/15/15 là phương án nhóm đề xuất, không phải tỷ lệ bắt buộc từ PMP-56.
- Bổ sung thông tin manifest phục vụ truy vết gán nhãn và phân xử.
- Cập nhật trạng thái bàn giao, bảo đảm phân biệt nội dung tài liệu với trạng thái thực tế của PR và Jira.

Trạng thái GitHub chỉ được xem là cập nhật sau khi nội dung được thay trong repository và commit thành công. Nội dung báo cáo này không tự chứng minh rằng file đã được push, PR đã được approve hoặc đã merge.

---

## 13. Change Log

| Phiên bản | Ngày | Người cập nhật | Nội dung |
|---|---|---|---|
| v0.1 | 21/12/2026 | Nguyễn Huỳnh Thiên Phúc | Bản khảo sát nguồn dữ liệu và đánh giá tính khả thi ban đầu |
| v0.2 | 30/12/2026 | Nguyễn Quốc Tuấn – tiếp nhận cập nhật | Sửa quy mô ContractNLI/MAUD; bổ sung nguồn tham chiếu; rà soát DATA-04; đề xuất Group Split; loại bỏ cấu hình Baseline/Ablation trùng; bổ sung EXP-01; làm rõ LOCAL-01..03 và các gate |
| **v0.3** | **30/12/2026** | **Nguyễn Quốc Tuấn** | **Đồng bộ DATA-04 và DATA-02 theo PMP-56; phân biệt lớp nghiệp vụ với nhãn đầu ra; loại bỏ phân bổ 500 mẫu/nhãn chưa có căn cứ; cập nhật Gap Analysis, quy trình gán nhãn, điều kiện dữ liệu và kết luận G0.** |
| **v0.4** | **31/12/2026** | **Nguyễn Quốc Tuấn** | **Đồng bộ DATA-02 theo PMP-56; làm rõ xác nhận tập Test; chuẩn hóa LOCAL-01 đến LOCAL-03; điều chỉnh EXP-01 về yêu cầu tối thiểu ba seed và ghi nhận blocker khi thiếu tài nguyên; cập nhật Group Splitting, manifest và trạng thái bàn giao.** |

---

## 14. Kết luận cuối cùng

PMP-48 đã xác định được hướng tiếp cận kỹ thuật phù hợp cho SIG-AI-02 ở mức khảo sát: sử dụng Clause–Policy Pair Classification, tham khảo Natural Language Inference, áp dụng bốn nhãn đầu ra theo PMP-56, sử dụng Group Splitting, xây dựng Baseline/Ablation và đánh giá bằng các chỉ số phân loại, calibration cùng cơ chế người có thẩm quyền xem xét kết quả.

Qua đối chiếu PMP-56, điều kiện DATA-04 được xác định rõ ở mức ngưỡng: tối thiểu 2.000 đối tượng độc lập, 100 mẫu cho mỗi lớp nghiệp vụ và 30 mẫu cho mỗi lớp trong tập Test.

Đồng thời, theo DATA-02, đối với nhãn chủ quan, tối thiểu 20% mẫu kiểm thử phải được hai người gán nhãn độc lập. Tập Test phải được khóa trước khi thực hiện đánh giá cuối cùng và được reviewer/người đánh giá xác nhận. Nhóm cần lưu đầy đủ kết quả gán nhãn độc lập của từng người, mức độ đồng thuận, danh sách các trường hợp bất đồng và kết quả phân xử để phục vụ kiểm tra, truy vết.

Báo cáo phân biệt rõ bốn nhãn đầu ra của AI-02 với lớp nghiệp vụ dùng để tính ngưỡng DATA-04. Vì vậy, không sử dụng phép chia 500 mẫu cho mỗi nhãn làm căn cứ kết luận đáp ứng yêu cầu phân lớp nghiệp vụ.

Khoảng thiếu lớn nhất hiện nay vẫn là dữ liệu hợp đồng tiếng Việt có quyền sử dụng rõ ràng, số lượng đối tượng độc lập được xác minh, phân bố theo lớp nghiệp vụ, nhãn được kiểm tra chất lượng và khả năng chống rò rỉ giữa các tập dữ liệu.

Vì vậy, kết luận phù hợp tại thời điểm lập báo cáo là:

**CONDITIONAL GO – cho phép tiếp tục thiết kế và chuẩn bị dữ liệu.**

**G0 AI CHƯA PASSED – chưa đủ điều kiện huấn luyện mô hình chính thức.**

PMP-48 không tuyên bố đã thu thập đủ 2.000 đối tượng, không tuyên bố đã đáp ứng DATA-04, không tuyên bố đã huấn luyện mô hình và không công bố kết quả thực nghiệm chưa được xác minh.

Các bước tiếp theo phải được thực hiện theo đúng thứ tự gate, có căn cứ về quyền sử dụng dữ liệu, phân bố lớp nghiệp vụ, chất lượng gán nhãn, kiểm soát leakage và phê duyệt theo quy trình dự án.
