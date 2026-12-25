# PMP-17 -- SIG-BR-01: Chuẩn bị và điều phối hồ sơ ký

> **Trạng thái:** Draft v0.1\
> **Mục đích:** Đặc tả yêu cầu nghiệp vụ cấp Business Requirement cho
> việc chuẩn bị và điều phối hồ sơ ký trong dự án Odoo Sign ERP.\
> **Lưu ý:** Tài liệu này là đặc tả của dự án PoC, không phải xác nhận
> pháp lý hoặc bằng chứng hệ thống đã triển khai.

## 1. Thông tin tài liệu

  Thuộc tính              Nội dung
  ----------------------- ------------------------------------------------------------
  Dự án                   CNPM 2026 -- Odoo Sign ERP
  Học phần                Công nghệ phần mềm -- 122005
  Mã nhiệm vụ             PMP-17
  Mã yêu cầu nghiệp vụ    SIG-BR-01
  Tên yêu cầu             Chuẩn bị và điều phối hồ sơ ký
  Sprint                  Sprint 2
  Người phụ trách         Trần Đình Thành
  Reviewer                Theo phân công thực tế trên Jira
  Phiên bản               v0.1
  Trạng thái tài liệu     Draft
  Baseline kỹ thuật       Odoo 19.0 Community
  Add-on dự kiến          `erp_sign_student`
  Repository              `project_management_plan_cnpm_2026`
  Jira                    [PMP-17](https://dinhthanh413.atlassian.net/browse/PMP-17)
  Chính sách tham chiếu   PMP-56 -- Policy Baseline v0.5

## 2. Mục đích và phát biểu yêu cầu

### 2.1. Mục đích

SIG-BR-01 xác định nhu cầu nghiệp vụ chuẩn bị một hồ sơ ký có cấu trúc,
xác định rõ tài liệu được sử dụng, các bên tham gia, vai trò, tuyến xử
lý và thông tin cần kiểm tra trước khi hồ sơ được chuyển sang bước phát
hành.

Yêu cầu này tạo đầu vào thống nhất cho các yêu cầu chi tiết tiếp theo về
phát hành lời mời, xác minh người ký, thực hiện quyết định ký, lưu chứng
cứ và xử lý hồ sơ bị từ chối/hết hạn/thu hồi.

### 2.2. Phát biểu Business Requirement

Hệ thống phải hỗ trợ người dùng có thẩm quyền chuẩn bị và điều phối hồ
sơ ký trên một tài liệu và phiên bản xác định; khai báo người tham gia,
vai trò, thứ tự xử lý và vị trí hoặc phần nội dung cần xác nhận; lựa
chọn phương thức xác minh và thời hạn theo chính sách nghiệp vụ đã được
chốt; kiểm tra quyền và tính đầy đủ của thông tin trước khi lưu hồ sơ
nháp hoặc chuyển hồ sơ sang quy trình phát hành.

Hồ sơ được chuẩn bị phải thể hiện rõ tài liệu nguồn, phiên bản/checksum,
người khởi tạo, người tham gia, trách nhiệm và cấu hình tuyến ký để có
thể truy vết ở các bước tiếp theo.

### 2.3. Kết quả nghiệp vụ mong đợi

-   Người khởi tạo có thể chuẩn bị hồ sơ theo một quy trình nhất quán.
-   Mỗi hồ sơ gắn với một tài liệu và phiên bản xác định.
-   Người tham gia, vai trò, thứ tự và nội dung cần xác nhận được khai
    báo rõ.
-   Hồ sơ thiếu dữ liệu hoặc người tham gia không hợp lệ không được coi
    là sẵn sàng phát hành.
-   Các bước tiếp theo có đủ dữ liệu để phát hành lời mời, xác minh và
    theo dõi quyết định ký.

## 3. Bối cảnh và vấn đề nghiệp vụ

### 3.1. Bối cảnh

Trong quy trình ký tài liệu, người khởi tạo cần chuẩn bị tài liệu, xác
định những bên tham gia và xác định cách mỗi bên xử lý tài liệu. Với hồ
sơ có nhiều người tham gia, việc thiếu thông tin về vai trò hoặc thứ tự
có thể khiến hồ sơ được chuyển sai người, xử lý sai trình tự hoặc phải
chuẩn bị lại.

Các sản phẩm e-signature được khảo sát đều thể hiện một bước chuẩn bị
trước khi gửi: chọn/tải tài liệu, khai báo người nhận hoặc người ký,
thiết lập thứ tự và trường cần thao tác, sau đó rà soát cấu hình trước
khi phát hành. Đây là căn cứ tham khảo cho quy trình nghiệp vụ, không
phải bằng chứng rằng dự án phải sao chép toàn bộ tính năng của các sản
phẩm đó.

### 3.2. Vấn đề cần giải quyết

  -----------------------------------------------------------------------
  Mã                Vấn đề nghiệp vụ  Hệ quả có thể xảy Kiểm soát cần có
                                      ra                
  ----------------- ----------------- ----------------- -----------------
  BR-ISS-01         Không xác định rõ Người tham gia có Gắn hồ sơ với
                    tài liệu hoặc     thể xử lý nhầm    phiên
                    phiên bản dùng để bản tài liệu      bản/checksum xác
                    ký                                  định

  BR-ISS-02         Thiếu thông tin   Hồ sơ chuyển sai  Kiểm tra thông
                    người tham gia    người hoặc không  tin và vai trò
                    hoặc vai trò      xác định được     trước khi lưu
                                      trách nhiệm       

  BR-ISS-03         Không xác định rõ Người tham gia    Khai báo tuyến xử
                    thứ tự xử lý      nhận yêu cầu      lý theo chính
                                      không đúng trình  sách đã chốt
                                      tự mong muốn      

  BR-ISS-04         Không xác định vị Người tham gia    Khai báo trường
                    trí/nội dung cần  không biết vị trí hoặc vị trí cần
                    xác nhận          cần thao tác      xác nhận

  BR-ISS-05         Cấu hình chưa đầy Hồ sơ phải sửa    Có bước kiểm tra
                    đủ nhưng đã       hoặc phát hành    trước phát hành
                    chuyển phát hành  lại               

  BR-ISS-06         Người tạo không   Rủi ro truy       Kiểm tra quyền ở
                    có quyền sử dụng  cập/chia sẻ tài   phía máy chủ
                    tài liệu hoặc hồ  liệu sai phạm vi  
                    sơ                                  
  -----------------------------------------------------------------------

### 3.3. Mục tiêu nghiệp vụ

  -----------------------------------------------------------------------
  Mã                      Mục tiêu                Kết quả mong đợi
  ----------------------- ----------------------- -----------------------
  BR-OBJ-01               Chuẩn hóa dữ liệu hồ sơ Hồ sơ có đủ thông tin
                          ký                      tối thiểu để chuyển
                                                  bước

  BR-OBJ-02               Bảo đảm đúng tài liệu   Tuyến ký luôn tham
                          và phiên bản            chiếu một bản tài liệu
                                                  xác định

  BR-OBJ-03               Xác định rõ trách nhiệm Mỗi người có vai trò và
                          người tham gia          vị trí xử lý rõ ràng

  BR-OBJ-04               Kiểm soát trước khi     Hồ sơ thiếu dữ
                          phát hành               liệu/quyền không được
                                                  coi là sẵn sàng

  BR-OBJ-05               Hỗ trợ truy vết         Có thể xác định ai
                                                  chuẩn bị, chuẩn bị nội
                                                  dung gì và chuyển bước
                                                  khi nào
  -----------------------------------------------------------------------

## 4. Phạm vi nghiệp vụ

### 4.1. Trong phạm vi (In Scope)

1.  Chọn hoặc tiếp nhận tài liệu cần đưa vào hồ sơ ký.
2.  Xác định phiên bản tài liệu; ghi nhận checksum hoặc định danh tương
    đương theo thiết kế.
3.  Khai báo người khởi tạo và các bên tham gia.
4.  Xác định vai trò của từng người tham gia.
5.  Khai báo thứ tự xử lý/ký theo cấu hình được chính sách PoC cho phép.
6.  Xác định vị trí hoặc phần nội dung cần người tham gia xác nhận.
7.  Chọn phương thức xác minh và thời hạn theo Policy Baseline hiện
    hành.
8.  Kiểm tra thông tin bắt buộc và quyền sử dụng tài liệu/hồ sơ.
9.  Lưu hồ sơ nháp hoặc chuyển hồ sơ đã kiểm tra sang bước phát hành.
10. Bảo đảm thông tin chuẩn bị hồ sơ có thể truy vết trong các bước sau.

### 4.2. Ngoài phạm vi (Out of Scope)

  -----------------------------------------------------------------------
  Nội dung                Yêu cầu/giai đoạn liên  Ranh giới
                          quan                    
  ----------------------- ----------------------- -----------------------
  Phát hành lời mời, tạo  SIG-BR-02 / SIG-UR-02   BR-01 chỉ chuẩn bị cấu
  token và xác minh người                         hình cần thiết để bàn
  ký chi tiết                                     giao

  Người ký truy cập, xem  SIG-BR-03 / SIG-UR-03   Không đặc tả thao tác
  và thực hiện quyết định                         ký chi tiết tại đây
  ký                                              

  Xác nhận kết quả ký,    SIG-BR-04 / SIG-UR-04   Chỉ bảo đảm dữ liệu đầu
  hoàn tất tuyến và lưu                           vào có thể truy vết
  bộ chứng cứ                                     

  Từ chối, hết hạn, thu   SIG-BR-05 / SIG-UR-05   Không đặc tả vòng đời
  hồi và xử lý xung đột                           kết thúc hồ sơ tại
                                                  BR-01

  Trích xuất điều khoản   SIG-UR-06, SIG-UR-07    AI chỉ thuộc các luồng
  và đánh dấu sai khác                            được phân công riêng
  bằng AI                                         

  Thiết kế                Software Design /       Được đặc tả ở tài liệu
  model/database/API/UI   Programming             kỹ thuật tương ứng
  chi tiết và lập trình                           

  Tích hợp thực tế nhà    Phạm vi tích hợp riêng  Không suy diễn rằng PoC
  cung cấp chữ ký số hoặc                         đã có tích hợp
  chứng thư số                                    

  Xác nhận hiệu lực pháp  Ngoài thẩm quyền đặc tả Không đưa ra kết luận
  lý của phương thức ký   của nhóm                pháp lý
  -----------------------------------------------------------------------

### 4.3. Ranh giới với các Business Requirement khác

-   **SIG-BR-01:** chuẩn bị tài liệu, phiên bản, người tham gia, vai
    trò, tuyến xử lý và cấu hình hồ sơ.
-   **SIG-BR-02:** tiếp nhận/phát hành lời mời và xác minh người ký.
-   **SIG-BR-03:** người ký xem tài liệu và thực hiện quyết định ký.
-   **SIG-BR-04:** xác nhận hoàn tất tuyến và lưu bộ chứng cứ.
-   **SIG-BR-05:** từ chối, hết hạn, thu hồi và xử lý các trạng thái kết
    thúc.

BR-01 bàn giao dữ liệu hồ sơ đã chuẩn bị cho luồng phát hành; không thay
thế các yêu cầu chi tiết phía sau.

## 5. Các bên liên quan và vai trò

  -----------------------------------------------------------------------
  Vai trò                 Trách nhiệm trong BR-01 Giới hạn
  ----------------------- ----------------------- -----------------------
  Người khởi tạo          Chọn tài liệu, khai báo Chỉ thao tác trên tài
  (Requester)             người tham gia, vai     liệu/hồ sơ thuộc phạm
                          trò, tuyến và cấu hình  vi được cấp quyền
                          hồ sơ                   

  Người ký (Signer)       Là bên được khai báo    Không mặc nhiên có
                          trong tuyến; nhận trách quyền sửa cấu hình hồ
                          nhiệm xử lý ở bước sau  sơ

  Người xem xét/duyệt     Tham gia tuyến nếu quy  Vai trò xem xét không
  (Reviewer/Approver)     trình nghiệp vụ yêu cầu tự động đồng nghĩa vai
                                                  trò ký

  Người quản lý hồ sơ     Theo dõi hồ sơ theo     Không được sửa lịch sử
                          phạm vi được phân quyền hoặc vượt quyền

  Quản trị hệ thống       Quản lý cấu hình kỹ     Quyền quản trị kỹ thuật
                          thuật và phân quyền hệ  không mặc nhiên là
                          thống                   quyền phê duyệt nghiệp
                                                  vụ
  -----------------------------------------------------------------------

Vai trò cụ thể và quyền thao tác phải được đối chiếu với DEC-08 và tài
liệu phân tích SIG-UR-01. Không tự cấp quyền cho mọi tác nhân.

## 6. Quy trình nghiệp vụ mức cao

### 6.1. Tiền điều kiện

-   Người khởi tạo đã được xác thực và có quyền sử dụng tài liệu.
-   Tài liệu nguồn có thể truy cập và xác định được phiên bản.
-   Các thông tin chính sách cần dùng đã được đối chiếu với PMP-56.
-   Phạm vi người tham gia và tuyến xử lý nằm trong giới hạn PoC.

### 6.2. Luồng chính

  -----------------------------------------------------------------------
  Bước              Tác nhân          Hoạt động         Kết quả
  ----------------- ----------------- ----------------- -----------------
  1                 Người khởi tạo    Chọn tài liệu cần Tài liệu nguồn
                                      ký                được xác định

  2                 Hệ thống          Kiểm tra quyền và Tài liệu đủ điều
                                      ghi nhận phiên    kiện sử dụng
                                      bản/checksum      

  3                 Người khởi tạo    Khai báo người    Danh sách người
                                      tham gia và vai   tham gia
                                      trò               

  4                 Người khởi tạo    Thiết lập thứ tự  Tuyến xử lý
                                      xử lý theo cấu    
                                      hình được phép    

  5                 Người khởi tạo    Đánh dấu vị       Cấu hình trường
                                      trí/phần nội dung cần thao tác
                                      cần xác nhận      

  6                 Người khởi tạo    Chọn phương thức  Cấu hình phục vụ
                                      xác minh và thời  bước phát hành
                                      hạn theo chính    
                                      sách              

  7                 Hệ thống          Kiểm tra dữ liệu  Kết quả kiểm tra
                                      bắt buộc, tính    
                                      nhất quán và      
                                      quyền             

  8                 Người khởi tạo    Lưu nháp hoặc     Hồ sơ được lưu
                                      chuyển sang bước  với trạng thái
                                      phát hành         phù hợp
  -----------------------------------------------------------------------

### 6.3. Luồng thay thế và ngoại lệ mức nghiệp vụ

  -----------------------------------------------------------------------
  Mã                      Tình huống              Hành vi mong đợi
  ----------------------- ----------------------- -----------------------
  BR-ALT-01               Người khởi tạo không có Từ chối thao tác và
                          quyền với tài liệu      không tạo hồ sơ hợp lệ

  BR-ALT-02               Tài liệu thay đổi trong Yêu cầu chọn lại/xác
                          lúc chuẩn bị            nhận phiên bản ổn định

  BR-ALT-03               Thiếu thông tin người   Yêu cầu bổ sung trước
                          tham gia                khi lưu hồ sơ sẵn sàng
                                                  phát hành

  BR-ALT-04               Người tham gia không    Hiển thị lỗi và yêu cầu
                          hợp lệ hoặc trùng ngoài điều chỉnh
                          quy tắc cho phép        

  BR-ALT-05               Tuyến xử lý không phù   Không cho chuyển bước;
                          hợp chính sách          nêu rõ cấu hình cần sửa

  BR-ALT-06               Người dùng không đủ     Từ chối cập nhật và giữ
                          quyền sửa hồ sơ         nguyên dữ liệu hiện có
  -----------------------------------------------------------------------

### 6.4. Hậu điều kiện

-   Hồ sơ nháp được lưu cùng thông tin tài liệu, phiên bản, người khởi
    tạo và cấu hình tuyến.
-   Hồ sơ chưa đạt kiểm tra không được coi là sẵn sàng phát hành.
-   Hồ sơ đủ điều kiện có thể được bàn giao sang SIG-BR-02.
-   Không thay đổi nội dung file gốc của hồ sơ đang trong quy trình; nội
    dung thay đổi phải được xử lý theo quy tắc phiên bản/hồ sơ mới.

## 7. Quy tắc nghiệp vụ liên quan

Các quy tắc dưới đây được kế thừa từ đặc tả nghiệp vụ nguồn và Business
Rules Register trong PMP-56. Trạng thái `Specified` của quy tắc không tự
động đồng nghĩa mọi chính sách chi tiết đã được phê duyệt.

  -----------------------------------------------------------------------
  Mã quy tắc              Quy tắc áp dụng cho     Liên kết
                          BR-01                   
  ----------------------- ----------------------- -----------------------
  SIG-G0-BRR-01           Người khởi tạo phải có  DEC-08
                          quyền sử dụng tài liệu  
                          và phiên bản được chọn  

  SIG-G0-BRR-02           Hồ sơ ký phải gắn với   DEC-05
                          phiên bản và checksum   
                          xác định                

  SIG-G0-BRR-03           Không thay đổi file gốc DEC-05
                          của hồ sơ đang ký; thay 
                          nội dung phải tạo hồ sơ 
                          hoặc phiên bản mới      

  SIG-G0-BRR-04           Tuyến ký phải xác định  DEC-03
                          người ký, vai trò, thứ  
                          tự và vị trí/phần cần   
                          xác nhận                

  SIG-G0-BRR-05           Người ký không hợp lệ   DEC-02, DEC-08
                          phải được yêu cầu chỉnh 
                          sửa trước khi lưu hồ sơ 
                          hợp lệ                  

  SIG-G0-BRR-06           Hồ sơ phải có phương    DEC-02, DEC-04
                          thức xác minh và hạn ký 
                          theo chính sách được    
                          chốt                    

  SIG-G0-BRR-30           Mọi thao tác phải được  DEC-08
                          kiểm tra quyền tại máy  
                          chủ, kể cả URL trực     
                          tiếp, tải file, export  
                          và tác vụ nền           

  SIG-G0-BRR-33           Không đưa mật khẩu,     DEC-08, DEC-10
                          token hoặc khóa tích    
                          hợp vào giao diện hay   
                          bản xuất; triển khai sử 
                          dụng HTTPS/TLS          

  SIG-G0-BRR-34           Không tuyên bố quy      DEC-01, DEC-10
                          trình review hoặc ảnh   
                          chữ ký là chữ ký số có  
                          chứng thư khi chưa có   
                          căn cứ xác nhận         
  -----------------------------------------------------------------------

## 8. Đối chiếu PMP-56 -- Policy Baseline và Gate G0

### 8.1. Nguyên tắc sử dụng PMP-56

PMP-56 là nguồn quản lý chính sách và quyết định ở cấp dự án. PMP-17 sử
dụng các quyết định liên quan làm ràng buộc khi đặc tả SIG-BR-01.

Theo thông tin Policy Baseline v0.5 được ghi nhận trong nhiệm vụ, 13/13
DEC đã được trưởng nhóm phê duyệt ở cấp Policy Baseline. Trạng thái đó
không được diễn giải thành xác nhận pháp lý từ bên ngoài hoặc tự động
chuyển Gate G0 sang Passed. Trạng thái Gate G0 phải tiếp tục theo đúng
kết luận và điều kiện riêng của PMP-56.

### 8.2. Các quyết định cần đối chiếu trực tiếp

  -----------------------------------------------------------------------
  Quyết định        Nội dung liên     Tác động đến      Cách áp dụng
                    quan              BR-01             
  ----------------- ----------------- ----------------- -----------------
  SIG-G0-DEC-01     Phương thức ký    Cấu hình phương   Dùng baseline
                                      thức ký được chọn PoC: ký ảnh có
                                      phải thể hiện     xác thực OTP
                                      đúng loại ký và   SMS/Email theo
                                      mức xác minh      nội dung DEC-01
                                                        v0.5; không gọi
                                                        là ký số có chứng
                                                        thư

  SIG-G0-DEC-06     Thu hồi hồ sơ     Cấu hình hồ sơ    BR-01 không đặc
                                      phải hỗ trợ bàn   tả thu hồi; giữ
                                      giao thông tin và ranh giới với
                                      liên kết vòng đời SIG-UR-05
                                      để luồng thu hồi  
                                      xử lý đúng        

  SIG-G0-DEC-08     Phân quyền và     Người khởi tạo    Kiểm tra quyền
                    truy cập          chỉ được chuẩn bị server-side và
                                      hồ sơ/tài liệu    phạm vi từng hồ
                                      trong phạm vi     sơ
                                      được cấp quyền    

  SIG-G0-DEC-11     Native/Custom     Quyết định nền    Odoo 19 Community
                    Odoo              tảng ảnh hưởng    là baseline; dùng
                                      cách hiện thực hồ custom addon theo
                                      sơ và tuyến ký    Fit-Gap; không
                                                        mặc định có
                                                        native Sign
  -----------------------------------------------------------------------

### 8.3. Ràng buộc về cách diễn giải

1.  `Adopted for PoC` là lựa chọn baseline trong phạm vi thử nghiệm của
    dự án, không phải chứng nhận pháp lý hoặc phê duyệt của nhà cung
    cấp.
2.  Việc chọn ký ảnh OTP SMS/Email không làm cho phương thức này trở
    thành chữ ký số sử dụng chứng thư số.
3.  Tài liệu Odoo Sign được dùng để tham khảo hành vi nghiệp vụ. Nó
    không chứng minh ứng dụng Sign có sẵn trong Odoo 19 Community.
4.  Việc lựa chọn native/custom phải theo kết quả Fit-Gap PMP-29/PMP-40.
5.  Không tuyên bố Gate G0 Passed trong PMP-17. Gate chỉ thay đổi theo
    quyết định và minh chứng tại PMP-56.

## 9. Ràng buộc PoC và nền tảng triển khai

  -----------------------------------------------------------------------
  Mã                      Ràng buộc               Ảnh hưởng đến BR-01
  ----------------------- ----------------------- -----------------------
  CON-01                  Baseline kỹ thuật là    Yêu cầu nghiệp vụ không
                          Odoo 19.0 Community     được mặc định tính năng
                                                  Enterprise

  CON-02                  Add-on custom dự kiến   Quy trình chuẩn bị hồ
                          là `erp_sign_student`   sơ phải có khả năng
                                                  được hiện thực bằng
                                                  addon theo Fit-Gap

  CON-03                  Không mặc định native   Tài liệu Odoo Sign chỉ
                          Sign tồn tại trong bản  là nguồn tham khảo hành
                          Community               vi

  CON-04                  Phương thức ký ảnh OTP  Chỉ mô tả đúng phương
                          SMS/Email thuộc Policy  thức được chọn; không
                          Baseline PoC theo       tuyên bố chứng thư số
                          DEC-01                  

  CON-05                  Chưa có bằng chứng tích Không ghi nhận tích hợp
                          hợp thực tế nhà cung    thành công hoặc hiệu
                          cấp chữ ký số           lực pháp lý

  CON-06                  Quyền phải được kiểm    Không dựa riêng vào
                          tra ở server-side       ẩn/hiện nút trên giao
                                                  diện

  CON-07                  Tài liệu và dữ liệu     Không đưa dữ liệu cá
                          nghiệp vụ phải có nguồn nhân hoặc tài liệu thật
                          hợp lệ và quyền sử dụng không được phép vào
                                                  demo
  -----------------------------------------------------------------------

## 10. Tham khảo quy trình doanh nghiệp và sản phẩm

### 10.1. FPT.eContract

**Nguồn chính thức:** - [Hướng dẫn tạo và gửi hợp đồng điện
tử](https://econtract.fpt.com/bai-huong-dan/tao-va-gui-hop-dong-dien-tu-fpt/) -
[Hướng dẫn ký tài
liệu](https://econtract.fpt.com/bai-huong-dan/ky-tai-lieu/)

**Hành vi quan sát được trong tài liệu hướng dẫn:**

-   Người tạo chọn loại tài liệu và nhập tên tài liệu.
-   Tải một hoặc nhiều file lên hệ thống.
-   Khai báo người xem xét/người ký và thông tin liên hệ.
-   Chọn kênh thông báo Email/SMS và hình thức ký theo dịch vụ đã đăng
    ký.
-   Thiết kế vị trí ký.
-   Rà soát thông tin trước khi gửi; tài liệu hướng dẫn lưu ý nội dung
    và cấu hình đã gửi không thể tùy ý chỉnh sửa.

**Bài học áp dụng cho BR-01:**

-   Tách rõ bước chuẩn bị tài liệu, khai báo người tham gia, thiết kế vị
    trí ký và rà soát trước phát hành.
-   Cần hiển thị rõ thông tin người tham gia và loại phương thức ký
    trước khi chuyển bước.
-   Không được sao chép các phương thức ký của FPT nếu chưa nằm trong
    Policy Baseline của PoC.

### 10.2. Odoo Sign

**Nguồn chính thức:** - [Odoo 19 -- Request a
signature](https://www.odoo.com/documentation/19.0/applications/productivity/sign/request_signatures.html)

**Hành vi quan sát được trong tài liệu hướng dẫn:**

-   Có thể tạo yêu cầu ký từ tài liệu đơn lẻ hoặc template.
-   Có thể thêm một hoặc nhiều người ký.
-   Có thể cấu hình Signing Order.
-   Có cấu hình Authentication, Valid Until và Reminders.
-   Có thể theo dõi trạng thái yêu cầu, người ký và Activity Logs.

**Bài học áp dụng cho BR-01:**

-   Hồ sơ cần tách thông tin tài liệu, danh sách người ký, thứ tự và cấu
    hình phát hành.
-   Cần kiểm tra cấu hình trước khi gửi.
-   Có thể tham khảo cách biểu diễn trạng thái và lịch sử hoạt động.

**Giới hạn:** Tài liệu mô tả sản phẩm Odoo Sign, không phải bằng chứng
ứng dụng Sign có sẵn trong Odoo 19 Community của dự án. Phạm vi hiện
thực phải theo Fit-Gap PMP-40 và DEC-11.

### 10.3. Adobe Acrobat Sign

**Nguồn chính thức:** - [Send agreements --
overview](https://helpx.adobe.com/sign/web/users/send-agreements/overview.html) -
[Signing order
options](https://helpx.adobe.com/uk/sign/config/send-settings/signing-order.html) -
[Configure automatic document
expiration](https://helpx.adobe.com/sign/web/settings-configuration/send-settings/document-expiration.html)

**Hành vi quan sát được trong tài liệu hướng dẫn:**

-   Chuẩn bị file và thông tin agreement.
-   Khai báo người nhận.
-   Thiết lập thứ tự ký tuần tự hoặc song song tùy cấu hình.
-   Có cấu hình completion deadline và reminder frequency.
-   Theo dõi và quản lý agreement sau khi gửi.

**Bài học áp dụng cho BR-01:**

-   Phải phân biệt cấu hình người nhận với cấu hình tuyến ký.
-   Thứ tự tuần tự/song song là một quyết định nghiệp vụ, không tự mặc
    định.
-   Hạn hoàn thành và nhắc nhở phải lấy theo chính sách dự án, không sao
    chép giá trị mặc định của nhà cung cấp.

### 10.4. DocuSign

**Nguồn chính thức:** - [Set a Signing
Order](https://support.docusign.com/s/document-item?_LANG=en_US&bundleId=ulp1643236876813&language=en_US&topicId=kcb1578456479440.html) -
[Void
Envelopes](https://support.docusign.com/s/document-item?_LANG=dede&bundleId=oeq1643226594604&language=en_US&topicId=vks1578456426150.html)

**Hành vi quan sát được trong tài liệu hướng dẫn:**

-   Có thể thiết lập thứ tự nhận và ký tài liệu.
-   Có thể dùng tuyến tuần tự, song song hoặc kết hợp theo cấu hình.
-   Envelope đã void sẽ dừng các hoạt động ký còn chờ; người nhận không
    thể tiếp tục ký envelope đó.
-   Không thể khôi phục envelope đã void; nếu cần tiếp tục phải tạo bản
    sao hoặc envelope mới.

**Bài học áp dụng cho BR-01:**

-   Tuyến xử lý cần được biểu diễn rõ ràng và có thể truy vết.
-   Cấu hình tuyến phải được phân biệt với xử lý thu hồi/hủy ở vòng đời
    sau.
-   BR-01 chỉ chuẩn bị thông tin tuyến; quy tắc void/revoke thuộc yêu
    cầu vòng đời khác.

### 10.5. Tổng hợp benchmark

  --------------------------------------------------------------------------------------------------
  Tiêu chí       FPT.eContract   Odoo Sign         Adobe Acrobat Sign    DocuSign
  -------------- --------------- ----------------- --------------------- ---------------------------
  Chọn/tải tài   Có trong hướng  Có                Có                    Có trong quy trình gửi
  liệu           dẫn tạo tài                                             envelope
                 liệu                                                    

  Khai báo người Có              Có                Có                    Có
  tham gia                                                               

  Thiết lập thứ  Luồng ký theo   Signing Order     Sequential/Parallel   Sequential/Parallel/Mixed
  tự             cấu hình                                                

  Vị trí/trường  Có bước thiết   Có trường ký      Có trường ký          Có trường ký
  ký             kế tài liệu                                             

  Hạn/nhắc nhở   Có nhắc nhở     Valid             Completion            Theo cấu hình sản phẩm
                 theo hướng dẫn  Until/Reminders   deadline/Reminders    

  Hủy/thu hồi    Theo quy trình  Cancel request    Theo quản lý          Void envelope
                 riêng                             agreement             

  Bài học chính  Kiểm tra kỹ     Tách template,    Minh bạch tuyến và    Truy vết tuyến và trạng
                 trước gửi       signer và cấu     deadline              thái
                                 hình                                    
  --------------------------------------------------------------------------------------------------

Bảng trên chỉ tổng hợp hành vi được mô tả trong các tài liệu tham khảo
đã dẫn. Nó không phải bảng xếp hạng sản phẩm, không chứng minh mọi tính
năng có trong mọi gói dịch vụ và không phải căn cứ pháp lý.

## 11. Chỉ số và thước đo thành công

Các chỉ số dưới đây dùng để đánh giá chất lượng chuẩn bị hồ sơ trong
PoC. Chưa đặt ngưỡng KPI doanh nghiệp nếu chưa có dữ liệu thử nghiệm
hoặc phê duyệt.

  -----------------------------------------------------------------------
  Chỉ số                  Định nghĩa đo lường     Ý nghĩa
  ----------------------- ----------------------- -----------------------
  Tỷ lệ hồ sơ đủ dữ liệu  Số hồ sơ vượt kiểm tra  Đánh giá mức đầy đủ của
  trước phát hành         dữ liệu bắt buộc / tổng biểu mẫu và cấu hình
                          hồ sơ được kiểm tra     

  Tỷ lệ hồ sơ bị trả lại  Số hồ sơ bị trả lại do  Đánh giá chất lượng
  do cấu hình             sai/thiếu tài liệu,     bước chuẩn bị
                          người tham gia hoặc     
                          tuyến / tổng hồ sơ đã   
                          rà soát                 

  Tỷ lệ truy vết được tài Số hồ sơ có phiên       Đánh giá khả năng xác
  liệu nguồn              bản/checksum hợp lệ /   định đúng tài liệu
                          tổng hồ sơ được kiểm    
                          tra                     

  Thời gian chuẩn bị hồ   Thời điểm hoàn tất cấu  Đánh giá hiệu quả thao
  sơ                      hình trừ thời điểm bắt  tác
                          đầu chuẩn bị            

  Tỷ lệ thao tác bị chặn  Số ca kiểm tra quyền bị Đánh giá kiểm soát truy
  đúng quyền              chặn đúng / tổng ca     cập
                          kiểm tra quyền trái     
                          phép                    
  -----------------------------------------------------------------------

Mọi kết quả đo phải ghi rõ tập dữ liệu, cách tính, thời điểm và bằng
chứng. Không ghi kết quả thử nghiệm khi chưa thực hiện.

## 12. Tiêu chí chấp nhận ở cấp Business Requirement

  -----------------------------------------------------------------------
  Mã                      Tiêu chí chấp nhận      Cách xác nhận
  ----------------------- ----------------------- -----------------------
  BR-AC-01                Mục tiêu và vấn đề      Review nội dung tài
                          nghiệp vụ được mô tả rõ liệu

  BR-AC-02                Phạm vi In Scope/Out of Đối chiếu SIG-BR-02..05
                          Scope không chồng lấn   
                          các BR khác             

  BR-AC-03                Vai trò và trách nhiệm  Review bảng Stakeholder
                          các bên được xác định   

  BR-AC-04                Quy trình mức cao có    Review quy trình
                          tiền điều kiện, luồng   
                          chính, ngoại lệ và hậu  
                          điều kiện               

  BR-AC-05                Quy tắc liên quan truy  Kiểm tra mã BRR/DEC
                          vết được về PMP-56 và   
                          REQUIREMENTS.md         

  BR-AC-06                Benchmark có nguồn và   Kiểm tra liên kết nguồn
                          nêu rõ giới hạn áp dụng 

  BR-AC-07                Ràng buộc Odoo 19       Đối chiếu PMP-40 và
                          Community/custom được   DEC-11
                          nêu chính xác           

  BR-AC-08                Có liên kết từ BR-01    Kiểm tra Traceability
                          tới UR/FR/MF/RQ/AC      Matrix
                          tương ứng               

  BR-AC-09                Không tuyên bố triển    Review nội dung và minh
                          khai, kiểm thử, tích    chứng
                          hợp hoặc pháp lý khi    
                          chưa có bằng chứng      
  -----------------------------------------------------------------------

Các tiêu chí này nghiệm thu tài liệu đặc tả nghiệp vụ. Chúng không thay
thế kiểm thử runtime hoặc nghiệm thu chức năng.

## 13. Ma trận truy vết

  ---------------------------------------------------------------------------
  Tầng              Mã                  Nội dung            Nguồn/liên kết
  ----------------- ------------------- ------------------- -----------------
  Business          SIG-BR-01           Chuẩn bị và điều    PMP-17
  Requirement                           phối hồ sơ ký       

  Business Rules    SIG-G0-BRR-01..06   Quyền tài liệu,     PMP-56
                                        version/checksum,   
                                        tuyến ký, người     
                                        tham gia, xác minh  
                                        và hạn ký           

  Business Rules    SIG-G0-BRR-30, 33,  Kiểm tra quyền      PMP-56
  dùng chung        34                  server-side, bảo vệ 
                                        secret, giới hạn    
                                        tuyên bố phương     
                                        thức ký             

  Decision          SIG-G0-DEC-01       Phương thức ký      PMP-56

  Decision          SIG-G0-DEC-06       Thu hồi hồ sơ       PMP-56

  Decision          SIG-G0-DEC-08       Phân quyền và truy  PMP-56
                                        cập                 

  Decision          SIG-G0-DEC-11       Native/Custom Odoo  PMP-56

  User Requirement  SIG-UR-01           Chuẩn bị hồ sơ và   PMP-33
                                        tuyến ký            

  Functional        SIG-FR-01           Hỗ trợ chuẩn bị hồ  REQUIREMENTS.md
  Requirement                           sơ và tuyến ký      

  Main Flow         SIG-MF-01           Chuẩn bị hồ sơ và   REQUIREMENTS.md
                                        tuyến ký            

  Core Requirement  SIG-RQ-CORE-01      File hash/version,  REQUIREMENTS.md
                                        signer roles/order, 
                                        fields và expiry    

  Acceptance        SIG-AC-01           Tuyến ký luôn gắn   REQUIREMENTS.md
  Criteria                              với một phiên       
                                        bản/checksum xác    
                                        định                

  Test              SIG-TC tương ứng    Kiểm tra hồ sơ,     Software Testing
                                        phiên bản, quyền và -- bổ sung ở giai
                                        tuyến ký            đoạn test
  ---------------------------------------------------------------------------

Mã UR/FR/MF/RQ/AC phải được giữ nguyên theo tài liệu nguồn. Nếu tài liệu
chi tiết có thay đổi, cập nhật liên kết và nội dung truy vết, không tự
tạo mã trùng.

## 14. Giả định, ràng buộc và rủi ro

  ---------------------------------------------------------------------------
  Mã                Nội dung          Phân loại            Cách xử lý
  ----------------- ----------------- -------------------- ------------------
  ASM-01            PoC được thực     Assumption/Project   Đối chiếu quyết
                    hiện trên Odoo 19 baseline             định kỹ thuật và
                    Community                              Fit-Gap

  ASM-02            Các bên tham gia  Assumption           Chỉ dùng dữ liệu
                    và dữ liệu hồ sơ                       có quyền sử dụng
                    là dữ liệu thử                         
                    nghiệm được phép                       
                    sử dụng                                

  CON-01            Phương thức ký    Constraint           Thể hiện đúng loại
                    PoC theo DEC-01,                       ký và mức xác minh
                    không tự đồng                          
                    nhất với ký số có                      
                    chứng thư                              

  CON-02            Quyền truy cập    Constraint           Kiểm tra
                    phải được kiểm                         ACL/record rules ở
                    tra tại máy chủ                        thiết kế và test

  CON-03            Không mặc định    Constraint           Dùng kết quả
                    native Sign có                         Fit-Gap để quyết
                    trong Odoo                             định hiện thực
                    Community                              

  RSK-01            Tài liệu thay đổi Risk                 Gắn
                    trong lúc chuẩn                        version/checksum
                    bị                                     và kiểm tra trước
                                                           chuyển bước

  RSK-02            Khai báo sai      Risk                 Kiểm tra dữ liệu
                    người tham gia                         và quyền trước khi
                    hoặc vai trò                           lưu

  RSK-03            Chính sách chi    Risk                 Ưu tiên PMP-56;
                    tiết bị hiểu nhầm                      benchmark chỉ là
                    từ tài liệu nhà                        tham khảo
                    cung cấp                               

  RSK-04            Nhầm lẫn giữa     Risk                 Ghi trạng thái hai
                    Policy Baseline                        cấp riêng biệt
                    và Gate G0 Passed                      
  ---------------------------------------------------------------------------

## 15. Kết luận

SIG-BR-01 chuẩn hóa bước chuẩn bị và điều phối hồ sơ ký trước khi phát
hành. Hồ sơ phải xác định được tài liệu/phiên bản, người khởi tạo, người
tham gia, vai trò, thứ tự xử lý, nội dung cần xác nhận và các cấu hình
liên quan theo Policy Baseline.

Quy trình này tạo đầu vào cho SIG-UR-01 và các luồng xử lý tiếp theo.
Phạm vi PoC phải tuân theo Odoo 19 Community, kết quả Fit-Gap và custom
addon được lựa chọn; không mặc định có native Sign, không tuyên bố tích
hợp chữ ký số hoặc hiệu lực pháp lý khi chưa có căn cứ.

## 16. Tài liệu tham chiếu

### Tài liệu nội bộ dự án

-   PMP-56 -- Xác nhận chính sách nghiệp vụ và phạm vi triển khai G0,
    Policy Baseline v0.5.
-   REQUIREMENTS.md -- Odoo Sign.
-   CUSTOMIZATION.md -- Odoo Sign.
-   CUSTOMIZATION_GUIDE.md.
-   REFERENCE_SOURCES.md.
-   Jira PMP-17 -- SIG-BR-01.
-   Jira PMP-33 -- SIG-UR-01.
-   Jira PMP-40 -- Fit-Gap Odoo Community.

### Nguồn tham khảo bên ngoài

1.  FPT.eContract, [Hướng dẫn tạo và gửi hợp đồng điện
    tử](https://econtract.fpt.com/bai-huong-dan/tao-va-gui-hop-dong-dien-tu-fpt/).
2.  FPT.eContract, [Hướng dẫn ký tài
    liệu](https://econtract.fpt.com/bai-huong-dan/ky-tai-lieu/).
3.  Odoo, [Odoo 19 -- Request a
    signature](https://www.odoo.com/documentation/19.0/applications/productivity/sign/request_signatures.html).
4.  Adobe, [Send agreements --
    overview](https://helpx.adobe.com/sign/web/users/send-agreements/overview.html).
5.  Adobe, [Signing order
    options](https://helpx.adobe.com/uk/sign/config/send-settings/signing-order.html).
6.  Adobe, [Configure automatic document
    expiration](https://helpx.adobe.com/sign/web/settings-configuration/send-settings/document-expiration.html).
7.  DocuSign, [Set a Signing
    Order](https://support.docusign.com/s/document-item?_LANG=en_US&bundleId=ulp1643236876813&language=en_US&topicId=kcb1578456479440.html).
8.  DocuSign, [Void
    Envelopes](https://support.docusign.com/s/document-item?_LANG=dede&bundleId=oeq1643226594604&language=en_US&topicId=vks1578456426150.html).

## 17. Change Log

  -----------------------------------------------------------------------
  Phiên bản         Ngày              Người cập nhật    Nội dung
  ----------------- ----------------- ----------------- -----------------
  v0.1              25/12/2026        Trần Đình Thành   Khởi tạo Business
                                                        Requirement
                                                        SIG-BR-01, phạm
                                                        vi, quy trình,
                                                        ràng buộc PoC,
                                                        benchmark và truy
                                                        vết

  -----------------------------------------------------------------------

## 18. Checklist review tài liệu

-   [ ] Đúng phạm vi PMP-17 và SIG-BR-01.
-   [ ] Đã đối chiếu Policy Baseline v0.5 của PMP-56.
-   [ ] Đã đối chiếu DEC-01, DEC-06, DEC-08 và DEC-11.
-   [ ] Không đồng nhất Policy Baseline với Gate G0 Passed.
-   [ ] Không đồng nhất ký ảnh OTP với ký số có chứng thư.
-   [ ] Không khẳng định native Sign có sẵn trong Odoo 19 Community.
-   [ ] Có benchmark FPT.eContract, Odoo Sign, Adobe Acrobat Sign và
    DocuSign với nguồn.
-   [ ] Đã xác định ranh giới với SIG-BR-02..05.
-   [ ] Đã truy vết đúng SIG-UR-01, SIG-FR-01, SIG-MF-01, SIG-RQ-CORE-01
    và SIG-AC-01.
-   [ ] Đã kiểm tra toàn bộ liên kết và mã định danh.
-   [ ] Chưa tuyên bố build/test/integration/legal approval khi chưa có
    bằng chứng.
-   [ ] Reviewer đã kiểm tra và phản hồi trước khi chuyển Done.
