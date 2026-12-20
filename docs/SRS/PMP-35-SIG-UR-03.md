# PMP-35 – Đặc tả yêu cầu xem hồ sơ và thực hiện quyết định ký

| Trường | Nội dung |
|---|---|
| Mã nhiệm vụ | PMP-35 |
| Dự án | Sign ERP – CNPM 2026 |
| Mã yêu cầu | SIG-UR-03 |
| Người thực hiện | Nguyễn Quốc Tuấn |
| Reviewer | Trần Đình Thành |
| Phiên bản | v0.9 (Draft, chờ review) |
| Trạng thái kiểm thử | Chưa kiểm thử. Mọi AC trong tài liệu đều ở trạng thái "Chưa kiểm thử" |
| Cập nhật | 21/12/2026 |

> **Lưu ý phạm vi.** Đây là đặc tả yêu cầu, không phải thiết kế kỹ thuật hoặc kết quả kiểm thử. Tài liệu không tuyên bố quy trình ký nội bộ/chữ ký điện tử cơ bản là chữ ký số có chứng thư hoặc có giá trị pháp lý. Các quyết định chính sách chưa được phê duyệt tiếp tục ở trạng thái Pending G0; không được tự suy diễn thành yêu cầu đã chốt.

---

## 1. Mục đích

Đặc tả cách người ký **xem hồ sơ được giao** và **thực hiện quyết định ký (Đồng ý hoặc Từ chối)** trong Sign ERP, gồm:

- ai được xem, ai được ký, và khi nào được ký;
- trạng thái của lượt ký và cách chuyển trạng thái;
- cách xử lý sai quyền, sai lượt, ký lặp, request đồng thời, token không còn hiệu lực;
- cách xử lý khi kết quả giao dịch ký lỗi hoặc chưa rõ;
- chứng cứ phải được ghi lại cho mỗi quyết định.

## 2. Phạm vi

**Trong phạm vi**

1. Người ký mở hồ sơ qua lời mời/token, xem tài liệu, các trường ký và thông tin lượt của mình.
2. Kiểm tra điều kiện trước khi cho quyết định (quyền, danh tính, lượt, trạng thái hồ sơ, phiên bản, checksum).
3. Quyết định Đồng ý (ký) và Từ chối (việc nhập lý do thực hiện theo chính sách G0 đã duyệt, PENDING-02).
4. Chống quyết định trùng và xử lý request đồng thời.
5. Xử lý kết quả giao dịch ký: thành công, thất bại rõ ràng, chưa rõ kết quả.
6. Ghi chứng cứ và nhật ký cho mỗi quyết định.

**Ngoài phạm vi (giao cho task khác)**

| Nội dung | Thuộc |
|---|---|
| Tạo, chuẩn bị, phát hành hồ sơ và lời mời | PMP-33, PMP-34 |
| Phát hành lời mời, xác minh người ký | PMP-34 (SIG-UR-02) |
| Theo dõi tiến độ, nhắc, hoàn tất hồ sơ | PMP-36 |
| Thu hồi, hết hạn, phát hành lại | PMP-37 |
| Chính sách pháp lý, nhà cung cấp, lưu trữ | PMP-56 (G0) |

PMP-35 chỉ nêu **điều kiện chặn** khi hồ sơ đã kết thúc. Cách thu hồi hay hết hạn xảy ra như thế nào do PMP-37 đặc tả.

## 3. Nguồn tham chiếu

| Nguồn | Nội dung được dùng để truy vết | Ghi chú |
|---|---|---|
| `REQUIREMENTS.md` mục 3 | Vai trò, quyền truy cập, kiểm soát tại máy chủ | Áp dụng cho xem hồ sơ và các kênh truy cập trực tiếp |
| `REQUIREMENTS.md` mục 4 | Hồ sơ, lượt ký, bộ chứng cứ và vòng đời | Không tự thay đổi trạng thái ngoài phạm vi PMP-35 |
| `REQUIREMENTS.md` mục 5 | `SIG-FR-03` và các quy tắc nền | Yêu cầu xem và thực hiện quyết định ký |
| `REQUIREMENTS.md` mục 6, `SIG-MF-03` | Luồng xem và quyết định ký | Tiền điều kiện, luồng chính, ngoại lệ và hậu điều kiện |
| `REQUIREMENTS.md` mục 8 | Bảo mật, toàn vẹn, audit và truy cập URL trực tiếp | Bổ sung kiểm tra tải tệp, xuất báo cáo và tác vụ nền theo yêu cầu nguồn |
| `REQUIREMENTS.md` mục 12, `SIG-RQ-CORE-03` | Document version, signer decision, required fields, time; chống hai request cùng token tạo quyết định trùng | Hợp đồng dữ liệu/logic bắt buộc |
| `SIG-BR-02` | Danh tính, vai trò và thứ tự người ký | Chi tiết phải đối chiếu nguồn nghiệp vụ gốc |
| `SIG-UR-03`, `SIG-FR-03`, `SIG-MF-03`, `SIG-AC-03` | Yêu cầu người dùng, chức năng, luồng và tiêu chí chấp nhận nguồn | Giữ nguyên mã nguồn |
| `SIG-RQ-CORE-02` | Token/lời mời và xác minh | PMP-34 sở hữu phát hành/xác minh; PMP-35 kiểm tra lại tại thời điểm quyết định |
| `PMP-33`, `PMP-34`, `PMP-36`, `PMP-37` | Tạo hồ sơ, phát hành lời mời, theo dõi/hoàn tất, thu hồi/hết hạn | Ranh giới giữa các task |
| `PMP-40`, `PMP-56` | Bằng chứng khảo sát nền tảng và chính sách G0 | Không coi bản Draft PMP-56 là quyết định đã duyệt |
| `CUSTOMIZATION.md`, `EXAMPLES.md` | Quy ước triển khai và ví dụ | Không thay thế yêu cầu nguồn |

**Quy tắc sử dụng nguồn:** `REQUIREMENTS.md` là căn cứ truy vết. Mã `SIG-BR-02`, `SIG-MF-03`, `SIG-AC-03`, `SIG-RQ-CORE-02/03` phải được giữ nguyên khi ánh xạ. Nội dung BRR/FR/AC mang tiền tố PMP-35 là phân rã phục vụ đặc tả; không được trình bày như mã nguyên bản của nguồn. Khi PMP-56 thay đổi, cập nhật ánh xạ nhưng không tự động coi thay đổi đó là chính sách đã phê duyệt.

## 4. Tác nhân và nguyên tắc phân quyền

### 4.1 Tác nhân

| Tác nhân | Vai trò trong PMP-35 |
|---|---|
| Người ký | Xem hồ sơ của mình, ra quyết định Đồng ý hoặc Từ chối |
| Người khởi tạo hồ sơ | Không ra quyết định thay người ký. Chỉ xem kết quả theo quyền |
| Quản trị/Quản lý | Xem hồ sơ theo quyền. Không ký thay người khác |
| Hệ thống | Kiểm tra điều kiện, khóa chống trùng, ghi chứng cứ, đối soát |
| Nhà cung cấp ký (nếu DEC-01 chọn dùng) | Thực hiện giao dịch ký và trả kết quả |
| Tài khoản/job AI | Không được ký (SIG-BRR-03-09) |

### 4.2 Nguyên tắc phân quyền

1. Mọi kiểm tra quyền thực hiện **ở máy chủ**. Ẩn nút trên giao diện không được coi là kiểm soát quyền (SIG-BRR-03-01).
2. Người ký chỉ xem và ra quyết định cho **lượt ký của chính mình**.
3. Người ký **không có tài khoản Odoo** vẫn có thể vào bằng lời mời/token và xác minh theo phương thức đã chốt (DEC-02). Tài liệu không giả định người ký đã đăng nhập.
4. Biết liên kết **chưa đủ** để ký. Phải qua token hợp lệ và mức xác minh yêu cầu.
5. Không ai ký thay người khác, kể cả quản trị.
6. Tài khoản hay job AI chỉ được hỗ trợ/đề xuất, không được gọi hành động ký.
7. Truy cập sai quyền phải bị từ chối và ghi nhật ký (xem FR-03-08).
8. Kiểm soát quyền phải áp dụng đồng nhất ở mọi kênh: giao diện, API/RPC, URL trực tiếp, tải tệp, xem trước/tải đính kèm, xuất báo cáo và tác vụ nền. Không được chỉ kiểm tra quyền ở màn hình hoặc nút thao tác.
9. Tác vụ nền phải kiểm tra lại danh tính/ủy quyền và phạm vi hồ sơ tại thời điểm thực thi; không được kế thừa quyền rộng hơn quyền của tác nhân đã yêu cầu tác vụ.

## 5. Quy tắc nghiệp vụ

### 5.1 Quy tắc SIG-BRR-03

PMP-56 hiện là bản Draft nên mã PMP-56 chỉ dùng để đối chiếu, không phải căn cứ đã phê duyệt. Căn cứ chính của mỗi quy tắc là yêu cầu nguồn trong `REQUIREMENTS.md`.

Trạng thái: *Specified* = có trong nguồn; *Derived* = suy ra từ nguồn; *Proposed* = đề xuất, chờ xác nhận.

| Mã | Quy tắc | Trạng thái | Nguồn |
|---|---|---|---|
| SIG-BRR-03-01 | Hệ thống kiểm tra quyền xem và quyền ký ở máy chủ cho mỗi request | Specified | REQUIREMENTS mục 3, 8; PMP-56 BRR-30, DEC-08 |
| SIG-BRR-03-02 | Mỗi quyết định gắn đúng người ký, đúng lượt ký và đúng phiên bản tài liệu | Specified | SIG-BR-02; SIG-RQ-CORE-03 (document version, signer decision); PMP-56 BRR-14 |
| SIG-BRR-03-03 | Chỉ người đúng lượt và đủ mức xác minh mới được ký | Specified | SIG-BR-02, MF-03; PMP-56 BRR-13 |
| SIG-BRR-03-04 | Không cho Đồng ý khi thiếu trường bắt buộc. Quyết định Từ chối **không** yêu cầu điền trường ký | Specified (vế Đồng ý) / Derived (vế Từ chối không cần trường) | SIG-RQ-CORE-03 (không ký khi thiếu trường bắt buộc); SIG-MF-03; PMP-56 BRR-15 |
| SIG-BRR-03-05 | Không sửa tài liệu gốc khi ký. Dữ liệu ký lưu riêng | Specified | REQUIREMENTS mục 5 quy tắc 1; PMP-56 BRR-05 |
| SIG-BRR-03-06 | Không cho ký khi checksum hoặc phiên bản tài liệu đã thay đổi so với lúc giao | Specified | SIG-MF-03 (ngoại lệ: checksum thay đổi thì chặn ký); SIG-RQ-CORE-03 (chữ ký không áp sang version khác); PMP-56 BRR-15 |
| SIG-BRR-03-07 | Gửi lại cùng quyết định không tạo lượt ký hoặc quyết định trùng | Specified | SIG-AC-03; SIG-RQ-CORE-03; PMP-56 BRR-16 |
| SIG-BRR-03-08 | Khi chưa rõ kết quả giao dịch ký thì không báo thành công, chuyển sang chờ xác minh | Specified | SIG-MF-03 (ngoại lệ: chưa rõ kết quả nhà cung cấp thì giữ chờ xác minh, không ký lại mù); PMP-56 BRR-17 |
| SIG-BRR-03-09 | AI không tự ký và không gọi được hành động ký | Derived | SIG-RQ-CORE-03 (AI review là gợi ý, không có quyền ký). PMP-56 BRR-40 là bản Draft, chưa được G0 phê duyệt nên chỉ dùng để đối chiếu |
| SIG-BRR-03-10 | Hiển thị cho người ký loại ký và mức xác minh. Không tuyên bố chữ ký số có chứng thư nếu chưa có | Specified | REQUIREMENTS mục 5 quy tắc 3; PMP-56 BRR-18, BRR-34 |
| SIG-BRR-03-11 | Hiệu lực token/lời mời được kiểm tra **ở máy chủ tại thời điểm thực hiện quyết định**. Token hết hạn, đã dùng hoặc bị vô hiệu thì không dùng để ký | Specified | SIG-RQ-CORE-02; PMP-56 BRR-11; PMP-34 BRR-02-09, BRR-02-10 |
| SIG-BRR-03-12 | Quyền truy cập hồ sơ và chứng cứ phải được kiểm tra ở máy chủ trên mọi kênh, gồm URL trực tiếp, tải tệp, xuất báo cáo, API/RPC và tác vụ nền | Specified | REQUIREMENTS.md mục 3, 8 |

### 5.2 Đối chiếu với PMP-56

| Mã PMP-56 | Nội dung | Ánh xạ trong PMP-35 |
|---|---|---|
| BRR-05 | Không sửa tài liệu gốc | SIG-BRR-03-05 |
| BRR-11 | Token hết hạn hoặc đã dùng không ký lại | SIG-BRR-03-11, EX-13 |
| BRR-13 | Chỉ người đúng lượt, đủ xác minh được ký | SIG-BRR-03-03 |
| BRR-14 | Quyết định gắn đúng người và phiên bản | SIG-BRR-03-02 |
| BRR-15 | Không ký khi thiếu trường hoặc checksum đổi | SIG-BRR-03-04, 03-06 |
| BRR-16 | Gửi lại không tạo lượt ký trùng | SIG-BRR-03-07, mục 5.3 |
| BRR-17 | Chưa rõ kết quả nhà cung cấp thì chờ xác minh | SIG-BRR-03-08, mục 10.6 |
| BRR-18 | Hiển thị loại ký, mức xác minh | SIG-BRR-03-10 |
| BRR-30 | Kiểm tra quyền ở máy chủ trên mọi kênh truy cập | SIG-BRR-03-01, 03-12 |
| BRR-31 | Truy vết hành động nhạy cảm | FR-03-08, POST-04 |
| BRR-33 | Không lộ secret, dùng HTTPS | Mục 13.4 |
| BRR-34 | Không tuyên bố chữ ký số có chứng thư | SIG-BRR-03-10, mục 13.3 |
| BRR-40 | AI không tự ký | SIG-BRR-03-09 |
| DEC-01 | Phương thức ký | FR-03-07, mục 13.2 |
| DEC-02 | Mức xác minh người ký | PRE-01, PRE-05 |
| DEC-03 | Thứ tự ký, ký song song | PRE-04, chuyển Not Ready → Ready |
| DEC-04 | Thời hạn lời mời | EX-13, PENDING-07 |
| DEC-05 | Phát hành lại, lời mời cũ | EX-13, PENDING-07 |
| DEC-06 | Thu hồi hồ sơ | EX-10. Lý do từ chối chưa có chính sách chi tiết (PENDING-02) |
| DEC-07 | Lưu trữ bộ chứng cứ | POST-04, FR-03-08, mục 13.2 |
| DEC-08 | Phân quyền và truy cập | SIG-BRR-03-01, mục 4.2 |
| DEC-09 | Xung đột ký và thu hồi | EX-11, AC-03-14, PENDING-09 |
| DEC-10 | Giới hạn pháp lý, nhà cung cấp | EX-08, mục 13.3 |
| DEC-11 | Giới hạn Odoo Community | Mục 13.1 |

### 5.3 Quy tắc idempotency và đồng thời

Mỗi lần gửi quyết định mang một **Idempotency Key** do hệ thống cấp cho phiên ký. Việc chống trùng phải diễn ra **tại lúc gửi quyết định**, không chỉ lúc mở hồ sơ.

| Tình huống | Hành vi bắt buộc |
|---|---|
| Cùng khóa, cùng nội dung quyết định | Trả lại kết quả đã lưu. Không ghi thêm, không gọi nhà cung cấp lần nữa |
| Cùng khóa, khác quyết định (Đồng ý rồi Từ chối) | Từ chối request sau với lỗi xung đột. Không ghi nhận |
| Khác khóa, lượt đã có quyết định (Signed hoặc Rejected) | Chặn theo trạng thái lượt, hiển thị kết quả đã có |
| Request thứ hai đến khi request đầu đang xử lý | Trả trạng thái "đang xử lý". Không gọi nhà cung cấp lần nữa |
| Hai tab: một Đồng ý, một Từ chối cùng lúc | Chỉ một quyết định được ghi nhận. Request còn lại nhận kết quả của quyết định đã ghi |
| Hai request cùng token, cùng lượt | Chỉ một quyết định được ghi (SIG-RQ-CORE-03) |
| Ký và thu hồi cùng lúc | Hai thao tác tuần tự hóa, không tạo trạng thái mâu thuẫn. Thứ tự ưu tiên và kết quả cuối cùng chờ PENDING-09 (DEC-09) |

Cơ chế khóa cụ thể (khóa dòng, ràng buộc duy nhất, v.v.) thuộc thiết kế. Khóa nghiệp vụ gắn với **(lượt ký, phiên bản tài liệu)**. Idempotency Key gắn với **nội dung quyết định**. Theo kết quả khảo sát PMP-40, `sign_oca` 19.0 chưa cho thấy cơ chế này nên tính vào phần Custom (xem 13.1).

## 6. Điều kiện trước và sau

### 6.1 Điều kiện trước (PRE)

| Mã | Điều kiện |
|---|---|
| PRE-01 | Người ký đã **xác thực theo phương thức đã chốt (DEC-02)** và có token/lời mời hợp lệ. Không bắt buộc có tài khoản Odoo |
| PRE-02 | Hồ sơ đã phát hành và người ký có lượt ký trong hồ sơ |
| PRE-03 | Lượt ký ở trạng thái **Ready** |
| PRE-04 | Thứ tự ký (hoặc ký song song) cho phép lượt này ký (DEC-03) |
| PRE-05 | Người ký đạt mức xác minh yêu cầu (DEC-02) |
| PRE-06 | Hồ sơ ở trạng thái **Waiting hoặc Signing**. Hồ sơ ở Draft, Rejected, Revoked, Expired, Completed thì bị chặn. Thời điểm chuyển Waiting → Signing là điểm cần xác nhận (PENDING-01) |
| PRE-07 | Phiên bản và checksum tài liệu khớp với bản đã giao cho người ký |

### 6.2 Điều kiện sau (POST)

| Mã | Điều kiện |
|---|---|
| POST-01 | Có đúng **một** quyết định cho mỗi lượt ký |
| POST-02 | Quyết định gắn người ký, lượt ký, phiên bản tài liệu, thời điểm, loại ký, mức xác minh |
| POST-03 | Tài liệu gốc không bị sửa |
| POST-04 | Chứng cứ và nhật ký được ghi lại theo DEC-07 |
| POST-05 | Lượt ký chuyển **Signed** (Đồng ý thành công) hoặc **Rejected** (Từ chối). Nếu chưa rõ kết quả thì lượt giữ **Ready** và quyết định ở trạng thái xử lý "chờ xác minh" |
| POST-06 | Token đã dùng cho quyết định không dùng được cho quyết định thứ hai |

## 7. Luồng nghiệp vụ

### 7.1 Sơ đồ

```mermaid
flowchart TD
    A([Người ký mở liên kết]) --> B{Token và lời mời hợp lệ?}
    B -- Không --> X13[EX-13: từ chối, ghi nhật ký]
    B -- Có --> C{Đủ mức xác minh DEC-02?}
    C -- Không --> X04[EX-04: yêu cầu xác minh]
    C -- Có --> D{Đúng người ký và có quyền xem?}
    D -- Không --> X01[EX-01: từ chối, ghi nhật ký]
    D -- Có --> E{Hồ sơ ở Waiting hoặc Signing?}
    E -- Không --> X10[EX-10: chặn, hồ sơ đã kết thúc]
    E -- Có --> F{Lượt đã có quyết định?}
    F -- Có --> X07[EX-07: hiển thị kết quả đã có]
    F -- Không --> G{Lượt ở trạng thái Ready?}
    G -- Không --> X03[EX-03: chưa đến lượt]
    G -- Có --> H[Hiển thị tài liệu, trường ký, loại ký, mức xác minh]
    H --> I{Người ký chọn}
    I -- Đồng ý --> J[Gửi quyết định kèm Idempotency Key]
    I -- Từ chối --> J
    J --> K[Khóa nguyên tử theo lượt ký và kiểm tra lại token, hồ sơ, phiên bản, checksum, lượt]
    K --> L{Kiểm tra lại đạt?}
    L -- Không --> X11[EX-02 hoặc EX-05 hoặc EX-06 hoặc EX-10 hoặc EX-11 hoặc EX-13]
    L -- Có --> M{Quyết định}
    M -- Từ chối --> R1[Tiếp nhận lý do nếu chính sách G0 yêu cầu]
    R1 --> R2[Lưu quyết định và chứng cứ]
    R2 --> R3([Lượt chuyển Rejected])
    M -- Đồng ý --> N{Đủ trường bắt buộc?}
    N -- Không --> X05[EX-05: yêu cầu điền đủ]
    N -- Có --> O[Thực hiện giao dịch ký]
    O --> P{Kết quả giao dịch}
    P -- Thất bại rõ ràng --> X12[EX-12: lượt giữ Ready, cho thử lại có kiểm soát]
    P -- Chưa rõ --> X08[EX-08: chờ xác minh]
    X08 --> RC[Đối soát mục 10.6]
    RC --> P2{Kết quả đối soát}
    P2 -- Đã ký --> S1
    P2 -- Chưa ký --> X12
    P -- Thành công --> S1[Lưu quyết định và chứng cứ trong một giao dịch dữ liệu]
    S1 --> S2{Lưu thành công?}
    S2 -- Không --> X09[EX-09: không báo thành công, đối soát]
    S2 -- Có --> S3([Lượt chuyển Signed])
```

Ghi chú sơ đồ:

- Việc kiểm tra "lượt đã có quyết định" ở bước F chỉ để **hiển thị kết quả**. Việc chống trùng thật sự nằm ở bước K, ngay khi gửi quyết định.
- Kiểm tra trường bắt buộc (N) chỉ áp dụng cho nhánh Đồng ý. Người từ chối không bị chặn vì thiếu trường.
- "Chờ xác minh" luôn có lối ra qua đối soát (RC).

### 7.2 Luồng chính (Đồng ý)

1. Người ký mở liên kết. Hệ thống kiểm tra token/lời mời (SIG-BRR-03-11).
2. Hệ thống kiểm tra mức xác minh (DEC-02). Chưa đủ thì yêu cầu xác minh (EX-04).
3. Hệ thống kiểm tra đúng người ký và quyền xem (SIG-BRR-03-01).
4. Hệ thống kiểm tra hồ sơ ở Waiting hoặc Signing (PRE-06).
5. Hệ thống kiểm tra lượt chưa có quyết định và đang Ready (PRE-03, PRE-04).
6. Hệ thống hiển thị tài liệu, các trường thuộc lượt này, loại ký và mức xác minh.
7. Người ký điền trường, chọn Đồng ý, gửi quyết định kèm Idempotency Key.
8. Hệ thống khóa nguyên tử theo lượt ký, kiểm tra lại token, trạng thái hồ sơ, phiên bản, checksum, trạng thái lượt (mục 5.3).
9. Hệ thống kiểm tra trường bắt buộc đã đủ.
10. Hệ thống thực hiện giao dịch ký.
11. Giao dịch thành công: lưu quyết định, chứng cứ và nhật ký trong một giao dịch dữ liệu, chuyển lượt sang Signed, vô hiệu hóa token cho lượt này.
12. Hệ thống thông báo kết quả cho người ký.

### 7.3 Luồng thay thế

| Luồng | Mô tả |
|---|---|
| Từ chối | Bước 7 chọn Từ chối. Lý do được tiếp nhận theo chính sách G0 đã duyệt (bắt buộc hay không, độ dài: PENDING-02). Bỏ qua bước 9 và 10. Lưu quyết định, lượt chuyển Rejected. Hồ sơ xử lý tiếp thế nào thuộc PMP-36/37 |
| Người ký đã quyết định | Bước 5 hiển thị kết quả đã có, không cho quyết định lại (EX-07) |
| Kết quả chưa rõ | Bước 10 chưa rõ: lượt giữ Ready, quyết định chuyển "chờ xác minh", chạy đối soát (mục 10.6) |
| Thất bại rõ ràng | Bước 10 thất bại: không ghi quyết định, lượt giữ Ready, thử lại có kiểm soát (EX-12) |

## 8. Ngoại lệ

| Mã | Tình huống | Xử lý bắt buộc |
|---|---|---|
| EX-01 | Sai quyền hoặc không phải người ký của lượt này | Từ chối, không lộ nội dung hồ sơ, ghi nhật ký |
| EX-02 | Người ký chưa/không còn là người ký hợp lệ của hồ sơ | Từ chối, ghi nhật ký |
| EX-03 | Chưa đến lượt (trạng thái Not Ready) | Chặn, hiển thị thông tin lượt chờ, không cho quyết định |
| EX-04a | Chưa xác thực | Yêu cầu xác thực theo DEC-02 |
| EX-04b | Đã xác thực nhưng chưa đủ mức xác minh | Yêu cầu xác minh bổ sung, không cho quyết định |
| EX-05 | Đồng ý khi thiếu trường bắt buộc | Chặn, chỉ rõ trường thiếu. Không áp dụng cho Từ chối |
| EX-06 | Phiên bản hoặc checksum tài liệu đã đổi | Chặn, không ký, ghi nhật ký, báo người khởi tạo theo quy trình |
| EX-07 | Lượt đã có quyết định (gửi lại, mở lại link) | Hiển thị kết quả đã có, không tạo bản ghi mới |
| EX-08 | Chưa rõ kết quả giao dịch ký | Không báo thành công, chuyển chờ xác minh, đối soát (mục 10.6) |
| EX-09 | Giao dịch ký thành công nhưng lưu kết quả lỗi | Không báo thành công, đối soát theo mã giao dịch, không tạo quyết định trùng khi xử lý lại |
| EX-10 | Hồ sơ đã Revoked, Expired, Completed, Rejected hoặc Draft | Chặn ký. Cách các trạng thái này xảy ra do PMP-37/36 đặc tả |
| EX-11 | Ký và thu hồi xảy ra đồng thời | Tuần tự hóa, kết quả nhất quán (DEC-09, PENDING-09) |
| EX-12 | Nhà cung cấp trả lỗi rõ ràng | Không ghi quyết định, lượt giữ Ready, cho thử lại có kiểm soát (PENDING-08) |
| EX-13 | Token/lời mời hết hạn, đã dùng, bị vô hiệu, hoặc lời mời cũ sau khi phát hành lại | Từ chối ký, ghi nhật ký, hướng người ký liên hệ người khởi tạo |

## 9. Yêu cầu chức năng

| Mã | Yêu cầu | Quy tắc liên quan |
|---|---|---|
| FR-03-01 | Cho người ký xem hồ sơ được giao và chỉ hồ sơ được giao | BRR-03-01 |
| FR-03-02 | Hiển thị tài liệu, các trường thuộc lượt của người ký, trạng thái lượt | BRR-03-02 |
| FR-03-03 | Kiểm tra điều kiện trước khi cho quyết định: quyền, xác minh, lượt, trạng thái hồ sơ, phiên bản, checksum | BRR-03-03, 03-06 |
| FR-03-04 | Xử lý quyết định Đồng ý: kiểm tra trường bắt buộc, thực hiện giao dịch ký, lưu kết quả | BRR-03-04, 03-05 |
| FR-03-05 | Xử lý quyết định Từ chối: tiếp nhận và ghi lý do theo chính sách G0 (PENDING-02), không yêu cầu trường ký | BRR-03-04 |
| FR-03-06 | Chống quyết định trùng và xử lý request đồng thời theo mục 5.3 | BRR-03-07 |
| FR-03-07 | Hiển thị loại ký và mức xác minh trước khi ký | BRR-03-10 |
| FR-03-08 | Ghi chứng cứ và nhật ký cho mỗi quyết định và mỗi lần bị chặn | POST-04 |
| FR-03-09 | Kiểm tra hiệu lực token/lời mời tại máy chủ khi thực hiện quyết định | BRR-03-11 |
| FR-03-10 | Xử lý kết quả chưa rõ và đối soát, không báo thành công khi chưa xác nhận | BRR-03-08 |
| FR-03-11 | Chặn tài khoản/job AI gọi hành động ký | BRR-03-09 |
| FR-03-12 | Kiểm tra quyền ở máy chủ đối với truy cập URL trực tiếp, API/RPC, tải tệp, xuất báo cáo và tác vụ nền | BRR-03-01, 03-12 |

## 10. Dữ liệu và trạng thái

### 10.1 Dữ liệu đầu vào

| Trường | Mô tả |
|---|---|
| Dossier ID, Turn ID | Hồ sơ và lượt ký |
| Signer ID | Người ký |
| Access Token | Token/lời mời |
| Authentication Context | Kết quả xác thực và mức xác minh |
| Document Version, Checksum | Phiên bản và checksum tài liệu đang xem |
| Decision | Đồng ý hoặc Từ chối |
| Field Values | Giá trị các trường ký (chỉ khi Đồng ý) |
| Rejection Reason | Lý do từ chối (chính sách bắt buộc: PENDING-02) |
| Idempotency Key | Khóa chống trùng của phiên ký |

### 10.2 Dữ liệu đầu ra

| Trường | Mô tả |
|---|---|
| Decision Record | Quyết định gắn người, lượt, phiên bản, thời điểm, loại ký, mức xác minh |
| Dossier Status | Trạng thái hồ sơ tại thời điểm quyết định |
| Turn Status | Trạng thái lượt sau quyết định |
| Processing Status | Trạng thái xử lý (mục 10.5) |
| Evidence | Chứng cứ theo DEC-07 |
| Audit Log | Nhật ký hành động, gồm cả lần bị chặn |
| Result Message | Thông báo kết quả cho người ký |

### 10.3 Trạng thái lượt ký

| Trạng thái | Ý nghĩa |
|---|---|
| Not Ready | Chưa đến lượt |
| Ready | Sẵn sàng, người ký có thể quyết định |
| Signed | Đã ký |
| Rejected | Đã từ chối |

Khi nhà cung cấp trả "chưa rõ", lượt **giữ Ready** và quyết định chuyển sang trạng thái xử lý "chờ xác minh". Không tạo trạng thái lượt mới.

### 10.4 Chuyển trạng thái lượt

| Từ | Sang | Điều kiện |
|---|---|---|
| Not Ready | Ready | Đến lượt theo thứ tự hoặc ký song song (DEC-03) |
| Ready | Signed | Đồng ý hợp lệ và giao dịch ký thành công, đã lưu |
| Ready | Rejected | Từ chối hợp lệ, đã lưu |
| Ready | Ready | Thất bại rõ ràng, hoặc chưa rõ kết quả, hoặc lỗi lưu (lượt không đổi) |
| Signed, Rejected | (không đổi) | Trạng thái cuối của lượt. Mọi quyết định thêm bị chặn |

### 10.5 Trạng thái xử lý quyết định (đề xuất bổ sung)

Đây là đề xuất bổ sung từ MF-03, là trạng thái của **giao dịch xử lý**, không phải trạng thái của lượt (Proposed, chờ Thành xác nhận).

| Trạng thái xử lý | Ý nghĩa |
|---|---|
| PROCESSING | Đang xử lý, request khác phải chờ hoặc nhận "đang xử lý" |
| PENDING_VERIFICATION | Chưa rõ kết quả, đang chờ đối soát |
| FAILED | Thất bại rõ ràng, chưa tạo quyết định |
| COMPLETED | Đã lưu quyết định |

### 10.6 Đối soát kết quả giao dịch

Mục tiêu bắt buộc, **bất kể chính sách chọn thế nào**: không ký hai lần, không báo thành công khi chưa xác nhận, không mất chứng cứ.

| Nội dung | Yêu cầu |
|---|---|
| Khóa đối soát | Mỗi giao dịch ký có mã giao dịch gắn với Idempotency Key và lượt ký |
| Kết quả đối soát: đã ký | Lưu quyết định, lượt chuyển Signed, trạng thái xử lý COMPLETED |
| Kết quả đối soát: chưa ký | Trạng thái xử lý FAILED, lượt giữ Ready, cho thử lại có kiểm soát |
| Giao dịch thành công nhưng lưu lỗi (EX-09) | Dùng mã giao dịch để lưu lại kết quả, không gọi ký lần nữa |
| Phản hồi đến muộn hoặc lặp | So khớp mã giao dịch. Nếu đã xử lý thì bỏ qua. Nếu hồ sơ đã bị thu hồi thì ghi nhận phản hồi và nhật ký, không tạo quyết định trùng; cách xử lý kết quả cuối cùng và việc báo ai chờ PENDING-09, PENDING-08 |
| Giao dịch ký nội bộ (chưa dùng nhà cung cấp, DEC-01 chưa chốt) | Vẫn áp dụng cùng nguyên tắc. Các lỗi "chưa rõ" chủ yếu là lỗi lưu (EX-09) |
| Ai đối soát, thời gian chờ tối đa, số lần thử lại | **Pending G0** (PENDING-08). Tài liệu không tự đặt giá trị |

## 11. Tiêu chí nghiệm thu

Tất cả 37 AC đều ở trạng thái **Chưa kiểm thử**. Dạng: Cho trước / Khi / Thì. Việc đặc tả AC không đồng nghĩa đã có kết quả kiểm thử.

| Mã | Cho trước | Khi | Thì | Liên quan |
|---|---|---|---|---|
| AC-03-01 | Người ký A có lượt Ready trong hồ sơ H | A mở liên kết hợp lệ | A xem được H, các trường của lượt mình, loại ký và mức xác minh | FR-03-01, 02, 07 |
| AC-03-02 | Người dùng B không phải người ký của H | B truy cập H | Bị từ chối, không lộ nội dung, có nhật ký | EX-01, BRR-03-01 |
| AC-03-03 | Người ký A chưa đạt mức xác minh yêu cầu | A cố gửi quyết định | Bị chặn và yêu cầu xác minh | EX-04b |
| AC-03-04 | A đồng ý hợp lệ | Hệ thống lưu quyết định | Tệp gốc không đổi, dữ liệu ký lưu riêng | BRR-03-05 |
| AC-03-05 | Hồ sơ ký tuần tự, lượt của A ở Not Ready | A cố ký | Bị chặn, hiển thị chưa đến lượt | EX-03 |
| AC-03-06 | Lượt Ready, trường đủ, xác minh đủ, giao dịch thành công | A chọn Đồng ý | Lượt chuyển Signed. Quyết định gắn đúng A, lượt, phiên bản. Có chứng cứ. Token không dùng lại được | FR-03-04, POST-01..06 |
| AC-03-07 | Lượt Ready, các điều kiện ký đều hợp lệ | A chọn Từ chối | Lượt chuyển Rejected, có quyết định, có nhật ký. Việc nhập lý do (bắt buộc hay không, độ dài) thực hiện theo chính sách G0 đã duyệt | FR-03-05, PENDING-02 |
| AC-03-08 | A đã ký xong | A gửi lại cùng quyết định (cùng khóa) | Trả kết quả đã lưu, không tạo bản ghi mới | EX-07, BRR-03-07 |
| AC-03-09 | Tài liệu đã bị thay đổi phiên bản hoặc checksum | A cố ký | Bị chặn, không ký, có nhật ký | EX-06 |
| AC-03-10 | Đồng ý nhưng thiếu trường bắt buộc | A gửi | Bị chặn và chỉ rõ trường thiếu | EX-05 |
| AC-03-11 | Lượt Ready | A mở màn hình ký | Hiển thị đúng loại ký và mức xác minh. Không có nội dung tuyên bố chữ ký số có chứng thư | BRR-03-10 |
| AC-03-12 | Hồ sơ ở Revoked, Expired, Completed, Rejected hoặc Draft | A cố ký bằng liên kết cũ | Bị chặn, không tạo quyết định | EX-10, PRE-06 |
| AC-03-13 | Hai request cùng token, cùng lượt, gửi gần như đồng thời | Cả hai tới máy chủ | Chỉ một quyết định được ghi. Request còn lại nhận kết quả đã ghi hoặc "đang xử lý" | CORE-03, mục 5.3 |
| AC-03-14 | Hồ sơ bị thu hồi gần như cùng lúc A ký | Hai thao tác tới máy chủ | Hệ thống tuần tự hóa hai thao tác, không tạo trạng thái mâu thuẫn không truy vết được và ghi nhật ký cả hai. Thao tác nào được ưu tiên và kết quả cuối cùng chờ PENDING-09 (DEC-09), chưa được chốt | EX-11, PENDING-09 |
| AC-03-15 | Tài khoản hoặc job AI | Gọi hành động ký | Bị chặn và có nhật ký | BRR-03-09, FR-03-11 |
| AC-03-16 | Lượt Ready, trường ký còn trống | A chọn Từ chối | Từ chối thành công, không yêu cầu điền trường | BRR-03-04 |
| AC-03-17 | Hồ sơ ở Waiting, A là người ký đầu tiên, lượt Ready | A mở và ký | A không bị chặn vì trạng thái hồ sơ | PRE-06 |
| AC-03-18 | Giao dịch ký thành công nhưng lưu kết quả lỗi | Hệ thống phát hiện lỗi lưu | Không báo thành công. Đối soát được theo mã giao dịch. Xử lý lại không tạo quyết định trùng | EX-09 |
| AC-03-19 | Nhà cung cấp trả lỗi rõ ràng | A gửi Đồng ý | Không ghi quyết định, lượt giữ Ready, cho thử lại có kiểm soát | EX-12 |
| AC-03-20 | Người ký chưa xác thực | Mở liên kết và cố gửi quyết định | Bị chặn, yêu cầu xác thực | EX-04a |
| AC-03-21 | A đã ký thành công | Xem bộ chứng cứ | Có đủ người ký, lượt, phiên bản, thời điểm, loại ký, mức xác minh | POST-02, 04 |
| AC-03-22 | Cùng Idempotency Key | A gửi Đồng ý, rồi gửi Từ chối | Request sau bị từ chối với lỗi xung đột. Chỉ quyết định đầu được ghi | Mục 5.3 |
| AC-03-23 | Request đầu đang xử lý (nhà cung cấp chưa phản hồi) | Request thứ hai tới | Trả "đang xử lý". Không gọi nhà cung cấp lần nữa | Mục 5.3 |
| AC-03-24 | A mở hai tab, một Đồng ý một Từ chối cùng lúc | Hai request tới | Chỉ một quyết định được ghi | Mục 5.3 |
| AC-03-25 | Quyết định ở chờ xác minh | Đối soát cho kết quả "đã ký" | Lượt chuyển Signed, lưu chứng cứ, không ký lần hai | Mục 10.6 |
| AC-03-26 | Quyết định ở chờ xác minh | Đối soát cho kết quả "chưa ký" | Lượt giữ Ready, trạng thái xử lý FAILED, có thể thử lại có kiểm soát | Mục 10.6 |
| AC-03-27 | Hồ sơ đã bị thu hồi | Phản hồi muộn từ nhà cung cấp tới | Hệ thống đối chiếu mã giao dịch, ghi nhận phản hồi và nhật ký, không tạo quyết định hoặc bằng chứng trùng. Cách xử lý kết quả cuối cùng và việc báo ai chờ PENDING-09 và PENDING-08 | Mục 10.6, PENDING-09 |
| AC-03-28 | Token hết hạn | A cố ký | Bị từ chối tại máy chủ, có nhật ký | EX-13, BRR-03-11 |
| AC-03-29 | Token đã dùng cho một quyết định | Dùng lại token | Bị từ chối, không có quyết định mới | EX-13, POST-06 |
| AC-03-30 | Lời mời bị vô hiệu khi A đang ở màn hình ký | A bấm Đồng ý | Kiểm tra lại ở bước khóa. Bị từ chối, không ghi quyết định | EX-13, FR-03-09 |
| AC-03-31 | Hồ sơ phát hành lại, lời mời cũ | Dùng lời mời cũ | Bị từ chối. Chỉ lời mời mới còn hiệu lực | EX-13, DEC-05 |
| AC-03-32 | Người dùng không có quyền xem hồ sơ nhưng biết URL trực tiếp của hồ sơ | Truy cập URL trực tiếp | Máy chủ từ chối, không trả nội dung/metadata nhạy cảm và ghi nhật ký | BRR-03-12, FR-03-12 |
| AC-03-33 | Người dùng không có quyền tải tệp đính kèm của hồ sơ | Gọi URL tải tệp hoặc endpoint tải trực tiếp | Máy chủ từ chối; không thể lấy nội dung tệp bằng cách bỏ qua giao diện | BRR-03-12, FR-03-12 |
| AC-03-34 | Người dùng không có quyền xem/xuất bộ chứng cứ hoặc báo cáo của hồ sơ | Gọi chức năng xuất hoặc endpoint báo cáo trực tiếp | Máy chủ từ chối, không tạo hoặc trả tệp xuất; ghi nhật ký | BRR-03-12, FR-03-12 |
| AC-03-35 | Tác vụ nền được yêu cầu bởi người dùng không có quyền hoặc quyền đã bị thu hồi trước khi chạy | Worker thực thi tác vụ đọc/xuất hồ sơ | Worker kiểm tra lại quyền ở máy chủ, từ chối xử lý và ghi trạng thái/lý do | BRR-03-12, FR-03-12 |
| AC-03-36 (AC mở rộng) | Callback có mã giao dịch hoặc mã sự kiện đã được xử lý; hồ sơ chưa bị thu hồi | Hệ thống nhận lại callback | Không tạo quyết định hoặc bằng chứng trùng; giữ nguyên kết quả đã xử lý | EX-08, EX-09, BRR-03-08; suy ra từ yêu cầu toàn vẹn và đối soát (REQUIREMENTS mục 8, SIG-MF-03) |
| AC-03-37 | A đã hoàn thành quyết định trên phiên bản v1 | Hồ sơ có phiên bản v2 | Quyết định và bằng chứng của v1 không áp sang v2; v2 cần lượt ký riêng | EX-06, BRR-03-02, BRR-03-06, SIG-RQ-CORE-03 |

## 12. Truy vết (RTM)

### 12.1 Yêu cầu nguồn → BRR / FR / AC

Mỗi AC được gắn với yêu cầu nguồn thực sự hỗ trợ nó. Một AC có thể xuất hiện ở nhiều nguồn.

| Yêu cầu nguồn | BRR | FR | AC |
|---|---|---|---|
| SIG-BR-02 (danh tính, vai trò, thứ tự ký) | 03-02, 03-03 | FR-03-02, 03 | AC-03-01, 03, 05, 20 |
| SIG-UR-03 (tổng thể, chia nhóm) | 03-01 đến 03-12 | FR-03-01 đến 12 | Xem bảng nhóm 12.2 |
| SIG-FR-03 (xem và quyết định; gắn đúng người và bản tài liệu) | 03-01, 02, 04, 05, 12 | FR-03-01 đến 05, 12 | Xem hồ sơ và quyền: AC-03-01, 02, 32 đến 35. Quyết định: AC-03-06, 07, 10, 16. Gắn đúng người/bản: AC-03-21, 37 |
| SIG-MF-03 (luồng xem và quyết định) | 03-02, 03, 04, 06, 08 | FR-03-02 đến 05, 10 | Xem: AC-03-01. Xác minh/lượt: AC-03-03, 05. Đồng ý: AC-03-06, 10, 11. Từ chối: AC-03-07, 16. Checksum: AC-03-09, 37. Lưu kết quả/chứng cứ: AC-03-18, 21. Chưa rõ/thất bại: AC-03-19, 25, 26 |
| SIG-AC-03 (gửi lại không tạo hai lượt ký) | 03-07 | FR-03-06 | AC-03-08, 13, 22, 23, 24 |
| SIG-RQ-CORE-02 (token, lời mời) | 03-11 | FR-03-09 | AC-03-20, 28, 29, 30, 31 |
| SIG-RQ-CORE-03 (phiên bản, quyết định, trường bắt buộc, cùng token một quyết định, AI không ký) | 03-02, 04, 06, 07, 09 | FR-03-02, 04, 06, 11 | AC-03-06, 08, 10, 13, 15, 21, 22, 23, 24, 37 |
| REQUIREMENTS mục 3 (kiểm soát quyền ở máy chủ) | 03-01, 12 | FR-03-01, 12 | AC-03-02, 32, 33, 34, 35 |
| REQUIREMENTS mục 4 (vòng đời hồ sơ, tránh ghi đè đồng thời) | PRE-06 | FR-03-03 | AC-03-12, 14, 17 |
| REQUIREMENTS mục 5, quy tắc 1 đến 3 | 03-03, 05, 10 | FR-03-04, 07 | AC-03-03, 04, 11 |
| REQUIREMENTS mục 8 (toàn vẹn, callback lặp, lỗi giữa các bước) | 03-07, 08, 12 | FR-03-06, 10, 12 | AC-03-09, 18, 27, 28, 35, 36 |

### 12.2 SIG-UR-03 phân rã theo nhóm yêu cầu

| Nhóm | Nội dung | BRR | FR | AC |
|---|---|---|---|---|
| A. Xem hồ sơ và quyền truy cập | Người ký xem đúng hồ sơ, chặn trái quyền ở mọi kênh | 03-01, 03-12 | FR-03-01, 12 | AC-03-01, 02, 32, 33, 34, 35 |
| B. Xác thực, xác minh, lượt, trạng thái hồ sơ | Điều kiện được phép quyết định | 03-03 | FR-03-03 | AC-03-03, 05, 12, 17, 20 |
| C. Quyết định Đồng ý / Từ chối | Kiểm tra trường, thực hiện, ghi chứng cứ, hiển thị loại ký | 03-02, 04, 05, 10 | FR-03-02, 04, 05, 07, 08 | AC-03-04, 06, 07, 10, 11, 16, 21 |
| D. Toàn vẹn phiên bản tài liệu | Checksum/phiên bản đổi thì chặn, không áp sang bản khác | 03-02, 06 | FR-03-03 | AC-03-09, 37 |
| E. Chống trùng và đồng thời | Idempotency, hai request, ký và thu hồi | 03-07 | FR-03-06 | AC-03-08, 13, 14, 22, 23, 24 |
| F. Token và lời mời | Hiệu lực token tại thời điểm quyết định | 03-11 | FR-03-09 | AC-03-28, 29, 30, 31 |
| G. Lỗi giao dịch và đối soát | Thất bại rõ ràng, chưa rõ, lỗi lưu, phản hồi muộn, callback lặp | 03-08 | FR-03-10 | AC-03-18, 19, 25, 26, 27, 36 |
| H. Giới hạn AI | AI không gọi được hành động ký | 03-09 | FR-03-11 | AC-03-15 |

Các mã BRR/FR/AC là mã nội bộ của PMP-35, không thay thế mã nguồn. Mọi AC thuộc đúng một nhóm trong bảng này (37/37). AC-03-36 là AC mở rộng (suy ra từ yêu cầu toàn vẹn và đối soát, không phải từ SIG-AC-03). AC-03-18 liên quan nhiều nhóm và được xếp theo nhóm chính.

### 12.3 BRR → FR → AC

| BRR | FR | AC |
|---|---|---|
| SIG-BRR-03-01 | FR-03-01, 08 | AC-03-02 |
| SIG-BRR-03-02 | FR-03-02 | AC-03-06, 21, 37 |
| SIG-BRR-03-03 | FR-03-03 | AC-03-03, 05 |
| SIG-BRR-03-04 | FR-03-04, 05 | AC-03-10, 16 |
| SIG-BRR-03-05 | FR-03-04 | AC-03-04 |
| SIG-BRR-03-06 | FR-03-03 | AC-03-09, 37 |
| SIG-BRR-03-07 | FR-03-06 | AC-03-08, 13, 22, 23, 24, 36 |
| SIG-BRR-03-08 | FR-03-10 | AC-03-18, 19, 25, 26, 27, 36 |
| SIG-BRR-03-09 | FR-03-11 | AC-03-15 |
| SIG-BRR-03-10 | FR-03-07 | AC-03-11 |
| SIG-BRR-03-11 | FR-03-09 | AC-03-28, 29, 30, 31 |
| SIG-BRR-03-12 | FR-03-01, 08, 12 | AC-03-32, 33, 34, 35 |

### 12.4 Ngoại lệ → AC

| EX | AC |
|---|---|
| EX-01, EX-02 | AC-03-02 |
| EX-03 | AC-03-05 |
| EX-04a | AC-03-20 |
| EX-04b | AC-03-03 |
| EX-05 | AC-03-10 |
| EX-06 | AC-03-09, 37 |
| EX-07 | AC-03-08 |
| EX-08 | AC-03-25, 26, 36 |
| EX-09 | AC-03-18, 36 |
| EX-10 | AC-03-12 |
| EX-11 | AC-03-14 |
| EX-12 | AC-03-19 |
| EX-13 | AC-03-28 đến 31 |

## 13. Ràng buộc và giới hạn

### 13.1 Nền tảng Odoo 19 Community (bằng chứng PMP-40)

Chỉ nêu bằng chứng, **không chốt quyết định**. Việc dùng `sign_oca` hay tự xây là chính sách G0 (PMP-56 DEC-11).

- Odoo Server 19.0-20261203. Module `sign` native có license OEEL-1, trạng thái `uninstallable` trên Community của nhóm (PMP-40, E2).
- Theo hồ sơ khảo sát PMP-40, `sign_oca` 19.0.1.0.1 (AGPL-3, phụ thuộc `portal`) được ghi nhận cài được; chưa kiểm tra đầy đủ chức năng ký. Nếu dùng thì cần Leader duyệt vì thêm phụ thuộc ngoài `base`, `mail` và khác license mẫu của nhóm.
- Checksum native của `ir.attachment` là SHA-1 (PMP-40, E4), trong khi `EXAMPLES` dùng SHA-256.
- Các cơ chế khóa/idempotency, từ chối, hết hạn token và thứ tự ký chưa được xác nhận bằng thử nghiệm trong `sign_oca`. Cho đến khi có kết quả E9, tài liệu coi các phần này là **Custom**.

### 13.2 Chứng cứ và lưu trữ

- Phương thức ký theo DEC-01, thời gian lưu trữ bộ chứng cứ theo **DEC-07**. Cả hai chưa chốt.
- Mỗi quyết định phải truy vết được: người ký, lượt, phiên bản, checksum, thời điểm, loại ký, mức xác minh.

### 13.3 Loại ký và giới hạn pháp lý

| Tiêu chí | Quy trình ký nội bộ / review / tuyến ký | Chữ ký số có chứng thư hoặc dịch vụ chữ ký số được xác minh |
|---|---|---|
| Mục đích | Ghi nhận quyết định nội bộ, điều phối người ký, lưu dấu vết và chứng cứ theo chính sách hệ thống | Xác thực chữ ký theo cơ chế/chứng thư và dịch vụ được lựa chọn |
| Bằng chứng | Có thể gồm người thao tác, thời điểm, phiên bản, checksum, quyết định và audit log | Phải có bằng chứng xác minh chữ ký/chứng thư và kết quả theo hợp đồng dịch vụ, quy định áp dụng |
| Giá trị pháp lý | Không được mặc nhiên tuyên bố có giá trị pháp lý hoặc tương đương chữ ký số có chứng thư | Chỉ được mô tả theo phạm vi đã được đơn vị có thẩm quyền và nhà cung cấp xác nhận |
| Trạng thái trong PMP-35 | Là phạm vi mô tả an toàn hiện tại khi chưa có cơ chế chứng minh chữ ký và chứng cứ hợp lệ | Chưa được xác nhận; phụ thuộc DEC-01, DEC-10 và G0 |
| Cách gọi trong sản phẩm | Chỉ gọi là **review/quy trình nội bộ/tuyến ký** | Chỉ gọi đúng tên dịch vụ/chữ ký số sau khi có tích hợp và xác minh tương ứng |

**Ranh giới bắt buộc:** Bản tự xây chỉ được gọi là **review/tuyến ký** khi chưa có cơ chế chứng minh chữ ký và chứng cứ hợp lệ. Không dùng các nhãn “chữ ký số hợp lệ”, “đã ký số có chứng thư” hoặc tuyên bố hiệu lực pháp lý chỉ dựa trên ảnh chữ ký, thao tác bấm Đồng ý hay audit log. Nội dung này phải được phản ánh nhất quán trong `CUSTOMIZATION.md` và README của add-on trước khi triển khai.

### 13.4 Bảo mật

- Không đưa token, mật khẩu, secret vào nhật ký, ảnh minh chứng hay tài liệu (BRR-33).
- Truyền tải qua HTTPS khi triển khai thật.
- Token chỉ truyền qua kênh hợp lệ và phải bị vô hiệu sau khi dùng.

## 14. Điểm chưa chốt (Pending G0)

| Mã | Nội dung | Liên quan | Người chốt |
|---|---|---|---|
| PENDING-01 | Thời điểm hồ sơ chuyển Waiting → Signing | PMP-34, PRE-06 | G0 / Leader |
| PENDING-02 | Lý do từ chối: bắt buộc hay không, độ dài, hồ sơ làm gì tiếp (DEC-06 chưa có chi tiết cho từ chối) | FR-03-05, PMP-36/37 | G0 |
| PENDING-03 | Phương thức ký | DEC-01 | G0 |
| PENDING-04 | Mức xác minh người ký | DEC-02 | G0 |
| PENDING-05 | Thứ tự ký hay ký song song | DEC-03 | G0 |
| PENDING-06 | Dùng `sign_oca` hay tự xây | DEC-11, PMP-40 | G0 / Leader |
| PENDING-07 | Thời hạn lời mời, phát hành lại | DEC-04, DEC-05 | G0 |
| PENDING-08 | Đối soát: ai thực hiện, thời gian chờ tối đa, số lần thử lại | Mục 10.6, EX-08, EX-12 | G0 |
| PENDING-09 | Hành vi khi phản hồi muộn sau thu hồi, ký và thu hồi cùng lúc | DEC-09, EX-11, AC-03-14, 27 | G0 |

### 14.1 Ma trận AC phụ thuộc quyết định Pending G0

| Pending G0 | Quyết định cần chốt | AC bị ảnh hưởng | Điều kiện nghiệm thu |
|---|---|---|---|
| PENDING-01 | Thời điểm hồ sơ chuyển Waiting → Signing | AC-03-17 | Chưa nghiệm thu hành vi chuyển trạng thái cho đến khi thời điểm kích hoạt được xác nhận. |
| PENDING-02 | Lý do từ chối có bắt buộc hay không, độ dài và xử lý tiếp | AC-03-07 | Chỉ nghiệm thu việc ghi nhận quyết định từ chối; không kết luận chính sách bắt buộc/độ dài lý do trước G0. |
| PENDING-03 | Phương thức ký | AC-03-06, AC-03-11, AC-03-18, AC-03-19, AC-03-25, AC-03-26, AC-03-36 | Chưa nghiệm thu tích hợp/giao dịch ký cho đến khi DEC-01 được chốt. Có thể nghiệm thu phần kiểm tra trước ký độc lập. AC-03-36 (callback lặp) chỉ nghiệm thu khi phương án tích hợp tương ứng được chốt. |
| PENDING-04 | Mức xác minh người ký | AC-03-03, AC-03-20, AC-03-01, AC-03-06 | Chưa nghiệm thu mức xác minh cụ thể; chỉ xác nhận hệ thống áp dụng đúng cấu hình đã được phê duyệt. |
| PENDING-05 | Thứ tự ký hay ký song song | AC-03-05, AC-03-17 | Chưa nghiệm thu quy tắc ai được Ready/Not Ready cho đến khi DEC-03 được chốt. |
| PENDING-06 | Dùng `sign_oca` hay tự xây | AC-03-04, AC-03-06, AC-03-08, AC-03-13, AC-03-18, AC-03-21, AC-03-22 đến AC-03-27, AC-03-36 | Không nghiệm thu triển khai trên nền tảng cụ thể trước quyết định kiến trúc/G0; yêu cầu nghiệp vụ vẫn giữ nguyên. |
| PENDING-07 | Thời hạn lời mời và phát hành lại | AC-03-28, AC-03-31 | Chưa nghiệm thu giá trị thời hạn hoặc chính sách phát hành lại; chỉ kiểm tra token theo cấu hình đã duyệt. |
| PENDING-08 | Ai đối soát, thời gian chờ, số lần thử lại | AC-03-18, AC-03-19, AC-03-25, AC-03-26, AC-03-27, AC-03-36 | Chưa nghiệm thu SLA, người chịu trách nhiệm hoặc số lần retry; không được báo thành công khi kết quả chưa xác minh. Callback lặp (AC-03-36) chỉ nghiệm thu sau khi cơ chế đối soát/callback của phương án tích hợp được chốt. |
| PENDING-09 | Phản hồi muộn sau thu hồi; race ký–thu hồi | AC-03-14, AC-03-27 | Chưa nghiệm thu chính sách phân xử cuối cùng cho đến khi DEC-09 được chốt; vẫn phải bảo đảm không có hai kết quả cuối mâu thuẫn không truy vết được. |

**Nguyên tắc:** AC có phụ thuộc Pending G0 vẫn là yêu cầu được đặc tả, nhưng không được đánh dấu nghiệm thu hoàn tất cho phần phụ thuộc khi quyết định G0 chưa được phê duyệt. Trạng thái kiểm thử của toàn bộ AC trong tài liệu vẫn là **Chưa kiểm thử**.

## 15. Version và Change Log

| Phiên bản | Ngày | Người thực hiện | Nội dung thay đổi | Trạng thái |
|---|---|---|---|---|
| v0.1 | 21/12/2026 | Nguyễn Quốc Tuấn | Tạo cấu trúc tài liệu và xác định phạm vi SIG-UR-03. | Draft |
| v0.2 | 21/12/2026 | Nguyễn Quốc Tuấn | Bổ sung tác nhân, Business Rules, Main Flow, Exception Flow, Functional Requirements, Input/Output, AC, RTM và giới hạn nghiệp vụ. | Chờ review |
| v0.3 | 21/12/2026 | Nguyễn Quốc Tuấn | Đổi tên file theo quy ước, chuẩn hóa mã SIG-BRR-03, trạng thái lượt ký và sơ đồ nghiệp vụ. | Bản nháp |
| v0.4 | 21/12/2026 | Nguyễn Quốc Tuấn | Bổ sung ánh xạ PMP-56 và cột trạng thái Specified/Derived cho quy tắc nghiệp vụ. | Bản nháp |
| v0.5 | 21/12/2026 | Nguyễn Quốc Tuấn | Khôi phục trạng thái lượt ký, RTM nguồn và AC lỗi lưu; sửa sơ đồ chống trùng. | Bản nháp |
| v0.6 | 21/12/2026 | Nguyễn Quốc Tuấn | Thêm SIG-BRR-03-11 (token), EX-13, mục 5.3 (idempotency/đồng thời), mục 10.6 (đối soát); viết lại AC dạng Cho trước/Khi/Thì (31 AC); thêm BRR-11, DEC-04, DEC-05 vào mục 5.2; tách EX-04; thêm RTM ngoại lệ; cập nhật mục 13.1 theo PMP-40. | Bản nháp |
| v0.7 | 21/12/2026 | Nguyễn Quốc Tuấn | Phân biệt gửi lại request với dùng lại token; làm rõ lý do từ chối theo PENDING-02; chỉnh giới hạn pháp lý; làm rõ trạng thái xử lý giao dịch và lỗi lưu; thêm quy tắc nhật ký truy vết; hoàn thiện RTM. | Bản nháp |
| v0.8 | 21/12/2026 | Nguyễn Quốc Tuấn | Thêm điểm chưa chốt về quyền xem trước lượt ký và thuật toán checksum; thêm AC cho callback lặp và tính độc lập giữa các phiên bản tài liệu; thêm nhánh lỗi lưu cho Từ chối; làm rõ PENDING_VERIFICATION; phân định trách nhiệm với PMP-37. | Bản nháp |
| v0.9 | 21/12/2026 | Nguyễn Quốc Tuấn | Rà soát theo `REQUIREMENTS.md` và Jira PMP-35. Thêm kiểm soát quyền đa kênh (SIG-BRR-03-12, FR-03-12, AC-03-32 đến 35); bảng phân biệt ký nội bộ với chữ ký số có chứng thư; ma trận AC phụ thuộc Pending G0; AC-03-36 (AC mở rộng, callback lặp) và AC-03-37 (quyết định không áp sang phiên bản khác). Viết lại RTM theo nhóm yêu cầu nguồn; thống nhất lý do từ chối theo PENDING-02; bổ sung căn cứ cho SIG-BRR-03-02, 04, 06, 07, 08; SIG-BRR-03-09 chuyển Derived; làm rõ AC-03-14 và AC-03-27 phụ thuộc PENDING-09. | Chờ review |
