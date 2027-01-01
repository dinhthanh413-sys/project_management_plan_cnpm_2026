# PMP-21 – SIG-BR-05: Yêu cầu nghiệp vụ rà soát hợp đồng trước ký có hỗ trợ AI

## 1. Thông tin tài liệu

| Trường | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-21 |
| Mã yêu cầu nghiệp vụ | SIG-BR-05 |
| Dự án | Odoo 19 – Sign ERP – CNPM 2026 |
| Người thực hiện | Nguyễn Quốc Tuấn |
| Reviewer | Nguyễn Thiên Phúc |
| Phiên bản | v0.6 |
| Trạng thái tài liệu | Draft for Review |
| Ngày cập nhật | 01/01/2027 |
| Vị trí lưu | `docs/SRS/PMP-21-SIG-BR-05.md` |
| Pull Request | [PR #48](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/pull/48) |
| Trạng thái G0 | Chưa Passed |

## 2. Mục đích

Tài liệu xác định yêu cầu nghiệp vụ cho hai chức năng AI hỗ trợ rà soát hợp đồng trước ký, nhằm:

- Giảm công sức rà soát thông tin quan trọng và sai khác điều khoản.
- Giữ quyết định cuối cùng thuộc con người.
- Không gây gián đoạn quy trình Sign cốt lõi.

Tài liệu ở cấp yêu cầu nghiệp vụ. Tài liệu không huấn luyện model, không chọn dataset chưa có quyền sử dụng và không công bố metric hay kết quả runtime. Đặc tả chi tiết thuộc PMP-27/28 và PMP-38/39.

## 3. Căn cứ

| Nguồn | Vai trò | Ghi chú |
|---|---|---|
| `Odoo/Sign/REQUIREMENTS.md` mục 5, 13.1, 13.2 | Nguồn yêu cầu chính | Bản chuyển thể 16/12/2026 |
| `Odoo/AI_REQUIREMENTS_STANDARD.md` | Chuẩn dữ liệu, model, đánh giá, vận hành AI | Được PMP-47 dẫn chiếu; file chưa hiện diện trong cây `main` tại lần rà soát này nên các ngưỡng metric vẫn cần đối chiếu trực tiếp trước khi khóa |
| `docs/SRS/PMP-56-Business-Policy-G0.md` (PR #20, merged vào `main` ngày 30/12/2026) | Baseline chính sách hiện hành, DEC-12/13 và điều kiện dữ liệu AI | Dùng bản đã merge; không giữ tham chiếu v0.5/v0.6 cũ |
| PMP-27, PMP-28 (PR #42, #41) | Tài liệu liên quan MF-06, MF-07 | Số PR theo mô tả task; chưa đối chiếu nội dung |
| PMP-38, PMP-39 (PR #27, #23) | Đặc tả AI-02 và AI-01 | Merged theo snapshot 26/12/2026 trong PMP-56 |
| PR #36 | Bàn giao công việc | Số PR theo mô tả task, chưa đối chiếu nội dung; Tuấn tiếp nhận từ Phúc, giữ nguyên tác giả artifact đã hoàn thành |
| PMP-47, PMP-48, PMP-49 (PR #47, #32, #34) | Khả thi dữ liệu AI-01, AI-02 và tổng hợp G0 | Dùng các báo cáo feasibility liên quan làm căn cứ đối chiếu; trạng thái PR/Jira phải kiểm tra trực tiếp tại thời điểm review |

## 4. Bối cảnh, stakeholders và giá trị

### 4.1. Vấn đề

Rà soát thủ công trước ký tốn thời gian và phụ thuộc kinh nghiệm. Thông tin thiếu, mâu thuẫn, ngoại lệ trong phụ lục hoặc sai khác so với chính sách đã duyệt dễ bị bỏ sót.

### 4.2. Stakeholders

| Đối tượng | Nhu cầu và trách nhiệm |
|---|---|
| Người chuẩn bị hợp đồng | Cung cấp đúng phiên bản tài liệu, yêu cầu gợi ý |
| Người review được ủy quyền | Đối chiếu nguồn, sửa, chấp nhận hoặc từ chối gợi ý |
| Người ký | Xem thông tin được phép trước khi quyết định; chỉ chấp nhận gợi ý khi được ủy quyền riêng |
| Người phê duyệt playbook | Xác nhận điều kiện, phiên bản và hiệu lực playbook |
| Quản trị hệ thống | Cấu hình kỹ thuật; không mặc định được đọc nguồn hoặc chấp nhận kết quả |

### 4.3. Mục tiêu nghiệp vụ

| Mã | Mục tiêu |
|---|---|
| BR-05-01 | Giảm công sức kiểm tra thông tin hợp đồng |
| BR-05-02 | Hỗ trợ phát hiện nội dung thiếu hoặc mâu thuẫn |
| BR-05-03 | Hỗ trợ đối chiếu điều khoản với playbook đã duyệt |
| BR-05-04 | Bảo đảm truy xuất được nguồn, phiên bản và phiên xử lý |
| BR-05-05 | Giữ quyền quyết định của con người |
| BR-05-06 | Không làm gián đoạn quy trình cốt lõi |

## 5. Phạm vi

**Luồng:** SIG-MF-06 (AI-01) và SIG-MF-07 (AI-02) được kích hoạt tại SIG-MF-01 (chuẩn bị hồ sơ) và SIG-MF-03 (xem, quyết định ký). Xử lý theo lô chỉ chạy theo lịch và phạm vi đã duyệt (`REQUIREMENTS.md`, mục Kích hoạt của SIG-MF-06 và SIG-MF-07).

**Trong phạm vi:** trích thông tin và điều khoản; đối chiếu với playbook; hiển thị bằng chứng nguồn; human review; kiểm soát quyền và phiên bản; lưu dấu vết.

**Ngoài phạm vi:** huấn luyện model trong PMP-21; chọn dataset chưa có quyền; tự ký, tự từ chối, tự thêm người ký, tự sửa hợp đồng; kết luận chữ ký thật hoặc hiệu lực hợp đồng; tư vấn pháp lý. AI phải do nhóm tự xây dựng, tự huấn luyện và vận hành nội bộ; không sử dụng API AI bên ngoài hoặc dịch vụ AI đám mây cho huấn luyện, suy luận, đánh giá hoặc xử lý dữ liệu hợp đồng.

## 6. Yêu cầu AI-01 – Trích thông tin và điều khoản (SIG-UR-06, SIG-FR-06)

| Mã | Yêu cầu |
|---|---|
| BR-05-AI01-01 | Đầu vào là hợp đồng PDF/DOCX đúng phiên bản, schema bên ký/ngày/giá trị/nghĩa vụ đã duyệt, text và page span. Người yêu cầu phải có quyền với nguồn. |
| BR-05-AI01-02 | Trích các bên và vai trò, ngày ký, ngày hiệu lực, giá trị, nghĩa vụ, điều khoản quan trọng. Tách vai trò của bên với tên thực thể. |
| BR-05-AI01-03 | Mỗi kết quả có trường hoặc điều khoản, page/span và confidence. |
| BR-05-AI01-04 | Cảnh báo thiếu hoặc mâu thuẫn. Trường không xuất hiện được đánh dấu `absent`; khi không đủ căn cứ dự đoán thì `abstained`. Nếu không có đoạn trích, kết quả phải ghi rõ phạm vi đã kiểm tra (ví dụ trang, mục hoặc phần văn bản đã xử lý) và lý do không trích xuất được; không suy diễn `absent` từ việc không tìm thấy đoạn trích. |
| BR-05-AI01-05 | Xử lý được nhiều bên, phụ lục sửa điều khoản, số tiền bằng chữ khác bằng số, ngày ký khác ngày hiệu lực, bản quét kém, kể cả khi ít nhất hai điều kiện khó cùng xuất hiện. |

## 7. Yêu cầu AI-02 – Đối chiếu playbook (SIG-UR-07, SIG-FR-07)

| Mã | Yêu cầu |
|---|---|
| BR-05-AI02-01 | Đầu vào là điều khoản và playbook có phiên bản, loại hợp đồng, điều kiện kiểm tra do người có thẩm quyền xác nhận. Không áp dụng playbook chưa duyệt hoặc hết hiệu lực. |
| BR-05-AI02-02 | Mỗi điều kiện được gán một trong bốn nhãn ở bảng dưới. |
| BR-05-AI02-03 | Mỗi kết quả có điều kiện, nhãn dự đoán, đoạn hợp đồng nguồn, playbook span và confidence. |
| BR-05-AI02-04 | Khi playbook không áp dụng hoặc không đủ căn cứ, hệ thống không đưa ra kết luận phân loại đáng tin cậy. Kết quả có thể mang nhãn `Insufficient-context` khi xác định được trường hợp thiếu ngữ cảnh; nếu không đủ điều kiện dự đoán, tác vụ chuyển `abstained` và yêu cầu rà soát thủ công. Phải nêu rõ điều kiện/playbook đã kiểm tra và lý do không thể kết luận. |
| BR-05-AI02-05 | Xử lý được phủ định kép, ngoại lệ trong phụ lục, diễn đạt tương đương, playbook hết hiệu lực hoặc đổi phiên bản, thiếu ngữ cảnh, kể cả khi ít nhất hai điều kiện khó cùng xuất hiện. Khi phiên bản playbook thay đổi, kết quả AI-02 gắn với phiên bản cũ phải chuyển `expired`, không được chấp nhận hoặc áp dụng; muốn có kết quả mới phải tạo yêu cầu trên phiên bản playbook hiện hành. |

| Nhãn | Ý nghĩa |
|---|---|
| Compliant | Đáp ứng điều kiện |
| Deviation | Sai khác so với điều kiện |
| Missing | Thiếu nội dung cần có |
| Insufficient-context | Không đủ ngữ cảnh để kết luận |

## 8. Quy tắc nghiệp vụ chung

| Mã | Quy tắc |
|---|---|
| BRR-05-01 | Kiểm tra quyền tại máy chủ khi yêu cầu, khi tác vụ chạy và khi áp dụng kết quả. |
| BRR-05-02 | Mỗi kết quả gắn với snapshot đầu vào, phiên bản nguồn, schema hoặc playbook, phiên bản model và cutoff. |
| BRR-05-03 | Kết quả AI chỉ là đề nghị, lưu tách biệt với chứng từ gốc. |
| BRR-05-04 | Áp dụng kết quả phải qua kiểm tra quyền, phiên bản, validator và xác nhận của người được ủy quyền. |
| BRR-05-05 | AI không tự ký, từ chối, thêm người ký, sửa hợp đồng hoặc tư vấn pháp lý. |
| BRR-05-06 | Khi tài liệu nguồn, phiên bản playbook áp dụng hoặc quyền truy cập thay đổi/bị thu hồi, đề nghị AI cũ chuyển `expired`. Đề nghị `expired` không được chấp nhận hoặc áp dụng; muốn có kết quả mới phải tạo yêu cầu trên snapshot tài liệu, phiên bản playbook và quyền hiện hành. |
| BRR-05-07 | Model lỗi, timeout hoặc hết bộ nhớ thì tác vụ chuyển `failed`, lưu mã/lý do lỗi và thông tin truy vết phù hợp; thông báo không được trình bày như kết quả phân tích hợp lệ. Quy trình cốt lõi vẫn dùng được và người dùng có thể tiếp tục rà soát thủ công. |
| BRR-05-08 | Gửi lại hoặc retry không tạo hiệu ứng nghiệp vụ trùng; chấp nhận đồng thời chỉ áp dụng một lần. |
| BRR-05-09 | Người dùng từ chối hoặc sửa gợi ý phải ghi nhận lý do và người thực hiện. Phản hồi chỉ được đưa vào tập dữ liệu huấn luyện có phiên bản sau khi được kiểm tra quyền sử dụng, rà soát nội dung, xác nhận nhãn và phê duyệt theo quy trình quản lý dữ liệu. |
| BRR-05-10 | Giải pháp AI do nhóm tự xây dựng, tự huấn luyện và vận hành nội bộ. Toàn bộ hoạt động huấn luyện, suy luận, đánh giá và xử lý dữ liệu hợp đồng phải chạy trên hạ tầng nội bộ được xác định; nghiêm cấm sử dụng API AI bên ngoài hoặc dịch vụ AI đám mây cho bất kỳ hoạt động nào trong các phạm vi này. |

Trạng thái kết quả: proposed, abstained, failed, expired; sau human review là accepted hoặc rejected.

## 9. Yêu cầu dữ liệu, model và đánh giá

Các số liệu dưới đây là **yêu cầu phải đạt, chưa phải số đã thu thập hoặc kết quả đã đo**. Ngưỡng **chưa được khóa tại G0** vì G0 chưa Passed.

### 9.1. Quy mô và chia dữ liệu

| Nội dung | AI-01 | AI-02 | Nguồn |
|---|---|---|---|
| Tổng dữ liệu | ≥ 500 tài liệu/record, ≥ 20 biến thể | ≥ 2.000 đối tượng độc lập | `REQUIREMENTS.md` AI-01-RQ-03, AI-02-RQ-03 |
| Phân bố lớp trên toàn bộ dữ liệu | Không áp dụng | ≥ 100 đối tượng mỗi lớp nghiệp vụ | PMP-56 hiện hành, mục 9 (DATA-04) |
| Tập test | ≥ 100 đối tượng, gồm ≥ 5 biến thể chưa thấy | ≥ 30 mẫu mỗi lớp nghiệp vụ | AI-01: AI-01-RQ-03; AI-02: PMP-56 hiện hành, mục 9 (DATA-04) |
| Cách chia | Theo tài liệu gốc/hồ sơ, trước augment và OCR | Theo đối tượng nguồn; theo thời gian nếu có kết quả tương lai | AI-01-RQ-03, AI-02-RQ-03 |
| Nhãn | Span/field do người đọc hợp đồng gán; có absent | Bốn nhãn trên từng điều kiện, có rationale/source | AI-01-RQ-01, AI-02-RQ-01 |
| Gán đôi độc lập (DATA-02) | Tối thiểu 20% mẫu kiểm thử có nhãn chủ quan phải được hai người gán nhãn độc lập. | Tối thiểu 20% mẫu kiểm thử có nhãn chủ quan phải được hai người gán nhãn độc lập. | PMP-56 hiện hành, mục 9 (DATA-02); giữ tập Test đã được người đánh giá xác nhận, báo cáo agreement và xử lý bất đồng. |

Định nghĩa lớp nghiệp vụ, đơn vị đối tượng và cách ánh xạ bốn nhãn phải được xác nhận trước khi train.

### 9.2. Ngưỡng định lượng

| Metric | Ngưỡng | Nguồn |
|---|---|---|
| AI-01: Macro field/span F1 | ≥ 0,85 | Ngưỡng được dẫn từ yêu cầu/chuẩn AI; chưa xác minh trực tiếp trong file chuẩn trên `main` |
| AI-01: cell F1, kèm row alignment accuracy (nếu có bảng nhiều dòng) | cell F1 ≥ 0,75 | Ngưỡng tham chiếu; cần đối chiếu trực tiếp chuẩn AI trước khi khóa |
| AI-02: Macro-F1 | ≥ 0,75 | Ngưỡng được dẫn từ yêu cầu/chuẩn AI; chưa xác minh trực tiếp trong file chuẩn trên `main` |
| AI-02: recall từng lớp nghiệp vụ | ≥ 0,60 | Ngưỡng tham chiếu; cần đối chiếu trực tiếp chuẩn AI trước khi khóa |
| AI-02: ECE (nếu công bố xác suất) | ≤ 0,10 | Ngưỡng tham chiếu; cần đối chiếu trực tiếp chuẩn AI trước khi khóa |
| Cả hai: so với baseline mạnh nhất đã khóa | Cải thiện ≥ 5 điểm phần trăm | Ngưỡng tham chiếu; cần đối chiếu trực tiếp chuẩn AI trước khi khóa |

`REQUIREMENTS.md` (RQ-07) dẫn về mục 5 của chuẩn AI. Các giá trị trên không được xem là ngưỡng đã được xác nhận chỉ vì có nhắc trong tài liệu liên quan; cần đối chiếu trực tiếp bản `Odoo/AI_REQUIREMENTS_STANDARD.md` và ghi nhận phiên bản/commit nguồn trước khi khóa. Bản chuẩn chưa hiện diện trong cây `main` tại lần rà soát này. DEC-12/13 trong PMP-56 hiện hành quy định baseline nghiệp vụ và điều kiện dữ liệu, không thay thế việc xác minh nguồn metric.

Báo cáo kèm: CI, slices, calibration/coverage; riêng AI-02 thêm PR-AUC lớp hiếm và Brier/ECE.

### 9.3. Model, đối chứng và bằng chứng nghiệm thu

| Mã | Yêu cầu | Nguồn |
|---|---|---|
| BR-05-EV-01 | AI-01 fine-tune clause/span extractor và entity linker; AI-02 fine-tune clause–policy pair classifier/NLI, calibration và reject. Nộp mã huấn luyện, objective/loss, cấu hình, seed, checksum artifact và checkpoint/adapter đã thay đổi. | RQ-02 |
| BR-05-EV-02 | Hai baseline tối thiểu: AI-01 là keyword/regex và model nền chưa fine-tune; AI-02 là rule keyword và frozen NLI/model nền. So sánh trên cùng split, input và candidate pool; ít nhất hai ablation. Theo điều kiện của RQ-06: nếu baseline được liệt kê là một họ rule/model thì phải triển khai thêm đối chứng thống kê hoặc backbone đóng băng để đủ hai. | RQ-06 |
| BR-05-EV-03 | Mỗi chức năng: ≥ 30 ca tích hợp, ≥ 20 lỗi model được phân tích, dữ liệu test độc lập, chạy lại được từ checkout sạch, demo chấp nhận, từ chối và model down. Thiếu artifact hoặc một gate G0..G4 thì chưa đạt. | RQ-10 |

Dữ liệu phải có nguồn gốc, giấy phép hoặc sự đồng ý; không dựng test ngẫu nhiên để đủ số lượng. Ngưỡng không được tự hạ sau khi mở tập test.

## 10. Trạng thái gate và blocker

| Hạng mục | AI-01 (DEC-12) | AI-02 (DEC-13) |
|---|---|---|
| Thiết kế, chuẩn bị dữ liệu | Conditional Go | Conditional Go |
| Huấn luyện | **No-Go** | **No-Go** |
| Tình trạng dữ liệu theo nguồn khảo sát | **PMP-47 v0.8: 0/500 đã xác minh tại snapshot khảo sát nguồn công khai ngày 21/12/2026; không phải số liệu live hiện tại.** | **PMP-48 v0.4: chưa có dataset tiếng Việt được xác minh đáp ứng DATA-04; tài liệu không xác lập con số hiện trạng 0/2.000.** |
| Blocker khác | Chưa khóa schema, quyền dữ liệu, ngưỡng, protocol, máy | **Chưa có playbook tiếng Việt được duyệt**; chưa khóa lớp, quyền, protocol, compute |

- DEC-12 và DEC-13 là baseline phân tích/thiết kế PoC theo PMP-56 hiện hành, chưa thay thế phê duyệt chính thức của chủ nghiệp vụ. Gate G0 toàn dự án chưa Passed.
- Implementation nghiệp vụ còn Pending xác nhận của chủ nghiệp vụ.
- Gate G0 chưa Passed.
- Với AI-01, `0/500` chỉ là số đối tượng đủ điều kiện đã xác minh trong snapshot khảo sát nguồn công khai ngày 21/12/2026 được PMP-47 v0.8 ghi nhận; không được diễn giải thành số liệu hiện tại nếu chưa cập nhật manifest/snapshot mới. Với AI-02, PMP-48 v0.4 chỉ kết luận chưa có dataset tiếng Việt được xác minh đáp ứng DATA-04, không có căn cứ để ghi `0/2.000` như một phép đếm hiện trạng. Hai kết luận đều không có nghĩa là ngoài thực tế không tồn tại nguồn dữ liệu.

## 11. Tiêu chí chấp nhận

### 11.1. Tiêu chí nghiệm thu chức năng (từ đề, chưa đạt)

| Mã | Nội dung tóm tắt |
|---|---|
| SIG-AC-06 | AI-01 đáp ứng 10 RQ, ngưỡng Extraction khóa từ G0, ca khó có dữ liệu thật/benchmark phù hợp, 30 ca tích hợp, có checkpoint học được và so sánh baseline/ablation |
| SIG-AC-07 | AI-02 đáp ứng 10 RQ, ngưỡng Classification khóa từ G0, ca khó có dữ liệu thật/benchmark phù hợp, 30 ca tích hợp, có checkpoint học được và so sánh baseline/ablation |

Không nghiệm thu bằng prompt, screenshot hoặc output ghi cứng.

### 11.2. Tiêu chí nghiệm thu tài liệu PMP-21

| Mã | Tiêu chí |
|---|---|
| SIG-BR-05-AC-01 | Phân biệt rõ AI-01 và AI-02 về mục tiêu, đầu vào, đầu ra |
| SIG-BR-05-AC-02 | Mô tả đủ nguồn, phiên bản, quyền và người xác nhận |
| SIG-BR-05-AC-03 | Yêu cầu train/đánh giá được ghi là chưa đạt; không bịa dữ liệu, metric, kết quả |
| SIG-BR-05-AC-04 | RTM đủ UR, FR, MF, AC, RQ-01..10 và DEC |
| SIG-BR-05-AC-05 | Ghi blocker dữ liệu, playbook và trạng thái gate |
| SIG-BR-05-AC-06 | Không trùng phạm vi task khác; Reviewer khác Assignee xác nhận |

Tài liệu được chấp nhận không đồng nghĩa SIG-AC-06/07 đã đạt hoặc Gate G0 đã Passed.

## 12. Ma trận truy vết

### 12.1. Chuỗi truy vết chính

| BR | UR | FR | MF | AC | RQ | DEC |
|---|---|---|---|---|---|---|
| SIG-BR-05 | SIG-UR-06 | SIG-FR-06 | SIG-MF-06 (tại MF-01/03) | SIG-AC-06 | SIG-AI-01-RQ-01..10 | SIG-G0-DEC-12 |
| SIG-BR-05 | SIG-UR-07 | SIG-FR-07 | SIG-MF-07 (tại MF-01/03) | SIG-AC-07 | SIG-AI-02-RQ-01..10 | SIG-G0-DEC-13 |

### 12.2. Truy vết theo từng RQ

| RQ | Nội dung | AI-01 trong tài liệu | AI-02 trong tài liệu |
|---|---|---|---|
| RQ-01 | Dữ liệu và nhãn | AI01-01, mục 9.1 | AI02-01 (nguồn đầu vào/playbook), AI02-02 (nhãn), mục 9.1 |
| RQ-02 | Model tự học: mã huấn luyện, loss, config, seed, checkpoint | BR-05-EV-01, BRR-05-10 | BR-05-EV-01, BRR-05-10 |
| RQ-03 | Quy mô và split | Mục 9.1 | Mục 9.1 |
| RQ-04 | Output và giải thích | AI01-03, AI01-04, BRR-05-02 | AI02-03, AI02-04, BRR-05-02 |
| RQ-05 | Độ khó bắt buộc | AI01-05 | AI02-05 |
| RQ-06 | Hai baseline, so sánh công bằng, ≥ 2 ablation | BR-05-EV-02 | BR-05-EV-02 |
| RQ-07 | Chất lượng định lượng | Mục 9.2 | Mục 9.2 |
| RQ-08 | Gắn vào nghiệp vụ | Mục 5, BRR-05-03..05 | Mục 5, BRR-05-03..05 |
| RQ-09 | Chạy nội bộ và vận hành | BRR-05-06..08, 05-10 | BRR-05-06..08, 05-10 |
| RQ-10 | Ca tích hợp, phân tích lỗi, test độc lập, tái lập, demo | BR-05-EV-03, mục 11.1 | BR-05-EV-03, mục 11.1 |

Mã viết tắt AI01-xx, AI02-xx trong bảng tương ứng BR-05-AI01-xx, BR-05-AI02-xx.

### 12.3. Truy vết mục tiêu

| Mục tiêu | Yêu cầu và quy tắc | Tiêu chí |
|---|---|---|
| BR-05-01 | AI01-01..03 | SIG-AC-06 |
| BR-05-02 | AI01-04, AI01-05 | SIG-AC-06 |
| BR-05-03 | AI02-01..05 | SIG-AC-07 |
| BR-05-04 | BRR-05-02, 05-06 | SIG-AC-06, SIG-AC-07 |
| BR-05-05 | BRR-05-03..05, 05-09 | SIG-AC-06, SIG-AC-07 |
| BR-05-06 | BRR-05-07, 05-08 | SIG-AC-06, SIG-AC-07 |

## 13. Rủi ro và nội dung chờ xử lý

| Mã | Nội dung | Ảnh hưởng | Hướng xử lý | Trạng thái |
|---|---|---|---|---|
| P-05-01 | Chưa đủ dữ liệu có quyền sử dụng | Không huấn luyện, đánh giá được | Khảo sát và xác minh nguồn | Deferred |
| P-05-02 | Chưa có playbook được duyệt | Thiếu căn cứ cho AI-02 | Xác định người duyệt, phiên bản hóa | Deferred |
| P-05-03 | Chưa khóa ngưỡng, protocol, compute | Chưa thể mở G0 AI | Đối chiếu chuẩn AI, đo tài nguyên | Deferred |
| P-05-04 | Chưa có xác nhận của chủ nghiệp vụ | Implementation chưa được Go | Báo Leader thu thập xác nhận | Pending |
| P-05-05 | Chưa đối chiếu trực tiếp `AI_REQUIREMENTS_STANDARD.md` | Ngưỡng có thể lệch bản chuẩn | Đối chiếu trước khi nghiệm thu | Pending |
| P-05-06 | Kết quả AI bị hiểu là quyết định | Rủi ro nghiệp vụ, pháp lý | Ghi rõ là gợi ý, bắt buộc human review | Theo dõi |

## 14. Change Log

| Phiên bản | Ngày | Người cập nhật | Nội dung |
|---|---|---|---|
| v0.1 | 28/12/2026 | Nguyễn Quốc Tuấn | Bản nháp nội bộ đầu tiên, xây dựng khung yêu cầu nghiệp vụ BR-05. |
| v0.2 | 28/12/2026 | Nguyễn Quốc Tuấn | Bản nháp nội bộ: bổ sung RTM, MF-01/03, blocker dữ liệu và playbook, ngưỡng tham chiếu theo PMP-56, confidence của AI-01, baseline, ca tích hợp và trạng thái expired. |
| v0.3 | 28/12/2026 | Nguyễn Quốc Tuấn | Bản nháp nội bộ: hoàn thiện phân loại dữ liệu và tập test, bổ sung nguồn ngưỡng, yêu cầu bằng chứng cho RQ-02/06/10, điều kiện gán nhãn đôi AI-02, trạng thái expired và thông tin snapshot nguồn. |
| v0.4 | 28/12/2026 | Nguyễn Quốc Tuấn | Bản Draft for Review: hoàn thiện điều kiện sử dụng phản hồi làm dữ liệu huấn luyện; phân biệt absent, abstained và Insufficient-context; làm rõ điều kiện baseline theo RQ-06; tách truy vết đầu vào và nhãn tại RQ-01 của AI-02. |
| v0.5 | 31/12/2026 | Nguyễn Quốc Tuấn | Rà soát theo feedback PMP-21: cập nhật baseline PMP-56 đã merge; làm rõ DATA-02, hiệu lực kết quả khi playbook đổi phiên bản, phạm vi/lý do khi AI-01 không có đoạn trích và xử lý lỗi; sửa cách diễn giải nguồn số liệu 0/500 và loại bỏ phép ghi 0/2.000 chưa có căn cứ. |
| v0.6 | 01/01/2027 | Nguyễn Quốc Tuấn | Làm rõ BRR-05-10 và phạm vi AI: cấm sử dụng API AI bên ngoài hoặc dịch vụ AI đám mây trong huấn luyện, suy luận, đánh giá và xử lý dữ liệu hợp đồng; yêu cầu nhóm tự xây dựng, huấn luyện và vận hành nội bộ theo final review PR #48. |
