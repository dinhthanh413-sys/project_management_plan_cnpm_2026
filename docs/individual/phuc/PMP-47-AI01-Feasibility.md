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
| Người thực hiện | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Trần Đình Thành |
| Hạn theo kế hoạch | 20/12/2026 (nộp trễ; đã báo Leader ngày 20/12/2026) |
| Ngày khảo sát | 21/12/2026 |
| Phiên bản | v0.1 |
| Trạng thái | Draft |
| Gate | G0 – Pending |
| Phụ thuộc | PMP-39 (đặc tả AI-01), PMP-56 (chính sách G0); là đầu vào cho PMP-49 |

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

| Mã | Tài liệu | Sử dụng |
|---|---|---|
| SRC-01 | REQUIREMENTS.md – Odoo Sign, mục 13.1 | SIG-AI-01-RQ-01 đến RQ-10, SIG-MF-06, SIG-AC-06 |
| SRC-02 | AI_REQUIREMENTS_STANDARD.md, mục 2 đến 8 | DATA-01..04, EXP-01..04, ngưỡng Extraction, SYS-01..05, LOCAL-01..03, G0–G4 |
| SRC-03 | CUSTOMIZATION.md – Odoo Sign, mục 4 | Yêu cầu fine-tune clause/span extractor và entity linker |
| SRC-04 | PMP-39-SIG-UR-06.md | Đặc tả AI-01, schema đề xuất, nhãn, ca khó |
| SRC-05 | PMP-56-Business-Policy-G0.md | SIG-G0-DEC-12, SIG-G0-PEN-13, PEN-15 |
| SRC-06 | Jira PMP-47 | Phạm vi và điều kiện nghiệm thu |

## 4. Đối chiếu yêu cầu SIG-AI-01 và khả năng đáp ứng hiện tại

| Yêu cầu | Nội dung chính (theo SRC-01) | Khả năng đáp ứng hiện tại | Trạng thái |
|---|---|---|---|
| RQ-01 Dữ liệu và nhãn | Hợp đồng PDF/DOCX đúng version, schema bên ký/ngày/giá trị/nghĩa vụ đã duyệt; ground truth do người gán, có nhãn absent. | Schema mới ở mức đề xuất (PMP-39); chưa có dữ liệu đã gán nhãn. | Chưa đáp ứng |
| RQ-02 Model tự học | Fine-tune clause/span extractor và entity linker, tách party role với tên thực thể; nộp mã train, loss, cấu hình, seed, checksum, checkpoint. | Phương án đề xuất ở mục 8; chưa huấn luyện. | Đề xuất |
| RQ-03 Quy mô và split | 500 tài liệu, 20 biến thể, 100 test gồm 5 biến thể chưa thấy; chia theo tài liệu gốc, trước augment/OCR. | Chưa có dữ liệu hợp đồng tiếng Việt đã xác minh (mục 5). | Chưa đáp ứng |
| RQ-04 Output và giải thích | Trường kèm page/span/confidence; cảnh báo; abstained. | Đã đặc tả tại PMP-39. | Đã đặc tả |
| RQ-05 Độ khó bắt buộc | Nhiều bên; phụ lục sửa điều khoản; số tiền chữ khác số; ngày ký khác ngày hiệu lực; scan kém; ≥ 2 điều kiện khó cùng lúc. | Cần dữ liệu có đủ các nhóm này; chưa có. | Chưa đáp ứng |
| RQ-06 So sánh công bằng | Hai baseline (keyword/regex và model nền chưa fine-tune), hai ablation. | Đề xuất ở mục 8. | Đề xuất |
| RQ-07 Chất lượng | Macro field/span F1 ≥ 0,85, hơn baseline mạnh nhất ≥ 5 điểm. | Chưa đo; không thể đánh giá bằng số. | Chưa đo |
| RQ-08 Gắn vào nghiệp vụ | Đề nghị tách khỏi chứng từ; qua quyền, version, validator, xác nhận người. | Đã đặc tả tại PMP-39. | Đã đặc tả |
| RQ-09 Chạy nội bộ và vận hành | Không API ngoài; idempotency, retry, registry. | Thuộc giai đoạn thiết kế; ràng buộc đã ghi nhận. | Ghi nhận |
| RQ-10 Bằng chứng nghiệm thu | ≥ 30 ca tích hợp, ≥ 20 lỗi phân tích, chạy lại được từ checkout sạch. | Thuộc G3–G4. | Chưa thực hiện |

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
| Loại hợp đồng được hỗ trợ | **Chưa chốt.** SIG-G0-DEC-12 trong PMP-56 ghi đây là nội dung còn Pending. |
| Căn cứ để xác định | REQUIREMENTS.md mục liên phân hệ ghi Employees, Sales, Purchase là nguồn gửi hồ sơ cần ký; từ đó có thể suy ra các loại hợp đồng lao động, bán hàng, mua hàng, nhưng đây là suy luận, chưa phải quyết định đã được xác nhận. |
| Việc cần làm | Người có thẩm quyền xác nhận loại hợp đồng và ngôn ngữ tại G0 (PMP-56). |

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
| Đối tượng test độc lập | ≥ 100 | 0 | ≥ 100 |
| Biến thể chưa thấy trong test | ≥ 5 | 0 | ≥ 5 |
| Ground truth span/field do người gán, có nhãn absent | Có | Chưa có | Toàn bộ |
| Giấy phép hoặc consent cho từng nguồn | Có manifest | Chưa có | Toàn bộ |

Số "hiện có" bằng 0 nghĩa là chưa có nguồn nào đã xác minh đủ ba điều kiện (tiếng Việt, có nhãn, hợp pháp). Nếu nhóm bổ sung dữ liệu tại dòng 4 của bảng 5.2, cập nhật lại bảng này theo số lượng thật.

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

Nhóm không tự chọn phương án; việc chọn cần người có thẩm quyền xác nhận (PMP-56, SIG-G0-PEN-13 và PEN-16).

## 6. Schema dữ liệu, nhãn và truy vết nguồn

### 6.1. Schema trích xuất đề xuất

Lấy từ đặc tả PMP-39 (đề xuất, chờ Leader duyệt theo SIG-G0-DEC-12): tên hoặc số hiệu hợp đồng; tên thực thể và vai trò từng bên (tách riêng, theo RQ-02); người đại diện; ngày ký; ngày hiệu lực; ngày hết hạn hoặc thời hạn; giá trị bằng số và bằng chữ; tiền tệ; nghĩa vụ từng bên; điều khoản quan trọng; phụ lục sửa điều khoản. Danh sách chính thức phải được duyệt trước khi gán nhãn.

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
| Tỷ lệ | Mặc định 70/15/15. Với 500 tài liệu, test 100 đối tượng tương ứng khoảng 20%; do đó tỷ lệ phải ghi lại trong protocol trước khi huấn luyện, hoặc cần nhiều hơn 500 tài liệu để giữ tỷ lệ mặc định. |
| Biến thể chưa thấy | Giữ nguyên 5 biến thể layout, schema hoặc nguồn chỉ ở tập test. |
| Trùng lặp | Loại bản trùng hash; bản PDF khác tên nhưng cùng nội dung, bản dịch hoặc paraphrase cùng nguồn không chia sang cả train và test. |
| Cutoff | Mỗi feature có mốc thời gian; không dùng thông tin nhập sau cutoff làm đầu vào. |
| Tập test | Chỉ mở khi cấu hình đã khóa; không tune ngưỡng, chọn checkpoint hoặc sửa prompt bằng test. |
| Báo cáo | Lưu split IDs và hash để kiểm toán rò rỉ (G1). |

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
| Ablation 1 | Đóng băng encoder, chỉ học phần đầu ra. | EXP-03 |
| Ablation 2 | Bỏ entity linker hoặc bỏ calibration và abstain. | EXP-03 |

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

Cấu hình trên là của máy Phúc. Máy chạy huấn luyện chính thức chưa được chốt (PMP-49).

**Nhận xét sơ bộ (chưa đo):** máy không có GPU rời, nên huấn luyện encoder cỡ trăm triệu tham số hoàn toàn trên CPU nhiều khả năng chậm và bị giới hạn bởi RAM 12 GB. Các phương án cần thử đo trước khi kết luận: giảm độ dài đầu vào và kích thước batch, đóng băng phần lớn encoder (Ablation 1), dùng máy khác có GPU, hoặc điều chỉnh phạm vi tại G0. Đây là nhận định rủi ro, không phải kết quả đo.

### 9.1. Ước lượng thời gian và khả năng chạy nội bộ

Chưa có số đo thực tế. Cách ước lượng đề xuất:

| Công việc | Cách ước lượng | Trạng thái |
|---|---|---|
| Gán nhãn | Gán thử 10 hợp đồng, đo số giờ trên mỗi hợp đồng, nhân với số hợp đồng cần. | Chưa đo |
| Huấn luyện | Chạy thử một epoch trên mẫu nhỏ để đo thời gian mỗi epoch và mức dùng VRAM. | Chưa đo |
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
| 10 | Schema chưa được duyệt. | Nhãn phải làm lại. | Chốt schema tại SIG-G0-DEC-12 trước khi gán nhãn. |
| 11 | Hợp đồng thật chứa dữ liệu cá nhân hoặc thông tin mật. | Vi phạm quyền sử dụng; lộ dữ liệu. | Ẩn danh hóa trước khi gán nhãn; không đưa tài liệu hạn chế lên repo công khai (DATA-01); chỉ xử lý nội bộ. |
| 12 | Thiếu thời gian gán nhãn và huấn luyện so với lịch sprint. | Không kịp các gate. | Đo thời gian bằng gán thử và chạy thử (mục 9.1); điều chỉnh phạm vi qua G0. |

## 12. Kết luận và đề xuất Go/No-Go

**Đề xuất của nhiệm vụ: chưa đủ điều kiện (Pending) tại G0 đối với dữ liệu; chưa chuyển sang huấn luyện.**

Căn cứ:
- Chưa xác minh được nguồn dữ liệu hợp đồng tiếng Việt có nhãn, đủ số lượng và có giấy phép (mục 5.3: hiện có đã xác minh bằng 0 so với chỉ tiêu 500).
- Nguồn công khai duy nhất đã kiểm chứng phù hợp về loại tác vụ là CUAD, nhưng bằng tiếng Anh và schema khác, nên chỉ dùng được nếu phạm vi được điều chỉnh qua G0.
- Máy của Phúc không có GPU rời (CPU i3-1125G4, RAM 12 GB); khả năng huấn luyện chưa được đo và máy chạy huấn luyện chưa được chốt.
- Loại hợp đồng và schema chính thức vẫn Pending (SIG-G0-DEC-12).

Điều kiện cần bổ sung để chuyển sang Go:
1. Người có thẩm quyền xác nhận ngôn ngữ, loại hợp đồng và phương án dữ liệu (mục 5.4).
2. Có manifest dữ liệu với giấy phép hoặc consent từng nguồn.
3. Schema được duyệt và hướng dẫn gán nhãn được chốt.
4. Đo thực tế thời gian và bộ nhớ huấn luyện, và chốt máy chạy huấn luyện (mục 9).
5. Ngưỡng và protocol được khóa tại G0 trước khi huấn luyện.

Kết luận này chỉ là đề xuất của PMP-47 và là đầu vào cho PMP-49; Leader xác nhận Go/No-Go theo thẩm quyền.

## 13. Liên kết với các nhiệm vụ khác

| Nhiệm vụ | Quan hệ |
|---|---|
| PMP-39 | Cung cấp schema, nhãn, ca khó và tiêu chí đánh giá AI-01. |
| PMP-48 | Khảo sát tương ứng cho AI-02; nếu dùng chung hợp đồng, phải công bố phần dữ liệu dùng chung và không cộng trùng để che thiếu mẫu (chuẩn AI, mục 3). |
| PMP-49 | Tổng hợp tài nguyên, tích hợp và kết luận Go/No-Go G0. |
| PMP-56 | Chính sách AI-01 (SIG-G0-DEC-12) và các mục Pending liên quan. |

## 14. Tài liệu tham chiếu

| STT | Nguồn | Liên kết |
|---|---|---|
| 1 | CUAD v1, Zenodo | https://zenodo.org/records/4595826 |
| 2 | Hendrycks và cộng sự, CUAD: An Expert-Annotated NLP Dataset for Legal Contract Review | https://arxiv.org/abs/2103.06268 |
| 3 | vinai/phobert-base-v2, Hugging Face | https://huggingface.co/vinai/phobert-base-v2 |
| 4 | VLQA: Vietnamese Dataset for Legal Question Answering | https://arxiv.org/abs/2507.19995 |
| 5 | COVID-19 Named Entity Recognition for Vietnamese | https://arxiv.org/abs/2104.03879 |
| 6 | FacebookAI/xlm-roberta-base, Hugging Face | https://huggingface.co/FacebookAI/xlm-roberta-base |
| 7 | REQUIREMENTS.md, AI_REQUIREMENTS_STANDARD.md, CUSTOMIZATION.md của phân hệ Sign | Tài liệu của đề |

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
| Đề xuất Go/No-Go và điều kiện bổ sung | Draft |
| Không bịa dữ liệu hoặc chỉ số | Đã tuân thủ |
| Tích hợp vào PMP-49 | Pending |
| Reviewer xác nhận | Pending |
| Gate G0 Passed | Chưa xác nhận |

## 16. Change Log

| Phiên bản | Ngày | Người thực hiện | Nội dung thay đổi | Trạng thái |
|---|---|---|---|---|
| v0.1 | 21/12/2026 | Nguyễn Huỳnh Thiên Phúc | Khởi tạo báo cáo khảo sát nguồn dữ liệu và khả thi SIG-AI-01 với sự hỗ trợ của AI. | Draft |

### 16.1. Nội dung cần xác nhận trước khi phát hành

- Nhóm bổ sung nguồn hợp đồng tiếng Việt nội bộ (nếu có) và giấy phép tương ứng.
- Đo thực tế thời gian và bộ nhớ trên máy được chọn để huấn luyện (mục 9.1).
- Xác nhận ngôn ngữ, loại hợp đồng và phương án dữ liệu với Leader (PMP-56).
- Kiểm tra lại các liên kết nguồn tại thời điểm nộp.
- Đồng bộ schema với bản PMP-39 sau khi được duyệt.
