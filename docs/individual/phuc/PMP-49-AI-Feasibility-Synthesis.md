# PMP-49 – Báo cáo Tổng hợp Đánh giá Tính Khả thi G0 và Experiment Protocol cho SIG-AI-01 & SIG-AI-02

## 1. Thông tin Tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Phân hệ | Sign (Ký tên điện tử) |
| Mã nhiệm vụ | PMP-49 |
| Sprint | Sprint 3 |
| Chức năng tổng hợp | SIG-AI-01 (Trích điều khoản và thông tin trước ký) & SIG-AI-02 (Phát hiện sai khác điều khoản so với Playbook) |
| Liên quan | SIG-FR-06/07, SIG-MF-06/07, SIG-AC-06/07, SIG-AI-01-RQ-01..10, SIG-AI-02-RQ-01..10 |
| Tác giả bản gốc | Nguyễn Huỳnh Thiên Phúc |
| Người tiếp nhận và cập nhật | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Hạn theo kế hoạch | Theo Jira PMP-49; không suy diễn từ bảng nhiệm vụ trong PMP-56 phiên bản cũ |
| Ngày cập nhật | 01/01/2027 |
| Phiên bản | v0.3 |
| Trạng thái | Draft for Review |
| Kết luận theo PMP-56 | Conditional Go cho thiết kế và chuẩn bị dữ liệu; No-Go cho huấn luyện; Gate G0 chưa Passed |
| Đầu vào tổng hợp | PMP-47 v0.8 (PR #47 đã merge vào main ngày 31/12/2026); PMP-48 v0.4 (PR #32 đã merge vào nhánh base PMP-48-AI02-Feasibility, chưa phải main); PMP-56 đã merge vào main qua PR #20 ngày 30/12/2026; PMP-39, PMP-38 và PMP-40 làm nguồn tham chiếu |

> **Quy ước trạng thái nguồn tin và nguyên tắc đánh giá:**
> - *Đã kiểm chứng*: Thông tin đọc trực tiếp từ tài liệu nguồn/nghiên cứu công khai tại ngày 21/12/2026.
> - *Chưa kiểm chứng*: Nguồn tin chưa truy cập hoặc chưa xác minh được bản gốc.
> - *Cần nhóm/Leader xác nhận*: Các quyết định nghiệp vụ và chính sách phụ thuộc cấp phê duyệt.
> - *Nguyên tắc Absolute Grounding*: Báo cáo phản ánh trung thực số liệu hiện có (0 mẫu hợp đồng tiếng Việt có nhãn hợp pháp), tuyệt đối không bịa đặt số liệu thực nghiệm hay dựng dữ liệu giả lập để đối phó nghiệm thu G0.

---

## 2. Mục tiêu, Phạm vi và Nguyên tắc Đánh giá G0

### 2.1. Mục tiêu
Tài liệu này thực hiện tổng hợp đánh giá tính khả thi tại Cổng G0 cho toàn bộ phân hệ AI thuộc Odoo Sign ERP, bao gồm hai chức năng bắt buộc:
1. **SIG-AI-01:** Trích xuất điều khoản và thông tin quan trọng trước khi ký hợp đồng (nhiệm vụ PMP-47).
2. **SIG-AI-02:** Phát hiện sai khác điều khoản hợp đồng so với Playbook đã được phê duyệt (nhiệm vụ PMP-48).

Nhiệm vụ PMP-49 đối chiếu toàn bộ **20 yêu cầu kỹ thuật bắt buộc (SIG-AI-01-RQ-01..10 và SIG-AI-02-RQ-01..10)**, xây dựng **Experiment Protocol độc lập** cho từng chức năng theo bộ chuẩn `AI_REQUIREMENTS_STANDARD.md` (EXP-01..04), tổng hợp rủi ro tài nguyên phần cứng, thiết kế kiến trúc vận hành Local-only (queue, retry, timeout, idempotency), và đề xuất kết luận Go/No-Go/Pending chính thức cho từng chức năng tại Cổng G0.

### 2.2. Phạm vi Thực hiện tại Sprint 3

| Nội dung Tổng hợp | Có Thực hiện | Ghi chú / Căn cứ |
|---|---|---|
| Đối chiếu 20 yêu cầu AI-01 và AI-02 (RQ-01..10 cho từng task) | Có | Đối chiếu chi tiết với REQUIREMENTS.md |
| Xây dựng Experiment Protocol riêng cho AI-01 (Extraction) | Có | Tuân thủ EXP-01..04 và tiêu chuẩn Extraction |
| Xây dựng Experiment Protocol riêng cho AI-02 (NLI/Pair Classifier) | Có | Tuân thủ EXP-01..04 và tiêu chuẩn Classification |
| Đánh giá tài nguyên phần cứng, GPU, RAM, đĩa, khả năng chạy nội bộ | Có | Cấu hình máy của Phúc ghi nhận 21/12/2026; máy huấn luyện chính thức chưa chốt |
| Thiết kế kiến trúc Local-only, Odoo Queue Job, Worker, Retry | Có | Tuân thủ SYS-01..05 và LOCAL-01..03 |
| Đánh giá khoảng thiếu (Gap Analysis) và danh sách điều kiện cần | Có | Phân tích 0 mẫu dữ liệu hiện có so với chỉ tiêu sàn |
| Đề xuất kết luận Go/No-Go/Pending độc lập cho AI-01 và AI-02 | Có | Áp dụng quy định dừng G0 (SIG-G0-BRR-44 và PMP-56 baseline đã merge) |
| Huấn luyện model thực tế, gán nhãn toàn bộ dữ liệu, đo F1 thực | Không | Nhiệm vụ G0 chỉ đánh giá khả thi, thuộc G1–G2 |


### 2.3. Trạng thái các tài liệu đầu vào

| Tài liệu | Phiên bản / trạng thái | Ảnh hưởng đến PMP-49 |
|---|---|---|
| PMP-47 (AI-01) | v0.8 Draft for Review; PR #47 đang review | Nguồn đầu vào để đối chiếu protocol AI-01; split 70/10/20 là phương án nhóm đề xuất; chưa coi tài liệu là đã nghiệm thu/merge |
| PMP-48 (AI-02) | v0.4 Draft for Review; PR #32 đã merge vào nhánh base PMP-48-AI02-Feasibility ngày 31/12/2026, chưa phải main | Nguồn đầu vào để đối chiếu DATA-02, DATA-04, split, baseline/ablation và Local-only; không mô tả PR #32 là đang review hoặc đã merge vào main |
| PMP-56 (chính sách G0) | Baseline đã merge vào main qua PR #20 ngày 30/12/2026 (merge commit `9297bb8c1cc4ac29ef986c76f402a6aecf20a759`) | 13/13 quyết định Adopted for PoC; 0/13 có bằng chứng xác nhận bên ngoài; 13 PEN Resolved và 3 PEN Deferred (PEN-13/14/15). Adopted for PoC không đồng nghĩa phê duyệt sản xuất hoặc xác nhận bên ngoài |
| PMP-40 (Fit-Gap) | Jira Done | Chỉ dùng làm căn cứ kỹ thuật tham khảo; không mở rộng kết luận vượt quá bằng chứng đã có |

Khi các tài liệu trên thay đổi, các mục liên quan của PMP-49 phải được cập nhật lại.

---

## 3. Đối chiếu Chi tiết 20 Yêu cầu Kỹ thuật AI (AI-01 & AI-02)

Bảng dưới đây tổng hợp kết quả đối chiếu toàn bộ 20 yêu cầu kỹ thuật bắt buộc từ `REQUIREMENTS.md` (Mục 13.1 và 13.2) với khả năng đáp ứng thực tế tại thời điểm G0:

### 3.1. Bảng Đối chiếu 10 Yêu cầu SIG-AI-01 (Trích xuất Điều khoản & Thông tin)

| Mã Yêu cầu | Nội dung Yêu cầu Bắt buộc (theo SRC-01) | Khả năng Đáp ứng Thực tế tại G0 | Trạng thái G0 |
|---|---|---|---|
| **SIG-AI-01-RQ-01** | **Dữ liệu & Nhãn:** Input hợp đồng PDF/DOCX đúng version, schema đã duyệt (bên ký, ngày, giá trị, nghĩa vụ...). Ground truth do người gán, có nhãn `absent`. | Schema đề xuất tại PMP-39. Hiện có **0 mẫu hợp đồng tiếng Việt có nhãn**. | Chưa đáp ứng |
| **SIG-AI-01-RQ-02** | **Model tự học:** Fine-tune clause/span extractor & entity linker (tách party role với tên thực thể). Nộp mã train, loss, config, seed, checksum, checkpoint. | Đề xuất kiến trúc fine-tune PhoBERT/XLM-R Span Extractor tại Mục 4. Chưa huấn luyện. | Đề xuất |
| **SIG-AI-01-RQ-03** | **Quy mô & Split:** Sàn ≥500 tài liệu độc lập, ≥20 biến thể layout/schema, ≥100 test (≥5 biến thể chưa thấy). Chia theo tài liệu gốc trước OCR/Augment. | **Khuyết toàn bộ 500 tài liệu tiếng Việt có nhãn**. Bắt buộc báo cáo Pending G0 theo DATA-04. | Chưa đáp ứng |
| **SIG-AI-01-RQ-04** | **Output & Giải thích:** Output gồm field, page, span, confidence score, warnings và trạng thái abstained khi không đủ căn cứ. | Đã đặc tả cấu trúc JSON chi tiết tại PMP-39. | Đã đặc tả |
| **SIG-AI-01-RQ-05** | **Độ khó bắt buộc:** Xử lý hợp đồng nhiều bên, phụ lục sửa đổi, số tiền chữ khác số, ngày ký khác ngày hiệu lực, scan kém; ≥2 điều kiện khó cùng xuất hiện. | Đã có danh sách nhóm ca khó tại PMP-39 nhưng chưa có dữ liệu chứa các ca này. | Chưa đáp ứng |
| **SIG-AI-01-RQ-06** | **So sánh công bằng:** Tối thiểu 2 baseline (Regex keyword & Frozen base model) và 2 ablation theo EXP-02/03. | Đề xuất 2 baseline và 2 ablation tại Mục 4.5; chưa triển khai. | Đề xuất |
| **SIG-AI-01-RQ-07** | **Chất lượng định lượng:** Macro field/span F1 ≥ 0,85, cải thiện ≥ 5 điểm % so với baseline mạnh nhất. Bảng: Cell F1 ≥ 0,75. | Đã xác lập khung đo lường. Chưa đo thực nghiệm. | Đã xác lập |
| **SIG-AI-01-RQ-08** | **Gắn vào nghiệp vụ:** Tách đề nghị khỏi chứng từ gốc; qua phân quyền, version, validator, xác nhận của người review. | Đã đặc tả luồng 8 bước SIG-MF-06 tại PMP-39. | Đã đặc tả |
| **SIG-AI-01-RQ-09** | **Chạy nội bộ & Vận hành:** Local-only, không API ngoài. Có Queue job, idempotency, retry, timeout, model registry (SYS-01..05, LOCAL-01..03). | Đề xuất thiết kế queue, retry, timeout, idempotency và kiểm soát mạng tại Mục 6; chưa hiện thực. | Đề xuất |
| **SIG-AI-01-RQ-10** | **Bằng chứng nghiệm thu:** ≥30 ca tích hợp theo SYS-05, ≥20 lỗi model được phân tích. Chạy lại được từ checkout sạch. | Chưa thực hiện: cần model đã huấn luyện và dữ liệu test độc lập; kế hoạch tại Mục 7.3 (C-10). | Thuộc G3–G4 |

### 3.2. Bảng Đối chiếu 10 Yêu cầu SIG-AI-02 (Phát hiện Sai khác Điều khoản)

| Mã Yêu cầu | Nội dung Yêu cầu Bắt buộc (theo SRC-01) | Khả năng Đáp ứng Thực tế tại G0 | Trạng thái G0 |
|---|---|---|---|
| **SIG-AI-02-RQ-01** | **Dữ liệu & Nhãn:** Input cặp Clause–Policy có phiên bản. Ground truth 4 nhãn (`compliant`, `deviation`, `missing`, `insufficient-context`) do người gán. | Schema 4 nhãn đã thiết kế tại PMP-38. Hiện có **0 mẫu tiếng Việt có nhãn**. | Chưa đáp ứng |
| **SIG-AI-02-RQ-02** | **Model tự học:** Fine-tune Clause–Policy Pair Classifier/NLI, calibration & reject. Nộp mã train, loss, config, seed, checksum, checkpoint. | Đề xuất phương án Cross-Encoder NLI trên PhoBERT/XLM-R tại Mục 5. Chưa huấn luyện. | Đề xuất |
| **SIG-AI-02-RQ-03** | **Quy mô & Split:** Sàn ≥2.000 đối tượng độc lập, ≥100 mẫu cho mỗi lớp nghiệp vụ và ≥30 mẫu cho mỗi lớp nghiệp vụ trong Test; cần xác nhận taxonomy lớp nghiệp vụ và quy tắc đếm độc lập. Group split theo Contract_ID/nguồn. | Chưa có bằng chứng về 2.000 đối tượng độc lập có nhãn; chưa có bảng phân bố lớp nghiệp vụ hoặc Test đủ ngưỡng. Không đồng nhất bốn nhãn đầu ra với lớp nghiệp vụ. | Chưa đáp ứng |
| **SIG-AI-02-RQ-04** | **Output & Giải thích:** Output gồm predicted label, source clause span, playbook span, confidence score, input_snapshot, state abstained. | Đã đặc tả chi tiết cấu trúc JSON tại PMP-38. | Đã đặc tả |
| **SIG-AI-02-RQ-05** | **Độ khó bắt buộc:** Xử lý phủ định kép, ngoại lệ phụ lục, từ ngữ tương đương, playbook hết hạn, thiếu ngữ cảnh; ≥2 điều kiện khó xuất hiện cùng lúc. | Đã xây dựng ma trận ca khó (SIG-WRN-07-01..06) tại PMP-38. | Đã thiết kế |
| **SIG-AI-02-RQ-06** | **So sánh công bằng:** Tối thiểu 2 baseline (Keyword Rule Engine & Frozen NLI) và 2 ablation theo EXP-02/03. | Đề xuất 2 baseline và 3 ablation tại Mục 5.5; chưa triển khai. | Đề xuất |
| **SIG-AI-02-RQ-07** | **Chất lượng định lượng:** Macro-F1 ≥ 0,75, Recall từng lớp ≥ 0,60, cải thiện ≥ 5 điểm %, ECE ≤ 0,10 nếu xuất xác suất. | Đã xác lập bộ chỉ số đo lường. Chưa đo thực nghiệm. | Đã xác lập |
| **SIG-AI-02-RQ-08** | **Gắn vào nghiệp vụ:** Giao diện review trước khi ký. Không tự động từ chối hợp đồng hoặc đưa ra kết luận pháp lý tự động. | Đã đặc tả luồng 8 bước SIG-MF-07 tại PMP-38, con người chốt quyết định. | Đã đặc tả |
| **SIG-AI-02-RQ-09** | **Chạy nội bộ & Vận hành:** Local-only, không API ngoài. Queue job, idempotency, retry, timeout (SYS-01..05, LOCAL-01..03). | Đề xuất thiết kế queue, retry, timeout, idempotency và kiểm soát mạng tại Mục 6; chưa hiện thực. | Đề xuất |
| **SIG-AI-02-RQ-10** | **Bằng chứng nghiệm thu:** ≥30 ca tích hợp theo SYS-05, ≥20 lỗi model được phân tích. Chạy lại được từ checkout sạch. | Chưa thực hiện: cần model đã huấn luyện và dữ liệu test độc lập; kế hoạch tại Mục 7.3 (C-10). | Thuộc G3–G4 |

---

## 4. Experiment Protocol Độc lập cho SIG-AI-01 (Trích xuất Điều khoản)

Protocol thực nghiệm này được thiết lập tuân thủ nghiêm ngặt các quy định **EXP-01 đến EXP-04** thuộc bộ chuẩn `AI_REQUIREMENTS_STANDARD.md`:

### 4.1. Định nghĩa Bài toán & Đơn vị Dự đoán
- **Bài toán (Task Formulation):** Token / Span Classification kết hợp Entity Linking trên văn bản hợp đồng dài.
- **Đơn vị mẫu độc lập:** Mỗi hợp đồng PDF/DOCX gốc ($Contract_k$) được tính là một đơn vị mẫu độc lập. Các trang hoặc đoạn trích từ cùng một hợp đồng không được đếm rời rạc.
- **Quy mô sàn (DATA-04):** Tối thiểu **500 tài liệu độc lập**, **20 biến thể layout/schema**, tập Test chứa **100 tài liệu độc lập** (trong đó có **5 biến thể layout chưa từng xuất hiện ở tập Train**).

### 4.2. Target & Schema Trích xuất
Schema chính thức đề xuất (PMP-39) gồm 11 trường thông tin có cấu trúc:
1. `contract_number`: Số hiệu hợp đồng.
2. `party_names`: Tên các bên tham gia ký kết.
3. `party_roles`: Vai trò pháp lý từng bên (Bên bán, Bên mua, Bên sử dụng lao động...) — tách biệt với tên thực thể theo RQ-02.
4. `sign_date`: Ngày ký hợp đồng (chuẩn hóa `YYYY-MM-DD`).
5. `effective_date`: Ngày hiệu lực (chuẩn hóa `YYYY-MM-DD`).
6. `expiration_date`: Ngày hết hạn hoặc thời hạn hợp đồng.
7. `total_value_numeric`: Giá trị hợp đồng bằng số (chuẩn hóa kiểu Float + Currency).
8. `total_value_text`: Giá trị hợp đồng bằng chữ.
9. `key_obligations`: Danh sách các nghĩa vụ cốt lõi từng bên.
10. `critical_clauses`: Các điều khoản quan trọng (Bảo mật, Phạt vi phạm, Luật điều chỉnh).
11. `appendix_amendments`: Các điều khoản điều chỉnh/sửa đổi nằm trong phụ lục.

*Nhãn đặc biệt:* Khi trường không tồn tại trong hợp đồng, gán nhãn ground truth là `absent` (khác với lỗi không tìm thấy).

### 4.3. Phương án Chia Dữ liệu chống Rò rỉ (DATA-03)
- **Phương pháp split:** Group Stratified Splitting theo `Contract_ID`.
- **Tỷ lệ phân chia (phương án nhóm đề xuất, không phải tỷ lệ PMP-56 bắt buộc):** **70/10/20** trên 500 tài liệu gốc: **Train 350**, **Validation 50**, **Test 100** tài liệu độc lập (đã gồm 5 biến thể chưa thấy). Không dùng 70/15/15 trong phương án 500 tài liệu vì Test chỉ còn 75 tài liệu, chưa đạt tối thiểu 100 đối tượng Test của RQ-03. Tỷ lệ 70/10/20 là phương án nhóm đề xuất, không phải tỷ lệ được PMP-56 quy định trực tiếp. Nếu tổng số tài liệu thay đổi, phải tính lại split để Test vẫn có ít nhất 100 tài liệu độc lập và cập nhật protocol trước khi huấn luyện.
- **Quy tắc rò rỉ:**
  1. Phân chia tập trước khi Augmentation, OCR hay Normalization.
  2. Loại bỏ hoàn toàn các file trùng hash MD5/SHA256.
  3. Giữ nguyên 5 biến thể layout chỉ xuất hiện ở tập Test.
  4. Tập Test được khóa: không dùng để huấn luyện, chỉnh tham số, chọn ngưỡng hoặc chọn checkpoint; chỉ mở khi cấu hình đã khóa (DATA-03).
  5. Chia theo tài liệu gốc/hồ sơ trước augmentation và OCR biến thể; vocabulary và normalizer chỉ học trên Train.

### 4.4. Đề xuất Kiến trúc Model & Objective Function
- **Pretrained Backbone:** Fine-tune `vinai/phobert-base-v2` (135M params, 256 tokens) hoặc `FacebookAI/xlm-roberta-base` (tệp trọng số khoảng 1,12 GB; số tham số và độ dài tối đa chưa kiểm chứng trong PMP-47, cần xác minh trên trang model).
- **Xử lý văn bản dài:** Áp dụng kỹ thuật Sliding Window (kích thước cửa sổ 256/512 tokens, độ đè 64 tokens), sau đó ghép nối các đoạn kết quả (Span Aggregation) dựa trên vị trí trang và vị trí ký tự.
- **Hàm mất mát (Objective/Loss):**
  $$\mathcal{L}_{\text{total}} = \mathcal{L}_{\text{span\_start}} + \mathcal{L}_{\text{span\_end}} + \lambda \mathcal{L}_{\text{entity\_linking}}$$
  *Trong đó $\mathcal{L}_{\text{span}}$ là Cross-Entropy Loss cho vị trí bắt đầu/kết thúc span, và $\mathcal{L}_{\text{entity\_linking}}$ là Binary Cross-Entropy Loss cho bước gán vai trò thực thể.*

> **Bổ sung kỹ thuật (đề xuất):** λ là siêu tham số thuộc không gian tuning, chọn trên Validation. Trường không tồn tại (nhãn `absent`) cần cách biểu diễn rõ ràng trong bài toán span (ví dụ coi là "không có span"); cách xử lý phải ghi vào protocol trước khi huấn luyện. Calibration và ngưỡng abstain chỉ học trên Validation, không dùng Test. Kích thước cửa sổ trượt và độ đè là giá trị đề xuất, PhoBERT có giới hạn 256 token (PMP-47).

### 4.5. Baseline & Ablation Study (EXP-02 & EXP-03)
- **Baseline 1 (Regex & Keyword Extractor):** Trích xuất dựa trên tập luật biểu thức chính quy chuẩn hóa cho ngày tháng, tiền tệ và từ khóa ngữ cảnh.
- **Baseline 2 (Model nền chưa fine-tune):** Dùng backbone đã pretrained, không cập nhật tham số nào theo bài toán, với cách ánh xạ đầu ra sang schema được cố định trước và không học trên Train. Nếu cấu hình này không cho đầu ra có nghĩa thì bổ sung đối chứng thống kê huấn luyện trên cùng Train (ví dụ CRF theo đặc trưng thủ công), theo ghi chú của SIG-AI-01-RQ-06. Baseline 2 phải khác Ablation 1 (Ablation 1 có học phần đầu ra).
- **Ablation 1 (Đóng băng encoder, chỉ học phần đầu ra):** Giữ nguyên toàn bộ Transformer Encoder, chỉ huấn luyện các lớp đầu ra.
- **Ablation 2 (Bỏ entity linker):** Thành phần duy nhất bị loại bỏ là bước liên kết thực thể và vai trò. Cấu hình đối chứng là model đầy đủ (có entity linker); cấu hình ablation giữ nguyên backbone, span extractor, validator định dạng, calibration và abstain, nên party role và tên thực thể lấy trực tiếp từ nhãn span. Validator định dạng độc lập được giữ nguyên ở cả hai cấu hình.
- **Nguyên tắc so sánh:** Baseline, model đề xuất và các ablation dùng cùng split, cùng dữ liệu, cùng metric và cùng seed; mỗi ablation chỉ khác cấu hình đối chứng đúng một thành phần (EXP-02, EXP-03).

### 4.6. Chỉ số Đánh giá & Ngưỡng Chấp nhận (EXP-04)
- **Metric chính:** Macro Field/Span F1 Score $\ge 0{,}85$.
- **Mức cải thiện bắt buộc:** $\text{Macro-F1}_{\text{Proposed}} - \text{Macro-F1}_{\text{Strongest Baseline}} \ge +5\%$ (5 điểm phần trăm).
- **Trích xuất bảng (nếu có):** Cell-level F1 $\ge 0{,}75$; Row Alignment Accuracy phải được báo cáo (chuẩn AI không quy định ngưỡng).
- **Metric phụ:** Precision, Recall theo từng trường; calibration và coverage khi có abstain; kết quả theo slice khó (Mục 4.7).
- **Độ tin cậy:** Báo cáo CI 95% bằng bootstrap lấy mẫu lại theo tài liệu độc lập (số lần lấy mẫu lại ghi trong protocol, ví dụ 1.000 lần) và ba seed khi có ngẫu nhiên (ví dụ 42, 123, 999). Các giá trị này là đề xuất.
- **Phân tích lỗi:** Tối thiểu 20 lỗi thực, tách phần lỗi dùng phát triển khỏi test cuối (EXP-04).

*Các ngưỡng là yêu cầu đề bài, chưa phải kết quả đo.*

### 4.7. Các mục còn lại của EXP-01 cho SIG-AI-01 (đề xuất)

| Mục EXP-01 | Nội dung đề xuất |
|---|---|
| Dataset | Chưa có; nguồn và manifest theo DATA-01 (Mục 7.1, 7.3). Schema 11 trường chờ SIG-G0-DEC-12. |
| Feature và cutoff | Văn bản và page span của đúng phiên bản hợp đồng tại thời điểm snapshot; không dùng thông tin phát sinh sau cutoff. |
| Data và split hash | Lưu hash manifest và split IDs của từng tập. |
| Tham số được học | Fine-tune backbone đã chọn (PhoBERT hoặc XLM-R), đầu span và đầu entity linker. Công bố backbone, phiên bản, phần đóng băng, số tham số học và checkpoint thay đổi. Phần đóng băng chưa chốt vì phụ thuộc phần cứng (Mục 6). |
| Phương pháp huấn luyện | AdamW, cửa sổ trượt, early stopping và chọn checkpoint theo Validation (đề xuất); không dùng Test. |
| Không gian tuning | Learning rate, số epoch, batch size hoặc gradient accumulation, λ, kích thước cửa sổ và độ đè; ghi trước giá trị thử, không tune bằng Test. |
| Ngân sách | Theo Mục 6.2 và 6.3; chốt tại G0. |
| Slice báo cáo | 5 biến thể chưa thấy; scan kém; nhiều bên; phụ lục sửa điều khoản; số tiền chữ khác số; ngày ký khác ngày hiệu lực; ít nhất hai điều kiện khó cùng xuất hiện. |
| Ngưỡng triển khai | Theo Mục 4.6, khóa tại G0. |
| Người review | Leader theo thẩm quyền. |

Nếu AI-01 và AI-02 dùng chung backbone thì mỗi chức năng vẫn có target, loss, nhãn, split và đánh giá riêng; ablation phải tắt riêng phần học của từng task; dữ liệu dùng chung phải công bố, không cộng trùng để che thiếu mẫu (chuẩn AI, mục 2 và DATA-04).

---

## 5. Experiment Protocol Độc lập cho SIG-AI-02 (Phát hiện Sai khác Điều khoản)

### 5.1. Định nghĩa Bài toán & Đơn vị Dự đoán
- **Bài toán (Task Formulation):** Pair Classification / Natural Language Inference (NLI) giữa điều khoản hợp đồng và điều kiện Playbook.
- **Đơn vị nguồn độc lập và đơn vị mẫu:** Một hợp đồng nguồn có mã `Contract_ID` duy nhất được tính là một đối tượng nguồn; phiên bản Playbook được định danh riêng. Các cặp `(Clause, PolicyCondition)` được sinh từ cùng một hợp đồng hoặc cùng một bộ nguồn không tự động trở thành các đối tượng độc lập. Phải lưu `Contract_ID`, `Playbook_ID`, `Playbook_Version`, `Clause_ID` và `PolicyCondition_ID`; các cặp cùng hợp đồng/nguồn phải được gom nhóm khi split và khi kiểm tra độc lập. Không nhân nhiều cặp từ một hợp đồng hoặc một Playbook để làm tăng giả tạo số lượng 2.000. Cách đếm cuối cùng và định nghĩa đối tượng độc lập phải được Leader/reviewer xác nhận trước khi thu thập và khóa manifest.
- **Quy mô sàn (DATA-04):** Tối thiểu **2.000 đối tượng độc lập**, ít nhất **100 mẫu cho mỗi lớp nghiệp vụ** và **30 mẫu cho mỗi lớp nghiệp vụ trong tập Test**. Taxonomy lớp nghiệp vụ phải được xác định từ phạm vi hợp đồng/Playbook và được Leader/reviewer xác nhận. Bốn nhãn đầu ra `compliant`, `deviation`, `missing`, `insufficient-context` là nhãn dự đoán, không mặc định là lớp nghiệp vụ. Không dùng tỷ lệ trung bình 10% cho mỗi nhãn đầu ra để chứng minh DATA-04.

### 5.2. Nhãn Nghiệp vụ & Quy trình Đánh giá Nhãn Chủ quan (DATA-02)
Tập nhãn ground truth gồm 4 lớp phân loại:
1. `compliant`: Điều khoản hợp đồng tuân thủ đầy đủ điều kiện Playbook.
2. `deviation`: Điều khoản hợp đồng sai khác/vi phạm điều kiện Playbook.
3. `missing`: Hợp đồng thiếu hoàn toàn điều khoản tương ứng với Playbook.
4. `insufficient-context`: Không đủ dữ kiện văn bản để đưa ra kết luận.

#### Quy trình Kiểm soát Nhãn Chủ quan 20% (DATA-02):
- **Phân bổ gán nhãn:** Theo DATA-02 của PMP-56, đối với nhãn chủ quan, tối thiểu 20% mẫu kiểm thử phải được hai người gán nhãn độc lập (A₁ và A₂). Với phương án Test gồm 300 mẫu, mức 20% tương ứng tối thiểu 60 mẫu Test được chọn để gán nhãn kép; đây là phép tính theo phương án split, không phải bằng chứng đã có 60 mẫu. Reviewer/người đánh giá phải xác nhận tập Test đã khóa và tỷ lệ/mẫu được chọn. Không tính 20% trên toàn bộ 2.000 mẫu Train+Validation+Test. Nhân sự gán nhãn và người phân xử phải được xác định theo thẩm quyền, hiện chưa ghi nhận là đã được chỉ định.
- **Hệ số đồng thuận:** Tính Cohen's Kappa trên nhóm mẫu gán độc lập:
  $$\kappa = \frac{P_o - P_e}{1 - P_e}$$
  DATA-02 yêu cầu báo cáo agreement và xử lý bất đồng nhưng không quy định ngưỡng Kappa. Ngưỡng (ví dụ 0,70) nếu dùng chỉ là tiêu chí đề xuất, cần Leader xác nhận trước khi gán nhãn. Không ghi nhận một ngưỡng Kappa như chính sách đã được duyệt.
- **Xử lý bất đồng:** Mẫu có A₁ ≠ A₂ chuyển cho người có trách nhiệm chuyên môn phân xử, chốt nhãn cuối và cập nhật hướng dẫn gán nhãn. Tập test phải do người đánh giá xác nhận; nhãn do model sinh mà chưa được con người kiểm tra không phải ground truth.

### 5.3. Phương án Chia Dữ liệu chống Rò rỉ (DATA-03, DATA-04)

- **Đơn vị tính DATA-04:** Mục tiêu tối thiểu 2.000 là **đối tượng độc lập**, không phải 2.000 cặp Clause–Policy. Một hợp đồng nguồn có thể sinh nhiều cặp đối chiếu, nhưng các cặp đó không tự động trở thành nhiều đối tượng độc lập.
- **Group key:** Sử dụng tối thiểu `Source_ID`, `Contract_ID` và `Template_ID` để xác định quan hệ nguồn gốc. Các mẫu cùng hợp đồng nguồn hoặc cùng nhóm nguồn có nguy cơ phụ thuộc phải được gom vào cùng một split. `Playbook_ID` và `Playbook_Version` được lưu để truy vết điều kiện đối chiếu; không tự coi mỗi phiên bản Playbook là một hợp đồng độc lập.
- **Tỷ lệ phân chia đề xuất:** Train 70%, Validation 15%, Test 15%. Nếu quy mô tối thiểu 2.000 đối tượng độc lập được xác minh và tỷ lệ này áp dụng được sau Group Splitting, số lượng mục tiêu tương ứng là 1.400 / 300 / 300 **đối tượng độc lập**. Đây là phép tính kế hoạch, không phải số liệu đã thu thập hoặc kết quả split thực tế.
- **Kiểm tra DATA-04 sau split:** Phải xác minh đồng thời tối thiểu 100 mẫu cho mỗi lớp nghiệp vụ và tối thiểu 30 mẫu cho mỗi lớp nghiệp vụ trong Test. Không dùng bốn nhãn đầu ra `compliant`, `deviation`, `missing`, `insufficient-context` thay cho lớp nghiệp vụ; không suy ra đủ điều kiện chỉ từ tổng số đối tượng hoặc số cặp.
- **Chống rò rỉ:** Chia nhóm theo nguồn trước augmentation, oversampling hoặc paraphrase; loại trùng hash và kiểm tra văn bản gần giống; chỉ fit vocabulary/normalizer trên Train; khóa Test, không dùng Test để tune, chọn ngưỡng hoặc checkpoint.
- **Manifest:** Lưu `Sample_ID`, `Source_ID`, `Contract_ID`, `Template_ID`, `Playbook_ID`, `Playbook_Version`, `Clause_ID`, `PolicyCondition_ID`, lớp nghiệp vụ đã được xác định, nhãn đầu ra, split, quyền sử dụng, checksum và phiên bản dữ liệu.
- **Điều kiện xác nhận:** Cách tính đối tượng độc lập và taxonomy lớp nghiệp vụ phải được Leader/reviewer xác nhận trước khi khóa manifest. Nếu sau Group Splitting không đáp ứng số lượng tối thiểu theo từng lớp, phải ghi nhận thiếu hụt; không nhân số cặp từ cùng nguồn để bù số lượng.

**Trạng thái:** Đây là phương án split và kiểm soát leakage ở mức thiết kế. Hiện chưa có dataset tiếng Việt đủ điều kiện, manifest đã khóa hoặc kết quả split thực tế; không tuyên bố DATA-04 đã đạt.

### 5.4. Kiến trúc Model & Objective Function
- **Mô hình đề xuất:** Cross-Encoder Pair Classifier dựa trên `vinai/phobert-base-v2` hoặc `FacebookAI/xlm-roberta-base`.
- **Đầu vào:** Sequences dạng `[CLS] Clause_i [SEP] PolicyCondition_j [SEP]`.
- **Huấn luyện:** Hàm mất mát là Categorical Cross-Entropy trên 4 nhãn, có thể kèm trọng số lớp nếu phân bố nhãn lệch:
  $$\mathcal{L} = - \sum_{c=1}^{4} y_c \log \hat{p}_c$$
- **Calibration:** Temperature Scaling là bước hiệu chỉnh sau huấn luyện: học một tham số nhiệt độ T trên tập Validation bằng cách tối thiểu hóa NLL, không phải một số hạng thêm vào hàm mất mát khi huấn luyện.
- **Abstain và reject:** Ngưỡng abstain và quy tắc từ chối khi playbook không áp dụng hoặc hết hiệu lực được chọn trên Validation (SIG-AI-02-RQ-02).

### 5.5. Baseline & Ablation Study (EXP-02 & EXP-03)
- **Baseline 1 (Keyword Rule Engine):** Khớp từ khóa và số liệu định lượng giữa điều khoản và policy bằng tập quy tắc Regex.
- **Baseline 2 (Frozen NLI / model nền chưa fine-tune):** Dùng model nền hoặc NLI đã pretrained, không học thêm tham số trên Train, với quy tắc ánh xạ đầu ra sang 4 nhãn cố định trước. Hạn chế đã biết: NLI ba lớp không phủ trọn bốn nhãn của Odoo; nếu cần, bổ sung đối chứng thống kê. Baseline 2 phải khác Ablation 1.
- **Ablation 1 (Đóng băng encoder, chỉ học Classification Head):** Chỉ cập nhật phần đầu ra.
- **Ablation 2 (Bỏ calibration):** Thành phần duy nhất bị loại bỏ là Temperature Scaling; giữ nguyên backbone và cơ chế abstain. Đối chứng là model đầy đủ.
- **Ablation 3 (Bỏ abstain, thí nghiệm bổ sung):** Thành phần duy nhất bị loại bỏ là ngưỡng abstain, theo PMP-48 mục 8.3; giữ nguyên calibration.
- **Nguyên tắc so sánh:** Cùng dữ liệu, split, metric và seed; mỗi ablation chỉ khác đối chứng đúng một thành phần (EXP-02, EXP-03).

### 5.6. Chỉ số Đánh giá & Ngưỡng Chấp nhận (EXP-04)
- **Metric chính:** Macro-F1 Score $\ge 0{,}75$.
- **Recall từng lớp bắt buộc:** $\text{Recall}_c \ge 0{,}60 \quad \forall c \in \{\text{compliant, deviation, missing, insufficient-context}\}$.
- **Mức cải thiện bắt buộc:** $\text{Macro-F1}_{\text{Proposed}} - \text{Macro-F1}_{\text{Strongest Baseline}} \ge +5\%$.
- **Hiệu chỉnh xác suất (ECE):** $\text{ECE} \le 0{,}10$ với $M=10$ bins khi công bố xác suất.
- **Metric phụ:** Precision, Recall, F1 từng nhãn; PR-AUC cho nhãn hiếm; Brier; coverage khi abstain.
- **Độ tin cậy:** CI 95% bằng bootstrap theo hợp đồng nguồn, ba seed khi có ngẫu nhiên, số mẫu mỗi slice; ít nhất 20 lỗi thực được phân tích (EXP-04). Với tập nhỏ hoặc CI chồng nhau không tuyên bố chắc chắn model tốt hơn.

*Các ngưỡng là yêu cầu đề bài, chưa phải kết quả đo.*

### 5.7. Các mục còn lại của EXP-01 cho SIG-AI-02 (đề xuất)

| Mục EXP-01 | Nội dung đề xuất |
|---|---|
| Dataset | Chưa có; nguồn, manifest và playbook có phiên bản theo DATA-01 (Mục 7.1, 7.3). Nhãn và điều kiện kiểm tra chờ SIG-G0-DEC-13. |
| Feature và cutoff | Clause và PolicyCondition của đúng phiên bản hợp đồng và playbook tại thời điểm snapshot; playbook hết hiệu lực không được áp dụng. |
| Data và split hash | Lưu hash manifest và split IDs của từng tập. |
| Tham số được học | Fine-tune backbone đã chọn và Classification Head; tham số nhiệt độ T và ngưỡng abstain học trên Validation. Phần đóng băng chưa chốt vì phụ thuộc phần cứng. |
| Phương pháp huấn luyện | AdamW, early stopping và chọn checkpoint theo Validation (đề xuất); không dùng Test. |
| Không gian tuning | Learning rate, số epoch, batch size, trọng số lớp, ngưỡng abstain; ghi trước giá trị thử. |
| Ngân sách | Theo Mục 6.2 và 6.3; chốt tại G0. |
| Seed | Ba seed khi có ngẫu nhiên. |
| Slice báo cáo | Từng nhãn; phủ định kép; ngoại lệ trong phụ lục; điều khoản tương đương dùng từ khác; playbook hết hiệu lực; thiếu ngữ cảnh; ít nhất hai điều kiện khó cùng xuất hiện; nhãn hiếm. |
| Ngưỡng triển khai | Theo Mục 5.6, khóa tại G0. |
| Người review | Leader theo thẩm quyền. |

Dùng chung backbone với AI-01 thì áp dụng ghi chú ở Mục 4.7.

---

## 6. Tài nguyên, Thời gian, Checkpoint và Kiến trúc Local-Only

### 6.1. Cấu hình phần cứng hiện có

Cấu hình ghi nhận ngày 21/12/2026, khớp PMP-47 mục 9 và PMP-48 mục 10.1. Đây là máy của Phúc, chưa được xác nhận là máy chủ triển khai hay máy huấn luyện chính thức. Các nhận định dưới đây là đánh giá rủi ro, chưa có số đo benchmark.

| Hạng mục | Thông số ghi nhận | Đánh giá sơ bộ (chưa đo) |
|---|---|---|
| CPU | Intel Core i3-1125G4 (4 nhân, 8 luồng, 2.0GHz) | Phù hợp phát triển, kiểm thử logic và thử suy luận quy mô nhỏ. |
| RAM | 12 GB DDR4 | Cần theo dõi khi chạy đồng thời Odoo, PostgreSQL và model AI. |
| GPU và VRAM | GPU tích hợp Intel UHD, bộ nhớ dùng chung khoảng 5,9 GB; không có VRAM rời | Rủi ro cao: fine-tune encoder cỡ trăm triệu tham số hoàn toàn trên CPU có nguy cơ chậm và thiếu RAM. Chưa có số đo nên chưa kết luận không thể. |
| Ổ đĩa | Còn trống khoảng 89 GB | Đủ ở mức sơ bộ cho dữ liệu và checkpoint; cần kiểm tra thêm vì checkpoint kèm trạng thái optimizer lớn hơn tệp trọng số. |

### 6.2. Ước lượng bộ nhớ và thời gian (chưa đo)

| Hạng mục | Cách ước lượng | Trạng thái |
|---|---|---|
| Bộ nhớ trạng thái huấn luyện, PhoBERT-base-v2 (135 triệu tham số) | Khoảng 16 byte mỗi tham số (trọng số, gradient và hai trạng thái AdamW, fp32), tức khoảng 2,2 GB chưa gồm activation | Ước tính số học, không phải số đo |
| Bộ nhớ trạng thái huấn luyện, XLM-R base | Tệp trọng số 1,12 GB (PMP-47); nếu fp32 thì khoảng 280 triệu tham số (suy ra, chưa kiểm chứng), tức khoảng 4,5 GB chưa gồm activation | Ước tính số học, không phải số đo |
| Thời gian huấn luyện | Chạy thử một epoch trên mẫu nhỏ, đo giây mỗi bước và RAM đỉnh, rồi nhân theo số epoch và quy mô dữ liệu | Chưa đo |
| Thời gian gán nhãn | Gán thử 10 hợp đồng, đo số giờ mỗi hợp đồng (PMP-47 mục 9.1) | Chưa đo |
| Suy luận nội bộ | Đo p50/p95 thời gian chờ queue và thời gian suy luận riêng, ở 1 và 5 job đồng thời, kèm RAM và CPU (SYS-04) | Chưa đo |

Chuẩn AI yêu cầu chốt ngân sách thời gian và phần cứng từ G0, nên các phép đo trên cần thực hiện trước khi Leader duyệt EXP-01.

### 6.3. Phương án phần cứng huấn luyện (Leader quyết định)

| Phương án | Mô tả | Điều kiện và rủi ro |
|---|---|---|
| P1 | Máy của nhóm có GPU rời (nếu có) | Chưa có thông tin về máy nào của nhóm có GPU rời; cần khảo sát |
| P2 | Hạ tầng GPU nội bộ (ví dụ phòng lab) do nhóm vận hành | Cần được phê duyệt; dữ liệu không rời hạ tầng nội bộ |
| P3 | CPU-only trên máy hiện có: giảm độ dài đầu vào và batch, đóng băng phần lớn encoder | Rủi ro thời gian; phần học bị thu hẹp nên cần chứng minh đóng góp qua ablation; cần đo |
| P4 | Google Colab, Kaggle và Cloud AI | Không thuộc môi trường được phép cho huấn luyện, suy luận, đánh giá mô hình hoặc xử lý tài liệu. Không có ngoại lệ chỉ vì dữ liệu công khai hay dữ liệu tổng hợp; phải dùng hạ tầng nội bộ do nhóm vận hành, theo LOCAL-01..03 |

**Cấu hình máy của Tuấn (người tiếp nhận):** ASUS Zenbook UX3402VA, Intel Core i5-13500H, RAM 16 GB LPDDR5, Intel Iris Xe Graphics tích hợp. Đây là cấu hình máy cá nhân được ghi nhận để tham khảo, chưa phải hạ tầng huấn luyện chính thức và chưa có benchmark. Iris Xe là GPU tích hợp, bộ nhớ đồ họa dùng chung không phải VRAM rời. Không kết luận thời gian huấn luyện hoặc khả năng fine-tune nếu chưa đo. Cấu hình máy của Phúc ở Mục 6.1 cũng chưa được xác nhận là hạ tầng dự án. Leader cần xác định máy/máy chủ nội bộ được phép sử dụng và phê duyệt kết quả benchmark.

Chưa cố định yêu cầu VRAM (ví dụ 16 GB) khi chưa có benchmark hoặc căn cứ kỹ thuật được phê duyệt.

### 6.4. Checkpoint, registry và khả năng tái lập

- Lưu checkpoint theo epoch; chọn checkpoint tốt nhất theo Validation, không theo Test.
- Mỗi checkpoint ghi SHA256 và đăng ký trong model registry cùng: backbone và phiên bản, tokenizer, schema version, hash dữ liệu và split, commit mã nguồn, seed, cấu hình, số tham số học.
- Không commit dữ liệu riêng hoặc trọng số lớn vào Git; lưu manifest và checksum.
- Tái lập bằng lệnh từ checkout sạch: script chuẩn bị dữ liệu, train, evaluate, serve; khóa phiên bản thư viện; ghi seed; notebook chỉ là tài liệu phụ (chuẩn AI mục 8).

### 6.5. Kiến trúc Local-Only (đề xuất)

Thiết kế dưới đây hướng tới LOCAL-01..03. Chưa hiện thực nên chưa có bằng chứng nghiệm thu; cần kiểm chứng ở G3–G4.

```
+-----------------------------------------------------------------------+
|                         ODOO 19 COMMUNITY ERP                         |
|  +---------------------+      +------------------------------------+  |
|  |  Sign Document UI   | ---> |  Queue (cron + bảng job hoặc OCA   |  |
|  +---------------------+      |  queue_job; chưa xác minh tương    |  |
|                               |  thích Odoo 19 Community)          |  |
|                               +------------------------------------+  |
+-----------------------------------------------------------------------+
                                                   | Enqueue (Async)
                                                   v
+-----------------------------------------------------------------------+
|                 LOCAL AI INFERENCE WORKER (nội bộ)                    |
|  1. Kiểm tra lại quyền và phiên bản nguồn; chốt input snapshot, hash  |
|  2. Nạp checkpoint đã đăng ký trong registry (PyTorch hoặc ONNX)      |
|  3. Chạy suy luận (trích xuất điều khoản / đối chiếu playbook)        |
|  4. Validator độc lập, calibration, abstain                           |
|  5. Trả kết quả proposed / abstained / failed kèm span và confidence  |
+-----------------------------------------------------------------------+
```

| Kiểm soát | Nội dung đề xuất (LOCAL-02) |
|---|---|
| Allowlist | Chỉ cho Odoo gọi worker và model server nội bộ theo service và port đã khai báo; kiểm tra cả URL và redirect; không nhận URL tùy ý từ màn hình settings |
| Deny-egress | Runtime và container train/evaluate chặn truy cập Internet, gồm DNS, IPv4, IPv6 và proxy ngoài; vẫn cho luồng nội bộ đã khai báo |
| Cấu hình | Tắt telemetry, cloud mode và plugin hoặc remote-code chưa review |
| Chuẩn bị model | Tải thư viện và trọng số ở bước chuẩn bị có kiểm soát (license, checksum); runtime không tự tải |
| Rò rỉ nội dung | Không gửi nội dung ra ngoài qua ảnh Markdown, link preview, OCR từ xa hay callback; coi tài liệu và prompt là dữ liệu không tin cậy |
| Registry | Ghi service, chủ vận hành, image và checksum model, mạng được phép |

Bằng chứng nghiệm thu LOCAL-03 (thuộc G3–G4): chạy toàn luồng khi Internet bị chặn; thử endpoint giả, IP ngoài và redirect nội bộ sang ngoài đều bị chặn; nhánh timeout, retry, lỗi không có cloud fallback; nộp cấu hình mạng, danh sách endpoint, dependency audit và log từ chối; log không chứa prompt hay tài liệu.

### 6.6. Vòng đời job, queue, retry, timeout và idempotency (đề xuất)

Vòng đời (SYS-01): `requested → queued → running → proposed / abstained / failed → accepted / rejected / expired`. Mỗi job lưu input snapshot và hash, phiên bản model, checkpoint, tokenizer và schema, người yêu cầu, quyền, cutoff, kết quả, nguồn, confidence và thời gian. Trạng thái đề xuất không thay trạng thái chứng từ gốc.

| Cơ chế | Đề xuất |
|---|---|
| Queue | Tác vụ AI-01 và AI-02 chạy bất đồng bộ; công cụ queue cụ thể chưa chốt (Mục 6.5) |
| Idempotency | Khóa gồm: mã chức năng, hash tài liệu, phiên bản playbook (AI-02), phiên bản model, phiên bản schema và cutoff. Yêu cầu trùng chỉ trả lại kết quả đã lưu nếu người yêu cầu vẫn có quyền và nguồn chưa đổi phiên bản |
| Timeout | Giá trị khởi điểm đề xuất 120 giây mỗi hợp đồng; chốt theo p95 đo thực tế, không áp một con số cho mọi lượt (SYS-04). Quá hạn thì job chuyển trạng thái failed kèm mã theo dõi |
| Retry | Tối đa 3 lần với lỗi tạm thời (exponential backoff), có khóa chống trùng; thất bại cả 3 lần thì đánh dấu failed |
| Quyền và đồng thời | Kiểm tra quyền khi tạo job, khi chạy và trước khi trả hoặc áp kết quả; đổi ACL hoặc phiên bản nguồn làm kết quả hết hiệu lực (expired); hai người chấp nhận cùng kết quả chỉ tạo một hiệu ứng nghiệp vụ (SYS-02) |
| Cách ly lỗi | Khi AI lỗi, timeout hoặc abstain, luồng xem và ký gốc của Odoo vẫn dùng được (SIG-G0-BRR-45) |
| Con người duyệt | Hiển thị dữ liệu gốc, gợi ý, nguồn, confidence và thông tin thiếu; chấp nhận hoặc từ chối kèm lý do; AI không tự ký, tự thêm người ký hay tự từ chối hợp đồng (SYS-03, BRR-40) |
| Kiểm tra vận hành tối thiểu | 1 và 5 job đồng thời; model down hoặc timeout; worker restart giữa chừng; OOM có kiểm soát; rollback checkpoint; phát hiện drift cơ bản (SYS-04) |

---

## 7. Tổng hợp Khoảng thiếu, Điều kiện Chưa đáp ứng, Rủi ro và Đối chiếu Điều kiện G0

### 7.1. Nguồn dữ liệu đã khảo sát (tóm tắt từ PMP-47 và PMP-48)

| Chức năng | Nguồn | Nội dung | Mức phù hợp | Trạng thái |
|---|---|---|---|---|
| AI-01 | CUAD v1 | 510 hợp đồng tiếng Anh, hơn 13.000 nhãn, CC BY 4.0 | Một phần: không phải tiếng Việt, schema khác | Đã kiểm chứng |
| AI-01 | VLSP 2016/2018, VLQA | NER và hỏi đáp pháp luật tiếng Việt, không phải hợp đồng | Thấp | Mô tả đã kiểm chứng; số lượng và giấy phép chưa |
| AI-02 | [ContractNLI – Stanford NLP](https://stanfordnlp.github.io/contract-nli/) | 607 NDA và 17 giả thuyết; NLI ba lớp (Entailment, Contradiction, NotMentioned) | Một phần: tiếng Anh; không thay thế dữ liệu tiếng Việt hoặc taxonomy lớp nghiệp vụ dự án | Đã đối chiếu trang chính thức; quyền sử dụng phải kiểm tra trong manifest trước khi dùng |
| AI-02 | [MAUD v1 – The Atticus Project](https://www.atticusprojectai.org/maud/) · [Zenodo](https://zenodo.org/records/7500064) | 152 hợp đồng M&A và hơn 47.000 nhãn | Một phần: tiếng Anh; tác vụ reading comprehension khác taxonomy của Odoo | Đã đối chiếu nguồn chính thức; quyền sử dụng phải kiểm tra trong manifest trước khi dùng |
| Cả hai | Hợp đồng và playbook tiếng Việt của nhóm | 0 mẫu đã xác minh trong phạm vi khảo sát | Phù hợp nhất nếu có quyền sử dụng | Chưa có nguồn đủ điều kiện được xác minh tại thời điểm cập nhật |
| Cả hai | Dữ liệu tổng hợp | Tùy nhóm | Chỉ bổ sung Train và stress test, không làm test chính | Ràng buộc DATA-01 |

Khảo sát không chứng minh các nguồn khác không tồn tại.

### 7.2. Khoảng thiếu so với chỉ tiêu sàn

| Hạng mục | Chỉ tiêu sàn | Hiện có đã xác minh (tiếng Việt, hợp pháp, có nhãn) | Khoảng thiếu |
|---|---|---|---|
| Dữ liệu AI-01 | 500 tài liệu độc lập, 20 biến thể, 100 test gồm 5 biến thể chưa thấy | 0 | 500 tài liệu |
| Dữ liệu AI-02 | 2.000 đối tượng độc lập; ≥100 mẫu/lớp nghiệp vụ và ≥30 mẫu/lớp trong Test | Chưa có bộ dữ liệu đủ điều kiện được xác minh | Chưa xác định được khoảng thiếu theo lớp khi taxonomy/đơn vị đếm chưa được duyệt |
| Playbook có phiên bản đã duyệt | Số lượng theo phạm vi được duyệt (không mặc định 3) | 0 | Chưa xác định |
| Manifest, giấy phép, consent | Có, theo DATA-01 | Chưa có | Toàn bộ |
| Hướng dẫn gán nhãn và agreement | Có, theo DATA-02 | Chưa có | Toàn bộ |
| Phần cứng huấn luyện chính thức | Chưa cố định, chờ benchmark | Chưa chốt | Chưa xác định |
| Checkpoint, baseline, ablation | Có (RQ-02, RQ-06) | Chưa triển khai | Toàn bộ |
| 30 ca tích hợp, 20 lỗi phân tích | Mỗi chức năng | 0 | Thuộc G3–G4 |

### 7.3. Điều kiện chưa đáp ứng và phương án xử lý

| ID | Điều kiện chưa đáp ứng | Chức năng | Phương án xử lý đề xuất | Người quyết định | Liên kết |
|---|---|---|---|---|---|
| C-01 | Dữ liệu tiếng Việt có nhãn, đủ quy mô | AI-01, AI-02 | (A) Thu thập từ nguồn có giấy phép hoặc consent và tự gán nhãn. (B) Dùng dữ liệu tiếng Anh nếu được duyệt đổi ngôn ngữ mục tiêu trước khi huấn luyện. (C) Kết hợp A và B với vai trò từng nguồn tách rõ. (D) Điều chỉnh ngưỡng hoặc phạm vi bằng tiêu chí thay thế được duyệt trước khi huấn luyện | Leader, chủ nhiệm | PEN-13, PEN-14, PEN-16 |
| C-02 | Loại hợp đồng/schema AI-01 cần xác nhận phạm vi áp dụng và quyền dữ liệu | AI-01 | Dùng DEC-12 như baseline PoC; ghi nhận rõ phần chưa có xác nhận bên ngoài và xin xác nhận theo thẩm quyền trước khi huấn luyện | Chủ nghiệp vụ/Leader | DEC-12 |
| C-03 | Playbook có phiên bản, người phê duyệt và danh sách điều kiện kiểm tra | AI-02 | Dùng DEC-13 làm baseline PoC; xác định playbook cụ thể, người phê duyệt và phiên bản được phép trước khi tạo dữ liệu/huấn luyện | Người phê duyệt playbook | DEC-13, PEN-14 |
| C-04 | Manifest, giấy phép hoặc consent, checksum | AI-01, AI-02 | Lập manifest theo DATA-01 cho từng nguồn; ẩn danh hóa dữ liệu cá nhân; không đưa dữ liệu hạn chế lên repo hay dịch vụ ngoài | Nhóm dữ liệu | DEC-12, DEC-13 |
| C-05 | Hướng dẫn gán nhãn, nhân sự gán nhãn, agreement | AI-01, AI-02 | Chốt hướng dẫn, nhân sự và hai người gán độc lập tối thiểu 20%; ngưỡng Kappa nếu dùng cần được duyệt | Leader | DATA-02 |
| C-06 | Phần cứng huấn luyện chính thức chưa chốt, chưa benchmark | AI-01, AI-02 | Đo theo Mục 6.2 rồi chọn phương án ở Mục 6.3 | Leader | PEN-15 |
| C-07 | Protocol và ngưỡng chưa được duyệt | AI-01, AI-02 | Leader duyệt Mục 4 và 5, khóa ngưỡng trước khi huấn luyện; tiêu chí thay thế nếu baseline gần trần | Leader, chủ nhiệm | PEN-15 |
| C-08 | Giấy phép và điều kiện sử dụng của backbone, tokenizer, trọng số và thư viện phụ thuộc chưa được kiểm kê đầy đủ trong manifest | AI-01, AI-02 | Kiểm tra đúng model card, repository và license file của từng phiên bản trước khi tải/dùng; lưu URL, phiên bản, license và checksum. Không mặc định PhoBERT có AGPL-3.0 hoặc XLM-R có thể dùng mà không kiểm tra điều kiện phân phối | Leader/nhóm kỹ thuật | DATA-01; PMP-47 rủi ro license |
| C-09 | Hạ tầng Local-only chưa hiện thực | AI-01, AI-02 | Hiện thực allowlist, deny-egress, registry và bằng chứng LOCAL-03 ở G3 | Nhóm kỹ thuật | G3–G4 |
| C-10 | Model, baseline, ablation, 30 ca, 20 lỗi | AI-01, AI-02 | Thực hiện ở G1–G4 sau khi có dữ liệu | Nhóm kỹ thuật | G1–G4 |
| C-11 | Thẩm quyền phê duyệt chính sách | AI-01, AI-02 | Xác định cá nhân hoặc đơn vị chịu trách nhiệm | Leader | PEN-16 |
| C-12 | Trạng thái xác nhận bên ngoài và PEN Deferred của PMP-56 | AI-01, AI-02 | Duy trì phân biệt 13/13 Adopted for PoC với 0/13 có bằng chứng xác nhận bên ngoài; theo dõi PEN-13/14/15 ở trạng thái Deferred, không tự chuyển Confirmed | Leader/reviewer | PMP-56 đã merge qua PR #20 |

### 7.4. Rủi ro

| ID | Rủi ro | Chức năng | Mức (đánh giá) | Biện pháp |
|---|---|---|---|---|
| R-01 | Không có bộ dữ liệu tiếng Việt có nhãn | AI-01, AI-02 | Cao | Báo cáo trung thực; chọn phương án C-01 qua G0 |
| R-02 | Thiếu giấy phép hoặc consent | AI-01, AI-02 | Cao | Chỉ dùng nguồn có manifest; không đưa dữ liệu lên dịch vụ ngoài |
| R-03 | Số mẫu độc lập thấp, nhiều bản cùng khuôn mẫu | AI-01, AI-02 | Trung bình | Đếm theo tài liệu gốc hoặc hợp đồng nguồn, không đếm số trường hay số cặp sinh ra |
| R-04 | Nhãn chủ quan, bất đồng cao (đặc biệt `insufficient-context`) | AI-02 | Cao | Hướng dẫn nhãn rõ, hai người gán độc lập tối thiểu 20%, quy trình phân xử |
| R-05 | Nhãn hiếm: test không đủ 30 mẫu mỗi nhãn | AI-02 | Trung bình | Kiểm tra phân bố nhãn khi thu thập (Mục 5.1) |
| R-06 | Rò rỉ giữa Train và Test | AI-01, AI-02 | Trung bình | Chia theo nhóm nguồn, audit hash, khóa Test |
| R-07 | Dữ liệu tổng hợp bị dùng làm test chính | AI-01, AI-02 | Trung bình | Giới hạn ở Train và stress test (DATA-01) |
| R-08 | Phần cứng không có GPU rời, chưa benchmark | AI-01, AI-02 | Cao | Đo thử (Mục 6.2); chọn phương án (Mục 6.3) |
| R-09 | Giấy phép backbone không tương thích | AI-01, AI-02 | Trung bình | Leader xác nhận trước khi chọn |
| R-10 | Không đạt ngưỡng Macro-F1 | AI-01, AI-02 | Chưa đánh giá được | Chốt tiêu chí thay thế tại G0 trước khi huấn luyện |
| R-11 | Chưa có bằng chứng xác nhận bên ngoài cho 13/13 quyết định; 3 PEN vẫn Deferred | AI-01, AI-02 | Cao | Phân biệt baseline Adopted for PoC với xác nhận bên ngoài; không tự chuyển PEN Deferred sang Confirmed |
| R-12 | Dữ liệu hợp đồng chứa thông tin cá nhân hoặc mật | AI-01, AI-02 | Cao | Ẩn danh hóa, xử lý nội bộ, không đưa lên repo công khai |
| R-13 | Thiếu thời gian gán nhãn và huấn luyện so với lịch sprint | AI-01, AI-02 | Cao | Đo gán thử và chạy thử; điều chỉnh phạm vi qua G0 |

### 7.5. Đối chiếu điều kiện G0 theo chuẩn AI (mục 8)

| Bằng chứng G0 | AI-01 | AI-02 | Đánh giá |
|---|---|---|---|
| FR, MF, RQ | Đã đối chiếu RQ-01..10 (Mục 3.1) | Đã đối chiếu RQ-01..10 (Mục 3.2) | Đạt ở mức đối chiếu |
| Nguồn cụ thể | CUAD (một phần) | ContractNLI, MAUD (một phần) | Một phần |
| Chính sách chưa chốt | DEC-12 Adopted for PoC; PEN-13/14/15 Deferred hoặc các điều kiện liên quan chưa có bằng chứng hoàn tất | DEC-13 Adopted for PoC; cần xác minh playbook/điều kiện áp dụng và theo dõi PEN Deferred liên quan | Chưa đạt |
| Data feasibility | 0/500 tài liệu tiếng Việt có nhãn, quyền sử dụng và manifest đã xác minh | Chưa có bằng chứng về 2.000 đối tượng độc lập; chưa xác minh taxonomy/phân bố lớp | Chưa đạt |
| Protocol | Mục 4 (đề xuất) | Mục 5 (đề xuất) | Chưa được duyệt |
| Ngưỡng và phần cứng được Leader hoặc chủ nhiệm duyệt | Chưa | Chưa | Chưa đạt |

---

## 8. Đề xuất Kết luận Go/No-Go/Pending tại Cổng G0

Các kết luận dưới đây là đề xuất của PMP-49 dựa trên bằng chứng hiện có; không thay thế quyết định phê duyệt của Leader hoặc chủ nhiệm dự án.

### 8.1. SIG-AI-01 – Trích điều khoản và thông tin quan trọng trước ký

**Kết luận theo PMP-56: CONDITIONAL GO cho thiết kế và chuẩn bị dữ liệu; NO-GO cho huấn luyện tại thời điểm hiện tại. Gate G0 chưa Passed.**

Căn cứ: chưa có nguồn dữ liệu hợp đồng tiếng Việt có nhãn, đủ số lượng và có giấy phép (0 trên 500 tài liệu); nguồn công khai duy nhất phù hợp loại tác vụ là CUAD là nguồn tham khảo tiếng Anh, không thay thế dữ liệu tiếng Việt; DEC-12 được Adopted for PoC nhưng chưa có bằng chứng xác nhận bên ngoài và dữ liệu/quyền sử dụng vẫn cần được kiểm chứng; phần cứng huấn luyện chưa chốt và chưa đo; protocol và ngưỡng chưa được duyệt. Theo SIG-G0-BRR-44, thiếu dữ liệu đủ điều kiện thì dừng G0, không dựng test ngẫu nhiên để đạt số lượng.

Điều kiện chuyển sang Go: (1) người có thẩm quyền chốt phương án dữ liệu và ngôn ngữ (C-01); (2) có manifest dữ liệu với giấy phép hoặc consent; (3) schema được duyệt và hướng dẫn gán nhãn được chốt; (4) đo thực tế thời gian và bộ nhớ huấn luyện và chốt máy huấn luyện; (5) protocol và ngưỡng được khóa tại G0.

Đề xuất chuyển sang No-Go hoặc điều chỉnh phạm vi qua G0 nếu Leader xác nhận không thể cung cấp dữ liệu đủ điều kiện, hoặc không chốt được phương án dữ liệu và phần cứng trước mốc do Leader đặt.

### 8.2. SIG-AI-02 – Đánh dấu sai khác điều khoản so với playbook đã duyệt

**Kết luận theo baseline PMP-56: CONDITIONAL GO cho thiết kế và chuẩn bị dữ liệu; NO-GO cho huấn luyện tại thời điểm hiện tại. Gate G0 chưa Passed.**

Căn cứ: chưa có bằng chứng về 2.000 đối tượng độc lập tiếng Việt có nhãn; chưa có bảng phân bố ≥100 mẫu cho mỗi lớp nghiệp vụ và ≥30 mẫu cho mỗi lớp trong Test; chưa xác nhận quy tắc đếm độc lập và taxonomy lớp nghiệp vụ; chưa có playbook tiếng Việt có phiên bản và người phê duyệt được xác nhận; ContractNLI và MAUD là nguồn tiếng Anh với bài toán/nhãn khác, chỉ tham khảo phương pháp; nhãn chủ quan cần quy trình gán nhãn kép theo DATA-02; phần cứng và protocol chưa được benchmark/phê duyệt. Mức rủi ro dữ liệu của AI-02 cao hơn AI-01 vì ngoài hợp đồng còn cần playbook đã duyệt.

Điều kiện chuyển sang Go: (1) chốt nguồn playbook, người phê duyệt và danh sách điều kiện kiểm tra; (2) chốt phương án dữ liệu và có manifest; (3) hoàn thiện hướng dẫn gán nhãn và quy trình gán nhãn độc lập; (4) chốt phần cứng sau khi đo; (5) protocol và ngưỡng được khóa tại G0.

Đề xuất chuyển sang No-Go hoặc điều chỉnh phạm vi qua G0 theo cùng điều kiện như AI-01.

### 8.3. Tóm tắt

| Chức năng | Đề xuất | Lý do chính | Cần quyết định |
|---|---|---|---|
| SIG-AI-01 | Conditional Go cho thiết kế/chuẩn bị dữ liệu; No-Go cho huấn luyện | Chưa có dữ liệu đủ điều kiện; tiếp tục giải quyết điều kiện dữ liệu, quyền và hardware | Leader, chủ nghiệp vụ |
| SIG-AI-02 | Conditional Go cho thiết kế/chuẩn bị dữ liệu; No-Go cho huấn luyện | Chưa chứng minh DATA-04; chưa có playbook/dataset đủ điều kiện | Leader, người phê duyệt playbook |

### 8.4. Điều kiện chung để xem xét chuyển sang G1 và G2

1. Phương án dữ liệu, ngôn ngữ và loại hợp đồng được người có thẩm quyền xác nhận bằng văn bản trước khi huấn luyện (DEC-12, DEC-13).
2. Dữ liệu và nhãn có manifest, checksum, split IDs, audit rò rỉ và agreement (G1).
3. Phần cứng huấn luyện được chọn dựa trên benchmark, tuân thủ LOCAL-01.
4. Protocol EXP-01 và ngưỡng được Leader duyệt và khóa trước khi huấn luyện.

---

## 9. Bàn giao Mã nguồn, Git Branch, Commit và Truy vết Jira (PMP-49)

| Thành phần | Thông tin |
|---|---|
| Mã nhiệm vụ Jira | PMP-49 |
| Tệp bàn giao | `docs/individual/phuc/PMP-49-AI-Feasibility-Synthesis.md` |
| Branch | `PMP-49-AI-Feasibility-Update-Tuan` |
| Commit đưa bản gốc sang branch | `7f7bae6ab650a318927422c95746492e3d804d88` |
| Commit cập nhật nội dung v0.2 (bản mới nhất) | `91308123d40709c18e232fb18a7e4dda431c5c84` |
| Pull Request | Chưa tạo; chờ tách phạm vi khỏi PR #34 và #36 |
| Liên kết Jira | Chưa cập nhật PR mới; Jira PMP-49 đang In Progress |
| Reviewer | Trần Đình Thành |

Không sử dụng tên branch, mã commit hoặc liên kết PR chưa được xác minh. Chỉ chuyển Jira sang Done sau khi reviewer kiểm tra và xác nhận.

---

## 10. Đồng bộ đầu vào PMP-47, PMP-48 và PMP-56

Mục này ghi nhận trạng thái tài liệu nguồn tại ngày cập nhật PMP-49. Nội dung nguồn được dùng đúng phiên bản; không mô tả nhận xét cũ đã xử lý như lỗi còn tồn tại.

| Tài liệu nguồn | Phiên bản/căn cứ hiện hành | Nội dung PMP-49 cần kế thừa | Trạng thái và giới hạn |
|---|---|---|---|
| PMP-47 – SIG-AI-01 | v0.8; PR #47 đã merge vào main ngày 31/12/2026 | Dùng làm đầu vào cho protocol AI-01, nguồn dữ liệu, phần cứng và đánh giá khả thi | Chưa coi là nghiệm thu/merge nếu chưa có xác nhận tương ứng; cập nhật lại khi phiên bản nguồn thay đổi |
| PMP-48 – SIG-AI-02 | v0.4 Draft for Review; PR #32 đã merge ngày 31/12/2026 vào nhánh base `PMP-48-AI02-Feasibility` | Kế thừa định nghĩa đối tượng độc lập, phân biệt lớp nghiệp vụ với nhãn đầu ra, DATA-04, Group Splitting, gán nhãn kép và Local-only | Không ghi PR #32 là merge vào `main`; trạng thái merge được xác định theo base branch của PR |
| PMP-56 – Business Policy G0 | Baseline đã merge vào `main` qua PR #20 ngày 30/12/2026 | 13/13 quyết định Adopted for PoC; 0/13 có bằng chứng xác nhận bên ngoài; 13 PEN Resolved và 3 PEN Deferred (PEN-13/14/15) | Adopted for PoC không đồng nghĩa phê duyệt sản xuất hoặc xác nhận bên ngoài; Gate G0 chưa Passed |

### 10.1. Các điểm đồng bộ bắt buộc từ PMP-48 v0.4

1. **Đơn vị DATA-04:** Tối thiểu 2.000 đối tượng độc lập. Không tính nhiều cặp Clause–Policy sinh từ cùng hợp đồng/nguồn thành nhiều đối tượng độc lập một cách mặc định.
2. **Phân bố:** Theo dõi riêng tối thiểu 100 mẫu mỗi lớp nghiệp vụ và 30 mẫu mỗi lớp nghiệp vụ trong Test. Bốn nhãn đầu ra AI-02 không mặc nhiên là lớp nghiệp vụ.
3. **Gán nhãn chủ quan:** Tối thiểu 20% mẫu kiểm thử thuộc phạm vi nhãn chủ quan phải được hai người gán nhãn độc lập theo DATA-02; tập Test và tỷ lệ mẫu được chọn cần được reviewer/người đánh giá xác nhận.
4. **Split:** 70/15/15 là phương án nhóm đề xuất, không phải tỷ lệ bắt buộc do PMP-56 quy định. Group Splitting phải giữ các mẫu cùng nguồn trong cùng một tập và kiểm tra lại số lượng theo lớp sau split.
5. **Baseline/Ablation:** Baseline 2 và Ablation 1 phải được mô tả theo cấu hình thực tế, bảo đảm không trùng lặp; chỉ ghi nhận một ablation riêng khi thành phần bị loại bỏ khác rõ ràng so với đối chứng.
6. **Local-only:** Huấn luyện, suy luận, đánh giá mô hình và xử lý tài liệu phải trên hạ tầng nội bộ được xác định; không sử dụng API AI bên thứ ba, Google Colab, Kaggle hoặc Cloud AI cho các hoạt động này. Chưa có bằng chứng triển khai allowlist/deny-egress tại thời điểm G0.

### 10.2. Nguyên tắc cập nhật liên tài liệu

- Khi PMP-47 hoặc PMP-48 có phiên bản mới, đối chiếu lại phiên bản, trạng thái PR/nhánh đích và nội dung thay đổi trước khi sửa PMP-49.
- Không ghi nhận tài liệu nguồn đã nghiệm thu chỉ dựa trên việc có PR hoặc có commit; phải căn cứ trạng thái review/merge thực tế.
- Các kết luận về dữ liệu, phần cứng, protocol và G0 trong PMP-49 phải giữ nguyên mức độ bằng chứng của tài liệu nguồn; không nâng đề xuất thành quyết định đã phê duyệt.
- Không yêu cầu viết lại toàn bộ báo cáo khi chỉ có thay đổi cục bộ ở tài liệu nguồn; cập nhật đúng mục bị ảnh hưởng và ghi Change Log.

---

## 11. Checklist nghiệm thu tài liệu

- [x] Đối chiếu 20 yêu cầu AI-01 và AI-02 (Mục 3).
- [x] Experiment Protocol riêng cho từng chức năng (Mục 4, 5).
- [x] Bảng đánh giá tài nguyên và rủi ro (Mục 6, 7.4).
- [x] Phương án tích hợp và triển khai Local-only (Mục 6.5, 6.6).
- [x] Danh sách điều kiện chưa đáp ứng và phương án xử lý (Mục 7.3).
- [x] Bảng đối chiếu điều kiện G0 (Mục 7.5).
- [x] Đề xuất Go/No-Go/Pending cho từng chức năng (Mục 8).
- [ ] Reviewer kiểm tra và xác nhận.
- [x] Branch riêng đã tạo và file gốc đã được đưa sang branch cập nhật (Mục 9).
- [x] Bản cập nhật v0.2 đã commit trên branch riêng.
- [ ] Tách phạm vi PR #34/#36 và mở PR review riêng cho PMP-49.
- [ ] Liên kết Pull Request vào Jira PMP-49.

Hoàn thành checklist tài liệu không đồng nghĩa Gate G0 đã Passed, dữ liệu đã đạt DATA-04 hoặc các quyết định đã có xác nhận bên ngoài.

---

## 12. Change Log

| Phiên bản | Ngày | Người thực hiện | Nội dung | Trạng thái |
|---|---|---|---|---|
| v0.1 | 22/12/2026 | Nguyễn Huỳnh Thiên Phúc | Khởi tạo báo cáo tổng hợp khả thi G0 cho AI-01 và AI-02; xây dựng protocol, tài nguyên, Local-only, rủi ro và điều kiện chưa đáp ứng. | Draft |
| v0.2 | 31/12/2026 | Nguyễn Quốc Tuấn – tiếp nhận cập nhật | Đồng bộ PMP-56 đã merge; cập nhật trạng thái quyết định/PEN và kết luận Conditional Go cho thiết kế, No-Go cho huấn luyện; làm rõ DATA-02, DATA-04 và lớp nghiệp vụ AI-02; cập nhật nguồn ContractNLI/MAUD, Local-only, phần cứng và truy vết branch. Giữ ghi nhận tác giả bản gốc của Phúc. | Draft for Review |\n| v0.3 | 01/01/2027 | Nguyễn Quốc Tuấn – cập nhật theo feedback review | Làm rõ 2.000 đối tượng độc lập không đồng nghĩa 2.000 cặp Clause–Policy; sửa cách tính mục tiêu 70/15/15 theo đối tượng độc lập, bổ sung kiểm tra DATA-04 sau Group Splitting; thay Mục 10 bằng trạng thái và các điểm kế thừa chính xác từ PMP-47 v0.8 đã merge main, PMP-48 v0.4 đã merge vào nhánh base, và PMP-56, ghi rõ PR #32 merge vào nhánh base chứ không khẳng định merge vào main. | Draft for Review |
