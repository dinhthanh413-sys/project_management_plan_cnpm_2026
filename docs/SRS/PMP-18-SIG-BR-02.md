# PMP-18 – SIG-BR-02: Yêu cầu nghiệp vụ về lời mời, xác minh và quyết định ký

## 1. Metadata

| Thuộc tính | Nội dung |
|---|---|
| Dự án | CNPM 2026 – Odoo Sign ERP |
| Mã nhiệm vụ | PMP-18 |
| Mã yêu cầu | SIG-BR-02 |
| Owner luồng (MF-02, MF-03) | Nguyễn Thiên Phúc |
| Reviewer | Trần Đình Thành |
| Phiên bản | v0.1 |
| Ngày lập | 27/12/2026 |
| Trạng thái | Draft – chờ review |
| Baseline chính sách | PMP-56 v0.6 (26/12/2026, chờ review) – xem mục 11 |
| Vị trí lưu | `docs/SRS/PMP-18-SIG-BR-02.md` |
| Pull Request / Jira | Chưa cập nhật |

Tài liệu này mô tả yêu cầu cấp nghiệp vụ. Các quyết định DEC ở trạng thái **Adopted for PoC**: dùng cho phân tích và thiết kế, còn chờ chủ nghiệp vụ xác nhận trước khi lập trình nghiệp vụ. Chưa có nội dung nào được kiểm thử runtime.

## 2. Phát biểu yêu cầu nghiệp vụ

**SIG-BR-02:** Doanh nghiệp cần phát hành lời mời, xác minh người ký và ghi nhận quyết định ký sao cho không ký sai danh tính, sai quyền hoặc sai thứ tự; mỗi quyết định gắn đúng người, đúng lượt và đúng phiên bản tài liệu.

### 2.1. Vấn đề

- Người không được chỉ định có URL hoặc lời mời bị lộ có thể tìm cách xem hoặc ký thay.
- Người ký có thể thao tác khi chưa đến lượt, hoặc trên phiên bản đã thay đổi.
- Lời mời cũ, token đã dùng hoặc yêu cầu gửi lặp có thể tạo quyết định sai hoặc trùng.
- Nếu không lưu được ai quyết định, lúc nào, trên bản nào thì không đối soát được.

### 2.2. Giá trị nghiệp vụ

| Giá trị | Dấu hiệu đạt được |
|---|---|
| Giảm rủi ro ký sai danh tính | Chỉ có URL thì không ký được |
| Giữ đúng trách nhiệm và thứ tự | Lượt sau chỉ mở khi lượt trước hoàn tất hợp lệ |
| Toàn vẹn nội dung | Quyết định không chuyển sang phiên bản khác |
| Truy vết được | Mỗi quyết định biết người, lượt, phiên bản, thời điểm, kết quả xác minh |
| Minh bạch giới hạn | Người ký thấy đúng loại ký và mức xác minh |

## 3. Stakeholder và trách nhiệm

| Stakeholder | Trách nhiệm | Giới hạn |
|---|---|---|
| Requester | Phát hành, gia hạn, cấp lại lời mời cho hồ sơ mình sở hữu | Chỉ ký khi đồng thời được giao lượt ký |
| Signer | Xác minh, xem đúng phiên bản, Đồng ý hoặc Từ chối ở lượt của mình | Không thao tác lượt của người khác |
| Manager | Phát hành, gia hạn, cấp lại trong phạm vi công ty hoặc được phân công | Không ký thay |
| Administrator | Quản trị cấu hình kỹ thuật | Không mặc định xem tài liệu, không ký thay, không bỏ qua kiểm tra |
| Chủ nghiệp vụ | Xác nhận phương thức, tham số, quyền | Chưa xác nhận tại thời điểm lập |
| Người phụ trách an toàn thông tin | Xác nhận mức xác minh và phân quyền | Chưa xác nhận tại thời điểm lập |

Nguồn: REQUIREMENTS mục 3; PMP-56 DEC-02, DEC-08.

## 4. Phạm vi và ranh giới

### 4.1. Trong phạm vi

Phát hành lời mời; xác minh người ký; ký tuần tự; quyền xem và thao tác; xem đúng phiên bản; quyết định Đồng ý hoặc Từ chối; chống xử lý trùng ở cấp nghiệp vụ.

### 4.2. Ngoài phạm vi

- Phân rã Functional Requirement, thiết kế dữ liệu/API, triển khai OTP, viết code, kiểm thử runtime.
- Chữ ký số, chứng thư số, nhà cung cấp ký số, kết luận hiệu lực pháp lý (DEC-10).
- Ký song song và tuyến kết hợp (DEC-03).

### 4.3. Ranh giới với phần việc khác

| Phần việc | Quan hệ với SIG-BR-02 |
|---|---|
| Chuẩn bị hồ sơ và tuyến ký (SIG-MF-01) | Đầu vào: hồ sơ đủ dữ liệu, có phiên bản/checksum, người ký, thứ tự, phương thức, hạn |
| Hoàn thành tuyến và bộ chứng cứ (SIG-MF-04) | Nhận quyết định đã ghi hợp lệ; SIG-BR-02 không tự đánh dấu hồ sơ hoàn tất |
| Từ chối, hết hạn, thu hồi (SIG-MF-05) | SIG-BR-02 ghi quyết định Từ chối và chặn ký khi hồ sơ đã kết thúc; không đặc tả toàn bộ vòng đời |
| AI (SIG-MF-06, 07) | Ngoài phạm vi; AI không có quyền ký |

Ranh giới trên đặt theo luồng SIG-MF. Việc đối chiếu trực tiếp với tài liệu BR-01, BR-03, BR-04 còn Pending (mục 11).

## 5. Baseline PoC áp dụng

| Chủ đề | Quy tắc | Nguồn |
|---|---|---|
| Phương thức ký | Ký ảnh có OTP qua SMS hoặc Email, cho cả người nội bộ và bên ngoài; không tự chuyển kênh | DEC-01 |
| Người nội bộ | Đăng nhập Odoo, kiểm quyền và đúng lượt; vẫn cần OTP khi ký | DEC-02 |
| Người bên ngoài | Lời mời gắn hồ sơ, phiên bản, người ký; xác minh OTP trước khi được thao tác | DEC-02 |
| OTP | Hạn 5 phút; tối đa 5 lần nhập sai; gửi lại cách ít nhất 60 giây; dùng một lần; mã cũ mất hiệu lực khi cấp mã mới | DEC-02 |
| Thứ tự | Chỉ ký tuần tự | DEC-03 |
| Hạn lời mời | Mặc định 7 ngày, không vượt hạn hồ sơ | DEC-04 |
| Hạn hồ sơ | Mặc định 30 ngày từ lúc phát hành; được gia hạn trước khi hết hạn theo quyền, có audit | DEC-04 |
| Cấp lại | Cùng hồ sơ, phiên bản, người ký, lượt; token cũ bị vô hiệu | DEC-05 |
| Đổi nội dung | Tạo hồ sơ/phiên bản mới, tuyến và lời mời mới | DEC-05 |
| Từ chối | Đúng lượt, đủ xác minh, có lý do; hồ sơ chuyển Rejected | DEC-06 |
| Cạnh tranh | Giao dịch hợp lệ commit đầu tiên quyết định; yêu cầu sau phải kiểm tra lại | DEC-09 |

Các tham số phải cấu hình được. **Ba loại hạn độc lập:** OTP hết hạn không làm lời mời hay hồ sơ hết hạn; lời mời hết hạn có thể cấp lại nếu hồ sơ còn hạn; hồ sơ hết hạn chuyển Expired và không tự hồi sinh.

**Giới hạn xác minh:** OTP chỉ cho thấy người thao tác kiểm soát được kênh liên lạc tại thời điểm xác minh. Nó không thay KYC, không chứng minh danh tính pháp lý. Ảnh chữ ký kèm OTP không phải chữ ký số. Kênh SMS chỉ được coi là hoạt động sau khi tích hợp và kiểm thử gateway thật.

## 6. Luồng nghiệp vụ mức cao

```mermaid
flowchart TD
    A[Hồ sơ đã chuẩn bị] --> B{Đúng quyền và đủ dữ liệu?}
    B -- Không --> X1[Không phát hành]
    B -- Có --> C[Phát hành lời mời cho lượt ký]
    C --> D{Lời mời và hồ sơ còn hiệu lực?}
    D -- Không --> X2[Chặn; cấp lại nếu đủ điều kiện]
    D -- Có --> E{Xác minh đúng người, đúng kênh?}
    E -- Không --> X3[Không cấp quyền; giới hạn thử]
    E -- Có --> F{Đúng lượt và đúng phiên bản?}
    F -- Không --> X4[Chặn thao tác ký]
    F -- Có --> G[Xem tài liệu, loại ký, mức xác minh]
    G --> H{Quyết định}
    H -- Đồng ý --> I[Đủ trường, xác minh OTP, ghi Signed]
    H -- Từ chối --> J[Ghi lý do, hồ sơ Rejected]
    I --> K{Còn lượt bắt buộc?}
    K -- Có --> C
    K -- Không --> L[Chuyển sang SIG-MF-04]
```

1. Requester hoặc Manager phát hành hồ sơ đủ điều kiện; hồ sơ chuyển sang chờ ký.
2. Lời mời gắn với hồ sơ, phiên bản, người ký và thời hạn.
3. Người ký được xác minh theo đối tượng (nội bộ hoặc bên ngoài) và kênh đã khai báo.
4. Máy chủ kiểm tra quyền, lượt, trạng thái, phiên bản và checksum.
5. Người ký xem tài liệu, loại ký và mức xác minh.
6. Người ký Đồng ý (đủ trường bắt buộc và OTP) hoặc Từ chối (có lý do, không cần trường ký ảnh).
7. Máy chủ kiểm tra lại điều kiện trước khi ghi nhận; kết quả chưa rõ thì chờ xác minh.

## 7. Business Rules

Mã dùng theo register chung của PMP-56 (`SIG-BRR-xx` là viết gọn của `SIG-G0-BRR-xx`). Không tạo chính sách mới. Cột “Tiêu chí kiểm tra” nêu kết quả mong đợi, chưa phải kết quả đã chạy.

| Mã | Quy tắc | Nguồn | Tiêu chí kiểm tra cấp nghiệp vụ |
|---|---|---|---|
| SIG-BRR-07 | Chỉ phát hành khi đủ dữ liệu bắt buộc, đúng quyền và đã cấu hình phương thức xác minh | REQ MF-02; DEC-02, 08 | Thiếu một trong ba điều kiện thì không phát hành, hồ sơ không chuyển sang chờ ký |
| SIG-BRR-08 | Lời mời/liên kết phải có thời hạn | REQ MF-02, CORE-02; DEC-04 | Mọi lời mời có hạn; mặc định 7 ngày và không vượt hạn hồ sơ |
| SIG-BRR-09 | Biết URL hồ sơ không đủ để ký trái danh tính | REQ AC-02; DEC-02 | Người chỉ có URL, chưa xác minh đúng người, không xem được tài liệu và không ký được |
| SIG-BRR-10 | Xác minh thất bại bị giới hạn số lần thử và không được cấp quyền | REQ MF-02; DEC-02 | Lần sai không cấp quyền; đạt 5 lần sai thì không thử tiếp được với mã đó |
| SIG-BRR-11 | Token hết hạn hoặc đã dùng không được dùng để ký lại; không ghi secret vào log | REQ CORE-02; DEC-04, 05 | Token hết hạn, đã dùng hoặc bị thu hồi không tạo quyết định; log không có token, OTP |
| SIG-BRR-12 | Cấp lại lời mời đúng quyền và không tạo người ký trùng | REQ MF-02, CORE-02; DEC-05 | Người không có quyền bị từ chối; cấp lại hợp lệ giữ nguyên lượt, token cũ hết dùng được |
| SIG-BRR-13 | Chỉ người đúng lượt và đủ xác minh mới được quyết định ký | REQ mục 5, MF-03; DEC-02, 03 | Người chưa đến lượt hoặc chưa xác minh không Đồng ý/Từ chối được |
| SIG-BRR-14 | Quyết định gắn đúng người ký và phiên bản tài liệu | REQ MF-03, CORE-03; DEC-01, 02 | Từ mỗi quyết định truy được người, lượt, phiên bản, thời điểm, kết quả xác minh |
| SIG-BRR-15 | Không cho ký khi thiếu trường bắt buộc hoặc checksum thay đổi | REQ MF-03, CORE-03; DEC-01, 05 | Đồng ý khi thiếu trường hoặc sai checksum bị chặn. Từ chối không đòi trường ký ảnh (DEC-06) |
| SIG-BRR-16 | Gửi lại cùng quyết định không tạo lượt ký hoặc hiệu ứng trùng | REQ AC-03, CORE-03; DEC-09 | Gửi hai lần cùng yêu cầu chỉ có một quyết định; lần sau nhận kết quả trước |
| SIG-BRR-17 | Chưa rõ kết quả giao dịch thì chờ xác minh, không coi là thành công, không ký lại mù | REQ MF-03, mục 7; DEC-10 | Khi mô phỏng mất phản hồi, hồ sơ không báo đã ký và không mở lượt sau |
| SIG-BRR-18 | Giao diện thể hiện loại ký và mức xác minh, không đánh đồng giá trị pháp lý | REQ mục 5, 9; DEC-01, 10 | Trước khi quyết định, người ký thấy “ký ảnh có OTP” và kênh xác minh |
| SIG-BRR-30 | Mọi thao tác được kiểm quyền tại máy chủ, kể cả URL trực tiếp, tải file, export, tác vụ nền | REQ mục 3, 8; DEC-08 | Gọi trực tiếp khi không có quyền bị từ chối dù giao diện đã ẩn nút |
| SIG-BRR-33 | Không đưa mật khẩu, token, khóa tích hợp vào giao diện hay bản xuất; triển khai dùng HTTPS/TLS | REQ mục 8; DEC-08, 10 | Rà giao diện và bản xuất không thấy secret; môi trường triển khai dùng HTTPS |
| SIG-BRR-34 | Không tuyên bố review hoặc ảnh chữ ký là chữ ký số có chứng thư khi chưa có căn cứ | REQ mục 9, 11; DEC-01, 10 | Văn bản giao diện, chứng cứ, tài liệu không gọi ký ảnh OTP là chữ ký số |

## 8. Ngoại lệ

| Mã | Tình huống | Xử lý mong đợi | Quy tắc | Tiêu chí kiểm tra |
|---|---|---|---|---|
| EX-01 | URL/lời mời bị lộ cho người khác | Không cấp quyền nếu không xác minh được đúng người; Requester/Manager có thể cấp lại để vô hiệu token cũ | BRR-09, 12, 30 | Người có URL nhưng không kiểm soát kênh OTP không xem, không ký được |
| EX-02 | Token/lời mời hết hạn, kể cả đã xác minh trước đó | Chặn ở thời điểm thao tác; cấp lại nếu hồ sơ còn hạn | BRR-08, 11 | Không có quyết định mới; hồ sơ không tự chuyển Expired |
| EX-03 | Hồ sơ hết hạn | Chuyển Expired, chặn lượt còn lại, giữ lịch sử | BRR-11, 13 | Không ký hoặc cấp lại để hồi sinh hồ sơ được |
| EX-04 | OTP sai, hết hạn hoặc vượt số lần thử | Không cấp quyền; cấp mã mới sau tối thiểu 60 giây nếu chính sách cho phép | BRR-10 | Mã cũ và mã hết hạn đều không dùng được |
| EX-05 | Sai lượt | Chặn quyết định | BRR-13 | Người lượt 2 không quyết định được khi lượt 1 chưa hoàn tất |
| EX-06 | Sai phiên bản hoặc checksum thay đổi | Chặn ký; phát hành phiên bản/hồ sơ mới | BRR-14, 15 | Lời mời, OTP, quyết định bản cũ không áp sang bản mới |
| EX-07 | Yêu cầu trùng | Cùng khóa, cùng nội dung: trả kết quả cũ. Cùng khóa, khác nội dung: từ chối do xung đột | BRR-16 (DEC-09) | Chỉ một quyết định, không mở lượt kế hai lần |
| EX-08 | Kết quả giao dịch chưa rõ | Chờ xác minh, đối soát | BRR-17 | Không hiển thị thành công |
| EX-09 | Ký cạnh tranh với thu hồi/hết hạn | Commit hợp lệ đầu tiên chi phối; yêu cầu sau kiểm tra lại trạng thái | BRR-16, 30 (DEC-09) | Không có kết quả cuối mâu thuẫn |
| EX-10 | Gửi lời mời hoặc OTP thất bại | Không báo gửi thành công; không tự đổi kênh | BRR-07 (DEC-01) | Trạng thái gửi phân biệt với trạng thái tạo lời mời |

## 9. Ma trận truy vết (RTM)

`CORE` là viết gọn của `SIG-RQ-CORE`. Mọi dòng bắt đầu từ SIG-BR-02.

| BR | BRR | DEC | UR | FR | MF | CORE | AC | Ngoại lệ |
|---|---|---|---|---|---|---|---|---|
| SIG-BR-02 | BRR-07 | 02, 08 | SIG-UR-02 | SIG-FR-02 | SIG-MF-02 | 02 | SIG-AC-02 | EX-10 |
| SIG-BR-02 | BRR-08 | 04 | SIG-UR-02 | SIG-FR-02 | SIG-MF-02 | 02 | SIG-AC-02 | EX-02 |
| SIG-BR-02 | BRR-09 | 02 | SIG-UR-02 | SIG-FR-02 | SIG-MF-02 | 02 | SIG-AC-02 | EX-01 |
| SIG-BR-02 | BRR-10 | 02 | SIG-UR-02 | SIG-FR-02 | SIG-MF-02 | 02 | SIG-AC-02 | EX-04 |
| SIG-BR-02 | BRR-11 | 04, 05 | SIG-UR-02, 03 | SIG-FR-02, 03 | SIG-MF-02, 03 | 02, 03 | SIG-AC-02, 03 | EX-02, 03 |
| SIG-BR-02 | BRR-12 | 05 | SIG-UR-02 | SIG-FR-02 | SIG-MF-02 | 02 | SIG-AC-02 | EX-01 |
| SIG-BR-02 | BRR-13 | 02, 03 | SIG-UR-03 | SIG-FR-03 | SIG-MF-03 | 03 | SIG-AC-03 | EX-03, 05 |
| SIG-BR-02 | BRR-14 | 01, 02 | SIG-UR-03 | SIG-FR-03 | SIG-MF-03 | 03 | SIG-AC-03 | EX-06 |
| SIG-BR-02 | BRR-15 | 01, 05 | SIG-UR-03 | SIG-FR-03 | SIG-MF-03 | 03 | SIG-AC-03 | EX-06 |
| SIG-BR-02 | BRR-16 | 09 | SIG-UR-03 | SIG-FR-03 | SIG-MF-03 | 03 | SIG-AC-03 | EX-07, 09 |
| SIG-BR-02 | BRR-17 | 10 | SIG-UR-03 | SIG-FR-03 | SIG-MF-03 | 03 | SIG-AC-03 | EX-08 |
| SIG-BR-02 | BRR-18 | 01, 10 | SIG-UR-03 | SIG-FR-03 | SIG-MF-03 | 03 | SIG-AC-03 | — |
| SIG-BR-02 | BRR-30 | 08 | SIG-UR-02, 03 | SIG-FR-02, 03 | SIG-MF-02, 03 | 02, 03 | SIG-AC-02, 03 | EX-01, 09 |
| SIG-BR-02 | BRR-33 | 08, 10 | SIG-UR-02, 03 | SIG-FR-02, 03 | SIG-MF-02, 03 | 02, 03 | SIG-AC-02, 03 | — |
| SIG-BR-02 | BRR-34 | 01, 10 | SIG-UR-02, 03 | SIG-FR-02, 03 | SIG-MF-02, 03 | 02, 03 | SIG-AC-02, 03 | — |

## 10. Điều kiện chấp nhận tài liệu

- [ ] Có đủ ngoại lệ: URL bị lộ, token hết hạn, xác minh thất bại, sai lượt, sai phiên bản, yêu cầu trùng.
- [ ] Mỗi quy tắc có nguồn và tiêu chí kiểm tra cấp nghiệp vụ.
- [ ] Nhất quán với PMP-56, PMP-34, PMP-35.
- [ ] RTM đầy đủ; không trùng phạm vi task khác.
- [ ] Reviewer khác người thực hiện xác nhận; Leader tích hợp PR.

## 11. Pending, Deferred và điểm cần đối chiếu

| # | Nội dung | Trạng thái | Cần làm |
|---|---|---|---|
| 1 | Đề bài PMP-18 ghi PMP-56 v0.5; bản dùng ở đây là v0.6 | Pending | Leader xác nhận phiên bản chuẩn |
| 2 | Người bên ngoài: OTP xác minh truy cập có dùng luôn cho hành động ký không. DEC-01 gắn OTP với hành động ký, DEC-02 yêu cầu xác minh trước khi cấp thao tác | Pending | Leader/chủ nghiệp vụ quyết định một hay hai lần OTP |
| 3 | Từ chối có cần OTP riêng không | Pending (DEC-02) | Chủ nghiệp vụ xác nhận |
| 4 | Độ dài, danh mục lý do từ chối | Pending (DEC-06) | Chủ nghiệp vụ xác nhận |
| 5 | Giới hạn gửi lại lời mời; khóa/reset sau khi xác minh sai; quy trình xác nhận thông tin liên hệ | Pending (DEC-02, 05) | Chốt trước triển khai |
| 6 | Thời điểm Waiting → Signing; người đối soát, thời gian chờ, số lần thử lại | Pending thiết kế | Chốt khi thiết kế |
| 7 | PMP-34 (v0.3, Draft) còn ghi Pending G0 ở luồng ngoại lệ nhưng mục 17 đã ghi Adopted for PoC | Cần đồng bộ | Owner PMP-34 cập nhật |
| 8 | PMP-35 (v0.9, Draft) còn để Pending G0 nhiều điểm mà PMP-56 đã chọn cho PoC (phương thức ký, xác minh, tuần tự, thời hạn, cạnh tranh) | Cần đồng bộ | Owner PMP-35 cập nhật |
| 9 | Chưa đối chiếu PMP-23 và tài liệu BR-01/03/04 | Pending | Bổ sung nguồn rồi rà ranh giới, mã và cách phát biểu SIG-BR-02 |
| 10 | Ký song song, chữ ký số, lưu trữ pháp lý dài hạn | Deferred / ngoài PoC | Không triển khai trong phạm vi này |

## 12. Nguồn tham chiếu

| Nguồn | Phần sử dụng |
|---|---|
| `Odoo/Sign/REQUIREMENTS.md` (REQ) | Mục 3–6, 8, 9, 12 |
| PMP-56 | v0.6: mục 5, 6, 7.4, 8.1; BRR-07–18, 30, 33, 34; DEC-01–05, 08–10, thêm DEC-06 cho từ chối |
| PMP-34 (PR #21 theo đề bài) | SIG-UR-02, luồng và ngoại lệ MF-02 |
| PMP-35 (PR #28 theo đề bài) | SIG-UR-03, quy tắc và ngoại lệ MF-03 |
| PMP-24 | Đối chiếu nghiệm thu UR-03; xác nhận chưa có bằng chứng runtime |
| PMP-23 | Được nêu trong đề bài; chưa có nội dung |

## 13. Change Log

| Phiên bản | Ngày | Người phụ trách | Nội dung |
|---|---|---|---|
| v0.1 | 27/12/2026 | Nguyễn Thiên Phúc | Khởi tạo tài liệu SIG-BR-02: phạm vi, stakeholders, luồng, quy tắc, ngoại lệ, RTM và danh sách Pending |
