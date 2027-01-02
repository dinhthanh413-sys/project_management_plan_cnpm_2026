# PMP-27 & PMP-28 – Báo cáo Bàn giao Kỹ thuật Phân hệ AI (SIG-AI-01 & SIG-AI-02)

## 1. Thông tin Bàn giao
| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Mã nhiệm vụ bàn giao | PMP-27 & PMP-28 (Bàn giao tài liệu và kiến thức AI cho Tuấn) |
| Nguồn đặc tả gốc | PMP-38 (Đặc tả AI-02), PMP-39 (Đặc tả AI-01), PMP-47, PMP-48, PMP-49, PMP-56 |
| Người bàn giao | Nguyễn Huỳnh Thiên Phúc (Odoo Technical) |
| Người nhận bàn giao | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Ngày bàn giao | 23/12/2026 |

---

## 2. Chi tiết Kỹ thuật Chức năng SIG-AI-01 (PMP-39)

### 2.1. Mục tiêu và Phạm vi
- Trích xuất 11 trường thông tin có cấu trúc từ hợp đồng (PDF/DOCX) trước khi ký.
- Model vận hành 100% Local-only (Air-gapped), tuyệt đối không dùng Cloud API bên thứ ba. Dữ liệu đề nghị trích xuất nằm riêng biệt, không thay đổi chứng từ gốc.

### 2.2. Dữ liệu Đầu vào, Đầu ra và Schema (11 trường)
- **Input:** Tập tin hợp đồng nguồn (PDF/DOCX).
- **Schema 11 trường thông tin:**
  1. `contract_number`: Số hiệu hợp đồng.
  2. `party_names`: Tên các bên tham gia.
  3. `party_roles`: Vai trò pháp lý từng bên (tách riêng với tên thực thể theo RQ-02).
  4. `sign_date`: Ngày ký hợp đồng.
  5. `effective_date`: Ngày hiệu lực.
  6. `expiration_date`: Ngày hết hạn / thời hạn.
  7. `total_value_numeric`: Giá trị bằng số (Float + Currency).
  8. `total_value_text`: Giá trị bằng chữ.
  9. `key_obligations`: Nghĩa vụ cốt lõi từng bên.
  10. `critical_clauses`: Các điều khoản quan trọng (Bảo mật, Phạt vi phạm, Luật điều chỉnh).
  11. `appendix_amendments`: Điều khoản sửa đổi trong phụ lục.
- **Output:** Dạng JSON chuẩn gồm `field_name`, `value`, `page_number`, `span_location`, `confidence_score`, `warnings` và nhãn `absent` (khi trường không xuất hiện trong hợp đồng).
- **Trạng thái `abstained`:** Xuất hiện khi độ tự tin dưới ngưỡng hoặc mâu thuẫn dữ kiện.

### 2.3. Mô hình & Thuật toán
- **Pretrained Backbone:** Fine-tune `vinai/phobert-base-v2` hoặc `FacebookAI/xlm-roberta-base`.
- **Tác vụ:** Span Classification kết hợp Entity Linking (tách vai trò thực thể).

---

## 3. Chi tiết Kỹ thuật Chức năng SIG-AI-02 (PMP-38)

### 3.1. Mục tiêu và Phạm vi
- Tự động so sánh điều khoản hợp đồng với các điều kiện trong Playbook đã phê duyệt.
- AI đóng vai trò Trợ lý Gợi ý (Proposal Engine); người review có quyền chốt quyết định cuối cùng. Tuyệt đối không tự từ chối hợp đồng và không đưa ra tư vấn pháp lý tự động.

### 3.2. Cặp Đầu vào và Bộ 4 Nhãn Nghiệp vụ
- **Input:** Cặp văn bản `(Clause_i, PolicyCondition_j)`.
- **Bộ 4 Nhãn Nghiệp vụ:**
  1. `compliant`: Điều khoản hợp đồng tuân thủ đầy đủ Playbook.
  2. `deviation`: Điều khoản hợp đồng sai khác / vi phạm Playbook.
  3. `missing`: Hợp đồng thiếu hoàn toàn điều khoản tương ứng với Playbook.
  4. `insufficient-context`: Không đủ dữ kiện để kết luận.
- **Output:** JSON chứa `predicted_label`, `source_clause_span`, `playbook_span`, `confidence_score`, `rationale` và `input_snapshot`.

### 3.3. Mô hình & Quy trình Gán nhãn
- **Pretrained Backbone:** Cross-Encoder Pair Classifier / NLI fine-tune trên PhoBERT/XLM-R.
- **Kiểm soát nhãn chủ quan (DATA-02):** 20% mẫu kiểm tra bởi 2 người gán nhãn độc lập (Cohen's Kappa $\kappa \ge 0{,}70$).

---

## 4. Kiến trúc Tích hợp Local-Only và Vận hành ERP

### 4.1. Luồng xử lý Bất đồng bộ qua Odoo Queue Job Worker
1. Người dùng kích hoạt trên Odoo Sign UI.
2. ERP đưa task vào Odoo Queue Job Worker và trả UI ngay.
3. Worker tải checkpoint model nội bộ (ONNX / PyTorch Engine) và chạy suy luận CPU (< 3s/trang).

### 4.2. Các Cơ chế An toàn Hệ thống
- **Idempotency Key:** `SHA256(Document_Hash + Playbook_Version + Cutoff_Timestamp)` chống chạy lặp model.
- **Timeout:** 120 giây cho mỗi tài liệu.
- **Retry Strategy:** Exponential Backoff Retry tối đa 3 lần khi gặp lỗi hệ thống tạm thời. Nếu trạng thái chuyển `FAILED`, luồng xem và ký ERP vẫn hoạt động bình thường.

---

## 5. Trạng thái Gate G0 & Định hướng Giai đoạn tiếp theo (PMP-49)
- **Trạng thái G0:** **PENDING G0** đối với cả hai chức năng (tuân thủ quy định `SIG-G0-BRR-44` của PMP-56 v0.3) do khuyết dữ liệu tiếng Việt có nhãn (0 mẫu hiện có).
- **Định hướng G1–G2:** Sau khi phê duyệt Playbook (`SIG-G0-DEC-12`), gán nhãn dữ liệu (500 mẫu AI-01, 2.000 cặp AI-02) và cấp GPU rời (VRAM $\ge$ 16GB), mô hình sẽ tiến hành huấn luyện thực tế.
