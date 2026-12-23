# PMP-48 – Khảo sát nguồn dữ liệu và đánh giá tính khả thi tại G0 của SIG-AI-02

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Phân hệ | Sign (Ký tên) |
| Mã nhiệm vụ | PMP-48 |
| Sprint | Sprint 2 |
| Chức năng đánh giá | SIG-AI-02 – Đánh dấu sai khác điều khoản so với playbook đã duyệt |
| Liên quan | SIG-FR-07, SIG-MF-07, SIG-AC-07, SIG-AI-02-RQ-01 đến RQ-10 |
| Người thực hiện | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Trần Đình Thành |
| Hạn theo kế hoạch | 20/12/2026 |
| Ngày khảo sát | 21/12/2026 |
| Phiên bản | v0.1 |
| Trạng thái | Draft |
| Gate | G0 – Pending |
| Phụ thuộc | PMP-38 (đặc tả AI-02), PMP-56 (chính sách G0); là đầu vào cho PMP-49 |

> **Quy ước trạng thái nguồn tin trong tài liệu này:** *Đã kiểm chứng*: Thông tin đọc trực tiếp từ tài liệu/trang nguồn công khai tại ngày khảo sát. *Chưa kiểm chứng*: Chưa xác minh được trên trang gốc. *Cần nhóm/Leader xác nhận*: Nội dung phụ thuộc vào quyết định chính thức từ Leader hoặc chủ nhiệm dự án. Tài liệu tập trung đánh giá tính khả thi tại Cổng G0, chưa chứa số liệu đo lường thực nghiệm model.

---

## 2. Mục tiêu, Phạm vi và Nguyên tắc đánh giá G0

### 2.1. Mục tiêu

Tài liệu này thực hiện đánh giá tính khả thi tại Cổng G0 của chức năng **SIG-AI-02** (Đánh dấu sai khác điều khoản hợp đồng so với playbook đã được phê duyệt). Báo cáo tiến hành khảo sát các nguồn dữ liệu hợp đồng và playbook hiện có, đối chiếu với toàn bộ 10 yêu cầu kỹ thuật **SIG-AI-02-RQ-01 đến RQ-10**, bộ yêu cầu chức năng **SIG-FR-07**, luồng chính **SIG-MF-07** và tiêu chí chấp nhận **SIG-AC-07**. Trên cơ sở đó, xây dựng phương án gán nhãn 4 lớp, quy trình kiểm soát chất lượng nhãn chủ quan, phương pháp chia dữ liệu chống rò rỉ, đề xuất kiến trúc model tự fine-tune (NLI / Clause–Policy Pair Classifier), hệ thống baseline, ablation, protocol thực nghiệm ban đầu và đề xuất kết luận Go/No-Go tại G0.

### 2.2. Phạm vi thực hiện

| Nội dung | Trạng thái thực hiện | Ghi chú / Căn cứ |
|---|---|---|
| Đối chiếu chi tiết SIG-FR-07, SIG-MF-07, SIG-AC-07 và RQ-01..10 | Có thực hiện | Trực tiếp từ REQUIREMENTS.md và PMP-38 |
| Khảo sát nguồn hợp đồng, điều khoản, playbook, giấy phép sử dụng | Có thực hiện | Đánh giá các dataset công khai và nguồn nội bộ |
| Xác định đơn vị dữ liệu độc lập và phương pháp đếm mẫu | Có thực hiện | Xác định quy mô cặp Clause–Policy |
| Đánh giá khả năng đáp ứng 2.000 mẫu độc lập, ≥100 mẫu/lớp, ≥30 test/lớp | Có thực hiện | Đối chiếu quy mô sàn DATA-04 |
| Đề xuất phương án gán nhãn 4 lớp và quy trình gán nhãn độc lập 20% | Có thực hiện | Áp dụng quy định DATA-02 và SIG-AI-02-RQ-01 |
| Đề xuất phương án chia train/val/test 70/15/15 chống leakage | Có thực hiện | Áp dụng quy định DATA-03 Group Splitting |
| Xem xét các trường hợp dữ liệu thiếu, nhãn hiếm, OOD và shift | Có thực hiện | Phân tích ca khó theo SIG-AI-02-RQ-05 |
| Đề xuất kiến trúc model tự fine-tune, 2 baseline và 2 ablation | Có thực hiện | Tuân thủ quy định EXP-02, EXP-03 và RQ-02 |
| Đánh giá chỉ tiêu Macro-F1 ≥ 0,75, recall ≥ 0,60, ECE ≤ 0,10, delta ≥ 5% | Có thực hiện | Định hình khung đánh giá theo RQ-07 và EXP-04 |
| Đánh giá tài nguyên phần cứng, thời gian, vận hành offline | Có thực hiện | Tuân thủ SYS-01..04 và LOCAL-01..03 |
| Huấn luyện model thực tế, gán nhãn toàn bộ dữ liệu, đo F1 thực | Không thực hiện | Ngoài phạm vi G0 (thuộc giai đoạn G1–G2) |
| Đưa ra kết luận Go/No-Go chính thức cấp dự án | Không thực hiện | Đề xuất căn cứ cho PMP-49 do Leader phê duyệt |

### 2.3. Nguyên tắc đánh giá

1. **Tính trung thực và nguyên tắc Absolute Grounding**: Không tự bịa đặt số liệu dữ liệu, không tạo lập kết quả đo lường giả lập để vượt qua cổng kiểm tra.
2. **Minh bạch khoảng thiếu (Gap Analysis)**: Phân định rõ ràng giữa số lượng dữ liệu đã kiểm chứng thực tế và chỉ tiêu sàn thiết kế của đề bài.
3. **Tuân thủ quy trình dừng G0**: Nếu nguồn dữ liệu không đáp ứng quy mô tối thiểu hoặc chưa có giấy phép hợp pháp, bắt buộc ghi nhận trạng thái **Pending G0** hoặc **No-Go**, không tự ý hạ chỉ tiêu hoặc sử dụng dữ liệu không phù hợp để đối phó.

### 2.4. Ranh giới nghiệp vụ liên quan đến phát hành lời mời và xác minh người ký

Theo các quy tắc SIG-G0-BRR-07 đến SIG-G0-BRR-12 trong PMP-56, việc phát hành hồ sơ và lời mời ký phải tuân thủ điều kiện dữ liệu bắt buộc, quyền thao tác, phương thức xác minh, thời hạn lời mời, hiệu lực token và điều kiện cấp lại lời mời.

Các nội dung trên thuộc phạm vi nghiệp vụ phát hành lời mời và xác minh người ký (UR-02 / FR-02 / MF-02), không phải chức năng trực tiếp của SIG-AI-02.

Trong phạm vi PMP-48, AI-02 chỉ đánh giá mức độ phù hợp của điều khoản hợp đồng so với Playbook đã được phê duyệt. Kết quả AI chỉ mang tính chất đề xuất để người có thẩm quyền xem xét; không được dùng để tự cấp quyền ký, bỏ qua xác minh danh tính hoặc thay đổi người ký.

Các điều kiện phát hành hồ sơ, xác minh danh tính và quản lý lời mời phải tiếp tục được xử lý bởi luồng nghiệp vụ Sign tương ứng. Những chính sách chi tiết chưa được xác nhận tại G0 phải giữ trạng thái Pending, không tự giả định là đã được phê duyệt.

---

## 3. Tài liệu nguồn và Căn cứ chuẩn mực

Tài liệu được xây dựng dựa trên sự đối chiếu và tổng hợp từ các văn bản chuẩn mực của hệ thống:

| Mã nguồn | Tài liệu tham chiếu | Phạm vi và vai trò áp dụng |
|---|---|---|
| **SRC-01** | REQUIREMENTS.md – Odoo Sign, Mục 13.2 | Cung cấp 10 yêu cầu kỹ thuật chi tiết SIG-AI-02-RQ-01 đến RQ-10, các luồng SIG-MF-07 và tiêu chí SIG-AC-07. |
| **SRC-02** | AI_REQUIREMENTS_STANDARD.md | Cung cấp bộ chuẩn chung do sinh viên tự xây dựng: DATA-01..04 (dữ liệu & leakage), EXP-01..04 (protocol & baseline), ngưỡng Classification, SYS-01..05 và LOCAL-01..03. |
| **SRC-03** | PMP-38-SIG-UR-07.md | Đặc tả yêu cầu SIG-UR-07/SIG-FR-07: Định nghĩa 4 nhãn nghiệp vụ, các loại cảnh báo, sơ đồ Main Flow Diagram và ma trận truy vết. |
| **SRC-04** | PMP-40-Fit-Gap.md | Kết quả phân loại Fit-Gap Odoo Community 19.0: Đã xác nhận SIG-AI-02 thuộc loại Custom AI, chạy nội bộ không qua API ngoài. |
| **SRC-05** | PMP-56-Business-Policy-G0.md | Chính sách nghiệp vụ G0: Quản lý phiên bản playbook, quy định dừng G0 khi thiếu dữ liệu (SIG-G0-BRR-44). |
| **SRC-06** | Jira Task PMP-48 & PMP-47 | Thông tin mã nhiệm vụ, phạm vi bàn giao và cấu trúc báo cáo khảo sát feasibility chuẩn. |

---

## 4. Đối chiếu Chi tiết Yêu cầu SIG-AI-02 và Đánh giá Khả năng Đáp ứng

Dưới đây là bảng đối chiếu chi tiết giữa 10 yêu cầu kỹ thuật bắt buộc của chức năng SIG-AI-02 (theo SRC-01) với trạng thái đáp ứng thực tế tại thời điểm G0:

| Mã Yêu cầu | Nội dung Yêu cầu Bắt buộc (theo SRC-01) | Đánh giá Khả năng Đáp ứng tại G0 | Trạng thái G0 |
|---|---|---|---|
| **SIG-AI-02-RQ-01**<br>Dữ liệu và nhãn | **Input:** Clause hợp đồng và Playbook có phiên bản, loại hợp đồng, điều kiện do người có thẩm quyền xác nhận.<br>**Target:** 4 nhãn (`compliant`, `deviation`, `missing`, `insufficient-context`) kèm rationale/source span.<br>Chốt schema, cutoff, nguồn và quyền trong manifest. Không suy nhãn từ output model. | Đã đặc tả schema gồm 4 nhãn tại PMP-38. Tuy nhiên, trong phạm vi dữ liệu và tài liệu hiện được cung cấp, chưa có bộ dữ liệu hợp đồng tiếng Việt đã gán nhãn được xác minh là đáp ứng các quy tắc tại SIG-AI-02-RQ-01. Vì vậy, yêu cầu mới đáp ứng ở mức đặc tả schema, chưa đáp ứng ở mức dữ liệu thực tế. | Chưa đáp ứng |
| **SIG-AI-02-RQ-02**<br>Model phải tự học | Fine-tune Clause–Policy pair classifier/NLI, calibration và reject khi playbook không áp dụng.<br>Nộp mã train, loss, cấu hình, seed, artifact checksum và checkpoint/adapter thực sự thay đổi. | Đề xuất phương án fine-tune Cross-Encoder / NLI trên nền PhoBERT / XLM-RoBERTa (xem Mục 8). Chưa tiến hành huấn luyện. | Đề xuất |
| **SIG-AI-02-RQ-03**<br>Quy mô và split | **Quy mô sàn:** 2.000 đối tượng độc lập; phân bố lớp và test tối thiểu theo DATA-04.<br>Group theo đối tượng nguồn. Áp dụng DATA-01..04. Nếu chưa đủ dữ liệu phải dừng G0, không dựng test ngẫu nhiên. | Khảo sát ghi nhận **0 mẫu hợp đồng tiếng Việt có nhãn** hợp lệ. Vi phạm ngưỡng sàn 2.000 đối tượng. Bắt buộc dừng ở trạng thái Pending G0. | Chưa đáp ứng |
| **SIG-AI-02-RQ-04**<br>Output và giải thích | Danh sách điều kiện, predicted label, source clause span, playbook span, confidence.<br>Có input_snapshot, cutoff, model_version, source/schema version; trạng thái abstained khi không đủ chắc chắn. | Đã đặc tả cấu trúc dữ liệu đầu ra và cơ chế abstain tại PMP-38 (Mục 3.7 và 8.5). | Đã đặc tả |
| **SIG-AI-02-RQ-05**<br>Độ khó bắt buộc | Xử lý các ca khó: Phủ định kép; ngoại lệ trong phụ lục; điều khoản tương đương dùng từ khác; playbook hết hiệu lực; thiếu ngữ cảnh.<br>Xử lý ít nhất hai điều kiện khó cùng xuất hiện. | Đã lập danh sách cảnh báo (SIG-WRN-07-01 đến 06) trong PMP-38. Cần xây dựng tập test chứa các ca khó kết hợp. | Đã thiết kế |
| **SIG-AI-02-RQ-06**<br>So sánh công bằng | Tối thiểu **hai baseline** (Rule keyword và Frozen NLI/model nền) dùng cùng split/input/candidate pool.<br>Tối thiểu **hai ablation** theo EXP-03. |Đã đề xuất Baseline 1 (Keyword & Rule Engine) và Baseline 2 (Frozen Encoder + Trained Classification Head) tại Mục 8.2. Đề xuất Ablation 1 (Head-only), Ablation 2 (Without Calibration)
và Ablation 3 (Without Abstain) tại Mục 8.3. Các phương án hiện ở mức thiết kế, chưa triển khai thực nghiệm. | Đề xuất |
| **SIG-AI-02-RQ-07**<br>Chất lượng định lượng | Macro-F1 ≥ 0,75; recall từng lớp nghiệp vụ ≥ 0,60; cải thiện ≥ 5 điểm % so với baseline mạnh nhất.<br>ECE ≤ 0,10 nếu xuất xác suất. Nộp CI/slices. | Khung đánh giá và công thức đo lường đã được xác lập. Chưa có số liệu thực nghiệm. | Đã xác lập ngưỡng |
| **SIG-AI-02-RQ-08**<br>Gắn vào nghiệp vụ | Kích hoạt tại SIG-MF-01/03. Người review xem xét trước khi gửi/ký.<br>**Không tự từ chối hợp đồng hoặc đưa tư vấn pháp lý.** Giữ chứng từ gốc riêng biệt. | Đã đặc tả luồng kiểm tra 8 bước tại PMP-38, bảo đảm con người là tác nhân quyết định cuối cùng. | Đã đặc tả |
| **SIG-AI-02-RQ-09**<br>Chạy nội bộ & vận hành | Train/infer/evaluate bằng model tự vận hành; **không dùng API ngoài** thay phần học.<br>Job có idempotency, retry/timeout/failed state, model registry. Áp dụng SYS-01..04, LOCAL-01..03. | Đã phân tích kiến trúc chạy nền trên Odoo Queue Job nội bộ. Đảm bảo 100% air-gapped. | Đã thiết kế |
| **SIG-AI-02-RQ-10**<br>Bằng chứng nghiệm thu | Ít nhất 30 ca tích hợp theo SYS-05, ≥20 lỗi model được phân tích.<br>Dữ liệu test độc lập và tái lập từ checkout sạch. Ánh xạ SIG-FR-07 → SIG-MF-07 → SIG-AC-07. | Đã xác định yêu cầu tối thiểu 30 ca kiểm thử tích hợp và phân tích ít nhất 20 lỗi model theo SIG-AI-02-RQ-10. Tuy nhiên, các ca kiểm thử và phân tích lỗi thực tế chưa được triển khai tại G0, do chưa có model được huấn luyện và tập dữ liệu kiểm thử độc lập. Nội dung này được chuyển sang kế hoạch thực hiện tại các gate G3–G4, không được xem là bằng chứng đã hoàn thành. | Thuộc G3–G4 |

---

### 4.1. Đối chiếu SIG-FR-07, SIG-MF-07 và SIG-AC-07

* **SIG-FR-07 (Yêu cầu chức năng):** Hệ thống hỗ trợ phát hiện sai khác điều khoản bằng model tự huấn luyện, có nguồn truy vết và phân quyền. *Đánh giá khả thi:* Phần nghiệp vụ và giao diện review đã hoàn thành đặc tả (PMP-38). Phần model AI chưa đủ điều kiện triển khai do thiếu dữ liệu huấn luyện.
* **SIG-MF-07 (Luồng chính 8 bước):** Luồng nghiệp vụ từ chốt snapshot hợp đồng/playbook (S01), kiểm tra dữ liệu (S02), enqueue job (S03), worker chạy checkpoint NLI (S04), validate & abstain (S05), hiển thị cho người review (S06), xác nhận chấp nhận (S07), đến lưu quyết định & truy vết (S08). *Đánh giá khả thi:* Luồng nghiệp vụ trên Odoo 19 Community hoàn toàn khả thi về mặt kỹ thuật ERP.
* **SIG-AC-07 (Tiêu chí chấp nhận G0–G4):** Tiêu chí đòi hỏi đáp ứng đủ 10 RQ, đạt ngưỡng Macro-F1 ≥ 0,75, recall ≥ 0,60, ECE ≤ 0,10, hoàn thành 30 ca tích hợp và 20 bài phân tích lỗi. *Đánh giá khả thi:* Hiện tại chưa đạt do mới dừng ở giai đoạn khảo sát G0.

---

## 5. Khảo sát Nguồn Dữ liệu, Điều khoản & Playbook

### 5.1. Định nghĩa Đơn vị Dữ liệu Độc lập và Phương pháp Đếm Mẫu

Đối với bài toán đánh giá sai khác điều khoản hợp đồng so với playbook (SIG-AI-02), đơn vị dữ liệu được xác định là một đối tượng đánh giá giữa hợp đồng nguồn và một điều kiện kiểm tra cụ thể trong playbook.

- **Đơn vị mẫu cơ sở (Evaluation Instance):** Bao gồm Contract_ID, Playbook_ID, Playbook_Version, PolicyCondition_ID và Clause_ID (nếu tìm thấy điều khoản tương ứng).
- **Trường hợp có điều khoản:** Ghi nhận Clause_ID và nội dung điều khoản được đối chiếu với PolicyCondition.
- **Trường hợp thiếu điều khoản:** Clause_ID được để trống và ghi nhận nhãn `missing`, kèm bằng chứng cho thấy đã kiểm tra phạm vi hợp đồng và phụ lục liên quan.
- **Trường hợp không đủ ngữ cảnh:** Ghi nhận nhãn `insufficient-context` khi tài liệu hoặc thông tin cần thiết để đánh giá chưa đầy đủ.

**Quy định đếm mẫu độc lập:**

1. Mỗi đối tượng phải có thông tin định danh nguồn hợp đồng, phiên bản playbook và điều kiện kiểm tra để truy vết.
2. Nhiều cặp Clause–Policy được tạo từ cùng một hợp đồng hoặc cùng nguồn mẫu không mặc nhiên được xem là các đối tượng độc lập.
3. Các bản sao, thay đổi định dạng, paraphrase hoặc biến đổi văn bản từ cùng một hợp đồng gốc không được tính thành mẫu độc lập mới.
4. Việc xác định tính độc lập phải xét quan hệ giữa hợp đồng nguồn, mẫu văn bản, phiên bản playbook và điều kiện kiểm tra.
5. Danh sách đối tượng được tính vào quy mô dataset phải được lưu trong manifest, bao gồm mã định danh, nguồn, phiên bản, nhãn, quyền sử dụng và checksum.

Quy mô dữ liệu tối thiểu được đối chiếu theo DATA-04 và SIG-AI-02-RQ-03. Chỉ các đối tượng đáp ứng điều kiện độc lập, quyền sử dụng và chất lượng nhãn mới được tính vào quy mô hợp lệ.



### 5.2. Khảo sát các Bộ Dữ liệu Công khai và Nguồn Nội bộ

Khảo sát được thực hiện tại ngày 21/12/2026 đối với các nguồn dữ liệu công khai và nội bộ:

| STT | Tên Nguồn Dữ liệu | Nội dung & Ngôn ngữ | Quy mô & Cấu trúc | Giấy phép / Consent | Mức độ Phù hợp với SIG-AI-02 | Trạng thái Kiểm chứng |
|---|---|---|---|---|---|---|
| 1 | **ContractNLI**<br>(Koreeda & Manning, 2021) | Bài toán NLI trên hợp đồng thương mại (NDA).<br>*Ngôn ngữ:* Tiếng Anh. | 17 hợp đồng NDA, 442 câu điều kiện policy, 10.279 cặp gán nhãn (*Entailment, Contradiction, NotMentioned*). | CC BY 4.0 | **Một phần:** Đã có cấu trúc cặp Clause–Policy (NLI), tương đồng bài toán. Tuy nhiên, khác ngôn ngữ (Tiếng Anh) và schema nhãn chưa khớp 4 lớp của Odoo. | Đã kiểm chứng<br>(arXiv:2110.04177) |
| 2 | **MAUD**<br>(Atticus Project, 2023) | Đọc hiểu và phân tích điều khoản hợp đồng M&A.<br>*Ngôn ngữ:* Tiếng Anh. | 145 hợp đồng M&A, 14.000+ nhãn đối chiếu điều khoản. | CC BY 4.0 | **Một phần:** Giúp tham khảo thiết kế điều kiện kiểm tra hợp đồng M&A. Không phải tiếng Việt. | Đã kiểm chứng |
| 3 | **CUAD v1**<br>(Atticus Project, 2021) | Trích xuất 41 loại điều khoản hợp đồng.<br>*Ngôn ngữ:* Tiếng Anh. | 510 hợp đồng thương mại, 13.000+ span annotations. | CC BY 4.0 | **Thấp:** Chỉ trích xuất đơn lẻ (Extraction), không có thông tin đối chiếu với Playbook (NLI pair). | Đã kiểm chứng |
| 4 | **Bộ Hợp đồng & Playbook Tiếng Việt Nội bộ** | Hợp đồng Mua bán, Lao động, Dịch vụ tiếng Việt.<br>*Ngôn ngữ:* Tiếng Việt. | **0 mẫu hợp lệ** (Chưa có bộ dữ liệu nào được thu thập và gán nhãn chính thức). | Chưa có | **Rất cao (Mục tiêu):** Phù hợp 100% với yêu cầu nghiệp vụ hệ thống Odoo Sign. | Chưa có nguồn tại ngày 21/12/2026 |
| 5 | **Dữ liệu Hợp đồng Sinh tổng hợp (Synthetic Data)** | Hợp đồng và Playbook sinh tự động từ Template & LLM. | Không giới hạn. | Quyền nội bộ | **Rơi vào hạn chế DATA-01:** Chỉ dùng bổ sung Train/Stress test. **Không được dùng làm tập Test chính.** | Ghi nhận quy định |

### 5.3. Đối chiếu Chỉ tiêu Sàn và Đánh giá Khoảng thiếu (Gap Analysis)

Bảng dưới đây tổng hợp khoảng thiếu dữ liệu thực tế so với chỉ tiêu sàn bắt buộc của bộ chuẩn AI (DATA-04 và RQ-03):

| Chỉ tiêu Dữ liệu & Nhãn | Yêu cầu Sàn Bắt buộc (DATA-04 / RQ-03) | Số lượng Hiện có Đã xác minh (Tiếng Việt, Hợp pháp, Đã gán nhãn) | Khoảng thiếu Thực tế (Gap) | Đánh giá Khả thi tại G0 |
|---|---|---|---|---|
| **Tổng số đối tượng độc lập** | ≥ 2.000 cặp Clause–Policy | 0 cặp | ** thiếu 2.000 cặp** | **Chưa đáp ứng** |
| **Phân bố 4 nhãn nghiệp vụ** | Cần xác nhận quy định phân bố nhãn theo DATA-04 | 0 mẫu đã gán nhãn được xác minh | Chưa xác định được gap theo từng nhãn | Chưa đáp ứng |
| **Số lượng theo từng Business Class** | Theo định nghĩa và ngưỡng chính thức tại DATA-04 | Chưa có dữ liệu phân loại theo Business Class | Chưa xác định được gap theo từng class | Chưa đáp ứng |
| **Bộ Playbook có phiên bản đã duyệt** | Tối thiểu 3 loại hợp đồng có Playbook chuẩn (PMP-56) | 0 bộ đã duyệt | thiếu 3 bộ Playbook | Chưa đáp ứng |
| **Hồ sơ Manifest & Quyền dữ liệu** | Có Manifest đầy đủ Checksum, Consent (DATA-01) | Chưa có | Khuyết toàn bộ | Chưa đáp ứng |

> **Lưu ý:** Bốn nhãn `compliant`, `deviation`, `missing` và
> `insufficient-context` là các nhãn phân loại kết quả đánh giá.
> Không mặc định xem bốn nhãn này là các business class.
> Việc xác định business class và số lượng tối thiểu trên từng class
> cần tuân thủ định nghĩa chính thức tại DATA-04.

> **Kết luận khảo sát dữ liệu:** Do số mẫu hiện có bằng **0**, hệ thống vi phạm nghiêm trọng chỉ tiêu quy mô sàn DATA-04. Theo đúng quy định **SIG-G0-BRR-44** và **SIG-AI-02-RQ-03**, dự án **BẮT BUỘC BÁO CÁO TRẠNG THÁI PENDING G0 / NO-GO BAN ĐẦU VỀ DỮ LIỆU**, không được phép tự tạo dữ liệu giả lập hoặc dựng tập test ngẫu nhiên để đối phó nghiệm thu.

---

## 6. Phương án Gán Nhãn, Kiểm soát Chất lượng & Đánh giá Bất đồng

### 6.1. Phương án Gán nhãn 4 Lớp Nghiệp vụ (SIG-AI-02-RQ-01)

Nhãn ground truth phải do chuyên gia/nhân sự nghiệp vụ pháp lý gán trực tiếp, tuân thủ nguyên tắc tuyệt đối: **Không suy nhãn từ output của bất kỳ model AI nào**.

| Nhãn (Label) | Ý nghĩa Nghiệp vụ | Quy tắc Gán Nhãn Chi tiết | Ví dụ Minh họa |
|---|---|---|---|
| **`compliant`**<br>(Phù hợp) | Điều khoản hợp đồng đáp ứng đầy đủ điều kiện Playbook. | Tìm thấy $Clause_i$ tương ứng và nội dung thỏa mãn tất cả các tiêu chí trong $PolicyCondition_j$. | *Playbook:* Thời hạn thanh toán ≤ 30 ngày.<br>*Hợp đồng:* "Bên A thanh toán cho Bên B trong vòng 15 ngày kể từ ngày nhận hóa đơn." |
| **`deviation`**<br>(Sai khác) | Điều khoản hợp đồng có tồn tại nhưng vi phạm/khác biệt với Playbook. | Tìm thấy $Clause_i$ đối ứng nhưng thông số/nghĩa vụ trái ngược hoặc bất lợi so với $PolicyCondition_j$. | *Playbook:* Phạt vi phạm hợp đồng tối đa 8%.<br>*Hợp đồng:* "Mức phạt vi phạm hợp đồng là 12% tổng giá trị hợp đồng bị vi phạm." |
| **`missing`**<br>(Thiếu điều khoản) | Hợp đồng hoàn toàn không có điều khoản tương ứng với Playbook. | Duyệt toàn văn hợp đồng (bao gồm phụ lục) nhưng không có $Clause$ nào đề cập đến $PolicyCondition_j$. | *Playbook:* Bắt buộc có điều khoản Bảo mật thông tin (NDA).<br>*Hợp đồng:* Không có điều khoản nào đề cập đến bảo mật thông tin. |
| **`insufficient-context`**<br>(Không đủ ngữ cảnh) | Không đủ dữ kiện để kết luận Phù hợp hay Sai khác. | $Clause_i$ tham chiếu đến tài liệu ngoài không kèm theo, hoặc văn phong cực kỳ mơ hồ, mâu thuẫn. | *Playbook:* Áp dụng luật điều chỉnh là Pháp luật Việt Nam.<br>*Hợp đồng:* "Luật điều chỉnh theo Điều khoản chung công bố trên Website" (nhưng không đính kèm). |

### 6.2. Quy trình Kiểm tra Nhãn Chủ quan và Xử lý Bất đồng (DATA-02)

### 6.2. Quy trình Kiểm tra Nhãn Chủ quan và Xử lý Bất đồng (DATA-02)

Do việc đánh giá mức độ phù hợp hoặc sai khác giữa điều khoản hợp đồng và Playbook có thể phát sinh khác biệt trong cách diễn giải, dữ liệu cần được kiểm soát chất lượng thông qua quy trình gán nhãn và xử lý bất đồng.

Quy trình thực hiện gồm các bước:

1. **Phân chia mẫu gán nhãn:** Tối thiểu 20% tổng số mẫu được lựa chọn để hai người gán nhãn thực hiện độc lập. Với quy mô mục tiêu 2.000 cặp Clause–Policy, tỷ lệ này tương ứng ít nhất 400 mẫu. Các mẫu còn lại được thực hiện theo quy trình gán nhãn đã thống nhất.

2. **Đo lường độ đồng thuận:** Sử dụng Cohen’s Kappa để đánh giá mức độ đồng thuận giữa hai người gán nhãn trên nhóm mẫu được gán nhãn độc lập.

   \[
   \kappa = \frac{P_o-P_e}{1-P_e}
   \]

   Trong đó:
   - \(P_o\): tỷ lệ đồng thuận quan sát được.
   - \(P_e\): tỷ lệ đồng thuận dự kiến do ngẫu nhiên.

3. **Đánh giá chất lượng nhãn:** Ghi nhận kết quả Kappa cùng tỷ lệ đồng thuận và số lượng mẫu bất đồng. DATA-02 yêu cầu kiểm soát việc gán nhãn độc lập và xử lý bất đồng, nhưng không quy định ngưỡng Kappa bắt buộc là 0,70. Nếu nhóm đề xuất sử dụng ngưỡng này, cần ghi rõ đây là tiêu chí đề xuất và chờ xác nhận.

4. **Xử lý bất đồng:** Các mẫu có nhãn khác nhau giữa hai người gán nhãn được chuyển cho người có trách nhiệm chuyên môn xem xét, đối chiếu với Playbook và Labeling Guideline để thống nhất nhãn cuối cùng.

5. **Cập nhật hướng dẫn gán nhãn:** Những trường hợp gây tranh luận hoặc dễ nhầm lẫn phải được ghi nhận và bổ sung vào Labeling Guideline nhằm hạn chế bất đồng trong các đợt gán nhãn tiếp theo.

**Trạng thái tại G0:** Chưa có bộ dữ liệu tiếng Việt được xác nhận hoàn thành gán nhãn và kiểm tra đồng thuận. Kết quả Kappa thực tế sẽ được cập nhật sau khi có dữ liệu và thực hiện gán nhãn độc lập.

---

## 7. Phương án Chia Dữ liệu & Phòng chống Rò rỉ (DATA-03)
### 7.1. Nguyên tắc Chia Dữ liệu Theo Nhóm Nguồn (Group Splitting)

Để hạn chế hiện tượng rò rỉ dữ liệu (Data Leakage), các mẫu có nguồn gốc từ cùng một hợp đồng hoặc cùng một mẫu văn bản không được phân tán đồng thời vào tập Train, Validation và Test.

Quy trình chia dữ liệu đề xuất áp dụng Group Splitting theo các nguyên tắc:

- **Đơn vị chia (Group Key):** Sử dụng `Contract_ID` làm khóa nhóm chính. Trường hợp nhiều hợp đồng được tạo từ cùng một mẫu văn bản, cần xem xét `Template_ID` để tránh các mẫu gần giống nhau xuất hiện ở nhiều tập.
- **Tỷ lệ phân chia mục tiêu:** Train 70%, Validation 15%, Test 15%, theo DATA-03.
- **Nguyên tắc phân bổ:** Toàn bộ các cặp Clause–Policy thuộc cùng một nhóm nguồn phải nằm trong duy nhất một tập dữ liệu.
- **Kiểm tra phân bố lớp:** Sau khi chia, cần kiểm tra số lượng mẫu của từng lớp trong mỗi tập. Không được tự ý chia nhỏ một nhóm nguồn chỉ để đạt tỷ lệ hoặc số lượng mẫu mong muốn.
- **Trạng thái thực tế:** Các tỷ lệ và số lượng dưới đây là phương án thiết kế cho quy mô 2.000 mẫu, chưa phải kết quả chia dữ liệu thực tế vì bộ dữ liệu hiện chưa được xác nhận đầy đủ.

| Tập Dữ liệu | Tỷ lệ mục tiêu | Quy mô dự kiến nếu có 2.000 mẫu | Quy tắc phân bổ | Trạng thái |
|---|---:|---:|---|---|
| **TRAIN** | 70% | 1.400 cặp | Chứa các nhóm Contract_ID/Template_ID được phân vào tập huấn luyện. | Dự kiến |
| **VALIDATION** | 15% | 300 cặp | Chứa các nhóm nguồn riêng biệt, không trùng với Train và Test. | Dự kiến |
| **TEST** | 15% | 300 cặp | Chứa các nhóm nguồn riêng biệt; chỉ sử dụng để đánh giá cuối cùng sau khi khóa tập Test. | Dự kiến |

**Lưu ý:** Tỷ lệ 70/15/15 là tỷ lệ mục tiêu. Số lượng thực tế có thể chênh lệch do phải bảo toàn nhóm nguồn và kiểm soát phân bố lớp. Việc chia dữ liệu chỉ được thực hiện sau khi có dataset hợp lệ, manifest và thông tin nguồn dữ liệu được xác nhận.


### 7.2. Các Biện pháp Phòng chống Rò rỉ Dữ liệu Chi tiết (DATA-03 Checklist)

### 7.2. Các Biện pháp Phòng chống Rò rỉ Dữ liệu Chi tiết (DATA-03 Checklist)

Để bảo đảm kết quả đánh giá mô hình phản ánh đúng khả năng tổng quát hóa trên dữ liệu chưa từng được sử dụng trong huấn luyện, cần áp dụng các biện pháp kiểm soát rò rỉ dữ liệu sau:

1. **Thứ tự chia dữ liệu:** Thực hiện chia Train/Validation/Test trước khi áp dụng Augmentation, Oversampling hoặc Paraphrasing. Các thao tác học tham số tiền xử lý như Feature Normalization và xây dựng Vocabulary phải được fit trên tập Train, sau đó áp dụng cho Validation và Test mà không học lại từ hai tập này.

2. **Khử trùng lặp dữ liệu (Deduplication Audit):** Sử dụng MD5 hoặc SHA256 để phát hiện các tệp có nội dung giống hệt nhau. Các mẫu trùng lặp phải được loại bỏ hoặc gom vào cùng một nhóm trước khi chia dữ liệu. Hash chỉ phát hiện trùng lặp chính xác, không đủ để phát hiện các văn bản gần giống hoặc đã diễn đạt lại; cần kiểm tra bổ sung khi có điều kiện.

3. **Kiểm soát mốc thời gian (Cutoff Enforcement):** Chỉ sử dụng thông tin đã tồn tại tại thời điểm hệ thống thực hiện đánh giá. Không sử dụng dữ liệu được bổ sung sau thời điểm dự đoán hoặc phát hiện sai khác để tạo đặc trưng đầu vào.

4. **Khóa tập Test (Locked Test Set):** Sau khi hoàn tất chia dữ liệu, tập Test phải được giữ riêng và không sử dụng để huấn luyện, điều chỉnh siêu tham số, lựa chọn ngưỡng hoặc chọn checkpoint. Chỉ sử dụng tập Test trong bước đánh giá cuối cùng theo quy trình nghiệm thu đã thống nhất.

5. **Lưu vết quá trình chia dữ liệu:** Cần lưu manifest gồm mã mẫu, mã hợp đồng nguồn, nhóm dữ liệu, tập được phân bổ và phiên bản dữ liệu. Manifest giúp kiểm tra việc trùng nhóm giữa Train, Validation và Test.

**Trạng thái tại G0:** Các biện pháp trên là phương án kiểm soát đề xuất. Chưa có manifest và kết quả kiểm tra chia dữ liệu thực tế được xác nhận trong phạm vi khảo sát này.

---

## 8. Phương án Kiến trúc Model, Baseline, Ablation & Protocol Thực nghiệm

### 8.1. Khảo sát Phương án Model Tự Huấn luyện (Clause–Policy Pair Classifier / NLI)

Bài toán phát hiện sai khác giữa điều khoản hợp đồng và Playbook có thể được tiếp cận theo hướng phân loại cặp văn bản (Pair Classification), tham khảo phương pháp Natural Language Inference (NLI).

- **Input:** Cặp văn bản gồm điều khoản hợp đồng (Clause) và điều kiện chính sách tương ứng (Policy Condition).
- **Output:** Một trong bốn nhãn `compliant`, `deviation`, `missing`, `insufficient-context`, kèm điểm tin cậy (Confidence Score) để hỗ trợ người có thẩm quyền xem xét.

#### Đánh giá các Backbone Pretrained Candidate

| Pretrained Backbone | Ngôn ngữ và quy mô | Đặc điểm kỹ thuật | Ưu điểm và hạn chế đối với SIG-AI-02 | Trạng thái đánh giá |
|---|---|---|---|---|
| `vinai/phobert-base-v2` | Mô hình tiếng Việt, khoảng 135M tham số. | Kiến trúc dựa trên RoBERTa. Giới hạn độ dài đầu vào theo cấu hình mô hình. Giấy phép AGPL-3.0. | **Ưu điểm:** Được tiền huấn luyện chuyên biệt cho tiếng Việt. **Hạn chế:** Cần xử lý văn bản dài và kiểm tra điều kiện giấy phép trước khi lựa chọn triển khai. | Ứng viên khảo sát |
| `FacebookAI/xlm-roberta-base` | Mô hình đa ngôn ngữ, hỗ trợ 100 ngôn ngữ. | Kiến trúc RoBERTa đa ngôn ngữ. Giấy phép MIT. | **Ưu điểm:** Có khả năng xử lý dữ liệu đa ngôn ngữ. **Hạn chế:** Cần kiểm tra hiệu quả thực tế trên dữ liệu hợp đồng tiếng Việt và tài nguyên tính toán cần thiết. | Ứng viên đối chứng |

#### Nguyên tắc lựa chọn mô hình

Chưa xác định mô hình chính thức tại G0. Việc lựa chọn giữa PhoBERT và XLM-RoBERTa cần dựa trên kết quả thực nghiệm với cùng tập dữ liệu, cùng cách chia tập và cùng tiêu chí đánh giá.

Các tiêu chí so sánh gồm:

- Macro-F1 và F1-score theo từng nhãn.
- Khả năng nhận diện các trường hợp thiếu ngữ cảnh.
- Thời gian suy luận và mức sử dụng bộ nhớ.
- Khả năng xử lý điều khoản dài.
- Điều kiện giấy phép và khả năng triển khai trong môi trường dự án.

**Trạng thái tại G0:** Hai mô hình là ứng viên khảo sát, chưa có kết quả thực nghiệm đủ căn cứ để kết luận mô hình nào phù hợp hơn.

### 8.2. Đề xuất Hệ thống Baseline Công bằng (EXP-02 & SIG-AI-02-RQ-06)

Để đánh giá mức đóng góp của mô hình học sâu, đề xuất triển khai tối thiểu hai phương pháp Baseline. Các phương pháp cần được đánh giá trên cùng tập Test, cùng bộ nhãn và cùng phạm vi dữ liệu.

1. **Baseline 1 (Keyword & Rule Engine):**

   Sử dụng tập quy tắc Regex và phương pháp khớp từ khóa để đối chiếu điều khoản hợp đồng với điều kiện trong Playbook.

   Ví dụ: Kiểm tra sự xuất hiện và khác biệt của các giá trị như thời hạn thanh toán, tỷ lệ phần trăm hoặc điều kiện chấm dứt hợp đồng.

   Đây là phương pháp đối chứng dựa trên quy tắc, không yêu cầu huấn luyện mô hình học máy.

2. **Baseline 2 (Frozen Encoder + Trained Classification Head):**

   Sử dụng mô hình pretrained làm Encoder và đóng băng trọng số của Encoder. Chỉ huấn luyện Classification Head trên tập Train đã được gán nhãn.

   Phương pháp này giúp đánh giá khả năng phân loại khi chỉ huấn luyện lớp đầu ra, từ đó so sánh với phương án fine-tune toàn bộ Backbone.

#### Nguyên tắc so sánh

- Sử dụng cùng tập dữ liệu Train, Validation và Test.
- Sử dụng cùng hệ thống nhãn và quy tắc tiền xử lý.
- Báo cáo Macro-F1, Precision, Recall và F1-score theo từng nhãn.
- Ghi nhận thời gian suy luận và tài nguyên tính toán.
- Không sử dụng tập Test để điều chỉnh tham số hoặc lựa chọn mô hình.

**Trạng thái tại G0:** Đây là hai phương án Baseline được đề xuất. Chưa có kết quả chạy thực nghiệm được xác nhận.

### 8.3. Đề xuất Hệ thống Ablation Study (EXP-03 & SIG-AI-02-RQ-06)

Ablation Study được đề xuất nhằm đánh giá mức đóng góp của từng thành phần kỹ thuật trong mô hình SIG-AI-02. Các thí nghiệm cần sử dụng cùng tập dữ liệu và điều kiện đánh giá để bảo đảm khả năng so sánh.

1. **Ablation 1 (Frozen Encoder + Head-only Training):**

   Đóng băng toàn bộ trọng số Encoder của Backbone và chỉ huấn luyện Classification Head trên tập Train.

   Mục đích: Đánh giá mức đóng góp của việc cập nhật trọng số Encoder so với phương án chỉ huấn luyện lớp phân loại.

2. **Ablation 2 (Without Calibration):**

   Loại bỏ bước hiệu chỉnh xác suất (Temperature Scaling Calibration), nhưng giữ nguyên kiến trúc mô hình và cơ chế Abstain.

   Mục đích: Đánh giá ảnh hưởng của Calibration đến Expected Calibration Error (ECE) và độ tin cậy của xác suất dự đoán.

3. **Ablation 3 (Without Abstain):**

   Loại bỏ cơ chế Abstain Threshold, yêu cầu mô hình đưa ra dự đoán cho mọi mẫu.

   Mục đích: Đánh giá ảnh hưởng của cơ chế Abstain đến tỷ lệ bao phủ (Coverage) và chất lượng dự đoán.

#### Nguyên tắc thực hiện

- Mỗi thí nghiệm chỉ thay đổi thành phần kỹ thuật đang được khảo sát.
- Giữ nguyên dữ liệu, cách chia tập và các điều kiện đánh giá còn lại.
- Ghi nhận Macro-F1, ECE và Coverage khi phù hợp với từng thí nghiệm.
- Không sử dụng tập Test để lựa chọn cấu hình hoặc điều chỉnh tham số.

**Trạng thái tại G0:** Ba phương án Ablation là thiết kế thực nghiệm đề xuất. Chưa có kết quả chạy thử được xác nhận.

---

## 9. Đánh giá Chỉ số Chất lượng & Khả năng Đạt Ngưỡng

### 9.1. Khung Chỉ số Đánh giá Kỹ thuật (SIG-AI-02-RQ-07 & Classification Standard)

Việc đánh giá mô hình SIG-AI-02 được đề xuất dựa trên các chỉ số định lượng sau. Các ngưỡng dưới đây là mục tiêu đánh giá cần được đối chiếu với yêu cầu dự án và xác nhận trong quá trình nghiệm thu, không phải kết quả thực nghiệm đã đạt được.

1. **Macro-F1 Score (Chỉ số chính):**

   Đánh giá hiệu năng trung bình giữa bốn nhãn, trong đó mỗi nhãn có trọng số như nhau.

   \[
   Macro\text{-}F1 = \frac{1}{C}\sum_{c=1}^{C}F1_c
   \]

   **Ngưỡng mục tiêu:** Macro-F1 ≥ 0,75.

2. **Recall theo từng nhãn (Per-class Recall):**

   Đánh giá khả năng nhận diện đầy đủ các mẫu thuộc từng nhãn.

   \[
   Recall_c = \frac{TP_c}{TP_c + FN_c}
   \]

   **Ngưỡng mục tiêu:** Recall ≥ 0,60 đối với từng nhãn `compliant`, `deviation`, `missing` và `insufficient-context`.

3. **Mức cải thiện so với Baseline (Delta Improvement):**

   So sánh Macro-F1 của mô hình đề xuất với Baseline có kết quả tốt nhất trên cùng tập Test.

   **Ngưỡng mục tiêu đề xuất:**

   \[
   Macro\text{-}F1_{Proposed} - Macro\text{-}F1_{Baseline} \ge 0,05
   \]

   Tương ứng mức cải thiện tối thiểu 5 điểm phần trăm.

4. **Sai số hiệu chỉnh kỳ vọng (Expected Calibration Error - ECE):**

   Đánh giá mức độ phù hợp giữa xác suất dự đoán và độ chính xác thực tế của mô hình.

   \[
   ECE = \sum_{m=1}^{M}\frac{|B_m|}{N}
   |acc(B_m)-conf(B_m)|
   \]

   Trong đó M là số khoảng xác suất, N là tổng số mẫu, acc là độ chính xác thực tế và conf là độ tin cậy trung bình của các dự đoán trong mỗi khoảng.

   **Ngưỡng mục tiêu:** ECE ≤ 0,10 với M = 10 khoảng xác suất.

#### Nguyên tắc báo cáo

- Báo cáo kết quả tổng thể và kết quả riêng theo từng nhãn.
- Ghi rõ tập dữ liệu và phiên bản mô hình được sử dụng.
- Không kết luận mô hình đạt ngưỡng khi chưa có kết quả đánh giá trên tập Test độc lập.
- Trường hợp không đạt ngưỡng, cần ghi nhận nguyên nhân và đề xuất phương án cải thiện.

**Trạng thái tại G0:** Các chỉ số và ngưỡng trên là tiêu chí đánh giá mục tiêu. Chưa có kết quả thực nghiệm được xác nhận.

### 9.2. Đánh giá Tính Khả thi Kỹ thuật về Khả năng Đạt Ngưỡng

Hiện chưa đủ bằng chứng thực nghiệm để khẳng định SIG-AI-02 có thể đạt các ngưỡng tại mục 9.1. Các kết quả từ bộ dữ liệu và nghiên cứu quốc tế chỉ có giá trị tham khảo về phương pháp; không thể chuyển trực tiếp thành dự báo hiệu năng cho dữ liệu hợp đồng tiếng Việt của dự án.

Các yếu tố ảnh hưởng đến khả năng đạt ngưỡng gồm:

- **Quy mô và độ phủ dữ liệu:** Cần có đủ mẫu đại diện cho bốn nhãn và các dạng điều khoản trong Playbook.
- **Chất lượng gán nhãn:** Nhãn cần nhất quán, có hướng dẫn rõ ràng và có quy trình phân xử các trường hợp bất đồng.
- **Mức độ tương đồng miền dữ liệu:** Dữ liệu huấn luyện cần phản ánh ngôn ngữ, cấu trúc và cách diễn đạt trong hợp đồng tiếng Việt thực tế.
- **Khả năng tổng quát hóa:** Cần đánh giá trên các hợp đồng hoặc mẫu văn bản không xuất hiện trong tập Train.
- **Tài nguyên tính toán:** Thời gian huấn luyện, bộ nhớ và khả năng xử lý văn bản dài cần được đo bằng thử nghiệm thực tế.

Do chưa có bộ dữ liệu tiếng Việt đã được xác nhận, chưa có kết quả chia tập và chưa thực hiện huấn luyện/đánh giá, khả năng đạt Macro-F1 ≥ 0,75, Recall từng nhãn ≥ 0,60 và ECE ≤ 0,10 hiện được xếp là **chưa đủ bằng chứng để kết luận**.

**Kết luận tại G0:** Mục tiêu kỹ thuật có thể tiếp tục được khảo sát, nhưng chỉ được xác nhận sau khi hoàn thành dữ liệu, gán nhãn, thực nghiệm Baseline và đánh giá trên tập Test độc lập. Không suy ra một mức Macro-F1 cụ thể chỉ từ kết quả của bộ dữ liệu quốc tế.

---

## 10. Khảo sát Hạ tầng Phần cứng, Thời gian & Vận hành Nội bộ

### 10.1. Đánh giá Môi trường Phần cứng Nội bộ Hiện có

Thông tin dưới đây ghi nhận cấu hình máy tính được khảo sát ngày 21/12/2026. Đây là cấu hình thiết bị hiện có tại thời điểm khảo sát, chưa được xác nhận là máy chủ triển khai hoặc máy huấn luyện chính thức của SIG-AI-02.

| Thông số phần cứng | Cấu hình ghi nhận | Đánh giá sơ bộ |
|---|---|---|
| **Bộ xử lý (CPU)** | Intel Core i3-1125G4 (4 cores, 8 threads, 2.0GHz) | Có thể phục vụ các tác vụ xử lý dữ liệu và kiểm thử logic ở quy mô nhỏ. |
| **Bộ nhớ (RAM)** | 12 GB DDR4 | Có thể chạy các thành phần ứng dụng cơ bản, nhưng cần theo dõi mức sử dụng bộ nhớ khi chạy đồng thời Odoo, PostgreSQL và mô hình AI. |
| **Đồ họa (GPU / VRAM)** | GPU tích hợp Intel UHD Graphics, bộ nhớ dùng chung khoảng 5.9 GB; không có GPU rời. | Hạn chế đối với việc huấn luyện hoặc fine-tune mô hình Transformer. Cần thử nghiệm và đo tài nguyên trước khi quyết định khả năng thực hiện trên thiết bị này. |
| **Ổ cứng (Storage)** | Dung lượng trống ghi nhận khoảng 89 GB. | Cần kiểm tra thêm dung lượng thực tế dành cho dữ liệu, checkpoint, môi trường phần mềm và bản sao lưu. |

**Nhận xét sơ bộ:**

- Thiết bị hiện tại phù hợp hơn với việc phát triển, kiểm thử ứng dụng và thử nghiệm suy luận ở quy mô nhỏ.
- Việc fine-tune PhoBERT hoặc XLM-R trên thiết bị này có rủi ro về thời gian xử lý và bộ nhớ. Chưa có số đo thực nghiệm để kết luận thiết bị không thể thực hiện.
- Cần khảo sát thêm máy có GPU phù hợp hoặc môi trường huấn luyện được dự án cho phép.
- Chưa chốt cấu hình phần cứng huấn luyện chính thức và chưa có số liệu benchmark về thời gian huấn luyện, mức sử dụng RAM/VRAM.

**Kết luận:** Cấu hình hiện tại chỉ được xem là môi trường khảo sát ban đầu. Khả năng đáp ứng huấn luyện và vận hành SIG-AI-02 cần được xác nhận bằng thử nghiệm thực tế và quyết định tại G0.

### 10.2. Ranh giới Vận hành Offline và An toàn Nghiệp vụ (SYS-01..04 & LOCAL-01..03)

1. **Ranh giới dữ liệu và kết nối bên ngoài:**
   - Môi trường Inference chính thức dự kiến vận hành nội bộ, không gửi nội dung hợp đồng hoặc dữ liệu người ký đến các Cloud API bên thứ ba.
   - Việc sử dụng Google Colab, Kaggle hoặc dịch vụ Cloud khác cho mục đích thử nghiệm/huấn luyện chỉ được xem xét với dữ liệu công khai, dữ liệu tổng hợp đã được kiểm tra quyền sử dụng hoặc dữ liệu đã được phê duyệt rõ ràng.
   - Không tải dữ liệu hợp đồng nội bộ, dữ liệu cá nhân hoặc thông tin mật lên môi trường Cloud khi chưa có phê duyệt về bảo mật và quyền xử lý dữ liệu.
   - Nếu yêu cầu Air-gapped áp dụng cho toàn bộ vòng đời dữ liệu, việc huấn luyện phải sử dụng hạ tầng nội bộ được phê duyệt thay vì dịch vụ Cloud.

2. **Giới hạn quyền hạn nghiệp vụ (Business Guardrail):**
   - AI-02 chỉ đóng vai trò **Trợ lý Gợi ý (Proposal Engine)**, hỗ trợ phát hiện và phân loại sai khác giữa điều khoản hợp đồng và Playbook.
   - AI-02 không tự động hủy hoặc từ chối hợp đồng, không tự ý sửa đổi chứng từ gốc và không thay thế quyết định của người có thẩm quyền.
   - Kết quả AI cần được người dùng có quyền xem xét trước khi được sử dụng trong quy trình nghiệp vụ.
   - AI-02 không đưa ra tư vấn pháp lý tự động hoặc khẳng định tính hợp pháp của hợp đồng.

3. **Xử lý sự cố và tính liên tục của hệ thống:**
   - Mỗi yêu cầu xử lý cần có mã định danh để hỗ trợ theo dõi và hạn chế xử lý trùng lặp.
   - Khi Job AI gặp Timeout, lỗi tài nguyên hoặc lỗi xử lý, hệ thống cần ghi nhận trạng thái lỗi, mã theo dõi và thông tin phục vụ kiểm tra.
   - Lỗi của AI-02 không được làm gián đoạn chức năng xem hợp đồng và luồng ký gốc của Odoo.
   - Cơ chế Retry cần có giới hạn và kiểm soát để tránh tạo ra kết quả hoặc tác vụ trùng lặp.

**Trạng thái tại G0:** Đây là các nguyên tắc vận hành và an toàn được đề xuất. Cơ chế kỹ thuật cụ thể, quyền truy cập, chính sách lưu log và cấu hình triển khai cần được xác nhận trong các bước thiết kế và triển khai tiếp theo.

---

## 11. Đề xuất Kết luận Go/No-Go G0 & Các Điều kiện Bổ sung

### 11.1. Đề xuất Kết luận Cổng G0

Dựa trên phạm vi khảo sát và các bằng chứng hiện có tại thời điểm lập tài liệu, SIG-AI-02 chưa đủ điều kiện để xác nhận khả năng triển khai chính thức tại G0.

Các vấn đề còn cần làm rõ gồm:

- **Dữ liệu:** Chưa có bộ dữ liệu hợp đồng tiếng Việt được xác nhận đầy đủ về nguồn gốc, quyền sử dụng, quy mô và mức độ đại diện.
- **Gán nhãn:** Cần hoàn thiện hướng dẫn gán nhãn, quy trình kiểm tra chất lượng và phân xử các trường hợp bất đồng.
- **Thực nghiệm:** Chưa có kết quả Baseline, huấn luyện mô hình và đánh giá trên tập Test độc lập.
- **Hạ tầng:** Chưa chốt môi trường huấn luyện chính thức và chưa có số liệu benchmark.
- **Quản trị:** Cần xác nhận các quyết định chính sách G0 liên quan đến phạm vi, quyền sử dụng dữ liệu và giới hạn vận hành AI-02.

**Kết luận đề xuất tại thời điểm khảo sát: PENDING G0 / CHƯA ĐỦ BẰNG CHỨNG ĐỂ GO.**

Đây là trạng thái đề xuất của tài liệu PMP-48, không thay thế quyết định phê duyệt chính thức của người có thẩm quyền hoặc nhóm dự án.

Chỉ xem xét chuyển sang trạng thái GO khi các điều kiện dữ liệu, gán nhãn, thực nghiệm, hạ tầng và chính sách liên quan được xác nhận bằng bằng chứng phù hợp.

### 11.2. Điều kiện Cần bổ sung để Chuyển Cổng PASSED tại G1/G2

Để nhiệm vụ SIG-AI-02 được xem xét chuyển sang giai đoạn thực nghiệm và huấn luyện (G1/G2), cần hoàn thiện và xác nhận các điều kiện sau:

1. **Thu thập và gán nhãn dữ liệu:**
   - Xây dựng bộ dữ liệu Clause–Policy tiếng Việt đáp ứng quy mô và yêu cầu chất lượng theo SIG-AI-02-RQ-03 và DATA-04.
   - Mục tiêu quy mô dữ liệu tối thiểu 2.000 đối tượng độc lập cần được đối chiếu với định nghĩa đơn vị dữ liệu và phạm vi áp dụng trong chuẩn DATA-04.
   - Thực hiện gán nhãn độc lập tối thiểu 20% mẫu theo DATA-02, có hướng dẫn gán nhãn và quy trình phân xử bất đồng.
   - Báo cáo mức độ nhất quán giữa người gán nhãn bằng phương pháp phù hợp. Không mặc định ngưỡng Kappa ≥ 0,70 nếu chưa được quy định hoặc phê duyệt.

2. **Xác nhận Playbook và phạm vi nghiệp vụ:**
   - Xác nhận nguồn gốc, phiên bản và trạng thái phê duyệt của các Playbook được sử dụng.
   - Đối chiếu nội dung Playbook với phạm vi SIG-AI-02 và các quyết định chính sách liên quan trong PMP-56.
   - Số lượng Playbook cần sử dụng phải căn cứ vào phạm vi nghiệp vụ đã được phê duyệt, không mặc định bắt buộc có đúng 3 bộ.

3. **Xác nhận hạ tầng huấn luyện và kiểm thử:**
   - Lựa chọn môi trường huấn luyện phù hợp với kiến trúc mô hình và quy mô dữ liệu.
   - Đo và ghi nhận CPU, RAM, GPU/VRAM, thời gian huấn luyện và khả năng xử lý văn bản dài.
   - Chưa cố định yêu cầu GPU VRAM ≥ 16GB khi chưa có kết quả benchmark hoặc căn cứ kỹ thuật được phê duyệt.
   - Xác nhận môi trường Inference đáp ứng yêu cầu vận hành nội bộ và bảo vệ dữ liệu.

4. **Hoàn thành thực nghiệm và đánh giá:**
   - Xây dựng và chạy các Baseline theo kế hoạch thực nghiệm.
   - Đánh giá mô hình trên tập Test độc lập, bảo đảm không rò rỉ dữ liệu giữa các tập.
   - Báo cáo Macro-F1, Recall từng nhãn, ECE và các chỉ số liên quan theo mục 9.1.
   - Lưu lại phiên bản dữ liệu, cấu hình mô hình, kết quả thực nghiệm và bằng chứng đánh giá để phục vụ truy vết.

**Nguyên tắc chuyển cổng:** Chỉ đề xuất chuyển sang G1/G2 khi các điều kiện liên quan đã có bằng chứng xác nhận và được người có thẩm quyền xem xét. Các ngưỡng hoặc yêu cầu chưa được phê duyệt phải được ghi nhận là nội dung cần quyết định, không tự chuyển thành điều kiện bắt buộc.

---

## 12. Bàn giao mã nguồn, Branch/PR và truy vết Jira (PMP-48)

### 12.1. Thông tin nhiệm vụ

- **Mã nhiệm vụ Jira:** `PMP-48`.
- **Tên nhiệm vụ:** Khảo sát nguồn dữ liệu và đánh giá tính khả thi tại G0 của chức năng SIG-AI-02.
- **Tệp bàn giao chính:** `PMP-48-AI02-Feasibility.md`.
- **Vị trí dự kiến trong repository:** `docs/SRS/PMP-48-AI02-Feasibility.md`.

### 12.2. Quản lý mã nguồn

Tài liệu được quản lý bằng Git để bảo đảm khả năng theo dõi và rà soát thay đổi.

Các thông tin sau được cập nhật theo trạng thái thực tế khi thực hiện bàn giao:

| Thành phần | Thông tin |
|---|---|
| Branch | Cập nhật theo branch thực tế chứa thay đổi PMP-48 |
| Commit | Ghi nhận mã commit sau khi hoàn tất commit |
| Pull Request | Bổ sung liên kết PR sau khi tạo |
| Repository | Repository dự án CNPM 2026 - Odoo ERP |

Không sử dụng tên branch, mã commit hoặc liên kết PR chưa được xác minh.

### 12.3. Truy vết Jira và quy trình review

Nhiệm vụ `PMP-48` được liên kết với tài liệu bàn giao thông qua Jira Issue tương ứng.

Sau khi hoàn tất cập nhật mã nguồn:

- Commit các thay đổi thuộc phạm vi PMP-48 trên branch phù hợp.
- Push branch lên repository.
- Tạo Pull Request và liên kết PR vào Jira Issue `PMP-48`.
- Reviewer kiểm tra nội dung, tính nhất quán và bằng chứng bàn giao.
- Chỉ chuyển nhiệm vụ sang trạng thái `Done` sau khi đáp ứng yêu cầu review và được người có thẩm quyền xác nhận.

### 12.4. Trạng thái bàn giao

Tài liệu này là báo cáo khảo sát và đánh giá tính khả thi tại G0 cho SIG-AI-02. Các kết luận và tiêu chí đề xuất trong báo cáo cần được đối chiếu với dữ liệu, chính sách và quyết định G0 chính thức trước khi triển khai tiếp.

Trạng thái branch, commit và Pull Request được cập nhật theo kết quả thực tế của quá trình bàn giao.