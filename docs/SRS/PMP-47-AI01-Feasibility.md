
# PMP-47 – KHẢO SÁT NGUỒN DỮ LIỆU VÀ ĐÁNH GIÁ TÍNH KHẢ THI TẠI G0 CỦA SIG-AI-01

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Phân hệ | Odoo Sign |
| Mã nhiệm vụ | PMP-47 |
| Sprint | Sprint 2 |
| Chức năng | SIG-AI-01 – Trích xuất điều khoản và thông tin quan trọng trước ký |
| Yêu cầu liên quan | SIG-BR-05, SIG-UR-06, SIG-FR-06, SIG-MF-06, SIG-AC-06, SIG-AI-01-RQ-01 đến RQ-10 |
| Người tiếp nhận và hoàn thiện | Nguyễn Quốc Tuấn |
| Tác giả khảo sát ban đầu | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Trần Đình Thành |
| Deadline Jira | 20/12/2026 |
| Ngày khảo sát nguồn công khai ban đầu | 21/12/2026 |
| Ngày rà soát liên kết nguồn | 28/12/2026 |
| Ngày cập nhật nội dung | 30/12/2026 |
| Phiên bản nội dung | v0.8 |
| Trạng thái | Draft for Review |
| Gate | G0 – Pending, chưa Passed |
| File chính thức | `docs/SRS/PMP-47-AI01-Feasibility.md` |
| PR hiện tại | [PR #47](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/47) |
| Jira | [PMP-47](https://dinhthanh413.atlassian.net/browse/PMP-47) |

### 1.1. Tài liệu và nhiệm vụ liên quan

| Tài liệu/nhiệm vụ | Vai trò trong PMP-47 | Trạng thái |
|---|---|---|
| `Odoo/Sign/REQUIREMENTS.md` | Nguồn yêu cầu chức năng và 10 RQ-AI-01 | Căn cứ yêu cầu |
| `Odoo/AI_REQUIREMENTS_STANDARD.md` | Chuẩn dữ liệu, đánh giá, baseline, ablation và thực nghiệm | Căn cứ kỹ thuật |
| `Odoo/Sign/CUSTOMIZATION.md` | Phạm vi tùy biến và kiến trúc dự kiến | Tài liệu liên quan |
| `Odoo/Sign/EXAMPLES.md` | Ví dụ nghiệp vụ và tình huống đầu vào | Tài liệu tham khảo |
| PMP-39 – `PMP-39-SIG-UR-06.md` | Đặc tả SIG-UR-06, SIG-MF-06, SIG-FR-06, schema và RTM | Done; PR #23 merged |
| PMP-56 – `PMP-56-Business-Policy-G0.md` | Chính sách G0 và DEC-12 cho AI-01 | Done; PR #20 merged |
| PMP-48 | Khảo sát tính khả thi AI-02 | Nhiệm vụ riêng, không dùng thay dữ liệu AI-01 |
| PMP-49 | Đánh giá và chốt điều kiện G0 | Nhiệm vụ tiếp nối |

**Nguyên tắc sử dụng nguồn:** PMP-47 sử dụng yêu cầu gốc trong `REQUIREMENTS.md` và chuẩn AI làm căn cứ kỹ thuật; PMP-39 làm căn cứ đặc tả AI-01; PMP-56 bản đã merge làm baseline chính sách hiện hành. Không sử dụng nội dung AI-02 của PMP-48 để thay thế yêu cầu, dữ liệu hoặc tiêu chí đánh giá của AI-01.

---

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

Đánh giá tính khả thi tại G0 của chức năng SIG-AI-01, tập trung vào khả năng trích xuất thông tin quan trọng từ hợp đồng trước khi ký.

Báo cáo xác định:

- Nguồn dữ liệu có thể sử dụng, số lượng, ngôn ngữ, nhãn và quyền sử dụng.
- Khả năng đáp ứng yêu cầu tối thiểu về số lượng tài liệu và độ đa dạng.
- Schema dữ liệu, phương pháp gán nhãn và khả năng truy vết nguồn.
- Khả năng tự xây dựng, huấn luyện hoặc fine-tune mô hình.
- Baseline, ablation, metric và protocol thực nghiệm.
- Tài nguyên phần cứng, rủi ro và điều kiện triển khai nội bộ.
- Các điều kiện còn thiếu để chuyển từ khảo sát sang thực nghiệm.

### 2.2. Phạm vi AI-01

AI-01 là chức năng hỗ trợ trích xuất thông tin quan trọng từ hợp đồng trước khi ký, bao gồm:

1. Thông tin các bên ký.
2. Ngày ký, ngày hiệu lực và thời hạn.
3. Giá trị hợp đồng và tiền tệ.
4. Nghĩa vụ của các bên.
5. Điều khoản quan trọng.
6. Thông tin phụ lục có ảnh hưởng đến điều khoản.

Kết quả trích xuất cần có thông tin truy vết theo trang và đoạn văn bản, confidence, phiên bản tài liệu và trạng thái xử lý.

AI chỉ đưa ra đề nghị. Người dùng có thẩm quyền được xem, sửa, chấp nhận hoặc từ chối kết quả. AI không được tự ký, tự từ chối hợp đồng, tự thay đổi chứng từ gốc hoặc kết luận giá trị pháp lý của hợp đồng.

### 2.3. Ngoài phạm vi

PMP-47 không thực hiện:

- Huấn luyện hoặc fine-tune mô hình thực tế.
- Tạo checkpoint nghiệm thu.
- Công bố kết quả F1 chưa được đo.
- Triển khai chức năng AI hoàn chỉnh trên Odoo.
- Xác nhận tính pháp lý của chữ ký hoặc hợp đồng.
- Thay thế quyết định G0 của người có thẩm quyền.

### 2.4. Nguyên tắc đánh giá

| Nguyên tắc | Cách áp dụng |
|---|---|
| Trung thực dữ liệu | Chỉ ghi số lượng và trạng thái đã có bằng chứng. |
| Không suy diễn quyền sử dụng | Dataset có thể truy cập không đồng nghĩa được phép sử dụng cho mọi mục đích. |
| Không nhầm dữ liệu pháp luật với hợp đồng | Tập QA pháp luật hoặc NER không được tính là tập hợp đồng có nhãn. |
| Không dùng dữ liệu tổng hợp thay dữ liệu thực | Dữ liệu tổng hợp chỉ bổ sung theo giới hạn được duyệt. |
| Không rò rỉ dữ liệu | Chia theo tài liệu gốc trước augmentation hoặc OCR. |
| Không dùng dịch vụ AI bên ngoài | Huấn luyện, suy luận và đánh giá phải chạy nội bộ. |
| Có Human Review | Mọi kết quả AI là đề nghị; người dùng có thẩm quyền quyết định. |
| Không tự xác nhận G0 | PMP-47 chỉ đưa ra đánh giá và kiến nghị. |

---

## 3. Căn cứ và phiên bản chính sách

### 3.1. Căn cứ yêu cầu

| Mã | Nội dung | Nguồn |
|---|---|---|
| SIG-BR-05 | Quy tắc nghiệp vụ cho AI-01 | PMP-39 |
| SIG-UR-06 | Nhu cầu trích xuất thông tin hợp đồng | PMP-39 |
| SIG-FR-06 | Chức năng trích xuất thông tin | REQUIREMENTS.md |
| SIG-MF-06 | Luồng AI-01 | REQUIREMENTS.md và PMP-39 |
| SIG-AC-06 | Điều kiện chấp nhận AI-01 | REQUIREMENTS.md và PMP-39 |
| AI-01-RQ-01 đến RQ-10 | Mười yêu cầu chi tiết AI-01 | REQUIREMENTS.md |

### 3.2. Baseline PMP-56

PMP-56 đã được Jira chuyển sang **Done** và PR #20 đã được **merged vào `main`** ngày 30/12/2026.

- Jira: [PMP-56](https://dinhthanh413.atlassian.net/browse/PMP-56)
- PR: [PMP-56 – PR #20](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20)
- Merge commit: `9297bb8c1cc4ac29ef986c76f402a6aecf20a759`
- File chính thức: `docs/SRS/PMP-56-Business-Policy-G0.md`

PMP-47 sử dụng bản PMP-56 đã merge làm baseline chính sách, đặc biệt là `SIG-G0-DEC-12` và các quy tắc AI-01 liên quan.

### 3.3. Cách hiểu trạng thái chính sách

| Trạng thái | Ý nghĩa |
|---|---|
| Adopted for PoC | Phương án được chọn làm baseline phân tích và thiết kế PoC |
| Decision Confirmed | Quyết định được xác nhận theo đúng thẩm quyền |
| Implementation Pending | Chưa đủ điều kiện để triển khai chính thức |
| Gate G0 Pending | Chưa có xác nhận G0 Passed |

Việc PMP-56 Done và PR #20 merged xác nhận tài liệu chính sách đã được nghiệm thu theo phạm vi nhiệm vụ PMP-56. Điều này **không tự động đồng nghĩa G0 toàn dự án đã Passed**, cũng không tự động xác nhận mọi quyết định nghiệp vụ đã được chủ nghiệp vụ bên ngoài phê duyệt.

### 3.4. Kết luận chính sách áp dụng cho AI-01

| Nội dung | Baseline áp dụng trong PMP-47 |
|---|---|
| Mục tiêu | Trích xuất thông tin hợp đồng trước ký |
| Model | Nhóm tự xây dựng, tự huấn luyện hoặc fine-tune |
| Vận hành | Local-only, không dùng API AI bên thứ ba |
| Dữ liệu | Phải có quyền sử dụng, manifest và ground truth |
| Đầu ra | Đề nghị có nguồn, confidence và phiên bản |
| Quyết định | Người dùng có thẩm quyền xem xét và quyết định |
| Thiếu dữ liệu | Dừng điều kiện huấn luyện, không tự hạ ngưỡng |
| Nguồn hoặc quyền thay đổi | Kết quả cũ phải hết hiệu lực khi không còn đáp ứng điều kiện |
| G0 | Conditional Go cho thiết kế và chuẩn bị dữ liệu; No-Go cho huấn luyện khi chưa đủ điều kiện |

---

## 4. Đối chiếu yêu cầu SIG-AI-01

### 4.1. Đối chiếu SIG-FR-06, SIG-MF-06 và SIG-AC-06

| Thành phần | Nội dung yêu cầu | Đánh giá hiện tại |
|---|---|---|
| SIG-FR-06 | Trích xuất điều khoản và thông tin quan trọng trước ký | Có đặc tả trong PMP-39; chưa có model nghiệm thu |
| SIG-MF-06 | Luồng chọn hồ sơ, kiểm tra quyền, tạo snapshot, chạy AI, hiển thị và xác nhận | Đã đặc tả; chưa kiểm chứng runtime |
| SIG-AC-06 | Đáp ứng các yêu cầu dữ liệu, model, metric, Human Review và vận hành | Chưa đạt mức nghiệm thu chức năng AI; cần các gate tiếp theo |

### 4.2. Requirements Traceability Matrix – 10 yêu cầu AI-01

| RQ | Yêu cầu | Nội dung đáp ứng trong PMP-47 | Giới hạn hiện tại | Tham chiếu |
|---|---|---|---|---|
| RQ-01 | Dữ liệu đầu vào, schema và ground truth | Khảo sát nguồn dữ liệu; đề xuất schema F01–F13; trường vắng mặt có nhãn `absent` | Chưa đủ nguồn hợp đồng tiếng Việt có nhãn và quyền sử dụng đã xác minh; schema chưa được chủ nghiệp vụ duyệt | §5, §6 |
| RQ-02 | Model tự học và kiến trúc trích xuất | Đề xuất Clause/Span Extractor và Entity Linker riêng; yêu cầu checkpoint, code train, config, seed, loss và checksum | Chưa chọn model cuối cùng; chưa có checkpoint huấn luyện | §8 |
| RQ-03 | Quy mô và chia dữ liệu | Đối chiếu ngưỡng 500 tài liệu độc lập, 20 biến thể, 100 test; split 70/10/20 nếu đúng 500 | Hiện trạng khảo sát 0/500; chưa có manifest đủ điều kiện | §5, §7 |
| RQ-04 | Output, nguồn và độ tin cậy | Đề xuất output có field, value, page, span, confidence, source version, schema version, model version và trạng thái | Chưa có output từ model đã huấn luyện | §6, §8 |
| RQ-05 | Ca khó và xử lý tình huống bất thường | Xây dựng ma trận ca khó, kết quả mong đợi và ca kết hợp ít nhất hai điều kiện khó | Chưa có bộ dữ liệu thực tế để chạy kiểm thử | §9 |
| RQ-06 | Baseline và ablation | Đề xuất hai baseline và hai ablation; cùng dữ liệu, split, input và metric | Chưa chạy thực nghiệm; chưa có kết quả so sánh | §8, §10 |
| RQ-07 | Metric và ngưỡng chất lượng | Giữ Macro field/span F1 ≥ 0,85; cải thiện ≥5 điểm phần trăm; validator độc lập; CI và phân tích theo lát cắt | Chưa có số liệu đo; không tuyên bố đạt ngưỡng | §8, §10 |
| RQ-08 | Human Review và tích hợp nghiệp vụ | Tách đề nghị AI khỏi chứng từ gốc; kiểm tra quyền, version, validator; người dùng quyết định | Chưa kiểm thử tích hợp Odoo thực tế | §11 |
| RQ-09 | Local-only và vận hành | Không API ngoài; queue, idempotency, timeout, retry, failed state; kiểm tra quyền và version nhiều thời điểm | Chưa triển khai hoặc kiểm thử runtime | §11 |
| RQ-10 | Bằng chứng nghiệm thu và tái lập | Đề xuất test matrix, tối thiểu 30 ca tích hợp, ít nhất 20 phân tích lỗi, artifact và quy trình tái lập từ checkout sạch | Chưa có kết quả thực nghiệm và artifact nghiệm thu | §12 |

**Kết luận RTM:** Cả 10 RQ đều đã được đưa vào phạm vi khảo sát và có nội dung đối chiếu. Các tiêu chí chưa thực hiện được ghi nhận là điều kiện cho giai đoạn tiếp theo, không được chuyển thành kết quả đã đạt.

---

## 5. Khảo sát nguồn dữ liệu

### 5.1. Phạm vi dữ liệu mục tiêu

| Tiêu chí | Yêu cầu |
|---|---|
| Ngôn ngữ chính | Tiếng Việt |
| Loại dữ liệu | Hợp đồng và tài liệu liên quan đến hợp đồng |
| Định dạng đầu vào | PDF/DOCX theo đặc tả PMP-39 |
| Ground truth | Field/span do người đọc hợp đồng gán nhãn |
| Số lượng độc lập | Tối thiểu 500 tài liệu/record |
| Độ đa dạng | Tối thiểu 20 biến thể layout/schema/context |
| Test | Tối thiểu 100 đối tượng độc lập |
| Unseen test | Tối thiểu 5 biến thể chưa xuất hiện trong train |
| Quyền sử dụng | Có căn cứ pháp lý, giấy phép hoặc consent phù hợp |
| Truy vết | Có nguồn, checksum, version, nhãn và manifest |

Không được tính các bản sao hoặc các biến thể sinh từ cùng một tài liệu gốc thành nhiều tài liệu độc lập.

### 5.2. Snapshot khảo sát 0/500

**Mốc khảo sát:** 21/12/2026.

Trong phạm vi khảo sát nguồn công khai ban đầu của Phúc, chưa xác minh được nguồn nào đồng thời đáp ứng đầy đủ ba điều kiện:

1. Là hợp đồng tiếng Việt phù hợp với mục tiêu AI-01.
2. Có ground truth phù hợp để gán nhãn các trường F01–F13.
3. Có giấy phép hoặc căn cứ quyền sử dụng phù hợp cho mục đích nghiên cứu, huấn luyện và đánh giá.

Do đó, hiện trạng được ghi nhận:

| Chỉ tiêu | Yêu cầu | Hiện trạng tại snapshot 21/12/2026 | Khoảng thiếu |
|---|---:|---:|---:|
| Tài liệu độc lập đủ điều kiện | ≥500 | 0 đã xác minh | ≥500 |
| Biến thể layout/schema/context | ≥20 | Chưa xác minh | Chưa xác định |
| Đối tượng test độc lập | ≥100 | Chưa có tập test đủ điều kiện | ≥100 |
| Biến thể unseen trong test | ≥5 | Chưa xác minh | ≥5 |

**Giới hạn diễn giải số 0/500:**

Số liệu 0/500 chỉ phản ánh số nguồn đã được xác minh trong phạm vi khảo sát tại ngày 21/12/2026. Đây không phải kết luận rằng ngoài thực tế không tồn tại dữ liệu hợp đồng tiếng Việt.

Nếu nhóm hoặc thành viên khác bàn giao nguồn dữ liệu sau ngày khảo sát, cần kiểm tra lại:

- URL hoặc nguồn gốc.
- Giấy phép/consent.
- Ngôn ngữ và loại hợp đồng.
- Số lượng tài liệu gốc độc lập.
- Chất lượng nhãn và khả năng ánh xạ schema.
- Checksum và manifest.

Chỉ cập nhật số lượng khi có bằng chứng xác minh tương ứng. Không thay đổi số liệu lịch sử của snapshot 21/12/2026.

### 5.3. Các nguồn đã khảo sát

| Nguồn | Nội dung và số liệu công bố | Giấy phép/quyền sử dụng | Mức phù hợp |
|---|---|---|---|
| CUAD v1 | 510 hợp đồng thương mại, hơn 13.000 nhãn chuyên gia và 41 nhóm điều khoản | Zenodo ghi CC BY 4.0; phải tuân thủ điều kiện ghi công và kiểm tra quyền đối với nội dung hợp đồng bên thứ ba | Có giá trị tham khảo cho contract review và span extraction; không thay thế dữ liệu hợp đồng tiếng Việt |
| VLQA | 3.129 bộ ba được chuyên gia gán nhãn, mỗi bộ gồm câu hỏi, các điều/khoản pháp luật liên quan và câu trả lời; corpus gồm 59.636 điều/khoản thuộc 27 lĩnh vực pháp luật | Chưa xác minh được quyền tải và giấy phép sử dụng cho mục tiêu huấn luyện AI-01 | Không phải tập hợp đồng; chỉ tham khảo ngữ cảnh pháp luật, retrieval và QA |
| PhoNER_COVID19 | Khoảng 35.000 thực thể trên hơn 10.000 câu tiếng Việt, gồm 10 loại thực thể trong lĩnh vực COVID-19 | Điều kiện nguồn giới hạn việc sử dụng và phân phối lại dataset; license chuẩn chưa được xác minh đầy đủ | Tham khảo cho nghiên cứu NER tiếng Việt; không phải dữ liệu hợp đồng và không thay thế ground truth F01–F13 |
| Hợp đồng nội bộ nhóm/doanh nghiệp | Chưa có nguồn nào được xác nhận đủ điều kiện tại snapshot | Chưa có giấy phép/consent được xác nhận | Phù hợp nhất nếu có nguồn hợp pháp và được phê duyệt |
| Mẫu hợp đồng công khai | Có thể tìm thấy mẫu hợp đồng theo nhiều lĩnh vực nhưng chưa kiểm kê đủ điều kiện | Phải kiểm tra quyền sử dụng, điều khoản trang nguồn và tính độc lập | Có thể dùng tham khảo; không tự động được tính là dữ liệu train/test |
| Dữ liệu tổng hợp | Có thể sinh từ schema và mẫu đã được phép sử dụng | Cần ghi rõ phương pháp sinh và nguồn đầu vào | Chỉ bổ sung train hoặc stress test theo chuẩn; không thay thế test chính |

**Nhận định về CUAD:**

CUAD là nguồn có giá trị tham khảo vì chứa hợp đồng và nhãn điều khoản được chuyên gia gán. Tuy nhiên:

- Ngôn ngữ chủ yếu là tiếng Anh.
- Nhãn điều khoản không trùng hoàn toàn với schema F01–F13.
- Không thể lấy 510 hợp đồng CUAD để kết luận đã đáp ứng yêu cầu 500 hợp đồng tiếng Việt.
- Việc sử dụng phải tuân thủ CC BY 4.0 và kiểm tra thêm quyền đối với nội dung hợp đồng cũng như các thành phần bên thứ ba.

**Nhận định về VLQA:**

VLQA là dữ liệu hỏi đáp pháp luật tiếng Việt, không phải tập hợp đồng có nhãn trích xuất. Con số 59.636 là số điều/khoản pháp luật trong corpus, không phải 59.636 hợp đồng. Không được đưa con số này vào số lượng tài liệu hợp đồng AI-01.

**Nhận định về PhoNER_COVID19:**

PhoNER_COVID19 là nguồn dữ liệu nhận dạng thực thể tiếng Việt trong lĩnh vực COVID-19. Nguồn này có thể hỗ trợ nghiên cứu NER, nhưng không thay thế ground truth hợp đồng và không đáp ứng trực tiếp yêu cầu trích xuất nghĩa vụ, giá trị, ngày tháng hoặc điều khoản theo schema F01–F13. Việc sử dụng phải tuân thủ điều kiện của nguồn dữ liệu và không được mặc định xem đây là nguồn dữ liệu có thể đưa vào train/test của AI-01.

**Kết luận khảo sát:**

Các nguồn CUAD, VLQA và PhoNER_COVID19 có giá trị tham khảo về phương pháp và kỹ thuật xử lý dữ liệu, nhưng chưa thể thay thế tập dữ liệu hợp đồng tiếng Việt có nhãn theo schema F01–F13.

Hợp đồng nội bộ nhóm/doanh nghiệp, mẫu hợp đồng công khai và dữ liệu tổng hợp chỉ có thể được xem xét sử dụng sau khi xác minh quyền sử dụng, nguồn gốc và điều kiện dữ liệu.

Tại thời điểm khảo sát, nhóm chưa xác nhận được nguồn dữ liệu hợp đồng đáp ứng đầy đủ điều kiện về quyền sử dụng, số lượng, chất lượng nhãn và ground truth để triển khai huấn luyện chính thức. Vì vậy, kết quả khảo sát chỉ phục vụ đánh giá tính khả thi và chuẩn bị dữ liệu tại G0, không phải căn cứ xác nhận dữ liệu đã sẵn sàng để huấn luyện.

### 5.4. Phương án xử lý khoảng thiếu dữ liệu

| Phương án | Mô tả | Điều kiện | Đánh giá |
|---|---|---|---|
| A – Thu thập dữ liệu tiếng Việt hợp pháp | Thu thập hợp đồng được phép sử dụng từ nhóm, giảng viên hoặc đối tác | Có giấy phép/consent, đủ loại hợp đồng và nhãn | Ưu tiên |
| B – Sử dụng CUAD làm dữ liệu tham khảo hoặc phụ | Dùng để tham khảo cấu trúc nhãn và phương pháp trích xuất | Có chấp thuận phạm vi ngôn ngữ và quyền sử dụng phù hợp | Không thay thế dữ liệu tiếng Việt |
| C – Kết hợp dữ liệu | Dùng nguồn tiếng Anh để nghiên cứu phụ, dữ liệu tiếng Việt làm tập chính | Phải tách rõ train/validation/test và nguồn | Chỉ thực hiện sau khi được duyệt |
| D – Dữ liệu tổng hợp | Sinh mẫu theo schema từ dữ liệu được phép | Không dùng làm test chính để tự chứng minh khả năng tổng quát hóa | Chỉ bổ sung có kiểm soát |

Không tự chọn phương án thay đổi ngôn ngữ mục tiêu hoặc tự hạ ngưỡng dữ liệu. Việc thay đổi cần được phê duyệt tại G0 theo đúng thẩm quyền.

### 5.5. Kết luận khảo sát dữ liệu

Tại snapshot 21/12/2026, nhóm chưa xác minh được nguồn hợp đồng tiếng Việt có nhãn và quyền sử dụng đáp ứng yêu cầu tối thiểu 500 tài liệu độc lập.

Do đó:

- Chưa đủ điều kiện khóa dataset.
- Chưa đủ điều kiện tạo tập test độc lập.
- Chưa đủ điều kiện bắt đầu huấn luyện/fine-tune.
- Có thể tiếp tục thiết kế schema, quy trình thu thập, hướng dẫn gán nhãn và manifest.

---

## 6. Schema dữ liệu, nhãn và truy vết nguồn

### 6.1. Schema F01–F13

Căn cứ PMP-39 v0.3, schema dưới đây được giữ làm phương án đề xuất cho khảo sát. Đây **chưa phải schema đã được chủ nghiệp vụ xác nhận**.

| Mã | Nhóm | Trường | Kiểu dữ liệu | Ghi chú |
|---|---|---|---|---|
| F01 | Chung | Tên/số hiệu hợp đồng | Text | Định danh tài liệu |
| F02 | Bên ký | Tên thực thể từng bên | Text | Tách khỏi vai trò |
| F03 | Bên ký | Vai trò từng bên | Enum/Text | Bên A/B, bên mua/bán... |
| F04 | Bên ký | Người đại diện, chức danh | Text | Có thể thiếu |
| F05 | Ngày | Ngày ký | Date | Không đồng nhất ngày hiệu lực |
| F06 | Ngày | Ngày hiệu lực | Date | Có thể khác ngày ký |
| F07 | Ngày | Ngày hết hạn/thời hạn | Date/Duration | Có thể diễn đạt bằng văn bản |
| F08 | Giá trị | Giá trị hợp đồng dạng số | Decimal | Cần validator |
| F09 | Giá trị | Giá trị hợp đồng bằng chữ | Text | Phải đối chiếu với F08 |
| F10 | Giá trị | Tiền tệ | Text/Enum | Ví dụ VND, USD |
| F11 | Nghĩa vụ | Nghĩa vụ từng bên | Text/Span | Phải gắn đúng bên |
| F12 | Điều khoản | Điều khoản quan trọng | Text/Span | Loại điều khoản cần được chốt |
| F13 | Phụ lục | Phụ lục sửa đổi điều khoản | Text/Span | Truy vết đến điều khoản bị sửa |

Danh sách trường, loại điều khoản và quy tắc ánh xạ phải được xác nhận trước khi khóa schema và gán nhãn chính thức.

### 6.2. Nhãn dữ liệu

| Nhãn | Ý nghĩa | Cách xử lý |
|---|---|---|
| `extracted` | Tìm thấy nội dung có căn cứ | Trả giá trị và page/span |
| `absent` | Trường không tồn tại trong tài liệu | Ghi rõ không tìm thấy sau phạm vi kiểm tra |
| `abstained` | Không đủ căn cứ để dự đoán | Không tự sinh giá trị; yêu cầu review |
| `conflict` | Có thông tin mâu thuẫn | Trả các nguồn mâu thuẫn và cảnh báo |

Không được dùng `absent` thay cho `abstained`. Không được coi output của model là ground truth nếu chưa được con người kiểm tra.

### 6.3. Hướng dẫn gán nhãn

Mỗi mẫu dữ liệu được gán nhãn cần lưu đầy đủ thông tin để bảo đảm khả năng truy xuất, kiểm tra và tái lập:

- **ID tài liệu và checksum:** Xác định tài liệu nguồn và kiểm tra tính toàn vẹn dữ liệu.
- **ID trường dữ liệu:** Xác định trường được gán nhãn, tương ứng F01–F13.
- **Giá trị chuẩn hóa:** Giá trị được trích xuất và chuẩn hóa theo annotation guideline.
- **Text span gốc:** Đoạn văn bản nguyên bản làm căn cứ cho giá trị được gán nhãn.
- **Trang chứa thông tin:** Số trang trong tài liệu nguồn.
- **Người gán nhãn:** ID hoặc thông tin định danh người thực hiện.
- **Thời điểm gán nhãn:** Thời gian thực hiện thao tác gán nhãn.
- **Phiên bản guideline:** Phiên bản hướng dẫn được sử dụng.
- **Trạng thái review:** Pending, Reviewed, Accepted hoặc Rejected.
- **Lý do bất đồng:** Nguyên nhân khi có khác biệt giữa annotator hoặc giữa annotator và reviewer.

Đối với các nhãn mang tính chủ quan, tối thiểu **20% mẫu kiểm thử phải được hai người gán nhãn độc lập**, theo chính sách DATA-02 của PMP-56. Hai người gán nhãn cần thực hiện độc lập trước khi đối chiếu kết quả nhằm hạn chế ảnh hưởng lẫn nhau.

Nhóm cần ghi nhận và báo cáo:

- **Mức độ đồng thuận (agreement):** Đánh giá mức độ thống nhất giữa kết quả gán nhãn của hai người.
- **Phương pháp giải quyết bất đồng:** Đối chiếu bằng chứng và áp dụng guideline khi hai kết quả không thống nhất.
- **Người xác nhận ground truth cuối cùng:** Người có trách nhiệm xem xét và chốt nhãn chuẩn sau khi xử lý bất đồng.
- **Phiên bản guideline:** Phiên bản hướng dẫn làm căn cứ cho quá trình gán nhãn và giải quyết bất đồng.

Phạm vi mẫu kiểm thử được sử dụng để tính tỷ lệ double annotation phải được xác định và ghi rõ trong annotation protocol. Việc xác định nhãn chủ quan, cách đánh giá agreement và quy trình xử lý bất đồng cần được thống nhất trước khi triển khai gán nhãn chính thức.

Kết quả gán nhãn chỉ được sử dụng làm ground truth sau khi hoàn tất quy trình review và xác nhận theo guideline đã thống nhất.

### 6.4. Manifest dữ liệu

Mỗi tài liệu trong dataset cần có ít nhất:

| Trường | Mục đích |
|---|---|
| `document_id` | ID độc lập của tài liệu |
| `source_id` | Nguồn gốc |
| `original_document_id` | Nhóm tài liệu gốc để chống rò rỉ |
| `document_checksum` | Xác định nội dung tài liệu |
| `source_version` | Phiên bản nguồn |
| `language` | Ngôn ngữ |
| `document_type` | Loại hợp đồng |
| `license_or_consent` | Căn cứ quyền sử dụng |
| `annotation_version` | Phiên bản bộ nhãn |
| `annotator_id` | Người gán nhãn |
| `split` | Train/Validation/Test |
| `variant_id` | Biến thể layout/schema/context |
| `access_scope` | Phạm vi quyền truy cập |

Không đưa hợp đồng chứa dữ liệu cá nhân hoặc dữ liệu khách hàng lên repository công khai.

---

## 7. Phương án chia dữ liệu và chống rò rỉ – DATA-03

### 7.1. Phương án split áp dụng

Nhóm đề xuất tỷ lệ chia **70/10/20 khi có đúng 500 tài liệu độc lập** để làm phương án baseline cho thực nghiệm.

Đây là phương án kỹ thuật do nhóm đề xuất. PMP-56 cung cấp các ngưỡng và điều kiện dữ liệu làm căn cứ, không quy định trực tiếp tỷ lệ split 70/10/20.

| Tập dữ liệu | Tỷ lệ | Số lượng khi có đúng 500 tài liệu |
|---|---:|---:|
| Train | 70% | 350 |
| Validation | 10% | 50 |
| Test | 20% | 100 |
| Tổng | 100% | 500 |

Phương án trên được đề xuất làm baseline split cho trường hợp có đúng 500 tài liệu độc lập. Không giữ đồng thời phương án 70/15/15 như một phương án ngang hàng.

Nếu số lượng tài liệu thực tế khác 500, cần tính lại quy mô các tập, bảo đảm các ngưỡng dữ liệu bắt buộc và trình duyệt trước khi chạy thực nghiệm. Không tự điều chỉnh tỷ lệ sau khi xem kết quả test.

Tỷ lệ split không thay thế các điều kiện về số lượng tài liệu độc lập, độ đa dạng, test độc lập và unseen variants. Việc chia phải được kiểm tra đồng thời theo các điều kiện dữ liệu tương ứng trong PMP-56.

### 7.2. Nguyên tắc chống rò rỉ

1. Group theo tài liệu gốc/hồ sơ trước augmentation hoặc OCR.
2. Tất cả bản scan, bản chuyển đổi, bản sửa định dạng và biến thể của cùng tài liệu gốc phải thuộc cùng một split.
3. Chia dữ liệu trước augmentation.
4. Không để bản sao hoặc phiên bản gần giống của tài liệu xuất hiện ở train và test.
5. Giữ tối thiểu 5 biến thể layout/schema/context chưa xuất hiện trong train ở test.
6. Khóa manifest và split trước khi huấn luyện.
7. Không dùng test để chọn checkpoint, điều chỉnh threshold hoặc chọn cấu hình.
8. Mọi thay đổi split phải được ghi trong protocol và có phê duyệt.

### 7.3. Điều kiện khóa test

Tập test chỉ được mở khi:

- Có đủ tài liệu độc lập.
- Có quyền sử dụng.
- Có ground truth được con người xác nhận.
- Đã khóa manifest và checksum.
- Đã kiểm tra trùng lặp và rò rỉ.
- Đã xác định các biến thể unseen.
- Đã ghi nhận người chịu trách nhiệm quản lý test.

Nếu chưa đáp ứng các điều kiện trên, không được tạo tập test giả định để tuyên bố đủ số lượng.

---

## 8. Phương án model, baseline, ablation và đánh giá

### 8.1. Kiến trúc đề xuất

Theo PMP-39, kiến trúc AI-01 cần có hai thành phần:

1. **Clause/Span Extractor:** Nhận diện và trích xuất trường, điều khoản từ văn bản hợp đồng.
2. **Entity Linker:** Liên kết tên thực thể với vai trò tương ứng, ví dụ bên mua, bên bán, bên A, bên B.

Hai thành phần phải được huấn luyện hoặc fine-tune theo yêu cầu của dự án, có checkpoint và artifact riêng để truy vết.

Rule/regex chỉ được sử dụng làm baseline hoặc validator độc lập. Không được dùng rule/regex rồi tuyên bố đó là model tự xây dựng.

### 8.2. Backbone ứng viên

| Model | Thông tin khảo sát | License | Điểm mạnh | Rủi ro |
|---|---|---|---|---|
| `vinai/phobert-base-v2` | Model tiếng Việt; khoảng 135M tham số; tệp trọng số `pytorch_model.bin` khoảng 540 MB (đây là dung lượng tệp trọng số, không phải tổng dung lượng triển khai); yêu cầu word segmentation; model gated trên Hugging Face; giới hạn đầu vào cần quản lý theo model card/README. | AGPL-3.0; repository yêu cầu chấp thuận điều kiện truy cập tệp. | Phù hợp ngôn ngữ tiếng Việt, kích thước tương đối gọn. | Cần đánh giá tương thích license với add-on và phương án phân phối; cần kiểm tra điều kiện truy cập, sử dụng và phân phối. |
| `FacebookAI/xlm-roberta-base` | Model đa ngôn ngữ; được tiền huấn luyện trên dữ liệu CommonCrawl đa ngôn ngữ. | MIT. | Có khả năng xử lý ngôn ngữ đa dạng. | Tài nguyên lớn hơn; cần benchmark trên dữ liệu hợp đồng tiếng Việt thực tế. |

Nguồn kiểm tra:

- [PhoBERT-base-v2 – Hugging Face](https://huggingface.co/vinai/phobert-base-v2)
- [PhoBERT README](https://github.com/VinAIResearch/PhoBERT)
- [XLM-RoBERTa-base – Hugging Face](https://huggingface.co/FacebookAI/xlm-roberta-base)

**Lưu ý license:** License trên model card là thông tin của repository/model được công bố, không thay thế việc kiểm tra quyền sử dụng dữ liệu tiền huấn luyện, trọng số, mã nguồn, thư viện phụ thuộc và nghĩa vụ phân phối. PhoBERT AGPL-3.0 cần được đánh giá tương thích với license của add-on và phạm vi sử dụng. Chưa chọn model cuối cùng.

### 8.3. Baseline

| Baseline | Phương pháp | Mục đích |
|---|---|---|
| Baseline 1 | Keyword/regex extraction | Mốc đối chứng đơn giản, có thể giải thích |
| Baseline 2 | Model pretrained chưa fine-tune | Đánh giá khả năng của backbone trước khi nhóm huấn luyện |

Hai baseline phải chạy trên cùng split, cùng input, cùng schema và cùng bộ metric.

### 8.4. Ablation

| Ablation | Cấu hình | Thành phần bị loại bỏ/giới hạn | Mục đích |
|---|---|---|---|
| Ablation 1 | Frozen encoder, chỉ huấn luyện head | Không fine-tune encoder | Đánh giá đóng góp của fine-tuning |
| Ablation 2 | Model đầy đủ nhưng bỏ Entity Linker | Không liên kết thực thể với vai trò | Đánh giá đóng góp của Entity Linker |

Ablation 2 được xác định là **bỏ Entity Linker**, không đổi sang phương án khác khi chưa có phê duyệt.

Các cấu hình phải dùng cùng split, dữ liệu, metric và protocol để bảo đảm so sánh công bằng.

### 8.5. Metric và ngưỡng đánh giá

| Chỉ tiêu | Ngưỡng/yêu cầu | Trạng thái |
|---|---|---|
| Macro field/span F1 | ≥0,85 | Chưa đo |
| Mức cải thiện | ≥5 điểm phần trăm so với baseline mạnh nhất đã khóa | Chưa đo |
| Cell F1 | ≥0,75 nếu schema có trường dạng bảng nhiều dòng | Chưa đo; schema hiện tại chưa chốt trường bảng |
| Row alignment accuracy | Báo cáo nếu có dữ liệu dạng bảng | Chưa đo |
| Validator | Độc lập với model; kiểm tra ngày, currency, tổng tiền, số tiền bằng chữ | Chưa triển khai |
| Confidence/coverage | Báo cáo cùng khả năng abstain | Chưa đo |
| Confidence interval | CI 95% | Chưa đo |
| Slice evaluation | Báo cáo theo loại hợp đồng, độ dài, chất lượng scan và ca khó | Chưa đo |

Các giá trị trên là tiêu chí nghiệm thu, không phải kết quả thực nghiệm.

Không được tự giảm ngưỡng sau khi xem test. Nếu cần tiêu chí thay thế, phải có protocol được phê duyệt trước khi huấn luyện và đánh giá.

### 8.6. Validator độc lập

Validator phải chạy độc lập với model, tối thiểu kiểm tra:

- Định dạng ngày và quan hệ ngày ký/ngày hiệu lực.
- Tiền tệ và định dạng giá trị.
- Tổng tiền hoặc giá trị không hợp lệ.
- Mâu thuẫn giữa số tiền bằng chữ và số tiền dạng số.
- Quan hệ bên ký và vai trò.
- Span không khớp với nội dung nguồn.
- Thiếu page/span hoặc checksum/version.

Khi phát hiện lỗi, validator phải cảnh báo hoặc chặn áp dụng kết quả tùy mức độ. Không dùng validator để che giấu kết quả sai của model.

---

## 9. Ca khó và kết quả mong đợi – RQ-05

### 9.1. Ma trận ca khó

| Mã | Tình huống | Kết quả mong đợi | Cách đánh giá |
|---|---|---|---|
| HC-01 | Hợp đồng có nhiều bên ký | Tách đúng tên từng bên và vai trò | Kiểm tra F02/F03 |
| HC-02 | Phụ lục sửa đổi điều khoản | Xác định nội dung sửa và điều khoản gốc liên quan | Kiểm tra F13 và span |
| HC-03 | Số tiền bằng chữ khác số tiền dạng số | Phát hiện conflict, không tự chọn một giá trị | Validator cảnh báo |
| HC-04 | Ngày ký khác ngày hiệu lực | Trích xuất riêng từng ngày | Kiểm tra F05/F06 |
| HC-05 | Scan mờ hoặc chất lượng thấp | Cảnh báo, unknown hoặc abstained khi không đủ căn cứ | Không đoán nội dung |
| HC-06 | Trường thông tin không xuất hiện | Trả absent khi đã kiểm tra đủ phạm vi | Kiểm tra nhãn absent |
| HC-07 | Điều khoản bị phủ định hoặc có ngoại lệ | Trích xuất đúng ngữ cảnh và phủ định | Đối chiếu span |
| HC-08 | Điều khoản kéo dài nhiều trang | Trả span đầy đủ và đúng vị trí | Kiểm tra page/span |
| HC-09 | Nhiều thực thể có tên gần giống | Không nhầm thực thể và vai trò | Kiểm tra Entity Linker |
| HC-10 | Tài liệu có thông tin mâu thuẫn | Trả conflict và nguồn đối chiếu | Kiểm tra cảnh báo |

### 9.2. Ca kết hợp tối thiểu hai điều kiện khó

| Mã | Điều kiện kết hợp | Kết quả mong đợi |
|---|---|---|
| HC-C01 | Nhiều bên ký + người đại diện có tên gần giống | Tách đúng bên, người đại diện và vai trò |
| HC-C02 | Phụ lục sửa điều khoản + điều khoản gốc nằm ở trang khác | Truy vết đúng điều khoản gốc và nội dung sửa |
| HC-C03 | Số tiền bằng chữ khác số tiền số + tiền tệ không rõ | Không tự suy diễn; trả conflict hoặc abstained |
| HC-C04 | Scan mờ + ngày ký khác ngày hiệu lực | Không gán nhầm hai trường ngày |
| HC-C05 | Nghĩa vụ nhiều trang + điều khoản có phủ định | Giữ đúng ngữ cảnh và span đầy đủ |

### 9.3. Nguyên tắc đánh giá ca khó

- Có dữ liệu đầu vào và kết quả mong đợi được người đánh giá xác nhận.
- Không dùng output model làm đáp án chuẩn.
- Mỗi ca phải có ID, checksum và phiên bản.
- Ghi nhận trường hợp đúng, sai, thiếu, conflict và abstained.
- Không loại bỏ ca khó chỉ vì model cho kết quả thấp.
- Ca kết hợp phải thể hiện rõ ít nhất hai điều kiện khó trong cùng tài liệu.

Các ca trên là thiết kế test, chưa phải kết quả đã chạy.

---

## 10. Protocol thực nghiệm ban đầu – EXP-01

### 10.1. Mục tiêu

Đánh giá khả năng trích xuất của model trên tập test độc lập và so sánh công bằng với baseline, ablation.

### 10.2. Quy trình đề xuất

| Bước | Công việc | Artifact cần lưu |
|---|---|---|
| 1 | Xác minh quyền sử dụng và nguồn dữ liệu | Source manifest, license/consent |
| 2 | Kiểm tra trùng lặp và checksum | Dataset manifest, hash report |
| 3 | Gán nhãn và review ground truth | Annotation guideline, label files |
| 4 | Khóa split theo tài liệu gốc | Split manifest |
| 5 | Khóa cấu hình và metric trước train | `experiment_protocol.md` |
| 6 | Chạy baseline 1 và baseline 2 | Baseline configs, outputs, logs |
| 7 | Huấn luyện model chính | Train code, config, seed, checkpoint |
| 8 | Chạy hai ablation | Ablation configs, checkpoints |
| 9 | Đánh giá trên test độc lập | Metric report, CI 95%, slice report |
| 10 | Phân tích lỗi và tái lập | Error analysis, reproduction log |

### 10.3. Kiểm soát thực nghiệm

- Chỉ chọn checkpoint bằng validation.
- Không điều chỉnh threshold bằng test.
- Không dùng test để chọn kiến trúc hoặc siêu tham số.
- Nếu có yếu tố ngẫu nhiên, chạy tối thiểu ba seed theo protocol được duyệt.
- Báo cáo CI 95%, metric chính/phụ và phân tích theo slice.
- Lưu checksum dữ liệu, model, config và artifact.
- Ghi nhận mọi thay đổi protocol.
- Có khả năng chạy lại từ checkout sạch.
- Không sử dụng API AI bên ngoài hoặc cloud fallback.

### 10.4. Điều kiện kết thúc thực nghiệm

Chỉ được kết luận đạt khi:

1. Dataset hợp lệ và có quyền sử dụng.
2. Split đã khóa, không có leakage.
3. Có checkpoint và artifact đầy đủ.
4. Baseline và ablation chạy trên cùng điều kiện.
5. Metric đáp ứng ngưỡng đã duyệt.
6. Có phân tích lỗi, CI và slice evaluation.
7. Có test tích hợp và bằng chứng tái lập.
8. Reviewer kiểm tra artifact và kết quả.

PMP-47 chỉ đề xuất protocol; không xác nhận các điều kiện trên đã hoàn thành.

---

## 11. Human Review, Local-only và vận hành – RQ-08/RQ-09

### 11.1. Human Review – RQ-08

Kết quả AI phải được lưu thành đề nghị riêng, không ghi trực tiếp đè lên hợp đồng hoặc chứng từ gốc.

Luồng xử lý:

1. Người dùng chọn hồ sơ và tài liệu.
2. Máy chủ kiểm tra quyền truy cập.
3. Hệ thống chốt snapshot, version và checksum.
4. AI chạy trên snapshot hợp lệ.
5. Hệ thống hiển thị kết quả cùng page/span/confidence.
6. Người dùng xem, sửa, chấp nhận hoặc từ chối.
7. Khi chấp nhận, máy chủ kiểm tra lại quyền, version và validator.
8. Chỉ áp dụng khi tất cả điều kiện hợp lệ.
9. Ghi lại người quyết định, thời điểm, lý do và trace.

Khi từ chối:

- Bắt buộc ghi lý do.
- Chỉ lưu quyết định, lý do và trace.
- Không áp dụng kết quả AI.
- Không thay đổi chứng từ gốc.

AI không được:

- Tự ký hợp đồng.
- Tự từ chối hợp đồng.
- Tự thêm người ký.
- Tự đổi quyền.
- Tự xác nhận chữ ký thật.
- Tự kết luận hợp đồng có hiệu lực pháp lý.

### 11.2. Kiểm tra quyền và version

Kiểm tra quyền tại:

- Thời điểm tạo job.
- Thời điểm worker bắt đầu chạy.
- Thời điểm trả kết quả.
- Thời điểm người dùng chấp nhận kết quả.

Trước khi áp dụng phải xác minh:

- Người dùng còn quyền với hồ sơ.
- Tài liệu vẫn đúng version.
- Checksum không thay đổi.
- Schema vẫn đúng phiên bản.
- Validator xác nhận dữ liệu hợp lệ.
- Kết quả chưa hết hiệu lực.

Nếu nguồn đổi version hoặc quyền bị thu hồi, kết quả cũ phải chuyển trạng thái expired và không được áp dụng.

### 11.3. Local-only – RQ-09

Toàn bộ quy trình huấn luyện, suy luận, đánh giá và xử lý dữ liệu hợp đồng phải chạy trên hạ tầng nội bộ được xác định.

Không sử dụng:

- API AI bên thứ ba.
- Hosted inference API.
- Cloud fallback.
- Remote model judge.
- Dịch vụ gửi dữ liệu hợp đồng ra ngoài.
- Telemetry có chứa nội dung hợp đồng.

Không đưa PII hoặc hợp đồng khách hàng lên repository công khai.

### 11.4. Yêu cầu vận hành

| Thành phần | Yêu cầu |
|---|---|
| Job queue | Xử lý tác vụ dài ở nền |
| Idempotency | Gửi lại cùng request không tạo hiệu ứng trùng |
| Timeout | Có giới hạn thời gian xử lý |
| Retry | Có chính sách thử lại và giới hạn số lần |
| Failed state | Ghi nhận lỗi, mã lỗi và khả năng phục hồi |
| Version check | Kiểm tra nguồn trước khi trả và áp dụng kết quả |
| Permission check | Kiểm tra quyền ở server |
| Model registry | Lưu model version và checksum |
| Audit log | Truy vết người yêu cầu, người quyết định và thời điểm |
| Rollback | Không làm hỏng quy trình nghiệp vụ gốc khi AI lỗi |

Các timeout, retry limit và budget p50/p95 cần được xác định tại PMP-49 hoặc protocol được duyệt; PMP-47 không tự đặt các giá trị runtime chưa được đo.

---

## 12. Bằng chứng nghiệm thu và khả năng tái lập – RQ-10

### 12.1. Danh mục bằng chứng cần có ở giai đoạn AI hoàn chỉnh

| Nhóm | Artifact/bằng chứng | Điều kiện |
|---|---|---|
| Dataset | Manifest, nguồn, license/consent, checksum | Truy vết từng tài liệu |
| Annotation | Guideline, nhãn, người gán, version | Có ground truth độc lập |
| DATA-02 | Bằng chứng tối thiểu 20% mẫu kiểm thử đối với các nhãn chủ quan được hai người gán nhãn độc lập | Có agreement, phương pháp xử lý bất đồng và người xác nhận ground truth cuối cùng |
| DATA-03 | Split manifest và báo cáo leakage | Group theo tài liệu gốc |
| Model | Train code, config, loss, seed, checkpoint | Tái lập được |
| Model registry | Version, checksum, artifact | Truy vết được |
| Baseline | Kết quả hai baseline | Cùng điều kiện |
| Ablation | Kết quả hai ablation | Có cấu hình và log |
| Evaluation | Macro field/span F1, CI 95%, slices | Có test độc lập |
| Error analysis | Ít nhất 20 trường hợp lỗi | Có nguyên nhân và hướng xử lý |
| Integration | Tối thiểu 30 ca tích hợp | Có input, expected, actual, result |
| Local-only | Bằng chứng không gọi dịch vụ AI bên ngoài | Có cấu hình/log phù hợp |
| Human Review | Demo accept/reject, audit trace | Không sửa chứng từ khi reject |
| Reproduction | Hướng dẫn chạy từ checkout sạch | Có log và phiên bản môi trường |

### 12.2. Test matrix tối thiểu

| Nhóm test | Trường hợp cần kiểm tra |
|---|---|
| Happy path | Trích xuất thành công và có nguồn |
| Missing data | Trường vắng mặt |
| Low confidence | Abstained |
| Conflict | Dữ liệu mâu thuẫn |
| Hard cases | Nhiều bên, phụ lục, scan kém, tiền chữ khác số |
| Permission | Không có quyền |
| Version | Nguồn đổi version |
| Idempotency | Gửi request trùng |
| Timeout | Job quá thời gian |
| Retry | Worker lỗi và chạy lại |
| Model failure | Model down hoặc thiếu checkpoint |
| Human Review | Chấp nhận và từ chối |
| Concurrent accept | Hai người chấp nhận cùng kết quả |
| Audit | Truy vết quyết định |
| Local-only | Không có API AI ngoài |

### 12.3. Điều kiện tái lập

Một người khác trong nhóm phải có thể:

1. Checkout đúng commit.
2. Cài đặt môi trường theo hướng dẫn.
3. Kiểm tra checksum dữ liệu và model.
4. Chạy lại baseline hoặc thực nghiệm theo protocol.
5. Tái tạo báo cáo metric.
6. Kiểm tra kết quả accept/reject.
7. Kiểm tra lỗi và trạng thái failed.
8. Xác minh không có dữ liệu hợp đồng gửi ra dịch vụ ngoài.

PMP-47 chưa có các artifact thực nghiệm này. Đây là danh mục bàn giao cho giai đoạn tiếp theo, không phải điều kiện bắt buộc để báo cáo khảo sát G0 được nghiệm thu.

---

## 13. Tài nguyên phần cứng và khả năng vận hành

### 13.1. Cấu hình đã ghi nhận

Thông tin dưới đây là cấu hình máy của Nguyễn Huỳnh Thiên Phúc được ghi nhận trong khảo sát ban đầu ngày 21/12/2026. Cấu hình này cần được đối chiếu với thông tin hoặc bằng chứng gốc trước khi sử dụng làm căn cứ xác định máy huấn luyện.

| Thành phần | Cấu hình ghi nhận |
|---|---|
| CPU | Intel Core i3-1125G4 |
| RAM | 12 GB |
| GPU | GPU tích hợp |
| Bộ nhớ GPU | Shared memory khoảng 5,9 GB; không có VRAM riêng |
| Dung lượng ổ E còn trống | Khoảng 89 GB |

### 13.2. Đánh giá sơ bộ

| Hạng mục | Đánh giá |
|---|---|
| Đọc và tiền xử lý tài liệu | Có thể thử nghiệm ở quy mô nhỏ |
| Chạy model pretrained | Cần benchmark thực tế theo batch và độ dài input |
| Fine-tune model | Có rủi ro thiếu RAM/GPU và thời gian xử lý |
| Chạy nhiều job | Chưa có bằng chứng đáp ứng |
| Lưu dataset/checkpoint | Phải tính thêm dung lượng và phiên bản |
| Huấn luyện chính thức | Chưa đủ căn cứ xác nhận |

Cấu hình trên không phải xác nhận máy huấn luyện chính thức của nhóm. Chưa có benchmark thời gian, RAM, VRAM hoặc throughput thực tế.

### 13.3. Điều kiện cần xác nhận

- Máy huấn luyện chính thức.
- CPU, RAM, GPU và VRAM.
- Dung lượng lưu dataset và checkpoint.
- Thời gian huấn luyện dự kiến.
- Khả năng chạy inference nội bộ.
- Khả năng xử lý nhiều job.
- Cơ chế lưu và phục hồi checkpoint.

Các nội dung này cần được xác nhận trong PMP-49 trước khi bắt đầu huấn luyện.

---

## 14. Rủi ro và phương án giảm thiểu

| Mã | Rủi ro | Mức ảnh hưởng | Phương án xử lý |
|---|---|---|---|
| R-01 | Không đủ 500 tài liệu độc lập | Rất cao | Tiếp tục thu thập nguồn hợp pháp; không hạ ngưỡng |
| R-02 | Không có quyền sử dụng dữ liệu | Rất cao | Xác minh license/consent trước khi nhập dataset |
| R-03 | Dữ liệu tiếng Anh không phù hợp tiếng Việt | Cao | Giữ CUAD làm nguồn tham khảo hoặc phụ |
| R-04 | Dataset pháp luật hoặc NER bị nhầm thành dataset hợp đồng | Cao | Phân loại rõ VLQA và PhoNER_COVID19 |
| R-05 | Schema F01–F13 chưa được duyệt | Cao | Xác nhận chủ nghiệp vụ trước khi gán nhãn |
| R-06 | Nhãn không nhất quán | Cao | Guideline, double annotation và adjudication |
| R-07 | Rò rỉ dữ liệu giữa các split | Rất cao | Group theo tài liệu gốc, khóa manifest |
| R-08 | Model không đạt ngưỡng F1 | Cao | Baseline, ablation và phân tích lỗi |
| R-09 | License model không phù hợp | Cao | Đánh giá AGPL-3.0, MIT và phụ thuộc |
| R-10 | Phần cứng không đủ | Cao | Benchmark và xác định máy train chính thức |
| R-11 | Model dự đoán sai nhưng không abstain | Cao | Calibration, threshold và validator độc lập |
| R-12 | Nguồn hoặc quyền thay đổi | Cao | Version check và invalidation |
| R-13 | Job lỗi hoặc xử lý trùng | Trung bình/Cao | Queue, idempotency, retry và failed state |
| R-14 | Lộ dữ liệu hợp đồng | Rất cao | Local-only, ACL, manifest và kiểm soát truy cập |

---

## 15. Liên kết nhiệm vụ và kết luận Go/No-Go

### 15.1. Trạng thái các nhiệm vụ liên quan

| Nhiệm vụ | Quan hệ với PMP-47 | Trạng thái ghi nhận |
|---|---|---|
| PMP-39 | Đặc tả trực tiếp AI-01, schema và luồng MF-06 | Done; PR #23 merged |
| PMP-56 | Baseline chính sách G0, DEC-12 | Done; PR #20 merged |
| PMP-48 | AI-02, không thay thế dữ liệu hoặc tiêu chí AI-01 | Nhiệm vụ riêng |
| PMP-49 | Tiếp nối việc đánh giá điều kiện G0 và khả năng thực hiện | Nhiệm vụ tiếp theo |

PMP-39 đã Done và PR #23 đã merged. Tuy nhiên, trạng thái Done của PMP-39 không có nghĩa schema F01–F13 đã được chủ nghiệp vụ xác nhận. Schema vẫn cần được xác nhận theo các điều kiện Pending được ghi trong tài liệu đặc tả.

### 15.2. Đánh giá điều kiện hiện tại

| Hạng mục | Kết quả |
|---|---|
| Đặc tả nghiệp vụ AI-01 | Có PMP-39 |
| Chính sách G0 | Có PMP-56 đã Done và merged |
| Nguồn hợp đồng tiếng Việt đủ điều kiện | Chưa xác minh |
| Ngưỡng 500 tài liệu | Chưa đáp ứng |
| 20 biến thể | Chưa xác minh |
| 100 test độc lập | Chưa có |
| 5 biến thể unseen | Chưa có bằng chứng |
| Schema F01–F13 | Có đề xuất, chưa được xác nhận |
| Model cuối cùng | Chưa chọn |
| License và quyền sử dụng | Cần tiếp tục xác minh cho từng nguồn/model |
| Baseline và ablation | Có phương án, chưa chạy |
| Metric F1 | Chưa đo |
| Local-only runtime | Có yêu cầu, chưa kiểm thử |
| Human Review runtime | Có đặc tả, chưa kiểm thử |
| Artifact nghiệm thu | Chưa có |

### 15.3. Kết luận đề xuất

**CONDITIONAL GO CHO PHÂN TÍCH, THIẾT KẾ VÀ CHUẨN BỊ DỮ LIỆU.**

**NO-GO CHO HUẤN LUYỆN/FINE-TUNE AI-01 Ở THỜI ĐIỂM BÁO CÁO.**

Căn cứ:

1. PMP-39 đã hoàn thành đặc tả AI-01.
2. PMP-56 đã hoàn thành và được merge, cung cấp baseline chính sách G0.
3. Snapshot khảo sát ngày 21/12/2026 chưa xác minh được nguồn hợp đồng tiếng Việt có nhãn và quyền sử dụng đáp ứng ngưỡng tối thiểu 500 tài liệu.
4. Chưa có manifest, schema được duyệt và tập test độc lập.
5. Chưa xác định đầy đủ model, license, phần cứng và protocol thực nghiệm.
6. Chưa có checkpoint, baseline, ablation hoặc kết quả F1.

Có thể tiếp tục thiết kế schema, chuẩn bị guideline, xác minh nguồn dữ liệu và lập protocol. Không được bắt đầu huấn luyện chỉ dựa trên việc đã hoàn thành báo cáo khảo sát.

**Gate G0 toàn dự án: chưa Passed.** Quyết định cuối cùng thuộc người có thẩm quyền theo quy trình G0 và PMP-49.

---

## 16. Tài liệu tham chiếu

### 16.1. Tài liệu nội bộ

1. `Odoo/Sign/REQUIREMENTS.md` – Yêu cầu chức năng và AI-01.
2. `Odoo/AI_REQUIREMENTS_STANDARD.md` – Chuẩn dữ liệu và thực nghiệm AI.
3. `Odoo/Sign/CUSTOMIZATION.md` – Phạm vi tùy biến.
4. `Odoo/Sign/EXAMPLES.md` – Ví dụ nghiệp vụ.
5. `docs/SRS/PMP-39-SIG-UR-06.md` – Đặc tả AI-01.
6. `docs/SRS/PMP-56-Business-Policy-G0.md` – Chính sách G0.
7. Jira [PMP-47](https://dinhthanh413.atlassian.net/browse/PMP-47).
8. Jira [PMP-39](https://dinhthanh413.atlassian.net/browse/PMP-39).
9. Jira [PMP-56](https://dinhthanh413.atlassian.net/browse/PMP-56).

### 16.2. Nguồn dữ liệu và nghiên cứu

| Nguồn | Nội dung sử dụng | URL |
|---|---|---|
| CUAD v1 – Zenodo | Metadata dataset và license | https://zenodo.org/records/4595826 |
| CUAD research paper | Quy mô và phương pháp gán nhãn | https://arxiv.org/abs/2103.06268 |
| PhoBERT-base-v2 | Model card và license | https://huggingface.co/vinai/phobert-base-v2 |
| PhoBERT README | Thông tin kiến trúc, word segmentation và giới hạn đầu vào | https://github.com/VinAIResearch/PhoBERT |
| XLM-RoBERTa-base | Model card và license | https://huggingface.co/FacebookAI/xlm-roberta-base |
| VLQA | Dataset pháp luật tiếng Việt và thống kê nghiên cứu | https://arxiv.org/abs/2507.19995 |
| PhoNER_COVID19 | Nghiên cứu dữ liệu NER tiếng Việt | https://arxiv.org/abs/2104.03879 |

**Nguyên tắc trích dẫn:** Các con số công bố của dataset và thông tin model chỉ phản ánh tài liệu nguồn đã tham khảo. Việc mở được trang nguồn không đồng nghĩa nhóm đã tải, chạy, xác minh toàn bộ dữ liệu hoặc được phép sử dụng cho mọi mục đích.

---

## 17. Checklist đối chiếu feedback và nghiệm thu tài liệu

| Feedback/tiêu chí | Vị trí đáp ứng | Trạng thái |
|---|---|---|
| Đối chiếu PMP-56 đã Done và merged | §3, §15 | Đã cập nhật |
| Có RTM riêng cho đủ RQ-01 đến RQ-10 | §4.2 | Đã bổ sung |
| RQ-05 có ca khó, expected result và ca kết hợp | §9 | Đã bổ sung |
| RQ-08 có Human Review, ACL, version, validator | §11 | Đã bổ sung |
| RQ-09 có local-only, idempotency, retry, timeout, failed state | §11 | Đã bổ sung |
| RQ-10 có evidence, test matrix và reproduction | §12 | Đã bổ sung |
| 0/500 có snapshot và giới hạn diễn giải | §5.2 | Đã làm rõ |
| CUAD/VLQA/PhoNER_COVID19 được phân biệt đúng bản chất | §5.3, §14, §16.2 | Đã thống nhất |
| License PhoBERT/XLM-R được ghi rõ | §8.2 | Đã cập nhật |
| Split chỉ còn một phương án 70/10/20 khi đúng 500 | §7 | Đã thống nhất |
| Tỷ lệ 70/10/20 được xác định là phương án nhóm đề xuất | §7.1 | Đã làm rõ |
| Ablation 2 là bỏ Entity Linker | §8.4 | Đã thống nhất |
| PMP-39 Done, PR #23 merged nhưng schema chưa được duyệt | §15.1 | Đã làm rõ |
| DATA-02 double annotation được diễn đạt nhất quán | §6.3, §12.1 | Đã chỉnh sửa |
| Đường dẫn chuẩn AI được thống nhất | §1.1, §16.1 | Đã chuẩn hóa |
| Giữ đóng góp khảo sát ban đầu của Phúc | §18 | Đã ghi nhận |
| Một file chính thức, tránh trùng PR #30 | §1, §18 | Đã xác định; PR #30 chờ xử lý đóng |
| Không bịa kết quả huấn luyện/F1/checkpoint | Toàn tài liệu | Đã tuân thủ |
| Không tự xác nhận G0 Passed | §3, §15 | Đã tuân thủ |

---

## 18. Lịch sử bàn giao và Change Log

### 18.1. Nguyên tắc kế thừa

Báo cáo PMP-47 có hai giai đoạn đóng góp:

- **Nguyễn Huỳnh Thiên Phúc:** Thực hiện khảo sát ban đầu, tổng hợp nguồn dữ liệu, ghi nhận giới hạn và cung cấp nội dung bàn giao.
- **Nguyễn Quốc Tuấn:** Tiếp nhận, rà soát, đối chiếu chính sách PMP-56, bổ sung RTM, làm rõ nguồn dữ liệu, schema, split, baseline, ablation, protocol, rủi ro và hoàn thiện báo cáo.

Việc cập nhật không thay thế tác giả khảo sát ban đầu và không nhận các kết quả chưa kiểm chứng thành kết quả do người tiếp nhận thực hiện.

### 18.2. Phân biệt PR #30 và PR #47

| Nội dung | PR #30 | PR #47 |
|---|---|---|
| Vai trò | Báo cáo khảo sát ban đầu của Phúc | Bản chính thức được tiếp nhận và hoàn thiện |
| File | `docs/individual/phuc/PMP-47-AI01-Feasibility.md` | `docs/SRS/PMP-47-AI01-Feasibility.md` |
| Tác giả chính | Nguyễn Huỳnh Thiên Phúc | Nguyễn Quốc Tuấn |
| Mục đích | Lưu lại khảo sát và đóng góp ban đầu | Tài liệu chính thức phục vụ review và bàn giao |
| Tích hợp | Không tạo thêm bản chính thức song song | Là file chính thức duy nhất |

Không được xóa hoặc ghi đè lịch sử đóng góp của Phúc. Bản cá nhân chỉ giữ vai trò lịch sử/tham chiếu, không được xem là một báo cáo chính thức thứ hai.

**Trạng thái xử lý PR #30:**

PR #30 được giữ làm lịch sử khảo sát ban đầu và ghi nhận đóng góp của Nguyễn Huỳnh Thiên Phúc. PR #47 là đầu mối bàn giao chính thức của PMP-47.

Sau khi reviewer xác nhận PR #47 là bản cập nhật hiện hành, đề nghị tác giả PR #30 đóng PR cũ với lý do nội dung khảo sát đã được tiếp nhận và tổng hợp vào tài liệu chính thức tại PR #47. Không merge hai báo cáo thành hai tài liệu chính thức song song.

Việc đóng PR #30 không đồng nghĩa xóa lịch sử commit, nội dung khảo sát hoặc ghi nhận đóng góp của Phúc.

### 18.3. Làm rõ v0.2 ngày 21/12

Jira có bình luận của Phúc ngày 21/12/2026 báo cáo cập nhật v0.2 và các nội dung đã chỉnh sửa. Tuy nhiên, tại thời điểm reviewer kiểm tra, file trong PR #30 vẫn hiển thị v0.1.

Vì vậy:

- Ghi nhận v0.2 là phiên bản Phúc đã báo cáo trên Jira.
- Không khẳng định v0.2 đã được lưu trong GitHub nếu không có commit chứng minh.
- Giữ file PR #30 và lịch sử commit làm bằng chứng phiên bản thực tế trên GitHub.
- Không tự gán các thay đổi của Phúc thành commit của Tuấn.

### 18.4. Change Log

| Phiên bản | Ngày | Người thực hiện | Nội dung |
|---|---|---|---|
| v0.1 | 21/12/2026 | Nguyễn Huỳnh Thiên Phúc | Khởi tạo khảo sát nguồn dữ liệu và đánh giá tính khả thi AI-01. |
| v0.2 | 21/12/2026 | Nguyễn Huỳnh Thiên Phúc | Phiên bản được Phúc báo cáo trên Jira; PR #30 tại thời điểm review vẫn hiển thị file v0.1. |
| v0.3 | 28/12/2026 | Nguyễn Quốc Tuấn | Tiếp nhận và rà soát bàn giao; làm rõ phạm vi AI-01/AI-02 và giới hạn nguồn dữ liệu. |
| v0.4 | 28/12/2026 | Nguyễn Quốc Tuấn | Bổ sung schema F01–F13, nhãn, DATA-03, baseline, ablation, protocol và checklist. |
| v0.5 | 28/12/2026 | Nguyễn Quốc Tuấn | Đối chiếu PMP-56 v0.6 tại thời điểm review; cập nhật DEC-12, Conditional Go thiết kế và No-Go huấn luyện. |
| v0.6 | 30/12/2026 | Nguyễn Quốc Tuấn | Cập nhật theo feedback re-review: RTM đủ 10 RQ, ca khó RQ-05, Human Review RQ-08, Local-only RQ-09, evidence RQ-10; thống nhất split 70/10/20, cập nhật PMP-56 đã Done/merged, sửa lịch sử bàn giao, nguồn dữ liệu và thông tin nghiệm thu. |
| v0.7 | 30/12/2026 | Nguyễn Quốc Tuấn | Rà soát và cập nhật theo feedback: làm rõ split 70/10/20 là phương án nhóm đề xuất, chuẩn hóa đường dẫn `AI_REQUIREMENTS_STANDARD.md`, thống nhất nội dung DATA-02 và làm rõ trạng thái PR #30 so với PR #47. Tài liệu tiếp tục ở trạng thái Draft for Review, chờ reviewer kiểm tra và xác nhận. |
| v0.8 | 30/12/2026 | Nguyễn Quốc Tuấn | Chuẩn hóa toàn bộ nội dung: định dạng bảng nguồn dữ liệu, thống nhất PhoNER_COVID19 trong các mục liên quan, rà soát DATA-02, làm rõ điều kiện phần cứng và trạng thái bàn giao. |

**Lưu ý:** v0.8 là phiên bản nội dung được chuẩn bị để cập nhật. Chỉ ghi nhận là phiên bản đã có trên GitHub sau khi được commit lên branch và kiểm tra lại commit thực tế.

### 18.5. Thông tin bàn giao

- Jira: https://dinhthanh413.atlassian.net/browse/PMP-47
- File chính thức: `docs/SRS/PMP-47-AI01-Feasibility.md`
- PR hiện tại: https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/47
- PR khảo sát ban đầu của Phúc: https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/30
- PMP-39: https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/23
- PMP-56: https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/20

**Trạng thái bàn giao:** Draft for Review – chờ reviewer kiểm tra phiên bản v0.8 sau khi commit. Chưa tự xác nhận Approve, merge hoặc chuyển Jira PMP-47 sang Done.

---

## KẾT LUẬN CUỐI CÙNG

PMP-47 v0.8 đã tổng hợp phần khảo sát nguồn dữ liệu, đối chiếu yêu cầu AI-01, đánh giá khoảng thiếu dữ liệu và đề xuất phương án kỹ thuật ở mức G0.

Kết quả hiện tại là **Conditional Go cho phân tích, thiết kế và chuẩn bị dữ liệu; No-Go cho huấn luyện AI-01** do chưa xác minh đủ dữ liệu, quyền sử dụng và điều kiện thực nghiệm.

Báo cáo không khẳng định đã có 500 tài liệu, không khẳng định đã huấn luyện model, không tuyên bố đạt F1 và không tự xác nhận Gate G0 Passed.

Các quyết định còn Pending phải được tiếp tục xử lý theo PMP-56 và PMP-49. PR #47 là đầu mối tài liệu chính thức để reviewer kiểm tra; PR #30 giữ vai trò lịch sử đóng góp khảo sát ban đầu của Phúc và chờ xử lý đóng sau khi đầu mối chính thức được xác nhận.

Tài liệu được bàn giao cho Trần Đình Thành review và xác nhận trước khi chuyển PMP-47 sang Done.
