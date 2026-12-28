# PMP-47 – Khảo sát nguồn dữ liệu và đánh giá tính khả thi tại G0 của SIG-AI-01

## 1. Thông tin tài liệu

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Phân hệ | Sign |
| Mã nhiệm vụ | PMP-47 |
| Sprint | Sprint 2 |
| Chức năng đánh giá | SIG-AI-01 – Trích điều khoản và thông tin quan trọng trước ký |
| Liên quan | SIG-FR-06, SIG-MF-06, SIG-AC-06, SIG-AI-01-RQ-01 đến RQ-10 |
| Người tiếp nhận và hoàn thiện | Nguyễn Quốc Tuấn |
| Tác giả bản khảo sát ban đầu | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Trần Đình Thành |
| Hạn theo kế hoạch | 20/12/2026 (nộp trễ; đã báo Leader ngày 20/12/2026) |
| Ngày khảo sát nguồn công khai | 21/12/2026 |
| Ngày rà soát lại liên kết công khai | 28/12/2026 |
| Ngày tiếp nhận và rà soát bàn giao | 28/12/2026 |
| Phiên bản | v0.5 |
| Trạng thái | Draft |
| Gate | G0 – Pending |
| Phụ thuộc | PMP-39 (đặc tả AI-01; đầu vào yêu cầu), PMP-56 v0.6 (baseline chính sách đã đối chiếu tại §4.0); là đầu vào cho PMP-49 |

> **Quy ước trạng thái nguồn tin trong tài liệu này.** *Đã kiểm chứng*: thông tin đọc trực tiếp từ trang nguồn công khai tại ngày khảo sát. *Chưa kiểm chứng*: chưa mở được trang gốc hoặc chưa xác minh. *Cần nhóm xác nhận*: thông tin chỉ nhóm hoặc Leader mới cung cấp được. Tài liệu không chứa số liệu thực nghiệm vì chưa huấn luyện model nào.

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

Đánh giá tính khả thi tại G0 của SIG-AI-01: xác định nguồn dữ liệu hợp đồng có thể sử dụng hợp pháp, đối chiếu với chỉ tiêu của đề (tối thiểu 500 tài liệu/record độc lập, 20 biến thể, 100 đối tượng test, 5 biến thể chưa thấy), đề xuất schema, cách gán nhãn, cách chia dữ liệu chống rò rỉ, phương án model tự fine-tune, baseline, ablation, protocol thực nghiệm ban đầu và đề xuất Go/No-Go có căn cứ.

### 2.2. Phạm vi

| Nội dung | Có thực hiện |
|---|---|
| Khảo sát nguồn dữ liệu, giấy phép, quyền sử dụng, định dạng, mức phù hợp | Có |
| Đối chiếu chỉ tiêu dữ liệu với hiện có, nêu khoảng thiếu | Có |
| Đề xuất schema, nhãn, split, baseline, ablation, protocol | Có (mức đề xuất) |
| Đánh giá tài nguyên phần cứng ở mức sơ bộ | Có (phần đo thực tế sẽ bổ sung) |
| Thu thập dữ liệu, gán nhãn, huấn luyện, đo F1 | Không (ngoài phạm vi, thuộc G1–G2) |
| Kết luận Go/No-Go cuối cùng và tổng hợp tài nguyên chung | Không (thuộc PMP-49, Leader xác nhận) |
| Sử dụng API AI bên thứ ba | Không |

### 2.3. Nguyên tắc

- Không bịa dữ liệu, kết quả huấn luyện hoặc chỉ số đánh giá.
- Phân biệt số lượng hiện có đã xác minh với chỉ tiêu của đề.
- Thiếu dữ liệu đủ điều kiện thì ghi rõ nguyên nhân và phương án xử lý; kết luận No-Go hoặc Pending có căn cứ là hợp lệ, không dựng dữ liệu hoặc tập test ngẫu nhiên để đạt số lượng.

## 3. Tài liệu nguồn

**Nguồn bàn giao và nguyên tắc kế thừa:** Báo cáo v0.1 do Nguyễn Huỳnh Thiên Phúc lập là tài liệu gốc. Bản v0.5 do Nguyễn Quốc Tuấn tiếp nhận, rà soát và bổ sung; không thay thế tác giả khảo sát ban đầu, không xóa các kết quả khảo sát/giới hạn đã ghi nhận và không nhận các nội dung chưa được kiểm chứng thành kết quả của Tuấn. Lịch sử phiên bản được giữ tại §16.

| Mã | Tài liệu | Sử dụng |
|---|---|---|
| SRC-01 | REQUIREMENTS.md – Odoo Sign, mục 13.1 | SIG-AI-01-RQ-01 đến RQ-10, SIG-MF-06, SIG-AC-06 |
| SRC-02 | AI_REQUIREMENTS_STANDARD.md, mục 2 đến 8 | DATA-01..04, EXP-01..04, ngưỡng Extraction, SYS-01..05, LOCAL-01..03, G0–G4 |
| SRC-03 | CUSTOMIZATION.md – Odoo Sign, mục 4 | Yêu cầu fine-tune clause/span extractor và entity linker |
| SRC-04 | PMP-39-SIG-UR-06.md | Đặc tả AI-01, schema đề xuất, nhãn, ca khó |
| SRC-05 | PMP-56-Business-Policy-G0.md, v0.6, cập nhật 27/12/2026 | Baseline chính sách hiện hành dùng để đối chiếu SIG-G0-DEC-12, điều kiện AI-01, ngưỡng dữ liệu, split và trạng thái G0 |
| SRC-06 | Jira PMP-47 | Phạm vi và điều kiện nghiệm thu |

## 4. Đối chiếu yêu cầu SIG-AI-01 và khả năng đáp ứng hiện tại

### 4.0. Đối chiếu chính sách PMP-56 v0.6 – SIG-G0-DEC-12

Đã đối chiếu trực tiếp tài liệu `PMP-56-Business-Policy-G0.md`, phiên bản v0.6, cập nhật ngày 27/12/2026. Các nội dung liên quan trực tiếp đến AI-01 được ghi nhận như sau:

| Nội dung | Quy định/trạng thái trong PMP-56 v0.6 | Cách áp dụng trong PMP-47 v0.5 |
|---|---|---|
| Quyết định | `SIG-G0-DEC-12` – Chính sách AI-01; trạng thái **Adopted for PoC**. | Dùng làm baseline thiết kế/đánh giá PoC; không ghi là Decision Confirmed hoặc G0 Passed. |
| Phạm vi | SIG-AI-01 trích điều khoản và thông tin quan trọng trước ký; đầu vào PDF/DOCX đúng phiên bản; đầu ra field/clause, page/span, confidence. | Giữ đúng phạm vi AI-01, không mở rộng sang đối chiếu playbook của AI-02. |
| Dữ liệu | Tối thiểu 500 tài liệu/record; tối thiểu 20 biến thể; tối thiểu 100 đối tượng test; ít nhất 5 biến thể chưa thấy trong test; ground truth do người gán nhãn; trường không tồn tại phải có nhãn `absent`. | Giữ nguyên toàn bộ ngưỡng; không hạ chỉ tiêu để phù hợp nguồn hiện có. |
| Chia dữ liệu | Group theo tài liệu gốc/hồ sơ trước augment. Nếu đủ đúng 500: 70/10/20 = 350/50/100; giữ ít nhất 5 biến thể chưa thấy ở test; khóa trước train, không tự hạ sàn. | Cập nhật DATA-03 theo phương án 70/10/20 khi quy mô đúng 500; mọi thay đổi khác phải được duyệt và ghi trước trong protocol. |
| Model và đánh giá | Model do nhóm tự huấn luyện/fine-tune; baseline keyword/regex và model nền chưa fine-tune; hai ablation theo EXP-03. Macro field/span F1 ≥ 0,85; bảng nhiều dòng có cell F1 ≥ 0,75 và row alignment accuracy; validator độc lập; CI/slices, calibration/coverage; cải thiện ≥5 điểm phần trăm so baseline mạnh nhất đã khóa. | Ghi các ngưỡng là tiêu chí cần đạt, không phải kết quả đã đo. Không tự nhận model/backbone đề xuất là baseline đã chạy. |
| Kiểm thử tích hợp | Tối thiểu 30 ca. | Giữ 30 ca là điều kiện kiểm thử giai đoạn tương ứng, chưa có kết quả trong khảo sát G0. |
| Hiện trạng dữ liệu | PMP-56 v0.6 ghi nhận kết quả draft PR #30/#34: **0/500** tài liệu đủ điều kiện được xác minh. | Dùng 0/500 làm số hiện trạng tại snapshot PMP-56 v0.6; phân biệt với khảo sát nguồn công khai ngày 21/12/2026 của Phúc. |
| Trạng thái G0 | Conditional Go cho thiết kế và chuẩn bị dữ liệu; **No-Go huấn luyện**; schema, quyền dữ liệu, ngưỡng, máy và protocol chưa khóa đầy đủ; G0 chưa Passed. | PMP-47 không đề xuất bắt đầu huấn luyện; chỉ tiếp tục rà soát/chuẩn bị có điều kiện, không tự tuyên bố G0 Passed. |
| Vai trò | PMP-56 ghi Tuấn tiếp nhận, Phúc bàn giao; chủ nghiệp vụ xác nhận schema, nhóm kỹ thuật đánh giá tính khả thi. | Giữ Phúc là tác giả khảo sát gốc; Tuấn là người tiếp nhận/hoàn thiện. Quyết định cuối thuộc thẩm quyền được nêu trong PMP-56/PMP-49. |

**Phân biệt trạng thái:** `Adopted for PoC` nghĩa là Trưởng nhóm đã chọn phương án cho thiết kế đồ án/PoC; không đồng nghĩa `Decision Confirmed`, không thay xác nhận nghiệp vụ trước implementation và không có nghĩa `Gate G0 Passed`. PMP-56 v0.6 ghi rõ 13/13 quyết định Adopted for PoC, 0/13 có xác nhận chủ nghiệp vụ bên ngoài được ghi nhận; trạng thái tổng thể là Conditional Go cho thiết kế, implementation Pending và AI training No-Go.

**Kết luận đối chiếu:** PMP-47 v0.5 đã đồng bộ baseline AI-01 theo `SIG-G0-DEC-12` của PMP-56 v0.6. Các khoảng thiếu dữ liệu, schema và nguồn/quyền sử dụng vẫn phải được xử lý bằng bằng chứng và phê duyệt phù hợp; việc đồng bộ tài liệu không làm thay đổi trạng thái No-Go huấn luyện.

### 4.1. Đối chiếu SIG-FR-06, SIG-MF-06 và SIG-AC-06

| Mã | Nội dung theo SRC-01 | Đánh giá khả thi hiện tại |
|---|---|---|
| SIG-FR-06 | Hỗ trợ trích điều khoản và thông tin quan trọng trước ký bằng model sinh viên tự huấn luyện, có nguồn, đánh giá và kiểm tra quyền. | Phần chức năng và quyền đã đặc tả (PMP-39); phần model phụ thuộc dữ liệu và phần cứng, chưa đủ căn cứ. |
| SIG-MF-06 | Luồng 8 bước từ chọn hồ sơ và chốt snapshot đến lưu quyết định, chạy nội bộ, có queue, retry và abstain. | Luồng nghiệp vụ khả thi ở mức đặc tả; bước chạy checkpoint chưa có model. |
| SIG-AC-06 | Đáp ứng mười RQ, ngưỡng Extraction đã khóa, ca khó, 30 ca tích hợp, checkpoint học được, baseline và ablation. | Chưa đạt; chỉ kết luận được sau các gate G1 đến G4. |

## 5. Khảo sát nguồn dữ liệu

### 5.1. Phạm vi ngôn ngữ và loại hợp đồng

| Nội dung | Hiện trạng |
|---|---|
| Ngôn ngữ mục tiêu | Tiếng Việt (nhóm xác nhận). |
| Loại hợp đồng được hỗ trợ | **Chưa chốt trong tài liệu đầu vào.** REQUIREMENTS.md nêu Employees, Sales, Purchase là các nguồn nghiệp vụ liên quan, nhưng chưa đủ căn cứ để kết luận danh sách loại hợp đồng cụ thể đã được duyệt. PMP-56 v0.6 vẫn xếp loại hợp đồng được hỗ trợ vào nhóm nội dung cần xác nhận; không tự suy diễn từ tên module Employees, Sales, Purchase thành danh sách loại hợp đồng đã được duyệt. |
| Căn cứ để xác định | REQUIREMENTS.md mục liên phân hệ ghi Employees, Sales, Purchase là nguồn gửi hồ sơ cần ký; từ đó có thể suy ra các loại hợp đồng lao động, bán hàng, mua hàng, nhưng đây là suy luận, chưa phải quyết định đã được xác nhận. |
| Việc cần làm | Người có thẩm quyền xác nhận loại hợp đồng/ngôn ngữ và quyền dữ liệu theo PMP-56 v0.6 trước khi khóa schema và protocol. |

Mức đa dạng cần có để đạt chỉ tiêu: 20 biến thể layout, schema hoặc ngữ cảnh khác nhau, trong đó 5 biến thể chỉ xuất hiện ở tập test.

### 5.2. Các nguồn đã khảo sát

Ngày khảo sát: 21/12/2026. Kết quả dưới đây không chứng minh các nguồn khác không tồn tại.

| STT | Nguồn | Nội dung | Ngôn ngữ | Số lượng | Giấy phép | Mức phù hợp với AI-01 | Trạng thái |
|---|---|---|---|---|---|---|---|
| 1 | CUAD v1 (The Atticus Project) | Hợp đồng thương mại có nhãn 41 loại điều khoản, gán bởi chuyên gia pháp lý. | Tiếng Anh | 510 hợp đồng, hơn 13.000 nhãn, 25 loại hợp đồng | CC BY 4.0 | Một phần: không phải tiếng Việt; bộ nhãn là loại điều khoản, không trùng hoàn toàn với schema bên ký/ngày/giá trị/nghĩa vụ; hợp đồng từ nguồn Hoa Kỳ. | Đã kiểm chứng (Zenodo, arXiv 2103.06268) |
| 2 | VLSP 2016 và 2018 (NER tiếng Việt) | Nhận dạng tên người, tổ chức, địa điểm trong bài báo. | Tiếng Việt | Chưa xác minh | Chưa xác minh | Thấp: không phải hợp đồng; chỉ tham khảo cho thực thể chung. | Đã kiểm chứng mô tả (arXiv 2104.03879); số lượng và giấy phép chưa kiểm chứng |
| 3 | VLQA (hỏi đáp pháp luật tiếng Việt) | 3.129 câu hỏi pháp lý, tham chiếu khoảng 59.000 điều luật. | Tiếng Việt | 3.129 câu hỏi | Chưa xác minh; bài báo ghi dữ liệu sẽ được công bố sau | Không dùng cho trích xuất hợp đồng; tham khảo ngữ cảnh pháp lý. | Đã kiểm chứng mô tả (arXiv 2507.19995); phát hành và giấy phép chưa kiểm chứng |
| 4 | Hợp đồng tiếng Việt từ nhóm, giảng viên hoặc doanh nghiệp | Chưa có nguồn nào được xác nhận | Tiếng Việt | 0 (chưa có nguồn nào được xác nhận) | Chưa có | Phù hợp nhất nếu có và hợp pháp. | Chưa có nguồn tại ngày khảo sát 21/12/2026 |
| 5 | Mẫu hợp đồng công khai của cơ quan nhà nước hoặc cổng pháp luật | Các mẫu hợp đồng phổ biến. | Tiếng Việt | Chưa khảo sát | Chưa xác minh | Thấp về độ đa dạng: nhiều bản cùng khuôn mẫu không phải tài liệu độc lập; cần xác minh quyền sử dụng. | Chưa kiểm chứng |
| 6 | Dữ liệu tổng hợp tự sinh | Hợp đồng sinh từ mẫu và quy tắc. | Tiếng Việt | Tùy nhóm | Thuộc nhóm | Chỉ bổ sung train, stress test và fixture. Không dùng làm tập test chính (DATA-01). | Ghi nhận ràng buộc |

**Kết quả tìm kiếm:** trong lần khảo sát này chưa tìm thấy bộ dữ liệu công khai về hợp đồng tiếng Việt có nhãn trường hoặc span phù hợp với SIG-AI-01. Bài báo COVID-19 NER cho tiếng Việt (arXiv 2104.03879) ghi nhận tài nguyên NER tiếng Việt công khai khi đó chỉ gồm hai bộ VLSP 2016 và 2018, tập trung vào thực thể chung trong tin tức. Đây là bằng chứng gián tiếp về độ khan hiếm tài nguyên, không phải kết luận rằng không tồn tại bộ dữ liệu nào.

#### Định dạng và điều kiện sử dụng

| Nguồn | Định dạng | Điều kiện sử dụng | Trạng thái |
|---|---|---|---|
| CUAD v1 | Gói CUAD_v1.zip trên Zenodo (105,9 MB); bản phân phối lại trên IEEE DataPort ghi gồm PDF gốc, văn bản TXT và chú thích JSON kiểu SQuAD 2.0. | CC BY 4.0: được dùng và chia sẻ khi ghi công tác giả (The Atticus Project, Hendrycks và cộng sự). | Đã kiểm chứng (Zenodo, IEEE DataPort, Hugging Face) |
| Hợp đồng tiếng Việt của nhóm | Yêu cầu theo RQ-01: PDF hoặc DOCX đúng phiên bản. | Chưa có nguồn nào được xác nhận | Chưa có thông tin |
| VLSP 2016, 2018 | Chưa xác minh | Chưa xác minh | Chưa kiểm chứng |
| VLQA | Chưa xác minh | Chưa xác minh | Chưa kiểm chứng |

CUAD có 25 loại hợp đồng, nhưng "biến thể layout, schema hoặc context" theo chỉ tiêu của đề chưa được kiểm chứng; không tự quy đổi 25 loại hợp đồng thành 20 biến thể.

### 5.3. Đối chiếu chỉ tiêu với số lượng hiện có

| Chỉ tiêu | Yêu cầu của đề | Hiện có đã xác minh (hợp đồng tiếng Việt, có nhãn, hợp pháp) | Khoảng thiếu |
|---|---|---|---|
| Tài liệu/record độc lập | ≥ 500 | 0 | ≥ 500 |
| Biến thể layout/schema/context | ≥ 20 | 0 | ≥ 20 |
| Đối tượng test độc lập | ≥ 100 tài liệu/hồ sơ độc lập, không phải 100 trường hoặc 100 span | 0 | ≥ 100 |
| Biến thể chưa thấy trong test | ≥ 5 | 0 | ≥ 5 |
| Ground truth span/field do người gán, có nhãn absent | Có | Chưa có | Toàn bộ |
| Giấy phép hoặc consent cho từng nguồn | Có manifest | Chưa có | Toàn bộ |

Số "hiện có" bằng 0 nghĩa là tại ngày khảo sát 21/12/2026 chưa có nguồn nào được xác minh đồng thời đủ ba điều kiện (tiếng Việt, có nhãn ground truth phù hợp với F01–F13, và có quyền sử dụng hợp pháp). Đây không phải khẳng định rằng ngoài thực tế không tồn tại nguồn dữ liệu; nếu có bàn giao mới sau ngày khảo sát, phải kiểm tra giấy phép, nhãn, số tài liệu độc lập và cập nhật manifest trước khi sửa số liệu. Nếu nhóm bổ sung dữ liệu tại dòng 4 của bảng 5.2, cập nhật lại bảng này theo số lượng thật.

CUAD (tiếng Anh) có 510 hợp đồng nên về số lượng vượt ngưỡng 500, nhưng chỉ đáp ứng chỉ tiêu nếu người có thẩm quyền chấp thuận đổi ngôn ngữ mục tiêu và nếu schema được ánh xạ hợp lý; cả hai điều kiện chưa được xác nhận.

#### Khoảng thiếu về model và metric

| Hạng mục | Yêu cầu | Hiện tại | Khoảng thiếu |
|---|---|---|---|
| Checkpoint tự huấn luyện | Có, kèm mã train, cấu hình, seed, checksum (RQ-02) | Chưa có | Toàn bộ |
| Baseline | 2 | Chưa triển khai | 2 |
| Ablation | 2 | Chưa triển khai | 2 |
| Macro field/span F1 | ≥ 0,85 | Chưa đo | Chưa có số liệu |
| Cải thiện so với baseline mạnh nhất | ≥ 5 điểm phần trăm | Chưa đo | Chưa có số liệu |
| Ca tích hợp | ≥ 30 | 0 | 30 |
| Lỗi model được phân tích | ≥ 20 | 0 | 20 |
| Protocol thực nghiệm được duyệt | Có (EXP-01) | Bản đề xuất tại mục 10 | Cần Leader duyệt |

### 5.4. Các phương án xử lý khoảng thiếu dữ liệu

| Phương án | Nội dung | Điều kiện | Rủi ro |
|---|---|---|---|
| A | Thu thập hợp đồng tiếng Việt từ nguồn có giấy phép hoặc consent, tự gán nhãn. | Có nguồn hợp pháp; có người gán nhãn và hai người kiểm tra 20% (DATA-02). | Khó đủ 500 tài liệu độc lập, 20 biến thể và quỹ thời gian gán nhãn. |
| B | Dùng CUAD (tiếng Anh) làm dữ liệu chính, ánh xạ schema. | Leader hoặc người có thẩm quyền duyệt đổi ngôn ngữ mục tiêu trước khi huấn luyện. | Không phản ánh tiếng Việt; thay đổi phạm vi đề bài. |
| C | Kết hợp: CUAD để khởi tạo hoặc đánh giá phụ, dữ liệu tiếng Việt cho đánh giá chính. | Cả hai điều kiện của A và B. | Phức tạp; cần phân tách rõ vai trò từng nguồn. |
| D | Điều chỉnh ngưỡng hoặc phạm vi bằng tiêu chí thay thế. | Phải được duyệt tại G0 trước khi huấn luyện, không hạ sau khi xem kết quả test. | Có thể không được chấp thuận. |

Nhóm không tự chọn phương án. Việc chọn cần người có thẩm quyền xác nhận theo PMP-56 v0.6 và các mục DEC/PEN liên quan. Không suy diễn quyền sử dụng dữ liệu hoặc quyền bắt đầu huấn luyện từ một trạng thái Adopted for PoC nếu chưa kiểm tra đầy đủ điều kiện và quyết định liên quan.

## 6. Schema dữ liệu, nhãn và truy vết nguồn

### 6.1. Schema trích xuất đề xuất

**Căn cứ bàn giao:** PMP-39 v0.3 là đặc tả trực tiếp của SIG-AI-01. Tài liệu tự ghi trạng thái “Bản nháp v0.3” và nói rõ danh sách F01–F13 là đề xuất cần được duyệt tại G0. Vì vậy, PMP-47 giữ nguyên cấu trúc trường của Phúc để khảo sát dữ liệu, nhưng không nâng schema thành baseline đã Confirmed. PMP-38 là đặc tả SIG-AI-02, không dùng làm căn cứ thay thế schema AI-01.

Bảng dưới đây chép lại cấu trúc trường F01–F13 theo PMP-39 v0.3; đây là schema đề xuất, chưa phải danh sách trường đã được duyệt.

| Mã | Nhóm | Trường | Kiểu | Ghi chú liên quan dữ liệu/nhãn |
|---|---|---|---|---|
| F01 | Chung | Tên / số hiệu hợp đồng | text | Cần truy vết theo tài liệu và phiên bản gốc. |
| F02 | Bên ký | Tên thực thể từng bên | text | Phải tách riêng với vai trò bên ký. |
| F03 | Bên ký | Vai trò từng bên (bên A/B, bên bán/mua, ...) | enum/text | Bao gồm trường hợp hợp đồng nhiều bên. |
| F04 | Bên ký | Người đại diện, chức danh | text | Gắn đúng thực thể/đơn vị được đại diện. |
| F05 | Ngày | Ngày ký | date | Không đồng nhất với ngày hiệu lực. |
| F06 | Ngày | Ngày hiệu lực | date | Có thể khác ngày ký. |
| F07 | Ngày | Ngày hết hạn / thời hạn | date hoặc duration | Ghi nhận dạng ngày hoặc khoảng thời hạn theo nguồn. |
| F08 | Giá trị | Giá trị hợp đồng (số) | decimal | Cần validator độc lập. |
| F09 | Giá trị | Giá trị bằng chữ | text | Phục vụ đối chiếu trường hợp số tiền chữ khác số. |
| F10 | Giá trị | Tiền tệ | text | Không tự suy ra khi tài liệu không nêu. |
| F11 | Nghĩa vụ | Nghĩa vụ của từng bên | text (span) | Cần gắn đúng bên có nghĩa vụ. |
| F12 | Điều khoản | Điều khoản quan trọng (chấm dứt, phạt, bảo mật, luật áp dụng, gia hạn, ...) | text (span) | Danh mục loại điều khoản còn cần chốt. |
| F13 | Phụ lục | Phụ lục sửa điều khoản nào | text (span) | Ca khó: phụ lục sửa đổi điều khoản của bản gốc. |

Mỗi trường có thể ở trạng thái `extracted`, `absent` (không có trong hợp đồng), `abstained` (không đủ căn cứ để đề xuất) hoặc `conflict` (có mâu thuẫn). Output theo PMP-39 còn phải lưu `page`, `span`, `confidence`, `warnings` và thông tin snapshot/version liên quan. Nhãn `absent` không được dùng thay cho `abstained`; hai trạng thái có ý nghĩa khác nhau.

**Điểm còn Pending theo PMP-39:** người duyệt schema; danh mục F01–F13 và loại “điều khoản quan trọng”; có bổ sung trường dạng bảng (ví dụ lịch thanh toán) hay không; ngưỡng Extraction khả thi; timeout/retry/abstain và budget vận hành. Không gán nhãn chính thức trên schema này trước khi các quyết định cần thiết được xác nhận.

### 6.2. Hướng dẫn gán nhãn

| Nội dung | Đề xuất |
|---|---|
| Đơn vị gán | Span trong văn bản kèm số trang và vị trí, và giá trị chuẩn hóa của trường. |
| Trường không có | Nhãn `absent`, khác với "không tìm thấy". |
| Ca khó | Gán thêm cờ ca khó: nhiều bên, phụ lục sửa điều khoản, tiền chữ khác số, ngày ký khác ngày hiệu lực, scan kém. |
| Người gán | Người đọc hợp đồng, không dùng output model làm nhãn (DATA-02, RQ-01). |
| Kiểm tra chéo | Tối thiểu 20% mẫu có hai người gán độc lập, báo cáo agreement và cách xử lý bất đồng (DATA-02). |
| Công cụ | Công cụ gán nhãn chạy nội bộ; không đưa tài liệu khách hàng hoặc PII lên dịch vụ ngoài (DATA-01, LOCAL-01). |

### 6.3. Truy vết nguồn

Mỗi dòng dữ liệu ghi: mã tài liệu, phiên bản, checksum, nguồn, giấy phép, người gán, thời điểm, phiên bản schema. Tất cả nằm trong manifest dữ liệu (DATA-01).

## 7. Phương án chia dữ liệu và chống rò rỉ (DATA-03)

| Nội dung | Đề xuất |
|---|---|
| Đơn vị chia | Tài liệu gốc hoặc hồ sơ: mọi trang, đoạn và bản biến thể của một hợp đồng thuộc cùng một split. |
| Thứ tự | Chia train, validation, test trước augmentation, OCR biến thể, oversampling và học normalizer hoặc vocabulary. |
| Tỷ lệ và quy mô | PMP-56 v0.6 tại SIG-G0-DEC-12 quy định rõ: group theo tài liệu gốc/hồ sơ trước augment; nếu đủ đúng 500 tài liệu thì dùng 70/10/20 = 350/50/100, giữ ít nhất 5 biến thể chưa thấy trong test và khóa split trước khi train. Không áp dụng máy móc tỷ lệ 70/15/15 nếu làm tập test không đạt tối thiểu 100; không tự ý hạ ngưỡng hoặc thay tỷ lệ sau khi xem kết quả. |
| Biến thể chưa thấy | Giữ tối thiểu 5 biến thể layout/schema/nguồn chỉ ở tập test; không để các tài liệu cùng một biến thể hoặc bản sao cùng nguồn lọt sang train/validation. |
| Trùng lặp | Loại bản trùng hash; bản PDF khác tên nhưng cùng nội dung, bản dịch hoặc paraphrase cùng nguồn không chia sang cả train và test. |
| Cutoff | Mỗi feature có mốc thời gian; không dùng thông tin nhập sau cutoff làm đầu vào. |
| Tập test | Chỉ mở khi cấu hình đã khóa; không tune ngưỡng, chọn checkpoint hoặc sửa prompt bằng test. |
| Báo cáo | Lưu split IDs và hash để kiểm toán rò rỉ (G1). |

### 7.1. Hai phương án split cần chốt tại G0

| Phương án | Quy mô tối thiểu | Split minh họa | Ưu điểm | Điều kiện/rủi ro |
|---|---:|---|---|---|
| Baseline PMP-56 v0.6 khi có đúng 500 | 500 tài liệu độc lập | 70% train / 10% validation / 20% test → 350 / 50 / 100 | Đạt tối thiểu 100 test theo DEC-12; group theo tài liệu gốc/hồ sơ trước augment và giữ ≥5 biến thể chưa thấy ở test. | Khóa manifest/split trước train; nếu quy mô khác 500 hoặc đề xuất tỷ lệ khác, phải nêu rõ phép tính và được duyệt trước khi chạy. |

Cả hai phương án đều phải chia theo tài liệu/hồ sơ gốc trước augmentation; gom các bản scan, bản sửa, phụ lục và biến thể cùng nguồn vào một split để tránh leakage. Tối thiểu 5 biến thể chưa thấy phải được giữ riêng trong test và được định nghĩa rõ cách đếm biến thể. Bảng này là phân tích số học và đề xuất; chưa phải quyết định split đã được phê duyệt.

## 8. Phương án model, baseline, ablation và đánh giá

### 8.1. Phương án model (đề xuất)

Bài toán: trích xuất span và trường có cấu trúc từ văn bản dài; cần entity linker tách vai trò bên ký khỏi tên thực thể (RQ-02).

| Nội dung | Đề xuất |
|---|---|
| Hướng tiếp cận | Fine-tune tham số model nền có giấy phép phù hợp cho gán nhãn token hoặc span, kèm bước liên kết thực thể và vai trò; công bố backbone, phiên bản, phần đóng băng, phần học, số tham số học và checkpoint thay đổi (chuẩn AI, mục 2). |
| Xử lý văn bản dài | Cắt đoạn theo cửa sổ trượt, ghép kết quả theo page/span; cần thiết vì giới hạn độ dài đầu vào của encoder. |
| Validator độc lập | Kiểm tra định dạng ngày, currency và tổng tiền ngoài model (chuẩn AI, mục 5). |
| Abstain | Không đủ căn cứ thì trạng thái abstained; có calibration. |

### 8.2. Backbone ứng viên đã kiểm tra

| Backbone | Thông tin đã kiểm chứng | Lưu ý |
|---|---|---|
| vinai/phobert-base-v2 | 135 triệu tham số; huấn luyện trên 20GB Wikipedia và tin tức cộng 120GB văn bản OSCAR-2301; độ dài tối đa 256; đầu vào phải được tách từ trước; tệp trọng số khoảng 540 MB; giấy phép AGPL-3.0 (trang model trên Hugging Face). | Chuyên cho tiếng Việt. Giấy phép AGPL-3.0 cần xem tính tương thích với giấy phép add-on (manifest nêu LGPL-3); Leader xác nhận. Giới hạn 256 token buộc phải cắt đoạn. |
| FacebookAI/xlm-roberta-base | Giấy phép MIT; huấn luyện trên 2,5TB CommonCrawl đã lọc, 100 ngôn ngữ, danh sách ngôn ngữ có tiếng Việt; tệp trọng số khoảng 1,12 GB (trang model trên Hugging Face). | Đa ngôn ngữ nên có thể dùng khi dữ liệu gồm cả tiếng Anh và tiếng Việt. Số tham số và độ dài tối đa chưa kiểm chứng trong tài liệu này. |

So sánh sơ bộ: PhoBERT gọn hơn và chuyên tiếng Việt nhưng có ràng buộc giấy phép và độ dài; XLM-RoBERTa có giấy phép MIT và hỗ trợ đa ngôn ngữ nhưng tệp lớn hơn gấp đôi. Có thể dùng một backbone làm model đề xuất và backbone còn lại làm đối chứng khi so sánh. Quyết định cuối cùng thuộc G0 và PMP-49, sau khi biết phần cứng và giấy phép được xác nhận.

### 8.3. Baseline và ablation (đề xuất)

| Loại | Phương án | Căn cứ |
|---|---|---|
| Baseline 1 | Keyword/regex extraction. | RQ-06, EXP-02 |
| Baseline 2 | Model nền chưa fine-tune (đóng băng), cùng split, input, candidate pool. | RQ-06, EXP-02 |
| Ablation 1 | Đóng băng encoder, chỉ học phần đầu ra; so sánh với cấu hình fine-tune đã chọn. | EXP-03 |
| Ablation 2 | Tắt/bỏ entity linker để đo đóng góp của bước liên kết tên thực thể với party role. | EXP-03, RQ-02 |

Calibration/abstain có thể được phân tích thêm như thí nghiệm phụ; không gộp nhiều thay đổi vào một ablation khiến không xác định được thành phần nào tạo ra khác biệt.

Baseline và model đề xuất dùng cùng dữ liệu; không dùng dịch vụ ngoài cho một phía.

### 8.4. Đánh giá

| Nội dung | Yêu cầu |
|---|---|
| Metric chính | Macro field/span F1 ≥ 0,85 và hơn baseline mạnh nhất ≥ 5 điểm phần trăm. |
| Báo cáo | Metric overall và theo slice khó, confusion matrix, CI 95% bootstrap theo đơn vị độc lập, ba seed khi có ngẫu nhiên (EXP-04). |
| Bảng nhiều dòng | Cell F1 ≥ 0,75 và row alignment accuracy phải báo cáo nếu có bảng. |
| Phân tích lỗi | Tối thiểu 20 lỗi thực, tách phần lỗi dùng phát triển khỏi test cuối. |
| Ca tích hợp | Tối thiểu 30 ca theo SYS-05. |

Các ngưỡng là yêu cầu đề bài, chưa phải kết quả đo.

### 8.5. Khả năng đạt ngưỡng F1

Chưa thể đánh giá bằng số vì chưa có dữ liệu và chưa huấn luyện. Bài báo CUAD (arXiv 2103.06268) nhận xét hiệu năng phụ thuộc mạnh vào thiết kế model và lượng dữ liệu huấn luyện có nhãn; điều này gợi ý rủi ro lớn nhất nằm ở số lượng và chất lượng nhãn tiếng Việt. Nếu baseline mạnh nhất đã gần ngưỡng, cần tiêu chí thay thế được duyệt tại G0 (chuẩn AI, mục 5).

## 9. Tài nguyên phần cứng và vận hành (sơ bộ)

| Hạng mục | Thông tin | Trạng thái |
|---|---|---|
| CPU | 11th Gen Intel Core i3-1125G4 (4 nhân, 8 luồng) | Đã kiểm tra ngày 21/12/2026 |
| RAM | 12 GB | Đã kiểm tra ngày 21/12/2026 |
| GPU và VRAM | GPU tích hợp, bộ nhớ dùng chung 5,9 GB; không có VRAM riêng (không có GPU rời) | Đã kiểm tra ngày 21/12/2026 |
| Dung lượng đĩa | Ổ E: còn trống 89 GB | Đã kiểm tra ngày 21/12/2026 |
| Kích thước tệp trọng số backbone ứng viên | Khoảng 540 MB (phobert-base-v2, theo trang model) | Đã kiểm chứng |
| Thời gian và bộ nhớ huấn luyện thực tế | Cần đo; máy chạy huấn luyện chưa được chốt | Chưa đo |

Vận hành theo chuẩn AI: chạy nội bộ, không API ngoài, train và infer tách biệt, registry có version và checksum, queue có timeout và retry chống trùng (SYS-04, LOCAL-01..03). Ngân sách thời gian và phần cứng chốt tại G0 và PMP-49.

Cấu hình trên là máy của Phúc được ghi nhận trong lần khảo sát ngày 21/12/2026; đây không phải xác nhận máy huấn luyện chính thức của nhóm. Máy chạy huấn luyện chính thức vẫn chưa được chốt (PMP-49).

**Nhận xét sơ bộ (chưa đo):** máy không có GPU rời, nên huấn luyện encoder cỡ trăm triệu tham số hoàn toàn trên CPU nhiều khả năng chậm và bị giới hạn bởi RAM 12 GB. Các phương án cần thử đo trước khi kết luận: giảm độ dài đầu vào và kích thước batch, đóng băng phần lớn encoder (Ablation 1), dùng máy khác có GPU, hoặc điều chỉnh phạm vi tại G0. Đây là nhận định rủi ro, không phải kết quả đo.

### 9.1. Ước lượng thời gian và khả năng chạy nội bộ

Chưa có số đo thực tế. Cách ước lượng đề xuất:

| Công việc | Cách ước lượng | Trạng thái |
|---|---|---|
| Gán nhãn | Gán thử 10 hợp đồng, đo số giờ trên mỗi hợp đồng, nhân với số hợp đồng cần. | Chưa đo |
| Huấn luyện | Chạy thử một epoch trên mẫu nhỏ để đo thời gian mỗi epoch, RAM và bộ nhớ GPU dùng chung (nếu có); máy hiện tại không có VRAM rời. | Chưa đo |
| Suy luận nội bộ | Đo thời gian xử lý một hợp đồng nhiều trang trên máy của nhóm, chạy ngoại tuyến. | Chưa đo |
| Khả năng triển khai nội bộ | Chạy được không cần API ngoài, theo LOCAL-01..03; lưu bằng chứng mạng. | Đánh giá sau khi có số đo |

## 10. Protocol thực nghiệm ban đầu (EXP-01)

| Mục | Nội dung đề xuất |
|---|---|
| Câu hỏi nghiệp vụ | Trích thông tin và điều khoản quan trọng của hợp đồng kèm nguồn trước khi ký. |
| Target | Span và field theo schema đã duyệt, có nhãn absent. |
| Đơn vị dự đoán | Hợp đồng; kết quả theo từng trường. |
| Split | Theo mục 7; lưu split IDs và hash. |
| Metric chính, phụ | Macro field/span F1; precision, recall theo trường; calibration và coverage khi abstain. |
| Baseline | Theo mục 8.3. |
| Phương pháp đề xuất | Theo mục 8.1. |
| Không gian tuning | Ghi trước khi chạy; không tune bằng test. |
| Ngân sách | Theo mục 9, chốt tại G0. |
| Seed | Ba seed khi có ngẫu nhiên. |
| Ngưỡng triển khai | Theo mục 8.4, khóa tại G0. |
| Người review | Leader theo thẩm quyền. |

## 11. Rủi ro

| STT | Rủi ro | Ảnh hưởng | Biện pháp đề xuất |
|---|---|---|---|
| 1 | Không có bộ dữ liệu công khai hợp đồng tiếng Việt có nhãn. | Không đạt RQ-03. | Báo cáo trung thực; chọn phương án mục 5.4 qua G0. |
| 2 | Thiếu giấy phép hoặc consent cho hợp đồng thật. | Không được dùng dữ liệu. | Chỉ dùng nguồn có manifest và giấy phép; không đưa dữ liệu khách hàng lên dịch vụ ngoài. |
| 3 | Số tài liệu độc lập thấp, nhiều bản cùng khuôn mẫu. | Số liệu đánh giá phóng đại. | Đếm theo tài liệu gốc và biến thể layout, không đếm số trường. |
| 4 | Gán nhãn tốn thời gian và không nhất quán. | Chất lượng nhãn thấp. | Hướng dẫn nhãn rõ; hai người kiểm tra tối thiểu 20%. |
| 5 | Rò rỉ giữa train và test. | Kết quả đánh giá sai lệch. | Chia theo tài liệu gốc trước augmentation; audit hash. |
| 6 | Dữ liệu tổng hợp bị dùng làm test chính. | Không hợp lệ theo DATA-01. | Giới hạn dữ liệu tổng hợp ở train và stress test. |
| 7 | Giấy phép backbone không tương thích. | Không dùng được model. | Kiểm tra giấy phép trước khi chọn; Leader xác nhận. |
| 8 | Máy hiện có không có GPU rời (CPU i3-1125G4, RAM 12 GB). | Huấn luyện chậm hoặc không đủ bộ nhớ. | Đo thử như mục 9.1; cân nhắc máy khác hoặc điều chỉnh phạm vi tại G0 và PMP-49. |
| 9 | Không đạt F1 ≥ 0,85. | Không nghiệm thu. | Tiêu chí thay thế được duyệt tại G0 trước huấn luyện. |
| 10 | Schema chưa được duyệt. | Nhãn phải làm lại. | Chốt schema với người có thẩm quyền trước khi gán nhãn; đối chiếu quyết định và trạng thái tương ứng trong PMP-56 v0.6; không dùng trạng thái của phiên bản cũ thay cho baseline hiện hành. |
| 11 | Hợp đồng thật chứa dữ liệu cá nhân hoặc thông tin mật. | Vi phạm quyền sử dụng; lộ dữ liệu. | Ẩn danh hóa trước khi gán nhãn; không đưa tài liệu hạn chế lên repo công khai (DATA-01); chỉ xử lý nội bộ. |
| 12 | Thiếu thời gian gán nhãn và huấn luyện so với lịch sprint. | Không kịp các gate. | Đo thời gian bằng gán thử và chạy thử (mục 9.1); điều chỉnh phạm vi qua G0. |

## 12. Kết luận và đề xuất Go/No-Go

**Kết luận tại bản v0.5: CONDITIONAL GO CHO THIẾT KẾ VÀ CHUẨN BỊ DỮ LIỆU; NO-GO CHO HUẤN LUYỆN AI-01.** Kết luận này đồng bộ với `SIG-G0-DEC-12` và trạng thái Gate G0 trong PMP-56 v0.6. PMP-56 ghi nhận 0/500 tài liệu đủ điều kiện được xác minh tại snapshot báo cáo; khảo sát nguồn công khai của Phúc ngày 21/12/2026 cũng chưa tìm thấy bộ hợp đồng tiếng Việt có nhãn phù hợp. Do đó, chưa có căn cứ bắt đầu huấn luyện/fine-tune.

Căn cứ:
- Chỉ tiêu AI-01 vẫn là ≥500 tài liệu/record độc lập, ≥20 biến thể, ≥100 đối tượng test và ≥5 biến thể chưa thấy trong test; hiện trạng đủ điều kiện được xác minh là 0/500 theo PMP-56 v0.6.
- CUAD có 510 hợp đồng và hơn 13.000 nhãn nhưng bằng tiếng Anh, không thay thế trực tiếp nguồn hợp đồng tiếng Việt và schema AI-01.
- PMP-56 v0.6 đã chốt split 70/10/20 = 350/50/100 nếu có đúng 500 tài liệu; phải group theo tài liệu gốc/hồ sơ trước augment và giữ ≥5 biến thể chưa thấy trong test.
- Baseline và tiêu chí đánh giá đã được xác định ở cấp chính sách nhưng chưa có kết quả chạy: keyword/regex và model nền chưa fine-tune; hai ablation; Macro field/span F1 ≥0,85; cell F1 ≥0,75 nếu có bảng nhiều dòng; row alignment accuracy; validator độc lập; CI/slices, calibration/coverage và mức cải thiện ≥5 điểm phần trăm so baseline mạnh nhất đã khóa.
- Máy của Phúc (i3-1125G4, RAM 12 GB, không có GPU rời) chỉ là cấu hình quan sát ngày 21/12/2026; chưa phải máy huấn luyện chính thức và chưa có phép đo thời gian/bộ nhớ huấn luyện.
- Schema, quyền dữ liệu, loại hợp đồng, máy chạy và protocol vẫn cần được xác nhận/khóa theo đúng thẩm quyền; Adopted for PoC không đồng nghĩa Decision Confirmed hoặc G0 Passed.

Điều kiện để xem xét chuyển trạng thái huấn luyện từ No-Go:
1. Có nguồn dữ liệu hợp pháp, manifest và bằng chứng license/consent; đạt đủ 500 tài liệu độc lập và các chỉ tiêu biến thể/test.
2. Schema AI-01 và hướng dẫn gán nhãn được người có thẩm quyền duyệt; nhãn `absent` và quy tắc abstain/conflict được xử lý nhất quán.
3. Khóa split theo PMP-56 v0.6: đúng 500 thì 70/10/20 = 350/50/100; group theo tài liệu gốc/hồ sơ trước augment; ≥5 biến thể chưa thấy trong test.
4. Chốt backbone, baseline, hai ablation, metric, CI/slices và experiment protocol trước khi mở test; không dùng kết quả test để điều chỉnh ngược protocol.
5. Xác định máy huấn luyện và đo thời gian, RAM/VRAM, dung lượng; bảo đảm vận hành local, không dùng API AI bên ngoài.
6. PMP-49 tổng hợp bằng chứng và trình người có thẩm quyền xem xét; chỉ thay đổi trạng thái khi có quyết định hợp lệ.

PMP-47 cung cấp đánh giá riêng cho AI-01 và đầu vào cho PMP-49; không tự phê duyệt Go/No-Go cuối cùng, không tự chuyển G0 sang Passed và không ghi nhận kết quả huấn luyện chưa tồn tại.

## 13. Liên kết với các nhiệm vụ khác

| Nhiệm vụ | Quan hệ và ranh giới phạm vi |
|---|---|
| PMP-39 (SIG-AI-01) | Đặc tả trực tiếp cho PMP-47: F01–F13, `extracted/absent/abstained/conflict`, page/span/confidence, clause/span extractor, entity linker, validator và luồng người dùng review. Bản được bàn giao là Draft v0.3; các quyết định schema còn Pending. |
| PMP-38 (SIG-AI-02) | Đặc tả chức năng đối chiếu từng clause hợp đồng với playbook đã duyệt; nhãn nghiệp vụ `compliant`, `deviation`, `missing`, `insufficient-context`; đầu ra kèm source clause, playbook span, confidence và trạng thái đề nghị/abstain. Đây là bài toán khác AI-01; không lấy các nhãn hoặc playbook schema của PMP-38 để thay thế F01–F13. |
| PMP-48 (AI-02 feasibility) | Khảo sát dữ liệu cho nhánh AI-02 theo PMP-38. Nếu AI-01 và AI-02 dùng chung một tài liệu/nguồn, phải khai báo rõ phần dùng chung, quyền sử dụng và mục đích; không cộng một tài liệu nhiều lần để đạt chỉ tiêu độc lập của từng nhánh. |
| PMP-49 | Tổng hợp dữ liệu, phần cứng, rủi ro và kết luận Go/No-Go G0 của cả hai nhánh dựa trên PMP-47 và PMP-48. |
| PMP-56 | Đã đối chiếu trực tiếp v0.6: SIG-G0-DEC-12 Adopted for PoC; Conditional Go thiết kế/chuẩn bị dữ liệu, No-Go huấn luyện; 0/500 dữ liệu đủ điều kiện được xác minh tại snapshot. |

## 14. Tài liệu tham chiếu

| STT | Nguồn | Liên kết |
|---|---|---|
| 1 | CUAD v1, Zenodo | https://zenodo.org/records/4595826 |
| 2 | Hendrycks và cộng sự, CUAD: An Expert-Annotated NLP Dataset for Legal Contract Review | https://arxiv.org/abs/2103.06268 |
| 3 | vinai/phobert-base-v2, Hugging Face | https://huggingface.co/vinai/phobert-base-v2 |
| 4 | VLQA: Vietnamese Dataset for Legal Question Answering | https://arxiv.org/abs/2507.19995 |
| 5 | COVID-19 Named Entity Recognition for Vietnamese | https://arxiv.org/abs/2104.03879 |
| 6 | FacebookAI/xlm-roberta-base, Hugging Face | https://huggingface.co/FacebookAI/xlm-roberta-base |
| 7 | PhoBERT README (thông số 135M, max length 256, pretraining và license) | https://github.com/VinAIResearch/PhoBERT/blob/master/README.md |
| 8 | REQUIREMENTS.md, AI_REQUIREMENTS_STANDARD.md, CUSTOMIZATION.md của phân hệ Sign | Tài liệu nội bộ của đề; cần đối chiếu đúng phiên bản repo khi nộp |

**Kết quả kiểm tra liên kết ngày 28/12/2026:** các trang Zenodo CUAD, arXiv CUAD, Hugging Face PhoBERT-base-v2, Hugging Face XLM-RoBERTa-base và arXiv VLQA đã mở được. Zenodo xác nhận CUAD v1 có 510 hợp đồng thương mại, hơn 13.000 nhãn và giấy phép CC BY 4.0. Trang PhoBERT-base-v2 hiển thị giấy phép AGPL-3.0 và yêu cầu chấp thuận điều kiện truy cập tệp; README của PhoBERT xác nhận 135M tham số, max length 256 và yêu cầu word segmentation. Trang XLM-RoBERTa-base hiển thị MIT. Việc mở được trang không đồng nghĩa dataset/model đã được nhóm tải, chạy, hoặc được duyệt đưa vào sản phẩm.

## 15. Checklist nghiệm thu tài liệu

| Nội dung | Trạng thái |
|---|---|
| Đối chiếu SIG-FR-06, MF-06, AC-06 và 10 RQ | Draft |
| Khảo sát nguồn dữ liệu, giấy phép | Draft (chưa có nguồn hợp đồng tiếng Việt nội bộ) |
| Bảng chỉ tiêu và hiện có và khoảng thiếu | Draft |
| Schema, nhãn, truy vết nguồn | Draft |
| Phương án chia dữ liệu chống rò rỉ | Draft |
| Phương án model, baseline, ablation, đánh giá | Draft |
| Bảng khoảng thiếu về model và metric | Draft |
| Tài nguyên phần cứng | Draft (đã có cấu hình máy của Phúc; cần đo thực tế) |
| Ước lượng thời gian và chạy nội bộ | Pending (cần đo) |
| Protocol thực nghiệm ban đầu | Draft |
| Đề xuất Go/No-Go và điều kiện bổ sung | Đã đồng bộ PMP-56 v0.6: Conditional Go thiết kế/chuẩn bị dữ liệu; No-Go huấn luyện |
| Không bịa dữ liệu hoặc chỉ số | Đã tuân thủ |
| Tích hợp vào PMP-49 | Pending |
| Reviewer xác nhận | Pending |
| Gate G0 Passed | Chưa xác nhận; chỉ có thể cập nhật theo quyết định G0 trong PMP-56 v0.6/PMP-49 |

### 15.1. Đối chiếu checklist feedback reviewer PMP-47

| Nội dung reviewer yêu cầu kiểm tra | Phần đáp ứng trong bản này | Kết quả rà soát |
|---|---|---|
| Bảng chỉ tiêu/hiện có (mục 5.3) nhất quán với kết luận (mục 12) | §5.3 và §12 | Nhất quán: số hiện có 0 chỉ áp dụng cho dữ liệu hợp đồng tiếng Việt đã xác minh đồng thời đủ nhãn và quyền; khoảng thiếu ≥500, ≥20 biến thể, ≥100 test và ≥5 biến thể chưa thấy. Kết luận ghi chưa đủ căn cứ để đề xuất Go cho huấn luyện, không tuyên bố toàn bộ nguồn dữ liệu không tồn tại. |
| Nguồn và liên kết mở được, đúng nội dung | §5.2, §8.2, §14 | Các URL công khai trong §14 đã được mở kiểm tra lại ngày 28/12/2026; CUAD xác nhận 510 hợp đồng thương mại, hơn 13.000 nhãn và CC BY 4.0. VLQA là QA pháp luật, không phải hợp đồng; giấy phép/phát hành cần được xác minh riêng. |
| Ngưỡng, DATA, EXP khớp `AI_REQUIREMENTS_STANDARD.md` | §5.3, §6.2–6.3, §7, §8.3–8.4, §10 | Đã đối chiếu PMP-56 v0.6 §6.12: 70/10/20 nếu đúng 500, group theo tài liệu gốc/hồ sơ trước augment, ≥5 biến thể unseen trong test; baseline keyword/regex và model nền chưa fine-tune; hai ablation; Macro field/span F1 ≥0,85; cell F1 ≥0,75 nếu có bảng nhiều dòng và row alignment accuracy; validator độc lập; CI/slices, calibration/coverage; cải thiện ≥5 điểm phần trăm so baseline mạnh nhất đã khóa; ≥30 ca tích hợp. Đây là tiêu chí chưa đo, không phải kết quả thực nghiệm. |
| Có số liệu/kết quả nào chưa kiểm chứng bị trình bày như sự thật không | §5.2–5.3, §8.2, §9, §12 | Không ghi kết quả huấn luyện/F1/checkpoint. Số 0 là số nguồn đủ điều kiện đã xác minh trong phạm vi khảo sát ngày 21/12/2026; cấu hình phần cứng là máy Phúc, không phải máy train chính thức. |
| Phương án xử lý khoảng thiếu dữ liệu có hợp lý không | §5.4, §6, §7, §12 | Đưa ra các phương án có điều kiện; không tự chọn CUAD thay tiếng Việt, không dùng dữ liệu tổng hợp làm test chính, không hạ ngưỡng sau khi xem test; cần phê duyệt G0 trước khi huấn luyện. |

## 16. Change Log

| Phiên bản | Ngày | Người thực hiện | Nội dung thay đổi | Trạng thái |
|---|---|---|---|---|
| v0.1 | 21/12/2026 | Nguyễn Huỳnh Thiên Phúc | Khởi tạo báo cáo khảo sát nguồn dữ liệu và khả thi SIG-AI-01; đây là bản khảo sát gốc và được giữ nguyên lịch sử đóng góp. | Draft |
| v0.2 | 28/12/2026 | Nguyễn Quốc Tuấn | Tiếp nhận và rà soát bàn giao; phân định nội dung AI-01/AI-02, làm rõ chính sách và khoảng thiếu dữ liệu. | Draft |
| v0.3 | 28/12/2026 | Nguyễn Quốc Tuấn | Bổ sung schema F01–F13 theo PMP-39, DATA-03, baseline/ablation, protocol và checklist feedback. | Draft |
| v0.4 | 28/12/2026 | Nguyễn Quốc Tuấn | Làm rõ nguồn gốc đóng góp của Phúc; bổ sung ranh giới PMP-38/PMP-39 và các phương án split trước khi có PMP-56 v0.6 trong bộ tài liệu. | Draft |
| v0.5 | 28/12/2026 | Nguyễn Quốc Tuấn | Đối chiếu trực tiếp PMP-56 v0.6; cập nhật SIG-G0-DEC-12, trạng thái Conditional Go thiết kế/chuẩn bị dữ liệu và No-Go huấn luyện; đồng bộ chỉ tiêu, split 70/10/20 khi đúng 500, baseline/ablation/metric/protocol và kết luận. Giữ nguyên khảo sát gốc của Phúc và không thêm số liệu thực nghiệm. | Draft – đã đối chiếu PMP-56 v0.6; chờ reviewer nghiệm thu |

### 16.1. Điều kiện cần hoàn tất trước khi gửi nghiệm thu

1. **Đối chiếu chính sách:** đã hoàn tất đối chiếu PMP-56 v0.6 tại §4.0 và đồng bộ SIG-G0-DEC-12. Reviewer kiểm tra lại tính chính xác của phần dẫn chiếu và xác nhận trạng thái trong PR.
2. **Nguồn dữ liệu:** nếu Phúc/nhóm đã bàn giao nguồn mới sau 21/12/2026, bổ sung từng nguồn, URL, giấy phép/consent, định dạng, số tài liệu độc lập, nhãn và manifest. Không tự sửa số 0 của khảo sát cũ nếu chưa có bằng chứng.
3. **Schema:** xác nhận PMP-39 đã được reviewer/Leader chấp thuận phiên bản nào; đến khi có bằng chứng, F01–F13 vẫn là schema đề xuất, chưa phải baseline chính thức.
4. **Split:** áp dụng 70/10/20 nếu có đúng 500 tài liệu theo PMP-56 v0.6; với quy mô khác, tính lại số test và trình duyệt trước khi mở test.
5. **Phần cứng:** xác định máy huấn luyện chính thức và đo thời gian/RAM/VRAM thực tế; cấu hình của Phúc chỉ là quan sát ngày 21/12/2026, không đại diện máy train của nhóm.
6. **Thực nghiệm:** chưa có checkpoint, baseline chạy, ablation, F1, 30 ca tích hợp hoặc 20 lỗi thực được đo trong báo cáo này. Chỉ cập nhật khi có log/artifact tái lập.
7. **Nghiệm thu:** reviewer kiểm tra nội dung, nguồn và các điều kiện trên; PMP-47 chỉ cung cấp đầu vào cho PMP-49, không tự đặt G0 Passed hoặc tự kết luận Go cuối cùng.

