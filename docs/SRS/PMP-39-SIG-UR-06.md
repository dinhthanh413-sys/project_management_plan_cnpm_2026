# PMP-39 — Đặc tả yêu cầu SIG-UR-06: AI trích xuất thông tin hợp đồng (SIG-AI-01)

| Mục | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-39 |
| Người thực hiện | Nguyễn Huỳnh Thiên Phúc |
| Reviewer | Trần Đình Thành |
| Phạm vi | Đặc tả yêu cầu. **Chưa triển khai AI.** |
| Truy vết | SIG-BR-05 → SIG-UR-06 → SIG-FR-06 / SIG-MF-06 / SIG-AC-06 / SIG-AI-01-RQ-01…10 |
| Nguồn | `REQUIREMENTS.md` mục 5, 13.1 (SIG-MF-06, SIG-AC-06); `CUSTOMIZATION.md` mục 4; `EXAMPLES.md` mục 4 |
| Trạng thái | Bản nháp v0.2 |

> **Quy ước mã.** SIG-FR-06, SIG-MF-06, SIG-AC-06, SIG-AI-01-RQ-01…10 là mã **gốc** trong REQUIREMENTS.md. Mã `BR-05-Rxx`, `UR-06.x`, `FR-06.x`, `AC-06.x`, `Fxx` là mã **do nhóm đặt thêm** để chia nhỏ (REQUIREMENTS.md chỉ có một dòng SIG-FR-06 và một AC-06 gộp). SIG-BR-05 và SIG-UR-06 là cấu trúc quản lý của nhóm trên Jira (PMP-21, PMP-28), không có nguyên văn trong REQUIREMENTS.md; các quy tắc ở §2 được rút ra từ RQ-01…10 và mục 13.1.

---

## 1. Mục đích và phạm vi

AI-01 là model do nhóm **tự huấn luyện/fine-tune** để **đề xuất** thông tin quan trọng của hợp đồng trước khi ký (bên ký, ngày, giá trị, nghĩa vụ, điều khoản), kèm page/span nguồn và confidence. Kết quả là **đề nghị**, người dùng có quyền xem lại, sửa hoặc từ chối. AI **không kết luận chữ ký thật hoặc hợp đồng có hiệu lực** (RQ-08).

**Trong phạm vi:** đầu vào, schema trích xuất, nguồn, confidence, xử lý thiếu/mâu thuẫn/ca khó, quyền và bảo mật, luồng người dùng xác nhận, vận hành nền, tiêu chí đánh giá.

**Ngoài phạm vi (PMP-39):** huấn luyện và triển khai model, thu thập dữ liệu (PMP-47), kết luận Go/No-Go (PMP-49), phát hiện sai khác điều khoản (AI-02, PMP-38).

**Điểm tích hợp:** kích hoạt tại SIG-MF-01 (chuẩn bị hồ sơ) và SIG-MF-03 (xem/quyết định ký) dưới dạng màn hình kiểm tra trước ký.

**Tác nhân** (theo SIG-MF-06): người chuẩn bị hợp đồng, người review được ủy quyền, người ký có quyền xem. Quyền áp theo từng thao tác, không cấp toàn bộ quyền cho mọi tác nhân. Batch chỉ chạy theo lịch/phạm vi đã duyệt.

---

## 2. Business Rules (SIG-BR-05)

| Mã | Quy tắc | Nguồn |
|---|---|---|
| BR-05-R01 | AI chỉ đưa ra **đề nghị**; người dùng có quyền là người quyết định. Không nghiệm thu bằng prompt, screenshot hay output ghi cứng. | RQ-08, AC-06 |
| BR-05-R02 | Mọi trường/điều khoản phải kèm **page/span** nguồn và confidence. | RQ-04 |
| BR-05-R03 | Thiếu dữ kiện thì trả lý do hoặc nhãn **absent**, không bịa giá trị. Không đủ căn cứ thì **abstained**. | MF-06 bước 2, 5; RQ-01, RQ-04 |
| BR-05-R04 | Đề nghị AI **tách riêng** khỏi chứng từ gốc; áp dụng kết quả phải qua quyền, version check, validator và xác nhận con người. | RQ-08 |
| BR-05-R05 | Model tự học, tự vận hành nội bộ; **không dùng API ngoài** thay phần học. | RQ-02, RQ-09 |
| BR-05-R06 | Nguồn đổi version hoặc quyền bị thu hồi thì đề nghị cũ **hết hiệu lực**; không áp snapshot cũ vào bản mới. | RQ-09, MF-06 |
| BR-05-R07 | Không kết luận chữ ký thật hoặc hợp đồng có hiệu lực pháp lý. | RQ-08, mục 9 |
| BR-05-R08 | Feedback của người dùng chỉ vào bộ dữ liệu **phiên bản sau** khi đã review. | MF-06 bước 8 |

## 3. User Requirements (SIG-UR-06)

| Mã | Yêu cầu người dùng |
|---|---|
| UR-06.1 | Khi chuẩn bị hoặc xem hồ sơ ký, tôi yêu cầu hệ thống gợi ý các thông tin chính của hợp đồng. |
| UR-06.2 | Tôi thấy mỗi giá trị kèm đoạn nguồn (trang, vị trí) và mức chắc chắn, để kiểm tra nhanh. |
| UR-06.3 | Tôi được cảnh báo khi thiếu thông tin, mâu thuẫn hoặc AI không đủ căn cứ, để tập trung xem lại. |
| UR-06.4 | Tôi sửa hoặc từ chối từng đề nghị (kèm lý do) hoặc chấp nhận, và hệ thống lưu lại. |
| UR-06.5 | Tôi theo dõi được tiến trình xử lý nền (chờ/đang chạy/hoàn tất/thất bại) và vẫn làm việc bình thường khi AI lỗi. |

---

## 4. Main Flow Diagram — SIG-MF-06

![Main Flow Diagram - SIG-MF-06](./diagrams/PMP-39-SIG-MF-06.svg)


### Mô tả từng bước

| Bước | Mô tả | Vì sao | Nguồn |
|---|---|---|---|
| 1 | Chọn hồ sơ; server xác minh quyền; chốt snapshot (hợp đồng PDF/DOCX đúng version, schema, text, page spans). | Biết chính xác AI đã đọc bản nào. | MF-06 b1, RQ-01 |
| 2 | Kiểm tra schema/chất lượng; thiếu thì trả lý do. | Tránh suy đoán trên dữ liệu hỏng. | MF-06 b2 |
| 3 | Tạo request có idempotency key; đẩy vào queue; trả mã theo dõi. | Bấm hai lần không chạy hai lần; xử lý lâu thì chạy nền. | MF-06 b3, RQ-09, mục 8 |
| 4 | Worker kiểm tra lại nguồn/quyền rồi chạy checkpoint tự huấn luyện. | Quyền/nguồn có thể đổi trong lúc chờ. | MF-06 b4 |
| 5 | Validate theo ngưỡng; tạo đề nghị; abstain nếu không chắc. | Thà nói "không biết" còn hơn trả sai. | MF-06 b5, RQ-04 |
| 6 | Hiển thị gốc, gợi ý, bằng chứng, độ chắc chắn; người dùng sửa/từ chối có lý do. | Con người quyết định. | MF-06 b6 |
| 7 | Khi chấp nhận, kiểm tra lại quyền/version/validator, trong đúng ranh giới MF-01/03. | Nguồn có thể đổi giữa lúc xem và lúc chấp nhận. | MF-06 b7, RQ-08 |
| 8 | Lưu quyết định, trace; thu hồi quyền hoặc đổi nguồn thì đề nghị cũ expired; feedback vào dataset sau. | Truy vết, cải thiện model về sau. | MF-06 b8 |

---

## 5. Đầu vào và phiên bản tài liệu

| Thuộc tính | Yêu cầu |
|---|---|
| Định dạng | Hợp đồng **PDF/DOCX** đúng version (RQ-01). |
| Văn bản và vị trí | Có text và page spans. Hợp đồng **scan kém** là ca khó bắt buộc xử lý (RQ-05): trả cảnh báo/unknown/abstain thay vì đoán. |
| Phiên bản | Mỗi lần chạy ghi `input_snapshot`, `document_checksum`, `source_version`, `schema_version`, `model_version`, `cutoff` (RQ-04). |
| Schema | Schema bên ký/ngày/giá trị/nghĩa vụ phải **được duyệt** và chốt trong manifest cùng nguồn, quyền (RQ-01). |
| Thay đổi | Nguồn đổi version hoặc quyền bị thu hồi thì đề nghị cũ expired (BR-05-R06). |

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
  "value": "150000000",
  "status": "extracted",
  "page": 3,
  "span": [120, 180],
  "confidence": 0.91,
  "warnings": []
}
```

### Cấu trúc đầu ra của cả lần chạy (RQ-04)

`input_snapshot`, `cutoff`, `model_version`, `source_version`, `schema_version`, danh sách trường (như trên), `warnings` thiếu/mâu thuẫn, trạng thái proposed / abstained / failed, mã theo dõi job.

---

## 7. Yêu cầu chức năng chi tiết — SIG-FR-06

REQUIREMENTS.md chỉ có một dòng SIG-FR-06. Nhóm chia thành các FR con để dễ viết AC và truy vết; mỗi FR con dẫn về RQ gốc.

| Mã | Yêu cầu | Input | Output | Ràng buộc / tham số | Acceptance Criteria | RQ |
|---|---|---|---|---|---|---|
| FR-06.1 | Chọn phạm vi, kiểm tra quyền server, chốt snapshot | Hồ sơ, người yêu cầu | Snapshot (version, checksum, schema, page spans) | Kiểm tra quyền ở server, kể cả gọi trực tiếp RPC | AC-06.1: người không có quyền bị từ chối; snapshot gắn đúng version. | 01, 04, 09 |
| FR-06.2 | Kiểm tra schema và chất lượng dữ liệu | Snapshot | Hợp lệ hoặc lý do thiếu dữ kiện | Không bịa target; scan kém xử lý theo RQ-05 | AC-06.2: dữ liệu thiếu trả lý do rõ, không sinh giá trị. | 01, 05 |
| FR-06.3 | Tạo request idempotent, đưa job vào queue | Snapshot hợp lệ | Mã theo dõi, trạng thái chờ/đang chạy/hoàn tất/thất bại | Idempotency key, timeout, retry, failed state | AC-06.3: gửi lại cùng key không tạo job/hiệu ứng trùng; timeout → failed có mã. | 09 |
| FR-06.4 | Trích trường và điều khoản bằng checkpoint tự huấn luyện | Văn bản + schema | Trường, điều khoản, party role tách khỏi tên thực thể, nhãn absent | Model nội bộ, không API ngoài; model registry/checksum | AC-06.4: chạy bằng checkpoint nhóm huấn luyện; không có lời gọi dịch vụ AI bên ngoài. | 02, 09 |
| FR-06.5 | Xuất kết quả chuẩn | Kết quả model | Đề nghị có page/span/confidence, version, trạng thái abstained | Ngưỡng đã khóa từ G0 | AC-06.5: mỗi trường đủ page/span/confidence; trường không đủ căn cứ là abstained. | 04, 07 |
| FR-06.6 | Cảnh báo thiếu, mâu thuẫn và ca khó | Kết quả model | Cảnh báo thiếu/mâu thuẫn | Ca khó: nhiều bên, phụ lục sửa điều khoản, tiền chữ ≠ số, ngày ký ≠ hiệu lực, scan kém; ít nhất **hai điều kiện khó cùng lúc** | AC-06.6: từng ca khó có dữ liệu và kết quả mong đợi; có ca kết hợp ≥2 điều kiện khó. | 04, 05 |
| FR-06.7 | Hiển thị và cho người dùng sửa/từ chối/chấp nhận | Đề nghị | Quyết định kèm lý do | Giữ đề nghị tách khỏi chứng từ gốc; không kết luận hiệu lực | AC-06.7: hiển thị dữ liệu gốc, gợi ý, bằng chứng, độ chắc chắn; từ chối bắt buộc lý do. | 08 |
| FR-06.8 | Kiểm tra lại khi chấp nhận | Quyết định chấp nhận | Áp dụng hoặc conflict | Quyền, version, validator; chấp nhận đồng thời | AC-06.8: hai người chấp nhận đồng thời chỉ có một hiệu ứng; người còn lại nhận conflict. | 08, 09 |
| FR-06.9 | Làm hết hiệu lực khi nguồn/quyền đổi | Sự kiện đổi nguồn/thu hồi quyền | Đề nghị cũ expired | Kiểm tra cả khi job đang chạy | AC-06.9: đổi version nguồn hoặc thu hồi quyền thì không áp được kết quả cũ. | 09 |
| FR-06.10 | Lưu quyết định, trace và feedback | Quyết định | Bản ghi + artifact/source trace; feedback vào dataset phiên bản sau | Feedback chỉ sau review | AC-06.10: truy ngược được ai quyết định gì trên snapshot nào. | 01, 03 |
| FR-06.11 | Đánh giá và bằng chứng nghiệm thu | Tập test độc lập | Báo cáo metric, so sánh baseline/ablation, phân tích lỗi | Xem §9 | AC-06.11: đủ điều kiện §9; thiếu artifact hoặc một gate G0..G4 thì chưa đạt. | 03, 06, 07, 10 |

---

## 8. Tình huống đặc biệt

| Tình huống | Xử lý hệ thống | Xử lý người dùng |
|---|---|---|
| **Thiếu dữ liệu** (trường không có trong hợp đồng hoặc dữ liệu không đạt) | Nhãn **absent** hoặc trả lý do; không bịa | Nhập tay hoặc xác nhận "không có" |
| **Mâu thuẫn** (ví dụ ngày ký ở hai nơi khác nhau, số tiền chữ ≠ số) | Cảnh báo mâu thuẫn, liệt kê các giá trị kèm nguồn | Chọn hoặc nhập giá trị đúng |
| **Không đủ tin cậy / không đủ căn cứ** | Trạng thái **abstained** | Xem lại thủ công |
| **Ca khó**: nhiều bên; phụ lục sửa điều khoản; ngày ký ≠ ngày hiệu lực; scan kém | Trả cảnh báo/unknown hoặc đề nghị phù hợp, không bỏ guardrail | Review kỹ |
| **Nguồn/quyền đã đổi** | Dừng hoặc expired; không áp snapshot cũ | Chạy lại trên bản mới |
| **Model timeout / down / OOM** | Job failed có mã theo dõi; retry chống trùng; luồng nghiệp vụ gốc vẫn dùng được | Làm tay hoặc thử lại |
| **Chấp nhận đồng thời / retry** | Một hiệu ứng duy nhất; người còn lại nhận conflict hoặc kết quả đã áp | Tải lại |

---

## 9. Tiêu chí đánh giá và liên kết PMP-47 / PMP-49

Các ngưỡng là **yêu cầu đề bài, chưa phải kết quả đo**; chỉ được điều chỉnh qua G0 **trước khi train**, không hạ sau khi mở test (RQ-07). Nhóm metric: **Extraction** (ngưỡng chi tiết ở mục 5 của AI_REQUIREMENTS_STANDARD.md, chưa có file trong tay; các số F1 dưới đây lấy theo mô tả PMP-47 trong tài liệu bàn giao).

| Tiêu chí | Yêu cầu | Nguồn |
|---|---|---|
| Quy mô dữ liệu | Sàn 500 tài liệu/record, 20 biến thể | RQ-03 |
| Tập test | 100 đối tượng, gồm 5 biến thể chưa thấy | RQ-03 |
| Chia dữ liệu | Group theo tài liệu gốc; holdout layout/schema/nguồn; **chia trước augment/OCR**; ground truth có span và absent | RQ-03 |
| Dữ liệu chưa đủ | Phải **dừng G0**, không dựng test ngẫu nhiên để đạt số lượng | RQ-03 |
| Baseline | 2: Keyword/regex extraction và model nền chưa fine-tune; cùng split/input/candidate pool | RQ-06 |
| Ablation | Ít nhất 2 (EXP-03) | RQ-06 |
| Chất lượng | Macro field/span F1 ≥ 0,85 và hơn baseline mạnh nhất ≥ 5 điểm phần trăm (theo PMP-47); nộp metric chính/phụ, CI/slices, calibration/coverage | RQ-07 |
| Ca tích hợp | ≥ 30 ca (SYS-05) | RQ-10 |
| Phân tích lỗi | ≥ 20 lỗi model | RQ-10 |
| Tái lập | Chạy lại được từ checkout sạch; demo chấp nhận/từ chối và model down | RQ-10 |
| Dữ liệu | Có quyền sử dụng, manifest (DATA-01..04) | RQ-01, RQ-03 |

**Liên kết với các task khác:**
- **PMP-47** khảo sát: có đủ dữ liệu, giấy phép, nhãn để đạt các ngưỡng này không; đề xuất protocol.
- **PMP-49** kết luận Go/No-Go G0 dựa trên PMP-47 và PMP-48 cùng tài nguyên máy.
- Tài liệu này xác định **cái cần đo**; PMP-47/49 xác định **có đo được và đạt được hay không**.

---

## 10. Ma trận truy vết (RTM)

| BR | UR | MF-06 (bước) | FR | AC | RQ-AI-01 |
|---|---|---|---|---|---|
| R03, R06 | UR-06.1 | 1 | FR-06.1 | AC-06.1 | RQ-01, 04, 09 |
| R03 | UR-06.3 | 2 | FR-06.2 | AC-06.2 | RQ-01, 05 |
| R05 | UR-06.5 | 3 | FR-06.3 | AC-06.3 | RQ-09 |
| R05 | UR-06.1 | 4 | FR-06.4 | AC-06.4 | RQ-02, 09 |
| R02, R03 | UR-06.2 | 5 | FR-06.5 | AC-06.5 | RQ-04, 07 |
| R03 | UR-06.3 | 5 | FR-06.6 | AC-06.6 | RQ-04, 05 |
| R01, R04, R07 | UR-06.4 | 6 | FR-06.7 | AC-06.7 | RQ-08 |
| R04, R06 | UR-06.4 | 7 | FR-06.8 | AC-06.8 | RQ-08, 09 |
| R06 | UR-06.3 | 8 | FR-06.9 | AC-06.9 | RQ-09 |
| R08 | UR-06.4 | 8 | FR-06.10 | AC-06.10 | RQ-01, 03 |
| R01 | — | (nghiệm thu) | FR-06.11 | AC-06.11 | RQ-03, 06, 07, 10 |

**Kiểm tra phủ 10 RQ:**

| RQ | Nội dung rút gọn | FR phủ |
|---|---|---|
| RQ-01 | Dữ liệu và nhãn (input, ground truth, absent) | FR-06.1, 06.2, 06.10 |
| RQ-02 | Model tự học (extractor + entity linker, party role) | FR-06.4 |
| RQ-03 | Quy mô và split | FR-06.11, 06.10 |
| RQ-04 | Output và giải thích (page/span/confidence/version/abstained) | FR-06.1, 06.5, 06.6 |
| RQ-05 | Độ khó bắt buộc | FR-06.2, 06.6 |
| RQ-06 | So sánh công bằng (2 baseline, 2 ablation) | FR-06.11 |
| RQ-07 | Chất lượng định lượng | FR-06.5, 06.11 |
| RQ-08 | Gắn vào nghiệp vụ | FR-06.7, 06.8 |
| RQ-09 | Chạy nội bộ và vận hành | FR-06.1, 06.3, 06.4, 06.8, 06.9 |
| RQ-10 | Bằng chứng nghiệm thu | FR-06.11 |

Cả 10 RQ đều có ít nhất một FR.

---

## 11. Câu hỏi còn mở (cần Thành / nhóm chốt)

| # | Câu hỏi | Liên quan |
|---|---|---|
| 1 | Danh sách trường F01–F13 và loại "điều khoản quan trọng" đã đủ chưa; ai duyệt schema? | RQ-01, G0 |
| 2 | Ngưỡng cụ thể nhóm metric Extraction trong AI_REQUIREMENTS_STANDARD.md mục 5. | RQ-07 |
| 3 | Ai là "người review được ủy quyền"? Quyền xem/chấp nhận kết quả AI theo group nào? | PMP-56 |
| 4 | Timeout, số lần retry, ngưỡng abstain. | PMP-49 |
| 5 | Dữ liệu hợp đồng có thể dùng hợp pháp ở đâu (giấy phép)? | PMP-47 |

---

## 12. Version và Change Log

| Version | Ngày | Người | Thay đổi |
|---|---|---|---|
| 0.1 | 18/12/2026 | Nguyễn Huỳnh Thiên Phúc | Tạo bản nháp từ mô tả Jira. |
| 0.2 | 18/12/2026 | Nguyễn Huỳnh Thiên Phúc | Đối chiếu nguyên văn REQUIREMENTS.md mục 5, 13.1: viết lại MF-06 đủ 8 bước, thêm nghĩa vụ/phụ lục/tiền bằng chữ vào schema, bổ sung abstained/idempotency/queue/expired, đưa scan kém vào ca khó bắt buộc, điền đối chiếu 10 RQ. |
