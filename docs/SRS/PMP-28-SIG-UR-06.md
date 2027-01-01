# PMP-28 — SIG-UR-06: AI trích xuất thông tin hợp đồng trước khi ký (SIG-AI-01)

| Mục | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-28 |
| Task con | PMP-39 |
| Người thực hiện | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Trần Đình Thành |
| Phạm vi | Đặc tả yêu cầu. **Chưa triển khai AI.** |
| Truy vết | SIG-BR-05 → SIG-UR-06 → SIG-FR-06 / SIG-MF-06 / SIG-AC-06 / SIG-AI-01-RQ-01…10 |
| Nguồn | `REQUIREMENTS.md` mục 5, 13.1; `CUSTOMIZATION.md` mục 4; `EXAMPLES.md` mục 4; `AI_REQUIREMENTS_STANDARD.md` mục 3–8 |
| Trạng thái | Bản nháp v0.2 — sửa review, G0 Pending |

> **Quy ước mã.** SIG-FR-06, SIG-MF-06, SIG-AC-06, SIG-AI-01-RQ-01…10 là mã **gốc** trong REQUIREMENTS.md. Mã `BR-05-Rxx`, `UR-06.x`, `FR-06.x`, `AC-06.x`, `Fxx` là mã **do nhóm đặt thêm** để chia nhỏ (REQUIREMENTS.md chỉ có một dòng SIG-FR-06 và một AC-06 gộp). SIG-BR-05 và SIG-UR-06 là cấu trúc quản lý của nhóm trên Jira (PMP-21, PMP-28), không có nguyên văn trong REQUIREMENTS.md; các quy tắc ở §2 được rút ra từ RQ-01…10 và mục 13.1.

---

## 1. Mục đích và phạm vi

AI-01 là model do nhóm **tự huấn luyện/fine-tune** để **đề xuất** thông tin quan trọng của hợp đồng trước khi ký (bên ký, ngày, giá trị, nghĩa vụ, điều khoản), kèm page/span nguồn và confidence. Kết quả là **đề nghị**, người dùng có quyền xem lại, sửa hoặc từ chối. AI **không kết luận chữ ký thật hoặc hợp đồng có hiệu lực** (RQ-08).

**Trong phạm vi:** đầu vào, schema trích xuất, nguồn, confidence, xử lý thiếu/mâu thuẫn/ca khó, quyền và bảo mật, luồng người dùng xác nhận, vận hành nền, tiêu chí đánh giá.

**Ngoài phạm vi (PMP-28):** huấn luyện và triển khai model, thu thập dữ liệu (PMP-47), kết luận Go/No-Go (PMP-49), phát hiện sai khác điều khoản (AI-02, PMP-38).

**Điểm tích hợp:** kích hoạt tại SIG-MF-01 (chuẩn bị hồ sơ) và SIG-MF-03 (xem/quyết định ký) dưới dạng màn hình kiểm tra trước ký.

**Tác nhân** (theo SIG-MF-06): người chuẩn bị hợp đồng, người review được ủy quyền, người ký có quyền xem. Quyền áp theo từng thao tác, không cấp toàn bộ quyền cho mọi tác nhân. Batch chỉ chạy theo lịch/phạm vi đã duyệt.

---

## 2. Business Rules (SIG-BR-05)

| Mã | Quy tắc | Nguồn |
|---|---|---|
| BR-05-R01 | AI chỉ đưa ra **đề nghị**; người dùng có quyền là người quyết định. Không nghiệm thu bằng prompt, screenshot hay output ghi cứng. | RQ-08, AC-06 |
| BR-05-R02 | Mọi giá trị **trích được** phải kèm **page/span** nguồn và confidence; trường absent/abstained phải kèm lý do. | RQ-04 |
| BR-05-R03 | Thiếu dữ kiện thì trả lý do hoặc nhãn **absent**, không bịa giá trị. Không đủ căn cứ thì **abstained**. | MF-06 bước 2, 5; RQ-01, RQ-04 |
| BR-05-R04 | Đề nghị AI **tách riêng** khỏi chứng từ gốc; áp dụng kết quả phải qua quyền, version check, validator và xác nhận con người. | RQ-08 |
| BR-05-R05 | Model tự học, tự vận hành nội bộ; **không dùng API ngoài** thay phần học. | RQ-02, RQ-09 |
| BR-05-R06 | Nguồn đổi version hoặc quyền bị thu hồi thì đề nghị cũ **hết hiệu lực**; không áp snapshot cũ vào bản mới. | RQ-09, MF-06 |
| BR-05-R07 | Không kết luận chữ ký thật hoặc hợp đồng có hiệu lực pháp lý. | RQ-08, mục 9 |
| BR-05-R08 | Feedback của người dùng chỉ vào bộ dữ liệu **phiên bản sau** khi đã review. | MF-06 bước 8 |
| BR-05-R09 | Ground truth là span/field do **người đọc hợp đồng** gán, trường thiếu có nhãn absent; không suy nhãn từ output model. | RQ-01, DATA-02 |
| BR-05-R10 | Toàn bộ huấn luyện, suy luận, đánh giá và xử lý dữ liệu hợp đồng qua Module AI nội bộ; cấm API AI bên ngoài, dịch vụ AI đám mây, cloud fallback, telemetry; không gửi nội dung hợp đồng ra ngoài. (PMP-56 v0.7: SIG-G0-BRR-43). | RQ-09, LOCAL-01..03, DATA-01 |

## 3. User Requirements (SIG-UR-06)

**Yêu cầu gốc:** Là người review được ủy quyền, tôi muốn AI hỗ trợ trích xuất thông tin các bên ký, ngày tháng, giá trị và điều khoản quan trọng kèm nguồn đối chiếu để kiểm tra hợp đồng trước khi ký.

| Mã | Yêu cầu người dùng |
|---|---|
| UR-06.1 | Khi chuẩn bị hoặc xem hồ sơ ký, tôi yêu cầu hệ thống gợi ý các thông tin chính của hợp đồng. |
| UR-06.2 | Tôi thấy mỗi giá trị kèm đoạn nguồn (trang, vị trí) và mức chắc chắn, để kiểm tra nhanh. |
| UR-06.3 | Tôi được cảnh báo khi thiếu thông tin, mâu thuẫn hoặc AI không đủ căn cứ, để tập trung xem lại. |
| UR-06.4 | Tôi sửa hoặc từ chối từng đề nghị (kèm lý do) hoặc chấp nhận, và hệ thống lưu lại. |
| UR-06.5 | Tôi theo dõi được tiến trình xử lý nền (chờ/đang chạy/hoàn tất/thất bại) và vẫn làm việc bình thường khi AI lỗi. |

---

## 4. Main Flow Diagram — SIG-MF-06

![Main Flow Diagram - SIG-MF-06](./diagrams/PMP-28-SIG-MF-06.svg)


### 4.1 Mô tả từng bước

| Bước | Mô tả | Vì sao | Nguồn |
|---|---|---|---|
| 1 | Chọn hồ sơ; server xác minh quyền; chốt snapshot (hợp đồng PDF/DOCX đúng version, schema, text, page spans). | Biết chính xác AI đã đọc bản nào. | MF-06 b1, RQ-01 |
| 2 | Kiểm tra schema/chất lượng; thiếu thì trả lý do. | Tránh suy đoán trên dữ liệu hỏng. | MF-06 b2 |
| 3 | Tạo request có idempotency key; đẩy vào queue; trả mã theo dõi. | Bấm hai lần không chạy hai lần; xử lý lâu thì chạy nền. | MF-06 b3, RQ-09, mục 8 |
| 4 | Worker kiểm tra lại nguồn/quyền rồi chạy checkpoint tự huấn luyện nội bộ; không gọi API AI bên ngoài hoặc dịch vụ AI đám mây. | Quyền/nguồn có thể đổi trong lúc chờ. | MF-06 b4 |
| 5 | Validate theo ngưỡng; tạo đề nghị; abstain nếu không chắc. | Thà nói "không biết" còn hơn trả sai. | MF-06 b5, RQ-04 |
| 6 | Hiển thị gốc, gợi ý, bằng chứng, độ chắc chắn; người dùng sửa/từ chối có lý do. | Con người quyết định. | MF-06 b6 |
| 7 | Khi chấp nhận, kiểm tra lại quyền/version/validator, trong đúng ranh giới MF-01/03. | Nguồn có thể đổi giữa lúc xem và lúc chấp nhận. | MF-06 b7, RQ-08 |
| 8 | Chấp nhận: lưu quyết định, trace và áp dụng một hiệu ứng duy nhất. **Từ chối: chỉ ghi quyết định, lý do và trace; không áp dụng kết quả AI, không đổi chứng từ gốc.** Thu hồi quyền hoặc đổi nguồn thì đề nghị cũ expired; feedback vào dataset sau. | Truy vết, cải thiện model về sau; từ chối không làm thay đổi dữ liệu gốc. | MF-06 b8 |


### 4.2 Tiền điều kiện và hậu điều kiện — SIG-MF-06

Theo `REQUIREMENTS.md` mục 13.1 (SIG-MF-06).

**Tiền điều kiện** (phải đáp ứng trước khi chức năng AI được đưa vào sử dụng)

| Mã | Điều kiện | Trạng thái ở PMP-28 |
|---|---|---|
| PRE-01 | G0/G1 đã chốt. | Chưa áp dụng: PMP-28 chỉ đặc tả; G0 do PMP-47/49 |
| PRE-02 | Model đã qua G2 và có checkpoint nội bộ. | Chưa áp dụng: chưa huấn luyện model |
| PRE-03 | Nguồn và người yêu cầu còn quyền. | Kiểm tra lúc chạy (FR-06.1, 06.8, 06.9) |
| PRE-04 | Dữ liệu đáp ứng schema và cutoff. | Kiểm tra lúc chạy (FR-06.2) |

**Hậu điều kiện** (trạng thái sau khi xử lý)

| Trạng thái | Ý nghĩa | Chứng từ gốc | Truy vết |
|---|---|---|---|
| proposed | AI tạo đề nghị, chờ người dùng quyết định | Không đổi | Có |
| abstained | Không đủ căn cứ, người dùng xem lại thủ công | Không đổi | Có |
| failed | Model lỗi, có mã theo dõi; luồng gốc vẫn dùng được | Không đổi | Có |
| rejected | Người dùng từ chối kèm lý do | **Không đổi** | Có |
| accepted | Người dùng chấp nhận, qua kiểm tra quyền/version/validator | Áp dụng một hiệu ứng duy nhất | Có |
| expired | Nguồn đổi version hoặc quyền bị thu hồi (SYS-01) | Không đổi | Có |

Không thay chứng từ khi model lỗi hoặc người dùng chưa chấp nhận. Kết quả **conflict** (chấp nhận đồng thời: người còn lại nhận conflict) thuộc nhánh ngoại lệ; **expired** và **conflict** đều không áp dụng kết quả. Feedback chỉ vào bộ dữ liệu phiên bản sau khi đã review (BR-05-R08).

---

## 5. Đầu vào và phiên bản tài liệu
### 5.1 Ma trận yêu cầu đầu vào và phiên bản 

| Thuộc tính | Yêu cầu |
|---|---|
| Định dạng | Hợp đồng **PDF/DOCX** đúng version (RQ-01). |
| Văn bản và vị trí | Có text và page spans. Hợp đồng **scan kém** là ca khó bắt buộc xử lý (RQ-05): trả cảnh báo/unknown/abstain thay vì đoán. |
| Phiên bản | Mỗi lần chạy ghi `input_snapshot`, `document_checksum`, `source_version`, `schema_version`, `model_version`, `cutoff` (RQ-04). |
| Schema | Schema bên ký/ngày/giá trị/nghĩa vụ phải **được duyệt** và chốt trong manifest cùng nguồn, quyền (RQ-01). |
| Thay đổi | Nguồn đổi version hoặc quyền bị thu hồi thì đề nghị cũ expired (BR-05-R06). |

### 5.2 Ground truth và nhãn (RQ-01)

| Quy tắc | Yêu cầu |
|---|---|
| Nguồn nhãn | Span/field do **người đọc hợp đồng** gán; trường thiếu phải có nhãn absent; không suy nhãn từ output model (RQ-01). |
| Nhãn chủ quan | Nhãn điều khoản mang tính chủ quan: tối thiểu 20% mẫu kiểm tra có hai người gán độc lập; báo cáo agreement và cách xử lý bất đồng; giữ tập test do người đánh giá xác nhận (DATA-02). |
| Nhãn do model sinh | Nhãn do model sinh chưa được con người kiểm tra **không phải** ground truth độc lập (DATA-02). |
| Truy vết nhãn | Ghi người gán, phiên bản bộ nhãn và phiên bản schema. |
| Phạm vi PMP-28 | Chỉ đặc tả quy tắc và tiêu chí nghiệm thu; không gán nhãn thật, không thu thập dataset. |

---

## 6. Schema trích xuất (danh sách trường)

Nhóm thông tin bắt buộc theo RQ-01: **bên ký, ngày, giá trị, nghĩa vụ**, cộng điều khoản quan trọng. Danh sách trường dưới đây là **đề xuất của nhóm**, cần được duyệt (G0) trước khi gán nhãn.

| Mã | Nhóm | Trường | Kiểu | Ghi chú |
|---|---|---|---|---|
| F01 | Chung | Tên / số hiệu hợp đồng | text | |
| F02 | Bên ký | Tên thực thể từng bên | text | **Tách riêng** với vai trò (RQ-02) |
| F03 | Bên ký | Vai trò từng bên (bên A/B, bên bán/mua, ...) | enum/text | Hợp đồng **nhiều bên** là ca khó |
| F04 | Bên ký | Người đại diện, chức danh | text | |
| F05 | Ngày | Ngày ký | date | Có thể **khác** ngày hiệu lực |
| F06 | Ngày | Ngày hiệu lực | date | |
| F07 | Ngày | Ngày hết hạn / thời hạn | date hoặc duration | |
| F08 | Giá trị | Giá trị hợp đồng (số) | decimal | |
| F09 | Giá trị | Giá trị bằng chữ | text | Đối chiếu **số tiền chữ khác số** |
| F10 | Giá trị | Tiền tệ | text | |
| F11 | Nghĩa vụ | Nghĩa vụ của từng bên | text (span) | |
| F12 | Điều khoản | Điều khoản quan trọng (chấm dứt, phạt, bảo mật, luật áp dụng, gia hạn, ...) | text (span) | Loại điều khoản cần chốt |
| F13 | Phụ lục | Phụ lục sửa điều khoản nào | text (span) | Ca khó **phụ lục sửa điều khoản** |

Mỗi trường có thể ở trạng thái: **extracted**, **absent** (nhãn "không có trong hợp đồng"), **abstained**, **conflict**.

### Cấu trúc đầu ra của mỗi trường (RQ-04)

```json
{
  "field_id": "F08",
  "party_id": null,
  "value": "150000000",
  "status": "extracted",
  "page": 3,
  "span": [120, 180],
  "confidence": 0.91,
  "warnings": [],
  "candidates": []
}
```

- `party_id`: phân biệt các bên với trường lặp theo bên (F02–F04, F11).
- `candidates`: khi `conflict`, liệt kê từng giá trị kèm page, span, confidence.
- Khi `absent`/`abstained`: `value`, `page`, `span` là `null`, lý do ghi trong `warnings`.

### Cấu trúc đầu ra của cả lần chạy (RQ-04)

`input_snapshot`, `document_checksum`, `cutoff`, `model_version`, `source_version`, `schema_version`, danh sách trường (như trên), `warnings` thiếu/mâu thuẫn, trạng thái proposed / abstained / failed, mã theo dõi job.

---

## 7. Yêu cầu chức năng chi tiết — SIG-FR-06

REQUIREMENTS.md chỉ có một dòng SIG-FR-06. Nhóm chia thành các FR con để dễ viết AC và truy vết; mỗi FR con dẫn về RQ gốc.

| Mã | Yêu cầu | Input | Output | Ràng buộc / tham số | Acceptance Criteria | RQ |
|---|---|---|---|---|---|---|
| FR-06.1 | Chọn phạm vi, kiểm tra quyền server, chốt snapshot | Hồ sơ, người yêu cầu | Snapshot (version, checksum, schema, page spans) | Kiểm tra quyền ở server, kể cả gọi trực tiếp RPC | AC-06.1: người không có quyền bị từ chối; snapshot gắn đúng version. | 01, 04, 09 |
| FR-06.2 | Kiểm tra schema và chất lượng dữ liệu | Snapshot | Hợp lệ hoặc lý do thiếu dữ kiện | Không bịa target; scan kém xử lý theo RQ-05 | AC-06.2: dữ liệu thiếu trả lý do rõ, không sinh giá trị. | 01, 05 |
| FR-06.3 | Tạo request idempotent, đưa job vào queue | Snapshot hợp lệ | Mã theo dõi, trạng thái chờ/đang chạy/hoàn tất/thất bại | Idempotency key, timeout, retry, failed state | AC-06.3: gửi lại cùng key không tạo job/hiệu ứng trùng; timeout → failed có mã. | 09 |
| FR-06.4 | Trích trường và điều khoản bằng checkpoint tự huấn luyện | Văn bản + schema | Trường, điều khoản, nhãn absent | Model nội bộ, không API ngoài; model registry/checksum | AC-06.4: trích trường/điều khoản bằng checkpoint nhóm huấn luyện; không có lời gọi dịch vụ AI bên ngoài; chi tiết extractor/linker xem FR-06.12. | 02, 09 |
| FR-06.5 | Xuất kết quả chuẩn | Kết quả model | Đề nghị có page/span/confidence, version, trạng thái abstained | Ngưỡng đã khóa từ G0 | AC-06.5: mỗi giá trị trích được đủ page/span/confidence; trường vắng mặt là absent, không đủ căn cứ là abstained, đều có lý do; conflict liệt kê các giá trị kèm nguồn. | 04, 07 |
| FR-06.6 | Cảnh báo thiếu, mâu thuẫn và ca khó | Kết quả model | Cảnh báo thiếu/mâu thuẫn | Ca khó: nhiều bên, phụ lục sửa điều khoản, tiền chữ ≠ số, ngày ký ≠ hiệu lực, scan kém; ít nhất **hai điều kiện khó cùng lúc** | AC-06.6: từng ca khó có dữ liệu và kết quả mong đợi; có ca kết hợp ≥2 điều kiện khó. | 04, 05 |
| FR-06.7 | Hiển thị và cho người dùng sửa/từ chối/chấp nhận | Đề nghị | Quyết định kèm lý do | Giữ đề nghị tách khỏi chứng từ gốc; không kết luận hiệu lực | AC-06.7: hiển thị dữ liệu gốc, gợi ý, bằng chứng, độ chắc chắn; từ chối bắt buộc lý do; **từ chối chỉ ghi quyết định và trace, không áp dụng kết quả AI.** | 08 |
| FR-06.8 | Kiểm tra lại khi chấp nhận | Quyết định chấp nhận | Áp dụng hoặc conflict | Quyền, version, validator; chấp nhận đồng thời | AC-06.8: hai người chấp nhận đồng thời chỉ có một hiệu ứng; người còn lại nhận conflict. | 08, 09 |
| FR-06.9 | Làm hết hiệu lực khi nguồn/quyền đổi | Sự kiện đổi nguồn/thu hồi quyền | Đề nghị cũ expired | Kiểm tra cả khi job đang chạy | AC-06.9: đổi version nguồn hoặc thu hồi quyền thì không áp được kết quả cũ. | 09 |
| FR-06.10 | Lưu quyết định, trace và feedback | Quyết định | Bản ghi + artifact/source trace; **với từ chối chỉ lưu quyết định, lý do và trace**; feedback vào dataset phiên bản sau | Feedback chỉ sau review | AC-06.10: truy ngược được ai quyết định gì trên snapshot nào; **quyết định từ chối không làm thay đổi chứng từ gốc.** | 01, 03 |
| FR-06.11 | Đánh giá và bằng chứng nghiệm thu | Tập test độc lập | Báo cáo metric, so sánh baseline/ablation, phân tích lỗi | Xem §9 | AC-06.11: áp dụng cho nghiệm thu chức năng AI hoàn chỉnh (phần B, §9.2): đủ điều kiện §9 và các cổng G0–G4; thiếu artifact hoặc một cổng thì chưa đạt. Không áp dụng làm điều kiện nghiệm thu tài liệu PMP-28. | 03, 06, 07, 10 |
| FR-06.12 | Yêu cầu riêng cho clause/span extractor và entity linker | Văn bản + schema | Span điều khoản/trường; liên kết tên thực thể với vai trò (party role) | Fine-tune hai thành phần do nhóm tự huấn luyện; không dùng API ngoài; party role tách khỏi tên thực thể. Đây là phương án kỹ thuật của ERP.Core, không khẳng định vendor dùng đúng kiến trúc này. | AC-06.12: có clause/span extractor và entity linker riêng, mỗi cái chạy bằng checkpoint nhóm huấn luyện; nộp đủ artifact huấn luyện bắt buộc: train code, objective/loss, cấu hình, seed, artifact checksum, checkpoint/adapter thay đổi; thiếu artifact thì chưa đạt phần nghiệm thu AI hoàn chỉnh (phần B). | 02 |
| FR-06.13 | Ground truth do người gán nhãn | Tập tài liệu đã duyệt | Bộ nhãn có span và nhãn absent, ghi người gán và phiên bản | Không suy nhãn từ output model | AC-06.13: nhãn truy được người gán và phiên bản bộ nhãn; không có nhãn sinh từ output model; trường vắng mặt có nhãn absent. | 01, 03 |
| FR-06.14 | Validator độc lập cho kết quả trích xuất | Kết quả model | Hợp lệ / cảnh báo / từ chối | Validator tách khỏi model; kiểm tra định dạng ngày, currency, tổng tiền, số tiền chữ ≠ số. Rule/regex chỉ làm validator và baseline, không tính là model tự build. | AC-06.14: validator chạy độc lập với model; lỗi định dạng/currency/tổng tiền bị cảnh báo hoặc chặn trước khi áp dụng; có test ca số tiền chữ ≠ số. | 07, 08 |

---

## 8. Tình huống đặc biệt

### 8.1 Các tình huống xảy ra 

| Tình huống | Xử lý hệ thống | Xử lý người dùng |
|---|---|---|
| **Thiếu dữ liệu** (trường không có trong hợp đồng hoặc dữ liệu không đạt) | Nhãn **absent** hoặc trả lý do; không bịa | Nhập tay hoặc xác nhận "không có" |
| **Mâu thuẫn** (ví dụ ngày ký ở hai nơi khác nhau, số tiền chữ ≠ số) | Cảnh báo mâu thuẫn, liệt kê các giá trị kèm nguồn | Chọn hoặc nhập giá trị đúng |
| **Không đủ tin cậy / không đủ căn cứ** | Trạng thái **abstained** | Xem lại thủ công |
| **Ca khó**: nhiều bên; phụ lục sửa điều khoản; ngày ký ≠ ngày hiệu lực; scan kém | Trả cảnh báo/unknown hoặc đề nghị phù hợp, không bỏ guardrail | Review kỹ |
| **Nguồn/quyền đã đổi** | Dừng hoặc expired; không áp snapshot cũ | Chạy lại trên bản mới |
| **Model timeout / down / OOM** | Job failed có mã theo dõi; retry chống trùng; luồng nghiệp vụ gốc vẫn dùng được | Làm tay hoặc thử lại |
| **Chấp nhận đồng thời / retry** | Một hiệu ứng duy nhất; người còn lại nhận conflict hoặc kết quả đã áp | Tải lại |

### 8.2 Yêu cầu hệ thống và vận hành nội bộ (SYS-01..05, LOCAL-01..03, DATA-01)

Theo RQ-09 và `AI_REQUIREMENTS_STANDARD.md` mục 6–7. Đây là yêu cầu cần hiện thực, **không phải trạng thái đã đạt**.

| Mã | Yêu cầu áp vào SIG-AI-01 | FR / AC |
|---|---|---|
| SYS-01 | Vòng đời: requested → queued → running → proposed / abstained / failed → accepted / rejected / expired. Lưu input_snapshot/hash, model/checkpoint/schema version, người yêu cầu, quyền, cutoff, output, nguồn, confidence, thời gian. Trạng thái đề nghị không thay trạng thái chứng từ gốc. | FR-06.3, 06.5, 06.10 / AC-06.3, 06.5, 06.10 |
| SYS-02 | **Kiểm tra quyền lúc tạo job, khi chạy và trước khi trả/áp kết quả**; ACL hoặc version nguồn đổi làm kết quả hết hiệu lực (không chỉ ẩn nút). Kiểm tra IDOR, đơn vị khác, cache/export, nguồn bị thu hồi, hai người chấp nhận cùng kết quả, retry sau timeout; dùng idempotency key và transaction. | FR-06.1, 06.8, 06.9 / AC-06.1, 06.8, 06.9 |
| SYS-03 | UI hiển thị dữ liệu gốc và đề nghị, nguồn, confidence, thông tin thiếu, nút chấp nhận/từ chối; giữ lý do override. AI không tự ký hợp đồng, không tự đổi quyền. | FR-06.7 / AC-06.7 |
| SYS-04 | Train và inference tách biệt; model registry có version và checksum; job dài chạy queue có timeout, failed state, retry chống trùng; nghiệp vụ gốc không ngừng khi AI lỗi. Kiểm tra 1 và 5 job đồng thời, model down/timeout, worker restart, OOM, rollback checkpoint. Budget p50/p95 chốt từ G0. | FR-06.3, 06.4 / AC-06.3, 06.4 (đo thực tế thuộc phần B) |
| SYS-05 | Tối thiểu 30 ca tích hợp: happy path, thiếu dữ liệu, OOD/cold-start, mâu thuẫn, score thấp/abstain, không có quyền, nguồn đổi version, retry trùng, lỗi model, người dùng từ chối. | FR-06.11 / AC-06.11 |
| LOCAL-01 | Toàn bộ huấn luyện, suy luận, đánh giá và xử lý dữ liệu hợp đồng chạy trên hạ tầng nội bộ do nhóm vận hành. Cấm API AI bên ngoài, dịch vụ AI đám mây (hosted API), proxy vendor, cloud fallback, remote model judge, telemetry, web search. Registry ghi service, chủ vận hành, checksum, mạng cho phép. | FR-06.4, 06.12 / AC-06.4, 06.12 |
| LOCAL-02 | Allowlist đích nội bộ, deny-egress ra Internet, tắt cloud/telemetry; không gửi nội dung hợp đồng ra ngoài qua ảnh Markdown, link preview, remote OCR, callback; tài liệu và prompt là dữ liệu không tin cậy. | FR-06.4 / BR-05-R10 |
| LOCAL-03 | Bằng chứng: chạy khi Internet bị chặn; thử endpoint vendor/domain giả/IP ngoài/redirect đều bị chặn; nhánh timeout/retry không có cloud fallback; nộp cấu hình, deny log; log không chứa prompt/tài liệu/secret. | FR-06.11 (phần B) |
| DATA-01 | **Bảo vệ dữ liệu hợp đồng:** không đưa PII/tài liệu khách hàng lên repo hoặc dịch vụ ngoài để gán nhãn/huấn luyện; dataset có manifest (nguồn, giấy phép/consent, checksum). | FR-06.13 / AC-06.13 |

---

## 9. Tiêu chí đánh giá và liên kết PMP-47 / PMP-49

### 9.1 Tiêu chí đánh giá và liên kết

Các ngưỡng là **yêu cầu đề bài, chưa phải kết quả đo**; chỉ được điều chỉnh qua G0 **trước khi train**, không hạ sau khi mở test (RQ-07). Nhóm metric: **Extraction**, ngưỡng tại mục 5 của `AI_REQUIREMENTS_STANDARD.md`. Nhóm xác nhận tính khả thi với dữ liệu/hardware ở G0; chỉ được đổi ngưỡng bằng protocol có phê duyệt trước train.

| Tiêu chí | Yêu cầu | Nguồn |
|---|---|---|
| Quy mô dữ liệu | Sàn 500 tài liệu/record, 20 biến thể | RQ-03 |
| Tập test | 100 đối tượng, gồm 5 biến thể chưa thấy | RQ-03 |
| Chia dữ liệu | Group theo tài liệu gốc; holdout layout/schema/nguồn; **chia trước augment/OCR**; ground truth có span và absent | RQ-03 |
| Dữ liệu chưa đủ | Phải **dừng G0**, không dựng test ngẫu nhiên để đạt số lượng | RQ-03 |
| Baseline | 2: Keyword/regex extraction và model nền chưa fine-tune; cùng split/input/candidate pool | RQ-06 |
| Ablation | Ít nhất 2 (EXP-03) | RQ-06 |
| Chất lượng | Macro field/span F1 ≥ 0,85 và hơn baseline mạnh nhất đã khóa ≥ 5 điểm phần trăm; nộp metric chính/phụ, CI 95%, slices, calibration/coverage nếu có | RQ-07, STANDARD mục 5 |
| Ca tích hợp | ≥ 30 ca (SYS-05) | RQ-10 |
| Phân tích lỗi | ≥ 20 lỗi model | RQ-10 |
| Tái lập | Chạy lại được từ checkout sạch; demo chấp nhận/từ chối và model down | RQ-10 |
| Dữ liệu | Có quyền sử dụng, manifest (DATA-01..04) | RQ-01, RQ-03 |
| Bảng nhiều dòng | Nếu schema có trường dạng bảng: cell F1 ≥ 0,75 và báo cáo row alignment accuracy. Schema F01–F13 hiện chưa có trường bảng; có thêm hay không (ví dụ lịch thanh toán) đang Pending (§11 #2) | STANDARD mục 5 |
| Validator độc lập | Kiểm tra định dạng, currency, tổng tiền bằng validator độc lập (FR-06.14) | STANDARD mục 5 |
| Ca khó Extraction | Thiếu trường, phủ định, mâu thuẫn, nhiều dòng/trang, đối tượng gần tên | DATA-04 |
| Nhãn chủ quan | ≥ 20% mẫu kiểm tra có hai người gán độc lập; báo cáo agreement | DATA-02 |
| Chống rò rỉ | Theo phương án PMP-47 và review PMP-28: train 70% (350), validation 10% (50), test 20% (100) trên mục tiêu 500 tài liệu độc lập. Đây là phương án đề xuất, chưa phải dữ liệu đã thu thập; Pending G0, khóa protocol trước train. Cùng tài liệu gốc chỉ thuộc một split; chia trước augmentation/OCR; không tune ngưỡng hoặc chọn checkpoint bằng test. | DATA-03 |
| Dữ liệu tổng hợp | Chỉ bổ sung train/stress test; không dùng test toàn dữ liệu tự sinh theo rule model đang học | DATA-01 |
| Protocol và báo cáo | `experiment_protocol.md`; ba seed khi có ngẫu nhiên; CI 95% bootstrap theo đơn vị độc lập | EXP-01, EXP-04 |

**Liên kết với các task khác:**
- **PMP-56 v0.7** (SIG-G0-DEC-12, SIG-G0-BRR-43 đến BRR-45): Conditional Go thiết kế/chuẩn bị dữ liệu; No-Go huấn luyện khi chưa đủ điều kiện; G0 tổng thể chưa Passed.
- **PMP-47** khảo sát: có đủ dữ liệu, giấy phép, nhãn để đạt các ngưỡng này không; đề xuất protocol.
- **PMP-49** kết luận Go/No-Go G0 dựa trên PMP-47 và PMP-48 cùng tài nguyên máy.
- Tài liệu này xác định **cái cần đo**; PMP-47/49 xác định **có đo được và đạt được hay không**.

### 9.2 Điều kiện nghiệm thu

**A. Nghiệm thu tài liệu PMP-28** (nhiệm vụ này)
- Đủ các mục; nhánh REJECTED trong sơ đồ tách khỏi ACCEPTED.
- RTM phủ đủ 10 RQ và có ánh xạ SYS/LOCAL (§8.2).
- Markdown và drawio đồng bộ.
- Chính sách chưa chốt ghi **Pending** (§11), không tự xác nhận hoàn thành.
- **Không yêu cầu** thu thập đủ dataset, huấn luyện model, triển khai AI runtime hoặc hoàn thành G0–G4.

**B. Nghiệm thu chức năng AI hoàn chỉnh** (các giai đoạn sau)

| Cổng | Bằng chứng bắt buộc | Trạng thái |
|---|---|---|
| G0 | Chốt bài toán, data feasibility, protocol, ngưỡng/hardware được duyệt | Chưa thực hiện (PMP-47/49) |
| G1 | Dataset, labeling guide, manifest/checksum, split IDs, leakage audit, agreement | Chưa thực hiện |
| G2 | Code train/infer/eval, checkpoint, seed, 2 baseline, 2 ablation, CI/slice/error analysis | Chưa thực hiện |
| G3 | Tích hợp, 30 ca, quyền/version/idempotency, model down | Chưa thực hiện |
| G4 | Demo end-to-end, tái lập từ checkout sạch, rollback, bằng chứng local-only | Chưa thực hiện |

---

## 10. Ma trận truy vết (RTM)

| BR | UR | MF-06 (bước) | FR | AC | RQ-AI-01 |
|---|---|---|---|---|---|
| R03, R06 | UR-06.1 | 1 | FR-06.1 | AC-06.1 | RQ-01, 04, 09 |
| R03 | UR-06.3 | 2 | FR-06.2 | AC-06.2 | RQ-01, 05 |
| R05 | UR-06.5 | 3 | FR-06.3 | AC-06.3 | RQ-09 |
| R05, R10 | UR-06.1 | 4 | FR-06.4 | AC-06.4 | RQ-02, 09 |
| R02, R03 | UR-06.2 | 5 | FR-06.5 | AC-06.5 | RQ-04, 07 |
| R03 | UR-06.3 | 5 | FR-06.6 | AC-06.6 | RQ-04, 05 |
| R01, R04, R07 | UR-06.4 | 6 | FR-06.7 | AC-06.7 | RQ-08 |
| R04, R06 | UR-06.4 | 7 | FR-06.8 | AC-06.8 | RQ-08, 09 |
| R06 | UR-06.3 | 8 | FR-06.9 | AC-06.9 | RQ-09 |
| R08 | UR-06.4 | 8 | FR-06.10 | AC-06.10 | RQ-01, 03 |
| R01 | — | (nghiệm thu) | FR-06.11 | AC-06.11 | RQ-03, 06, 07, 10 |
| R05, R09 | UR-06.1 | 4 | FR-06.12 | AC-06.12 | RQ-02 |
| R09 | — | (chuẩn bị dữ liệu) | FR-06.13 | AC-06.13 | RQ-01, 03 |
| R04 | UR-06.3 | 5, 7 | FR-06.14 | AC-06.14 | RQ-07, 08 |

**Kiểm tra phủ 10 RQ:**

| RQ | Nội dung rút gọn | FR phủ |
|---|---|---|
| RQ-01 | Dữ liệu và nhãn (input, ground truth do người gán, absent) | FR-06.1, 06.2, 06.10, 06.13 |
| RQ-02 | Model tự học (clause/span extractor + entity linker, party role, artifact huấn luyện) | FR-06.4, 06.12 |
| RQ-03 | Quy mô và split | FR-06.11, 06.10, 06.13 |
| RQ-04 | Output và giải thích (page/span/confidence/version/abstained) | FR-06.1, 06.5, 06.6 |
| RQ-05 | Độ khó bắt buộc | FR-06.2, 06.6 |
| RQ-06 | So sánh công bằng (2 baseline, 2 ablation) | FR-06.11 |
| RQ-07 | Chất lượng định lượng | FR-06.5, 06.11, 06.14 |
| RQ-08 | Gắn vào nghiệp vụ | FR-06.7, 06.8, 06.14 |
| RQ-09 | Chạy nội bộ và vận hành | FR-06.1, 06.3, 06.4, 06.8, 06.9; SYS-01..04, LOCAL-01..03 (§8.2) |
| RQ-10 | Bằng chứng nghiệm thu | FR-06.11 |

Cả 10 RQ đều có ít nhất một FR.

---

## 11. Chính sách chưa chốt (trạng thái Pending)

| # | Nội dung | Liên quan | Trạng thái |
|---|---|---|---|
| 1 | Danh sách trường F01–F13, loại "điều khoản quan trọng" và người duyệt schema | RQ-01, G0 | Pending G0 |
| 2 | Có thêm trường dạng bảng (ví dụ lịch thanh toán) vào schema không | STANDARD mục 5 | Pending G0 |
| 3 | Xác nhận ngưỡng Extraction khả thi với dữ liệu/hardware (ngưỡng ban đầu ở §9, chưa có kết quả đo) | RQ-07 | Pending G0 |
| 4 | Người review được ủy quyền; quyền xem/chấp nhận theo group nào | PMP-56 | Pending |
| 5 | Timeout, số lần retry, ngưỡng abstain, budget p50/p95 | PMP-49, SYS-04 | Pending G0 |
| 6 | Giấy phép/consent dữ liệu hợp đồng và nguồn dataset | PMP-47, DATA-01 | Pending |

---

## 12. Version và Change Log

| Version | Ngày | Người | Thay đổi |
|---|---|---|---|
| 0.1 | 25/12/2026 | Nguyễn Huỳnh Thiên Phúc | Tạo đặc tả PMP-28 dựa trên bản PMP-39 v0.3; thêm sơ đồ draw.io SIG-MF-06. |
| 0.2 | 01/01/2027 | Nguyễn Huỳnh Thiên Phúc | Sửa review Thành: đồng bộ phương án split với PMP-47 (350/50/100 trên mục tiêu 500, Pending G0); làm rõ local-only theo PMP-56 v0.7 BRR-43; đồng bộ bước 4 sơ đồ. Không phát sinh kết quả thực nghiệm. |
