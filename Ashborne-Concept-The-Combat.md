# Thiết kế thẻ combat Ashborne

Tài liệu tổng hợp **48 lá Vũ khí** của tám họ, **4 hệ Nguyên tố** với 8 mẫu lá theo phẩm và phần thiết kế **Thủy Tổ với số lượng mở**. Đến ngày **07/12/2026**, đã chốt nền nội dung **40 dòng Thủy Tổ chính**, gồm 28 dòng ban đầu, tám dòng tầng 3 và bốn dòng tầng 2. Danh mục 28 dòng ban đầu: Cổ Căn, Sơn Cốt, Uyên Mẫu, Lôi Thai, Song Mạch, Xích Tủy, Dị Tâm, Ly Thai, Túc Linh, Bách Tướng, Vạn Bì, Nghịch Cốt, Hợp Tướng, Phệ Thiết, Tàn Tức, Hư Hài, Vô Lệnh, Độ Uyên, Thế Ách, Hàm Tàng, Tàng Âm, Dụ Ca, Trầm Hống, Tịch Tủy, Hoàn Hài, Lưỡng Quang, Nguyệt Hành, Trấn Triều. Tám dòng tầng 3: Chân Khuôn, Dịch Thai, Trì Tức, Hoán Kỳ, Cộng Chủ, Chấp Khế, Chiết Mạch, Hoán Hưởng. Bốn dòng tầng 2: Sơ Phôi, Trường Tức, Ngự Liên, Phân Giới. Đã chốt thêm **37 loài hậu duệ tầng 5**, gồm 33 loài thuộc tám nhánh ban đầu và bốn đường riêng từ tầng 2–3; trong đó tám loài có quan hệ cùng sống với cư dân được duyệt. Mỗi dòng có một cá thể Thủy Tổ đầu nguồn riêng; các nhánh hậu duệ không được cộng thành Thủy Tổ mới. Phạm vi duyệt và phần còn mở của từng nhóm được ghi riêng bên dưới. Toàn bộ tài liệu và nội dung thuộc bộ **Ấn Thú cũ chỉ còn là tham khảo, không dùng để đưa vào game**; danh mục 54 cũ bên dưới thuộc phạm vi này. Phần Thủy Tổ mới đã chốt được ghi riêng trong tài liệu, không bị hạ thành tham khảo. Luật chồng bài, công thành và độ khó hiện hành nằm trong [GDD/FDD](Ashborne-GDD-va-FDD.md). Thông số, chi phí và công thức còn mở sẽ đặc tả sau.

## Thẻ Vũ khí

Mỗi vũ khí có **6 lá**, gồm 2 lá Trực tiếp, 2 lá Kỹ năng và 2 lá Sức mạnh.

| Nhóm | Cấu trúc mỗi lá | Khi tăng phẩm |
|---|---|---|
| **Trực tiếp** | Tạo ngay tối đa 2 chỉ số thuộc sát thương, Khiên và hồi HP. | Tăng chỉ số trực tiếp. |
| **Kỹ năng** | Có chỉ số trực tiếp và 1–2 hiệu ứng đi kèm, có thể có lợi hoặc bất lợi. | Tăng hiệu quả của hiệu ứng. |
| **Sức mạnh** | Đặt tối đa 3 buff hoặc debuff có điều kiện kích hoạt. | Tăng tác dụng, thời gian duy trì hoặc số lần kích hoạt tùy lá. |

### Đại Kiếm

**Lấy đà và dồn sức vào một cú chém.** Hợp với người thích chuẩn bị trước rồi tung một đòn nặng đúng lúc.

| Nhóm | Lá | Tác dụng |
|---|---|---|
| Trực tiếp | **Chém Bổ** | Gây sát thương lớn lên một địch. |
| Trực tiếp | **Đại Hoành Trảm** | Gây sát thương vừa lên tất cả địch đang giao tranh. |
| Kỹ năng | **Ép Lưỡi** | Gây sát thương. Nếu là hành động đầu tiên trong lượt, tăng sát thương lá Đại Kiếm gây sát thương kế tiếp trong lượt. |
| Kỹ năng | **Chém Dồn Lực** | Gây sát thương lớn. Lá Đại Kiếm kế tiếp chơi trong cùng lượt tốn thêm tài nguyên hành động. |
| Sức mạnh | **Thế Vung Kiếm** | Nếu từ lúc đặt thế đến hết lượt này bạn chưa gây thêm sát thương, đòn Đại Kiếm đầu tiên ở lượt sau được tăng sát thương. |
| Sức mạnh | **Một Đòn Định Thế** | Trong hai lượt của bạn, hành động Đại Kiếm tiêu đủ lượng tài nguyên quy định được tăng sát thương. Kích hoạt tối đa một lần mỗi lượt. |

### Cung

**Chọn con mồi và giữ tầm ngắm qua lượt.** Hợp với người thích ưu tiên một mục tiêu và chuẩn bị phát bắn quyết định.

| Nhóm | Lá | Tác dụng |
|---|---|---|
| Trực tiếp | **Thẳng Tên** | Gây sát thương lớn lên một địch. |
| Trực tiếp | **Bắn Lui** | Gây sát thương nhẹ lên một địch và tạo Khiên cho bản thân. |
| Kỹ năng | **Bắn Ghim** | Gây sát thương và làm đòn tấn công kế tiếp của mục tiêu gây ít sát thương hơn. |
| Kỹ năng | **Bắn Thăm Dò** | Gây sát thương và đánh dấu mục tiêu đến hết lượt sau của bạn. Khi phát Cung kế tiếp trúng mục tiêu, xóa dấu và gây thêm sát thương. |
| Sức mạnh | **Giữ Tầm Ngắm** | Chọn một địch. Nếu từ lúc chọn đến đầu lượt sau bạn chưa gây sát thương lên địch khác, phát Cung đầu tiên đánh trúng mục tiêu trong lượt đó được tăng sát thương. |
| Sức mạnh | **Săn Đầu Đàn** | Chọn một địch. Nếu hạ mục tiêu bằng Cung trong hai lượt của bạn, lá Cung gây sát thương kế tiếp trong trận được giảm chi phí. |

### Giáo

**Giữ tầm, chặn địch lao vào và đâm trả khi nó hở thế.** Hợp với người thích đọc ý đồ và chủ động chọn kẻ cần chặn.

**Giữ Khoảng Cách** đặt lên một địch. Nếu nó tung đòn cận chiến vào bạn trong thời hạn, **hủy cả đòn đó**, xóa Giữ Khoảng Cách và đặt **Hở Thế** lên nó. Hở Thế tồn tại đến hết lượt kế tiếp của bạn.

| Nhóm | Lá | Tác dụng |
|---|---|---|
| Trực tiếp | **Đâm Thẳng** | Gây sát thương tập trung lên một địch. |
| Trực tiếp | **Dựng Mũi Giáo** | Gây sát thương nhẹ lên một địch và tạo Khiên cho bản thân. |
| Kỹ năng | **Ghìm Mũi Giáo** | Gây sát thương và đặt **Giữ Khoảng Cách** lên mục tiêu đến hết lượt địch kế tiếp. Phẩm cao kéo dài thời hạn. |
| Kỹ năng | **Đâm Trả** | Gây sát thương. Nếu mục tiêu đang **Hở Thế**, tiêu trạng thái để gây thêm sát thương. Phẩm cao tăng sát thương cộng thêm. |
| Sức mạnh | **Thế Đón Đòn** | Vào thế đến hết lượt địch kế tiếp. Nếu **Giữ Khoảng Cách** chặn được một đòn trong thời gian này, cú **Đâm Trả** tiêu Hở Thế do đòn đó tạo ra được tăng thêm sát thương. Phẩm cao tăng phần thưởng phản đòn. |
| Sức mạnh | **Giữ Địch Ngoài Tầm** | Chọn một địch đang có ý đồ tấn công cận chiến. Đặt **Giữ Khoảng Cách** lên nó đến hết lượt địch kế tiếp. Phẩm cao kéo dài thời hạn. |

### Vũ Khí Đôi

**Mở sơ hở, khai thác ngay trong lượt rồi rút khỏi đòn trả.** Hợp với người thích xếp thứ tự lá và dồn nhiều hành động vào đúng một mục tiêu.

| Nhóm | Lá | Tác dụng |
|---|---|---|
| Trực tiếp | **Song Kích** | Gây sát thương lên một địch. |
| Trực tiếp | **Lướt Cắt** | Gây sát thương nhẹ lên một địch và tạo một ít Khiên cho bản thân. |
| Kỹ năng | **Nhử Sơ Hở** | Gây sát thương và đặt dấu **Sơ Hở** đến hết lượt. Lá Vũ Khí Đôi kế tiếp gây sát thương lên đúng mục tiêu tiêu dấu để gây thêm sát thương. |
| Kỹ năng | **Đâm Rút** | Gây sát thương. Nếu bạn đã tiêu dấu Sơ Hở trên chính mục tiêu trước khi chơi lá này trong lượt, đòn trực tiếp kế tiếp của mục tiêu gây ít sát thương hơn. |
| Sức mạnh | **Ẩn Mình** | Nếu bạn kết thúc lượt mà chưa gây thêm sát thương kể từ lúc chơi lá này, lá Vũ Khí Đôi gây sát thương đầu tiên ở lượt sau được tăng sát thương. |
| Sức mạnh | **Ra Tay Trong Chớp Mắt** | Trong hai lượt của bạn, lần đầu mỗi lượt tiêu dấu Sơ Hở, lá Vũ Khí Đôi kế tiếp đánh đúng mục tiêu đó trong cùng lượt được giảm chi phí. |

### Kiếm và Khiên

**Đón đòn bằng Khiên để mở đường phản công.** Hợp với người thích phòng thủ chủ động và đánh trả đúng kẻ vừa tấn công mình.

| Nhóm | Lá | Tác dụng |
|---|---|---|
| Trực tiếp | **Chém Tiến** | Gây sát thương lên một địch. |
| Trực tiếp | **Nâng Khiên** | Tạo lượng Khiên lớn cho bản thân. |
| Kỹ năng | **Gạt Khiên** | Tạo Khiên. Đòn trực tiếp kế tiếp nhắm vào bạn gây ít sát thương hơn. |
| Kỹ năng | **Phản Kích** | Gây sát thương. Tăng sát thương nếu chính mục tiêu này đã đánh vào Khiên của bạn trong lượt địch vừa qua. |
| Sức mạnh | **Thế Đỡ Phản** | Nếu Khiên hấp thụ trọn một đòn trực tiếp ở lượt địch kế tiếp, lá Kiếm và Khiên gây sát thương đầu tiên trong lượt của bạn sau đó được tăng sát thương. |
| Sức mạnh | **Giữ Tuyến** | Trong hai lượt địch kế tiếp, nếu bạn còn Khiên sau đòn trực tiếp đầu tiên nhận trong lượt, đòn trực tiếp kế tiếp trong cùng lượt đó gây ít sát thương hơn. |

### Trượng Phép

**Dành tài nguyên và chuẩn bị hiệu ứng cho lượt sau.** Hợp với người thích lên kế hoạch qua nhiều lượt và xen hồi phục với tấn công.

| Nhóm | Lá | Tác dụng |
|---|---|---|
| Trực tiếp | **Xung Phép** | Gây sát thương lên một địch. |
| Trực tiếp | **Hồi Quang** | Hồi HP và tạo một lượng Khiên nhỏ cho bản thân. |
| Kỹ năng | **Dấu Hẹn** | Gây sát thương và đặt dấu đến hết lượt sau của bạn. Khi dùng Trượng Phép đánh lại đúng mục tiêu trong lượt sau, tiêu dấu để gây thêm sát thương. |
| Kỹ năng | **Tĩnh Tâm** | Tạo Khiên. Giảm chi phí lá Trượng Phép đầu tiên chơi ở lượt sau của bạn. |
| Sức mạnh | **Tụ Lực** | Nếu kết thúc lượt với đủ lượng tài nguyên hành động chưa dùng, tăng chỉ số trực tiếp của lá Trượng Phép đầu tiên ở lượt sau. |
| Sức mạnh | **Nghi Thức Bảo Hộ** | Trong hai lượt của bạn, nếu đã chơi một lá Trượng Phép hồi HP, lá Trượng Phép gây sát thương đầu tiên chơi sau đó trong cùng lượt được tăng sát thương. |

### Rìu

**Canh HP của cả hai bên để đánh liều hoặc kết liễu.** Hợp với người thích chấp nhận rủi ro, dồn ép địch thấp máu và hồi sức khi hạ mục tiêu.

| Nhóm | Lá | Tác dụng |
|---|---|---|
| Trực tiếp | **Bổ Dọc** | Gây sát thương lớn lên một địch. |
| Trực tiếp | **Vung Rìu** | Gây sát thương vừa lên tất cả địch đang giao tranh. |
| Kỹ năng | **Kết Liễu** | Gây sát thương. Tăng sát thương nếu HP của mục tiêu đã dưới ngưỡng trước khi trúng đòn. |
| Kỹ năng | **Cướp Sức** | Gây sát thương. Nếu chính lá này hạ mục tiêu, hồi HP cho bản thân. |
| Sức mạnh | **Cuồng Chiến** | Trong hai lượt của bạn, khi HP bản thân dưới ngưỡng, các lá Rìu gây thêm sát thương và bạn chịu thêm sát thương trực tiếp từ địch. |
| Sức mạnh | **Dư Chấn Chiến Thắng** | Nếu hạ một địch bằng Rìu trong trận này, lá Rìu gây sát thương đầu tiên ở trận kế tiếp trong cùng lần công thành được tăng sát thương. |

### Búa Chiến và Chùy

**Phá Khiên rồi đánh vào khoảng trống vừa mở.** Hợp với người thích tính thứ tự đòn để hạ mục tiêu có phòng ngự dày.

| Nhóm | Lá | Tác dụng |
|---|---|---|
| Trực tiếp | **Nện Xuống** | Gây sát thương lớn lên một địch. |
| Trực tiếp | **Quét Búa** | Gây sát thương vừa lên tất cả địch đang giao tranh. |
| Kỹ năng | **Đập Vỡ** | Gây sát thương. Nếu mục tiêu có Khiên, phá thêm một phần Khiên trước khi áp sát thương. |
| Kỹ năng | **Nện Tiếp** | Gây sát thương. Nếu Khiên của mục tiêu đã bị phá sạch trong lượt này, tăng sát thương đòn. |
| Sức mạnh | **Vết Rạn** | Đặt debuff lên một địch trong hai lượt của bạn. Lần kế tiếp đòn của bạn đánh Khiên của nó về 0, đòn trực tiếp tiếp theo lên nó được tăng sát thương. |
| Sức mạnh | **Dồn Trọng Lượng** | Nếu kết thúc lượt mà chưa gây sát thương lên địch, lá Búa Chiến / Chùy gây sát thương đầu tiên ở lượt sau được tăng sát thương. |

## Thẻ Nguyên tố

**Lửa cháy và lan, Nước hồi sinh lực, Gió đổi nhịp rút bài, Đất dựng và giữ Khiên.** Phẩm thường cho một tác động nhẹ trong một nhịp. Phẩm cao mới mở buff hoặc debuff kéo dài nhiều lượt.

Cảm hứng từ hình khối và chuyển động trong *Timaeus* của Plato, cùng tính ẩm dễ đổi hình và tính khô dễ giữ hình của Aristotle, được chuyển thành bốn cơ chế combat dưới đây. [Timaeus của Plato](https://www.gutenberg.org/files/1572/1572-h/1572-h.htm#link2H_4_0008) và [On Generation and Corruption của Aristotle, Quyển II](https://classics.mit.edu/Aristotle/gener_corr.2.ii.html)

| Nguyên tố | Lá phẩm thường | Lá phẩm cao |
|---|---|---|
| **Lửa — Cháy và lan** | **Tàn Lửa.** Đòn được cường hóa gây thêm một ít sát thương. | **Than Truyền.** Đòn gieo một đốm than lên địch trong vài lượt. Mỗi lượt, lần đầu bạn đánh trúng nó, than bùng lên gây thêm sát thương. Nếu chính cú bùng đó hạ mục tiêu, đốm than truyền sang một địch khác với thời hạn còn lại. |
| **Nước — Thấm và hồi sinh lực** | **Mạch Nguồn.** Hồi một ít HP. Khi gắn vào đòn, hồi HP sau khi đòn được giải quyết. | **Mạch Ngầm.** Trong vài lượt, đầu mỗi lượt của bạn, hồi lại **một phần HP đã mất trong lượt địch vừa qua**, có giới hạn mỗi lần. |
| **Gió — Luân chuyển** | **Hơi Gió.** Nhìn lá trên cùng của chồng rút. Giữ nó ở đó hoặc đưa xuống đáy. | **Gió Hồi.** Trong vài lượt, trước khi bỏ bài cuối lượt, bạn có thể chọn một lá vũ khí chưa dùng để đặt lên đầu chồng rút. Lá đó chiếm một lượt rút bình thường ở lượt sau. |
| **Đất — Giữ nền** | **Vỏ Đá.** Tạo một ít Khiên. Khi gắn vào đòn, nhận Khiên sau khi đòn được giải quyết. | **Nền Đá.** Trong vài lượt, khi Khiên sắp hết hạn, giữ lại một phần sang lượt sau, có giới hạn. Khiên đã bị địch đánh vỡ thì hết. |

### Dùng riêng và gắn đòn

**Dùng riêng** để kích hoạt lá hoặc đặt buff chờ cho đòn Đánh thường kế tiếp trong cùng lượt khi hiệu ứng cần đòn đánh. **Gắn vào đòn** để đổi nguyên tố của đòn và áp hiệu ứng gắn đòn. Cả hai cách đều góp điểm vào thanh nguyên tố tương ứng. Địa vực có thể giúp nguyên tố của vùng tích nhanh hơn.

- **Tuyệt kỹ.** Chồng khớp công thức cụ thể tạo Tuyệt kỹ. Điều kiện loại lá, số lá và vai trò của thanh Nguyên tố trong từng công thức sẽ thiết kế sau.
- **Tiết Chế.** Gắn hệ đối nghịch vào đòn có thể giảm thanh khi thanh còn dưới ngưỡng đầy. Hai cặp là **Lửa ↔ Nước** và **Gió ↔ Đất**. Ngưỡng đầy và lượng tăng giảm sẽ thiết kế sau.
- **Quá tải.** Thanh vừa đầy thì Quá tải kích hoạt ngay, kể cả giữa lượt, và duy trì đến hết cuộc công thành. Giữ Quá tải khi chuyển trận trong cùng thành. Nếu thanh đầy đúng lúc hạ quái cuối cùng và hoàn tất công thành, người chơi không chịu hậu quả. Hậu quả cụ thể và tương tác với bài sẽ đặc tả sau. Khả năng nạp lại Thủy Tổ khi Quá tải chờ playtest.

Giáo có thể dùng **Gió Hồi** để giữ **Đâm Trả** cho lượt sau khi đã chặn đòn. Kiếm và Khiên có thể dùng **Nền Đá** để dành Khiên dư cho lượt kế tiếp.

Trong chồng sai công thức Tuyệt kỹ, lá Nguyên tố kích hoạt ngay đầu chuỗi và dẫn hiệu ứng theo các chiêu sau. Các chiêu vũ khí giữ thứ tự tương đối theo lúc đặt lá. Ví dụ, VK1 → Tàn Lửa → VK2 giải quyết Tàn Lửa → VK1 → VK2. Số lần áp hiệu ứng và xử lý nhiều lá Nguyên tố trong cùng chồng sẽ đặc tả sau. [GDD/FDD về Tuyệt kỹ và Nguyên tố](Ashborne-GDD-va-FDD.md#05-fdd-nguyên-tố)

## Thủy Tổ

**Tên gọi chốt ngày 01/12/2026:** đổi tên nhóm/hệ thống trước đây gọi là “Ấn Thú” thành **Thủy Tổ**. Sinh vật được gọi là Thủy Tổ; vật mang quyền năng dùng trong bộ bài gọi là **thẻ Thủy Tổ**, bộ mang theo gọi là **bộ thẻ Thủy Tổ**. Việc đổi tên không tự biến mọi sinh vật hoặc mọi nhánh hậu duệ thành Thủy Tổ, không đổi cơ chế mượn quyền năng thành triệu hồi nguyên cá thể. Các nhãn trong art đã xuất và code được xử lý khi có bước chỉnh tương ứng; tên tệp, ID và mã nguồn chưa được đổi trong task nội dung này.

### Định hướng thiết kế lại — 01/12/2026

**Đã chốt trong task Art Sinh Vật p2:** chuẩn bị thiết kế lại dàn Thủy Tổ; **không bắt buộc đủ 54**, có thể nhiều hơn hoặc ít hơn. Dùng D&D cùng các nhánh/setting được xác định rõ và toàn bộ Kamen Rider Heisei làm kho tham khảo về sinh vật, nguồn gốc, tập tính, quyền năng và câu chuyện. Kết quả cần có bản sắc Ashborne, đồng thời có cơ sở phát triển nhiều nhánh từ một nền thiết kế bằng cách kết hợp chất liệu khác.

**Trạng thái hiện tại — 07/12/2026:** đã chốt nền nội dung **40 dòng Thủy Tổ chính**. Trong đó, 28 dòng ban đầu thuộc tám hướng: hướng 1 gồm Tàng Âm, Dụ Ca, Trầm Hống; hướng 2 gồm Phệ Thiết, Tàn Tức, Hư Hài, Vô Lệnh; hướng 3 gồm Tịch Tủy, Hoàn Hài; hướng 4 gồm Bách Tướng, Vạn Bì, Nghịch Cốt, Hợp Tướng; hướng 5 gồm Cổ Căn, Sơn Cốt, Uyên Mẫu, Lôi Thai; hướng 6 gồm Độ Uyên, Thế Ách, Hàm Tàng; hướng 7 gồm Lưỡng Quang, Nguyệt Hành, Trấn Triều; hướng 8 gồm Song Mạch, Xích Tủy, Dị Tâm, Ly Thai, Túc Linh. Tám dòng tầng 3 đã chốt gồm Chân Khuôn, Dịch Thai (Tố Thể), Trì Tức, Hoán Kỳ (Luân Tức), Cộng Chủ, Chấp Khế (Liên Mệnh), Chiết Mạch, Hoán Hưởng (Ứng Nguyên). Bốn dòng tầng 2 đã chốt gồm Sơ Phôi, Trường Tức (Huyền Thai), Ngự Liên, Phân Giới (Giao Nguyên). Phạm vi duyệt là tên, bản chất/nguồn gốc, quyền năng và giới hạn, lịch sử cùng hiện trạng đã trình bày; riêng ba dòng hướng 6 chốt tên, cơ chế/giới hạn và mầm lịch sử, chưa chốt hồ sơ nguồn gốc đầy đủ, kết cục hoặc hiện trạng. Các chi tiết đã ghi rõ còn mở tiếp tục chưa chốt. Đã chốt thêm 37 loài tầng 5 cùng tám quan hệ hỗ trợ cư dân theo hồ sơ tương ứng; các loài bổ sung, hình thể chi tiết, phân bố bản đồ và hiệu ứng thẻ định lượng vẫn cần thiết kế riêng. **40 dòng chính tương ứng 40 cá thể đầu nguồn, không phải tổng số loài hoặc số cá thể Quái Cổ trong thế giới.** Tám hướng ban đầu là cách nhóm thiết kế, không phải tám chủng chung phả hệ. Số lượng vẫn mở theo quyết định trước, không coi lần xác nhận này là giới hạn vĩnh viễn ở 40.

**Nền phả hệ làm rõ ngày 05/12/2026:** **tầng 1 là năm nguồn sức mạnh cổ đại** Thế giới, Linh giới, Âm giới, nối Thế–Linh và nối Thế–Âm, cùng một cụm gốc; mỗi nguồn có một hình thái riêng để hiện thân khi cần. Cộng hưởng giữa các nguồn trong quá trình hình thành vũ trụ tạo **hai nhánh tầng 2**, bắt đầu có sinh vật thực sự, ít loài và ít cá thể từng loài. **Từ tầng 3 trở đi là cơ chế sinh học–huyền học kết hợp. Mỗi nhánh là một cụm sinh vật có sức mạnh tương hợp, không bài trừ/xung khắc nhau.** 28 dòng đã chốt giữ riêng với số nguồn/nhánh và đang cần đối chiếu vị trí. Tên chung toàn hệ đã chốt ngày 06/12/2026 là **Eldrimor**; xem quyết định tên bên dưới.

**Mở các tầng trên — 06/12/2026:** người dùng đã chốt tám dòng tầng 3 trong bốn nhánh Tố Thể, Luân Tức, Liên Mệnh, Ứng Nguyên, nâng tổng từ 28 lên **36 dòng**. Phạm vi gồm tên, bản chất/nguồn gốc, quyền năng và giới hạn, lịch sử cổ và hiện trạng; tám cá thể đầu nguồn tầng 3 đều đang tự do. Các chi tiết ghi còn mở tiếp tục chưa chốt. Sau đó người dùng chốt thêm bốn dòng tầng 2: Sơ Phôi, Trường Tức (Huyền Thai), Ngự Liên, Phân Giới (Giao Nguyên), nâng tổng thành **40 dòng = 28 + 8 + 4**. Chốt tên, bản chất/nguồn gốc, quyền năng và giới hạn, lịch sử cổ và hiện trạng: Sơ Phôi/Phân Giới tự do, Trường Tức ngủ tự nhiên, Ngự Liên bị phong ấn. Các phần còn mở được giữ nguyên. Giữ nền sức mạnh chung và nguồn gốc loài đa dạng; không ép các dòng mới thành tổ tiên trực tiếp của toàn bộ dàn cũ.

**Quyết định về bộ cũ — 02/12/2026:** toàn bộ tài liệu/nội dung thuộc dàn Ấn Thú trước đợt làm lại, kể cả nơi đã đổi thuật ngữ thành Thủy Tổ, chỉ được dùng làm tham khảo. Không tự đưa danh mục, tên, lore/phả hệ, hiệu ứng thẻ, chỉ số, phân bố, tạo hình hoặc art của bộ cũ vào game. Một nội dung cũ chỉ có thể trở lại nếu được lựa chọn, thiết kế lại và chốt rõ trong dàn mới. Các quyết định thế giới/gameplay độc lập với dàn cũ không tự bị hủy; những liên kết với cá thể cũ phải được rà lại. Quyết định này cập nhật hiệu lực thiết kế, không xóa tệp hay tự sửa code đang hoạt động.

- Số lượng sẽ hình thành từ các thiết kế đáng giữ. Không phân suất theo mùa Rider, nhóm D&D, nguyên tố hoặc hạng bài để lấp đủ ô.
- Cấu trúc cũ bốn chất × 13 hạng + hai Joker không còn là khuôn ép số lượng của bộ mới. Cách dùng chất, hạng, Joker và combo poker cần được rà khi có cấu trúc bộ mới; chưa tự chọn phương án thay thế hoặc thay luật runtime. Bốn nguyên tố của game tiếp tục theo GDD.
- Phân biệt **kết hợp chất liệu khi sáng tạo** với **lai giống/cộng sinh/hợp nhất thực sự trong lore**. Việc kết hợp ý tưởng được dùng để khảo sát; quy luật phả hệ mới phải được thảo luận trước khi áp dụng.
- Mỗi ứng viên cần có cơ thể, cách sống, quyền năng, giới hạn và vai trò lịch sử liên kết với nhau. Không bắt mọi loài đều có trí tuệ như người, có bi kịch hoặc có cùng một nguồn gốc.
- Giữ quy luật thủy tổ–hậu duệ và hai nguồn sức mạnh đã chốt trong [khung Tam Giới](Ashborne-Khung-Tam-Gioi-Da-Chot-2026-11-27.md), trừ phần số lượng 54 đã được mở. Mỗi nhánh hậu duệ không tự thành một Ấn mới; nếu đề xuất một thủy tổ độc lập, phải giải thích sự độc lập đó.
- Giữ đầy đủ tiêu chí phác tĩnh cho Dex, gameplay và khả năng đặt hình lên card tại [đặc tả art §23.8](Ashborne-Dac-Ta-Art-Ingame.md#238-bản-phác-phục-vụ-dex-và-gameplay--30112026). Trước khi phác, phải đối chiếu nguồn, nhận diện, dấu hiện diện và tập tính, rồi thống nhất nội dung với người dùng theo §23.10.
- Art, danh mục hậu duệ và các đoạn truyện gắn với bộ Ấn Thú cũ chỉ còn là tài nguyên tham khảo theo quyết định 02/12/2026; trạng thái duyệt lịch sử không còn là phép đưa chúng vào game. Không tự xóa tệp hoặc sửa code. Số 54 và ánh xạ thẻ cũ không được dùng để ép số lượng bộ mới.

**Hậu duệ hiện đại — 07/12/2026:** người dùng xác nhận “Ok chốt mấy cái đã bàn bên trên nha”, duyệt **37 loài hậu duệ tầng 5**, gồm 33 loài thuộc tám nhánh ban đầu và bốn đường hậu duệ riêng từ các dòng tầng 2–3. Chốt tên loài, quan hệ quy dòng, cơ chế còn giữ/phần mất đi, đời sống, truyền đời, mức gặp và giới hạn; đồng thời chốt tám quan hệ cùng sống với cư dân cho Ủ Than, Gặm Rỉ, Đáp Hiệu, Niêm Nang, Thính Thổ, Thính Lôi, Vá Mạch, Canh Giấc. Hồ sơ ở mục tầng 5 ghi cơ chế còn giữ, phần mất đi, đời sống, truyền đời và giới hạn. Đây là loài hậu duệ, không phải 37 Thủy Tổ mới; tổng đã chốt tiếp tục là **40 dòng Thủy Tổ**. Chưa tạo art, gán bản đồ/cõi cố định hoặc đổi code/thẻ.

### Mở rộng loài trong từng dòng và duyệt Tàng Âm loài 1 — 07/12/2026

**Yêu cầu mới của người dùng:** mỗi dòng có danh sách loài riêng và được xét số lượng độc lập. Mục tiêu là làm phong phú hệ Quái Cổ bằng các loài khác nhau thực chất, không dùng chung một bộ loài cho nhiều dòng. Hướng ban đầu là hai loài/dòng ở tầng 2–3, hai đến ba loài ở tầng 4–5; người dùng sau đó cho phép **chỉ một loài ở bất kỳ dòng nào khó tạo thêm loài khác biệt**. Vì vậy không dùng số hai hoặc ba làm chỉ tiêu bắt buộc. Số lượng cụ thể và tên loài mới đang được đề xuất, chưa được duyệt. Các loài bổ sung không tự trở thành dòng hoặc cá thể Thủy Tổ mới; tiếp tục phân biệt tầng gốc của dòng với các loài hậu duệ hiện đại ở tầng 5. Danh mục 37 loài tầng 5 đã duyệt giữ nguyên trong khi thảo luận mở rộng.

**Làm rõ tạo hình các loài cùng dòng — 07/12/2026:** người dùng xác định các loài chỉ cần cùng nền năng lực; cùng năng lực không bắt buộc cùng cách biểu hiện. Mỗi loài được phát triển hình thể, cấu tạo, cơ quan vận hành, chất liệu, màu và biểu hiện năng lực riêng; không áp đặt một dấu hiệu giải phẫu hoặc mô-típ thị giác chung chỉ để chứng minh cùng dòng. Quan hệ dòng và các cơ chế/giới hạn đã chốt tiếp tục theo hồ sơ tương ứng; quyền năng giống nhau không tự buộc các cơ thể phải giống nhau. Yêu cầu chung về style Ashborne tiếp tục có hiệu lực.

**Áp dụng ngay cho Vọng Nang:** rút yêu cầu lặp lại phiến ngà xếp lớp và màng đỏ trầm quanh cổ–ngực của Tàng Âm loài 1. Hai đặc điểm đó thuộc tạo hình loài 1 đã duyệt, không phải bộ nhận diện bắt buộc của dòng Tàng Âm. Lượt làm rõ về cùng năng lực chưa duyệt một bản phác loài 2.

**Chốt hướng hình tượng loài 2 — 07/12/2026:** sau khi được làm rõ đây là hướng lưỡng cư gần một loài cóc cổ, với thân bè sát đất, đầu rộng, cổ ngắn, da trần dày và bốn chân chịu lực, người dùng xác nhận “nghe cũng ổn á. chốt nha” và yêu cầu xem hình. Chốt nền hình tượng này để phác thử loài 2 của dòng Tàng Âm. Cơ quan và biểu hiện lưu âm được thiết kế riêng; không lặp bộ phiến ngà–màng đỏ của loài 1. Tên Vọng Nang tiếp tục là tên đề xuất; cơ quan chi tiết, màu và ảnh phác cuối cùng chờ xem và duyệt, không coi việc chốt hướng bằng lời là duyệt ảnh chưa được tạo.

**Duyệt tạo hình Tàng Âm loài 1:** người dùng xác nhận “Loài 1 của dòng tàng âm có vẻ ổn á, chốt v nha.” Chốt ảnh phác toàn thân đã xem: sinh vật dạng chim cổ, lông xanh than/xám khói, cổ cong và các phiến ngà lớn ở cổ–ngực hé mô đỏ trầm, hai cánh và hai chân. Đây là tạo hình của loài 1 trong dòng Tàng Âm, không áp lên mọi loài trong dòng. Tên riêng của loài đang được đề xuất; chưa được chốt cùng ảnh. Quyền năng Lưu Thanh và giới hạn đã duyệt của dòng giữ nguyên; không suy thêm năng lực hoặc thông số từ hình.

- [Ảnh phác được duyệt](art/concept/tang-am/tang-am-loai-01-art.png).
- [Metadata và phạm vi duyệt](art/concept/tang-am/manifest.json).
- Phạm vi duyệt là **một ảnh phác tĩnh toàn thân**, chưa gồm trang hồ sơ Dex, cảnh sinh hoạt/dấu hiện diện, sprite, animation hoặc kiểm chứng runtime.

### Kho Heisei — bản đồ nghiên cứu ban đầu

Đã đối chiếu nguồn chính thức của Toei cho các nhóm chính dưới đây. Cột “hướng khảo sát” là diễn giải phục vụ thiết kế, không phải mô tả đầy đủ nguyên tác. Phạm vi nền gồm 20 series chính Kuuga–Zi-O; phim điện ảnh, ngoại truyện, bản thế giới khác và các tác phẩm độc lập như Amazons cần ghi riêng nguồn/canon khi bổ sung. Bảng này chưa phải kiểm kê mọi cá thể, mọi phim hoặc mọi thiết kế quái Heisei.

| Series | Nhóm hoặc dạng tồn tại cần khảo sát | Hướng khảo sát cho Ashborne | Nguồn chính thức |
| --- | --- | --- | --- |
| Kuuga | Grongi | Xã hội cổ, thứ bậc và tập tục đối nghịch cư dân. Không sao chép trò săn hay hệ biểu trưng. | [Toei](https://www.kamen-rider-official.com/columns/wiki/1427/) |
| Agito | Unknown | Các thực thể bí ẩn và quan hệ với sự thức tỉnh sức mạnh. Cần đọc sâu từng loại trước khi gán nguồn gốc. | [Toei](https://www.kamen-rider-official.com/series/agito/) |
| Ryuki | Mirror Monsters, cá thể khế ước | Sinh thái săn mồi, quan hệ trao quyền năng và nghĩa vụ hai phía. | [Toei](https://www.kamen-rider-official.com/columns/wiki/1493/) |
| 555/Faiz | Orphnoch | Biến đổi sau cái chết, bản ngã và quan hệ với người còn sống. | [Toei](https://www.kamen-rider-official.com/columns/wiki/1534/) |
| Blade | Undead | Tương quan loài–cá thể đại diện và hậu quả của phong ấn. Không kế thừa nguyên bộ thẻ hoặc Battle Fight. | [Toei](https://www.kamen-rider-official.com/dictionaries/keywords_search?search_dictionaries_form%5Bkeyword_for_title%5D=%E3%83%90%E3%83%88%E3%83%AB%E3%83%95%E3%82%A1%E3%82%A4%E3%83%88&utf8=%E2%9C%93) |
| Hibiki | Makamou | Quái vật gắn với biến động tự nhiên, sinh trưởng và môi trường. | [Toei](https://www.kamen-rider-official.com/dictionaries/keywords_for_exact_title_search?search_dictionaries_form%5Bkeyword_for_exact_title%5D=%E9%AD%94%E5%8C%96%E9%AD%8D&utf8=%E2%9C%93) |
| Kabuto | Worm | Lột xác, ngụy trang và bản ngã khi sao chép ký ức. Cần tách Native khi đọc sâu. | [Toei](https://www.kamen-rider-official.com/zukan/phantoms/1081) |
| Den-O | Imagin | Dạng tinh thần, hình hài gắn với hình dung và quan hệ với vật chủ. | [Toei](https://www.kamen-rider-official.com/series/den-o/) |
| Kiva | Fangire và các ma tộc liên quan | Nhu cầu sinh lực, chung sống, xung đột và lịch sử giữa các chủng. | [Toei](https://www.kamen-rider-official.com/columns/wiki/1700/) |
| Decade | Các nhóm trong những thế giới khác | Đối chiếu khác biệt theo thế giới; tránh đếm nhóm tái xuất thành chủng mới. | [Toei](https://www.kamen-rider-official.com/columns/wiki/1719/) |
| W | Dopants | Quyền năng được trao qua vật mang và sự biến đổi của người dùng; không coi đây là một loài sinh học đồng nhất. | [Toei](https://www.kamen-rider-official.com/series/double/) |
| OOO | Greeed, Yummy | Sự thiếu hụt, khát vọng và sinh mệnh được tạo thành. | [Toei](https://www.kamen-rider-official.com/columns/wiki/1271/) |
| Fourze | Zodiarts | Hình tượng thiên thể và quá trình biến đổi; tách biểu tượng với sinh học. | [Toei](https://www.kamen-rider-official.com/series/fourze/) |
| Wizard | Phantoms | Quan hệ giữa trạng thái tinh thần và sự xuất hiện sinh vật. | [Toei](https://www.kamen-rider-official.com/series/wizard/) |
| Gaim | Inves, Overlords | Môi trường khác cõi và sinh vật bị biến đổi; không nhập Helheim làm một cõi Ashborne. | [Toei](https://www.kamen-rider-official.com/dictionaries/works_search?search_dictionaries_form%5Bicon%5D=5&search_dictionaries_form%5Bkamen_rider_id%5D=15&utf8=%E2%9C%93) |
| Drive | Roidmudes | Sinh mệnh nhân tạo, sao chép và tự hình thành bản sắc. | [Toei](https://www.kamen-rider-official.com/columns/wiki/1752/) |
| Ghost | Gamma | Những dạng tồn tại khó quan sát và quan hệ giữa các thế giới. Chưa đồng nhất với vong linh Ashborne. | [Toei](https://www.kamen-rider-official.com/series/ghost/) |
| Ex-Aid | Bugsters | Sự tồn tại phụ thuộc vật chủ, phát triển và tách ra; không mang nguyên mỹ thuật game số vào Ashborne. | [Toei](https://www.kamen-rider-official.com/series/ex-aid/) |
| Build | Smash; Blood Tribe là nhóm cần đọc riêng | Biến đổi cưỡng ép, thí nghiệm và quyền kiểm soát cơ thể; phân biệt dạng biến đổi với chủng tồn tại độc lập. | [Toei](https://www.kamen-rider-official.com/zukan/phantoms/mode/categories?phantom%5Bkamen_rider_id%5D=19) |
| Zi-O | Another Riders | Quyền năng bị tái tạo thành một dạng khác; không mặc định mỗi dạng là một chủng sinh vật. | [Toei](https://www.kamen-rider-official.com/series/zi-o/) |

### Kho D&D và cách đối chiếu

Nguồn nền: [Creature Types](https://www.dndbeyond.com/sources/dnd/br-2024/how-to-use-a-monster), [Creature Stat Blocks](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks), [SRD 5.2.1 và hướng dẫn cấp phép](https://www.dndbeyond.com/srd). Các nhóm D&D để bảo đảm độ phủ khảo sát gồm Aberration, Beast, Celestial, Construct, Dragon, Elemental, Fey, Fiend, Giant, Humanoid, Monstrosity, Ooze, Plant và Undead. Đây là phân loại tham khảo, không tự trở thành phân loại Ashborne.

Mỗi mục nghiên cứu phải ghi **loài/cá thể cụ thể, setting, phiên bản, nguồn và mức đã kiểm chứng**. Không suy lore từ stat block, gộp các setting hoặc coi mọi tài liệu fantasy liên quan là cùng canon D&D. Các nguồn ngoài D&D phải mang nhãn hệ riêng. Nếu chưa đọc được nguồn phù hợp thì để trạng thái cần tra cứu.

Khi chọn loài để dựng nội dung phác, đọc hình thể, tập tính, sinh cảnh, năng lực và giới hạn theo nguồn cụ thể; xem trực tiếp minh họa phù hợp trước khi thiết kế hình. Đối chiếu riêng với Ashborne và đánh dấu khác biệt. Không nhập nguyên nguồn gốc thần linh, hệ đạo đức, hệ cõi hoặc phả hệ hình người từ nguồn tham khảo.

Về tính độc lập: tách ý tưởng khái quát khỏi tên, ngoại hình, biểu trưng và tình tiết đặc trưng; thiết kế lại cơ chế cùng hệ quả để chúng thuộc về thế giới này. Không có tỷ lệ biến tấu bảo đảm pháp lý. Nếu sử dụng trực tiếp nội dung SRD, phải kiểm tra phạm vi giấy phép và ghi công; không suy giấy phép SRD bao phủ mọi lore hoặc tranh D&D. [WIPO về ý tưởng và cách thể hiện](https://www.wipo.int/en/web/copyright/protection).

### Tám hướng nghiên cứu và trạng thái triển khai

Đây là tám hướng để lọc chất liệu, không phải tám chủng. Các nhãn nhóm dưới đây là tên làm việc, chưa là tên sinh vật; trạng thái chốt các dòng cụ thể được ghi theo từng hàng và hồ sơ.

| Hướng thử | Chất liệu để đọc sâu | Cơ chế/câu chuyện đề xuất riêng | Khả năng mở nhánh để thảo luận |
| --- | --- | --- | --- |
| Vọng Thanh — tên làm việc cho hướng 1 | Raven/Harpy/Shrieker; Worm | Ba cơ chế riêng: lưu âm đã nghe, dẫn dụ bằng thanh điệu và phát rung tác động vật chất. | Đã chốt nền nội dung ba dòng: Tàng Âm, Dụ Ca, Trầm Hống. Không mặc định cùng huyết thống, hình chim hoặc khả năng giữ linh hồn trong tiếng. |
| Khuyết Thể — tên làm việc cho hướng 2 | Rust Monster/Elemental/Animated Armor; Greeed/Orphnoch/Gamma/Roidmude | Sinh mệnh thiếu một thành phần hoặc điều kiện thiết yếu trong cách cơ thể vận hành; nguồn gốc và lịch sử cổ xoay quanh giới hạn ấy. | Đã chốt nội dung bốn dòng: Phệ Thiết, Tàn Tức, Hư Hài, Vô Lệnh; lần lượt cần vật chất dựng thân, mồi khởi động, khuôn giữ hình và lệnh phát động. |
| Quy Sinh — tên làm việc cho hướng 3 | Troll/Mummy Lord; Orphnoch/Phoenix Phantom | Phân biệt cơ thể còn sống trong kỳ ngủ bảo tồn với cá thể dựng lại thân đã chết khi tới kỳ phù hợp. | Đã chốt nền nội dung hai dòng: Tịch Tủy, Hoàn Hài. Trở lại của một cá thể khác sinh sản ra hậu duệ; không trao bất tử hoặc quyền hồi sinh cho mọi loài. |
| Thiên Diện — tên làm việc cho hướng 4 | Dạng biến hình và tái tạo trong D&D; Worm/Roidmude/Dopant/Smash | Học và thay đổi chính cơ thể, với giới hạn khác nhau về diện mạo, bề mặt, cấu trúc và chức năng. | Đã chốt nội dung bốn dòng: Bách Tướng, Vạn Bì, Nghịch Cốt, Hợp Tướng. Không mặc định sao chép ký ức hoặc quan hệ phả hệ với các loài tham khảo. |
| Cộng Mạch — tên đề xuất cho hướng 5 | Plant/Ooze/Elemental; Makamou/Inves | Sinh vật tác động qua lại với cấu trúc hoặc chu trình của nơi sống. Không mặc định mọi loài bảo vệ môi trường hoặc có trí tuệ tập thể. | Các ứng viên có thể độc lập về cơ thể và cơ chế; xem phần thảo luận dưới đây. |
| Khế Chủ — tên làm việc cho hướng 6 | Unicorn/Couatl/Spectator; Mirror Monsters/Imagin | Sinh vật tự cam kết một việc nằm trong quyền năng của dòng; đối tác nhận lợi ích và gánh nghĩa vụ cụ thể. | Đã chốt nền thiết kế ba dòng: Độ Uyên (dẫn qua), Thế Ách (nhận thương tích), Hàm Tàng (giữ vật gửi). Hồ sơ còn cần phát triển; chưa bổ sung luật khế ước chung hoặc chi phí gameplay. |
| Thiên Kỳ — tên làm việc cho hướng 7 | Darkmantle/Werewolf/Water Elemental; Zodiarts | Các chu kỳ ngày–đêm, pha trăng và thủy triều điều chỉnh cách cơ thể vận hành; sinh vật khai thác nhịp ấy bằng quyền năng hữu hạn. | Đã chốt nền nội dung ba dòng: Lưỡng Quang, Nguyệt Hành, Trấn Triều. Không tạo/chỉnh thiên thể, sao chép hình sao hoặc chốt lịch thiên văn của Ashborne. |
| Tá Mệnh — tên làm việc cho hướng 8 | Sinh vật gắn với vật chủ; nguồn D&D và Rider ghi theo từng dòng | Sống nhờ một đối tác nhưng có mục tiêu sinh tồn riêng; việc tách chúng có hậu quả cho cả hai. | Đã chốt nội dung năm dòng: Song Mạch, Xích Tủy, Dị Tâm, Ly Thai, Túc Linh. |

Mỗi hướng có thể cho ra không có ứng viên, một thủy tổ hoặc nhiều dòng riêng nếu có đủ khác biệt. Không bắt buộc dùng đủ tám hướng hoặc buộc mỗi ứng viên kết hợp đúng một nguồn D&D với một nguồn Rider. Thú thường và loài có cơ chế đơn giản vẫn có thể đáng giữ.

**Độ phủ sau lần duyệt ngày 05/12/2026:** cả tám hướng đã có các dòng được chốt nền nội dung, tổng cộng **28 dòng Thủy Tổ chính**. Số dòng theo thứ tự hướng 1–8 là **3 + 4 + 2 + 4 + 4 + 3 + 3 + 5 = 28**. Các nhãn nhóm vẫn là tên làm việc; không tự ép các hướng có số dòng bằng nhau hoặc cùng huyết thống. Những nhánh hậu duệ có thể nghiên cứu trong hồ sơ chưa là loài đã duyệt và không được cộng vào số Thủy Tổ. Số lượng bộ mới tiếp tục mở, không là danh mục cuối đóng ở 28.

### Nền phả hệ: năm nguồn cổ đại và các tầng sinh vật — 05/12/2026

**Làm rõ đã chốt của người dùng:** tầng 1 gồm **năm loại sức mạnh cổ đại**, mỗi loại có **một hình thái riêng để hiện thân khi cần**. Trong quá trình hình thành vũ trụ, các sức mạnh giao thoa/cộng hưởng, tạo ra sinh vật thuộc **hai nhánh ở tầng 2**. Tầng 2 bắt đầu có **sinh vật thực sự**, ít loài và ít cá thể trong từng loài. **Từ tầng 3 trở đi**, các sinh vật được sinh ra theo cơ chế **vừa sinh học vừa huyền học**.

**Mỗi nút/nhánh trong cây đại diện cho một cụm sinh vật, không phải một sinh vật hoặc một loài cụ thể. Tiêu chí gom cùng cụm là các sức mạnh không bài trừ/xung khắc nhau.** Ngoại lệ về bản chất là nút gốc tầng 1: đây là cụm năm nguồn quyền năng có hiện thân, chưa thuộc tầng sinh vật thực sự như tầng 2.

Cập nhật này thay cách mô tả tầng 1 như năm sinh vật có thân xác thông thường. Không quay về một cá thể duy nhất ở gốc, không tách năm nguồn thành năm nhánh gốc và không dùng hai nhánh tầng 2 để đếm thành hai sinh vật/hai loài.

#### Tầng 1 — cụm gốc năm nguồn quyền năng

| Ký hiệu tạm | Nguồn sức mạnh | Hình thái hiện thân |
| --- | --- | --- |
| **TG** | Sức mạnh Thế giới | Có một hình thái riêng, hiện thân khi cần; chưa chốt tạo hình cụ thể. |
| **LG** | Sức mạnh Linh giới | Có một hình thái riêng, hiện thân khi cần; chưa chốt tạo hình cụ thể. |
| **AG** | Sức mạnh Âm giới | Có một hình thái riêng, hiện thân khi cần; chưa chốt tạo hình cụ thể. |
| **TG–LG** | Sức mạnh nối Thế giới và Linh giới | Có một hình thái riêng; giữ vai trò sức mạnh nối/thông đạo hai cõi. |
| **TG–AG** | Sức mạnh nối Thế giới và Âm giới | Có một hình thái riêng; giữ vai trò sức mạnh nối/thông đạo hai cõi. |

Cả năm nằm trong **một cụm/nhánh gốc ở tầng 1**, không tính là năm loài sinh vật sinh học. Hai nguồn nối cõi cùng nằm ở tầng gốc với ba nguồn cõi; không tự vẽ thành con phát sinh của ba nguồn kia. Chưa thêm nguồn nối Linh giới–Âm giới hoặc một quyền năng thứ sáu đứng trên cả năm.

Chốt sự tồn tại của hình thái hiện thân riêng cho từng nguồn không đồng nghĩa đã chốt thiết kế hình, cơ quan, thân xác sinh học, nhiều bản sao hoặc bất tử. Tên nguồn và ký hiệu không phải tên loài, tên cá thể, tên thẻ hay thứ hạng sức chiến đấu. Bộ bốn nguyên tố của game vẫn theo quyết định riêng, không bị thay bằng năm nguyên tố chỉ vì có năm nguồn cổ đại.

#### Tầng 2 — hai cụm sinh vật thực sự do cộng hưởng

- Giao thoa/cộng hưởng giữa các nguồn tầng 1 tạo ra các dạng sức mạnh và từ đó xuất hiện những sinh vật thực sự thuộc **hai nhánh**.
- Mỗi nhánh chứa **một số ít loài**; **số cá thể trong từng loài cũng ít**. Chưa đặt con số cho số loài hoặc số cá thể, và không biến hai nhánh thành đúng hai sinh vật.
- Mỗi loài/cá thể tầng 2 cần có dạng tồn tại và đời sống riêng khi phát triển hồ sơ. Chúng khác về bản chất với các quyền năng chỉ mang hình thái hiện thân ở tầng 1.
- Sự hình thành ban đầu được chốt là do cộng hưởng quyền năng. Cách sinh sản, tuổi thọ và cơ chế duy trì số cá thể của tầng 2 chưa được xác định; không tự suy tầng này sinh sản thuần sinh học hoặc thuần huyền học.
- Việc chia thành hai cụm phải dựa trên **tương hợp sức mạnh**, không chỉ vì tên chức năng gần nhau. Bốn dòng thuộc Huyền Thai/Giao Nguyên và nền tương hợp đã được duyệt ngày 06/12/2026 ở phần tầng 2; tên cụm tiếp tục là tên làm việc.

#### Tầng 3 trở đi — sinh vật hình thành bằng sinh học và huyền học

Sự hình thành sinh vật từ tầng 3 đồng thời có cơ sở **sinh học** và **huyền học**. Các yếu tố như sinh trưởng, truyền giống, cơ thể và vật chất phải được liên kết với yếu tố quyền năng/cộng hưởng phù hợp khi thiết kế từng dòng. Chưa áp dụng một kiểu sinh sản duy nhất cho tất cả dạng thú, thực vật, khoáng thể, ký sinh hoặc linh thể.

Các nhánh ở đây tiếp tục là **cụm sinh vật có sức mạnh tương hợp**. Một nhánh có thể có nhiều loài/dòng, mỗi loài có nhiều cá thể. Số nhánh trong sơ đồ, số loài trong một nhánh và số cá thể của một loài là ba đại lượng khác nhau.

Các tầng dưới phát triển nhiều dạng chuyên hóa hơn. Yêu cầu trước đó về nhánh trên mạnh và căn nguyên hơn vẫn là định hướng; chưa có hệ số sức mạnh, số lượng loài hoặc mức phổ biến cố định theo từng tầng. Quan hệ sinh thái và hành vi giữa các loài được thiết kế riêng với quan hệ tương hợp quyền năng.

#### Sơ đồ các tầng

Sơ đồ giữ đúng ví dụ **một cụm gốc → hai cụm tầng 2 → bốn cụm tầng 3**. Cộng hưởng là cơ chế phát sinh giữa tầng 1 và tầng 2, không được thêm thành một tầng sinh vật riêng làm lệch số tầng. A/B và các chỉ số dưới đây chỉ là nhãn minh họa, chưa là tên nhánh được chốt.

```mermaid
flowchart TB
    ROOT["TẦNG 1 · CỤM GỐC<br/>5 nguồn sức mạnh cổ đại<br/>Mỗi nguồn có hình thái hiện thân riêng"]
    ROOT -->|"Giao thoa / cộng hưởng"| A["TẦNG 2 · CỤM A<br/>Sinh vật thực sự<br/>Ít loài · mỗi loài ít cá thể"]
    ROOT -->|"Giao thoa / cộng hưởng"| B["TẦNG 2 · CỤM B<br/>Sinh vật thực sự<br/>Ít loài · mỗi loài ít cá thể"]

    A -->|"Sinh học + huyền học"| A1["TẦNG 3 · CỤM A1"]
    A -->|"Sinh học + huyền học"| A2["TẦNG 3 · CỤM A2"]
    B -->|"Sinh học + huyền học"| B1["TẦNG 3 · CỤM B1"]
    B -->|"Sinh học + huyền học"| B2["TẦNG 3 · CỤM B2"]

    A1 -.-> MORE["Các tầng / nhánh chuyên hóa tiếp theo"]
    A2 -.-> MORE
    B1 -.-> MORE
    B2 -.-> MORE
```

Nút “các tầng/nhánh chuyên hóa tiếp theo” chỉ rút gọn phần chưa vẽ; không biểu thị bốn cụm hợp nhất thành một nhánh sinh học mới. Mỗi cụm cuối có thể tiếp tục phân nhánh riêng. Chưa ép mọi tầng về sau phải tách đúng hai nhánh chỉ vì sơ đồ mẫu có dạng ấy.

#### Quy tắc tương hợp để xác định nhánh

1. Xác định các sức mạnh thành phần, cách chúng tương tác và điều kiện chúng cùng tồn tại/vận hành trong một cụm.
2. Các sức mạnh được gom trong cùng nhánh phải **không bài trừ hoặc xung khắc nhau**, theo yêu cầu người dùng. Hình thức giống nhau, cùng nơi sống hoặc cùng một từ trong tên không thay thế tiêu chí này.
3. Tương hợp không tự trao mọi loài đủ toàn bộ quyền năng của cả nhánh; từng loài chỉ mang phần được xác định trong hồ sơ và có giới hạn riêng.
4. Quan hệ giữa hai nhánh khác nhau cần xét riêng. Chưa chốt rằng khác nhánh luôn đối nghịch, hoặc cùng nhánh luôn hợp tác về hành vi.
5. Chưa tự áp bảng khắc chế như Thế giới khắc Âm giới, hoặc Linh giới loại bỏ Âm giới. Năm nguồn và các tổ hợp cần được đánh giá theo thiết lập Ashborne trước khi gán quan hệ.
6. Giao thoa không bắt mọi nhánh nhận đủ năm nguồn hoặc mỗi nhánh chỉ nhận đúng hai nguồn. Không tự đồng nhất cộng hưởng quyền năng với hợp nhất cá thể.
7. Các nhánh là cụm; phả hệ giữa những loài/cá thể cụ thể cần xây bên trong khung này sau, không suy mọi cạnh cây là quan hệ cha–con trực tiếp.

#### Đối chiếu khung nhánh đã làm

| Phần đã có | Cách sử dụng sau lần làm rõ |
| --- | --- |
| **Một nhánh gốc**, tên làm việc cũ Sơ Mệnh | Ứng viên nhãn cho cụm tầng 1 chứa năm nguồn có hiện thân; chưa phải tên một sinh vật hoặc một loài. |
| **Hai nhánh** Huyền Thai / Giao Nguyên | Bốn dòng và nền tương hợp của hai cụm tầng 2 đã được duyệt ngày 06/12/2026; xem hồ sơ tầng 2. Tên cụm vẫn là tên làm việc, không đồng nhất cụm với cá thể hoặc suy quan hệ cha–con trực tiếp từ nhãn chức năng. |
| **Bốn nhánh** Tố Thể / Luân Tức / Liên Mệnh / Ứng Nguyên | Khung đề xuất để đối chiếu tầng 3. Các dòng/loài riêng của mỗi nhánh cần được phát triển, thỏa tương hợp và cơ chế sinh học–huyền học; chưa ấn định số lượng. |
| **Tám nhánh ban đầu**, chứa **28 dòng đã chốt** | Nội dung giữ lại để gắn xuống phần chuyên hóa phù hợp sau khi rà nguồn và tương hợp. Vị trí tầng chính xác và toàn bộ đường nối chưa tự thành canon chỉ vì sơ đồ gộp cũ. |
| **Các loài hậu duệ hiện tại** | Tầng nội dung cần phát triển từ các dòng tương ứng; chưa có danh mục loài được chốt từ sơ đồ này. |

Không hủy 28 dòng đã duyệt hoặc tự viết lại nguồn gốc, hình thể, lịch sử, cơ chế sinh sản và quyền năng đã chốt để ép vào một đường nối còn đang thử. Những chỗ cần bổ sung phải được trình bày theo từng dòng.

#### Hướng xử lý đã làm rõ: giữ 28 dòng và tám nhánh, sửa nhẹ nguồn gốc — 05/12/2026

**Quyết định của người dùng:** đây là thế giới giả tưởng, không cần làm lại hệ 28 dòng/tám nhánh chỉ vì các thiết kế khác logic sinh học đời thường. Giữ hệ hiện có, **chỉnh sửa nhẹ và bổ sung nguồn gốc** để khớp nền phả hệ mới. Cách rà trước đó theo hướng có thể phân loại lại toàn bộ hoặc chuyển tám nhóm thành nhãn chức năng phụ đã đi quá xa và được thay bằng hướng xử lý này.

**Giữ làm nền:** 28 dòng đã chốt và khung tám nhánh; các tên, nét nhận diện, quyền năng/giới hạn và lịch sử được giữ theo phạm vi duyệt hiện có. Tên nhánh nào trước đây còn là tên làm việc thì vẫn giữ trạng thái đó. Không tự tách, gộp, xóa dòng hoặc tổ chức lại tám nhánh để chạy theo một mô hình sinh học ngoài đời.

**Phần cần chỉnh nhẹ:**

1. **Bổ sung đường nguồn gốc:** các dòng kế thừa cộng hưởng từ những nhánh cổ phía trên. Môi trường, vật liệu hoặc sinh vật liên quan trong hồ sơ hiện có là nơi dòng phát triển/biểu hiện, không bắt buộc giải thích lại toàn bộ thành một nguồn gốc khác.
2. **Thể hiện sự tương hợp trong từng nhánh:** viết cơ chế cộng hưởng/dung hòa của các quyền năng trong thế giới Ashborne để các dòng cùng tồn tại thành cụm. Khác vật liệu, cách vận hành hoặc có nguy cơ gây hại trong một hoàn cảnh không tự là lý do phải chuyển nhánh.
3. **Làm rõ truyền đời bằng sinh học–huyền học:** sinh trưởng, tách mầm, dựng thân hoặc hình thành bản ngã có thể dùng những quy tắc huyền học phù hợp với dạng sống. Không yêu cầu mọi dòng có ADN, thân thịt hoặc sinh sản giống động vật ngoài đời.
4. **Sửa những câu nguồn gốc dễ lệch tầng:** chỉ bổ sung mối liên hệ với nhánh trước và cách duy trì sự sống/truyền đời khi cần, giữ quyền năng cùng câu chuyện cá thể. Chưa tự gán một tổ hợp năm nguồn cụ thể trước khi thiết kế phần cộng hưởng.

**Ví dụ minh họa cách sửa, chưa ghi đè hồ sơ Sơn Cốt:** “Sơn Cốt mang mạch sống khoáng thể kế thừa từ một nhánh cổ, lớn lên nhờ bồi kết khoáng chất và truyền đời qua những phần thân đủ sức tự duy trì.” Cách diễn đạt này nối vào phả hệ mà vẫn giữ chất khoáng thể, cơ chế phân thân và lịch sử đã có. Không cần thêm cơ thể thịt để chứng minh nó là sinh vật.

Nguyên tắc là **nhất quán với luật của thế giới**, không phải tự do bỏ mọi giới hạn. Các quyết định đã chốt tiếp tục giữ: tầng 1 là năm nguồn có hình thái hiện thân; tầng 2 bắt đầu có sinh vật thực sự, ít loài/ít cá thể; từ tầng 3 kết hợp sinh học và huyền học; mỗi nhánh là một cụm quyền năng tương hợp; Thủy Tổ đứng đầu dòng riêng và hậu duệ giữ một phần quyền năng cùng khả năng thích nghi riêng.

**Phạm vi công việc:** phát triển phần cộng hưởng và mối nối phả hệ để phục vụ hệ 28 dòng/tám nhánh, sửa cục bộ nguồn gốc khi có chỗ cần thiết. Trong lượt phả hệ, chưa tự viết lại 28 hồ sơ đã duyệt, chưa chỉnh art, code hoặc thông số game. Tên chung toàn hệ được chốt riêng ngày 06/12/2026 là **Eldrimor**.

#### Đếm đúng và phạm vi công việc

- Tầng 1: **5 nguồn sức mạnh / 1 cụm gốc**, có 5 hình thái hiện thân riêng chưa thiết kế; không ghi thành 5 loài sinh học.
- Tầng 2: **2 nhánh/cụm**, chứa ít loài và ít cá thể mỗi loài; chưa có tổng số loài hay cá thể.
- Tầng 3 trong mẫu: **4 nhánh/cụm**, sinh vật hình thành bằng sinh học và huyền học; tám dòng tầng 3 đã được người dùng chốt ngày 06/12/2026, nâng tổng từ 28 lên **36 dòng**. Bốn dòng tầng 2 cũng đã được chốt sau đó cùng ngày, nâng tổng hiện hành thành **40 dòng**.
- **40 dòng Thủy Tổ đã chốt** gồm 28 dòng ban đầu, tám dòng tầng 3 và bốn dòng tầng 2; tiếp tục ghi riêng với số nguồn, số nhánh, số loài hậu duệ và số cá thể. Không cộng nhánh hoặc loài hậu duệ vào dòng Thủy Tổ.
- Tên/tạo hình hiện thân của năm nguồn và phân loại tổ hợp cộng hưởng cụ thể còn phải thiết kế. Bốn dòng tầng 2 và tám dòng tầng 3 đã chốt nội dung theo hồ sơ; tạo hình, các dòng bổ sung và loài hậu duệ cụ thể vẫn mở.
- Chưa chốt việc biến các nguồn/hiện thân thành thẻ, boss hoặc vai trò Joker; chưa chỉnh code hay tạo art.
- Tên chung toàn bộ hệ sinh vật đã chốt ngày 06/12/2026 là **Eldrimor**; các phương án tên trước không được chọn.

**Tiếp tục ngày 06/12/2026:** sau khi thảo luận hướng giữ nguồn sức mạnh chung, nguồn gốc loài đa dạng và phả hệ chi tiết có chọn lọc, người dùng yêu cầu bắt đầu làm tiếp các tầng trên. Triển khai trước các dòng của bốn nhánh tầng 3, ngay trên tám nhánh đã có; hai cụm tầng 2 và các hình thái hiện thân tầng 1 phát triển ở bước riêng. Không yêu cầu hoàn tất một gia phả cha–con của toàn bộ hệ mới được thiết kế tiếp. Giữ quan hệ Thủy Tổ–hậu duệ trong từng dòng và các nguyên tắc phân tầng/tương hợp đã chốt. Nguồn gốc cụ thể của chính năm quyền năng và chi tiết tạo thành vũ trụ/Tam Giới vẫn chưa được tự điền thêm.

#### Tầng hậu duệ hiện tại và tên chung toàn bộ hệ sinh vật — chốt Eldrimor 06/12/2026

**Tên chung đã chốt ngày 06/12/2026: Eldrimor.** Người dùng xác nhận “chốt eldrimor nhá”. Đây là tên bao trùm toàn hệ đang xây dựng, từ năm nguồn quyền năng cổ đại có hiện thân ở tầng 1, các sinh vật thực sự từ tầng 2, các dòng/cá thể Thủy Tổ đến các loài hậu duệ hiện tại. Việc đặt tên chung trước đây để sang task khác nay đã hoàn tất; các ghi chú trì hoãn ở những lượt phả hệ trước được đọc theo cập nhật này.

**Tên tiếng Việt đã chốt ngày 06/12/2026: Quái Cổ.** Người dùng xác nhận “ok chốt từ này cũng được” sau khi xem phương án Quái Cổ và làm rõ giữ nguyên tên tiếng Anh **Eldrimor**. **Quái Cổ** và **Eldrimor** là hai tên theo ngôn ngữ cho cùng một hệ, có cùng phạm vi từ các nguồn cổ đại có hiện thân đến Thủy Tổ và hậu duệ. Trong tài liệu tiếng Việt dùng **Quái Cổ**; khi cần đối chiếu hai ngôn ngữ ghi **Quái Cổ (Eldrimor)**.

**Cấu tạo và sắc thái tên:** Eldrimor là tên ghép mới từ **Eldri**tch và Pri**mor**dial, gợi sự kỳ bí, quyền năng, cổ đại, khiến người ta vừa e ngại vừa muốn khám phá. Tên Việt **Quái Cổ** lấy **Quái** từ nét kỳ dị, khó hiểu, đáng e ngại của Eldritch và **Cổ** từ nét sơ khai, cổ xưa của Primordial. Đây là định hướng sắc thái của tên, không bổ sung một năng lực, nguồn gốc hay phe thiện–ác chung cho mọi dòng. Quái Cổ là tên Hán–Việt được chọn sau các phương án thuần Việt, không ghi nhận là tên thuần Việt.

**Làm rõ phạm vi tên:** người dùng sửa cách hiểu tên chỉ dành cho hậu duệ: “tên của cả hệ thống”, dùng Pokémon làm ví dụ về một tên gọi bao trùm các sinh vật cùng cây nguồn gốc, từ gốc khởi nguyên tới các Thủy Tổ và hậu duệ hiện tại. **Eldrimor** đáp ứng phạm vi này, không riêng tầng hậu duệ và không chỉ là tên sơ đồ. Cách đề xuất Cổ Duệ làm tên ưu tiên ở lượt trước đã hiểu sai phạm vi và được rút khỏi yêu cầu hiện tại. Tầng 1 vẫn là quyền năng có hiện thân, không bị biến thành năm loài sinh học bởi tên chung mới.

Tầng loài hậu duệ vẫn có thể phát triển dưới từng dòng Thủy Tổ; không biến tên nhánh thành một loài hoặc một cá thể. Chưa có danh mục loài hậu duệ mới được duyệt trong lượt này. Ví dụ về gốc khởi nguyên trong lời người dùng nhằm làm rõ phạm vi đặt tên; lượt này không tự thay đổi lại cách đếm nhánh/dòng/cá thể hoặc chốt danh tính một sinh vật ở gốc.

**Cấu trúc áp dụng cho từng nhánh ở bất kỳ cấp nào:** nhánh Thủy Tổ → các dòng Thủy Tổ thuộc nhánh đó → các loài hậu duệ hiện tại → quần thể/biến thể sinh cảnh khi có khác biệt cần giữ. Các dòng tầng 2–3 cũng có thể có hậu duệ riêng, không bắt mọi đường đi xuống loài hiện tại phải vòng qua tám nhánh ban đầu. Cụm gốc tầng 1 gồm năm nguồn có hiện thân, không tự có phả hệ sinh học như các tầng sinh vật thực sự.

Một dòng có thể cho ra nhiều loài hậu duệ. Việc tách loài cần có khác biệt thực chất về cơ thể, cách sống, sinh trưởng hoặc năng lực; không tách theo mỗi màu hay mỗi địa danh. Các cá thể, loài và biến thể hậu duệ không tự được cộng thành dòng Thủy Tổ mới. Độ phổ biến xét theo từng loài và sinh cảnh: có loài thường gặp, có loài hiếm hoặc chỉ sống ở nơi đặc thù.

Quy luật sức mạnh đã chốt vẫn giữ: Thủy Tổ mang đầy đủ quyền năng của dòng; hậu duệ giữ một phần, hoặc chỉ giữ hình dáng, đồng thời có thể phát triển năng lực thích nghi riêng qua nhiều thế hệ. Năng lực thích nghi không tự khiến hậu duệ vượt tổng thể cá thể đầu nguồn. Đây là tầng sinh vật sống có đời sống riêng trong thế giới, không chỉ là bản thu nhỏ của Thủy Tổ để thay kích thước.

**Cách áp dụng Eldrimor:** phạm vi có thể chứa dạng thú, thực vật, khoáng thể, ký sinh, linh thể hoặc tạo vật có ý thức theo hồ sơ tương ứng; không giới hạn tên bằng hình thể, tuổi đời, trí tuệ hoặc mức sức mạnh. Tên chung không biến chúng thành một loài sinh học duy nhất. Các nhánh, dòng và loài vẫn có tên riêng.

**Lịch sử tên:** Huyền Sinh, Huyền Chủng, Huyền Thể và các phương án khác từng được thảo luận không phải tên chính thức. Người dùng chọn **Eldrimor**, từ hướng ghép riêng Eldritch với Primordial; không chọn tên ghép đồng thời Eldritch và Numina.

**Kiểm tra cách dùng tên đã chốt:** Tàng Âm là một Quái Cổ (Eldrimor) đồng thời là Thủy Tổ của dòng mình; một cá thể hậu duệ của dòng Tàng Âm cũng là Quái Cổ. Toàn bộ cây có thể gọi **phả hệ Quái Cổ**. Dùng các cách gọi **một Quái Cổ**, **các loài Quái Cổ**, **dòng Quái Cổ**, **hệ Quái Cổ** hoặc **hồ sơ Quái Cổ**; các cách gọi tương ứng với Eldrimor dùng trong tiếng Anh. Quái Cổ/Eldrimor là tên bao trùm, Thủy Tổ là vai trò/tầng nguồn gốc bên trong hệ, không phải hai tập sinh vật ngang hàng loại trừ nhau. Tên chung không thay tên Vọng Thanh, Tàng Âm hoặc từng loài cụ thể; vật mang quyền năng trong bộ bài tiếp tục gọi là **thẻ Thủy Tổ** theo quyết định riêng.

**Ranh giới quyết định:** phạm vi Eldrimor là toàn bộ hệ thuộc cây này, chưa tự đưa mọi chủng tộc NPC và động thực vật khác vào cùng cây nguồn gốc. Quyết định tên chung không tự duyệt thêm dòng hoặc đổi cách đếm năm nguồn/các cụm. Tám dòng tầng 3 được duyệt bằng quyết định riêng sau đó cùng ngày, nâng tổng từ 28 lên 36; bốn dòng tầng 2 được chốt tiếp theo, nâng tổng hiện hành lên 40. Danh mục và hậu duệ thuộc bộ Ấn Thú cũ tiếp tục chỉ tham khảo, không nhập lại bằng tên chung mới. Lượt chốt tên cập nhật tài liệu, chưa sửa code, ID, UI hoặc art. Trước khi thiết kế/phác loài cụ thể vẫn đối chiếu D&D, đời sống, dấu hiện diện và các chuẩn art đã chốt.

### Tầng 3 — tám dòng Thủy Tổ cấp cao đã chốt — 06/12/2026

**Phạm vi đã chốt ngày 06/12/2026:** người dùng duyệt tám dòng **Chân Khuôn, Dịch Thai, Trì Tức, Hoán Kỳ, Cộng Chủ, Chấp Khế, Chiết Mạch, Hoán Hưởng**, thuộc bốn nhánh **Tố Thể, Luân Tức, Liên Mệnh, Ứng Nguyên**. Chốt tên dòng, bản chất/nguồn gốc, quyền năng và giới hạn, lịch sử cổ và hiện trạng đã trình bày; cả tám cá thể đầu nguồn đều tự do. Lần duyệt tầng 3 nâng tổng thành **36 dòng = 28 dòng ban đầu + 8 dòng tầng 3**; sau lần chốt thêm bốn dòng tầng 2 cùng ngày, tổng hiện hành là **40 dòng**. Hình thể, cách sinh sản cụ thể, hậu duệ và các chi tiết ghi còn mở tiếp tục chưa duyệt. Tên nhánh vẫn là tên làm việc; hai dòng mỗi nhánh là phần đã làm, không là giới hạn số dòng của nhánh.

Đây là những dòng sinh vật thực sự ở tầng 3, có sinh trưởng và truyền đời kết hợp sinh học–huyền học. Mỗi dòng có cá thể Thủy Tổ đầu nguồn riêng; tên nhánh không phải tên cá thể. Các mô tả dưới đây phát triển nguồn gốc, quyền năng và lịch sử cổ; giải phẫu, cách sinh sản cụ thể và loài hậu duệ tiếp tục cần thiết kế sau. Chưa tạo art hoặc mặc định toàn bộ là hình người, thú có thịt hay lõi phát sáng.

**Hướng xử lý phả hệ:** dùng năm nguồn cổ đại làm nền sức mạnh chung, giữ các loài/dòng có nguồn gốc và câu chuyện riêng. Không biến tám dòng mới thành tám cha/mẹ trực tiếp bắt buộc của 28 dòng đã chốt. Liên hệ giữa các nhánh thể hiện trước qua cơ chế tương hợp/chuyên hóa; quan hệ tổ tiên cụ thể chỉ phát triển khi có giá trị cho nội dung. Không viết lại 28 hồ sơ trong lượt này.

#### Nguồn đã đối chiếu

| Nguồn | Phần nguồn xác nhận | Chất liệu và phần phát triển riêng |
| --- | --- | --- |
| [Flesh Golem, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#FleshGolem) | Có Immutable Form và chuyển tác động điện thành hồi phục theo cơ chế của stat block. | Gợi duy trì khuôn thân cho Chân Khuôn và chuyển dạng tác động cho Hoán Hưởng. Neo khuôn lên cơ thể khác, hút âm đổi điện và lịch sử bên dưới là sáng tạo Ashborne. |
| [Sibriex, bài giới thiệu chính thức D&D Beyond — 2018](https://www.dndbeyond.com/posts/260-behold-the-disgusting-flesh-warping-sibriex) | Có thể làm cơ thể sinh vật biến dạng; một số thay đổi làm mạnh hơn, một số gây tổn hại. | Dịch Thai phát triển cơ chế mở lại đường sinh trưởng. Không nhập Abyss, rutterkin, hệ đạo đức hoặc tạo hình của Sibriex. |
| [Gene Dopant, Toei — W TV](https://www.kamen-rider-official.com/zukan/phantoms/1361) | Thao tác/tái tổ hợp hai đối tượng để sinh một vật thể khác. | Đối chiếu việc tổ chức lại cơ thể; không dùng Memory, bộ DNA mixer hoặc quy trình hợp nhất hai cá thể nguyên mẫu. |
| [Gamedeus Cronus, Toei — Ex-Aid TV](https://www.kamen-rider-official.com/zukan/phantoms/71) | Thiết bị điều khiển dòng thời gian trong phạm vi hệ thống game của tác phẩm. | Luân Tức lấy câu hỏi về giữ/đổi nhịp. Trì Tức và Hoán Kỳ giới hạn ở quá trình sống, không nhập Pause/Reset, game area, virus hay dừng thời gian thế giới. |
| [Sphinx of Lore, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#SphinxofLore) | Weight of Years gây kiệt sức và biểu hiện già đi; không đủ để kết luận nguồn trao mọi khả năng đảo tuổi/thời gian. | Gợi mối liên hệ giữa trạng thái thân và thời gian cho Hoán Kỳ. Việc chuyển pha sinh trưởng bên dưới là thiết kế riêng. |
| [Shield Guardian, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#ShieldGuardian) | Liên kết với bùa, chuyển một phần tổn thương và lưu một phép để phát sau. | Liên Mệnh phát triển quan hệ trao quyền và điều kiện trao đổi; không nhập bùa điều khiển, cấu tạo golem hoặc thông số nguồn. |
| [Tarrasque, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#Tarrasque) | Lớp vỏ phản một số phép theo điều kiện cụ thể. | Chiết Mạch phát triển bẻ đường truyền qua dấu dẫn. Tarrasque không có hệ mạng dẫn như mô tả Ashborne, không dùng nó để chứng minh phản được mọi loại tác động. |

Các nguồn D&D được dùng ở cấp cơ chế theo phiên bản ghi rõ; chưa nhập một setting hoặc phả hệ D&D vào Ashborne. Toàn bộ tên, nguồn gốc, quyền năng được biến đổi và lịch sử dưới đây là nội dung phát triển riêng của Ashborne; phạm vi đã duyệt theo ghi nhận đầu mục tầng 3. Chưa xem đủ ref hình thể để làm bản phác.

#### Tố Thể — neo khuôn và mở biến đổi

**Nền tương hợp:** cơ thể có thể giữ một dấu thân ổn định trong khi các phần được đổi hoặc phát triển. Giữ khuôn và biến đổi là hai cách tổ chức cùng một quá trình sống; dấu khuôn có thể được mở để cập nhật, không là lệnh phủ nhận vĩnh viễn mọi biến đổi. Sức mạnh cấp này tác động tới nền tổ chức thân, rộng hơn việc chỉ bắt chước một bề mặt hoặc dùng một vật liệu ngoài thân.

##### Chân Khuôn — dòng neo giữ dấu thân

- **Nguồn gốc:** cá thể đầu nguồn có thể lưu dấu cơ thể mình trong phần sống đang sinh trưởng, rồi truyền một phần dấu ấy qua tiếp xúc sang mô tương hợp. Những mầm con giữ cơ chế neo thân, mỗi mầm có dấu riêng và tự phát triển, không là bản sao ý thức của tổ tiên.
- **Quyền năng — Khuôn Ấn:** neo hình thể và sự liên tục của một cơ thể, giúp nó giữ được tổ chức khi bị biến dạng, tan rã hoặc thay những phần đã mất bằng vật chất phù hợp. Có thể đặt dấu tạm lên sinh vật tương hợp khác; mạnh ở việc giữ các phần vẫn thuộc về một cá thể.
- **Giới hạn:** phải tiếp xúc và hiểu được thân cần neo; cần mô/vật chất để vá, thời gian và nguồn nuôi. Giữ một khuôn quá lâu có thể chặn cả sinh trưởng cần thiết. Không tạo bản ngã, hồi sinh cơ thể đã chết hoàn toàn hoặc tự chọn hình hoàn hảo cho mọi loài.
- **Lịch sử cổ:** từng đóng khuôn những mầm con trong dạng rất bền để chúng sống qua một thời kỳ khắc nghiệt. Khi điều kiện đổi, chúng vẫn sống nhưng không thể lớn lên. Chân Khuôn phải tự bẻ những dấu đã giữ cả đàn tồn tại, chấp nhận con mình trưởng thành thành những thân khác mẫu nó mong. Nó hiểu giữ được một hình không luôn đồng nghĩa giữ được sự sống của dòng.
- **Hiện trạng:** tự do, còn khả năng đặt dấu nhưng phải có những kỳ mở khuôn để thân tiếp tục lớn. Chưa chốt diện mạo hoặc mối quan hệ tổ tiên trực tiếp với Khuyết Thể/Thiên Diện.

##### Dịch Thai — dòng mở lại đường sinh trưởng

- **Nguồn gốc:** sinh vật có mô trưởng thành vẫn có thể quay về trạng thái dễ tái tổ chức, rồi lớn thành một cấu trúc mới. Cơ thể nó nuôi các mầm mang một phần khả năng ấy; dòng con có thể ổn định thành những dạng khác nhau mà vẫn giữ cùng nền sinh trưởng.
- **Quyền năng — Chuyển Phôi:** mở lại đường phát triển của mô sống để tái bố trí bộ phận, sửa cách vận hành hoặc nuôi một cấu trúc khác. Có thể tác động thân mình và mô sống tương hợp đã được tiếp nhận, vượt việc chỉ đổi vẻ ngoài hoặc học một cơ quan riêng.
- **Giới hạn:** quá trình cần nguồn nuôi và thời gian; mô không tương hợp có thể chết. Không ban ký ức, phép hoặc quyền năng cổ đại bằng đổi cơ quan; không biến mọi sinh vật thành bất kỳ thứ gì tức thì. Dấu cá thể và sức chịu đựng vẫn giới hạn cuộc biến đổi.
- **Lịch sử cổ:** từng nuôi một lứa hậu duệ thành các dạng nó cho là tối ưu. Qua nhiều thế hệ, con cháu sống ở những nơi khác lại phát triển những dạng trái với khuôn mong đợi. Dịch Thai đã tìm đến để sửa chúng trở lại, dẫn tới sự chống cự đầu tiên trong dòng. Nó vẫn có thể giúp một thân vượt qua thương tổn, nhưng ý muốn hoàn thiện kẻ khác của nó có thể trở thành mối đe dọa.
- **Hiện trạng:** tự do, vẫn nuôi những mầm thử dạng và tìm cách đưa các nhánh rời đi về hình nó muốn. Không mặc định nó là nguồn tạo mọi loài biến hình hoặc được quyền sửa 28 dòng đã có.

#### Luân Tức — giữ một quá trình và chuyển một pha

**Nền tương hợp:** sự sống có nhiều nhịp và pha có thể được giữ hoặc chuyển. Hai cơ chế bổ trợ nhau khi một phần cần ổn định để phần khác đổi pha. Quyền năng cấp này tác động trực tiếp tới nhịp sống, rộng hơn việc bản thân chỉ phản ứng theo một mùa hoặc một hiện tượng trời–đất.

##### Trì Tức — dòng giữ lại một quá trình sống

- **Nguồn gốc:** cá thể đầu nguồn có thể gom nhịp hoạt động của một phần thân vào một trạng thái được giữ bằng linh lực. Mô sống vẫn cần nguồn nuôi; các thế hệ sau thừa hưởng những cách giữ nhịp hẹp hơn.
- **Quyền năng — Trì Sinh:** giữ chậm hoặc tạm ngừng một quá trình đang xảy ra trong cơ thể được chạm/đánh dấu, như lan độc, suy mô hoặc một phần tăng trưởng. Nó có thể giữ một thân đang hấp hối để có thêm thời gian xử lý, nhưng tác nhân và thương tổn vẫn còn.
- **Giới hạn:** dấu giữ phải được duy trì; khi buông, quá trình tiếp tục nếu nguyên nhân chưa được giải quyết. Nhiều dấu chia sức của nó; tổn thương trực tiếp vẫn có thể phá mô. Không đóng băng cả chiến trường hoặc ngăn mọi kiểu chết.
- **Lịch sử cổ:** từng ghìm một vết thương chí mạng để tiếp tục một cuộc giao tranh kéo dài. Khi chiến thắng và buông nhịp, phần thân ấy vẫn chết. Nó phải bỏ phần đã mất và lớn lại qua một kỳ yên dài. Kể từ đó, khả năng giữ nhịp của nó luôn đi cùng nhận thức rằng trì hoãn một kết cục chưa phải chữa được nguyên nhân.
- **Hiện trạng:** còn tự do. Một số phần thân được giữ và hồi phục theo những nhịp khác nhau; giải phẫu và dấu nhận diện sẽ bàn khi phác, không mặc định là sinh vật làm bằng đồng hồ.

##### Hoán Kỳ — dòng chuyển nhịp các pha tồn tại

- **Nguồn gốc:** sinh vật có thể nhận biết những pha sống còn tiềm tàng trong chính mình và các thân tương hợp. Năng lực ấy được truyền qua các thế hệ bằng cơ chế sinh trưởng gắn cộng hưởng, không phải một vật thể điều khiển thời gian.
- **Quyền năng — Dịch Kỳ:** đưa một cơ thể tiến sớm hoặc muộn tới một pha nó có khả năng trải qua: lột xác, ngủ, thức, trưởng thành hoặc chuyển chế độ hoạt động. Có thể ép một cuộc đổi pha trong lúc bình thường chưa tới kỳ, làm thay đổi rõ cuộc săn hoặc giao tranh.
- **Giới hạn:** cơ thể phải có sẵn đường phát triển ấy và nguồn lực để chịu được. Ép pha sớm gây suy kiệt, tổn thương hoặc rút ngắn kỳ sống sau; không tạo một dạng tồn tại hoàn toàn mới, quay ngược lịch sử hoặc làm người chết sống lại.
- **Lịch sử cổ:** đã ép cả một lứa con trưởng thành sớm để bổ sung lực lượng trong cuộc tranh giành nơi sinh. Nó giữ được lãnh địa, nhưng lứa ấy suy tàn sớm hơn những thế hệ trước. Hoán Kỳ vẫn xem cuộc chiến là đáng thắng, trong khi các nhánh giữ ký ức về lứa con đó không chấp nhận cách nó kể lại chiến công.
- **Hiện trạng:** tự do, còn khả năng điều tiết nhịp nhưng không là người cứu chữa hiền lành mặc định. Không tự liên hệ mọi chu kỳ trăng/mùa của các dòng cũ với một lần nó can thiệp.

#### Liên Mệnh — trao quyền vận hành và đặt điều kiện trao đổi

**Nền tương hợp:** một mối nối có thể mang khả năng vận hành và những điều kiện được đặt lên phần đem trao. Dòng này mở đường trao quyền, dòng kia giữ điều kiện của đường ấy; chúng không cần triệt tiêu hoặc chiếm toàn bộ bản ngã của bên còn lại. Quyền năng cấp này tổ chức chính mối liên kết, rộng hơn một cách ký sinh hoặc một giao dịch cụ thể.

##### Cộng Chủ — dòng chia quyền vận hành giữa các thân

- **Nguồn gốc:** sinh vật có thể nối dấu sống của mình với một cá thể tương hợp, để hai bản ngã vẫn riêng nhưng một số chức năng có thể được điều phối qua mối nối. Các mầm con được sinh ra có bản ngã riêng, không là nhiều thân của cùng một trí óc.
- **Quyền năng — Đồng Chủ:** cho một bên sử dụng cảm nhận hoặc điều phối một chức năng vận động đã được bên kia mở quyền, vượt quan hệ chỉ đứng gần, chia giác quan hoặc bám trong một vật chủ. Thân khỏe có thể được dẫn bằng giác quan của thân khác khi cần.
- **Giới hạn:** phải thiết lập dấu tương hợp, ở trong phạm vi duy trì và có quyền ngắt. Cơ thể thực hiện vẫn phải đủ khả năng; không tự nhận tri thức/phép hoặc biến cả đàn thành một tâm trí. Nhiễu và đau có thể lan qua mối nối.
- **Lịch sử cổ:** từng coi những bạn săn được nối vào mình như phần phụ giúp hoàn thiện một cơ thể mạnh. Trong một cuộc đối đầu nó mất cảm nhận, chính một đối tác yếu hơn đã dẫn thân gốc ra khỏi vùng chết. Cộng Chủ phải nhận lại mạng sống từ một ý chí mà nó không sở hữu. Quan hệ săn chung trong dòng thay đổi từ sự kiện ấy, nhưng quyền trao/ngắt vẫn có thể bị tranh giành.
- **Hiện trạng:** tự do, giữ một số mối nối được các bên chấp nhận. Đối tác hiện tại chưa đặt danh tính; không gán mọi cộng sinh thể cũ là con trực tiếp của nó.

##### Chấp Khế — dòng đặt điều kiện lên quyền năng đem trao

- **Nguồn gốc:** sinh vật có thể nuôi những ký vật từ phần sống/cộng hưởng của mình. Ký vật nhận dấu của các bên và giữ một phần quyền năng được họ tự nguyện đặt vào. Mầm con thừa hưởng cơ chế tạo dấu, không sinh ra chỉ vì ai đó ký một tờ giấy.
- **Quyền năng — Kết Khế:** đặt điều kiện hữu hạn cho phần sức mạnh hoặc chức năng đã đem trao: khi nào được mở, bị khóa hoặc trả về. Điều kiện phải là thứ ký vật có thể ghi nhận, như chạm dấu, nhận vật, tới một mốc hoặc hết hạn; không phán xét mọi lời nói thật/giả trong thế giới.
- **Giới hạn:** chỉ tác động phần đã được đặt vào khế; cần ký vật và nguồn lực duy trì. Ký vật bị phá có thể làm tổn thất quyền năng ký gửi, không cho một bên tùy ý trừng phạt linh hồn bên kia. Không cưỡng ép mọi sinh vật nhận mọi điều kiện.
- **Lịch sử cổ:** từng dùng quyền sử dụng một giác quan của mình để đổi lấy đường thoát cho các mầm cùng dòng. Khi đối tác trở thành kẻ thù, nó vẫn chưa đến hạn nhận lại phần đã trao. Chấp Khế đủ sức giao chiến nhưng không thể thu hồi quyền ấy bằng việc đổi ý. Mối thù khiến nó cay nghiệt hơn, còn dấu khế là điều nó tiếp tục giữ đúng.
- **Hiện trạng:** còn tự do, dấu khế cổ vẫn chưa kết thúc; danh tính đối tác và giác quan đem trao còn mở. Không tự đặt luật hợp đồng chung cho mọi cư dân hoặc mọi phép của game.

#### Ứng Nguyên — đổi đường truyền và đổi dạng tác động

**Nền tương hợp:** sức mạnh có thể được dẫn qua một đường rồi chuyển dạng ở nơi nhận. Bẻ đường truyền và chuyển dạng là hai khâu có thể phối hợp, tạo nền rộng hơn một kiểu phát âm, tích điện hoặc mở mạng tiếp xúc riêng lẻ.

##### Chiết Mạch — dòng uốn đường truyền tác động

- **Nguồn gốc:** sinh vật có thể đặt vật chất mang dấu dẫn từ cơ thể vào nơi sống. Những dấu ấy nối thành các đường mà tác động tương hợp có thể đi qua; hậu duệ nhận những cách dẫn hẹp hơn và phải tự nuôi dấu của mình.
- **Quyền năng — Khúc Dẫn:** bẻ hướng một đường truyền âm, rung hoặc linh lực đã được nối vào mạng dấu thích hợp. Một tiếng gọi có thể tới từ vị trí khác; một tác động được dẫn có thể đổi hướng trước khi tới đích. Phạm vi ảnh hưởng rộng hơn phần thân trực tiếp.
- **Giới hạn:** phải dựng dấu và đường dẫn; các loại tác động không tự dùng chung mọi đường. Dấu đứt, quá tải hoặc nền không hợp làm lực tràn ngược. Nó không xóa lực, phản mọi đòn hoặc tạo đường dịch chuyển cho thân sinh vật.
- **Lịch sử cổ:** từng dùng mê lộ tiếng vọng để đưa đàn con ra khỏi một cuộc vây, trong khi giữ tiếng gầm của mình ở giữa vùng tranh chấp. Những kẻ lần theo âm đi sâu vào mạng dẫn rồi chịu chính các đòn chúng phóng ra. Chiến thắng khiến đường dẫn quanh nơi sống của nó trở thành một phần lãnh địa săn, không phải một vùng trú ẩn an toàn cho mọi loài.
- **Hiện trạng:** tự do trong một mạng dấu còn hoạt động; hình thể cá thể chính vẫn phải được nhận diện riêng khi phác. Không đồng nhất mạng đó với các phần thân có ý thức như Sơn Cốt.

##### Hoán Hưởng — dòng nhận tác động này, trả tác động khác

- **Nguồn gốc:** sinh vật có mô/cơ cấu sống chuyển đổi một số tác động được tiếp nhận thành dạng nó có thể giữ và sử dụng. Cá thể đầu nguồn phát triển những đường chuyển giữa rung và điện; thế hệ con có thể chỉ giữ một chiều hoặc một phần khả năng.
- **Quyền năng — Hoán Chấn:** thu một phần âm/rung trong vùng gần và chuyển thành lực điện, hoặc dùng nguồn điện đã nhận để phát rung theo cách cơ thể đã phát triển. Nhờ đó, kẻ địch dùng một loại tác động có thể đang nuôi một loại đáp trả khác.
- **Giới hạn:** đường chuyển hữu hạn, cơ thể vẫn có thể bị quá tải hoặc tổn thương trước khi thu được. Không lấy mọi loại đòn thành mọi loại sức mạnh, không tích vô hạn hoặc sao chép phép/kiến thức từ người tấn công. Việc thu âm có phạm vi cụ thể, không làm cả vùng thế giới im lặng.
- **Lịch sử cổ:** cá thể này từng dồn một bầy con mồi vào vùng kín rồi chờ những tiếng báo động chồng lên nhau. Nó tích lực từ chính tiếng kêu của chúng và trả lại bằng một đợt điện dọc nơi tiếp xúc. Các sinh vật sống sót quanh bãi săn dần học cách không gọi nhau khi nó đến; sự im lặng trở thành dấu hiện diện của một kẻ săn chưa cần lộ thân.
- **Hiện trạng:** tự do, tiếp tục săn ở những nơi truyền rung thuận lợi. Không có động cơ thu gom ký ức hoặc tiếng nói như Tàng Âm; hình thể và cảnh sống cụ thể chưa chốt.

#### Phạm vi duyệt và bước phác

Tám dòng đã chốt nằm bên trong bốn **nhánh**, không biến bốn nhánh thành bốn cá thể. Mỗi dòng có cơ chế và lịch sử riêng; hai dòng mở đầu không là chỉ tiêu bắt buộc hoặc số loài tối đa của nhánh. Nền tương hợp giải thích ở đầu từng nhánh thuộc nội dung đã duyệt cùng các dòng; chưa chuyển thành bảng khắc chế hoặc chỉ số.

Chưa tạo hình, đặt dấu chân hoặc dựng cảnh sinh hoạt trong lượt này. Trước bản phác phải đọc/đối chiếu hai chuẩn art, xem trực tiếp ảnh style và ref D&D phù hợp, thống nhất giải phẫu, đời sống và dấu hiện diện. Hình chính cần thân nhận diện rõ và đặt được lên card; không dùng chữ khế, mặt đồng hồ, một mạng dẫn hoặc cả biển hiệu ứng thay sinh vật. Không tự làm sprite/animation hay sửa code.

Tầng 2 có hai cụm sinh vật thực sự ít loài/ít cá thể; tầng 1 là năm nguồn có hình thái hiện thân riêng. Tên chung toàn hệ đã chốt riêng ngày 06/12/2026 là **Quái Cổ (Eldrimor)**. **Tám dòng tầng 3 và bốn dòng tầng 2 ở phần sau đều đã được duyệt; tổng hiện hành là 40 dòng.**

### Tầng 2 — bốn dòng Quái Cổ nguyên sơ đã chốt — 06/12/2026

**Duyệt ngày 06/12/2026:** người dùng xác nhận “chốt tầng 2 nha”, chốt bốn dòng **Sơ Phôi, Trường Tức, Ngự Liên, Phân Giới** thuộc hai cụm **Huyền Thai/Giao Nguyên**. Phạm vi gồm tên dòng, bản chất/nguồn gốc, quyền năng và giới hạn, lịch sử cổ và hiện trạng đã trình bày; Sơ Phôi/Phân Giới tự do, Trường Tức ngủ tự nhiên, Ngự Liên bị phong ấn. **Tổng hiện hành là 40 dòng = 28 dòng ban đầu + 8 dòng tầng 3 + 4 dòng tầng 2.** Hình thể, quần thể, sinh sản chi tiết, hậu duệ, các danh tính/địa điểm ghi còn mở, nhiệm vụ và thông số thẻ tiếp tục chưa chốt. Hai tên cụm là tên làm việc; mỗi cụm mở đầu bằng hai dòng, không phải tên của hai sinh vật hoặc giới hạn số loài.

Tầng 2 bắt đầu có sinh vật thực sự: cơ thể tồn tại liên tục, có nhận thức/hành vi riêng, cần nguồn nuôi, có thể chịu thương tổn và chết. Chúng xuất hiện từ những kiểu cộng hưởng đủ bền giữa các nguồn tầng 1 trong thời kỳ hình thành vũ trụ, không chỉ là hình thái hiện thân tạm thời của năm quyền năng. Chưa gán từng dòng cho một công thức cố định giữa năm nguồn.

**Mỗi cụm ít loài, mỗi loài ít cá thể.** Mỗi hồ sơ dưới đây mô tả một dòng có cá thể Thủy Tổ đầu nguồn; chưa ấn định quần thể từng loài, không đồng nhất bốn dòng với đúng bốn cá thể trong toàn thế giới. Sự sinh ra ban đầu bằng cộng hưởng giữ nguyên; cách sinh sản/duy trì quần thể của tầng 2 cần phát triển theo từng loài, chưa áp mặc định cơ chế sinh học–huyền học của tầng 3 lên tầng này.

#### Vai trò hai cụm và liên hệ tầng 3

| Cụm tầng 2 | Nền quyền năng tương hợp | Những hướng chuyên hóa liên hệ ở tầng 3 |
| --- | --- | --- |
| **Huyền Thai** | Tổ chức một sự sống thành cơ thể tự chủ và duy trì chu kỳ để cơ thể ấy tiếp tục sống. Hình thể có thể phát triển cùng nhịp sống; hai cơ chế không phủ nhận nhau. | **Tố Thể** chuyên hóa neo/đổi cấu trúc; **Luân Tức** chuyên hóa giữ/chuyển quá trình sống. |
| **Giao Nguyên** | Thiết lập quan hệ giữa các sự sống và xác định cách tác động được đi qua ranh giới. Một mối nối có thể vận hành trong một giới vực khi các điều kiện truyền phù hợp. | **Liên Mệnh** chuyên hóa quyền vận hành/điều kiện trao đổi; **Ứng Nguyên** chuyên hóa đường truyền/chuyển dạng tác động. |

Đây là liên hệ đã chốt ở cấp **cụm và nền quyền năng**. Không khẳng định Sơ Phôi là mẹ trực tiếp của Chân Khuôn, hoặc Phân Giới sinh ra Chiết Mạch; phả hệ cá thể chỉ xây thêm khi có nội dung phù hợp. Trong một cụm, hai năng lực có thể phối hợp nhưng không có nghĩa mỗi loài đều mang đủ năng lực của loài kia. Hai cụm không mặc định đối địch. Việc một cá thể lạm dụng quyền năng là vấn đề hành vi, không chứng minh cả cụm xung khắc.

#### Huyền Thai — hình thành và tiếp nối một sự sống

##### Sơ Phôi — dòng nuôi nên cơ thể tự chủ

- **Nguồn gốc/bản chất:** cá thể đầu nguồn hình thành khi cộng hưởng bám vào vật chất và duy trì được một cơ thể tự tổ chức, thay vì tan trở lại thành tác động rời rạc. Sơ Phôi tiếp nhận nguồn nuôi để lớn lên; một phần thân có thể giữ cộng hưởng đủ lâu để nuôi những mầm sống tách biệt.
- **Quyền năng — Khởi Thể:** nuôi một mầm sống thành cơ thể có khả năng tự duy trì, hình thành các cấu trúc cần thiết từ vật chất và phần sống mà chính nó cung cấp. Nó mạnh ở ngưỡng một mầm trở thành cá thể độc lập, căn nguyên hơn việc sửa hình hoặc giữ khuôn trên một cơ thể đã có. Những mầm khác dạng có thể mở ra các hướng hậu duệ riêng; không mặc định tất cả là loài tầng 2.
- **Giới hạn:** phải nuôi qua thời gian dài, có vật chất và điều kiện cộng hưởng tương hợp. Mầm sống độc lập nhận một phần khả năng nuôi sự sống mà nó không thể thu hồi nguyên vẹn; ăn lại mầm chỉ lấy lại vật chất, không lấy lại cá thể hoặc trọn quyền năng đã chia. Nó không chọn sẵn ký ức/bản ngã, tạo tùy ý mọi loài hoặc hồi sinh một cá thể đã chết hoàn toàn.
- **Lịch sử cổ:** lứa mầm đầu tiên được giữ nối vào thân để nó có thể kéo sức nuôi trở lại khi đói. Chúng lớn nhưng vẫn chỉ là những phần phụ thuộc. Khi một mầm tự phản ứng khác với thân gốc, Sơ Phôi đã cắt mối nuôi có thể thu hồi, trao phần cộng hưởng đủ để mầm ấy sống riêng. Từ đó, mỗi lần thực sự sinh ra một cá thể độc lập đều khiến nó mất đi một phần tiềm lực ban đầu. Nó có thể từ chối nuôi thêm, và những sinh vật muốn lấy mầm từ nó từng phải đối đầu với chính thứ đã tạo ra mầm ấy.
- **Hiện trạng:** **tự do**; vẫn có thể nuôi mầm, nhưng tiềm lực đã chia qua các kỳ không tự đầy lại chỉ bằng ăn/ngủ. Chưa chốt số mầm, danh tính hậu duệ hoặc việc nó có đang nuôi mầm mới.
- **Gợi ý nội dung về sau:** mầm chưa tách cần được giữ sống trong cả quá trình, không thể nhặt như vật phẩm rồi lập tức sinh thành đồng minh. Chưa thiết kế nhiệm vụ hoặc cơ chế nhận thẻ.

##### Trường Tức — dòng mang chu kỳ sống thành một giới vực

- **Nguồn gốc/bản chất:** cộng hưởng ổn định thành một sinh vật có các kỳ tích lũy, hoạt động và ngủ sâu rất dài. Nhịp của cơ thể dần thấm vào nơi nó sống, tạo một vùng có điều kiện sinh trưởng và nghỉ biến đổi theo chu kỳ của nó.
- **Quyền năng — Lập Chu:** nuôi và duy trì một trường chu kỳ quanh vùng cư trú, mở những kỳ thuận cho sinh trưởng, phục hồi hoặc ngủ nghỉ ở các sinh vật tương hợp. Nó có thể lệch nhịp một phần của trường so với phần khác để săn, trú hoặc bảo vệ nơi sinh. Quyền năng tổ chức môi trường duy trì nhiều cơ thể, rộng hơn đổi một pha trên một cá thể.
- **Giới hạn:** cần thời gian cho trường bám vào nơi sống, nguồn nuôi và khả năng sinh học/huyền học sẵn có của các sinh vật chịu ảnh hưởng. Không khiến mọi loài đồng loạt có cùng một mùa sinh sản, bù tài nguyên vô hạn hoặc kéo người chết trở lại. Kéo dài một kỳ hoạt động phải trả bằng suy kiệt và kỳ nghỉ sau; phá liên hệ với vùng cư trú làm trường yếu dần.
- **Lịch sử cổ:** trong một cuộc tranh lãnh địa, nó đã đưa phần ngoài vùng tổ vào kỳ thuận cho ngủ nghỉ, trong khi giữ lõi tổ ở kỳ thức. Những đối thủ đã thích nghi với nhịp cũ tiến vào quá sâu, phải giao chiến khi thân bắt đầu đòi nghỉ. Trường Tức giữ được vùng tổ bằng một kỳ thức kéo dài, rồi ngủ qua nhiều thế hệ. Những loài biết bỏ nhịp quen hoặc rời trường vẫn sống sót; cuộc săn ấy để lại sự phân hóa giữa các sinh vật sống theo trường và những dòng tránh nó.
- **Hiện trạng:** **đang ngủ theo chu kỳ tự nhiên, không bị phong ấn**. Trường quanh nơi nằm vẫn còn nhịp nền; phạm vi, thời điểm thức và các loài đang sống trong vùng chưa chốt. Nó không mặc định là thần bảo hộ hiền lành.
- **Gợi ý nội dung về sau:** dấu hiệu thức/ngủ có thể báo một thay đổi điều kiện trong vùng trước khi người chơi gặp thân chính; chưa chốt bản đồ hay lịch đếm ngược.

#### Giao Nguyên — liên đới và ranh giới giữa các sự sống

##### Ngự Liên — dòng dựng mạng liên đới

- **Nguồn gốc/bản chất:** cá thể đầu nguồn giữ được những dấu cộng hưởng nối sang các thân riêng biệt. Mỗi thân vẫn là một sinh vật có ý chí riêng, nhưng một phần hoạt động sống có thể được đặt chung vào mạng mà Ngự Liên làm đầu mối.
- **Quyền năng — Đồng Hệ:** thiết lập mạng liên đới, cho các thân tương hợp cùng gánh kiệt sức và một phần tổn thương trên phần sống đã nối. Khi một thân suy, những thân khác có thể tiếp sức duy trì phần ấy. Nó tổ chức sự phụ thuộc sống còn của cả mạng, căn nguyên hơn việc mượn một giác quan hoặc đặt điều kiện cho một phần quyền năng đem trao.
- **Giới hạn:** phải tạo và giữ dấu nối; sinh vật chống cự có thể ngăn dấu bám hoặc phá mối nối chưa ổn định. Chỉ chia được trạng thái/phần mô tương hợp, không biến mọi độc chất hoặc vết thương thành thứ có thể trao tùy ý. Tổng gánh nặng không tự biến mất. Ngự Liên chịu phản hồi ở đầu mối; mạng càng rộng càng dễ quá tải. Ngắt một liên kết cần tháo phần đang chung, không luôn có thể cắt tức thì ngay khi gặp nguy. Không tự hợp nhất linh hồn, đọc hết ý nghĩ hoặc hồi sinh nút đã chết.
- **Lịch sử cổ:** từng cưỡng ép những sinh vật bị khuất phục nhận dấu, dùng sức của chúng để duy trì mình và khiến cả mạng phụ thuộc vào việc nó còn sống. Các cá thể chống lại không tìm cách tháo từng dấu; chúng đồng loạt chấp nhận tổn thương trên những phần đang nối, đẩy phản hồi về đầu mối trước khi nó kịp tách mạng. Ngự Liên sống sót nhưng mất khả năng giữ mạng trong lúc quá tải, rồi bị những kẻ thoát được khống chế và giam lại.
- **Hiện trạng:** **bị phong ấn**, thân bị ngăn tiếp xúc với sinh vật sống có thể nhận dấu và các điểm nối cũ đã được tách. Chưa đặt tên bên duy trì phong ấn, địa điểm, tuổi phong ấn hoặc nối sự kiện này vào biến cố chính của Ashborne. Không mặc định phong ấn cổ này thuộc cùng một đợt với các phong ấn đã chốt khác.
- **Gợi ý nội dung về sau:** đưa một sinh vật sống vào sát thân có thể tạo cơ hội tái lập dấu; dấu cũ không tự khôi phục toàn bộ mạng hoặc nô dịch mọi hậu duệ. Chưa thiết kế điều kiện phá ấn hoặc nhiệm vụ giải phóng.

##### Phân Giới — dòng định ranh truyền tác động

- **Nguồn gốc/bản chất:** một kiểu cộng hưởng giữ được sự phân biệt giữa phần thuộc cơ thể và môi trường quanh nó, rồi phát triển thành sinh vật có thể mở ranh ấy ra một vùng sống. Thân thật vẫn là nơi duy trì quyền năng, không phải cả một cõi mang hình sinh vật.
- **Quyền năng — Giới Mạc:** dựng ranh giới hữu hạn quanh một vùng đã đặt dấu bằng thân, định một loại tác động được đi qua, bị giảm hoặc bị giữ ở ranh — như âm, chấn động hoặc một dạng linh lực tương hợp. Nó tổ chức điều kiện truyền giữa các vùng, rộng hơn uốn một đường dẫn hoặc đổi một tác động sang dạng khác. Ranh giới có thể được chia đoạn với những mức mở khác nhau.
- **Giới hạn:** mỗi giới mạc chỉ giữ được loại tác động và mức tải đã hình thành; muốn đổi phải tái lập. Điều kiện áp dụng cho cả hai phía, nên khóa tiếng gọi cũng khóa đường gọi đáp của chính nó qua đoạn ấy. Tác động bị giữ tạo tải lên dấu/thân, có thể gây rách ranh và phản chấn; không xóa mọi năng lượng. Chạm phá dấu hoặc tấn công bằng thứ giới mạc không giữ được vẫn có thể vượt qua. Không tạo cõi mới, thay năm nguồn gốc hoặc đặt tùy ý mọi định luật trong vùng.
- **Lịch sử cổ:** từng cắt tiếng gọi của một đối thủ khỏi bên ngoài rồi ép cuộc tranh lãnh địa thành giao chiến chỉ giữa hai bên. Khi đối thủ dồn đòn vào cùng một đoạn ranh, Phân Giới cố giữ kín để không mất lợi thế cô lập. Đoạn ấy cuối cùng vỡ, phản chấn làm nó mất khả năng giữ toàn bộ vành giới mạc cùng lúc. Nó sống và giành phần lãnh địa còn lại, nhưng không còn giữ được sự khép kín tuyệt đối mà nó từng theo đuổi; kết cục đối thủ chưa chốt.
- **Hiện trạng:** **tự do**; vẫn dựng được giới mạc mạnh nhưng phải để các đoạn mở/thay phiên để tránh dồn tải vào phần bị thương. Lãnh địa cụ thể và thái độ với cư dân hiện tại còn mở.
- **Gợi ý nội dung về sau:** quan sát loại tác động bị chặn và tìm đoạn ranh đang mở là cách tiếp cận hợp lore; chưa chốt thành cơ chế combat hoặc câu đố.

#### Nguồn đối chiếu cho tầng 2

| Nguồn đã đọc | Điều nguồn nêu | Phần Ashborne phát triển riêng |
| --- | --- | --- |
| [Sibriex — D&D Beyond, 2018](https://www.dndbeyond.com/posts/260-behold-the-disgusting-flesh-warping-sibriex) | Sinh vật cổ có khả năng làm biến dạng cơ thể; thay đổi có thể có lợi hoặc gây hại. | Đối chiếu quyền năng trên cấu trúc sống của Sơ Phôi. Nguồn không xác nhận cơ chế sinh mầm độc lập hoặc chia tiềm lực không thu hồi; hai phần ấy là sáng tạo Ashborne. Không nhập tạo hình/Sibriex/Abyss. |
| [Unicorn — Basic Rules 2014, D&D Beyond](https://www.dndbeyond.com/monsters/17042-unicorn) | Sự hiện diện gây hiệu ứng vùng như tăng hiệu quả hồi phục và tạm ngăn lời nguyền; hiệu ứng kết thúc khi sinh vật chết. | Gợi một sinh vật có ảnh hưởng lên điều kiện sống cả vùng cho Trường Tức. Trường chu kỳ, lối săn và ngủ dài là thiết kế riêng; không nhập hình kỳ lân hoặc ràng buộc thiện/ác. |
| [Aboleth — Basic Rules 2014, D&D Beyond](https://www.dndbeyond.com/monsters/16762-aboleth) | Có thần giao cách cảm và khả năng khống chế mục tiêu với điều kiện thoát cụ thể. | Đối chiếu tính nguy hiểm của một sinh vật áp ý chí qua mối nối cho Ngự Liên. Mạng chia gánh nặng, phản hồi và lịch sử phong ấn không là cơ chế của Aboleth. |
| [Astral Dreadnought — bài D&D Beyond, 2022](https://www.dndbeyond.com/posts/1281-devour-everything-in-your-path-with-the-astral) | Có trường kháng phép từ mắt và một không gian ngoại giới gắn với việc nuốt mồi. | Đối chiếu việc quyền năng của sinh vật có thể định phạm vi/truyền tác động cho Phân Giới. Giới mạc không phải dạ dày ngoại giới, trường kháng mọi phép hoặc bản sao tạo hình nguồn. |
| [Roshuo — Toei, Gaim TV](https://www.kamen-rider-official.com/zukan/phantoms/635) | Một kẻ nắm quyền năng rất lớn vẫn có lựa chọn/lịch sử sai lầm và không đạt được mọi điều mình muốn. | Gợi cách viết tầng cổ có ý chí và hậu quả cá nhân, thay vì chỉ là định luật vũ trụ. Không nhập Golden Fruit, Helheim hoặc tuyến vua–hoàng hậu của tác phẩm. |

Các nguồn chỉ cung cấp chất liệu đối chiếu; tên, cộng hưởng khởi sinh, quyền năng được biến đổi, lịch sử và hiện trạng bốn dòng là nội dung Ashborne **đã chốt theo phạm vi ở đầu mục**. Chưa chốt giải phẫu, dấu hiện diện, đời sống chi tiết, hình thẻ hoặc chỉ số. Trước khi phác phải xem ref D&D trực tiếp, đối chiếu chuẩn art và thảo luận nội dung theo AGENTS.md; thiết kế thân chính phải đọc được khi đặt vào card.

**Kiểm tra đếm và trạng thái:** hai cụm, bốn dòng đã chốt; hai cá thể đầu nguồn tự do (Sơ Phôi, Phân Giới), một ngủ tự nhiên (Trường Tức), một bị phong ấn (Ngự Liên). Không suy các cá thể cùng loài đều cùng hiện trạng với Thủy Tổ. **Tổng hiện hành là 40 dòng đã chốt.** Tầng 1 giữ đúng năm nguồn cùng một cụm gốc, chưa thiết kế thêm hiện thân trong lượt này.

### Tầng 5 — khung hậu duệ Quái Cổ hiện đại — 07/12/2026

**Yêu cầu đã xác nhận:** người dùng muốn phát triển các dòng Quái Cổ thế hệ gần nhất theo cây hiện có, giữ nguyên mô-típ hậu duệ không nhất thiết nhận đủ năng lực/quyền năng của tầng trên. Sau khi được hỏi phạm vi, người dùng chọn **“Dựng toàn bộ khung tầng 5 trước, rồi làm chi tiết từng nhánh”**. Lượt khung ban đầu chưa đặt danh sách loài; sau bước triển khai, người dùng đã chốt 37 loài và tám quan hệ cùng sống trong mục kế tiếp ngày 07/12/2026.

**Trạng thái cập nhật ngày 07/12/2026:** khung đã được dùng để triển khai và người dùng chốt dàn **37 loài tầng 5**, gồm 33 loài từ tám nhánh ban đầu và bốn đường riêng từ tầng 2–3; trong đó tám quan hệ cùng sống với cư dân cũng đã được duyệt. **Tổng vẫn là 40 dòng Thủy Tổ, tính riêng với 37 loài hậu duệ.** Các tên cụm tiếp tục là tên làm việc; chưa suy mọi cạnh giữa các cụm thành cha–con cá thể hoặc chốt tạo hình/bản đồ. Không cộng nhánh, loài hoặc quần thể tầng 5 vào tổng Thủy Tổ.

#### Cách đọc năm tầng trong khung làm việc

| Tầng | Nội dung | Cách đếm |
| --- | --- | --- |
| **1** | Cụm gốc gồm năm nguồn cổ đại, mỗi nguồn có một hình thái hiện thân riêng. | Một cụm gốc, năm nguồn; không phải năm loài sinh học. |
| **2** | Hai cụm Huyền Thai/Giao Nguyên; sinh vật thực sự hình thành bằng cộng hưởng. | Bốn dòng đã duyệt; ít loài và ít cá thể mỗi loài theo nền đã chốt. |
| **3** | Bốn cụm Tố Thể, Luân Tức, Liên Mệnh, Ứng Nguyên; hình thành bằng sinh học–huyền học. | Tám dòng đã duyệt; số dòng còn mở. |
| **4** | Vị trí làm việc cho tám nhánh ban đầu Vọng Thanh, Khuyết Thể, Quy Sinh, Thiên Diện, Cộng Mạch, Khế Chủ, Thiên Kỳ, Tá Mệnh. | Chứa 28 dòng đã duyệt. Việc đặt tại tầng 4 không tự duyệt mọi quan hệ tổ tiên cá thể phía trên. |
| **5** | Các cụm loài hậu duệ đang tồn tại trong thời hiện tại của Ashborne, phân hóa qua nhiều thế hệ. | Đã chốt 37 loài mở đầu; số cụm/quần thể cụ thể và loài bổ sung còn mở, không cộng vào tổng 40 Thủy Tổ. |

**“Thế hệ gần nhất/tầng 5” là tầng hậu duệ hiện đại trong sơ đồ phân loại**, không phải đúng đời con thứ năm, lứa con vừa sinh, một mốc tiến hóa trong vòng đời cá thể hoặc bảo đảm mọi loài cùng tuổi xuất hiện. Các Thủy Tổ tầng trên vẫn có thể đang sống cùng thời với chúng.

Cách đọc chính là cụm cổ → các dòng thuộc cụm → các cụm hậu duệ chuyên hóa → loài/quần thể hiện tại. Mỗi nút nhánh tiếp tục đại diện một **cụm sinh vật có quyền năng tương hợp**. Các dòng, loài, cá thể và quan hệ tổ tiên cụ thể được ghi bên trong/đi kèm cụm; không đổi định nghĩa nút thành một con quái duy nhất.

Không ép tầng 5 có đúng tám cụm, mỗi dòng cho đúng một loài hoặc mỗi nút tách đúng hai nhánh. Khi tách cụm mới, phải có khác biệt thực chất về cấu trúc, cách sống, sinh trưởng hoặc năng lực; đổi màu/đổi địa danh chưa đủ.

#### Những cách kế thừa dùng để thiết kế

Các trường hợp dưới đây có thể kết hợp trong cùng một loài; không phải bốn nhánh phả hệ mới, bốn cấp phẩm chất hoặc bốn ô bắt buộc cho mọi Thủy Tổ.

| Trường hợp | Điều còn giữ | Điều không tự được trao |
| --- | --- | --- |
| **Giữ ít cơ chế, dùng trong phạm vi hẹp** | Một chức năng của dòng gốc, như nghe rung hoặc giữ nhiệt. | Các chức năng còn lại, quy mô và sức tác động của Thủy Tổ. |
| **Giữ nhiều nét nhưng từng nét yếu hơn** | Một tập nhỏ năng lực cùng tồn tại, đủ phục vụ đời sống riêng. | Toàn bộ bộ quyền năng của đầu nguồn hoặc một bản sao Thủy Tổ chỉ giảm kích thước. |
| **Mất quyền năng cổ** | Dấu vết cấu tạo/đường sinh trưởng đủ nhận ra quan hệ cùng dòng; có thể sống nhờ cơ thể, hành vi và giác quan thông thường. | Phép cổ đang ngủ chờ mọi cá thể thức tỉnh, hồi sinh hoặc nghi thức tự động trả lại sức mạnh. |
| **Phát triển thích nghi riêng** | Đặc điểm mới có ích trong sinh cảnh, được giải thích qua truyền đời sinh học–huyền học. | Quyền năng cấp nguồn, miễn mọi giới hạn cũ hoặc vượt tổng thể Thủy Tổ chỉ vì thích nghi địa phương. |

**Phần kế thừa, phần mất đi và phần thích nghi mới phải ghi riêng.** Không bắt mọi loài có cả năng lực cổ lẫn ma pháp mới; một loài không còn phép nhưng sống tốt nhờ giải phẫu/tập tính vẫn có chỗ trong hệ sinh thái.

Một loài có thể chỉ giỏi một tác vụ trong đúng điều kiện sống của nó. Chuyên hóa như vậy không tự mở lại trọn quyền năng cổ. Giới hạn về nguồn nuôi, thời gian, tiếp xúc, vật liệu, thể chứa, mồi khởi động, điểm neo và sự đồng thuận phải đối chiếu từng dòng, không tự biến mất khi giảm sức mạnh.

Không làm khả năng mất quyền năng thành lời hứa thức tỉnh trong gameplay. Một số cá thể khác thường có thể được thiết kế sau nếu có nội dung riêng; chưa áp mặc định “cá thể đủ lớn rồi sẽ thành Thủy Tổ”.

#### Toàn bộ tám hướng hậu duệ từ khung tầng 4

Bảng này là phạm vi cơ chế để triển khai từng nhánh, các loài cụ thể đã chốt xem mục dàn 37 loài bên dưới. Những ví dụ ngoài danh mục đã duyệt tiếp tục là các lựa chọn, không phải mọi hậu duệ của nhánh đều phải có chúng.

| Nhánh và các dòng đầu nguồn | Các hướng phân hóa có thể khảo sát | Quyền năng không tự truyền đầy đủ |
| --- | --- | --- |
| **Vọng Thanh:** Tàng Âm, Dụ Ca, Trầm Hống | Lưu/phát một chuỗi âm ngắn; tiếng tập hợp hoặc gây phân tâm hạn chế; nghe rung nhưng mất phát chấn phá hoại. | Kho âm lớn, nhiếp thanh rộng hoặc rung phá cấu trúc theo ý muốn. |
| **Khuyết Thể:** Phệ Thiết, Tàn Tức, Hư Hài, Vô Lệnh | Chỉ dùng một nhóm vật liệu để vá thân; giữ mồi nhiệt thấp; sống trong một thân chứa cố định; chỉ vận động theo nhiệm vụ đơn giản đã chấp nhận. | Rã mọi kim loại, tự nhóm mồi khi tắt hoàn toàn, đổi qua mọi vật chứa hoặc tự làm mọi mệnh lệnh. Các nhu cầu thiết yếu của từng dòng vẫn phải giải quyết. |
| **Quy Sinh:** Tịch Tủy, Hoàn Hài | Ngủ qua một kỳ khắc nghiệt; hồi phục một loại mô; một số loài mất hẳn khả năng dựng lại thân. | Ngủ là chữa mọi thương tổn hoặc chết là tự trở lại. Loài còn Quy Hài vẫn phải có phần neo và đủ điều kiện tái dựng. |
| **Thiên Diện:** Bách Tướng, Vạn Bì, Nghịch Cốt, Hợp Tướng | Đổi một phần diện mạo; phủ một kiểu bề mặt; cấu trúc ổn định sau lớn; tổ hợp bộ phận cố định có chức năng riêng. | Đổi mọi dạng, lấy tính chất thật của mọi vật mẫu, miễn nhiễm qua một lần trúng đòn hoặc học phép bằng sao chép cơ quan. |
| **Cộng Mạch:** Cổ Căn, Sơn Cốt, Uyên Mẫu, Lôi Thai | Chia dưỡng chất qua ít rễ nối; khoáng thể một thân liền; nhận dấu trong nước nhưng mất hút sinh lực; cảm nhận điện nhưng mất tích trữ/phóng điện lớn. | Cả sinh cảnh là thân mình, mọi đá là phân thân, gọi/hút toàn bộ hậu duệ hoặc vận hành mạng điện diện rộng. |
| **Khế Chủ:** Độ Uyên, Thế Ách, Hàm Tàng | Chỉ giữ lối đã khảo sát ở cự ly hẹp hoặc còn khả năng nhận đường; nhận một dạng thương tổn tương hợp; bảo quản ít vật bằng khoang và lớp niêm hữu hạn. | Đi mọi cõi, xóa mọi tai ách, giữ kho vô tận hoặc phán xét lời hứa/quyền sở hữu. Có loài mất năng lực giao ước cổ nhưng còn cấu tạo phục vụ chức năng tương ứng. |
| **Thiên Kỳ:** Lưỡng Quang, Nguyệt Hành, Trấn Triều | Chuyên một pha ngày/đêm; còn nhịp hoạt động theo trăng nhưng mất tăng lực; tích áp ngắn hoặc thích nghi dần với dòng sông. | Cùng lúc mạnh mọi pha, điều khiển trăng/thời gian, thay nhịp chỉ bằng che ánh sáng hoặc chi phối biển lớn. |
| **Tá Mệnh:** Song Mạch, Xích Tủy, Dị Tâm, Ly Thai, Túc Linh | Hỗ trợ một phần thân; rút nguồn nuôi mức thấp; gián đoạn một phản xạ; nương thân ở một giai đoạn; chia một giác quan. | Mỗi loài đều vừa chữa, vừa cường hóa, chiếm thân, sinh ra an toàn và chia mọi giác quan. Không tự đặt tất cả vào cùng một quan hệ cộng sinh/đạo đức. |

Hậu duệ cùng nhánh có thể săn nhau, tranh chỗ hoặc sống tách biệt. **Tương hợp sức mạnh không đồng nghĩa chung ý chí, đồng thuận sinh thái hoặc cùng phe.** Nếu một thích nghi mới làm quyền năng không còn tương hợp với cụm dự kiến, phải xem lại vị trí cụm hậu duệ; không tự sửa hồ sơ đầu nguồn đã duyệt.

#### Những đường hậu duệ từ tầng 2–3

Giữ quyết định trước: **các dòng tầng 2–3 có thể có hậu duệ hiện đại riêng**, không bắt tất cả đi qua một trong 28 dòng tầng 4. Các cạnh vượt tầng chỉ rút gọn phần trung gian chưa mô tả, không chứng minh một Thủy Tổ cổ vừa trực tiếp sinh ra loài hiện đại ấy.

| Cụm cổ | Phạm vi cần để chỗ trong khung |
| --- | --- |
| **Tố Thể:** Chân Khuôn, Dịch Thai | Hậu duệ chỉ giữ khuôn một phần thân hoặc đổi cấu trúc ở một kỳ sinh trưởng hữu hạn. |
| **Luân Tức:** Trì Tức, Hoán Kỳ | Hậu duệ giữ một quá trình sống hoặc đổi một pha riêng của bản thân; không điều khiển thời gian. |
| **Liên Mệnh:** Cộng Chủ, Chấp Khế | Hậu duệ chia một chức năng được cho phép hoặc giữ một điều kiện trao đổi đơn giản, không chiếm toàn bộ ý chí. |
| **Ứng Nguyên:** Chiết Mạch, Hoán Hưởng | Hậu duệ dẫn một loại tác động trên đường ngắn hoặc chuyển dạng theo một chiều hữu hạn. |
| **Huyền Thai:** Sơ Phôi, Trường Tức | Các hướng chỉ nuôi mầm thuộc dòng mình hoặc giữ chu kỳ trên bản thân/phạm vi nhỏ; chưa trao năng lực tạo loài tùy ý hay trường sinh trưởng rộng. |
| **Giao Nguyên:** Ngự Liên, Phân Giới | Các hướng liên đới ít cá thể hoặc giữ một loại tác động sát thân; chưa trao mạng sống diện rộng hoặc giới mạc toàn lãnh địa. |

Bảng chỉ giữ chỗ cho các hướng có lý do tồn tại riêng. Không bắt cả 12 dòng tầng 2–3 đều phải có hậu duệ sống tới hiện tại; cũng không đếm các ô thành 12 loài mới. Loài hậu duệ có thể thường gặp, hiếm hoặc bị giới hạn sinh cảnh; tuổi cổ của nguồn không tự quyết định tần suất gặp hậu duệ.

Không mở phả hệ sinh học trực tiếp từ năm hiện thân tầng 1. Nếu sau này có dạng sống được cộng hưởng tạo mới, nguồn gốc ấy phải trình bày riêng theo nền đã chốt.

#### Cách đi từ khung sang hồ sơ từng nhánh

Mỗi loài được đề xuất sau đây cần có:

1. **Tên loài và vị trí:** cụm đang xét, dòng Thủy Tổ quy về; phân biệt loài với cá thể và biến thể địa phương.
2. **Đường truyền đời:** cách dòng duy trì qua nhiều thế hệ bằng sinh học–huyền học, phù hợp dạng sống; chưa ép mọi loài có thân thịt/ADN.
3. **Phần còn kế thừa:** cơ chế thực tế, dùng để làm gì và ở điều kiện nào.
4. **Phần không còn:** những năng lực cụ thể của tổ tiên không thuộc loài này; giới hạn bắt buộc còn hiệu lực.
5. **Thích nghi riêng nếu có:** nguồn gốc ở sinh cảnh/cách sống; không phải chỉ đổi màu hoặc thêm nguyên tố.
6. **Đời sống và phân bố:** nguồn ăn/nuôi, chỗ trú, vòng đời, quan hệ đồng loại và cư dân; phân biệt phổ biến toàn vùng với đông ở một ổ.
7. **Giới hạn và cách nhận biết:** cái giá, nguy cơ, dấu hành vi/năng lực; trước art mới chốt giải phẫu, dấu hiện diện và bóng dáng đọc được trên card.
8. **Nguồn đối chiếu:** D&D chính thức phù hợp cho cơ chế và đời sống, Rider Heisei khi có chất liệu hữu ích; ghi rõ phần nguồn nêu và phần Ashborne phát triển. Không dùng tên loài để tự suy giải phẫu, không nhập nguyên mẫu hoặc bộ Ấn Thú cũ.

**Triển khai ngày 07/12/2026:** đã phát triển và được người dùng duyệt 37 loài phủ cả tám nhánh cùng bốn đường riêng từ tầng 2–3. Cộng Mạch mở đầu với tám loài; số loài từng nhánh tiếp tục mở theo khác biệt nội dung, không bắt mọi dòng có cùng số hậu duệ.

Lượt khung không tạo art, chốt hình thể, thêm luật thu phục, chỉ số hoặc đổi thẻ. Slime, Mimic, Linh hỏa, các chủng tộc và sinh vật bản địa đã có thiết lập riêng không tự được nhập vào một dòng Quái Cổ chỉ vì gần hình dáng/năng lực. Thủy Tổ bị phong ấn không khiến mọi hậu duệ bị phong ấn; trạng thái hiện tại của các cá thể đầu nguồn đã chốt giữ nguyên.

### Tầng 5 — dàn loài hậu duệ hiện đại đã chốt — 07/12/2026

**Duyệt ngày 07/12/2026:** người dùng xác nhận “Ok chốt mấy cái đã bàn bên trên nha”, chốt **37 loài hậu duệ tầng 5**: 33 loài thuộc tám nhánh ban đầu và bốn loài theo các đường riêng từ Chân Khuôn, Trì Tức, Chấp Khế, Phân Giới. Phạm vi gồm **tên loài, quan hệ quy dòng, dạng tồn tại ở cấp concept, cơ chế còn kế thừa/thích nghi và phần mất đi, đời sống–sinh cảnh, mức gặp, truyền đời và giới hạn** đã trình bày. Đồng thời chốt **tám quan hệ cùng sống với cư dân** và các lợi ích nhận lại/giới hạn/dấu sinh hoạt của Ủ Than, Gặm Rỉ, Đáp Hiệu, Niêm Nang, Thính Thổ, Thính Lôi, Vá Mạch, Canh Giấc. Đây là dàn mở đầu, không phải tổng loài cuối cùng. **40 dòng Thủy Tổ đã chốt giữ nguyên; 37 loài hậu duệ không được cộng vào tổng này.** Giải phẫu/tạo hình chi tiết, dấu hiện diện, bố cục cảnh art, bản đồ/cõi cụ thể, các danh tính còn mở, chỉ số và hiệu ứng thẻ tiếp tục chưa chốt.

**Cách đọc:** tên dưới đây là tên loài đã chốt, không phải tên cá thể Thủy Tổ mới. Mỗi loài quy về một dòng đầu nguồn để thiết kế quan hệ bên trong khung cụm; chưa dựng đầy đủ các đời trung gian hoặc ép các cạnh giữa tầng trên thành quan hệ cha–con trực tiếp. Phần dạng sống chỉ xác định hướng tồn tại/chức năng ở mức concept, chưa chốt giải phẫu, bóng dáng, dấu hiện diện hoặc bản phác.

**Phạm vi:** phần còn kế thừa, phần mất đi/không có, đời sống–sinh cảnh, truyền đời và giới hạn được ghi riêng. Một số loài mất hẳn quyền năng nổi bật của tổ tiên. Các khả năng cảm nhận, vận động hoặc cấu trúc sống còn lại không đồng nghĩa chúng giữ nguyên quyền năng cổ. Những mô tả nguồn nuôi và truyền đời mới bên dưới là nội dung Ashborne đã được duyệt, chưa sửa thiết lập của cá thể đầu nguồn.

**Bối cảnh hiện tại — làm rõ 07/12/2026:** người dùng xác định Quái Cổ không còn là chủ của thế giới và yêu cầu một số loài tầng 5 có quan hệ cộng sinh/cùng sống với cư dân. Phần bổ sung chọn tám loài có sẵn; quan hệ được ghi trong từng hồ sơ và tổng hợp ở cuối mục. Sau lượt thảo luận, người dùng đã duyệt riêng dàn 37 loài và tám quan hệ này. Không áp mô-típ thuần hóa/cộng sinh lên toàn bộ tầng 5.

#### Nguồn đối chiếu cho lượt thiết kế

Nguồn được dùng để kiểm tra cơ chế, dạng tồn tại, sinh cảnh và tập tính có thể xác nhận. Các stat block không cung cấp đủ mẫu ăn, tổ và vòng đời cho toàn bộ loài; những phần không được nguồn nêu được phát triển rõ ràng thành **nội dung Ashborne đã chốt theo phạm vi đầu mục**, không gọi là tập tính chuẩn D&D.

| Mã | Nguồn đã đọc | Điều nguồn nêu và giới hạn sử dụng |
| --- | --- | --- |
| **T** | [Treant — Basic Rules 2014](https://www.dndbeyond.com/monsters/17037-treant) | Cây sống có thể làm cây khác cử động; habitat rừng. Chuyển dưỡng chất, mầm và đời sống liên căn là thiết kế Ashborne. |
| **G** | [Galeb Duhr — encounter chính thức D&D Beyond, 2020](https://www.dndbeyond.com/posts/780-encounter-of-the-week-death-from-above) | Đá sống làm đá quanh cử động và lăn. Dinh dưỡng khoáng, bồi mầm và mất cộng hưởng là thiết kế Ashborne. |
| **K** | [Kraken — Basic Rules 2014](https://www.dndbeyond.com/monsters/16940-kraken) | Có ảnh hưởng vùng nước quanh hang. Dấu hóa học, săn theo vệt và hấp thu qua tiếp xúc là thiết kế Ashborne. |
| **L** | [Shambling Mound — Basic Rules 2014](https://www.dndbeyond.com/monsters/17011-shambling-mound) | Hấp thu điện để phục hồi, habitat rừng/đầm. Nguồn không xác nhận Thính Lôi hoặc mọi sinh vật điện miễn sét. |
| **S** | [Stirge — Basic Rules 2014](https://www.dndbeyond.com/monsters/17023-stirge) | Bám và hút máu, có thể rời mục tiêu. Vòng đời, chất kích thích và kiểu nuôi của các loài mới là Ashborne. |
| **R** | [Rust Monster — Basic Rules 2014](https://www.dndbeyond.com/monsters/17001-rust-monster) | Nhận mùi và ăn mòn kim loại chứa sắt. Dùng vật liệu vá khung là thiết kế Ashborne, không lấy chỉ số hoặc mẫu hình bọ nguyên bản. |
| **U** | [Unicorn — Basic Rules 2014](https://www.dndbeyond.com/monsters/17042-unicorn) | Dịch chuyển cùng đối tác tự nguyện và chữa/giải độc. Dẫn Khe giới hạn neo; Chậm Độc chỉ trì hoãn, không phải chữa như nguồn. |
| **B** | [Creature Stat Blocks — Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks) | Raven bắt chước âm; Harpy mê hoặc; Mimic đổi dạng; Troll tái tạo; Mummy Lord neo tim; Shield Guardian liên kết/lưu phép; Homunculus thần giao; Darkmantle tạo tối; Giant Badger đào; Giant Bat cảm nhận không nhìn; Water Elemental thân nước; Chimera tổ hợp chức năng; Flesh Golem giữ dạng. |
| **W** | [Gene Dopant — Toei, W TV](https://www.kamen-rider-official.com/zukan/phantoms/1361) | Thao tác/tái tổ hợp đối tượng. Chỉ đối chiếu sự khác nhau giữa đổi cấu trúc và đổi quyền năng, không nhập DNA mixer hoặc Memory. |

Các mã **B:tên** trỏ tới sinh vật tương ứng trong nguồn B. Những nguồn Rider khác đã ghi trong hồ sơ đầu nguồn tiếp tục là chất liệu của dòng gốc; hậu duệ kế thừa dòng, không phải mỗi loài có một lần lai D&D–Rider mới. Không nhập lại danh mục Ấn Thú cũ, phả hệ D&D hoặc bộ hình mẫu đã có của Slime/Mimic/Linh hỏa.

**Nguồn bổ sung cho quan hệ với cư dân — 07/12/2026:**

| Mã | Nguồn đã đọc | Điều dùng để đối chiếu |
| --- | --- | --- |
| **C1** | [Mastiff — Basic Rules 2014](https://www.dndbeyond.com/monsters/16953-mastiff) | Nguồn mô tả huấn luyện canh gác, săn và quan hệ với cư dân; dùng để xét học tín hiệu và chăm sóc, không trao năng lực chó cho loài khác. |
| **C2** | [Mounts and Vehicles — Basic Rules 2014](https://www.dndbeyond.com/sources/dnd/basic-rules-2014/equipment#MountsandVehicles) | Sinh vật có thể giúp vận chuyển; nuôi/chỗ nghỉ và đôi khi thương lượng là phần quan hệ. Không nhập giá, tải, luật cưỡi hoặc coi tám loài mới là thú cưỡi. |
| **C3** | [Homunculus — Basic Rules 2014](https://www.dndbeyond.com/monsters/16926-homunculus) | Bản 2014 có truyền cảm nhận và giao tiếp qua liên kết. Phân biệt với bản 2024 ở nguồn B; Canh Giấc chỉ chia nghe theo giới hạn riêng, không nhập liên kết vô hạn cùng cõi. |

Nguồn xác nhận các mô-típ quan hệ có thể đối chiếu; tám cách cùng sống, lợi ích đổi lại và dấu sinh hoạt bên dưới là **nội dung Ashborne đã chốt ngày 07/12/2026**, không phải tập tính canon của những loài D&D được dẫn.

#### Danh mục và số lượng đã chốt

| Nhánh / đường phát triển | Số loài đề xuất | Tên loài |
| --- | --- | --- |
| **Cộng Mạch** | 8 | Hành Căn, Tụ Căn, Cuộn Thạch, Tĩnh Nham, Vệt Uyên, Nanh Sâu, Tích Lân, Thính Lôi. |
| **Vọng Thanh** | 3 | Vọng Tước, Lạc Ca, Thính Thổ. |
| **Khuyết Thể** | 4 | Gặm Rỉ, Ủ Than, Khép Vỏ, Đáp Hiệu. |
| **Quy Sinh** | 3 | Miên Giáp, Hoàn Nụ, Liền Da. |
| **Thiên Diện** | 4 | Mượn Mặt, Ẩn Bì, Xếp Cốt, Lưỡng Lộ. |
| **Khế Chủ** | 3 | Dẫn Khe, Gánh Sẹo, Niêm Nang. |
| **Thiên Kỳ** | 3 | Chạng Vũ, Nguyệt Nhĩ, Phóng Lưu. |
| **Tá Mệnh** | 5 | Vá Mạch, Huyết Mồi, Lệch Chi, Thoát Nang, Canh Giấc. |
| **Các đường hậu duệ riêng từ tầng 2–3** | 4 | Giữ Dáng, Chậm Độc, Hẹn Ấn, Lặng Mạc. |

#### Hồ sơ loài đã chốt

##### Cộng Mạch

**1. Hành Căn — hậu duệ dòng Cổ Căn**

- **Dạng sống:** Mộc thể di động, mang mầm cùng dòng.
- **Còn kế thừa / thích nghi:** Chỉ chuyển nước và dưỡng chất qua tiếp xúc rễ với mầm đang nuôi; có thể tự nhổ rễ để đổi chỗ.
- **Không còn / không có:** Mất nối cảm nhận diện rộng và đánh thức gỗ khác; không điều động cả rừng.
- **Đời sống và mức gặp:** Tìm đất ẩm ở khoảng rừng sáng, dừng lâu để lấy nguồn nuôi; tránh tranh đất bằng cách mang mầm rời đi. Khá thường gặp ở rừng phù hợp.
- **Truyền đời:** Mầm đủ dự trữ mới tách; mỗi mầm thành cá thể có ý chí riêng.
- **Giới hạn:** Di chuyển làm ngừng lấy dưỡng chất; rễ nuôi đứt khiến mầm non suy, ghép sang cây lạ thường thất bại.
- **Đối chiếu:** T. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**2. Tụ Căn — hậu duệ dòng Cổ Căn**

- **Dạng sống:** Mộc thể định cư sống thành cụm nhiều cá thể.
- **Còn kế thừa / thích nghi:** Liên rễ với ít đồng loại gần nhau để chia nguồn nuôi, giữ một phần Liên Sinh.
- **Không còn / không có:** Không có bản ngã chung, không chia mọi giác quan hoặc khiến cây ngoài cụm cử động.
- **Đời sống và mức gặp:** Bám đất nghèo thành từng ổ, phần ngoài nhận nắng nuôi phần khuất; cạnh tranh với ổ khác. Gặp thành đám ở đất phù hợp, không phủ mọi khu rừng.
- **Truyền đời:** Mầm phát quanh cá thể mẹ rồi tự lập; nối rễ không biến chúng thành một cơ thể.
- **Giới hạn:** Độc và bệnh có thể lan theo rễ; cắt nối làm cá thể phụ thuộc thiếu nguồn nuôi.
- **Đối chiếu:** T. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**3. Cuộn Thạch — hậu duệ dòng Sơn Cốt**

- **Dạng sống:** Khoáng thể di động giữ các phần thân thành một khối.
- **Còn kế thừa / thích nghi:** Dồn lực qua các phần khoáng còn chạm nhau để khép thân và lăn qua nền dốc.
- **Không còn / không có:** Mất vận hành đá ngoài thân và chia thành nhiều thân hoạt động riêng.
- **Đời sống và mức gặp:** Lấy khoáng từ nước rỉ ở sườn núi; lăn để thoát hoặc đổi bãi, thường tránh giao tranh kéo dài. Phân bố từng túi địa tầng.
- **Truyền đời:** Chỉ phần thân được nuôi đủ cấu trúc tích lực mới tách thành con; mảnh vỡ thông thường không sống.
- **Giới hạn:** Lăn giỏi nhưng khó dừng trên dốc xấu; thiếu vật liệu phù hợp khiến các phần thân lỏng dần.
- **Đối chiếu:** G. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**4. Tĩnh Nham — hậu duệ dòng Sơn Cốt**

- **Dạng sống:** Khoáng thể thân liền, vận động chậm.
- **Còn kế thừa / thích nghi:** Chỉ còn cấu trúc sống tích lực để duy trì chính cơ thể; đã mất quyền năng Phân Thân.
- **Không còn / không có:** Không cộng hưởng với đá khác, không chia sát thương hoặc tạo đá sống.
- **Đời sống và mức gặp:** Bám vách ẩm, lấy khoáng hòa tan và dịch chuyển khi mặt đá khô. Cư dân dễ tưởng là đá thường; không có vai trò canh núi mặc định.
- **Truyền đời:** Bồi một phần thân thành mầm có cấu trúc sống riêng rồi mới rời mẹ.
- **Giới hạn:** Sinh trưởng chậm, chịu nứt kém; không là đá bất hoại hoặc nguồn tạo đá sống vô tận.
- **Đối chiếu:** G. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**5. Vệt Uyên — hậu duệ dòng Uyên Mẫu**

- **Dạng sống:** Hải thú săn phối hợp theo dấu trong nước.
- **Còn kế thừa / thích nghi:** Chất tiết tạo vệt ngắn để nhận hướng di chuyển và báo vị trí con mồi cho đồng loại gần.
- **Không còn / không có:** Mất rút sinh lực, gọi toàn dòng và đánh dấu một vùng biển lớn.
- **Đời sống và mức gặp:** Săn cá nhỏ theo nhóm ở khe rạn khuất dòng; đồng loại nhận dấu nhưng có thể tranh phần ăn. Gặp cục bộ tại rạn phù hợp.
- **Truyền đời:** Ấu thể lớn bằng thức ăn thật, học nhận dấu của nhóm; không lệ thuộc sinh lực của Uyên Mẫu.
- **Giới hạn:** Dòng chảy mạnh xóa vệt; dấu giả và nhiễu khiến nhóm mất dấu con mồi.
- **Đối chiếu:** K. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**6. Nanh Sâu — hậu duệ dòng Uyên Mẫu**

- **Dạng sống:** Hải thú săn đơn độc ở nước tối.
- **Còn kế thừa / thích nghi:** Giữ hấp thu một phần sinh lực qua tiếp xúc bám trên con mồi sống, giúp duy trì cuộc săn.
- **Không còn / không có:** Không tạo vùng Huyết Triều, không gọi đàn hoặc cảm nhận khắp vùng nước.
- **Đời sống và mức gặp:** Đợi con mồi ở hốc sâu và vẫn phải ăn vật chất; tranh chỗ với đồng loại. Hiếm gặp gần mặt nước.
- **Truyền đời:** Con non tách khỏi nơi sinh khi tự kiếm ăn được; nguồn nuôi không nối về Thủy Tổ.
- **Giới hạn:** Phải giữ tiếp xúc nên dễ bị phản công; con mồi quá lớn hoặc đã chết không cung cấp tác dụng ấy.
- **Đối chiếu:** K,S. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**7. Tích Lân — hậu duệ dòng Lôi Thai**

- **Dạng sống:** Sinh vật tích điện di động ở vùng ẩm.
- **Còn kế thừa / thích nghi:** Nhận điện qua tiếp xúc, lưu một lượng nhỏ để hỗ trợ hoạt động và phóng một đợt ngắn sát thân.
- **Không còn / không có:** Không nối các mảnh sống thành mạng ngoài thân, không hút mọi tia sét an toàn hoặc tăng trưởng liên tục.
- **Đời sống và mức gặp:** Ăn sinh vật nhỏ, tìm điểm nạp sau giông rồi rời đi; không canh sét như một sinh vật có ý thức tôn giáo. Gặp cục bộ ở đất ẩm giàu nguồn nạp.
- **Truyền đời:** Mầm từ mô sinh trưởng phải được nuôi đủ trước khi tách; một cú phóng không tự sinh con.
- **Giới hạn:** Điện quá mức vẫn gây thương tổn; xả nhiều làm suy và cần ăn/nghỉ/nạp lại.
- **Đối chiếu:** L. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**8. Thính Lôi — hậu duệ dòng Lôi Thai**

- **Dạng sống:** Hậu duệ sống ở nước nông, thiên cảm nhận.
- **Còn kế thừa / thích nghi:** Còn mô nhạy điện để nhận chuyển động con mồi gần; đã mất cơ chế Nạp Sinh làm nguồn nuôi.
- **Không còn / không có:** Không tích điện lớn, phóng điện hoặc lấy sét để hồi phục.
- **Đời sống và mức gặp:** Kiếm mồi trong bùn đục bằng tín hiệu gần; quần thể ở một số bến chài quen sống gần người và thuyền nhỏ. Nguồn nuôi đến từ thức ăn, không phải điện.
- **Truyền đời:** Sinh con bằng các mầm mô được thân mẹ nuôi rồi tách; con phải học kiếm mồi riêng.
- **Giới hạn:** Nhiễu điện làm khó định hướng; nơi nhiều sinh vật chuyển động dễ gây nhận nhầm.
- **Đối chiếu:** L. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.
- **Hỗ trợ cư dân:** Cư dân bến chài học đọc phản ứng tìm mồi của cá thể quen để chọn chỗ đánh bắt gần; không nhận bản đồ đàn cá bằng thần giao.
- **Đổi lại và cách cùng sống:** Bến có chỗ nghỉ nước nông không giăng lưới, phần thức ăn phù hợp và người chăm quen; cá thể vẫn tự săn, không phải cứ thả xuống là phục vụ.
- **Giới hạn quan hệ:** Nhiễu và nhiều chuyển động làm báo sai; không chỉ chính xác cá, người hay vật kim loại từ xa. Không nhốt để ép dò mồi liên tục.
- **Dấu sinh hoạt tại khu dân cư:** Một góc bến để trống dụng cụ đánh bắt cho cá thể nghỉ; người đi chài phân biệt tín hiệu đang săn với tín hiệu hoảng. Đối chiếu quan hệ: C1,C2.

##### Vọng Thanh

**9. Vọng Tước — hậu duệ dòng Tàng Âm**

- **Dạng sống:** Sinh vật nhỏ phát âm, sống ở tán và hốc cao.
- **Còn kế thừa / thích nghi:** Ghi rồi lặp vài chuỗi âm ngắn để gọi bạn, báo nguy hoặc đánh lạc hướng.
- **Không còn / không có:** Không lưu kho tiếng qua nhiều đời, không hiểu lời người chỉ vì lặp được.
- **Đời sống và mức gặp:** Ăn quả nhỏ và động vật nhỏ; dùng âm quen đánh dấu chỗ trú, có thể vô tình nhại tiếng của kẻ săn nó. Khá thường gặp ven rừng.
- **Truyền đời:** Con học mẫu âm từ cá thể chăm nuôi; phần năng lực ghi âm truyền cùng cơ thể, nội dung phải học lại.
- **Giới hạn:** Kho âm nhanh bị ghi đè; tiếng méo hoặc lặp sai ngữ cảnh có thể làm lộ tổ.
- **Đối chiếu:** B:Raven. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**10. Lạc Ca — hậu duệ dòng Dụ Ca**

- **Dạng sống:** Sinh vật gọi âm để gom nhóm và làm con mồi phân tâm.
- **Còn kế thừa / thích nghi:** Một nhịp gọi khiến mục tiêu phù hợp chú ý hoặc chần chừ rất ngắn khi nghe rõ.
- **Không còn / không có:** Không buộc mục tiêu đi xa, bỏ mọi cảnh giác hoặc chấp hành lời nói.
- **Đời sống và mức gặp:** Sống ven bụi và bờ đá, thay phiên gọi khi kiếm ăn; không phải mọi đối tượng nghe đều bị ảnh hưởng. Có nhóm nhỏ gần nguồn thức ăn.
- **Truyền đời:** Con non học đúng nhịp trước khi rời ổ, không tự có tiếng gọi hoàn hảo ngay lúc sinh.
- **Giới hạn:** Cần duy trì âm; gió/nhiễu che tiếng, đau hoặc đe dọa rõ phá hiệu lực.
- **Đối chiếu:** B:Harpy. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**11. Thính Thổ — hậu duệ dòng Trầm Hống**

- **Dạng sống:** Sinh vật đào trú, thiên cảm nhận nền.
- **Còn kế thừa / thích nghi:** Nhận rung truyền qua đất tiếp xúc để tránh thú lớn và tìm mồi gần.
- **Không còn / không có:** Đã mất phát chấn phá đá; tiếng gọi thông thường không mang Chấn Mạch.
- **Đời sống và mức gặp:** Đào ở đất kết dính, ăn sinh vật nhỏ trong đất; một số quần thể sống sát khu khai thác hoặc đường hầm có cư dân chăm. Dừng vận động để nghe rung gần.
- **Truyền đời:** Con non phát triển cảm nhận khi các phần tiếp xúc nền trưởng thành, sống riêng sau kỳ được nuôi.
- **Giới hạn:** Rễ động, mưa và nhiều bước chân gây nhiễu; nền rời hoặc mất tiếp xúc làm giảm nhận biết.
- **Đối chiếu:** B:GiantBadger. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.
- **Hỗ trợ cư dân:** Cư dân làm mỏ/đường hầm quan sát phản ứng với chuyển động lạ gần nền; có thể học một dấu báo động quen trong phạm vi cảm nhận.
- **Đổi lại và cách cùng sống:** Giữ một phần đất trú thích hợp, nguồn ăn và kỳ yên để nghe; tránh phá toàn bộ hang và đuổi sạch con mồi nhỏ.
- **Giới hạn quan hệ:** Không dò được mọi quặng hoặc dự báo sập hầm chắc chắn; tiếng đục, bước chân và nền rời gây nhiễu. Phản ứng phải được người chăm hiểu đúng.
- **Dấu sinh hoạt tại khu dân cư:** Có khoảng nền yên cạnh chỗ trú để người làm hầm quan sát, không gõ ồn mọi lúc hoặc xem cá thể như lời bảo đảm an toàn. Đối chiếu quan hệ: C1,C2.

##### Khuyết Thể

**12. Gặm Rỉ — hậu duệ dòng Phệ Thiết**

- **Dạng sống:** Sinh vật cần kim loại để duy trì khung sống.
- **Còn kế thừa / thích nghi:** Làm rã chậm phần kim loại chứa sắt dễ xử lý rồi dùng lượng phù hợp vá khung.
- **Không còn / không có:** Không lấy phép của đồ dùng, làm rã mọi hợp kim hoặc dựng thân bằng vật liệu bất kỳ.
- **Đời sống và mức gặp:** Lần theo bãi khoáng và vụn sắt; một số quần thể sống quanh xưởng rèn có bãi vật liệu riêng và khe trú khô. Sắt dễ xử lý là vật liệu vá khung.
- **Truyền đời:** Mầm nhận một phần khung sống và tiếp tục bồi vật liệu; đống sắt vụn tự nó không sinh cá thể.
- **Giới hạn:** Nguồn nuôi và vật liệu khác nhau; khung thiếu kim loại sẽ yếu dù nó vừa ăn no.
- **Đối chiếu:** R. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.
- **Hỗ trợ cư dân:** Xưởng rèn để cá thể dùng dần phần vụn sắt bỏ phù hợp, giảm lượng vật liệu rỉ nhỏ tích trong bãi; quá trình vẫn chậm và hữu hạn.
- **Đổi lại và cách cùng sống:** Phân riêng vụn sắt dùng được khỏi đồ đang dùng, cấp nguồn ăn thật và chỗ trú khô; không coi kim loại là đủ mọi nhu cầu sống.
- **Giới hạn quan hệ:** Không luyện sắt sạch, lấy phép từ đồ dùng hoặc xử lý mọi phế liệu. Đói hay thả lẫn đồ dễ khiến nó làm hỏng dụng cụ tốt.
- **Dấu sinh hoạt tại khu dân cư:** Xưởng có bãi ăn rỉ riêng và kho dụng cụ tách biệt; người chăm quen nhu cầu vật liệu chứ không chỉ ném rác vào ổ. Đối chiếu quan hệ: C1,C2.

**13. Ủ Than — hậu duệ dòng Tàn Tức**

- **Dạng sống:** Sinh vật giữ mồi nhiệt trong cơ thể.
- **Còn kế thừa / thích nghi:** Duy trì một mồi tương hợp ở công suất thấp, dùng nhiệt gần thân để tự vệ và giữ mô hoạt động.
- **Không còn / không có:** Mất phóng lửa xa và truyền nhiệt mạnh; tắt hẳn vẫn không tự nhóm lại.
- **Đời sống và mức gặp:** Ăn nguồn nuôi phù hợp ở chỗ khô có điểm mồi; một số nhóm sống trong hốc ủ cạnh bếp của cư dân miền lạnh, nhận chăm sóc qua nhiều mùa.
- **Truyền đời:** Mầm non nhận mồi bằng tiếp xúc từ cá thể đang hoạt động sau khi cơ thể đủ sức giữ.
- **Giới hạn:** Mồi không thay thức ăn; ngập nước hoặc thiếu nguồn nuôi có thể làm tắt. Nhóm lại chỉ được khi thân còn sống.
- **Đối chiếu:** B:FireElemental. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.
- **Hỗ trợ cư dân:** Nhiệt yếu sát thân giúp duy trì điểm ủ ấm và bảo toàn một mồi tương hợp đang có cho bếp nhỏ; chưa đủ thay lò nung hoặc sưởi cả nhà.
- **Đổi lại và cách cùng sống:** Hốc nghỉ khô được che gió/nước, nguồn nuôi, chỗ giữ mồi và thời gian nghỉ; cư dân chăm mầm khi cá thể mẹ đang suy.
- **Giới hạn quan hệ:** Không tự nhóm mồi khi tắt hẳn, không tạo nhiệt vô hạn; kéo đi dùng liên tục hoặc để ướt có thể giết cá thể.
- **Dấu sinh hoạt tại khu dân cư:** Một hốc ủ đặt cạnh bếp, gần nơi sinh hoạt nhưng có khoảng riêng cho cá thể rút vào; lứa nhỏ được chăm để qua mùa lạnh. Đối chiếu quan hệ: C2.

**14. Khép Vỏ — hậu duệ dòng Hư Hài**

- **Dạng sống:** Sinh vật cần một thân chứa đã chuẩn bị.
- **Còn kế thừa / thích nghi:** Kết tụ và vận hành trong một loại thân chứa kín phù hợp suốt phần lớn đời.
- **Không còn / không có:** Mất chuyển thân linh hoạt, không chiếm mọi đồ vật hoặc điều khiển nhiều vỏ.
- **Đời sống và mức gặp:** Lấy dưỡng chất qua phần mở có kiểm soát, tìm khoáng và vật liệu để vá vỏ; sống quanh bãi vật liệu tự nhiên. Không phải Mimic ngụy trang rương.
- **Truyền đời:** Mầm chỉ tách khi có vỏ nhỏ đủ kín và phần sống đủ ổn định; vỏ rỗng không tự thành con.
- **Giới hạn:** Vỏ vỡ làm phần sống thất thoát; không thể bỏ vỏ để chạy tự do vô thời hạn.
- **Đối chiếu:** B:WaterElemental. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**15. Đáp Hiệu — hậu duệ dòng Vô Lệnh**

- **Dạng sống:** Tạo vật sống có ý chí, cần tín hiệu phát động.
- **Còn kế thừa / thích nghi:** Nhận một mục tiêu trực tiếp mà nó đồng ý để vận động chủ động, tự tìm cách hoàn tất trong hiểu biết hạn chế.
- **Không còn / không có:** Không tự phát nhiệm vụ cho mình, không nghe lệnh là bị sở hữu và không dùng lệnh vô hạn để mở mọi hoạt động.
- **Đời sống và mức gặp:** Có thể gắn bó với hộ gia đình hoặc nhóm thợ qua các tín hiệu và mục tiêu đã học; hết nhiệm vụ thì nghỉ, vẫn suy xét. Hiếm nơi không có đối tác phát động.
- **Truyền đời:** Mầm bồi từ cấu trúc sống của cá thể trước; chuyển hóa/sinh trưởng tự duy trì không phải vận động chủ động được miễn điều kiện.
- **Giới hạn:** Không nhận được mục tiêu phù hợp thì không tự đi kiếm ăn; có thể từ chối tín hiệu nguy hiểm hoặc không hiểu.
- **Đối chiếu:** B:ShieldGuardian. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.
- **Hỗ trợ cư dân:** Hỗ trợ việc nhẹ hữu hạn theo khả năng thân, như đưa vật nhỏ tới một điểm quen hoặc lặp một lượt sắp đồ đã học; việc cụ thể còn cần khớp giải phẫu khi phác.
- **Đổi lại và cách cùng sống:** Mục tiêu rõ và có điểm kết thúc, nguồn nuôi/vật liệu chăm thân và kỳ nghỉ; quan hệ lâu dài giúp cả hai hiểu tín hiệu của nhau.
- **Giới hạn quan hệ:** Có quyền không nhận việc không hiểu/nguy hiểm; lệnh vô hạn không mở vận động tự do. Năng lực hiểu mục tiêu không thành hiểu mọi ngôn ngữ.
- **Dấu sinh hoạt tại khu dân cư:** Hộ/người thợ dùng một bộ tín hiệu quen, có chỗ nghỉ riêng; Đáp Hiệu có thể là bạn cùng sống lâu năm thay vì một công cụ vô danh. Đối chiếu quan hệ: C1,C2.

##### Quy Sinh

**16. Miên Giáp — hậu duệ dòng Tịch Tủy**

- **Dạng sống:** Sinh vật có kỳ bảo tồn dài trong nơi trú.
- **Còn kế thừa / thích nghi:** Giảm nhu cầu sống để qua một kỳ hạn/rét và hồi phục chậm bằng dự trữ.
- **Không còn / không có:** Không dựng lại thân chết, chữa mọi thương tích hoặc vừa ngủ vừa chiến đấu.
- **Đời sống và mức gặp:** Tích thức ăn trước kỳ cạn, chọn chỗ khô ổn định để nằm; hoạt động tập trung khi nguồn nuôi trở lại. Có thể thường gặp theo mùa nhưng khó thấy lúc ngủ.
- **Truyền đời:** Con phải lớn đủ dự trữ trước kỳ ngủ đầu, không thể dùng giấc ngủ thay toàn bộ giai đoạn nuôi.
- **Giới hạn:** Thiếu dự trữ hoặc bị đánh thức liên tiếp có thể chết; tổn thương trực tiếp vẫn tác động.
- **Đối chiếu:** B:GiantBadger. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**17. Hoàn Nụ — hậu duệ dòng Hoàn Hài**

- **Dạng sống:** Hậu duệ hiếm còn giữ một phần neo của cá thể.
- **Còn kế thừa / thích nghi:** Khi thân hoạt động chết, phần neo duy nhất còn sống có thể nuôi lại thân nhỏ qua một kỳ dài đủ nguồn nuôi.
- **Không còn / không có:** Không hồi sinh tức thì, lấy xác khác, nhân bản bản ngã hoặc trở lại mạnh hơn.
- **Đời sống và mức gặp:** Trú gần ổ vật chất dự trữ đã tự chuẩn bị; phần neo dễ thành mồi nếu lộ. Chỉ gặp ở sinh cảnh đủ ổn định.
- **Truyền đời:** Cá thể con được nuôi thành mầm có dấu riêng khi thân mẹ đang sống; tái dựng của phần neo vẫn là cùng cá thể.
- **Giới hạn:** Hủy neo là chết hẳn; lúc dựng thân không tự đi săn, có thể mất ký ức gần và cần lớn lại.
- **Đối chiếu:** B:MummyLord. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**18. Liền Da — hậu duệ dòng Hoàn Hài**

- **Dạng sống:** Loài đã mất khả năng trở lại sau chết.
- **Còn kế thừa / thích nghi:** Chỉ giữ phục hồi mô ngoài theo cùng khuôn thân khi còn sống.
- **Không còn / không có:** Không còn neo để dựng lại toàn thân; chết là kết thúc cá thể.
- **Đời sống và mức gặp:** Kiếm nguồn thức ăn giàu dưỡng chất ở bãi ẩm, rút vào chỗ kín sau bị thương. Có thể khá thường gặp, không bị mặc định là undead.
- **Truyền đời:** Sinh mầm có dấu cá thể riêng; mảnh mô rơi ra trong lúc lành không thành bản sao.
- **Giới hạn:** Thương sâu vẫn giết được, thiếu ăn làm lành chậm; không tăng sức bằng bị thương nhiều.
- **Đối chiếu:** B:Troll. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

##### Thiên Diện

**19. Mượn Mặt — hậu duệ dòng Bách Tướng**

- **Dạng sống:** Sinh vật có thể đổi một phần diện mạo.
- **Còn kế thừa / thích nghi:** Bắt chước những nét đã quan sát của cá thể có khung thân gần mình; dùng để tránh đối đầu hoặc lẫn trong nhóm.
- **Không còn / không có:** Không đổi toàn bộ loài, sao trang bị, ký ức, giọng và kỹ năng cùng lúc.
- **Đời sống và mức gặp:** Kiếm ăn ở rìa nhóm sinh vật tương hợp, học cử động bằng quan sát; thường lộ khi phải dùng hành vi chưa biết. Không mặc định cải trang người.
- **Truyền đời:** Con lớn lên mang dạng gốc, chỉ học dáng mượn qua trải nghiệm.
- **Giới hạn:** Dáng sai tỷ lệ khó giữ, mệt hoặc bị ép vận động phức tạp dễ lộ nét gốc.
- **Đối chiếu:** B:Mimic. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**20. Ẩn Bì — hậu duệ dòng Vạn Bì**

- **Dạng sống:** Sinh vật chuyên mô phỏng bề mặt sinh cảnh.
- **Còn kế thừa / thích nghi:** Đổi màu, độ nhám và độ phản sáng trong một khoảng phù hợp để giấu thân.
- **Không còn / không có:** Không hóa thật thành đá/kim loại, đổi cấu trúc nội tạng hoặc có mọi kiểu phủ.
- **Đời sống và mức gặp:** Rình mồi nhỏ ở nền quen, chọn chỗ nghỉ khớp lớp phủ; thay môi trường làm ngụy trang kém. Tần suất tùy sinh cảnh.
- **Truyền đời:** Con phát triển lớp phủ theo nguồn nuôi qua kỳ lớn, không tự đổi thành biến thể mới chỉ vì chuyển vùng.
- **Giới hạn:** Bề mặt chỉ che quan sát, không che mùi/rung; thiếu vật liệu phù hợp làm lớp phủ yếu.
- **Đối chiếu:** B:Mimic. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**21. Xếp Cốt — hậu duệ dòng Nghịch Cốt**

- **Dạng sống:** Sinh vật thích nghi cấu trúc trong giai đoạn lớn.
- **Còn kế thừa / thích nghi:** Chỉ sắp lại một phần mô chịu lực ở những kỳ trưởng thành nhất định theo sức ép đã trải qua.
- **Không còn / không có:** Thân trưởng thành mất tái cấu trúc linh hoạt và không học miễn nhiễm qua mỗi đòn.
- **Đời sống và mức gặp:** Con non lớn trong khe có tải/độ dốc phù hợp, trưởng thành giữ cấu trúc riêng để kiếm ăn. Quần thể khác nơi có thể khác dáng nhưng chưa tự tách loài.
- **Truyền đời:** Sinh con có khả năng định dạng trong kỳ lớn; cấu trúc bố mẹ không được sao nguyên như ký ức.
- **Giới hạn:** Phương án chịu lực tốt có thể chậm hơn; chọn cấu trúc không hợp sinh cảnh khó sửa khi trưởng thành.
- **Đối chiếu:** B:Troll. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**22. Lưỡng Lộ — hậu duệ dòng Hợp Tướng**

- **Dạng sống:** Sinh vật mang tổ hợp di chuyển cố định qua bờ và nước.
- **Còn kế thừa / thích nghi:** Giữ hai nhóm chức năng vận động phối hợp để kiếm ăn và đổi chỗ giữa bờ dốc với vùng ngập.
- **Không còn / không có:** Mất học thêm cơ quan từ loài gặp sau khi trưởng thành; không ghép sức mạnh nhiều sinh vật.
- **Đời sống và mức gặp:** Kiếm mồi dọc bờ, trú nơi có đường xuống nước và đường thoát lên cao; không tối ưu hoàn toàn ở một môi trường. Gặp dọc sinh cảnh chuyển tiếp.
- **Truyền đời:** Con phát triển tổ hợp có sẵn trong kỳ lớn; không cần lấy bộ phận của con mồi.
- **Giới hạn:** Hai chức năng tranh nguồn nuôi và tạo gánh nặng; ra vùng nước trống hoặc nền quá dốc đều có bất lợi.
- **Đối chiếu:** B:Chimera. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

##### Khế Chủ

**23. Dẫn Khe — hậu duệ dòng Độ Uyên**

- **Dạng sống:** Sinh vật mở lối ngắn trong địa hình đã quen.
- **Còn kế thừa / thích nghi:** Giữ một đường qua rất hẹp giữa hai điểm đã khảo sát, đưa một đối tác tương hợp tự nguyện đi cùng.
- **Không còn / không có:** Không mở cổng Tam Giới, đi tới nơi chưa biết hoặc bảo đảm mọi hiểm nguy ở đầu kia.
- **Đời sống và mức gặp:** Di chuyển giữa những bãi kiếm ăn bị chia bởi khe khó vượt; đôi khi đổi đường qua lấy việc bảo vệ neo. Hiếm, không là dịch vụ mặc định của cư dân.
- **Truyền đời:** Con học và tích dấu tuyến riêng; không sinh ra đã biết toàn bộ đường của cá thể mẹ.
- **Giới hạn:** Điểm neo phải được giữ, tải và thời gian hữu hạn; loài có thể từ chối khi không đủ nguồn nuôi.
- **Đối chiếu:** U. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**24. Gánh Sẹo — hậu duệ dòng Thế Ách**

- **Dạng sống:** Sinh vật nhận một phần thương tổn theo giao ước hẹp.
- **Còn kế thừa / thích nghi:** Nhận một phần vết rách mới tương hợp từ đối tác đã nhận dấu vào chính mô mình.
- **Không còn / không có:** Không chuyển bệnh, độc, chết hoặc mọi dạng thương tổn; không chuyển tiếp sang kẻ không tham gia.
- **Đời sống và mức gặp:** Trao đổi với sinh vật có thể cấp nguồn ăn và giữ chỗ nghỉ; có thể bỏ hợp tác nếu điều kiện không được duy trì. Ít cá thể ở mỗi sinh cảnh.
- **Truyền đời:** Mầm chỉ phát triển khi thân đủ dự trữ; không sinh thêm con từ thương tích đã nhận.
- **Giới hạn:** Thương nhận vẫn là thương thật, cần ăn và thời gian lành; nhận quá sức có thể chết.
- **Đối chiếu:** B:ShieldGuardian. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**25. Niêm Nang — hậu duệ dòng Hàm Tàng**

- **Dạng sống:** Sinh vật có khoang bảo quản vật vô tri hữu hạn.
- **Còn kế thừa / thích nghi:** Giữ vật khô nhỏ bằng lớp niêm và nhận dấu trả vật theo tín hiệu đã học của bên gửi.
- **Không còn / không có:** Không giữ sinh vật sống/linh hồn, kho vô tận hoặc biết ai là chủ sở hữu đúng.
- **Đời sống và mức gặp:** Dùng khoang giữ vật trao đổi nguồn ăn với đối tác; một số cá thể gắn với người đưa tin, thương nhân đường dài hoặc người quản kho. Cất vật và ăn là hai chức năng riêng.
- **Truyền đời:** Con non chỉ bắt đầu giữ vật sau khi khoang đủ kín, học phân biệt vật gửi với thức ăn.
- **Giới hạn:** Niêm bị phá có thể hỏng vật; tín hiệu giả có thể lừa nếu thiết lập sơ sài, không có thần luật trừng phạt người lấy sai.
- **Đối chiếu:** B:ShieldGuardian. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.
- **Hỗ trợ cư dân:** Giữ ít thuốc khô, chứng vật hoặc vật vô tri nhỏ tránh ẩm trong một chặng; trả theo dấu đã học của đối tác.
- **Đổi lại và cách cùng sống:** Nguồn ăn phù hợp, chỗ nghỉ và chăm lớp niêm; đối tác phân biệt vật gửi với thức ăn, giữ quy ước nhận–trả ổn định.
- **Giới hạn quan hệ:** Không giữ hạt giống sống, sinh vật hay linh hồn; không phải kho vô hạn, chống trộm tuyệt đối hoặc người phán xét sở hữu. Bị thương vẫn hỏng vật.
- **Dấu sinh hoạt tại khu dân cư:** Người đồng hành dùng dấu nhận–trả riêng với cá thể mình quen, không mặc định mọi Niêm Nang chấp nhận cùng một dấu. Đối chiếu quan hệ: C1,C2.

##### Thiên Kỳ

**26. Chạng Vũ — hậu duệ dòng Lưỡng Quang**

- **Dạng sống:** Sinh vật thiên hoạt động lúc ánh sáng yếu.
- **Còn kế thừa / thích nghi:** Giữ một pha làm giảm ánh sáng sát thân để che chuyển động ngắn.
- **Không còn / không có:** Mất pha ngày làm lóa và không tạo bóng tối tuyệt đối hoặc biến mất.
- **Đời sống và mức gặp:** Săn động vật nhỏ ở rìa bóng, nghỉ khi sáng mạnh; di chuyển vẫn để lại mùi/rung. Gặp theo giờ ở sinh cảnh có nhiều chỗ che.
- **Truyền đời:** Con hình thành nhịp hoạt động qua trưởng thành, không biến pha chỉ bằng chui vào bóng.
- **Giới hạn:** Trường hẹp cần duy trì, bị rọi đủ mạnh vẫn lộ; thiếu nguồn nuôi thì thời gian che giảm.
- **Đối chiếu:** B:Darkmantle. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**27. Nguyệt Nhĩ — hậu duệ dòng Nguyệt Hành**

- **Dạng sống:** Sinh vật giữ nhịp cảm nhận theo kỳ trăng.
- **Còn kế thừa / thích nghi:** Giác quan nghe và khả năng phân biệt âm thay đổi theo kỳ sống gắn pha trăng.
- **Không còn / không có:** Mất tăng lực mạnh, không hóa loài khác, truyền nguyền qua cắn hoặc điều khiển trăng.
- **Đời sống và mức gặp:** Chọn kỳ nghe nhạy để tìm bạn và chuyển chỗ, kỳ kém nhạy trú kín hơn; không phải cứ trăng tròn là hung dữ. Gặp theo nhịp hoạt động.
- **Truyền đời:** Con thừa hưởng nhịp nhưng phải học các tín hiệu của quần thể.
- **Giới hạn:** Nghe nhạy cũng dễ quá tải; nhốt trong tối không xóa ngay chu kỳ của cơ thể.
- **Đối chiếu:** B:GiantBat. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**28. Phóng Lưu — hậu duệ dòng Trấn Triều**

- **Dạng sống:** Sinh vật dùng nước chuyển động để phóng thân.
- **Còn kế thừa / thích nghi:** Tích áp từ dòng nước qua cơ thể rồi xả một đợt ngắn để thoát hoặc bắt mồi.
- **Không còn / không có:** Không tạo dòng lớn, điều triều hoặc tự sinh nước; nhánh này thích nghi với sông qua nhiều thế hệ.
- **Đời sống và mức gặp:** Kiếm mồi ở khe dòng, trú ở hốc giảm lực; đổi chỗ khi lưu lượng thay. Có thể thường gặp trong một đoạn sông phù hợp.
- **Truyền đời:** Ấu thể lớn ở hốc dòng nhẹ rồi chuyển ra dòng mạnh khi đủ sức.
- **Giới hạn:** Nước lặng khó nạp, tích quá lâu gây tổn thương; ra cạn không dùng được cách phóng ấy.
- **Đối chiếu:** B:WaterElemental. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

##### Tá Mệnh

**29. Vá Mạch — hậu duệ dòng Song Mạch**

- **Dạng sống:** Cộng sinh thể nuôi một mảng mô hỗ trợ ngoài thân.
- **Còn kế thừa / thích nghi:** Nối với phần mô tương hợp để ổn định vết rách nhỏ và cùng gánh sức ép tại đó.
- **Không còn / không có:** Không vá mọi cơ quan, kéo người chết về hoặc làm tổn thương biến mất.
- **Đời sống và mức gặp:** Nhận dưỡng chất từ đối tác có mô tương hợp đã chấp nhận; một số cá thể được người chăm mô sống nuôi gần nơi chữa thương. Tách nghỉ sau khi mô lành.
- **Truyền đời:** Mầm phát triển bằng mô của chính cộng sinh thể, không là con lai với vật chủ.
- **Giới hạn:** Tách mạnh làm thương cả hai, thiếu ăn khiến nó rút nguồn nuôi quá mức; cần thời gian thiết lập.
- **Đối chiếu:** B:ShieldGuardian. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.
- **Hỗ trợ cư dân:** Hỗ trợ ổn định một mảng vết rách nhỏ trên cư dân tương hợp sau khi thiết lập nối; làm bạn đồng hành phục hồi theo từng ca, không phải miếng vá dùng một lần.
- **Đổi lại và cách cùng sống:** Nguồn nuôi khi đang nối, thời gian tự hồi phục và chỗ nghỉ giữa các lần; người chăm theo dõi cả phần mô của cộng sinh thể.
- **Giới hạn quan hệ:** Không chữa mọi cơ quan/bệnh/độc hoặc hồi sinh; không phải chủng cư dân nào cũng tương hợp. Tách mạnh và dùng quá sức gây hại cho cả hai.
- **Dấu sinh hoạt tại khu dân cư:** Nơi chăm thương có khu nuôi nghỉ cộng sinh thể; cá thể đang suy không được coi là vật phẩm có thể thay dùng liên tục. Đối chiếu quan hệ: C2.

**30. Huyết Mồi — hậu duệ dòng Xích Tủy**

- **Dạng sống:** Ký sinh thể dưỡng huyết, không ăn cảm xúc.
- **Còn kế thừa / thích nghi:** Rút dịch nuôi và tiết chất làm vật chủ dễ kiếm ăn hơn để có nguồn sống lâu.
- **Không còn / không có:** Mất phần cường hóa bộc phát rõ, không chiếm ý nghĩ/vận động hoặc tạo sức từ hư không.
- **Đời sống và mức gặp:** Bám lâu trên loài vật chủ phù hợp với lượng rút nhỏ; nhiều cá thể cùng bám vẫn có thể gây suy. Phân bố theo vật chủ.
- **Truyền đời:** Mầm phát triển từ ký sinh thể đủ nguồn nuôi rồi tìm vật chủ mới; không biến vật chủ thành đồng loại.
- **Giới hạn:** Vật chủ thiếu ăn thì cả hai suy; tách khỏi thân chỉ sống được bằng dự trữ hữu hạn.
- **Đối chiếu:** S. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**31. Lệch Chi — hậu duệ dòng Dị Tâm**

- **Dạng sống:** Ký sinh thể chỉ chi phối vận động cục bộ.
- **Còn kế thừa / thích nghi:** Sau khi bám ổn định, gây gián đoạn hoặc cưỡng một phản xạ ở một vùng chi tương hợp.
- **Không còn / không có:** Không lái cả thân, lấy ký ức/ma pháp, nhảy qua nhiều vật chủ hoặc điều khiển từ xa.
- **Đời sống và mức gặp:** Tìm vị trí khó bị gỡ và làm lệch động tác để tránh bị chạm; vật chủ vẫn có ý thức và có thể chống. Hiếm hơn ký sinh hút nguồn nuôi thông thường.
- **Truyền đời:** Con non phải tự tìm điểm bám và học phản xạ của vật chủ qua thời gian.
- **Giới hạn:** Sai cấu trúc hoặc ý chí phản kháng làm kết nối hỏng; mất tiếp xúc là mất chi phối.
- **Đối chiếu:** B:Darkmantle. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**32. Thoát Nang — hậu duệ dòng Ly Thai**

- **Dạng sống:** Sinh vật chỉ nương vật chủ ở giai đoạn non.
- **Còn kế thừa / thích nghi:** Giữ ranh mô của ấu thể và hỗ trợ tách ra khi đủ lớn; thiên khoang nuôi bám ngoài.
- **Không còn / không có:** Mất hỗ trợ từ xa cho mọi mầm, không bảo đảm vật chủ luôn sống hoặc trưởng thành tức thì.
- **Đời sống và mức gặp:** Giai đoạn non lấy nguồn nuôi từ vật chủ tương hợp; sau tách phải tự kiếm ăn. Không mặc định mọi loài lớn đều có thể nuôi nó.
- **Truyền đời:** Mầm được cá thể trưởng thành đưa vào điểm nuôi phù hợp; chỉ cá thể đủ giai đoạn mới tách an toàn hơn.
- **Giới hạn:** Gỡ sai lúc gây tổn thương hoặc giết cả hai; vật chủ vẫn có thể khước từ/chống xâm nhập.
- **Đối chiếu:** S. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**33. Canh Giấc — hậu duệ dòng Túc Linh**

- **Dạng sống:** Sinh vật nương thân chia một giác quan.
- **Còn kế thừa / thích nghi:** Chia tín hiệu nghe với vật chủ tự nguyện trong lúc nghỉ nông, giúp nhận tiếng nguy hiểm.
- **Không còn / không có:** Không chiếm vận động, đọc ký ức, chia mọi giác quan hoặc nhập người chết.
- **Đời sống và mức gặp:** Có thể gắn bó với cư dân đi rừng hoặc người nghỉ ở trạm đường; chia tín hiệu nghe khi đối tác ngủ nông và nhận nguồn nuôi qua liên kết được chấp nhận.
- **Truyền đời:** Mầm là tồn tại mới của dòng, nhận điểm neo riêng từ vật chủ tương hợp; không là linh hồn vật chủ tách ra.
- **Giới hạn:** Nhiễu và hoảng loạn có thể truyền ngược; vật chủ ngủ quá sâu hoặc khước từ làm neo suy, rời lâu thì cá thể yếu dần.
- **Đối chiếu:** B:Homunculus. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.
- **Hỗ trợ cư dân:** Giúp đối tác nhận tiếng nguy hiểm trong kỳ nghỉ nông, qua đó tăng cơ hội thức dậy hoặc gọi người cùng trạm; không tự đi tuần xa cơ thể.
- **Đổi lại và cách cùng sống:** Điểm neo ổn định, nguồn nuôi đúng dạng sống qua liên kết đã đồng ý, thời gian yên và người đồng hành biết nhận dấu nhiễu.
- **Giới hạn quan hệ:** Ngủ quá sâu làm neo suy, không thay được giấc ngủ hay mọi người canh; hoảng loạn/ồn có thể lan ngược, không chia vận động hoặc ký ức.
- **Dấu sinh hoạt tại khu dân cư:** Quan hệ thường theo một cá thể–một đối tác quen; trạm nghỉ vẫn có người trực và nếp sinh hoạt để cả hai cùng nghỉ. Đối chiếu quan hệ: C3.

##### Các đường hậu duệ riêng từ tầng 2–3

**34. Giữ Dáng — hậu duệ dòng Chân Khuôn**

- **Dạng sống:** Sinh vật neo khuôn ở một phần thân.
- **Còn kế thừa / thích nghi:** Giữ tổ chức của một phần mô khi phần quanh đang thay/lớn; chỉ dùng trên chính thân.
- **Không còn / không có:** Không neo cơ thể kẻ khác, giữ toàn thân qua mọi biến dạng hoặc hồi sinh.
- **Đời sống và mức gặp:** Ăn và nghỉ nhiều trong kỳ thay mô, chọn ổ kín vì phần chưa ổn định dễ bị thương. Hiếm, không tự xếp vào một dòng tầng 4.
- **Truyền đời:** Con thừa hưởng điểm neo riêng, không sao bản ngã; điểm neo hình thành cùng cơ thể.
- **Giới hạn:** Neo quá lâu cản lớn, neo vỡ làm phần mô mất ổn định; không thay được nguồn nuôi.
- **Đối chiếu:** B:FleshGolem. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**35. Chậm Độc — hậu duệ dòng Trì Tức**

- **Dạng sống:** Sinh vật trì một quá trình trên chính cơ thể.
- **Còn kế thừa / thích nghi:** Chủ động làm chậm một đợt lan độc tương hợp đã nhận, có thêm thời gian rời nguồn độc và nghỉ.
- **Không còn / không có:** Không giải độc, miễn độc hoặc làm chậm thời gian bên ngoài.
- **Đời sống và mức gặp:** Kiếm ăn quanh nguồn mồi có độc yếu trong mức chịu được, sau đó trú để đào thải; vẫn có thể bị ngộ độc. Chỉ gặp ở sinh cảnh hẹp.
- **Truyền đời:** Con phải phát triển khả năng giữ nhịp trước khi thử nguồn mồi của cá thể lớn.
- **Giới hạn:** Liều quá cao hoặc nhiều tác nhân vượt cơ chế; khi buông giữ, độc còn lại vẫn tác động.
- **Đối chiếu:** U. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**36. Hẹn Ấn — hậu duệ dòng Chấp Khế**

- **Dạng sống:** Sinh vật tạo ký vật mang dấu trao đổi đơn giản.
- **Còn kế thừa / thích nghi:** Đặt một phần sức dự trữ của mình vào ký vật, chỉ mở lại theo một tín hiệu chạm đã được các bên chấp nhận.
- **Không còn / không có:** Không lưu mọi phép, phán xét lời nói hoặc trừng phạt linh hồn; điều kiện chỉ nằm ở phần đã gửi.
- **Đời sống và mức gặp:** Có trí tuệ đủ học một quy ước hẹp, dùng ký vật trong hợp tác kiếm nguồn nuôi; đối tác có thể là Quái Cổ khác. Hiếm.
- **Truyền đời:** Con tự nuôi ký vật bằng nguồn dự trữ của mình khi trưởng thành; ký vật bỏ lại không sinh cá thể mới.
- **Giới hạn:** Vật bị phá có thể mất phần đã gửi; tích quá nhiều làm thân suy, dấu giả là nguy cơ nếu quy ước yếu.
- **Đối chiếu:** B:ShieldGuardian. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

**37. Lặng Mạc — hậu duệ dòng Phân Giới**

- **Dạng sống:** Sinh vật giữ ranh âm quanh nơi nghỉ sát thân.
- **Còn kế thừa / thích nghi:** Nuôi một giới mạc rất nhỏ làm giảm âm đi qua trong cả hai hướng.
- **Không còn / không có:** Mất ranh linh lực/chấn động toàn vùng, không chống mọi phép hoặc dựng cõi.
- **Đời sống và mức gặp:** Tạo chỗ nghỉ ít tiếng lọt ra nhưng cũng khó nghe bên ngoài; vẫn cần ra kiếm ăn. Hiếm ở nơi ổn định đủ lâu để nuôi ranh.
- **Truyền đời:** Cá thể non hình thành ranh riêng sau kỳ nuôi, không thừa hưởng nguyên giới vực của tổ tiên.
- **Giới hạn:** Ranh cần được duy trì và có tải hữu hạn; tấn công bằng tiếp xúc vẫn tới thân, giữ quá kín làm nó chậm biết nguy.
- **Đối chiếu:** B:Darkmantle. Nội dung đời sống và truyền đời mới là Ashborne, theo ranh giới nguồn ở bảng trên.

#### Một số loài cùng sống với cư dân — làm rõ 07/12/2026

**Quyết định của người dùng:** ở thời điểm hiện tại của game, **Quái Cổ không còn là chủ của thế giới**. Tầng 5 cần có những loài cùng sống và hỗ trợ cư dân tại vùng phân bố. Người dùng giới hạn rõ **chỉ cần một số loài, không phải toàn bộ tầng 5**.

**Phạm vi đã chốt ngày 07/12/2026:** tám quan hệ ở các hồ sơ **Ủ Than, Gặm Rỉ, Đáp Hiệu, Niêm Nang, Thính Thổ, Thính Lôi, Vá Mạch, Canh Giấc** đã được người dùng duyệt cùng dàn 37 loài. Chốt lợi ích hỗ trợ, phần nhận lại, cách cùng sống, giới hạn quan hệ và dấu sinh hoạt ở cấp concept; chưa chốt hình minh họa hoặc địa điểm cụ thể. Tám loài nằm trong dàn 37, không phải tám loài bổ sung; tổng Thủy Tổ giữ nguyên.

Cộng sinh/cùng sống ở đây gồm sống gần khu dân cư, quen tín hiệu qua chăm sóc, hợp tác với một đối tác và cộng sinh cơ thể khi hồ sơ cho phép. Không phải mọi loài có trí tuệ như nhau hoặc cần một khế ước bằng lời; cũng không tự biến tất cả thành thú cưỡi, thú nuôi, vật phẩm hay lao động phục tùng. Một loài có thể có cá thể sống hoang và những cá thể/quần thể quen sống gần cư dân.

| Loài được chọn | Cộng đồng / nơi có thể cùng sống | Hỗ trợ chính | Lợi ích nhận lại |
| --- | --- | --- | --- |
| **Ủ Than** | Hộ gia đình miền lạnh, bếp nhỏ có hốc ủ | Nhiệt sát thân giúp giữ một điểm ủ và mồi đang có. | Nguồn nuôi, mồi tương hợp, hốc khô và chăm mầm. |
| **Gặm Rỉ** | Xưởng rèn, bãi vật liệu vùng mỏ | Dùng dần phần vụn sắt bỏ phù hợp để vá khung, giảm tích tụ vụn rỉ nhỏ. | Vật liệu được phân riêng, thức ăn thật và chỗ trú khô. |
| **Đáp Hiệu** | Hộ gia đình, nhóm thợ quen tín hiệu | Việc nhẹ có mục tiêu và điểm kết thúc rõ, phù hợp cơ thể. | Nguồn nuôi, chăm thân, tín hiệu rõ và nghỉ sau việc. |
| **Niêm Nang** | Người đưa tin, thương nhân, người quản kho | Giữ ít vật vô tri khô nhỏ qua một chặng, nhận–trả theo dấu quen. | Thức ăn, chăm niêm và chỗ nghỉ trên hành trình. |
| **Thính Thổ** | Cư dân làm đường hầm hoặc khai thác | Báo phản ứng trước chuyển động lạ gần nền trong phạm vi nghe rung. | Hang đất thích hợp, nguồn ăn và khoảng yên. |
| **Thính Lôi** | Một số bến chài nước nông | Người đi chài đọc phản ứng dò con mồi gần để phối hợp kiếm ăn. | Bến nghỉ không giăng lưới, thức ăn và người chăm quen. |
| **Vá Mạch** | Người chăm thương, cư dân có mô tương hợp | Ổn định một mảng vết rách nhỏ sau khi thiết lập nối. | Nguồn nuôi, chăm mô và kỳ hồi phục riêng. |
| **Canh Giấc** | Người đi rừng, người nghỉ tại trạm đường | Chia tín hiệu nghe khi đối tác ngủ nông, tăng cơ hội nhận tiếng nguy hiểm. | Điểm neo, nguồn nuôi qua liên kết được chấp nhận và kỳ yên nghỉ. |

Quan hệ phải nhìn thấy trong đời sống: hốc ủ cạnh bếp, bãi ăn rỉ riêng, khoảng nền yên ở đường hầm, góc bến không đặt lưới, nơi nuôi nghỉ cộng sinh thể hoặc quy ước nhận–trả giữa hai bạn đường. Các dấu sinh hoạt này là đề xuất nội dung, chưa chốt bản đồ, đạo cụ art hoặc bố cục cảnh phác.

Các vai trò không tăng quyền năng: Ủ Than không thành lò nung, Gặm Rỉ không luyện mọi kim loại, Đáp Hiệu không nhận nhiệm vụ vô hạn, Niêm Nang không giữ sinh vật sống, Thính Thổ không tiên đoán sập hầm, Thính Lôi không lập bản đồ đàn cá, Vá Mạch không chữa mọi bệnh và Canh Giấc không thay được giấc ngủ hoặc toàn bộ người canh.

Không suy từ bối cảnh mới rằng các Quái Cổ cổ đại đã mất hết sức mạnh, cư dân kiểm soát mọi nơi hoặc mọi loài trở nên hiền lành. Thời điểm chuyển vai trò, bên nào từng tranh quyền với chúng và quan hệ chính trị cụ thể vẫn chưa được tự đặt thêm. Tổng tiếp tục là **40 dòng Thủy Tổ đã chốt, 37 loài tầng 5 đã chốt**, với **tám quan hệ cùng sống đã được duyệt**.

#### Phạm vi đã chốt và phần còn mở

- Đã phủ cả **28 dòng đầu nguồn** thuộc tám nhánh ban đầu; bốn đường riêng thêm từ **Chân Khuôn, Trì Tức, Chấp Khế và Phân Giới**, không bắt đi qua một dòng tầng 4 có sẵn. Chưa bắt cả 12 dòng tầng 2–3 đều có loài hậu duệ trong đợt này.
- Tám nhánh có **8 + 3 + 4 + 3 + 4 + 3 + 3 + 5 = 33 loài**; thêm bốn đường riêng thành **37 loài đã chốt**. Không đếm thành 37 cụm mới hoặc 77 dòng Thủy Tổ.
- Các ví dụ mất quyền năng rõ gồm **Tĩnh Nham** mất Phân Thân, **Thính Lôi** mất Nạp Sinh, **Thính Thổ** mất phát chấn phá hoại, **Liền Da** mất Quy Hài. Không mặc định chúng sẽ thức tỉnh lại.
- Những loài còn quyền năng phải giữ điều kiện phù hợp: Ủ Than cần mồi và nguồn nuôi; Khép Vỏ cần thân chứa; Đáp Hiệu cần phát động được chấp nhận; Hoàn Nụ cần neo; Dẫn Khe cần giữ điểm neo; Gánh Sẹo thực sự chịu thương; các liên kết tự nguyện không tự thành cưỡng chiếm.
- **Truyền đời sinh học–huyền học** được đề xuất theo dạng sống riêng, không buộc mọi loài có ADN, thân thịt hoặc cùng một kiểu sinh sản. Các mầm, vỏ, ký vật và mảnh vỡ không tự thành cá thể sống chỉ vì được tách ra.
- Sinh cảnh và mức gặp là đề xuất để phân biệt đời sống, chưa gán tên quốc gia, 58 vùng hoặc phân bố cố định theo Tam Giới. Thủy Tổ bị phong ấn không tự giam hậu duệ, cũng không tự mở một biến cố giải phóng mới.
- Các loài được ghi bên trong khung cụm tương hợp. Không thay mỗi nút cây bằng một loài/cá thể, không coi cùng nhánh luôn hòa thuận. Chưa thiết kế lai liên nhánh hoặc miễn xung khắc bằng tên loài.
- Trước bản phác cần chốt hồ sơ, xem trực tiếp minh họa D&D phù hợp và hai chuẩn art Ashborne, đối chiếu hình thể, dấu hiện diện và cảnh sinh hoạt. Nguồn stat block hoặc dạng sống tổng quát hiện tại chưa thay thế việc xem ref hình. Thân chính phải đọc được khi lên card; chưa tạo sprite, animation, art hoặc đổi code.
- **Tên loài, quan hệ quy dòng, dạng sống ở cấp concept, cơ chế, truyền đời, đời sống, mức gặp và giới hạn của 37 loài đã được chốt; tám quan hệ cùng sống với cư dân cũng đã được duyệt ngày 07/12/2026.** Giải phẫu/tạo hình chi tiết, dấu hiện diện, các danh tính/cõi/vị trí, hiệu ứng thẻ và thông số còn mở. Tổng hiện hành tiếp tục là **40 dòng Thủy Tổ**, tính riêng với 37 loài hậu duệ.

### Hướng 5 — Cộng Mạch: nội dung để thảo luận

**Phạm vi người dùng chọn ngày 01/12/2026:** xử lý hướng 5 trước và thay tên mô tả “sinh cảnh có khả năng đáp trả”. **Cộng Mạch** là tên làm việc do Codex đề xuất, chưa được duyệt. Đây là nhóm nghiên cứu theo cơ chế, không phải quyết định các ứng viên cùng một tổ tiên hay cùng một loài.

Trọng tâm: quyền năng của sinh vật tham gia trực tiếp vào một cấu trúc hoặc chu trình tại nơi sống; thay đổi môi trường ảnh hưởng tới nó và hoạt động của nó có thể làm đổi cả vùng. Để ứng viên đáng là Thủy Tổ riêng, cần khác về cách tồn tại, trao đổi vật chất/năng lượng và tác động lên cư dân. Không chỉ dùng một cơ thể cây/đá rồi đổi biome; không buộc tất cả hiền lành, giữ rừng, khổng lồ hoặc bất động.

#### Nguồn đã đối chiếu cho lượt thảo luận này

| Nguồn | Nội dung nguồn xác nhận | Chất liệu dùng để suy nghĩ; phần không nhập nguyên |
| --- | --- | --- |
| [Treant, Basic Rules 2014](https://www.dndbeyond.com/monsters/17037-treant) | Sinh vật Plant sống ở rừng, có thể làm cây cử động. | Tham khảo sự liên kết giữa cá thể và cây xung quanh. Rừng di cư và quan hệ với cư dân bên dưới là sáng tạo đề xuất Ashborne, không phải lore Treant. |
| [Galeb Duhr trong encounter chính thức của D&D Beyond](https://www.dndbeyond.com/posts/780-encounter-of-the-week-death-from-above) | Tình huống minh họa một sinh vật đá làm đá tảng cử động; có thể thương lượng trong encounter. | Tham khảo tác động qua các vật thể quanh thân. Đây là nguồn tình huống, không dùng nó để kết luận tập tính của mọi Galeb Duhr. Phân bố ứng suất địa tầng là đề xuất riêng. |
| [Kraken, Basic Rules 2014](https://www.dndbeyond.com/monsters/16940-kraken) | Có ảnh hưởng vùng quanh hang, gồm thời tiết, nguyên tố nước và sinh vật thủy sinh. | Tham khảo phạm vi tác động vượt ngoài thân thể. Cơ chế lọc/điều tiết dinh dưỡng là đề xuất riêng, không sao chép tổ hợp quyền năng hoặc số đo của Kraken. |
| [Shambling Mound, Basic Rules 2014](https://www.dndbeyond.com/monsters/17011-shambling-mound) | Plant ở rừng/đầm, có Lightning Absorption. | Tham khảo quan hệ giữa điện và cơ thể sống. Cơ chế tản điện qua vùng đất ngập bên dưới là đề xuất, chưa phải luật điện học hoặc chỉ số combat. |
| [Makamou, từ điển Toei](https://www.kamen-rider-official.com/dictionaries/keywords_for_exact_title_search?search_dictionaries_form%5Bkeyword_for_exact_title%5D=%E9%AD%94%E5%8C%96%E9%AD%8D&utf8=%E2%9C%93) | Quái vật liên quan biến động tự nhiên; có nhiều cách xuất hiện và khác biệt theo môi trường. | Đặt câu hỏi về dấu hiệu môi trường và vòng đời. Không nhập cơ chế chỉ bị hạ bằng âm thanh thanh tẩy. |
| [Inves, từ điển Gaim của Toei](https://www.kamen-rider-official.com/dictionaries/works_search?search_dictionaries_form%5Bicon%5D=5&search_dictionaries_form%5Bkamen_rider_id%5D=15&utf8=%E2%9C%93) | Sinh vật thay đổi sau khi ăn quả Helheim; có trường hợp tiếp tục tiến hóa khi hấp thụ. | Tham khảo sự biến đổi liên quan nguồn sống. Không đưa Helheim, quả biến hình hoặc cùng một nguyên nhân biến đổi vào mọi ứng viên. |

#### Bốn dòng Thủy Tổ đã chốt nội dung — 02/12/2026

**Duyệt ngày 02/12/2026:** sau khi xem phần làm lại, người dùng xác nhận “Chốt mấy tộc này nha”. Chốt **Cổ Căn, Sơn Cốt, Uyên Mẫu và Lôi Thai** theo tên, nguồn gốc/bản chất, quyền năng nguyên thủy và giới hạn đã trình bày, lịch sử cá thể, quan hệ với hậu duệ ở mức nguyên tắc và hiện trạng: Cổ Căn tự do; Sơn Cốt tự do, đã phục hồi; Uyên Mẫu bị phong ấn vì hành vi gây hại; Lôi Thai bị giữ trong trạng thái thiếu nguồn nạp, ngủ sâu. Những nhãn “đề xuất” trong lượt trình bày 01/12 phản ánh trạng thái trước lần duyệt này. Các nhánh hậu duệ được liệt kê để khảo sát, hình thể, dấu hiện diện, cảnh sống, chỉ số và hiệu ứng thẻ vẫn cần thiết kế/chốt riêng. Không chốt những lựa chọn đã ghi còn mở như thái độ hiện tại của Cổ Căn, bên phong ấn hoặc quan hệ của các cá thể với biến cố chính. Tên nhóm Cộng Mạch tiếp tục là tên làm việc.

**Trọng tâm đã xác nhận:** nguồn gốc, bản chất và lịch sử từng dòng Thủy Tổ, rồi mới tới quan hệ với cư dân hiện tại. Bốn mầm truyện sinh thái–cư dân của bản trước đã rút, không dùng lại làm lịch sử mặc định.

Bốn tên làm việc mới lần lượt thay Kẻ Dời Rừng, Hàm Núi, Mẹ Vực và Lồng Sấm. Chúng thuộc thời đại Thủy Tổ sau khi ba cõi và năm tồn tại đầu tiên đã hiện hữu; không tự được gán quyền khai sinh cả thế giới, toàn bộ cây cối, đá hoặc đại dương. Mỗi cá thể là đầu nguồn và mạnh nhất của đúng dòng được đề xuất, không phải tổ tiên của mọi sinh vật cùng chất liệu. Những dạng hậu duệ minh họa dưới đây chưa được tính thành chủng đã chốt hoặc thành thẻ mới.

##### Cổ Căn — dòng mộc thể liên căn

**Chất liệu đối chiếu:** [Treant, Basic Rules 2014](https://www.dndbeyond.com/monsters/17037-treant) có thể làm cây cử động; [Inves của Gaim](https://www.kamen-rider-official.com/dictionaries/works_search?search_dictionaries_form%5Bicon%5D=5&search_dictionaries_form%5Bkamen_rider_id%5D=15&utf8=%E2%9C%93) đặt chất liệu về sinh vật thay đổi theo thứ chúng hấp thụ. Liên căn, bản ngã chung và lịch sử dưới đây là sáng tạo đề xuất Ashborne; không nhập quả Helheim hoặc coi mọi Treant có cùng nguồn gốc.

- **Bản chất và nguồn gốc đề xuất:** một mộc thể cổ sống sót bằng cách ghép mô còn sống vào mình. Qua thời gian, những phần ghép trở thành một cơ thể có ý chí thống nhất. Các mầm tách khỏi nó là khởi đầu của dòng hậu duệ liên căn; không quy toàn bộ thực vật thế giới về cá thể này.
- **Quyền năng nguyên thủy — Liên Sinh:** ghép các hệ rễ tương thích thành phần mở rộng của thân, truyền cảm giác, chuyển dưỡng chất và sức sống giữa các phần đang nối. Nó có thể đánh thức vận động của phần gỗ đã tiếp nhận. Vết thương hoặc chất độc cũng có thể lan qua kết nối; cây đã chết hoàn toàn không tự sống lại.
- **Lịch sử cá thể:** trong thời đại Thủy Tổ, những mầm đầu tiên còn giữ kết nối với nó nên gần như cùng cảm nhận. Khi các thế hệ tách đi hình thành ý chí riêng, Cổ Căn vẫn xem chúng là phần thân bị thất lạc. Nó từng nối lại một quần thể hậu duệ đang suy kiệt và cứu được chúng, nhưng đồng thời nuốt mất những khác biệt đã hình thành. Một phần hậu duệ từ đó chủ động cắt rễ với tổ tiên. Trọng tâm là cách một cá thể đầu nguồn hiểu sự sống và quyền tồn tại của dòng mình.
- **Hiện trạng đề xuất:** còn tự do; có những vùng rễ đã ngừng nối lại từ sau lần thu hồi ấy. Thái độ hiện tại với hậu duệ chưa chốt là hối hận hay tiếp tục muốn hợp nhất.
- **Hậu duệ để khảo sát:** nhánh di chuyển mang mầm; nhánh định cư nuôi các phần rễ phụ; nhánh sống độc lập đã mất Liên Sinh và phát triển thích nghi riêng. Tất cả nhỏ/yếu hơn Thủy Tổ, không mặc định có cùng ý chí.
- **Cơ sở card:** dấu nhận diện cần xoay quanh cơ thể ghép và các mối nối rễ. Hình thể cụ thể, dấu hiện diện và cảnh sống để chốt ở brief art; không dùng toàn cảnh rừng thay cá thể.

**Duyệt hai loài Cổ Căn — 17/12/2026:** người dùng xác nhận “đúng ý rồi á, chốt 2 loài này như vậy nha. Đến dòng tiếp theo đi nào”. Chốt **Liên Mộc** và **Du Căn** theo hướng **ký sinh vào sinh vật có mô thực vật sống/liên hệ với cây phù hợp, hút sức sống và chiếm quyền điều khiển cơ thể**. Đây là mở rộng/sửa hướng **Liên Sinh**, thay cách chỉ nối rễ thực vật đứng yên và cách thể hiện ký sinh bám hút ngoài cơ thể. Khi đã ký sinh, giữ cấu trúc cơ thể vật chủ, đổi màu lớp vỏ, biểu cảm có thể tích cực hoặc tiêu cực hơn, chỉ để một vài chi tiết ký sinh ẩn hiện dưới/trên bề mặt. Chốt [Liên Mộc trên Thụ nhân — trước/sau](art/concept/co-can/lien-moc-thu-nhan-before-after-art.png): vỏ nâu ấm chuyển xám tím, biểu cảm hằn học, gờ rễ và mấu/chồi nhỏ ở vai–tay; [Du Căn trên mộc thú dạng hươu — trước/sau](art/concept/co-can/du-can-moc-thu-before-after-art.png): vỏ xám sáng chuyển nâu đỏ, ánh mắt gắt hơn, gờ dây dưới vỏ sườn, chồi vai và rễ nhỏ ở chân sau. Hai vật chủ là ví dụ thể hiện, không thêm hai loài Quái Cổ hoặc giới hạn mỗi loài ký sinh vào đúng một vật chủ. Chưa chốt hình thể độc lập ngoài vật chủ; các bản cây/dây leo bám trang trí và sinh vật bám hút ngoài như muỗi đã bị bác bỏ. Giữ những phần hồ sơ dòng không bị hướng này thay thế; chưa định lượng quá trình xâm nhập, thời gian, sức kháng hoặc tự sửa lịch sử Thủy Tổ. Đã xuất nguyên hai ảnh duyệt và [manifest](art/concept/co-can/manifest.json) chứa prompt, nguồn và SHA-256. Phác tĩnh theo style Ashborne; chưa có sprite, animation, rig, kiểm chứng runtime hoặc sửa code.

##### Sơn Cốt — dòng khoáng thể hợp thể bầy đàn

**Chất liệu đối chiếu:** [Galeb Duhr trong encounter chính thức](https://www.dndbeyond.com/posts/780-encounter-of-the-week-death-from-above) làm các đá tảng quanh nó cử động; [Roidmude, từ điển Toei](https://www.kamen-rider-official.com/dictionaries/keywords_for_exact_title_search?search_dictionaries_form%5Bkeyword_for_exact_title%5D=%E3%83%AD%E3%82%A4%E3%83%9F%E3%83%A5%E3%83%BC%E3%83%89&utf8=%E2%9C%93) là sinh mệnh nhân tạo tiến hóa, tồn tại gắn với số lõi hữu hạn. Chỉ lấy câu hỏi về cá thể và vật mang; Roidmude không tự sinh lõi mới, còn sự hình thành hậu duệ khoáng thể bên dưới là cơ chế đề xuất khác của Ashborne.

- **Bản chất hiện hành — sửa theo người dùng ngày 17/12/2026:** sinh vật khoáng thể sống bầy đàn; mỗi thành viên là một cá thể hoàn chỉnh, tự di chuyển và hoạt động. Các thành viên liên kết thành hình thể lớn mà cả bầy cho là mạnh nhất, có thể chọn hình khác và thay đổi vị trí tham gia trong cấu trúc chung. Không xem thành viên là đầu, chân hoặc đoạn thân bị tách từ một cơ thể lớn. Nguồn gốc Thủy Tổ trước đây dựa trên cách hiểu tách mảnh chưa được viết lại theo hướng này.
- **Cơ chế hiện hành — hợp thể bầy đàn:** cả bầy phối hợp, bám/chống và liên kết cơ thể để tạo hình thể chung; khi rời hợp thể, thành viên vẫn là sinh vật hoàn chỉnh. Tên quyền năng làm việc trước đây là **Phân Thân**, chưa chốt tên mới; không dùng tên ấy để khôi phục cách hiểu tháo rời một cá thể thành bộ phận. Chưa chốt bầy dùng một ý thức chung hay nhiều ý thức riêng, số lượng thành viên và các giới hạn mới. Các giới hạn cũ gắn với việc một cá thể vận hành mảnh thân không tự áp sang cơ chế mới.
- **Hiệu lực phần lịch sử bên dưới:** lịch sử/hiện trạng và nhánh khảo sát cũ là đề xuất trước lần sửa bản chất này; những ý dựa trên tách mảnh cơ thể cần đối chiếu lại, chưa dùng làm căn cứ suy rộng hoặc tự viết thay lịch sử Thủy Tổ.
- **Lịch sử cá thể:** nó từng phân thân để tiếp tục một cuộc giao tranh cổ sau khi thân chính bị đánh vỡ. Một số mảnh rời phát triển độc lập trong thời gian nó tái tạo. Khi tìm lại được chúng, Sơn Cốt nhận ra thu hồi toàn bộ cấu trúc cũ sẽ phá những cá thể đã lớn lên từ đó. Nó để chúng ở lại và tự bồi đắp phần thân thiếu qua thời gian dài. Di sản của cuộc chiến còn trong các thế hệ khoáng thể, nhưng chúng không bị ràng buộc phải tiếp tục trận chiến của tổ tiên.
- **Hiện trạng đề xuất:** tự do, đã phục hồi; vẫn là cá thể mạnh nhất của dòng. Không gán lịch sử bị giam để khai mỏ hoặc nhiệm vụ giữ phong ấn thay Người Giữ Lửa.
- **Hậu duệ để khảo sát:** nhánh di động có thân liền; nhánh kết nhiều khoáng thể nhỏ thành cụm phối hợp; nhánh mất cộng hưởng nguyên thủy nhưng thích nghi với địa tầng. Việc chia mảnh thông thường chưa đủ tạo hậu duệ.
- **Cơ sở card:** một cấu trúc cơ thể chính rõ cùng các phần có quan hệ chịu lực; không biến hình thành một đống đá rời khó nhận diện. Chi tiết hình thể chưa chốt.

**Duyệt hai loài Sơn Cốt — 17/12/2026:** người dùng xác nhận “đẹp rồi đó chốt nah” sau bản hợp thể mới nhất, trước đó đã xác nhận bản cá thể “ổn rồi á”. Chốt **Liên Nham**: cá thể khoáng thể thân bè vòm, bốn chân chắc, phiến khoáng vàng đất trên lưng; **Toái Túc**: cá thể khoáng thể thân trung tâm thấp, năm tay khớp hoàn chỉnh, khoáng xám tím với mặt thân sáng. Cả hai theo cơ chế bầy đàn hợp thể hiện hành ở trên. Chốt [bản cá thể riêng lẻ](art/concept/son-cot/son-cot-lien-nham-toai-tuc-individuals-art.png) và [bản hợp thể bầy đàn](art/concept/son-cot/son-cot-lien-nham-toai-tuc-colonies-art.png): Liên Nham tạo cự nhân nặng chắc, Toái Túc tạo cự thú thân dài nhiều chi; đây là hai hình mẫu được bầy lựa chọn, không khóa mọi lần hợp thể vào cùng hình dáng. Bản bò đá/sao đá và bản tách các phần thân trước đó bị bác bỏ, không xuất làm bản duyệt. [Manifest](art/concept/son-cot/manifest.json) ghi phạm vi, phần còn mở, nguồn, hai prompt và SHA-256. Phác tĩnh theo style Ashborne; chưa có sprite, animation, rig, định lượng luật hoặc kiểm chứng runtime, không sửa code game.

##### Uyên Mẫu — dòng hải thú huyết triều

**Chất liệu đối chiếu:** [Kraken, Basic Rules 2014](https://www.dndbeyond.com/monsters/16940-kraken) ảnh hưởng vùng nước và sinh vật quanh hang; [Fangire trong Kiva](https://www.kamen-rider-official.com/columns/wiki/1700/) dùng sinh lực làm thức ăn. Dùng hai cơ chế để đặt câu hỏi về một dòng săn mồi và quyền lực của cá thể đầu nguồn. Không nhập tạo hình kính màu, luật vua–hậu hoặc cơ chế hồi sinh Fangire.

- **Bản chất và nguồn gốc đề xuất:** cá thể đầu nguồn của một dòng hải thú có thể lưu giữ và hấp thu sinh lực. Những lứa đầu còn lệ thuộc vùng nước mang dấu sinh lực của nó; các thế hệ phân tán dần thích nghi với những tầng nước khác.
- **Quyền năng nguyên thủy — Huyết Triều:** dùng chất tiết của mình để đánh dấu một vùng nước, cảm nhận chuyển động trong vùng và làm suy yếu con mồi đã tiếp xúc trước khi trực tiếp hấp thu. Dòng chảy có thể pha loãng dấu, vùng ảnh hưởng cần được duy trì; không điều khiển hoặc hút sinh lực mọi hậu duệ từ khắp đại dương.
- **Lịch sử cá thể:** qua nhiều thế hệ, nó nhận ra sinh lực của hậu duệ tương thích đặc biệt với cơ thể mình. Nó bắt đầu gọi những cá thể mạnh trở về rồi tiêu thụ chúng để phục hồi. Một số dòng chịu lệ thuộc, số khác trốn khỏi vùng nước gốc và mất dần khả năng đáp lời gọi. Nó nhìn sự trở về ấy như việc dòng mình tiếp tục tồn tại trong chính nó. Đề xuất đây là một Thủy Tổ có hành vi gây hại thật, có trí tuệ và trách nhiệm với lựa chọn ấy.
- **Hiện trạng đề xuất:** bị phong ấn trước thời các quốc gia để ngăn chu kỳ gọi–tiêu thụ tiếp diễn. Chưa chốt bên phong ấn, vị trí, hoặc có thoát trong biến cố chính hay không; không gán rằng nó bị oan.
- **Hậu duệ để khảo sát:** nhánh săn đơn độc và mất khả năng gọi bầy; nhánh săn phối hợp qua dấu trong nước; nhánh hấp thu qua tiếp xúc nhưng không tạo vùng Huyết Triều. Chỉ là các nhánh hải thú phi hình người; không sửa phả hệ hình người đã chốt.
- **Cơ sở card:** tập trung vào một cá thể săn mồi có cấu trúc hấp thu nhận diện được. Từ “Mẫu” là danh xưng nguồn dòng, không dùng toàn cảnh mẹ–đàn con thay hình chính.

##### Lôi Thai — dòng sinh vật tích điện

**Chất liệu đối chiếu:** [Shambling Mound, Basic Rules 2014](https://www.dndbeyond.com/monsters/17011-shambling-mound) hấp thu sét để phục hồi; [Greeed, từ điển Toei](https://www.kamen-rider-official.com/dictionaries/keywords_for_exact_title_search?search_dictionaries_form%5Bkeyword_for_exact_title%5D=%E3%82%B0%E3%83%AA%E3%83%BC%E3%83%89&utf8=%E2%9C%93) có ham muốn không thể được thỏa mãn. Kết hợp thành cơ chế sống và bản năng đề xuất; không nhập lõi huy chương, chia mười–chín hoặc sự ra đời từ luyện kim.

- **Bản chất và nguồn gốc đề xuất:** một sinh vật cổ có mô sống tích điện, phát triển trong vùng giông của thời đại Thủy Tổ. Những phần mô sinh trưởng tách ra trong các lần phóng lực mở đầu dòng hậu duệ. Không khẳng định sét tự tạo mọi sự sống hoặc đây là một linh hồn hồi sinh.
- **Quyền năng nguyên thủy — Nạp Sinh:** hấp thu điện để nuôi cơ thể và vận hành các phần mô đã nối vào mạng tiếp xúc quanh thân. Nó có thể gom hoặc giải phóng năng lượng trong mạng ấy, nhưng sức chứa hữu hạn và cần nạp lại; đứt đường tiếp xúc khiến phần mở rộng ngừng hoạt động. Chưa định lượng hoặc tự thêm nguyên tố mới vào game.
- **Lịch sử cá thể:** bản năng thúc nó tiếp tục tìm nguồn nạp ngay cả lúc cơ thể đã gần đầy. Trong một chuỗi giông cổ, nó tăng trưởng rồi phóng lực liên tiếp, các mảnh sống bị bắn khỏi thân tiếp tục lớn thành những cá thể yếu hơn. Đó là giai đoạn phát tán đầu tiên của dòng. Cơn đói vẫn theo cá thể gốc suốt những lần tái tạo; nó không có khả năng hiểu lời cảnh báo hoặc thương lượng như Uyên Mẫu.
- **Hiện trạng đề xuất:** bị giữ trong trạng thái thiếu nguồn nạp và ngủ sâu. Lý do phong ấn là nguy cơ tái diễn các đợt tăng trưởng/phóng lực mất kiểm soát; chưa gán vào cụm phong ấn của truyện chính hoặc xác nhận đã thoát.
- **Hậu duệ để khảo sát:** nhánh tích điện di động; nhánh bám nguồn ẩm và phân phối lực qua mạng tiếp xúc; nhánh mất khả năng tích trữ lớn nhưng có cảm nhận điện. Các hướng thích nghi không làm chúng vượt Thủy Tổ về tổng thể.
- **Cơ sở card:** cần thấy rõ thân sống và bộ phận nạp/phóng; hiệu ứng chỉ làm rõ cơ chế, không che cơ thể thành một đốm sáng. Hình thể, dấu hiện diện và cảnh sống chưa duyệt.

**Điểm phân biệt của lượt làm lại:** Cổ Căn liên kết sự sống và khó chấp nhận hậu duệ tách khỏi mình; Sơn Cốt phân chia vật chất nhưng chấp nhận cá thể mới tồn tại; Uyên Mẫu duy trì quyền lực bằng tiêu thụ sinh lực cùng dòng; Lôi Thai phát tán dòng qua cơ chế nạp–phóng bản năng. Các câu chuyện đặt ở lịch sử cá thể và nguồn dòng. Không dùng cùng một cuộc xung đột cư dân–môi trường làm truyện nền cho cả bốn.

#### Những nội dung phải thống nhất trước khi phác

- Bốn dòng Cổ Căn, Sơn Cốt, Uyên Mẫu và Lôi Thai đã được chốt nội dung ngày 02/12/2026, không hỏi duyệt lại cùng quyết định. Tên nhóm Cộng Mạch còn là tên làm việc; các ứng viên bổ sung và các nhánh hậu duệ cụ thể cần thảo luận riêng.
- Chọn hình thể từ nguồn cụ thể, xem trực tiếp minh họa D&D phù hợp và ảnh chuẩn Ashborne. Chưa coi các cơ chế trên là một brief hình thể đã duyệt.
- Dấu hiện diện phải suy ra sau khi xác định cơ thể: rễ dịch chuyển, đá chịu lực, dòng nước hoặc vệt tích/phóng điện chỉ là hướng kiểm tra, không phải bộ dấu đã chốt hay dấu chuẩn D&D.
- Cảnh đời sống cần thể hiện kiếm ăn, nuôi dưỡng, nghỉ hoặc sinh sản của chính loài; không mặc định là thú lao động hoặc người bảo vệ cư dân. Chỉ thêm hành vi đã thống nhất.
- Tranh chính phải có một cá thể/cấu trúc cơ thể đọc được trong ô tranh card; không dùng toàn cảnh rừng, núi hoặc biển thay cho thiết kế sinh vật. Tên làm việc dạng danh xưng có thể thay sau khi rõ nhận diện.

### Hướng 8 — Tá Mệnh: năm dòng đã chốt nội dung — 02/12/2026

**Duyệt ngày 02/12/2026:** người dùng xác nhận “chốt nha” sau khi xem Song Mạch, Xích Tủy, Dị Tâm, Ly Thai và Túc Linh. Chốt nội dung năm dòng theo tên, bản chất/nguồn gốc, quyền năng và giới hạn, lịch sử cùng hiện trạng đã trình bày. Tại lần duyệt này, tổng số tăng lên **9 dòng đã chốt**; tổng hiện hành xem phần trạng thái đầu mục. Những nhãn “đề xuất” bên dưới phản ánh trạng thái lúc trình bày trước lần duyệt này. Hình thể, các nhánh hậu duệ cụ thể, vật chủ chưa được đặt danh tính, chỉ số và hiệu ứng thẻ tiếp tục cần thiết kế riêng. Tá Mệnh là tên nhóm làm việc theo quan hệ sống, không khẳng định năm dòng cùng huyết thống.

Giữ trọng tâm nguồn gốc và lịch sử của từng cá thể đầu nguồn trong thời đại Thủy Tổ, sau sự hình thành ba cõi và năm tồn tại thời kỳ đầu. Mỗi cá thể là mạnh nhất trong dòng của chính nó; vật chủ không tự trở thành Thủy Tổ thứ hai, hậu duệ của ký sinh thể hoặc tổ tiên của mọi loài vật chủ. Khả năng sống dài của từng ứng viên phải có cơ chế duy trì, không tự gán bất tử khi đổi vật chủ. Các lựa chọn phong ấn dưới đây chưa gắn vào biến cố chính hoặc địa danh cụ thể.

#### Nguồn đối chiếu và phạm vi sử dụng

| Nguồn đã kiểm tra | Nội dung nguồn dùng được | Cách dùng cho đề xuất, không nhập nguyên |
| --- | --- | --- |
| [Shield Guardian, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#ShieldGuardian) | Construct có liên kết với vật mang và có thể nhận một phần tổn thương thay người đeo. | Tham khảo việc phân chia gánh chịu, không gọi Shield Guardian là loài cộng sinh sinh học. Song Mạch là thiết kế sinh vật riêng, không kế thừa bùa hộ mệnh hoặc tỷ lệ luật D&D. |
| [Stirge, Basic Rules 2014](https://www.dndbeyond.com/monsters/17023-stirge) | Bám lên mục tiêu, hút máu và có thể tách ra. | Dùng quan hệ dinh dưỡng trực tiếp cho Xích Tủy, không bê hình dơi–muỗi hoặc chỉ số. |
| [Intellect Devourer trong bài giới thiệu chính thức D&D Beyond](https://www.dndbeyond.com/posts/1483-the-monsters-of-dungeons-dragons-honor-among#IntellectDevourer) | Có thể chiếm cơ thể sau khi ăn não, tiếp cận hiểu biết của nạn nhân. | Chỉ lấy câu hỏi về chủ thể điều khiển. Dị Tâm không ăn/thay não, không mang hình não bốn chân và không tự có toàn bộ ký ức/tri thức của vật chủ. Chưa dùng stat block trả phí không đọc được. |
| [Red Slaad, Monster Manual 2024 trên Roll20 Compendium](https://roll20.net/compendium/dnd5e/Monsters%3ARed%20Slaad?expansion=34653&from_listings=true) | Cấy trứng vào sinh vật khác; cơ chế sinh sản có thể làm vật chủ chết. | Dùng vòng đời có giai đoạn cần vật chủ cho Ly Thai. Không nhập Limbo, Spawning Stone, nguồn gốc thần linh, đá điều khiển hoặc việc mọi lần tách đều phải giết vật chủ. |
| [Ghost, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#Ghost) | Nhập cơ thể, vật chủ còn nhận thức nhưng mất quyền điều khiển. | Dùng để phân biệt hiện diện tinh thần với chiếm cơ thể. Túc Linh là tồn tại riêng, không mặc định linh hồn người chết; không nhập quan hệ các cõi D&D. |
| [Imagin, hướng dẫn Den-O của Toei](https://www.kamen-rider-official.com/columns/wiki/1399/) | Thực thể tinh thần có thể dựa vào hình dung của người để có thân; các cá thể có quan hệ hợp tác hoặc gây hại. | Tham khảo hai chủ thể cùng hiện diện và vấn đề bản ngã. Không nhập du hành thời gian, quy tắc hoàn thành điều ước hoặc hình tượng truyện cổ tích. |
| [Worm, Toei](https://www.kamen-rider-official.com/zukan/phantoms/1081) | Ngụy trang cả ngoại hình, ký ức và thói quen; có cá thể lẫn bản ngã. | Dùng câu hỏi quyền sở hữu cơ thể cho Dị Tâm; thiết kế mới điều khiển vận động thay cho sao chép toàn bộ con người. |
| [Siamese Cat Yummy, Toei](https://www.kamen-rider-official.com/zukan/phantoms/576) | Ký sinh trên một người, thúc ham muốn và phát triển nhờ nguồn ấy. | Tham khảo việc ký sinh thể làm thay đổi hành vi kiếm nguồn nuôi nó cho Xích Tủy. Không nhập tiền xu, ham muốn làm nhiên liệu hoặc tạo hình mèo. |
| [Graphite Bugster, Toei](https://www.kamen-rider-official.com/zukan/phantoms/55) | Trở thành dạng hoàn chỉnh gắn với sự mất đi của vật chủ cụ thể. | Đặt câu hỏi khi một sinh vật đủ sức tồn tại ngoài vật chủ cho Ly Thai. Không suy mọi Bugster đều có cùng kết cục; không dùng virus máy tính, game số hoặc hồi sinh bằng dữ liệu. |

Danh mục Living Armor/Eberron đã được xem ở mức nhãn giáp cộng sinh, nhưng trang nội dung chi tiết chuyển tới trang bán sách; chưa dùng những cơ chế/lore không đọc được làm căn cứ. Các bài diễn đàn và homebrew trong kết quả tìm kiếm không được dùng làm mô tả canon. Tất cả nguồn gốc và lịch sử cá thể dưới đây là sáng tạo đề xuất Ashborne.

#### Song Mạch — dòng cộng sinh hộ thân

- **Nguồn gốc và bản chất đề xuất:** một sinh vật có mô sống dễ tổn thương khi tách riêng, ban đầu bám trên cơ thể một cổ thú để lấy nhiệt và dưỡng chất. Nó dần phát triển khả năng thay mô bị thương và cùng gánh chịu sức ép, hình thành quan hệ sống có lợi cho cả hai. Những mầm tách từ chính cơ thể Song Mạch mở đầu dòng cộng sinh, không phải con lai giữa nó và vật chủ.
- **Quyền năng nguyên thủy — Đồng Sinh:** nối tuần hoàn và cảm giác với một vật chủ tương thích, nhận một phần tổn thương vào mô của mình và hỗ trợ phần cơ thể đang suy yếu. Nó cần dưỡng chất, nghỉ và vật chất để tái tạo; không chuyển thương thành năng lượng vô hạn hoặc ngăn cái chết vì mọi nguyên nhân. Liên kết lâu khiến tách ra cần thời gian, có thể gây suy kiệt hai bên.
- **Lịch sử cá thể:** cùng vật chủ đầu tiên vượt qua những cuộc giao tranh của thời đại Thủy Tổ, nó từng tin rằng chỉ cần mình tiếp tục vá là đối tác sẽ sống mãi. Khi cơ thể ấy đã hao mòn vượt sức phục hồi, việc giữ nhịp sống chỉ còn kéo dài đau đớn. Song Mạch chủ động tháo liên kết dù biết mình sẽ mất phần cơ thể đã sống chung suốt thời gian dài. Từ đó, những dấu tích trên thân nó ghi các lần gắn kết, nhưng không chứa linh hồn hoặc quyền năng đầy đủ của vật chủ cũ.
- **Hiện trạng đề xuất:** tự do, có thể ngủ giảm chuyển hóa giữa các lần cộng sinh. Chưa chọn loài hoặc danh tính vật chủ hiện tại. Khả năng tuổi thọ đến từ tái tạo và ngủ, không phải chuyển linh hồn sang vật chủ mới.
- **Hậu duệ để khảo sát:** nhánh bảo vệ ngoài thân; nhánh hỗ trợ một cơ quan; nhánh chỉ gắn trong giai đoạn phục hồi rồi tách. Mức hợp tác và trí tuệ phải xét từng nhánh, không mặc định mọi cá thể có đạo đức giống Thủy Tổ.
- **Cơ sở hình/card để chốt sau:** phải phân biệt được cơ thể của cộng sinh thể với vật chủ. Thủy Tổ có nhận diện riêng cả khi tách; không dùng riêng một chiến binh mặc giáp để đại diện cho cả dòng.

#### Xích Tủy — dòng ký sinh dưỡng huyết

- **Nguồn gốc và bản chất đề xuất:** ký sinh thể đầu nguồn sống nhờ dịch nuôi cơ thể của những sinh vật lớn, có khả năng điều chỉnh hoạt động kiếm ăn và sức chịu đựng của vật chủ. Nó là một sinh vật vật chất có trao đổi dinh dưỡng; không ăn cảm xúc và không phải một dạng Linh hỏa.
- **Quyền năng nguyên thủy — Dưỡng Huyết:** tiết chất kích thích để vật chủ tạm huy động sức mạnh và tiếp tục kiếm ăn, đồng thời rút một phần nguồn nuôi ấy vào mình. Lợi ích trước mắt che sự suy kiệt tích lũy. Nó không điều khiển ý nghĩ hoặc vận động trực tiếp; vật chủ đủ mạnh có thể chống lại ảnh hưởng hành vi, còn ký sinh thể cần nguồn ăn thực tế. Bị tách lâu, nó phải sống bằng lượng dự trữ hữu hạn.
- **Lịch sử cá thể:** nó từng tạo được một ổ hậu duệ trên một vật chủ cổ có sức chịu đựng đặc biệt. Qua thời gian, các ký sinh thể non cùng tranh nguồn nuôi khiến vật chủ suy kiệt. Khi cơ thể ấy gục trong một cuộc giao tranh, Xích Tủy bỏ lại ổ con để chuyển sang nguồn sống khác. Khác biệt giữa nó và hậu duệ nằm ở khả năng kiểm soát lượng rút và chọn lúc rời đi; sự duy trì một vật chủ lâu không mặc định là lòng bảo hộ. Hậu duệ không tự có ký ức hoặc nghĩa vụ báo thù cho sự kiện ấy.
- **Hiện trạng đề xuất:** từng bị tách khỏi vật chủ và phong ấn trong trạng thái thiếu dinh dưỡng. Không xác nhận đã được giải phóng trong biến cố chính. Lý do giam giữ là nguy cơ gây hại, không mặc định oan khuất.
- **Hậu duệ để khảo sát:** nhánh bám ngoài thân và rút nhanh; nhánh sống lâu trong cơ thể với lượng rút thấp; nhánh chỉ kích thích trao đổi chất nhưng mất khả năng dự trữ lớn. Chưa chốt đường xâm nhập, số con hoặc bộ phận giải phẫu.
- **Cơ sở hình/card để chốt sau:** cần một thân ký sinh thể rõ và bộ phận bám/trao đổi dễ nhận; không chỉ dùng màu đỏ hoặc cảnh vật chủ bị thương để định danh nó.

#### Dị Tâm — dòng ký sinh chấp thân

- **Nguồn gốc và bản chất đề xuất:** sinh vật ký sinh phát triển một cấu trúc có thể nối vào đường dẫn điều khiển vận động của vật chủ. Các tế bào mầm tách từ cấu trúc sống của nó hình thành dòng hậu duệ. Bản chất của dòng này nằm ở việc tranh quyền vận hành một cơ thể, không sinh ra từ sự thay đổi đạo đức của người bị nhập.
- **Quyền năng nguyên thủy — Chấp Thân:** sau khi bám và thiết lập kết nối phù hợp, nó có thể chặn một phần lệnh vận động và điều khiển cơ thể. Vật chủ vẫn có nhận thức; nó chỉ học được phản xạ qua trải nghiệm điều khiển, không tự biết ký ức, ma pháp hoặc kỹ năng cần tri thức của vật chủ. Cơ thể khác cấu trúc cần thời gian thích nghi, mạng thần kinh tổn thương và ý chí phản kháng có thể khiến nó thất bại. Không nhảy qua nhiều cơ thể từ xa hoặc dùng nhiều vật chủ cùng lúc.
- **Lịch sử cá thể:** qua nhiều vật chủ cổ, nó tích lũy những cách vận động đến mức xem cơ thể là thứ chỉ cần học cách vận hành. Trong một cuộc giao tranh, vật chủ nó đang chiếm chống lại mệnh lệnh giết cá thể cùng bầy. Nó thắng quyền cử động nhưng không thể xóa được nhận thức của đối phương. Sự kiện ấy không khiến nó tự trở nên nhân từ: từ đó nó tìm cách cắt những phản hồi cản trở hiệu suất điều khiển, đồng thời để lộ giới hạn nó không đọc được suy nghĩ bên trong. Những biến thể hậu duệ kiểm soát khác nhau có thể được khảo sát từ cơ chế này, chưa phải phả hệ đã chốt.
- **Hiện trạng đề xuất:** còn tự do, chưa chọn vật chủ hiện tại. Tuổi thọ dựa vào việc nuôi và tái tạo cơ thể riêng trong vật chủ; đổi vật chủ là chuyển chính sinh vật, không tạo bản sao bất tử hoặc chiếm linh hồn.
- **Hậu duệ để khảo sát:** nhánh chi phối một phần chi; nhánh chỉ gây gián đoạn phản xạ; nhánh chiếm phần lớn vận động nhưng có khoảng thiết lập dài. Không lấy mỗi loài vật chủ làm một dòng Thủy Tổ mới.
- **Cơ sở hình/card để chốt sau:** phải đọc ra ký sinh thể và quan hệ kết nối, không vẽ một người bình thường rồi chỉ đổi màu mắt. Không dùng não bốn chân hoặc hình thái Worm làm mẫu sao chép.

#### Ly Thai — dòng nương thân thành thể

- **Nguồn gốc và bản chất đề xuất:** cá thể đầu nguồn của một dòng có ấu thể phải lấy điều kiện phát triển từ vật chủ, còn thành thể có thể sống và kiếm ăn độc lập. Nó trải qua một biến đổi hoàn chỉnh trong thời đại Thủy Tổ, từ đó phát tán các mầm của dòng. Vật chủ nuôi ấu thể không tự thành cha/mẹ theo phả hệ.
- **Quyền năng nguyên thủy — Thoát Sinh:** điều tiết việc tích trữ vật chất, tạo ranh giới tách mô giữa ấu thể và vật chủ, rồi hỗ trợ quá trình ra ngoài khi đã đủ sức sống. Nó có thể hỗ trợ mầm cùng dòng qua tiếp xúc, không làm mọi ấu thể trưởng thành tức thì. Tách quá sớm làm con non chết; quá muộn hoặc tách trong điều kiện xấu vẫn có thể gây thương tổn nặng hoặc chết vật chủ. Không có một kết cục an toàn bắt buộc cho mọi lần trưởng thành.
- **Lịch sử cá thể:** khi một cuộc giao tranh cổ đe dọa nhiều vật chủ đang nuôi mầm, Ly Thai đã ép các ấu thể tách sớm. Nó cứu được một phần dòng và mất nhiều mầm chưa đủ dự trữ. Sự tồn tại của các nhánh sống sót khiến năng lực tách thân vừa là di sản quan trọng vừa gắn với một lần lựa chọn sai thời điểm. Chưa gán loài vật chủ hoặc bên gây cuộc giao tranh; không tự nối sự kiện này với bốn Thủy Tổ đã chốt.
- **Hiện trạng đề xuất:** tự do, ở dạng thành thể độc lập; có chu kỳ sinh trưởng và ngủ để tái tạo. Không bị mô tả là một ấu thể chưa trưởng thành chỉ vì nguồn dòng cần vật chủ lúc đầu.
- **Hậu duệ để khảo sát:** nhánh ở trong vật chủ đến muộn; nhánh tạo khoang nuôi bám ngoài; nhánh tách sớm nhưng yếu và phải có nơi trú thích hợp. Chưa chốt đây là ba loài hay chỉ biến thể vòng đời.
- **Cơ sở hình/card để chốt sau:** hình chính ưu tiên cá thể Thủy Tổ trưởng thành có nhận diện riêng; giai đoạn cần vật chủ thể hiện trong phần phụ của hồ sơ. Không dùng toàn bộ vòng đời thay một cơ thể chính.

#### Túc Linh — dòng nương thân đồng giác

- **Nguồn gốc và bản chất đề xuất:** một tồn tại tinh thần có bản ngã riêng nhưng khó giữ hình thái ổn định khi không có điểm neo sống. Quan hệ với một cổ thú đầu tiên giúp nó duy trì cảm nhận; những mảnh tinh thần tách ra và ổn định thành bản ngã độc lập mở đầu dòng hậu duệ. Đây không phải linh hồn của vật chủ hoặc nguồn gốc chung của mọi linh thể.
- **Quyền năng nguyên thủy — Đồng Giác:** cùng một vật chủ tiếp nhận giác quan và chia tải tỉnh thức, qua đó cảnh giới và chống sự rối loạn cảm nhận. Nó không chiếm vận động như Dị Tâm hoặc vá mô như Song Mạch. Vật chủ cần chủ động duy trì kết nối; khước từ hoặc mất ý thức sâu có thể làm điểm neo suy yếu. Hoảng loạn và nhiễu cảm giác có thể lan ngược qua liên kết. Khi rời thân, nó chỉ giữ được hình thái yếu trong một khoảng hữu hạn; không tự hồi sinh hoặc nhập người chết.
- **Lịch sử cá thể:** qua những lần nương thân thời cổ, Túc Linh tin mình chỉ quan sát thế giới qua mắt đối tác. Đến khi tách ra, cả hai vẫn mang theo những phản ứng đã học từ nhau. Nó nhận ra sự hiện diện lâu dài đã làm thay đổi cả hai bản ngã, dù không ai chủ động chiếm quyền. Từ đó nó chỉ duy trì chia sẻ cảm giác đang xảy ra và để đối tác cắt kết nối. Nó giữ kinh nghiệm do chính mình trải qua, không sở hữu toàn bộ ký ức riêng của các vật chủ cũ.
- **Hiện trạng đề xuất:** tự do, đang nương ở một sinh vật sống chưa chọn danh tính; không gán vật chủ bắt buộc phải là người hoặc phải mạnh hơn nó. Đổi điểm neo cần tương thích và sự tiếp nhận, không là đường thoát bất tử trước mọi nguy hiểm.
- **Hậu duệ để khảo sát:** nhánh chia sẻ một giác quan; nhánh hoạt động trong những lúc vật chủ ngủ nông; nhánh ổn định hình thái tốt hơn nhưng có kết nối cảm nhận yếu. Chưa duyệt hình dạng hoặc mối quan hệ sinh học giữa các nhánh.
- **Cơ sở hình/card để chốt sau:** linh thể phải có một hình thái nhận diện được; tránh đốm sáng chung hoặc dùng nguyên tạo hình Linh hỏa. Loài này không lấy cảm xúc tiêu cực của nạn nhân làm thức ăn và không mặc định bám theo kẻ uy hiếp như Linh hỏa đã chốt.

#### Đối chiếu năm dòng đã chốt

| Ứng viên | Vật chủ cung cấp | Thủy Tổ tác động ngược lại | Ranh giới cần giữ |
| --- | --- | --- | --- |
| Song Mạch | Nhiệt, dưỡng chất và nơi gắn | Cùng chịu tổn thương, hỗ trợ mô/cơ quan | Hai cơ thể sống hợp tác; không đồng nhất hai linh hồn. |
| Xích Tủy | Nguồn dinh dưỡng từ cơ thể | Kích thích huy động sức lực rồi rút nguồn nuôi | Tác động sinh lý, không điều khiển trực tiếp ý nghĩ/vận động. |
| Dị Tâm | Cơ thể để vận hành và nuôi ký sinh thể | Giành quyền điều khiển vận động | Vật chủ còn nhận thức; không sao chép mọi kiến thức. |
| Ly Thai | Điều kiện cho một giai đoạn phát triển | Tạo mầm rồi tách thành thành thể độc lập | Quan hệ có giai đoạn kết thúc, không phải cả đời phải chiếm thân. |
| Túc Linh | Điểm neo sống để duy trì hình thái | Chia sẻ giác quan và tải tỉnh thức | Nương thân tinh thần có tiếp nhận; không thay luật linh hồn toàn thế giới. |

Năm dòng đã được chốt nội dung, không hỏi duyệt lại cùng quyết định. Trước khi phác cần thống nhất hình thể, sinh cảnh, đời sống và dấu hiện diện theo nguồn/giải phẫu, xem trực tiếp ref minh họa phù hợp và ảnh chuẩn Ashborne. Chưa tạo ảnh trong lượt làm nội dung này. Card phải nhận diện được chính Thủy Tổ; nếu có vật chủ cần làm rõ vai trò, không để hình vật chủ thay thế thiết kế cá thể đầu nguồn. Chưa bổ sung chỉ số, cơ chế trang bị cộng sinh hoặc tích hợp game. Bốn dòng hướng 5 đã chốt giữ nguyên; bộ Ấn Thú cũ tiếp tục chỉ là tham khảo.

### Hướng 4 — Thiên Diện: bốn dòng đã chốt nội dung — 02/12/2026

**Duyệt ngày 02/12/2026:** người dùng xác nhận “chốt dàn này nha” đối với Bách Tướng, Vạn Bì, Nghịch Cốt và Hợp Tướng. Chốt tên, bản chất/nguồn gốc, quyền năng và giới hạn, lịch sử cùng hiện trạng đã trình bày; tại lần duyệt này tổng số tăng lên **13 dòng đã chốt**, tổng hiện hành xem phần trạng thái đầu mục. Các nhãn “đề xuất” trong hồ sơ bên dưới phản ánh trạng thái lúc trình bày trước lần duyệt này. Hình thể, nhánh hậu duệ cụ thể, chỉ số và hiệu ứng thẻ tiếp tục chưa chốt. **Thiên Diện** là tên nhóm làm việc, không xác nhận bốn dòng cùng huyết thống và không giới hạn cả nhóm ở bốn dòng.

Trọng tâm là sinh vật thay đổi **chính cơ thể mình**, khác với quan hệ vật chủ của Tá Mệnh. Diện mạo, bề mặt, cấu trúc tái tạo và bộ phận chức năng là bốn cơ chế riêng; không chỉ đổi con vật đang được sao chép. Nhóm theo cơ chế không đồng nghĩa bốn cá thể cùng tổ tiên. Mỗi Thủy Tổ vẫn có cơ thể/bản ngã riêng và mạnh nhất trong dòng của mình; hình dạng được học không tự trao ký ức, quyền năng nguyên thủy hoặc phả hệ của đối tượng mẫu.

#### Nguồn đối chiếu

| Nguồn | Nội dung xác nhận được | Ranh giới với thiết kế Ashborne |
| --- | --- | --- |
| [Doppelganger, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#Doppelganger) | Biến thành hình người và có khả năng đọc ý nghĩ. | Bách Tướng lấy chất liệu ngụy trang; không nhập đọc ý nghĩ, tạo vật dụng hoặc toàn bộ đặc tính của hình mẫu. |
| [Mimic, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#Mimic) | Biến dạng giống vật thể. | Vạn Bì chỉ phát triển bề mặt cơ thể, không mặc định là thủy tổ của Mimic Ashborne đã có; không nhập bẫy rương, mặt dính hoặc axit. |
| [Troll, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#Troll) | Tái tạo, mọc lại bộ phận; các mảnh chi có cơ chế riêng. | Nghịch Cốt lấy ý tưởng tái tạo làm cơ sở đổi cấu trúc. Không tự nhập hình thể cự nhân, phả hệ Troll, chi rời tự sinh cá thể hoặc toàn bộ luật hồi phục. |
| [Chimera, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#Chimera) | Một cơ thể kết hợp nhiều bộ phận và kiểu tấn công. | Hợp Tướng phát triển cơ chế phối hợp/tái bố trí, không sao chép tổ hợp đầu sư tử–dê–rồng hoặc mặc định mọi Chimera có khả năng tự đổi cơ quan. |
| [Worm, Toei](https://www.kamen-rider-official.com/zukan/phantoms/1081) | Sao chép ngoại hình, ký ức, thói quen; có hiện tượng lẫn bản ngã. | Chỉ dùng câu hỏi về diện mạo và nhận diện cho Bách Tướng. Không sao chép con người nguyên vẹn hoặc quy tắc xử lý người bị mạo danh. |
| [Roidmude, từ điển Toei](https://www.kamen-rider-official.com/dictionaries/keywords_for_exact_title_search?search_dictionaries_form%5Bkeyword_for_exact_title%5D=%E3%83%AD%E3%82%A4%E3%83%9F%E3%83%A5%E3%83%BC%E3%83%89&utf8=%E2%9C%93) | Sinh mệnh nhân tạo có thể tạo màng giống da người và giả các dữ liệu sinh học. | Đặt câu hỏi về bề mặt sinh vật cho Vạn Bì, không nhập cơ thể máy, đánh số lõi, nạn đóng băng hoặc hệ công nghệ Drive. |
| [Smash, từ điển Toei](https://www.kamen-rider-official.com/dictionaries/keywords_for_exact_title_search?search_dictionaries_form%5Bkeyword_for_exact_title%5D=%E3%82%B9%E3%83%9E%E3%83%83%E3%82%B7%E3%83%A5&utf8=%E2%9C%93) | Dạng biến đổi từ thí nghiệm, gây mất tự chủ và có giới hạn chịu đựng. | Dùng câu hỏi về cái giá khi đổi cơ thể cho Nghịch Cốt. Cơ chế tự tái tạo bên dưới là đề xuất khác, không dùng khí Nebula, bình hoặc tổ chức thí nghiệm của Build. |
| [Gene Dopant, Toei](https://www.kamen-rider-official.com/zukan/phantoms/1361) | Thao tác/tái tổ hợp để tạo một vật thể khác từ hai đối tượng. | Hợp Tướng chỉ học và tổ chức bộ phận trên cơ thể mình; không tự có quyền ghép hai cá thể khác hoặc tạo bất kỳ thứ gì theo ý muốn. Không dùng Memory hay tạo hình DNA mixer. |

Nguồn chỉ định hướng chất liệu; toàn bộ nguồn gốc, quyền năng và lịch sử dưới đây là sáng tạo đề xuất. Chưa chọn/ref hình thể trực tiếp cho bản phác; các mô tả cơ sở card là yêu cầu cần xử lý khi bước sang art. Không đưa tài nguyên hoặc cá thể thuộc bộ Ấn Thú cũ trở lại thông qua các tên mới.

#### Bách Tướng — dòng mạo thể

- **Nguồn gốc và bản chất đề xuất:** một sinh vật có mô sống linh hoạt, phát triển khả năng giữ lại những dáng đã quan sát và luyện tập. Nó từng sống sót giữa những sinh vật cổ mạnh hơn bằng cách mô phỏng dáng con non, đồng loại hoặc tư thế khiến đối phương ngừng săn. Các mầm của chính nó mở đầu một dòng mạo thể; đối tượng được bắt chước không trở thành tổ tiên của dòng.
- **Quyền năng nguyên thủy — Phỏng Tướng (người dùng xác định lại 12/12/2026):** ba loài đang thiết kế của Bách Tướng có cùng cơ chế: mô phỏng hình thể và **mọi khả năng của loài vật mẫu**, gồm năng lực đặc trưng thực sự, trong đúng môi trường của loài Bách Tướng tương ứng. Ba phạm vi là **trên không**, **dưới nước**, **trên/trong đất**. Mỗi diện mạo mô phỏng luôn có **một đặc điểm bị lệch so với loài mẫu**; dấu lệch là nhận diện, không mặc định làm suy giảm năng lực đã sao chép. Mỗi cá thể có một loài vật ưa thích và thường giữ diện mạo ấy, vẫn có thể mô phỏng loài khác trong phạm vi môi trường của mình. Khi mới sinh, mỗi loài có một hình thái sơ sinh chung riêng, tương ứng ba môi trường có ba kiểu nhận diện. Bỏ giới hạn cũ chỉ sao diện mạo/giọng/cử động, bỏ điều kiện trưởng thành khóa dáng, và không tự khôi phục giới hạn khối lượng/khung hoặc hao sức vì khác thân gốc chưa được nêu trong thiết lập mới. Chi tiết lấy mẫu, trường hợp sinh vật sống qua nhiều môi trường, nội dung ký ức/tri thức và thông số thẻ chưa được xác định thêm.
- **Lịch sử cá thể:** sau nhiều lần thoát chết bằng những dáng mượn, nó dùng chính những dáng ấy để nuôi thế hệ đầu. Hậu duệ học cách nhận tổ tiên qua giọng và hành vi, trong khi chưa từng biết thân gốc của nó. Đến lúc hai nhánh hậu duệ xem hai diện mạo khác nhau là hai kẻ đầu nguồn riêng, Bách Tướng buộc phải để lộ cơ thể thật để xác nhận cùng một lịch sử. Sự kiện ấy không tạo thêm Thủy Tổ; nó cho thấy chính sự che giấu của cá thể gốc đã làm dòng mình hiểu sai nguồn cội.
- **Hiện trạng đề xuất:** còn tự do; giữ một diện mạo riêng khi ở cạnh hậu duệ đã nhận ra nó. Hình gốc và dấu nhận diện chưa được thiết kế, không chốt rằng nó là người hoặc không có mặt.
- **Ba loài đang triển khai theo người dùng 12/12/2026:** loài trên không, loài dưới nước và loài trên/trong đất; cùng đầy đủ cơ chế Phỏng Tướng mới, phân biệt bằng môi trường mô phỏng và hình thái sơ sinh. Tên tạm đề xuất lần lượt **Thiên Mạo, Uyên Mạo, Địa Mạo**. Các đề xuất hai loài Mạo Diện/Định Tướng, giới hạn biến hình suốt đời so với khóa dáng trưởng thành trước đây đã được thay bằng hướng ba loài này. Chưa tự sửa thiết lập hậu duệ tầng 5 trong lượt thiết kế ba loài tầng 4.
- **Cơ sở card:** phân biệt rõ hình thái sơ sinh chung của từng loài với diện mạo ưa thích riêng của từng cá thể. Mỗi lần mô phỏng có một chi tiết lệch; chưa quy định chi tiết ấy phải luôn là cùng một bộ phận trong mọi hình dạng. Không lấy một diện mạo ưa thích mẫu làm hình thể bắt buộc cho cả loài, hoặc cộng các diện mạo thành loài/cá thể mới.

**Triển khai thử ba loài Bách Tướng — 12/12/2026:** sau khi xác nhận cơ chế ba môi trường, người dùng yêu cầu thiết kế cả ba loài và cho phép đặt tên. Tên tạm: **Thiên Mạo** (trên không), **Uyên Mạo** (dưới nước), **Địa Mạo** (trên/trong đất). Đã dựng một ảnh sáu hình, chia ba cột: hàng trên là ba hình thái sơ sinh đề xuất, hàng dưới là ba diện mạo ưa thích ví dụ của cùng các cá thể, **không phải sáu loài**. Thiên Mạo có thân nhỏ linh hoạt, hai cánh màng và hai chân sau; Uyên Mạo có thân túi mềm với tám tay ngắn nối màng; Địa Mạo có bốn chân, cặp bàn chân trước rộng có móng đào. Các diện mạo ví dụ: chim ưng có một lông đuôi cong dài khác mẫu; cá đuối có đuôi chẻ đôi; cáo có một tai tròn trong khi tai còn lại đúng dáng cáo. Đây là mẫu lựa chọn cá thể và mẫu dấu lệch, không bắt buộc cả loài phải thích cùng một con vật hoặc lệch cùng bộ phận. Ảnh xem ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-c2022164-fbca-4ca3-af86-47604de6f8c6.png`; tên/hình thể và chi tiết dấu lệch **chờ người dùng duyệt**, chưa xuất art thử vào dự án. Cơ chế mô phỏng mọi khả năng trong đúng môi trường cùng một đặc điểm lệch đã được người dùng xác nhận trước bước phác. Đã dùng ảnh chuẩn Ashborne, Doppelganger D&D (mô sống biến dạng, không nhập cơ thể người), Giant Bat D&D (cấu trúc cánh màng) và ảnh bạch tuộc bắt chước tự nhiên làm đầu vào tham chiếu. Đối chiếu thêm [Smithsonian về cấu trúc cánh dơi](https://www.si.edu/spotlight/bats/batfacts) và [WDFW về bàn chân đào của chuột chũi](https://wdfw.wa.gov/species-habitats/living/species-facts/moles) cho đặc tính ba thân sơ sinh; đây là thiết kế fantasy Ashborne, không gọi các thân ấy là loài tự nhiên hoặc hình thể chuẩn D&D. Phạm vi chỉ phác tĩnh, không có animation, sprite, rig, thông số thẻ hoặc sửa code.

**Duyệt ba loài Bách Tướng — 12/12/2026:** người dùng xác nhận “đẹp luôn ấy chứ <3 Chốt loài này như vậy nha. Dòng tiếp theo”. Chốt **Thiên Mạo — trên không**, **Uyên Mạo — dưới nước**, **Địa Mạo — trên/trong đất**, gồm ba hình thái sơ sinh trong ảnh và cùng cơ chế Phỏng Tướng mới: mô phỏng hình thể cùng mọi khả năng thực sự của loài vật đúng môi trường; mỗi diện mạo có một đặc điểm lệch; mỗi cá thể có một loài ưa thích thường giữ và vẫn có thể đổi dạng. Ba ví dụ chim ưng có một lông đuôi cong dài, cá đuối đuôi chẻ đôi và cáo có một tai tròn được giữ như các lựa chọn cá thể minh họa; không áp thành kiểu biến hình/dấu lệch bắt buộc toàn loài. Chốt ảnh ba cặp hình, hàng trên sơ sinh/hàng dưới diện mạo ưa thích; không đếm thành sáu loài. Các tên tạm/chờ duyệt trong ghi chú trước phản ánh thời điểm trước lần chốt này. Đã xuất nguyên [ảnh ba loài](art/concept/bach-tuong/bach-tuong-thien-mao-uyen-mao-dia-mao-art.png); [manifest](art/concept/bach-tuong/manifest.json) ghi nguồn, prompt, phạm vi và SHA-256. Hai loài đề xuất cũ Mạo Diện/Định Tướng đã được thay. Phạm vi duyệt là concept và phác tĩnh, chưa có asset runtime, animation, rig hoặc sửa code.

#### Vạn Bì — dòng mô phỏng bề mặt

- **Nguồn gốc và bản chất đề xuất:** sinh vật có lớp mô ngoài ghi lại đặc điểm của những bề mặt tiếp xúc. Các thế hệ tách từ lớp mô sinh trưởng của nó mở đầu dòng hậu duệ. Nó tự tạo lớp phủ trên thân, không phải một cộng sinh thể mặc lên sinh vật khác hoặc cá thể Mimic được đổi tên.
- **Quyền năng nguyên thủy — Tàng Bì:** tái tạo màu, độ nhám, cách phản sáng và một phần kết cấu bề mặt bằng vật chất cơ thể có thể xử lý. Nó có thể nuôi lớp phủ cứng hoặc mềm hơn tùy nguồn nuôi, nhưng vẻ ngoài giống đá/kim loại không tự cho độ bền và tính chất thật của vật mẫu. Vật liệu hiếm cần được lấy vào, lớp dày làm thân nặng và giảm cảm giác; không biến toàn bộ cơ thể thành bất kỳ vật chất nào.
- **Lịch sử cá thể:** trong thời đại Thủy Tổ, mỗi lần đổi bãi sống hoặc thoát một đòn nguy hiểm, nó lại giữ thêm một lớp bảo vệ. Những lớp phủ từng cứu nó về sau che kín cả cơ quan cảm nhận. Nó còn sống nhưng phải dùng hậu duệ làm dấu dẫn đường, trong khi chính con cháu không nhận ra phần thân bên dưới. Lần lột bỏ những lớp đã tích lũy là quyết định chấp nhận bị thương trở lại để tự tiếp xúc với thế giới. Di sản của dòng là khả năng thay da cùng nhu cầu phải bỏ lớp cũ.
- **Hiện trạng đề xuất:** tự do, có kỳ ngủ/lột để tái tạo lớp ngoài. Không gán mọi bộ da cũ có ý thức, chứa linh hồn hoặc tự thành hậu duệ; chỉ mô sinh trưởng còn khả năng tạo mầm mới liên quan sinh sản.
- **Hậu duệ để khảo sát:** nhánh ngụy trang quang học; nhánh tạo lớp phủ bảo vệ; nhánh thay đổi kết cấu bám/trượt nhưng mất khả năng đổi màu phong phú. Không tách Thủy Tổ theo từng chất liệu sao chép.
- **Cơ sở card:** thân và cấu trúc nhận diện phải giữ rõ khi thay bề mặt; không để cả tranh biến thành một tảng đá, thanh kim loại hoặc mảng texture không có cơ thể đọc được.

**Duyệt ba loài Vạn Bì — 12/12/2026:** người dùng xác nhận “chốt 3 loài này nha” sau bản phác chung và phần làm rõ năng lực. Chốt **Kính Bì**: thằn lằn cổ bốn chân, thân dẹt, đuôi dài và nếp da linh hoạt, thiên ngụy trang; **Thô Giáp**: cua hộp mai thấp rộng, hai càng khép thành chắn trước thân, thiên lớp phủ bảo vệ; **Niêm Túc**: bọ que không cánh, hai râu, sáu chân có đệm bám lớn, thiên bám–trượt. Dùng bản chung mới nhất đã chỉnh chân Niêm Túc. Cả ba cùng **Tàng Bì**: chủ động thay lớp bề mặt về màu/độ phản sáng, độ nhám/cứng và lớp phủ, độ bám/ma sát; giữ cấu trúc cơ thể riêng. Khác sở trường/cách khai thác, không tự biến ba công dụng thành ba quyền năng độc lập hoặc giới hạn mỗi loài chỉ còn một công dụng. Các hướng nghiên cứu trước chỉ là lịch sử trước lần chốt loài này. Đã xuất nguyên [ảnh ba loài](art/concept/van-bi/van-bi-kinh-bi-tho-giap-niem-tuc-art.png); [manifest](art/concept/van-bi/manifest.json) ghi nguồn tham khảo tự nhiên/D&D, prompt phác và sửa chân, phạm vi cùng SHA-256. Phác tĩnh theo style Ashborne, chưa phải asset runtime; chưa có cảnh sinh hoạt/dấu hiện diện riêng, sprite, animation, rig hoặc sửa code.

#### Nghịch Cốt — dòng tái tạo đổi cấu trúc

- **Nguồn gốc và bản chất đề xuất:** cá thể đầu nguồn có khả năng tái tạo bằng nhiều cách tổ chức mô, thay vì luôn mọc lại đúng cấu trúc trước. Những thế hệ sau thừa hưởng các cấu trúc ổn định ở những giai đoạn khác nhau của nó; đây là sinh sản trong một dòng, không phải phần cơ thể bị chém rời tự động thành loài mới.
- **Quyền năng nguyên thủy — Cải Thể:** trong quá trình hồi phục, thay cách bố trí xương, mô chịu lực hoặc cơ quan để thích nghi với sức ép đã trải qua. Nó phải sống sót trước, có nguồn nuôi và thời gian tái cấu trúc. Một lần trúng đòn không tự cho miễn nhiễm. Cải thiện sức chịu đựng có thể giảm tốc độ hoặc mất một chức năng khác; không có bản tối ưu đồng thời cho mọi điều kiện. Tổn thương vượt khả năng tái tạo vẫn có thể giết nó.
- **Lịch sử cá thể:** qua các cuộc giao tranh thời cổ, nó từng liên tục tái tạo để loại bỏ những điểm bị đối phương khai thác. Đến khi cần trở lại cách vận động ban đầu, nó phát hiện cấu trúc hỗ trợ đã bị chính những lần cải tạo sau thay mất. Các nhánh hậu duệ còn giữ những dáng cơ thể nó từng có, trong khi cá thể gốc không thể tùy ý trở về tất cả. Nó bắt đầu lưu lại các kiểu cấu trúc trong dòng con, nhưng không có quyền thu hồi cơ thể con cháu hoặc lấy nguyên quyền năng của chúng về mình.
- **Hiện trạng đề xuất:** còn sống; chưa ấn định địa điểm hoặc trạng thái phong ấn. Tuổi thọ dựa vào duy trì và tái tạo mô, không là bất tử do chịu đòn. Việc có bị giữ vì hành vi cụ thể cần được viết riêng nếu chọn hướng đó.
- **Hậu duệ để khảo sát:** nhánh thiên sức chịu đựng; nhánh thiên vận động; nhánh tái tạo nhanh nhưng ít đổi cấu trúc. Không mặc định chúng là Troll Ashborne hoặc thay nguồn gốc của chủng đã có.
- **Cơ sở card:** cần một cấu trúc hiện tại rõ với dấu của các lần tái tạo. Vết thương và dị dạng không thay cho giải phẫu; không dùng hiệu ứng hồi phục để che thân.

**Duyệt ba loài Nghịch Cốt — 16/12/2026:** người dùng xác nhận “ái chà nhìn tuyệt vời quà nhỉ<3, chốt v đi nha, dòng tiếp theo đi”. Chốt **Trọng Cốt**: cổ thú gợi tê giác bốn chân, vai–chân nặng chắc, sừng mũi rộng dẹt và các gờ mô chịu lực liền thân; **Nhu Cốt**: kỳ giông cổ bốn chân, mang ngoài phân nhánh, thân dài, đuôi khỏe, nếp mô lớn quanh khớp; **Tái Cân**: cổ thú gợi kangaroo, hai chân sau lớn, hai chi trước nhỏ, bàn chân dài, hông và đuôi khỏe. Cả ba cùng **Cải Thể**: tái tổ chức cơ thể khi hồi phục để thích nghi với sức ép đã sống sót qua, cần nguồn nuôi và thời gian theo hồ sơ dòng. Khác cấu trúc và sở trường, không tự chia năng lực thành ba phần độc quyền xương/mô mềm/cơ–gân. Đã xuất nguyên [ảnh ba loài](art/concept/nghich-cot/nghich-cot-trong-cot-nhu-cot-tai-can-art.png); [manifest](art/concept/nghich-cot/manifest.json) ghi nguồn tự nhiên/D&D, prompt và SHA-256. Phác tĩnh theo style Ashborne; chưa có cảnh sinh hoạt/dấu hiện diện riêng, sprite, animation, rig, kiểm chứng runtime hoặc sửa code.

#### Hợp Tướng — dòng tổ hợp chức thể

- **Nguồn gốc và bản chất đề xuất:** sinh vật có những phần cơ thể có thể tái bố trí theo chức năng. Qua việc quan sát và sử dụng cơ thể, cá thể gốc học thêm các kiểu bộ phận rồi tự nuôi chúng từ mô của mình. Các thế hệ sau ổn định thành những tổ hợp hẹp hơn. Không sinh ra từ việc ghép tùy ý nhiều loài hoặc nuốt một sinh vật để biến nó thành hậu duệ.
- **Quyền năng nguyên thủy — Hợp Thể:** phát triển và phối hợp các bộ phận đã học cách vận hành, trong giới hạn vật chất, nguồn nuôi và sự tương thích. Bộ phận săn mồi, di chuyển và cảm nhận có thể được dùng cùng nhau, nhưng tranh chỗ, trọng lượng và nhu cầu trao đổi chất. Nó không lấy quyền năng nguyên thủy, tri thức hay phép của đối tượng chỉ bằng việc học cơ quan; đổi cấu trúc cần thời gian, không tăng sức mạnh vô hạn bằng cách cộng thêm bộ phận.
- **Lịch sử cá thể:** trong thời đại Thủy Tổ, nó từng tin rằng có đủ mọi bộ phận hữu dụng sẽ khắc phục mọi điểm yếu. Một lần tăng trưởng quá mức khiến các hệ cơ quan tranh nguồn nuôi, nhiều phần suy cùng lúc. Nó sống sót sau khi bỏ đi các tổ hợp không thể cùng tồn tại. Các nhánh hậu duệ ngày nay đi theo những tổ hợp khác nhau, mỗi nhánh giữ một phần khả năng của cá thể đầu nguồn. Hợp Tướng tiếp tục thử cách phối hợp, nhưng không xem con cháu là phần cơ thể cần thu hồi hoặc những bản lỗi phải sửa cho giống mình.
- **Hiện trạng đề xuất:** tự do, có những giai đoạn đổi tổ hợp rồi ổn định để hồi phục. Chưa chốt số bộ phận, hình thái chính hoặc nguyên tố; không tự có quyền tái cấu trúc cá thể khác như nguồn Gene Dopant.
- **Hậu duệ để khảo sát:** nhánh ưu tiên săn trên bộ; nhánh di chuyển qua nhiều loại nền; nhánh có nhiều cơ quan cảm nhận nhưng thân chiến đấu gọn. Chọn những chức năng khác thực chất, không mặc định tất cả có ba đầu hoặc cùng một tổ hợp thú.
- **Cơ sở card:** chốt một tổ hợp chính rõ và cân bằng hình khối, các bộ phận có quan hệ giải phẫu; không làm một tranh ghép nhiều quái hoặc dàn đều mọi biến thể trong ô tranh.

**Duyệt ba loài Hợp Tướng — 17/12/2026:** người dùng xác nhận “chốt nhá, dòng tiếp theo”. Chốt **Hiệp Nha**: cổ thú săn gợi báo, bốn chân đi, một đuôi và hai chi phụ mềm sau vai có ngón móc để ghì/kéo mồi; **Du Hợp**: sinh vật gợi ếch cây cổ bốn chi, bàn chân bám có màng, màng lượn nối thân–chi và một đuôi khỏe (cấu tạo fantasy); **Thính Quan**: cổ thú đào hang gợi chuột chũi bốn chân, chân trước đào rộng, vành tua quanh mõm và hai phiến cảm giác xòe sau đầu. Cả ba cùng **Hợp Thể** như hồ sơ dòng: tự nuôi và phối hợp các bộ phận đã học cách vận hành; săn mồi, vận động và cảm nhận là sở trường/tổ hợp ưa dùng, không giới hạn mỗi loài vào một công dụng độc quyền. Đã xuất nguyên [ảnh ba loài](art/concept/hop-tuong/hop-tuong-hiep-nha-du-hop-thinh-quan-art.png); [manifest](art/concept/hop-tuong/manifest.json) ghi nguồn tự nhiên/D&D, prompt và SHA-256. Phác tĩnh theo style Ashborne; chưa có cảnh sinh hoạt/dấu hiện diện riêng, sprite, animation, rig, kiểm chứng runtime hoặc sửa code.

#### Kiểm tra phân biệt trước khi phác

| Ứng viên | Thứ học được | Giới hạn chủ đạo | Khác với các dòng đã chốt |
| --- | --- | --- | --- |
| Bách Tướng | Hình thể và mọi khả năng thực sự của loài vật mẫu | Đúng môi trường của một trong ba loài; luôn có một đặc điểm lệch | Mỗi loài có hình thái sơ sinh riêng; mỗi cá thể chọn diện mạo ưa thích, không chiếm vật chủ như Dị Tâm. |
| Vạn Bì | Đặc điểm bề mặt và lớp phủ | Vật chất xử lý được, độ dày và cảm giác | Cơ thể tự nuôi lớp ngoài, không sống trên thân đối tác như Song Mạch. |
| Nghịch Cốt | Cách tổ chức mô qua sức ép đã trải qua | Phải sống sót, hồi phục và trả giá bằng chức năng khác | Tái tạo một cá thể, không tạo mối nối với quần thể như Cổ Căn hoặc phân thân như Sơn Cốt. |
| Hợp Tướng | Cách phối hợp các bộ phận chức năng | Nguồn nuôi, không gian và tương thích | Tự nuôi cơ quan, không thu hồi đời sống của những cá thể khác. |

Bốn dòng đã chốt nội dung, không hỏi duyệt lại cùng quyết định. Trước khi phác cần chọn nguồn hình và xem trực tiếp ref phù hợp, đối chiếu chuẩn Ashborne, thống nhất giải phẫu, dấu hiện diện và cảnh sống. Cả bốn cần dấu nhận diện ổn định khi thu nhỏ vào card; biến hình không là lý do mỗi lần xuất hiện trông như một sinh vật khác hẳn. Chưa tạo/chỉnh art, chốt chỉ số, hiệu ứng thẻ hoặc thay code. Quy định bộ Ấn Thú cũ chỉ tham khảo tiếp tục có hiệu lực.

### Hướng 2 — Khuyết Thể: bốn dòng đã chốt nội dung — 05/12/2026

**Duyệt ngày 05/12/2026:** người dùng xác nhận “chốt các tộc đã làm nha”, chốt Phệ Thiết, Tàn Tức, Hư Hài và Vô Lệnh sau bốn nhóm đã trình bày. Tại lần duyệt này tổng số tăng lên **17 dòng đã chốt**; tổng hiện hành xem trạng thái đầu mục. Phạm vi gồm tên, bản chất/nguồn gốc, quyền năng và giới hạn, lịch sử cùng hiện trạng đã trình bày. Các nhãn “đề xuất” bên dưới phản ánh trạng thái trước lần duyệt này; chi tiết còn mở, hình thể, các loài hậu duệ cụ thể, chỉ số và hiệu ứng thẻ tiếp tục chưa chốt. **Khuyết Thể** là tên nhóm làm việc; không buộc nhóm chỉ có bốn dòng hoặc cùng một nguồn gốc.

Điểm chung là một thiếu hụt thiết yếu trong cách tồn tại: vật chất cấu trúc, mồi khởi động, ranh giới giữ cơ thể hoặc khả năng tự phát động hành động. Đây phải là giới hạn còn hiệu lực cả khi trưởng thành, không chỉ tên gọi cho việc cần ăn, thiếu sức mạnh hoặc chưa tiến hóa đủ. Cốt truyện bắt đầu từ cá thể đầu nguồn và thời đại Thủy Tổ, trước vai trò trong xã hội hiện tại. Mỗi ứng viên mạnh nhất trong dòng riêng; thiếu hụt không tự có nghĩa là yếu hơn mọi sinh vật khác.

#### Nguồn đối chiếu

| Nguồn đã đọc | Nội dung nguồn xác nhận | Phần biến đổi riêng cho Ashborne |
| --- | --- | --- |
| [Rust Monster, Basic Rules 2014](https://www.dndbeyond.com/monsters/17001-rust-monster) | Định vị sắt bằng mùi; tiếp xúc làm hư hại kim loại theo giới hạn trong stat block. | Phệ Thiết phân giải kim loại thích hợp để xây cấu trúc thân là sáng tạo đề xuất; nguồn được đọc không xác nhận cơ chế ấy. Không mặc định hình bọ hoặc tự nhập chỉ số ăn mòn. |
| [Greeed, từ điển Toei](https://www.kamen-rider-official.com/dictionaries/keywords_for_exact_title_search?search_dictionaries_form%5Bkeyword_for_exact_title%5D=%E3%82%B0%E3%83%AA%E3%83%BC%E3%83%89&utf8=%E2%9C%93) | Sinh mệnh nhân tạo có ý chí và ham muốn nảy sinh từ một bộ vật chất cố tình bị làm thiếu. | Dùng câu hỏi về sự thiếu hụt; không nhập bộ huy chương, số lượng, tổ hợp động vật hoặc nhân vật của OOO. |
| [Fire Elemental, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#FireElemental) | Cơ thể mang đặc tính lửa, gây cháy và bị nước gây tổn hại. | Tàn Tức có thân riêng, cần mồi khởi động là đề xuất Ashborne; không gọi điều này là tập tính chuẩn D&D hoặc nhập mọi tính chất cơ thể lửa. |
| [Orphnoch và nhà vua, từ điển 555 của Toei](https://www.kamen-rider-official.com/dictionaries/works_search?search_dictionaries_form%5Bicon%5D=16&search_dictionaries_form%5Bkamen_rider_id%5D=4&utf8=%E2%9C%93) | Cơ thể tiến hóa quá nhanh chịu giới hạn tuổi thọ; quyền năng của nhà vua giải quyết số phận ấy. | Khảo sát sự sống lệ thuộc điều kiện bên ngoài cho Tàn Tức. Không nhập hồi sinh người chết, nhà vua cứu cả tộc hoặc bất tử; mồi lửa không được suy ra từ nguồn. |
| [Air Elemental và Animated Armor, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks) | Một loài có dạng khí linh hoạt; một loài là vật thể dạng giáp thuộc Construct. | Hư Hài cần vật chứa và Vô Lệnh có ý thức/quyền từ chối là sáng tạo mới. Stat block không xác nhận hai cơ chế đó; không nhập mặc định hình giáp, trí tuệ hoặc nguồn gốc của Construct D&D. |
| [Gamma Assault, Toei](https://www.kamen-rider-official.com/zukan/phantoms/1128) | Có thể lấy vật thể/năng lượng vào để cường hóa hình thái. | Gợi câu hỏi về cơ thể cần vật ngoài thân cho Hư Hài; không dùng Eyecon, lưu linh hồn người hoặc quy trình hóa quái từ đồ vật. |
| [Roidmude, từ điển Toei](https://www.kamen-rider-official.com/dictionaries/keywords_for_exact_title_search?search_dictionaries_form%5Bkeyword_for_exact_title%5D=%E3%83%AD%E3%82%A4%E3%83%9F%E3%83%A5%E3%83%BC%E3%83%89&utf8=%E2%9C%93) | Sinh mệnh nhân tạo có khả năng tiến hóa; không tự tạo thêm lõi ngoài số đã được chế tạo. | Đặt câu hỏi về ý chí của tạo vật cho Vô Lệnh; cách phát động, quyền từ chối và truyền dòng bên dưới thuộc Ashborne. Không nhập số lõi, công nghệ hoặc mặc định sinh sản như Roidmude. |

Nguồn trên được đối chiếu ở cấp nội dung; chưa chọn hay xem đủ ref giải phẫu cho bốn bản phác. Những lịch sử dưới đây là đề xuất Ashborne, không là cốt truyện chính thức D&D hoặc Rider. Bốn ứng viên không khôi phục các cá thể thuộc bộ Ấn Thú cũ bằng tên khác.

#### Phệ Thiết — dòng mượn vật chất dựng thân

- **Nguồn gốc và bản chất đề xuất:** cá thể sinh ra với mô sống không tự tạo được phần khung chịu lực cần thiết. Lần đầu phân giải và giữ lại kim loại trong khe đá nơi nó hình thành, nó mới có thể nâng thân và di chuyển. Mô sinh trưởng của nó về sau tạo các mầm con mang cùng sự thiếu hụt. Kim loại là thành phần cấu trúc bắt buộc, không chỉ là thức ăn hoặc lớp áo bảo vệ tùy chọn.
- **Quyền năng nguyên thủy — Đoạt Chất:** làm rã kim loại tương thích tại chỗ tiếp xúc, tách lấy phần dùng được rồi đưa vào khung thân để vá, thay và gia cố. Cần thời gian xử lý; lượng vật chất, khối lượng chịu được và tính tương thích đều có giới hạn. Nó không có mọi đặc tính của hợp kim đã lấy, không hấp thu phép của trang bị và không làm rã mọi vật từ xa. Khung vẫn hao mòn; thu gom thêm không thể biến nó thành cơ thể bền vĩnh viễn.
- **Lịch sử cá thể:** khi nhận thấy thân mình liên tục phải thay vật liệu, Phệ Thiết chiếm lấy một vùng kim loại lộ thiên trong thời đại Thủy Tổ và phá các đường tiếp cận. Nó dành phần tốt cho thân gốc, để cả những mầm con do mình sinh ra trưởng thành với khung yếu. Một nhánh hậu duệ học cách tận dụng kim loại vụn mà nó vứt bỏ, rồi dẫn các dòng từng bị nó đánh bật trở lại nơi tích trữ. Trong cuộc giao tranh ấy, Phệ Thiết bị đánh vỡ phần khung đã dồn tích qua nhiều đời. Nỗi sợ thiếu thân của nó đã tạo ra chính những đối thủ biết rõ thân ấy được dựng ra sao.
- **Hiện trạng đề xuất:** còn sống, thu mình trong phần lãnh địa cũ để dựng lại khung. Chưa xác định có phong ấn hay không. Nó vẫn giữ ý muốn đoạt lại nguồn vật liệu; thất bại chưa làm cá thể này tự động trở nên hiền lành.
- **Hậu duệ để khảo sát:** nhánh xử lý vật liệu thô nhưng khung giòn; nhánh chọn kim loại kỹ hơn để dựng khung linh hoạt; nhánh thay từng phần rất tiết kiệm nhưng phục hồi chậm. Chưa chốt loài cụ thể hoặc hình bọ. Khác Vạn Bì ở chỗ mất vật liệu cấu trúc sẽ làm thân không chịu lực được, dù lớp da vẫn nguyên.

**Xem thử ba loài Phệ Thiết — 12/12/2026:** sau phần thảo luận hình thể, người dùng yêu cầu xem đủ **ba loài** (sửa nhầm số hai thành ba). Đã tạo một ảnh xem trước chung, từ trái qua phải: **Thiết Túc** (thân thấp bốn chân, chân khung kim loại có khoảng rỗng, râu phân nhánh), **Liêm Khung** (nền dơi, hai cánh màng cong hình liềm có khung kim loại mảnh, hai chân sau) và **Thiết Loa** (nền ốc sên, thân mềm rộng, vỏ xoắn có sườn kim loại chịu lực). Tên, giải phẫu, tập tính và số loài cụ thể hiện là **đề xuất chờ duyệt**, không suy yêu cầu xem thử thành duyệt cuối. Cả ba giữ năng lực **Đoạt Chất** và giới hạn của dòng; dùng kim loại làm cấu trúc chịu lực là thiết kế Ashborne, không gán cho nguồn D&D. Ảnh ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-8a4530f9-5bae-4f04-874d-a5b11d68c60e.png`, chưa xuất art thử vào dự án. Đã đọc và đối chiếu chuẩn style/đặc tả Ashborne, xem trực tiếp và đưa vào đầu vào sinh ảnh: ảnh chuẩn style, ref Rust Monster D&D, Giant Bat D&D và mô hình Giant Snail D&D được cấp phép. Phạm vi chỉ ảnh xem ngoại hình, chưa có hồ sơ Dex đầy đủ, cảnh sinh hoạt/dấu hiện diện, sprite, animation hoặc kiểm chứng runtime.

**Điều chỉnh ba loài Phệ Thiết theo người dùng — 12/12/2026:** người dùng yêu cầu loài chân khớp đổi sang **bọ ngựa**, thay loài ốc sên bằng **tê tê**, và sửa nguồn hấp thụ của loài dơi thành **cơ thể những động vật khác thay cho mạch khoáng**. Bản xem ba loài chân khung–dơi–ốc sên phía trên là phương án cũ, chưa được duyệt. Hướng bọ ngựa và tê tê đã được người dùng chỉ định; giải phẫu fantasy chi tiết, tên mới và ảnh sửa chưa duyệt. Với dơi, đã hỏi làm rõ vật liệu lấy từ con mồi: tách kim loại trong cơ thể hay hấp thụ cả mô/xương; trong lúc chưa có câu trả lời, không tự mở rộng Đoạt Chất sang vật chất sống hoặc tự đổi nền quyền năng của cả dòng. Chưa tạo ảnh mới hoặc xuất art thử vào dự án.

**Làm rõ nguồn hấp thụ của Liêm Khung — 12/12/2026:** trả lời câu hỏi về vật liệu lấy từ con mồi, người dùng nêu “nó lấy dưỡng chất từ mọi nơi trong cơ thể con mồi, miễn sao là thứ đó nó cần”. Áp dụng cho riêng loài dơi: **hấp thụ chọn lọc dưỡng chất và vật liệu cơ thể cần từ mọi phần của cơ thể động vật**, không giới hạn ở máu hoặc nguồn mạch khoáng. Đây là biến thể fantasy được người dùng chỉ định cho Liêm Khung, không tự đổi khả năng hấp thụ của mọi loài Phệ Thiết. Không suy thành sao chép năng lực, ký ức, linh hồn hay hấp thụ vô hạn. Cơ quan tiếp xúc/hấp thụ và hình sửa cụ thể tiếp tục là phần cần trình bày trước khi phác. Hướng bọ ngựa và tê tê giữ như yêu cầu ngay trước đó; chưa chốt tên thay thế cho Thiết Túc/Thiết Loa, chưa tạo ảnh sửa.

**Vẽ lại ba loài Phệ Thiết — 12/12/2026:** người dùng yêu cầu “vẽ lại cả 3 đi” sau mô tả sửa. Đã dựng lại ảnh chung từ trái qua phải: **Thiết Liêm** (tên đề xuất thay Thiết Túc, bọ ngựa có hai chi bắt mồi với khung kim loại dạng liềm và bốn chân đi), **Liêm Khung** (dơi cánh màng hình liềm, nanh dẫn và móng bám; hấp thụ chọn lọc dưỡng chất/vật liệu từ cơ thể động vật theo làm rõ của người dùng), **Thiết Lân** (tên đề xuất thay Thiết Loa, tê tê có vảy chứa cấu trúc kim loại, đuôi dài và móng đào). Bản xem hiện hành đã sửa một chân đi và một râu thừa của bọ ngựa; ảnh ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-1134fb66-eef2-4855-951b-c177556dc089.png`. Bản chân khung–dơi–ốc sên trước đó đã được thay cho lượt thiết kế này. Ảnh chuẩn style Ashborne, ảnh mục tiêu cũ và ref giải phẫu bọ ngựa (Museum für Naturkunde Gera), Giant Bat D&D, tê tê (ZSL) đã được xem trực tiếp và đưa vào đầu vào sinh/sửa ảnh với vai trò riêng; nội dung D&D về bọ ngựa được đối chiếu từ Giant Praying Mantis SRD 3.5. Đây là cho phép phác thử, **chưa duyệt tên hay ngoại hình cuối**; không xuất art thử vào dự án, không sửa code, không tạo sprite/animation/rig hoặc kiểm chứng runtime.

**Gia cố Thiết Liêm, chọn lại dáng dơi và giữ tê tê — 12/12/2026:** người dùng xác định bọ ngựa **hấp thụ kim loại từ mạch khoáng**, yêu cầu tạo hình cứng cáp hơn; chọn hình dơi trong ảnh đính kèm `codex-clipboard-dcd9ec78-8b19-4b73-a0f8-0f9f20e269a8.png` vì bản dơi mới trông khó bay, đồng thời đánh giá tê tê đẹp và yêu cầu sửa bọ ngựa. Đã dựng ảnh xem thử mới với khung ngực/lưng, chân chịu lực và cặp liềm bọ ngựa dày chắc hơn; khôi phục dáng dơi thanh và đứng trên nền phẳng từ ref người dùng; giữ tạo hình tê tê của bản mới. **Việc đổi lại ngoại hình dơi không đổi năng lực hấp thụ chọn lọc dưỡng chất/vật liệu từ mọi phần cơ thể con mồi đã được người dùng làm rõ.** Bản xem hiện hành ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-cfe75e38-daa1-42a2-89c1-0cc73aa3bbda.png`. Đầu vào gồm ảnh chuẩn style Ashborne, bản ba loài mới làm mục tiêu, ảnh người dùng làm ref riêng cho dơi và ref giải phẫu bọ ngựa; chưa duyệt cuối bộ ba hay tên đề xuất, chưa xuất art thử vào dự án. Không có sprite, animation, rig hoặc sửa code.

**Duyệt ba loài Phệ Thiết — 12/12/2026:** người dùng xác nhận “đẹp luôn chốt như này nha. <3”, rồi yêu cầu đến dòng tiếp theo. Chốt **Thiết Liêm, Liêm Khung và Thiết Lân** theo đúng bản mới nhất `exec-cfe75e38-daa1-42a2-89c1-0cc73aa3bbda.png`, gồm tên hiện hành, tạo hình và hướng nguồn hấp thụ đã thảo luận. Thiết Liêm là bọ ngựa khung kim loại cứng cáp, lấy kim loại tương thích từ mạch khoáng; Liêm Khung dùng dáng dơi thanh từ ref người dùng chọn và hấp thụ chọn lọc dưỡng chất/vật liệu cần từ mọi phần cơ thể động vật; Thiết Lân là tê tê vảy giáp sống có cấu trúc kim loại. Biến thể của dơi áp dụng riêng loài này, không tự mở rộng hấp thụ của cả dòng hoặc thêm khả năng sao chép phép, ký ức, linh hồn. Các trạng thái chờ duyệt phía trên là lịch sử trước lần chốt này. Đã xuất đúng [ảnh bộ ba đã duyệt](art/concept/phe-thiet/phe-thiet-thiet-liem-liem-khung-thiet-lan-art.png) và [manifest](art/concept/phe-thiet/manifest.json) ghi SHA-256, prompt và nguồn ref. Phạm vi phác tĩnh ngoại hình; chưa gồm hồ sơ Dex đầy đủ, cảnh sinh hoạt/dấu hiện diện, sprite, animation, rig hoặc kiểm chứng runtime. Dòng tiếp theo để thảo luận là **Tàn Tức**.

#### Tàn Tức — dòng không tự nhóm được sự sống

- **Nguồn gốc và bản chất đề xuất:** một cơ thể sống đã hình thành nhưng quá trình vận hành chỉ bắt đầu khi nhận lửa từ bên ngoài. Sau lần được nhóm đầu tiên, nó tự duy trì quá trình ấy bằng nguồn nuôi phù hợp và truyền khả năng sinh trưởng cho dòng con. Nó không phải thi thể hồi sinh hoặc tổ tiên mặc định của mọi linh hỏa.
- **Quyền năng nguyên thủy — Dẫn Tức:** nhận một mồi lửa tương thích, duy trì và dẫn sự cháy qua những phần cơ thể có khả năng chịu được. Khi đang hoạt động nó có thể truyền mồi sang con khác, tập trung nhiệt hoặc phóng lửa bằng nguồn nuôi đã tích lũy. Khi tắt hoàn toàn, nó không tự tạo được mồi mới dù còn nguồn nuôi. Khởi động lại chỉ khả thi khi thân còn khả năng sống; tổn thương nặng hoặc ngừng quá lâu vẫn dẫn tới chết. Đây không là hồi sinh vô hạn hay hấp thu năng lượng kiểu Lôi Thai.
- **Lịch sử cá thể:** Tàn Tức từng bắt thế hệ con quay lại nhận lửa của mình sau mỗi kỳ tắt, xem quyền nhóm lại sự sống là bằng chứng chúng thuộc về nó. Nó dập những nguồn lửa mà đàn con tìm được ngoài nơi cư trú. Trong một lần thân gốc bị tắt sau giao tranh, một hậu duệ đã rời đàn mang về lửa từ một đám cháy tự nhiên và nhóm nó dậy. Cá thể mạnh nhất của dòng phải sống nhờ thứ lửa nằm ngoài quyền sở hữu của mình. Từ đó các nhánh rời đàn không còn công nhận việc được nó nhóm lửa đồng nghĩa phải phục tùng nó.
- **Hiện trạng đề xuất:** còn hoạt động, sống tách khỏi các nhánh đã rời đi. Nó vẫn cho rằng những ngọn lửa khác là sự thay thế thấp kém; mâu thuẫn trong dòng còn tồn tại, chưa viết thành một màn chuộc lỗi.
- **Hậu duệ để khảo sát:** nhánh giữ mồi lâu nhưng công suất thấp; nhánh phát nhiệt lớn nhưng dễ tắt; nhánh ngủ bảo toàn thân tốt hơn nhưng cần điều kiện khởi động khắt khe. Các kiểu này chưa phải loài mới đã duyệt. Lửa thường có thể phù hợp hoặc không tùy nhánh; không cần nhập ngọn lửa độc nhất của một cá thể cũ.

**Xem thử hai loài Tàn Tức — 12/12/2026:** sau đề xuất hình tượng và cơ chế, người dùng yêu cầu “dựng thử 2 loài này đi”. Đã tạo ảnh chung: **Dẫn Than** bên trái, long quy trên cạn có bốn chân chắc, mai sừng nhiều lớp và vùng giữ than cháy dưới mép mai; **Bộc Diệm** bên phải, cổ thú chim–bò sát hai chân lớn, đầu mỏ quặp, đuôi dài và vùng họng/ngực tích nguồn nuôi lửa. Cả hai giữ **Dẫn Tức** và giới hạn cần mồi lửa từ bên ngoài; không nhập tự nhóm sau khi tắt, hồi sinh hoặc hấp thụ lửa chữa thương từ nguồn D&D. Ảnh xem ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-508b1dbc-e01c-47c2-aa89-ee31f74f8ac2.png`; tên, số loài và hình thể hiện **chờ duyệt cuối**, chưa xuất art thử vào dự án. Đã đối chiếu cả hai tài liệu art và đưa ảnh chuẩn style Ashborne, ref Dragon Turtle D&D (bộ khung có mai, không nhập sinh cảnh biển/Steam Breath) và Giant Strider D&D (chỉ thân sinh vật, loại người cưỡi và trang bị) vào đầu vào sinh ảnh sau khi xem trực tiếp. Phạm vi chỉ ngoại hình tĩnh, không gồm hồ sơ Dex đầy đủ, cảnh sinh hoạt/dấu hiện diện, sprite, animation, rig hay kiểm chứng runtime.

**Thêm vân lửa trên mai Dẫn Than — 12/12/2026:** người dùng nhận xét mai hiện tại hơi giống rùa đất và yêu cầu thêm vài đường vân lửa. Đã thêm các vân than đỏ–cam phân nhánh có tiết chế trên những mảng mai lớn, giữ nguyên hình thể Dẫn Than và tạo hình Bộc Diệm. Bản xem hiện hành ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-44a41cc3-9a9c-4a4b-a469-a44c2e103110.png`. Đây là chỉnh nhận diện theo yêu cầu, không thêm quyền năng hoặc biến toàn thân thành dung nham; bộ đôi tiếp tục chờ duyệt cuối, chưa xuất art thử vào dự án.

**Duyệt hai loài Tàn Tức — 12/12/2026:** người dùng xác nhận “cũng cũng rồi á, chốt nha” rồi yêu cầu đến dòng tiếp theo. Chốt **Dẫn Than** và **Bộc Diệm**, gồm tên, hình tượng và biểu hiện Dẫn Tức đã thảo luận; Dẫn Than dùng bản mai **có vân lửa đỏ–cam** mới nhất, Bộc Diệm giữ tạo hình trong ảnh chung. Bản cuối là `exec-44a41cc3-9a9c-4a4b-a469-a44c2e103110.png`, đã xuất nguyên ảnh vào [art/concept/tan-tuc/tan-tuc-dan-than-boc-diem-art.png](art/concept/tan-tuc/tan-tuc-dan-than-boc-diem-art.png); [manifest](art/concept/tan-tuc/manifest.json) ghi SHA-256, nguồn ref và prompt. Cả hai vẫn cần mồi lửa từ bên ngoài khi khởi động, tự duy trì bằng nguồn nuôi và không tự nhóm sau khi tắt hẳn; không thêm quyền năng từ vân mai, không nhập hồi sinh hoặc hấp thụ lửa chữa thương. Các ghi chú chờ duyệt phía trên là lịch sử trước lần chốt này. Phạm vi duyệt là ảnh phác tĩnh ngoại hình, chưa gồm hồ sơ Dex đầy đủ, cảnh sinh hoạt/dấu hiện diện, sprite, animation, rig hoặc kiểm chứng runtime. Dòng tiếp theo để thảo luận là **Hư Hài**.

#### Hư Hài — dòng cần một thân chứa

- **Nguồn gốc và bản chất đề xuất:** sinh mệnh có thể kết tụ nhưng không tự giữ được ranh giới cơ thể khi ở ngoài vật chứa quá lâu. Một hốc vật chất vô cơ khép kín đã giúp cá thể đầu nguồn ổn định đủ lâu để hình thành nhận thức. Từ đó nó học cách dùng những thân chứa có cấu trúc tương thích. Vật chứa vô tri được vận hành như cơ thể; không là vật chủ sống hoặc xác người bị chiếm.
- **Quyền năng nguyên thủy — Định Khuôn:** giữ trạng thái kết tụ bên trong một thân chứa, vận hành các phần có cấu trúc phù hợp và chuyển sang một thân tương thích khác khi có đường nối đủ kín. Vật chứa phải được chuẩn bị, có sức bền và giới hạn vận động thực; tên gọi hay hình dáng đồ vật không tự trao chức năng. Thân vỡ khiến phần sống phân tán và suy yếu; nếu không thu lại kịp, tổn thất trở thành vĩnh viễn hoặc giết cá thể. Nó chỉ duy trì một cơ thể thống nhất tại một thời điểm.
- **Lịch sử cá thể:** trong thời đại Thủy Tổ, Hư Hài từng nối nhiều thân rỗng lại, mong không bao giờ mất toàn bộ cơ thể khi một thân bị phá. Kết quả là phần sống trải quá mỏng để điều khiển hệ thân ấy. Nó phải cắt bỏ những đoạn đã yếu, giữ một thân chính để tồn tại. Về sau, khi đã hồi phục, các mầm được tách có kiểm soát vào thân chứa riêng trở thành những hậu duệ có nhận thức độc lập. Hư Hài từng định gọi chúng trở lại để nối lại cơ thể cũ, rồi nhận ra ký ức và ý muốn của chúng đã không còn là của mình. Di sản của lần thất bại là cả một dòng sống trong thân chứa, không phải kho thân dự phòng cho cá thể gốc.
- **Hiện trạng đề xuất:** còn tự do trong một thân chính được sửa qua nhiều thời kỳ. Không có bản sao ý thức bất tử; mất thân hiện tại vẫn là nguy hiểm thật. Vật chứa đầu tiên, chất liệu và hình thể chưa chốt.
- **Hậu duệ để khảo sát:** nhánh ở thân cố định rất bền nhưng khó di chuyển; nhánh chuyển thân tốt hơn nhưng chịu phân tán kém; nhánh dùng thân nhẹ cơ động với ít sức chịu đựng. Không nhập phả hệ cho mọi golem hoặc đồ vật biết đi đã có. Khác Túc Linh ở chỗ không cần nhận thức của vật chủ sống; khác Sơn Cốt ở chỗ không tự tạo thân/phân thân từ môi trường.

**Xem thử hai loài Hư Hài — 12/12/2026:** sau đề xuất hai cấu trúc phần sống và hình thể thân chứa, người dùng yêu cầu xem hình dáng. Đã dựng ảnh chung: **Thạch Nang** bên trái, nang sống bám sâu trong thân chứa khoáng rỗng dáng cua, thân thấp rộng, càng ngắn và các khớp được màng bịt kín; một khe kín trong mờ cho thấy nang bên trong. **Dịch Hài** bên phải, sinh thể dạng dải mô linh động trong thân chứa nhẹ dáng nhện bằng gốm ngà, hai khoang thân, chân khớp kín và nắp chuyển thân ở khoang sau. Đây là thân chứa mẫu của mỗi loài; đổi vật liệu hoặc thay vỏ không tự tạo loài mới. Khác biệt đề xuất nằm ở cấu trúc nang bám sâu/chuyển chậm và dải mô có thể lập cổ nối kín để chuyển thân. Ảnh xem ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-cc4f1061-e99d-4f9e-a286-2222208937cd.png`; tên, hình thể và phân loài tiếp tục **chờ duyệt cuối**, chưa xuất art thử vào dự án. Đã đối chiếu hai tài liệu art và xem trực tiếp/đưa vào đầu vào sinh ảnh: ảnh chuẩn style Ashborne, Giant Crab D&D và Giant Spider D&D với vai trò giải phẫu. Cơ chế trú/chuyển thân là thiết lập Ashborne, không nhập tơ/độc, sinh cảnh hay toàn bộ năng lực nguồn. Phạm vi chỉ phác tĩnh ngoại hình, chưa có hồ sơ Dex đầy đủ, cảnh sinh hoạt/dấu hiện diện, sprite, animation, rig hoặc kiểm chứng runtime.

**Sửa lại nhận diện ở nhờ của Hư Hài — 12/12/2026:** người dùng chỉ ra ảnh cũ giống một khối mô nối các phần vô cơ thành bộ khung, không thể hiện sinh vật ở nhờ, và yêu cầu xác nhận hướng rồi làm lại nếu vẫn là ở nhờ. Đã xác nhận **giữ hướng sinh vật có phần sống/hình thể riêng trú trong một vật chứa vô tri**; bỏ phương án chân/càng khoáng và chân gốm được mô nối lại của ảnh trước. Bản mới phải phân biệt rõ ranh giới sinh vật–chỗ ở: chân, càng, đầu thuộc về sinh vật; vật chứa nguyên khối có miệng rõ, không có mắt/khớp/chân riêng. Đã dựng lại **Thạch Nang** dạng giáp xác với phần thân trước thò ra từ một vỏ ốc rỗng, và **Dịch Hài** dạng nhện với phần thân trước bò ra khỏi miệng một bình gốm cũ nằm nghiêng; phần thân chính còn trú bên trong. Vỏ ốc và bình gốm là vật chứa mẫu, không phải bộ xương hoặc định nghĩa loài; không chốt chúng là vật chứa bắt buộc cho mọi cá thể. Giữ Định Khuôn với phụ thuộc thân chứa/đường chuyển kín đã bàn, không nhập vật chủ sống hoặc xác chết. Ảnh xem hiện hành ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-4e1f85b3-5997-4c5b-abe9-b07c12c59099.png`; ảnh khoáng–gốm ghép mô cũ đã được thay, tên và hình mới còn chờ người dùng duyệt. Đã đối chiếu ảnh chuẩn Ashborne, giải phẫu Giant Spider D&D và tham khảo bổ trợ trực tiếp [Land hermit crab, Smithsonian](https://nationalzoo.si.edu/animals/land-hermit-crab) về cơ thể riêng trú trong vỏ mượn. Đây là phác thử, chưa xuất art vào dự án, chưa làm asset runtime hoặc sửa code.

**Hướng người dùng xác định: ở nhờ khu vực — 12/12/2026:** Thạch Nang có thể nhận cả một ngọn núi làm nhà; khi nó đi, ngọn núi đi theo. Ngọn núi cố định khi Thạch Nang ngủ hoặc được để lại khi nó chuyển nhà. Dịch Hài tương tự, nhận cả một khu rừng làm nhà và đưa khu rừng đi cùng. Bản thân hai sinh vật vẫn nhỏ, có cơ thể riêng; quy mô ngôi nhà không phải kích thước cơ thể. Đây là hướng năng lực do người dùng trực tiếp xác định, thay thế cách diễn giải hẹp rằng hai loài chỉ trú trong một hốc chứa nhỏ, và được ưu tiên khi các giới hạn thân chứa vô tri/đường nối kín cũ mâu thuẫn với hướng mới. Chưa tự mở rộng thành luật chung cho mọi loài trong dòng, chưa chốt cách chiếm/chuyển nhà, cự ly hoặc thông số chiến đấu. Người dùng thích tạo hình hai loài trong ảnh `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-b900f331-6dad-41f7-97fe-ba5c24c016ae.png` và yêu cầu giữ hình thể để thể hiện lại năng lực. Bản minh họa năng lực đang chờ duyệt ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-86199f43-e055-4027-8318-c7ae6ff43631.png`: toàn cảnh núi/rừng dịch chuyển cùng rãnh đất phía sau, hai ô tròn phóng lớn cùng cá thể nhỏ trong cảnh. Rễ chuyển động, đường sáng, bụi và vết trượt là phương án minh họa, chưa được chốt thành cơ chế bắt buộc. Đã dùng ảnh tạo hình hiện tại làm đầu vào giữ nhận diện và ảnh chuẩn Ashborne làm đầu vào style; chưa xuất art xem trước vào dự án hoặc thay code.

**Duyệt bản hiện tại của Hư Hài — 12/12/2026:** người dùng nhận xét hình hơi buồn cười và nhắc rõ hai sinh vật không phải sên, sau đó xác nhận “thôi kệ chốt vậy đã nha” và yêu cầu sang dòng tiếp theo. Chấp nhận dùng tạo hình Thạch Nang, Dịch Hài cùng bản minh họa ở nhờ khu vực hiện tại; không ghi thành người dùng hoàn toàn hài lòng hoặc tự phân loại chúng là sên/ốc. Hai loài là sinh vật fantasy riêng có cơ thể nhỏ; núi/rừng là nhà chúng có thể kiểm soát và mang theo. Đã xuất nguyên ảnh tạo hình tại [hu-hai-thach-nang-dich-hai-art.png](art/concept/hu-hai/hu-hai-thach-nang-dich-hai-art.png) và ảnh năng lực tại [hu-hai-thach-nang-dich-hai-territory-art.png](art/concept/hu-hai/hu-hai-thach-nang-dich-hai-territory-art.png); [manifest](art/concept/hu-hai/manifest.json) ghi nguồn, phạm vi và SHA-256. Các ảnh cua–vỏ ốc và nhện–bình gốm cũ không còn là tạo hình được chọn. Chỉ duyệt phác tĩnh, chưa sản xuất hoặc kiểm chứng asset gameplay.

#### Vô Lệnh — dòng có ý chí nhưng thiếu phát động

- **Nguồn gốc và bản chất — cập nhật theo người dùng 12/12/2026:** những bức tượng có ý thức, có khả năng cảm nhận, học hỏi và phán đoán, nhưng khâu khởi phát vận động cần một nhiệm vụ từ bên ngoài. Tượng có thể mang bất kỳ hình dáng và chất liệu nào; bỏ giới hạn vật liệu vô cơ hoặc tạo hình chim mỏ giày. Hướng đồ vật/tượng lâu ngày có ý thức đã được đồng ý triển khai thử; chưa tự xác định tuổi thức tỉnh hay một người chế tạo chung. Một bức tượng là một cá thể; hình dáng hoặc chất liệu khác nhau không tự tạo thành loài mới.
- **Quyền năng nguyên thủy — Ứng Lệnh (điều kiện dừng do người dùng xác định 12/12/2026):** khi tự nguyện nhận một nhiệm vụ cụ thể có điều kiện hoàn tất, nó phối hợp toàn bộ thân và lựa chọn cách thi hành trong phạm vi nhiệm vụ. Có thể từ chối trước khi nhận nhiệm vụ và vẫn có nhận thức khi bất động. Sau khi nhận, chỉ trở lại trạng thái bất động do cơ chế nhiệm vụ khi **hoàn thành nhiệm vụ** hoặc **chính người giao nhiệm vụ hủy nhiệm vụ**. Bỏ điều kiện tự từ bỏ/tự hủy nhiệm vụ để trở về bất động. Nó không tự phát lệnh cho mình; tiếng ghi lại của bản thân hoặc lệnh vô hạn như “tự do làm mọi thứ” không thay thế được khâu phát động. Khả năng thi hành vẫn chịu giới hạn cơ thể và hiểu biết, không có quyền năng làm mọi điều được yêu cầu; chưa định lượng hiệu ứng thẻ.
- **Lịch sử cá thể — bản trước cần điều chỉnh theo cơ chế mới:** nhiệm vụ cuối do kẻ tạo ra giao là bảo vệ người ấy cho tới khi họ rời nơi trú. Khi người ấy chết mà thân vẫn ở lại, Vô Lệnh tiếp tục ngăn mọi kẻ đến gần. Bản lịch sử trước kết bằng việc cá thể tự dừng nhiệm vụ để bất động; chi tiết này không còn tương thích với hai điều kiện dừng vừa được xác định, không tiếp tục dùng như sự kiện hiện hành. Chưa viết hoặc chốt kết cục thay thế.
- **Hiện trạng:** còn nhận thức khi bất động, không mặc định bị phong ấn. Hiện trạng cụ thể của cá thể Thủy Tổ cần đối chiếu lại sau khi chỉnh kết cục lịch sử; không tiếp tục khẳng định nó đang bất động vì tự từ bỏ nhiệm vụ. Việc ai có thể tiếp cận và nhiệm vụ tiếp theo là gì còn mở; không tự đưa một tổ chức hiện tại vào điều khiển nó.
- **Hậu duệ để khảo sát:** nhánh chỉ hiểu mục tiêu trực tiếp; nhánh phối hợp nhiệm vụ tốt nhưng cần tín hiệu rất rõ; nhánh giữ khả năng cảm nhận lâu khi ngừng vận động. Các hướng này chưa tự trở thành loài riêng. Tượng không bị giới hạn hình dáng hay chất liệu, và hình thức truyền dòng còn cần khảo sát; không buộc sinh sản bằng huyết thống.

**Điều chỉnh tạo hình Thụ Lệnh — 12/12/2026:** người dùng yêu cầu chỉ cần là tượng, bất kể hình dáng/chất liệu; đồng thời xác định hai điều kiện trở về bất động là hoàn tất hoặc được người giao hủy nhiệm vụ. Không lấy pho tượng chim trong bản xem trước `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-89b1b04e-59a9-4071-b3e0-a2f5845b87ed.png` làm mẫu bắt buộc của cả loài; bản này chưa được chốt hoặc xuất art vào dự án. Tên Thụ Lệnh đang dùng cho đề xuất một loài có nhiều hình thể tượng, chưa tự thêm loài theo từng kiểu tượng. Cơ chế Ashborne do người dùng xác định được ưu tiên hơn nguyên mẫu D&D hoặc đề xuất cũ. Chưa sinh ảnh mới ở lượt làm rõ này.

**Duyệt loài Thụ Lệnh — 12/12/2026:** người dùng xác nhận “ok đẹp rồi á chốt loài này như vậy nha” sau khi làm rõ hình thể và điều kiện dừng. Chốt **một loài Thụ Lệnh thuộc dòng Vô Lệnh**, là tượng có ý thức, không giới hạn hình dáng/chất liệu; mỗi bức tượng là một cá thể, không tách loài chỉ theo vật liệu hoặc hình được tạc. Sau khi nhận nhiệm vụ, chỉ trở lại bất động theo cơ chế nhiệm vụ khi hoàn tất hoặc chính người giao hủy nhiệm vụ; vẫn nhận thức khi bất động, không tự từ bỏ nhiệm vụ để dừng. Các ghi chú “đề xuất/chưa chốt” ở đoạn tạo hình trước là lịch sử trước lần duyệt này. [Ảnh tượng chim](art/concept/vo-lenh/thu-lenh-bird-example-art.png) được lưu như minh họa một cá thể, không phải mẫu bắt buộc của loài; [manifest](art/concept/vo-lenh/manifest.json) ghi nguồn, phạm vi duyệt, prompt minh họa và SHA-256. Kết cục lịch sử Thủy Tổ từng dựa vào tự dừng vẫn cần chỉnh và chưa được chốt thay thế. Phạm vi duyệt là loài và minh họa phác tĩnh, chưa phải asset gameplay, chưa có animation/rig/runtime hoặc sửa code.

#### Phân biệt và phạm vi bước tiếp

| Ứng viên | Thiếu hụt còn hiệu lực | Nguồn bên ngoài cung cấp | Trục lịch sử cá thể |
| --- | --- | --- | --- |
| Phệ Thiết | Không tự sinh được vật liệu khung thiết yếu | Kim loại tương thích phải được lấy và xử lý | Tích trữ thân mình, làm suy các mầm con rồi bị chúng dẫn đối thủ trở lại |
| Tàn Tức | Không tự bắt đầu lại quá trình sống khi đã tắt | Mồi lửa, bên cạnh nguồn nuôi thông thường | Muốn độc quyền sự sống của dòng nhưng chính mình được cứu bằng lửa ngoài đàn |
| Hư Hài | Không tự giữ ranh giới cơ thể lâu dài | Thân chứa vô tri có cấu trúc tương thích | Thất bại khi trải mình qua nhiều thân; hậu duệ trưởng thành thành những cá thể riêng |
| Vô Lệnh | Không tự phát động vận động chủ động | Nhiệm vụ hữu hạn từ ngoài mà nó tự nguyện nhận; chỉ bất động lại khi hoàn tất hoặc người giao hủy | Kết cục lịch sử cần chỉnh theo điều kiện dừng mới; bỏ kết cục tự dừng nhiệm vụ |

Chưa tạo art hoặc chốt giải phẫu. Khi chuyển sang phác cần thảo luận riêng hình thể, đời sống và dấu hiện diện, xem trực tiếp ref D&D cùng ảnh chuẩn Ashborne theo các tài liệu art. Cả bốn phải có cơ thể và bóng dáng nhận diện đọc được trên card: không để đống kim loại, biển lửa, đồ vật chứa thân hoặc chữ lệnh thay thế thiết kế cá thể. Không mặc định bốn dòng cùng một lõi phát sáng. Chưa thêm chỉ số, chi phí, hiệu ứng thẻ, nhân vật điều khiển hoặc sửa code; bộ Ấn Thú cũ tiếp tục chỉ là tham khảo.

### Hướng 6 — Khế Chủ: ba dòng đã chốt nền thiết kế — 05/12/2026

**Duyệt ngày 05/12/2026:** người dùng xác nhận “chốt các tộc này nha” đối với **Độ Uyên, Thế Ách và Hàm Tàng**; tại lần duyệt này tổng tăng lên **20 dòng đã chốt nền nội dung**, tổng hiện hành xem trạng thái đầu mục. Phạm vi duyệt là tên, cơ chế quyền năng/giới hạn và mầm lịch sử đã trình bày trong chat. Các từ “dự kiến”, “mầm” hoặc “đề xuất” bên dưới ghi lại giai đoạn trình bày trước lần duyệt này; không hạ phần đã chốt về chưa duyệt. Đây vẫn chưa là hồ sơ đầy đủ: nguồn gốc chi tiết, lựa chọn/kết cục lịch sử, hiện trạng, hậu duệ cụ thể, hình thể và thông số thẻ còn mở. Khế Chủ là tên nhóm làm việc, không xác định chung phả hệ. Không hỏi duyệt lại cùng quyết định khi phát triển phần còn thiếu.

**Nguồn đã đối chiếu ở cấp nội dung:** [Unicorn — Basic Rules 2014](https://www.dndbeyond.com/monsters/17042-unicorn) có dịch chuyển bản thân cùng một số sinh vật tự nguyện đến nơi quen thuộc và khả năng chữa trị; [Couatl — Basic Rules 2014](https://www.dndbeyond.com/monsters/16832-couatl) có phép chữa trị/bảo vệ; [Spectator — Volo's Guide to Monsters](https://www.dndbeyond.com/compendium/cyclopedia/vgtm/beholders) được mô tả là sinh vật được gọi từ cõi khác để canh giữ vật như kho báu. Đây là các nguồn/phiên bản riêng, không gộp thành cùng một phả hệ hoặc bối cảnh. [Mirror Monsters — hướng dẫn Ryuki của Toei](https://www.kamen-rider-official.com/columns/wiki/1493/) trao khả năng qua quan hệ khế ước có nghĩa vụ nuôi dưỡng; [Imagin — hướng dẫn Den-O của Toei](https://www.kamen-rider-official.com/columns/wiki/1399/) dùng việc đáp ứng mong muốn để hoàn tất khế ước, có thể bằng cách trái ý định người ước. Nguồn cho câu hỏi thiết kế, không xác nhận các cơ chế Ashborne bên dưới.

- **Độ Uyên — dòng bảo đảm đường qua.** Quyền năng dự kiến là mở và giữ một lối qua giới hạn giữa những điểm cá thể đã khảo sát, đưa đối tác tự nguyện đi cùng; đổi lại đối tác phải bảo vệ một điểm neo trong lúc nó duy trì đường. Điểm neo là phần quyền năng của cá thể, không phải cổng Tam Giới đã chốt. Số bên được đưa qua, khoảng cách, thời gian và sức duy trì hữu hạn; không bảo đảm an toàn ngoài phạm vi đã nhận hoặc có thể đi mọi cõi. Mầm lịch sử thời Thủy Tổ: từng đưa hai dòng thù địch qua cùng một hiểm địa; một bên lợi dụng ranh giới nơi đến để phục kích bên kia. Từ đó Độ Uyên phải quyết định mình chỉ bán đường đi hay thực sự nhận trách nhiệm đưa đối tác tới chỗ an toàn. Hướng này không tự chốt kết cục hoặc luật đạo đức cho cả dòng.
- **Thế Ách — dòng nhận thương tích thay.** Quyền năng dự kiến là chuyển một phần tổn thương mới từ bên đã tự nguyện giao ước sang cơ thể mình trong giới hạn tương thích và chịu đựng. Nó phải tự hồi phục phần thương đã nhận; không xóa mọi bệnh, lời nguyền, cái chết hoặc chuyển thương sang bên thứ ba không tham gia. Đối tác phải bảo vệ thời gian hồi phục và cung cấp nguồn nuôi đã thỏa thuận. Mầm lịch sử thời Thủy Tổ: từng nhận thương cho cả hai phe để đổi quyền được săn trong lãnh địa của họ, khiến cuộc giao tranh kéo dài vì bên nào cũng tưởng tổn thất đã được giải quyết. Đây là lịch sử của một cá thể biết thu lợi, không mặc định cả dòng là người cứu chữa hiền lành. Không dùng quan hệ vật chủ bắt buộc của Tá Mệnh.
- **Hàm Tàng — dòng giữ vật được gửi.** Quyền năng dự kiến là tạo khoang giữ và lớp niêm trên cơ thể cho vật vô tri được giao, nhận nguồn nuôi để duy trì bảo quản rồi trả đúng đối tượng vào điều kiện đã thống nhất. Sức chứa, mức bảo vệ và thời hạn đều hữu hạn; thân bị phá vẫn có thể làm hỏng vật. Không là kho vô tận, không niêm linh hồn/sinh vật sống, không tự phán xét quyền sở hữu thật. Mầm lịch sử thời Thủy Tổ: từng giữ một vật giúp đối thủ chống lại mình, rồi đến hạn phải lựa chọn trả vật hay phá lời đã nhận. Sự đáng sợ của dòng có thể đến từ việc giữ đúng lời cho một kẻ nguy hiểm. Chưa chốt lựa chọn cuối cùng hoặc trạng thái phong ấn.

Các quyền năng, điều kiện và mầm lịch sử trên là **nội dung sáng tạo Ashborne**, có phạm vi đã duyệt như ghi ở đầu mục. Không có quyền ban mọi điều ước, đọc toàn bộ sự thật hoặc tự động trừng phạt lời hứa ở bất kỳ nơi nào; hậu quả khi một bên ngừng thực hiện phải được thiết kế theo chính mối nối/quyền năng hữu hạn của dòng. Chưa nhập thẻ Contract/Advent, Mirror World, du hành thời gian, cơ chế giao ước bằng vật chủ hoặc luật nuốt người vi phạm. Sự đồng thuận của giao ước thuộc thiết kế nhóm mới, không là lời khẳng định về tất cả hợp đồng trong nguyên tác.

Chưa tạo art hoặc thiết kế giải phẫu; trước bước ấy tiếp tục đối chiếu đầy đủ nguồn, hình tham khảo, đời sống và dấu hiện diện rồi thảo luận theo các tài liệu art Ashborne. Cá thể trên card phải có thân và dấu nhận diện riêng; không thay sinh vật bằng cổng, văn tự khế ước hoặc vật gửi. Chưa sửa code, hiệu ứng thẻ hay thêm luật vào game. Bộ Ấn Thú cũ tiếp tục chỉ tham khảo.

### Hướng 1, 3 và 7 — tám dòng đã chốt nền nội dung — 05/12/2026

**Duyệt ngày 05/12/2026:** người dùng xác nhận “chốt nhá” đối với **Tàng Âm, Dụ Ca, Trầm Hống, Tịch Tủy, Hoàn Hài, Lưỡng Quang, Nguyệt Hành và Trấn Triều**, đồng thời xác nhận cách đếm **28 nhánh Thủy Tổ chính**. Ghi nhận thành **28 dòng chính, mỗi dòng có một cá thể Thủy Tổ đầu nguồn riêng**. Phạm vi chốt tám dòng là tên, bản chất/nguồn gốc, quyền năng và giới hạn, lịch sử cổ cùng hiện trạng đã trình bày. Các nhãn “đề xuất” trong hồ sơ ghi lại giai đoạn trước lần duyệt này; không hạ phần đã chốt về chưa duyệt. Những điểm còn mở, hình thể, các loài hậu duệ cụ thể, thông số và hiệu ứng thẻ tiếp tục cần thiết kế riêng. Vọng Thanh, Quy Sinh và Thiên Kỳ là tên nhóm làm việc theo cơ chế, không xác định tổ tiên chung của các dòng trong nhóm. Không hỏi duyệt lại cùng quyết định khi phát triển phần còn thiếu.

Mỗi hồ sơ dưới đây nói về một cá thể đầu nguồn mạnh nhất của dòng riêng, có lịch sử trong thời đại Thủy Tổ trước các quốc gia hiện tại. Nhánh hậu duệ chỉ là tiềm năng để khảo sát; chưa trở thành các loài đã chốt. Quyền năng nguyên thủy và thích nghi môi trường của hậu duệ tiếp tục là hai nguồn khác nhau. Không đưa lại cá thể, hiệu ứng hoặc phả hệ bộ Ấn Thú cũ.

#### Nguồn đối chiếu và ranh giới sáng tạo

| Nguồn đã đọc | Nội dung nguồn xác nhận | Cách sử dụng và phần Ashborne tự phát triển |
| --- | --- | --- |
| [Raven, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#Raven) | Bắt chước những âm đơn giản đã nghe. | Đặt nền câu hỏi lưu âm cho Tàng Âm; kho âm phức tạp, sức chứa hữu hạn và lịch sử cá thể là sáng tạo mới. Không mặc định hình quạ hoặc khả năng phát lại phép. |
| [Harpy, Basic Rules 2014](https://www.dndbeyond.com/monsters/16919-harpy) | Bài hát có thể mê hoặc và lôi mục tiêu nghe được tiến lại; có điều kiện duy trì và thoát tác dụng. | Dụ Ca tác động chú ý và phản xạ định hướng bằng thanh điệu. Không nhập hình phụ nữ–kền kền, toàn bộ luật Charmed hoặc quyền điều khiển tùy ý. |
| [Shrieker, Basic Rules 2014](https://www.dndbeyond.com/monsters/17013-shrieker) | Nấm phát tiếng lớn khi bị kích thích bởi sinh vật/ánh sáng gần. | Dùng làm điểm đối chiếu sinh học phát âm cho Trầm Hống. Shrieker trong nguồn không phá đá bằng tiếng; rung cơ học có hướng, dò cộng hưởng và chấn thương phản lực đều là cơ chế mới. |
| [Worm, Toei — Kabuto TV](https://www.kamen-rider-official.com/zukan/phantoms/1081) | Sao chép cả đặc điểm và ký ức; một số cá thể lẫn bản ngã với hình mẫu. | Đặt câu hỏi về việc giữ dấu của kẻ khác cho nhóm âm thanh; không nhập ký ức vào Tàng Âm hoặc mặc định nó trở thành người có giọng được ghi lại. |
| [Troll và Mummy Lord, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks) | Troll có tái tạo bị ngăn bởi những điều kiện cụ thể; Mummy Lord có thể dựng thân mới khi tim còn nguyên. | Tịch Tủy lấy câu hỏi về bảo tồn/tái tạo có điều kiện; ngủ bảo tồn theo mùa là sáng tạo mới. Hoàn Hài lấy ý tưởng phục hồi cá thể dựa vào điểm neo hữu hạn, không nhập tim đen, xác ướp, thời gian hồi phục hoặc miễn nhiễm của nguyên mẫu. |
| [Orphnoch, từ điển Toei — 555 TV](https://www.kamen-rider-official.com/dictionaries/works_search?search_dictionaries_form%5Bicon%5D=16&search_dictionaries_form%5Bkamen_rider_id%5D=4&utf8=%E2%9C%93) | Thức tỉnh sau cái chết và cơ thể có giới hạn tồn tại, cuối cùng có thể hóa tro. | Đối chiếu ranh giới sống/chết và cái giá của việc tiếp tục tồn tại. Không gọi ngủ đông là đặc tính Orphnoch hoặc nhập toàn bộ cơ chế thức tỉnh/nhà vua. |
| [Phoenix Phantom, Toei — Wizard TV](https://www.kamen-rider-official.com/zukan/phantoms/1413) | Chết rồi tái sinh mạnh hơn, có cơ thể bất tử theo thiết lập riêng của nhân vật. | Hoàn Hài được thiết kế theo hướng khác: hồi phục chậm, phụ thuộc kỳ và vật chất; điểm neo bị hủy thì chết hẳn, không tăng sức mạnh sau mỗi lần chết. Không nhập hình phượng lửa hoặc kết cục bị đẩy vào mặt trời. |
| [Darkmantle, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#Darkmantle) | Tạo vùng tối có phạm vi và thời gian hữu hạn. | Lưỡng Quang dùng chất liệu tương tác ánh sáng ở gần cơ thể; hai pha ngày–đêm và cơ chế sáng của nó là sáng tạo mới. Không nhập hình mực, siết đầu hoặc quyền đi vào bóng. |
| [Werewolf, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#Werewolf) và [bài hướng dẫn D&D Beyond về lycanthrope, 2021](https://www.dndbeyond.com/posts/973-embracing-your-wild-side-playing-as-a-lycanthrope) | Có biến dạng; tài liệu hướng dẫn bàn về trăng và lycanthropy. Stat block không giới hạn mọi lần biến dạng chỉ ở trăng tròn. | Nguyệt Hành có chu kỳ sinh học/quyền năng cố định theo pha trăng do Ashborne đề xuất. Không nhập lời nguyền, truyền nhiễm qua vết cắn, cơ thể người–sói hoặc mất tự chủ mặc định. |
| [Water Elemental, Basic Rules 2024](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks#WaterElemental) | Cơ thể tương tác với nước, chuyển động qua khe hẹp, chịu tác động của lạnh. | Trấn Triều là sinh vật có cơ thể riêng khai thác dòng chảy qua tích/xả áp; nhịp triều và lịch sử là sáng tạo mới. Không mặc định nó là một khối nước hoặc có quyền điều khiển cả biển. |
| [Zodiarts, hướng dẫn Fourze của Toei — TV](https://www.kamen-rider-official.com/columns/wiki/1630/) | Những dạng biến đổi có tên và tạo hình dựa vào chòm sao. | Gợi cách gắn một dòng sinh vật với hiện tượng trời–đất. Không suy rằng Zodiarts có các chu kỳ của ba ứng viên, không nhập Switch, Star Lines, 12 cung hoặc số lượng sao. |

Nguồn D&D trên là nguồn cơ chế của các phiên bản ghi rõ, chưa chỉ định một setting riêng cho dòng Ashborne. Chưa đối chiếu đủ minh họa, giải phẫu, dấu hiện diện hoặc cảnh sinh hoạt để làm art. Toàn bộ nguồn gốc và lịch sử bên dưới là đề xuất Ashborne; không là bản kể lại nguyên tác. Cơ chế quay lại của Hoàn Hài chỉ áp dụng cho dòng này, không chốt quy luật linh hồn/sau khi chết cho toàn Tam Giới. Không chốt độ dài năm, số trăng hoặc lịch thiên văn từ các tên nhóm.

#### Hướng 1 — Vọng Thanh

##### Tàng Âm — dòng lưu giữ tiếng đã qua

- **Nguồn gốc và bản chất đề xuất:** cá thể đầu nguồn có cơ chế lưu những chuỗi âm đã nghe trong cấu trúc sống chuyên biệt rồi tái dựng chúng bằng cơ thể mình. Nó ban đầu dùng tiếng của các loài cổ để đánh lạc hướng kẻ săn và nhận ra những bầy sống quanh mình. Thế hệ con sinh ra thừa hưởng cách lưu âm, không thừa hưởng toàn bộ kho âm của tổ tiên.
- **Quyền năng — Lưu Thanh:** giữ và phát lại tiếng gọi, nhịp và chuỗi âm đã thu đủ rõ. Kho lưu hữu hạn; thu mới quá mức làm bản cũ méo hoặc phải bị bỏ. Âm phát lại không mang ký ức, linh hồn, kiến thức hay phép của kẻ phát gốc. Nghe một câu không tự hiểu ngôn ngữ ấy. Những gì nguồn âm bị che hoặc chưa từng phát thì nó không thể phục dựng.
- **Lịch sử cổ:** tiếng gọi của lứa con đầu tiên là bản âm nó giữ lâu nhất. Trong một cuộc truy đuổi về sau, nó phải lưu gấp một chuỗi tín hiệu rút lui để dẫn một thế hệ khác thoát khỏi vùng săn. Cấu trúc lưu đã đầy; nó chọn xóa tiếng gọi cũ. Nó cứu được đàn đang sống nhưng không còn tái hiện chính xác tiếng của những con đã mất. Từ đó, kho âm của cá thể gốc là những gì nó đã lựa chọn giữ, không phải bản ghi đầy đủ thế giới cổ.
- **Hiện trạng đề xuất:** tự do, di chuyển qua những vùng còn tiếng gọi hiếm. Nó có thể ghi lại cả âm thanh nguy hiểm; không mặc định là kẻ gìn giữ ký ức hiền lành hoặc biết mọi chuyện đã xảy ra.
- **Hậu duệ có thể khảo sát:** lưu dài nhưng phát không chuẩn; bắt chước ngắn rất chính xác; hoặc lưu rung truyền qua nền thay tiếng trong không khí. Khả năng mới do môi trường phải phân biệt với phần Lưu Thanh được thừa hưởng.
- **Phân biệt:** Bách Tướng học dáng/giọng để đổi chính cơ thể theo hình mẫu; Tàng Âm giữ chuỗi âm của nhiều nguồn, không cần mang hình chúng. Phát lại tiếng hát của Dụ Ca không tự sao chép quyền năng dẫn dụ.

##### Dụ Ca — dòng kéo sự chú ý bằng thanh điệu

- **Nguồn gốc và bản chất đề xuất:** sinh vật săn mồi đầu nguồn tạo được thanh điệu tác động mạnh lên phản xạ chú ý và định hướng của những cơ thể có khả năng tiếp nhận. Các lứa đầu dùng cùng nhịp gọi để tụ lại; hậu duệ sau thừa hưởng những khoảng âm và mức tác động hẹp hơn.
- **Quyền năng — Nhiếp Thanh:** khiến mục tiêu nghe được chú ý, chần chừ hoặc tiến về phía nguồn âm. Phải duy trì nhịp thích hợp; địa hình, tiếng nhiễu, khoảng cách và cơ chế nghe của từng loài ảnh hưởng tác dụng. Mục tiêu có thể kháng hoặc thoát khi âm bị ngắt, khi đau/cảnh giác đủ mạnh. Nó không đọc ý nghĩ, viết lại ký ức hoặc phát một câu buộc mọi loài phải làm bất kỳ việc gì.
- **Lịch sử cổ:** Dụ Ca từng dẫn cả dòng đi săn bằng cùng một điệu gọi và xem đàn luôn quay về là sự quy phục dành cho mình. Một lần bị thương mất giọng, nó chứng kiến bầy đi theo tiếng của một hậu duệ khác đã có thể phát một phần thanh điệu ấy. Khi giọng trở lại, nó thắng kẻ hát thay nhưng không khiến mọi nhánh quay về. Sự phân tán của dòng bắt đầu từ lúc quyền năng dẫn đàn không còn nằm trong một tiếng duy nhất.
- **Hiện trạng đề xuất:** tự do, giữ một nhóm hậu duệ gần mình và dùng những đoạn gọi ngắn thay việc phát thanh liên tục. Nó vẫn săn bằng dẫn dụ, không tự trở thành người bảo hộ sau câu chuyện trên.
- **Hậu duệ có thể khảo sát:** tiếng tập hợp đàn; tiếng gây phân tâm trong lúc săn; tiếng làm mục tiêu chậm phản ứng. Chưa chốt những nhánh này thành loài hay trao quyền điều khiển ý chí.
- **Phân biệt:** hiệu lực đến từ thanh điệu đang được cơ thể sống duy trì, không từ lời hứa như Khế Chủ hoặc ý thức nhập vật chủ như Dị Tâm. Nó không cần biết tiếng của con mồi để tác động.

**Điều chỉnh hướng tạo hình Dụ Ca theo người dùng — 07/12/2026:** sau khi đối chiếu nguy cơ trùng hình tượng với Chu nhân và Ngư nhân, người dùng đồng ý chuyển loài 1 sang **bọ cạp**. Người dùng làm rõ **Bọ Cạp Mỏ Quặng thuộc bộ Ấn Thú cũ, hiện chỉ dùng tham khảo, không đưa vào game**; không dùng hình tượng ấy làm lý do loại bỏ hướng bọ cạp mới. Với loài 2, thay hướng người cá bằng **một động vật thủy sinh có thật, có tiếng phát ra nghe được từ trên mặt biển**, rồi tinh chỉnh ngoại hình để mang tính fantasy. Loài tự nhiên cụ thể, tên, cơ quan phát âm, hình thể chi tiết, dấu hiện diện và cảnh sinh hoạt chưa chốt; chưa tạo hoặc duyệt ảnh Dụ Ca. Quyền năng **Nhiếp Thanh giữ nguyên** cho cả hai loài. Các hướng côn trùng có cánh, thú bốn chân có móng và thân người–đuôi cá trước đó không còn là phương án hiện hành cho lượt thiết kế này.

**Phạm vi lượt hiện tại — 07/12/2026:** người dùng yêu cầu làm lại cho đúng hình tượng trước, **chưa cần phác thảo**. Chỉ thảo luận và xác định tạo hình hai loài; không sinh ảnh ở bước này.

**Cho phép xem thử ngoại hình tiếp theo — 07/12/2026:** sau đề xuất bọ cạp và sư tử biển, người dùng yêu cầu “thử cho tôi xem ngoại hình đi nào”. Đã tạo một ảnh xem trước chung: bên trái bọ cạp có phiến giáp phát âm ở đuôi (tên đề xuất **Ngân Vĩ**), bên phải sinh vật nền sư tử biển với cổ vươn và gờ da mềm (tên đề xuất **Uyên Ca**). Đây là cho phép phác thử, chưa duyệt tên, tạo hình cuối hoặc xuất art vào dự án. Ảnh nằm ngoài dự án tại `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-9498a0d2-9a28-4966-85d1-7f46b9c5b5a6.png`. Tham chiếu hình thể: [Giant Scorpion D&D](https://www.dndbeyond.com/monsters/5195026-giant-scorpion), [California sea lion NOAA](https://www.fisheries.noaa.gov/species/california-sea-lion); ảnh chuẩn style Ashborne được dùng riêng. Cơ quan và hiệu lực mê hoặc là đề xuất Ashborne, không gán cho động vật thật hoặc Giant Scorpion chuẩn D&D. Phạm vi chỉ ảnh ngoại hình, không có hồ sơ Dex đầy đủ, animation, asset runtime hoặc sửa code game.

**Duyệt hai loài Dụ Ca — 07/12/2026:** người dùng xác nhận “ok rồi á chốt 2 loài này nha. Đến dòng tiếp theo”. Chốt **Ngân Vĩ** (bọ cạp, loài 1) và **Uyên Ca** (nền sư tử biển, loài 2), gồm tên, ngoại hình trong ảnh chung vừa xem và cơ chế phát âm đã bàn. Ngân Vĩ dùng gờ cứng dưới phiến đuôi cọ lên rãnh ở đốt liền kề; phiến rung khuếch đại tiếng, chuyển động co–duỗi điều chỉnh nhịp và khoảng âm. Uyên Ca có cổ vươn, gờ da mềm hai bên cổ và bốn chi dạng vây; khi gọi trên mặt biển nhô đầu/cổ khỏi nước. Cả hai giữ **Nhiếp Thanh** cùng giới hạn của dòng, không bắt buộc cùng cấu tạo phát âm; cơ chế fantasy không gán là khả năng chuẩn D&D hoặc sinh học thật. Các trạng thái chưa duyệt phía trên là lịch sử trước lần chốt này. Đã xuất đúng ảnh đã duyệt vào [art/concept/du-ca/du-ca-ngan-vi-uyen-ca-art.png](art/concept/du-ca/du-ca-ngan-vi-uyen-ca-art.png), [manifest](art/concept/du-ca/manifest.json) ghi SHA-256 và nguồn ref. Chỉ duyệt ảnh phác tĩnh ngoại hình; chưa có hồ sơ Dex đầy đủ, ô dấu hiện diện/sinh hoạt, animation, sprite, rig hoặc kiểm chứng gameplay. Dòng tiếp theo để thảo luận hình tượng là **Trầm Hống**.

**Ý tưởng để khảo sát về sau:** người dùng muốn dành hình tượng côn trùng có cánh nhỏ cho lúc xem xét một loài/dòng có năng lực liên quan **mùi hương**. Ghi nhận hướng khảo sát, chưa đặt thêm dòng, loài, quyền năng hoặc số lượng mới từ ý tưởng này.

##### Trầm Hống — dòng phát rung có hướng

- **Nguồn gốc và bản chất đề xuất:** cá thể đầu nguồn cảm nhận đường truyền rung trong nền và các khoảng rỗng trước khi học cách chủ động tạo những đợt rung mạnh. Các lứa con đầu sống quanh hệ hang do nó khai mở, thừa hưởng một phần khả năng nghe hoặc phát rung.
- **Quyền năng — Chấn Mạch:** khảo sát phản hồi rồi truyền một đợt rung có hướng qua bề mặt đang tiếp xúc, hoặc phát tiếng trầm trong không khí ở hiệu lực thấp hơn. Có thể làm nứt chỗ yếu, gây mất thăng bằng và rối loạn cơ thể phù hợp. Vật liệu mềm, lớp ngắt tiếp xúc và nhiều loại nền làm tản lực; chưa khảo sát thì khó chọn nhịp. Không có một tần số giết mọi sinh vật hoặc phá mọi vật. Phản lực có thể làm nó tổn thương, mất cảm nhận hoặc phá chính nơi đang đứng.
- **Lịch sử cổ:** trong một cuộc tranh giành đường hang, nó chủ động đánh sập vùng sinh sản của một dòng đối địch. Những kẻ sống sót học cách bao đường truyền bằng nhiều lớp vật liệu làm tản rung và dụ nó vào một khoang đã ngắt khỏi nền cứng xung quanh. Nơi nó từng xem là phần nối dài của tiếng mình trở thành chỗ không còn trả lời đầy đủ.
- **Hiện trạng đề xuất:** bị giữ trong một cấu trúc làm tản rung, do hành vi phá hủy có chủ đích. Chưa định danh bên giam, địa điểm hoặc nối với cụm phong ấn của truyện chính. Không tự coi gào to là phá được phong ấn.
- **Hậu duệ có thể khảo sát:** nghe rung để dò đường; phát đợt chấn ngắn cự ly gần; hoặc sống trong nước với cách truyền âm khác. Nhánh chỉ nghe tốt không tự có sức phá của cá thể gốc.
- **Phân biệt:** tác động vào rung và vật chất, không chia thân khoáng như Sơn Cốt, không sao lưu âm như Tàng Âm hoặc hấp thu sinh lực. Các hiệu ứng nứt/rung trên card về sau phải làm rõ cơ thể phát lực.

**Điều chỉnh hướng hình tượng Trầm Hống — 07/12/2026:** người dùng đề xuất thay phương án ốc sên bằng **rắn**, dựa trên khả năng nhạy cảm với rung chấn. Tiếp tục phát triển loài thứ hai theo hình tượng rắn; giữ quyền năng **Chấn Mạch** và giới hạn của dòng. Khả năng chủ động phát chấn mạnh thuộc thiết kế fantasy Ashborne, không suy ra rằng rắn thật có quyền năng ấy. Chấn Giáp (nền Bulette) vẫn là đề xuất loài thứ nhất; tên và ngoại hình hai loài Trầm Hống chưa được duyệt, chưa tạo ảnh. Phương án ốc sên được dành để cân nhắc về sau cho hướng khóa cứng, ăn mòn hoặc chữa thương; chưa gán vào dòng cụ thể, thêm loài hay trao đồng thời các năng lực đó.

**Xem thử ngoại hình Trầm Hống — 07/12/2026:** người dùng yêu cầu xem hình dạng hai loài sau phần thảo luận. Đã dựng một ảnh so sánh toàn thân: Chấn Giáp bên trái (thú giáp bốn chân ghì nền), Trầm Xà bên phải (rắn thân dày, vảy bụng lớn, cuộn thấp áp đất). Bản xem hiện hành đã sửa một bàn chân thừa của Chấn Giáp, giữ hình thể còn lại; ảnh ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-1e1ac8a8-2190-4fa6-96e7-f2941a4798dd.png`. Dùng ảnh chuẩn style Ashborne và ref giải phẫu Bulette/Giant Constrictor Snake D&D đã xem trực tiếp. Tên và tạo hình **chờ người dùng duyệt**; chưa xuất art vào dự án, chưa có hồ sơ Dex đầy đủ hay asset runtime.

**Làm lại riêng Trầm Xà — 07/12/2026:** người dùng nhận xét mẫu rắn trong ảnh chung quá bình thường, chưa có chất fantasy, rồi yêu cầu thử tạo lại sau đề xuất mào xương ba nhánh và các cung xương sống ôm ngoài cơ thể. Đã dựng ảnh xem thử riêng một Trầm Xà: thân tím than liền mạch, bụng bản rộng ngà xám, mào xương lớn ba nhánh cong ngược và các cung xương ngà ôm thân. Đây là cấu trúc sống fantasy Ashborne; quyền năng Chấn Mạch giữ nguyên. Ảnh xem hiện hành của riêng Trầm Xà ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-ad7fd309-fd47-46d2-8bcd-ec26e9a48aa8.png`; bản rắn xanh trước đó không phải phương án hiện hành. Chấn Giáp không chỉnh trong lượt này. Tên và tạo hình Trầm Hống tiếp tục chờ duyệt; chưa xuất art vào dự án hoặc tạo asset runtime.

**Duyệt hai loài Trầm Hống — 07/12/2026:** người dùng xác nhận “cũng cũng rồi á; chốt 2 con này nha”. Chốt **Chấn Giáp** (loài 1: thú giáp bốn chân trong ảnh chung đã sửa chân) và **Trầm Xà** (loài 2: bản riêng mới nhất, thân tím than, mào xương ba nhánh và cung xương ngà sống ôm ngoài thân), gồm tên và ngoại hình hiện hành. Bản rắn xanh cũ được thay bằng Trầm Xà mới; không chốt hai bản rắn thành hai loài khác nhau. Cả hai giữ **Chấn Mạch** cùng giới hạn của dòng; không suy thêm quyền năng từ mào, giáp hoặc cung xương. Các ghi chú chờ duyệt phía trên là lịch sử trước lần chốt này. Đã xuất [ảnh nguồn Chấn Giáp](art/concept/tram-hong/chan-giap-approved-source.png) và [ảnh Trầm Xà](art/concept/tram-hong/tram-xa-art.png) vào dự án, [manifest](art/concept/tram-hong/manifest.json) ghi nguồn và SHA-256. Ảnh nguồn Chấn Giáp giữ nguyên toàn bộ tranh để bảo toàn đúng nét đã duyệt; **chỉ Chấn Giáp bên trái là tạo hình hiện hành**, rắn xanh bên phải trong ảnh đó là phương án cũ. Phạm vi duyệt là phác tĩnh ngoại hình; chưa có hồ sơ Dex đầy đủ, cảnh dấu hiện diện/sinh hoạt, sprite, animation, rig hoặc kiểm chứng runtime.

#### Hướng 3 — Quy Sinh

##### Tịch Tủy — dòng tích dưỡng trong giấc ngủ, gây thiên tai khi bị kích động

- **Nguồn gốc và bản chất — chỉnh theo người dùng 12/12/2026:** dòng sinh vật ít vận động, tích trữ nguồn năng lượng lớn và dành nhiều thời gian nghỉ/ngủ để tích dưỡng. Ít vận động không đồng nghĩa yếu hoặc chỉ có khả năng chịu đựng qua mùa thiếu ăn; sức mạnh cần có uy lực tương xứng với vị trí Quái Cổ. Các cá thể định kỳ thức dậy để kiếm ăn rồi trở về chu kỳ nghỉ. Không chốt dòng là Troll hoặc một dạng thú cụ thể chỉ vì nguồn đối chiếu.
- **Quyền năng — Tàng Sinh (hướng người dùng xác định 12/12/2026):** tích trữ năng lượng, bảo tồn và hồi phục trong kỳ nghỉ sâu, định kỳ thức dậy kiếm ăn. Khi đang ngủ mà bị đói hoặc nơi ngủ bị xâm phạm, chúng có thể **kéo thiên tai tới một khu vực nhỏ xung quanh**, kể cả trong kỳ ngủ. Thiên tai là biểu hiện sức mạnh thực sự của dòng, không chỉ vài rung động/hiệu ứng nhẹ. Bỏ cách mô tả cũ khiến ngủ đồng nghĩa với hoàn toàn bất lực hoặc cảm nhận quá kém để có phản ứng bảo vệ nơi trú. Chưa chốt loại thiên tai riêng của từng loài, phạm vi định lượng, thời gian chu kỳ, mức phá hủy cụ thể hoặc hiệu ứng thẻ. Vẫn là cá thể sống trong cùng cơ thể, không tự dựng lại toàn thân đã bị hủy như Hoàn Hài.
- **Lịch sử cổ:** lần đầu kéo dài giấc ngủ qua nhiều mùa cạn liên tiếp, nó giao việc giữ nơi trú cho những lứa con đã lớn. Khi tỉnh lại, những kẻ nó nhớ đã không còn; nhiều nhánh hậu duệ xem nơi trú là phần đất do tổ tiên gần của chúng giữ được và không nhận cá thể mới thức là chủ. Tịch Tủy đủ mạnh để đoạt lại nhưng cuối cùng bỏ nơi ấy, mang theo một số mầm chưa trưởng thành. Quyền năng giúp nó qua thời gian, không giữ nguyên quyền sở hữu hoặc quan hệ trong dòng.
- **Hiện trạng đề xuất:** đang ngủ tự nhiên tại nơi trú mới, chưa bị phong ấn. Không biết đầy đủ những gì diễn ra trong kỳ ngủ và không tự nhận mọi hậu duệ phải phục vụ giấc ngủ của mình.
- **Hậu duệ có thể khảo sát:** ngủ qua hạn; ngủ qua rét; các kỳ ngủ ngắn để hồi phục với dự trữ nhỏ hơn. Điều kiện cụ thể phải khớp sinh cảnh và được chốt sau.
- **Phân biệt:** suốt kỳ ngủ vẫn là cá thể sống trong cùng cơ thể. Tàn Tức thiếu mồi khởi động từ ngoài; Tịch Tủy tự tỉnh bằng cơ chế bên trong khi điều kiện trở lại phù hợp và dự trữ còn đủ. Không cần mặc định vật chứa hoặc vật chủ.

**Thử hai loài và sửa Miên Tủy — 12/12/2026:** đã đề xuất hai loài tầng 4 **Miên Tủy** và **Phong Miên**. Bản chung đầu ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-874e55b5-d3d7-49ef-9a7e-e1ef0e7f378d.png` dùng gấu–lửng với hai khối dự trữ nổi lưng, và thủy sinh gợi cá phổi có bốn vây thịt/đuôi dài cùng lớp kén bảo tồn. Người dùng nhận xét ghép gấu–lửng mật không thuận mắt và yêu cầu sửa Miên Tủy; đồng thời trực tiếp mở rộng năng lực dòng theo đoạn Tàng Sinh mới ở trên. Đã sửa bản xem trước sang dáng gấu cổ nhất quán: đầu–cổ–vai liền khối, bỏ sọc mặt lửng, thay hai khối u rời bằng khối vai–lưng cao liên tục; Phong Miên giữ tạo hình bản đầu. Ảnh sửa hiện hành ở `C:/Users/Admin/.codex/generated_images/01a24f7b-bf11-7731-994e-ccf8aadae536/exec-64778d6f-ff61-4472-ba3d-54576140dffa.png`, **chờ duyệt**, chưa xuất art thử vào dự án. Đã đối chiếu ảnh chuẩn Ashborne và Brown Bear D&D cho lần sửa; cá phổi tự nhiên và Giant Badger D&D đã đối chiếu ở lần phác đầu, Giant Badger không còn là chuẩn hình thể Miên Tủy mới. Có thể tham khảo [hiệu ứng vùng quanh hang rồng đỏ D&D](https://www.dndbeyond.com/monsters/16771-adult-red-dragon) về sinh vật tác động môi trường; điều kiện đói/xâm phạm khi ngủ và quy mô khu vực nhỏ là thiết lập Ashborne do người dùng nêu, không nhập luật hoặc phạm vi D&D. Biểu hiện **Miên Tủy gây động đất/sạt lở, Phong Miên gây mưa dữ/nước dâng/lũ cục bộ** mới là đề xuất để thảo luận, chưa được người dùng chốt và chưa vẽ thành cảnh năng lực. Phạm vi vẫn chỉ phác tĩnh; chưa có animation, sprite, rig hoặc sửa code game.

**Duyệt hai loài Tịch Tủy và hướng thiên tai — 12/12/2026:** người dùng xác nhận “ổn rồi á, chốt 2 loài này với năng lực như vậy nha. Đến dòng tiếp theo đi nào”. Chốt **Miên Tủy** theo bản gấu cổ đã sửa, không dùng gấu–lửng hoặc hai khối u tách rời; **Phong Miên** giữ cấu trúc cá phổi cổ, bốn vây thịt, đuôi dài và kén bảo tồn. Chốt Tàng Sinh theo hướng tích trữ năng lượng lớn, ít vận động nhưng mạnh, định kỳ dậy kiếm ăn, và kéo thiên tai tới vùng nhỏ quanh nơi ngủ khi đói hoặc bị xâm phạm. Chốt biểu hiện đã đề xuất: **Miên Tủy gây động đất/sạt lở; Phong Miên gây mưa dữ, nước dâng/lũ cục bộ**. Các ghi chú chờ duyệt/đề xuất ở đoạn phác trước phản ánh thời điểm trước lần chốt này. Đã xuất nguyên [ảnh chung mới nhất](art/concept/tich-tuy/tich-tuy-mien-tuy-phong-mien-art.png), [manifest](art/concept/tich-tuy/manifest.json) ghi nguồn, prompt và SHA-256. Ảnh minh họa tạo hình, chưa là cảnh thể hiện thiên tai. Bán kính, chu kỳ, chỉ số thẻ và mức phá hủy cụ thể còn mở. Chỉ duyệt phác tĩnh và năng lực định tính, chưa làm hoặc kiểm chứng asset runtime, chưa sửa code.

##### Hoàn Hài — dòng dựng lại thân vào kỳ trở lại

- **Nguồn gốc và bản chất đề xuất:** ở cá thể đầu nguồn, một phần thân có khả năng giữ bản ngã và dấu tổ chức cơ thể khi phần hoạt động đã chết. Lần đầu bị hạ trong thời cổ, nó chỉ dựng lại thân khi chu kỳ ẩm phù hợp quay về và có vật chất quanh phần neo. Những mầm sinh ra trong các kỳ hoạt động là hậu duệ độc lập, không là bản sao ý thức.
- **Quyền năng — Quy Hài:** sau khi thân hoạt động chết, bản ngã còn neo ở một phần thân duy nhất có thể tổ chức thân mới vào kỳ đủ điều kiện. Không chuyển qua xác khác hoặc linh hồn kẻ khác; không tạo đồng thời nhiều thân. Phần neo phải tồn tại, có nguồn vật chất và thời gian hồi phục. Hủy phần ấy thì cá thể chết hẳn. Dựng thân không làm nó mạnh hơn; ký ức gần lần chết chưa ổn định có thể bị mất, thân mới cần trưởng thành và tích lũy lại. Không tự chọn chết để trở lại ngay trong trận.
- **Lịch sử cổ:** Hoàn Hài từng xem mỗi cái chết là cách bỏ qua thời gian bất lợi, rồi trở lại khi những đối thủ ngắn đời đã mất. Sau nhiều lần, nó vẫn nhớ lý do ban đầu muốn chiếm một vùng đất nhưng không còn nhớ đủ những thỏa thuận đã tự chấp nhận trước các lần bị hạ. Nó khởi động lại một cuộc tranh chấp mà hậu duệ mình đã kết thúc từ lâu. Những kẻ mang cùng dòng phải đối diện tổ tiên đang hành động bằng một phần lịch sử thiếu, trong khi chính nó cho rằng những bên khác đã phản bội.
- **Hiện trạng đề xuất:** phần neo còn tồn tại và đang dựng lại thân sau một kỳ ngừng hoạt động; chưa chốt địa điểm, thời gian cụ thể hoặc phong ấn. Không dùng tình trạng nhớ thiếu để xóa trách nhiệm cho toàn bộ những lựa chọn nó từng làm.
- **Hậu duệ có thể khảo sát:** giữ dấu thân tốt nhưng khó tái dựng; tái dựng nhanh hơn trong điều kiện hẹp nhưng mất nhiều ký ức gần; hoặc mất khả năng trở lại mà chỉ còn sức phục hồi mô. Những cá thể mới vẫn yếu hơn tổng thể cá thể đầu nguồn.
- **Phân biệt:** cùng bản ngã quay lại một thân được dựng mới là đề xuất riêng của dòng. Cơ thể Tịch Tủy không chết trong kỳ ngủ; Hư Hài chuyển giữa vật chứa; Hoàn Hài không làm được hai việc ấy để vượt giới hạn của mình. Chưa chốt diện mạo xác ướp, bộ xương hoặc hình phượng hoàng.

**Duyệt hai loài Hoàn Hài — 12/12/2026:** người dùng xác nhận “đẹp á chốt nha” sau khi xem bản chung **Hoàn Hạch** bên trái và **Tàng Nụ** bên phải. Chốt Hoàn Hạch là ốc cổ có thân chắc, vỏ xoắn dày tự sinh bảo vệ một hạch sống duy nhất ở sâu bên trong; Tàng Nụ là thực vật săn mồi thấp tỏa rộng, có rễ di động, hai dây leo khỏe và đài lá bao quanh một nụ sống duy nhất. Hai phần neo giữ bản ngã, thể hiện Quy Hài: khi thân hoạt động chết, có thể dựng lại thân cho cùng cá thể vào kỳ đủ điều kiện, có vật chất và thời gian; hủy neo thì chết hẳn. Không đồng nhất vỏ Hoàn Hạch với vỏ mượn của Hư Hài, không nhập antimagic/flail của Flail Snail hoặc hấp thụ sét của Shambling Mound. Đã xem và đưa vào đầu vào sinh ảnh: ảnh chuẩn Ashborne, Flail Snail D&D và Shambling Mound D&D; tự nhiên đối chiếu cây mọc lại từ chồi được bảo vệ, không gọi cơ chế giữ bản ngã là sinh học thực. Đã xuất nguyên [ảnh hai loài](art/concept/hoan-hai/hoan-hai-hoan-hach-tang-nu-art.png); [manifest](art/concept/hoan-hai/manifest.json) ghi nguồn, prompt và SHA-256. Phạm vi chốt là loài và phác tạo hình tĩnh; chưa có cảnh đời sống/dấu hiện diện riêng, sprite, animation, rig, kiểm chứng runtime hoặc thay code.

#### Hướng 7 — Thiên Kỳ

##### Lưỡng Quang — dòng đổi thế theo ngày và đêm

- **Nguồn gốc và bản chất đề xuất:** cá thể đầu nguồn hình thành hai chế độ vận hành gắn với nhịp sáng–tối đã tồn tại của thế giới. Các thế hệ sau kế thừa không đều hai chế độ rồi thích nghi với nơi sống. Nó không tạo ra ngày đêm hoặc là một trong năm thực thể sơ khai.
- **Quyền năng — Chuyển Quang:** ở pha ngày, dùng ánh sáng tới cơ thể để làm lóa và lệch hướng quan sát trong một vùng gần; ở pha đêm, làm suy ánh sáng trong vùng sát thân để che chuyển động và ưu tiên cảm nhận không dựa vào thị giác. Hai pha có cấu trúc vận hành khác nhau; pha chuyển tiếp kém ổn định, phạm vi và thời gian tác động hữu hạn. Không vô hình tuyệt đối, không đi vào bóng hoặc dập ánh sáng cả vùng trời. Một ngọn đèn hoặc bóng che bất chợt không đặt lại nhịp sống; ép giữ hai pha cùng lúc gây tổn thương.
- **Lịch sử cổ:** đối thủ thời cổ từng canh đúng lúc chuyển pha để vây nó, tin rằng việc biết giờ suy yếu đã đủ đánh bại cá thể gốc. Lưỡng Quang không cố bỏ nhịp cơ thể; nó đổi cách săn và đường đi trước đó, khiến đối thủ phải chờ nhiều chu kỳ rồi rời vị trí có lợi vì đói. Nó đánh ngược khi chúng đã bỏ nơi phục kích. Di sản của cá thể là dùng hiểu biết về chu kỳ của mình để điều khiển cuộc gặp, thay vì luôn có một dạng mạnh cho mọi lúc.
- **Hiện trạng đề xuất:** tự do, giữ đường hoạt động có những chỗ trú cho pha chuyển tiếp. Không mặc định người biết lịch là có thể thu phục nó; nó cũng học được thói quen của kẻ theo dõi.
- **Hậu duệ có thể khảo sát:** thiên về pha ngày, thiên về pha đêm, hoặc giữ cả hai với biên độ yếu hơn. Nhánh thích nghi trong hang phải có điều kiện sống riêng, không tự thoát toàn bộ giới hạn bằng cách không nhìn trời.
- **Phân biệt:** nhịp ngày–đêm quyết định chế độ hữu hạn, không học bất kỳ dáng nào như Thiên Diện hoặc tích năng lượng vô hạn như một nguồn nạp. Cần giữ cùng một nhận diện cơ thể khi phác hai pha sau này.

##### Nguyệt Hành — dòng đổi ưu thế theo pha trăng

- **Nguồn gốc và bản chất đề xuất:** sinh vật đầu nguồn có chu kỳ điều chỉnh nguồn lực cơ thể đồng bộ với nhịp trăng tại nơi sống. Đó là tính chất của dòng, không là người nhiễm lời nguyền. Số vệ tinh, độ dài chu kỳ và lịch của Ashborne tiếp tục để mở.
- **Quyền năng — Nguyệt Biến:** trong pha tăng, dồn nguồn lực vào sức đẩy, khả năng chịu tải và bộc phát; trong pha giảm, ưu tiên cảm nhận và kiểm soát vận động tinh. Đổi ưu thế có cái giá ở mặt còn lại; không có đêm mạnh toàn bộ mọi mặt. Nhịp không chỉ phụ thuộc việc một mảng trăng đang chiếu trực tiếp lên da; trốn dưới mái không xóa ngay chu kỳ. Không điều khiển trăng, tạo nguyệt thực, gây nhiễm qua vết cắn hoặc tự mất lý trí mỗi kỳ.
- **Lịch sử cổ:** nó từng chủ động chọn pha bộc phát để tàn phá nơi sinh của một nhánh chống lại mình, rồi để những kẻ sống sót tin rằng tổ tiên mất trí khi trăng đổi. Một hậu duệ đã chứng kiến cách nó chuẩn bị từ trước giữ lại sự thật ấy. Sự chia rẽ của dòng bắt đầu từ câu hỏi cá thể gốc có còn được quyền vin vào chu kỳ cho một lựa chọn đã tính toán. Đây là tội trạng cụ thể của cá thể, không gán cả dòng hoặc mọi sinh vật gắn trăng đều hung ác.
- **Hiện trạng đề xuất:** còn tự do và có ý thức đầy đủ, tránh gặp những nhánh giữ lịch sử bất lợi cho mình. Pha thiên cảm nhận vẫn rất nguy hiểm dù sức bộc phát giảm.
- **Hậu duệ có thể khảo sát:** giữ sức bộc phát theo kỳ nhưng giác quan kém đổi; giữ nhịp cảm nhận mà ít tăng lực; hoặc chu kỳ bị điều chỉnh dần qua nhiều thế hệ ở sinh cảnh khác. Không chốt hình sói, sừng hoặc tổ hợp người–thú.
- **Phân biệt:** chu kỳ đổi cách phân phối nguồn lực, không tái sinh từ cái chết và không là hình dạng học được. So với Lưỡng Quang, nhịp dài hơn và ưu thế thể chất/cảm nhận khác cơ chế ánh sáng gần thân.

##### Trấn Triều — dòng giữ và trả lực nước theo nhịp triều

- **Nguồn gốc và bản chất đề xuất:** cá thể đầu nguồn sống ở vùng nước có những kỳ dâng–rút, phát triển cách đón dòng chảy qua cơ thể và giữ một phần áp lực để dùng sau. Nó lớn lên cùng nhịp nước đã tồn tại; hậu duệ sinh ra rồi phân tán tới những vùng dòng chảy khác nhau. Chưa chốt đó là bờ biển hoặc quốc gia cụ thể.
- **Quyền năng — Tàng Triều:** lấy nước đang chuyển động qua những cấu trúc phù hợp, giữ áp trong thời gian hữu hạn rồi xả thành lực đẩy, đợt cuốn hoặc lực ghìm cục bộ. Cần nước và đường truyền, sức tích có giới hạn, áp thất thoát và có thể làm vỡ mô. Nó phải đón đúng nhịp dâng–rút để có ưu thế lớn; ở nơi lặng hoặc ra khỏi nước, khả năng giảm rõ. Không tạo nước vô tận, ngừng toàn đại dương hoặc tác động trọng lực/thiên thể.
- **Lịch sử cổ:** Trấn Triều từng đóng một cửa thoát trong nơi sinh của dòng để giữ áp cho cuộc đối đầu sắp tới. Đối thủ chặn nốt cửa lấy nước, khiến lượng lực đã tích trở thành gánh nặng không thể duy trì qua kỳ triều đảo. Để thoát, nó phải phá chính nơi sinh cũ, xả lượng nước đang đe dọa thân và đưa những con còn sống ra vùng ngoài. Nó mất lãnh địa nhưng giữ được khả năng đi cùng nhịp nước; các nhánh đầu tiên tản đi từ sự kiện ấy.
- **Hiện trạng đề xuất:** tự do, di chuyển giữa những vùng có nhịp nước phù hợp thay vì cố giữ một chỗ tích áp vĩnh viễn. Không giao vai trò trị thủy hoặc bảo hộ cư dân hiện tại trong hồ sơ này.
- **Hậu duệ có thể khảo sát:** tích áp ngắn để phóng thân; xả chậm tạo lực ghìm; nhánh thích nghi với dòng sông thay vì triều, với khả năng được điều chỉnh qua nhiều thế hệ. Chưa chốt loài, kích cỡ hoặc sinh thái cụ thể.
- **Phân biệt:** quyền năng là lực nước qua thân, không cảm nhận/hút sinh lực trong vùng nước đánh dấu như Uyên Mẫu, không mở đường dịch chuyển như Độ Uyên và không điều khiển các dòng hải thú khác. Hình thể phải có cơ sở chịu áp khi sang bước phác, không dùng cả con sóng thay cá thể.

#### Kiểm tra chung trước khi chốt và phác

| Ứng viên | Cơ chế riêng | Ranh giới không vượt |
| --- | --- | --- |
| Tàng Âm | Lưu và phát lại chuỗi âm | Không mang ký ức, linh hồn hoặc quyền năng của nguồn âm |
| Dụ Ca | Dẫn chú ý/phản xạ định hướng qua thanh điệu đang duy trì | Không ra lệnh mọi hành vi hoặc tác động mọi loài bất kể cơ chế nghe |
| Trầm Hống | Khảo sát và phát rung có hướng | Không có một nhịp phá mọi vật; chịu tản lực và phản lực |
| Tịch Tủy | Tích dưỡng trong giấc ngủ, định kỳ dậy kiếm ăn; đói hoặc nơi ngủ bị xâm phạm có thể kéo thiên tai tới vùng nhỏ quanh nơi trú | Vẫn là cùng thân còn sống, không dựng lại toàn thân đã hủy; loại thiên tai và thông số cụ thể còn mở |
| Hoàn Hài | Cùng bản ngã dựng lại thân theo kỳ từ một phần neo duy nhất | Không tăng lực nhờ chết, không dùng thân khác hoặc hồi sinh sau khi phần neo bị hủy |
| Lưỡng Quang | Hai chế độ tương tác ánh sáng gần thân theo ngày–đêm | Không mang đồng thời toàn bộ lợi thế, không đổi nhịp tức thì bằng đèn/bóng che |
| Nguyệt Hành | Đổi ưu thế thể chất/cảm nhận theo pha trăng | Không điều khiển trăng, truyền nguyền hoặc dùng mất tự chủ làm luật phổ quát |
| Trấn Triều | Tích/xả áp lực nước theo nhịp dòng | Không tạo đại dương, lấy sinh lực hoặc giữ áp vô hạn |

Chưa tạo/chỉnh art hoặc chốt hình thể trong lượt này. Bước phác phải xem trực tiếp ảnh chuẩn Ashborne và ref D&D phù hợp, thảo luận riêng giải phẫu, đời sống, dấu hiện diện rồi kiểm tra hình thu nhỏ trên card. Các cơ chế sinh sản và nhánh sinh cảnh mới chỉ là đề xuất cần đối chiếu thêm nguồn ở bước hồ sơ loài. Không dùng phổ âm, sóng, trời sao, xác cũ hoặc pháp trận thay cho một cá thể có thân nhận diện được; không làm cả tám cùng một kiểu lõi phát sáng. Chưa có chỉ số, luật thẻ, animation, sprite hoặc thay code. Những mục dùng từ “Ấn” trong hồ sơ mẫu bên dưới tiếp tục cần đọc theo thuật ngữ Thủy Tổ/thẻ Thủy Tổ mới, không khôi phục luật bộ cũ.

### Hồ sơ xét một ứng viên và thứ tự làm

Mỗi ứng viên cần trình bày:

1. **Nguồn đã đọc:** phần nguồn nói trực tiếp, phần suy luận và phần sáng tạo Ashborne; nguồn hình để xem ở bước art.
2. **Bản chất:** loài, cá thể thủy tổ, nhánh hậu duệ, giai đoạn sống hay trạng thái biến đổi.
3. **Cơ thể và đời sống:** sinh cảnh, kiếm ăn, sinh trưởng, sinh sản nếu có, tập tính và dấu hiện diện khớp giải phẫu.
4. **Quyền năng và giới hạn:** cơ chế có quan hệ với cơ thể/cách sống, điều kiện phát huy và cái giá hoặc giới hạn phù hợp; chưa tự đặt chỉ số.
5. **Câu chuyện:** quan hệ với cư dân, vai trò lịch sử, hiện trạng tự do/bị giam và lý do có thể hình thành Ấn. Không mặc định mọi thủy tổ đều bị giam hoặc đều bị oan.
6. **Các nhánh có thể phát triển:** giữ điểm chung nào, khác nhau thực chất ở đâu; chưa quyết định lai giống nếu chưa thống nhất quy luật.
7. **Công dụng dự kiến:** trải nghiệm cuộc gặp và hướng quyền năng người chơi mượn; kiểm tra trùng vai trò với ứng viên khác.
8. **Yêu cầu hình trên card:** điểm nhận diện phải giữ khi thu nhỏ và cắt vào ô tranh, đồng bộ bản phác Dex/gameplay; tỷ lệ, khung và hình cụ thể xét ở bước art.
9. **Ảnh hưởng truyện và tài nguyên cũ:** giữ vai trò nào, cần sửa cảnh/manh mối/phả hệ nào, có liên quan art đã duyệt hay không.

Thứ tự: mở kho nguồn → lọc các cơ chế và câu chuyện khác nhau → trình bày ứng viên có nguồn → thảo luận và chọn → đối chiếu ảnh chuẩn, ref nội dung và duyệt brief phác → tạo bản phác tĩnh → kiểm tra trong ô tranh card. Chốt cách phân nhóm, hạng/chất và tổng số khi đã thấy cấu trúc ứng viên; chưa cần ấn định một số mới ngay từ đầu.

Các liên kết truyện cũ như Người Giữ Lửa Cuối Cùng, huyết thống Varek và Rùa Gương ở Kính Lạnh hiện là nội dung cần rà lại, không phải điều kiện buộc bộ mới phải giữ cá thể, tên hoặc phả hệ của bộ cũ. Không tự viết lại toàn bộ truyện trong task này. Theo làm rõ 05/12/2026, năm tồn tại thời kỳ đầu là năm nguồn quyền năng có hình thái hiện thân riêng, cùng cụm gốc tầng 1; tầng 2 mới xuất hiện sinh vật thực sự. Chưa tự tạo năm thẻ hoặc năm dòng mới hoàn chỉnh. Những sinh vật ngoài danh mục chưa có quyết định áp dụng vẫn không tự nhập vào dàn mới.

### Danh mục cũ trước đợt thiết kế lại

**Chỉ tham khảo — không đưa vào game, theo quyết định 02/12/2026.** Phần từ đây tới hết bảng Hai Joker lưu danh mục trước ngày 01/12/2026. Toàn bộ tên, lore/phả hệ, công dụng, art, chất, hạng và số lượng trong phần này thuộc bộ Ấn Thú cũ; không tự kế thừa vào dàn mới. Giữ nguyên nội dung lịch sử để tra cứu không có nghĩa duy trì hiệu lực thiết kế.

Mỗi lá ứng với **một sinh vật có thể phong ấn và một năng lực mượn từ sinh vật đó**. Bốn chất tương ứng với **♠ Gió, ♥ Lửa, ♦ Nước, ♣ Đất**. **Joker Đen** và **Joker Trắng** đứng ngoài bốn chất.

**Nguồn gốc sinh vật — quyết định ngày 27/11/2026.** Sinh vật mang Ấn là thủy tổ và cá thể mạnh nhất trong dòng hậu duệ của mình, mang đầy đủ đặc điểm và năng lực mô tả trên lá. Hậu duệ nhỏ hơn, yếu hơn, có thể thừa hưởng một phần sức mạnh hoặc chỉ giữ hình dáng mà không còn sức mạnh nguyên thủy. Các quần thể chịu ảnh hưởng lâu dài của môi trường có thể hình thành những nhánh mới tại nơi sinh sống. Số 54 chỉ số dòng thủy tổ của bộ Ấn, không giới hạn toàn bộ số loài trong thế giới. Mỗi nhánh hậu duệ tiếp tục quy về Ấn gốc; không tự sinh thêm Ấn hoặc đổi luật thu phục.

Người chơi mang tối đa ba ấn vào khu vực riêng của Phase 2. Kích hoạt ấn dùng điểm riêng, độc lập với mana hoặc Energy của bài thường. Mỗi ấn dùng một lần trong cả cuộc công thành, xuyên các trận. Chỉ sau khi chiếm thành mới được mang bộ mới vào. Khả năng nạp lại ấn khi Quá tải sẽ quyết định sau playtest.

**Hai nguồn sức mạnh của hậu duệ — bổ sung ngày 27/11/2026.** Sức mạnh nguyên thủy là phần quyền năng thừa hưởng từ thủy tổ và có thể khó biểu hiện hoặc mất hoàn toàn. Sức mạnh thích nghi hình thành theo môi trường sống, là đặc tính của những nhánh đã phân hóa và không mặc định là dị biến cực hiếm. Hậu duệ không còn quyền năng nguyên thủy vẫn có thể sở hữu năng lực thích nghi: tác động lên đất đá, nhiệt, nước, ánh sáng, âm thanh hoặc các thuộc tính khác phù hợp sinh cảnh. Mỗi năng lực có điều kiện và giới hạn riêng; màu sắc, kích thước hoặc khả năng sống sót thuần túy không thay thế cho mô tả năng lực fantasy. Thủy tổ tiếp tục là cá thể mạnh nhất của dòng; lợi thế chuyên biệt tại một sinh cảnh không tự làm hậu duệ vượt tổng thể thủy tổ. Hai nguồn này không tự sửa hiệu ứng thẻ, chỉ số combat, số lượng Ấn hoặc quy tắc thu phục.

Ưu tiên combo poker. Nếu triển khai có quá nhiều luật, phương án dự phòng là ghép theo nguyên tố, lấy số lá tham gia xác định bội số sức mạnh. Các tổ hợp áp dụng với bộ tối đa ba ấn và công thức cụ thể sẽ thiết kế sau.

### Thứ tự sức mạnh

Trong Kamen Rider Blade, Toei phân Undead thành bốn chất, mỗi chất từ A đến K. **A** là nhóm đặc biệt dùng để biến thân, còn **J, Q, K** thuộc nhóm Undead cấp cao. Joker gốc đứng ngoài bốn chất, và Albino Joker xuất hiện trong *Missing Ace* với năng lực chiến đấu tương đương Joker gốc. [Toei Phân loại Undead](https://www.kamen-rider-official.com/dictionaries/works_search?search_dictionaries_form%5Bicon%5D=15&search_dictionaries_form%5Bkamen_rider_id%5D=5&utf8=%E2%9C%93) và [Toei Category A](https://www.kamen-rider-official.com/dictionaries/keywords_search?search_dictionaries_form%5Bkeyword_for_title%5D=%E3%82%AB%E3%83%86%E3%82%B4%E3%83%AAA&utf8=%E2%9C%93) và [Toei Albino Joker](https://www.kamen-rider-official.com/zukan/phantoms/690)

| Hạng | Vai trò trong Ashborne |
|---|---|
| **A** | **Ấn Khai Dạng.** Mượn một đặc tính của thú và đổi cách chơi trong một lượt. |
| **2–5** | Tăng dần từ quái thường lên quái nguy hiểm. Ấn có công dụng gọn, dễ dùng đúng lúc. |
| **6–10** | Tăng dần trong nhóm tinh anh. Ấn có thể tác động nhiều lượt, nhiều mục tiêu hoặc thay đổi nhịp trận. |
| **J → Q → K** | Ba cấp boss tăng dần trong mỗi chất. **J** tạo đột biến, **Q** buộc người chơi thích nghi với một cơ chế riêng, **K** là đỉnh sức mạnh của chất. |
| **Joker Đen / Trắng** | Hai cuộc săn riêng, cùng cấp. Mỗi Joker can thiệp vào một luật lớn của trận. |

Quy tắc trùng mô-típ áp dụng theo **nhóm sinh vật dễ nhận ra trên lá bài**, xét xuyên cả bốn chất. Lá thấp giữ mô-típ gốc. Lá cao chuyển thành quái fantasy cùng nhóm. Ví dụ, sư tử, báo đốm và hổ cùng nhóm mèo lớn. Lá **3♠** giữ hình tượng sư tử, còn **9♠** và **Q♣** thành hai quái fantasy khác nhau mang hình thái mèo lớn. Với hai Át cùng nhóm bọ cánh cứng, cả hai giữ hình tượng riêng vì chúng đồng hạng. Dấu **✦** đánh dấu các lá được đổi theo luật này. Cột *Gốc Blade* ghi mô-típ sinh vật để dễ đối chiếu. [Toei Danh mục Rouse Card của cả bốn chất](https://www.kamen-rider-official.com/zukan/items/mode/categories?item%5Bkamen_rider_id%5D=5&utf8=%E2%9C%93)

### ♠ Bích và Gió

Gió chi phối **thứ tự, nhịp hành động và thời điểm bài trở lại tay**. Từ hạng thấp lên hạng cao, sức mạnh đi từ chỉnh một lần rút đến sắp xếp cả tay bài kế tiếp.

| Lá | Gốc Blade | Thủy Tổ Ashborne | Năng lực khi mở ấn |
|---|---|---|---|
| **A♠** | Bọ tê giác | **Giáp Dực Phong** | Khai Dạng trong lượt này. Sau hành động vũ khí đầu tiên, có thể đổi một lá trên tay lấy lá trên cùng chồng rút. |
| **2♠** | Thằn lằn | **Thằn Lằn Lướt Vách** | Xem lá trên cùng chồng rút và chọn giữ hoặc đưa xuống đáy. |
| **3♠** | Sư tử | **Sư Tử Gầm Đèo** | Tiếng gầm làm đòn trực tiếp kế tiếp của một địch yếu đi. |
| **4♠** | Lợn rừng | **Lợn Rừng Ngược Gió** | Gây sát thương. Có thể đưa một lá Trực tiếp vừa chơi từ chồng bỏ lên đầu chồng rút. |
| **5♠** | Châu chấu | **Châu Chấu Vượt Khe** | Rút một lá, rồi chọn một lá trên tay đặt xuống đáy chồng rút. |
| **6♠** | Hươu | **Hươu Sừng Sấm** | Chọn một lá vũ khí trên tay. Đặt nó lên đầu chồng rút và giảm chi phí lần chơi đầu tiên của nó ở lượt sau. |
| **7♠** | Bọ ba thùy | **Hóa Thạch Nghe Gió** | Xem trước ba lá đầu của chồng rút và sắp lại thứ tự. |
| **8♠** | Trâu | **Trâu Kéo Mây** | Chọn một lá vũ khí ở gần đáy chồng rút và đưa nó lên đầu. |
| **9♠** | Báo đốm | **✦ Miêu Ảnh Chín Vệt** | Mèo lớn tách thành dư ảnh. Trong hai lượt, lần đầu chơi hết các lá vũ khí trên tay, rút thêm một lá. |
| **10♠** | Bọ hung | **✦ Bọ Hung Giữ Khắc** | Bọ thần giữ một khắc trong vỏ. Chọn một địch đang chuẩn bị kỹ năng. Lùi kỹ năng đó sang lượt địch sau. |
| **J♠** | Đại bàng | **✦ Điểu Sư Vực Gió** | Griffin sà xuống. Rút ngay một lá vũ khí tự chọn từ ba lá đầu chồng rút. Nếu chơi ngay, lá đó được giảm chi phí. |
| **Q♠** | Dê | **Dê Chúa Sừng Mây** | Trong hai lượt, sau lần rút đầu tiên, có thể đổi một lá trên tay với một lá trong ba lá đầu chồng rút. |
| **K♠** | Bọ tê giác Caucasus | **✦ Vương Giáp Mắt Bão** | Chúa bọ giáp rỗng mang cả cơn bão bên trong. Chọn và xếp trước các lá sẽ rút ở lượt sau. Lá vũ khí đầu tiên trong tay đã xếp được giảm chi phí. |

### ♥ Cơ và Lửa

Lửa chi phối **áp lực và sự lan truyền**. Lá thấp châm lửa. Lá cao thưởng cho việc giữ lửa sống qua nhiều đòn hoặc chuyền nó sang mục tiêu mới.

| Lá | Gốc Blade | Thủy Tổ Ashborne | Năng lực khi mở ấn |
|---|---|---|---|
| **A♥** | Bọ ngựa | **Đường Lang Lưỡi Hồng** | Khai Dạng trong lượt này. Đòn vũ khí đầu tiên gieo than, đòn kế tiếp vào cùng mục tiêu làm than bùng. |
| **2♥** | Người | **Người Giữ Lửa Cuối Cùng** | Châm lửa vào đòn vũ khí kế tiếp, cộng một ít sát thương. |
| **3♥** | Cá mập đầu búa | **Cá Đầu Búa Biển Tro** | Gây sát thương lên một địch. Tăng sát thương nếu mục tiêu đã bị thương trong lượt này. |
| **4♥** | Chuồn chuồn | **Chuồn Chuồn Kim Hỏa** | Gây sát thương nhẹ lên hai địch khác nhau. |
| **5♥** | Sò hoặc ốc có vỏ | **Ốc Lò Than** | Gieo than lên một địch. Đòn vũ khí kế tiếp của bạn vào mục tiêu làm than bùng. |
| **6♥** | Diều hâu | **Diều Hâu Ráng Đỏ** | Gây sát thương và châm Thiêu Đốt. Nếu lần Thiêu Đốt đầu tiên hạ địch, tàn lửa bắn sang một địch khác. |
| **7♥** | Thực vật | **Dây Gai Đỏ** | Trong hai lượt, lần đầu mục tiêu bị đánh trúng mỗi lượt, dây gai siết lại và gây thêm sát thương. |
| **8♥** | Bướm đêm | **Ngài Cánh Tro** | Rắc tro lên địch. Lần kế tiếp một trong số chúng nhận Thiêu Đốt trong thời hạn, tro cháy và gây sát thương nhẹ lên các mục tiêu còn lại đã bị rắc tro. |
| **9♥** | Lạc đà | **Lạc Đà Chở Than** | Trong hai lượt, lần đầu đánh trúng một địch đang cháy mỗi lượt, tăng lượng sát thương của lần Thiêu Đốt kế tiếp trên nó. |
| **10♥** | Rết | **Rết Trăm Đốt Hồng** | Gieo các đốt than lên một địch. Mỗi lần một lá vũ khí riêng đánh trúng nó trong lượt này, một đốt than nổ. |
| **J♥** | Sói | **Sói Săn Tàn Hỏa** | Gây sát thương mạnh lên địch đang cháy. Nếu hạ nó, chuyển lượng Thiêu Đốt còn lại sang một mục tiêu khác. |
| **Q♥** | Phong lan | **✦ Lan Yêu Hút Tro** | Lan ăn thịt bén rễ trong tro. Trong hai lượt, lần đầu Thiêu Đốt kích hoạt mỗi lượt, tạo một nụ lửa. Khi hết hạn, tất cả nụ nổ lên địch đang cháy. |
| **K♥** | Bọ ngựa ma | **✦ Nanh Tro** | Bọ ngựa tang lễ kết từ tro của cả một lò thiêu. Gây một đòn lớn và gieo than vương ấn. Nếu kẻ mang than bị hạ trong thời hạn, than nhảy sang địch kế tiếp và bùng ngay. Mỗi địch chỉ nhận vương ấn một lần. |

**Mô tả 2♥ — Người Giữ Lửa Cuối Cùng**

Người Giữ Lửa Cuối Cùng là thủy tổ mang hình người của các chủng tộc hình người hiện tại. Ngọn lửa nguyên thủy của ngài có thể truyền vào vũ khí, để lại sức mạnh mà các thế hệ sau chỉ thừa hưởng từng phần. Có hậu duệ còn giữ được khả năng liên quan đến lửa; có nhánh chỉ giữ hình dáng mà không còn sức mạnh ấy. Qua những môi trường sống khác nhau, các dòng hậu duệ tiếp tục phân hóa về hình thể và đặc tính. Trong thế giới hiện tại, dấu vết của thủy tổ gắn với những cộng đồng giữ lửa, thợ rèn và người nghiên cứu hỏa thuật. Quan hệ phả hệ cụ thể giữa từng chủng hình người sẽ được xác định riêng.

Hiệu ứng chiến đấu của 2♥ giữ nguyên như trong bảng. Hạng lá và lượng sức mạnh người chơi mượn được không tự xác định toàn bộ quy mô quyền năng hoặc vai trò lịch sử của thủy tổ.

### ♦ Rô và Nước

Nước chi phối **hồi HP và phục hồi sau tổn thương**. Các ấn cấp cao khác nhau ở thời điểm hồi, lượng thương tổn được ghi nhận và cách giữ phần hồi phục để dùng sau.

| Lá | Gốc Blade | Thủy Tổ Ashborne | Năng lực khi mở ấn |
|---|---|---|---|
| **A♦** | Bọ hươu | **Giáp Hươu Mạch Suối** | Khai Dạng trong lượt này. Đòn vũ khí đầu tiên hồi một ít HP. Lượng hồi tăng nếu bạn mất HP ở lượt địch vừa qua. |
| **2♦** | Tatu | **Tatu Cuộn Sương** | Hồi một ít HP ngay. |
| **3♦** | Ếch | **Ếch Túi Mưa** | Hồi một ít HP khi kết thúc lượt này. |
| **4♦** | Chim gõ kiến | **Chim Gõ Mạch** | Đòn vũ khí kế tiếp trúng địch hồi HP. |
| **5♦** | Cá voi | **Cá Voi Bể Ngầm** | Hồi HP ngay, tăng lượng hồi khi HP hiện tại dưới ngưỡng. |
| **6♦** | Đom đóm | **✦ Bọ Đèn Triều** | Bọ đèn dẫn đường trong hang ngập nước. Hồi một ít HP ở đầu mỗi lượt trong hai lượt. |
| **7♦** | Rùa | **Rùa Gương** | Ghi lại HP lúc mở ấn. Đầu lượt sau, nếu HP thấp hơn mốc đó, hồi một phần chênh lệch. |
| **8♦** | Dơi | **Dơi Hang Nước** | Gây sát thương lên một địch và hồi HP theo một phần sát thương thực sự lấy khỏi HP của nó. |
| **9♦** | Ngựa vằn | **Mã Vằn Hai Dòng** | Hồi HP ngay. Nếu lần hồi này vượt HP tối đa, giữ một phần lượng dư để hồi sau lần kế tiếp bạn mất HP trong thời hạn. |
| **10♦** | Tắc kè hoa | **✦ Long Tắc Kè Kính** | Bò sát có da đổi màu theo vết thương. Ghi nhận lượng HP mất từ đòn trực tiếp đầu tiên trong lượt địch tới, rồi hồi lại một phần ở đầu lượt sau. |
| **J♦** | Công | **Công Bách Nhãn Thủy** | Xòe đuôi thành một trận mưa. Hồi HP ngay và đặt hai đợt hồi nhỏ ở đầu hai lượt kế tiếp. |
| **Q♦** | Rắn | **✦ Thủy Xà Lột Xác** | Đại xà thay da mỗi lần nước dâng. Hồi HP và gột một debuff. Nếu đã gột thành công, hồi thêm HP ở đầu lượt sau. |
| **K♦** | Bọ hươu Giraffa | **✦ Thủy Vương Hàm Lưỡi Liềm** | Chúa bọ hươu sống dưới hồ sâu. Trong hai lượt, ghi nhận HP bạn mất. Khi hết hạn, hồi lại một phần tổng lượng đã mất, tới giới hạn của ấn. |

### ♣ Tép và Đất

Đất chi phối **Khiên, thế đứng và phá kết cấu**. Cùng một chất có thể dựng thành để chịu đòn hoặc làm sập thành của đối phương.

| Lá | Gốc Blade | Thủy Tổ Ashborne | Năng lực khi mở ấn |
|---|---|---|---|
| **A♣** | Nhện | **Nhện Dệt Nền** | Khai Dạng trong lượt này. Lá vũ khí đầu tiên tạo Khiên được tăng Khiên. |
| **2♣** | Ong | **Ong Hang Đất** | Tạo một ít Khiên ngay. |
| **3♣** | Chuột chũi | **Chuột Chũi Đào Hào** | Tạo Khiên nếu ý đồ hiện tại của địch có ít nhất một đòn cận chiến nhắm vào bạn. |
| **4♣** | Tê giác | **Tê Giác Húc Cổng** | Phá một phần Khiên của một địch. |
| **5♣** | Hổ mang | **Hổ Mang Cát Nén** | Tạo Khiên. Nếu Khiên từ lá này chưa bị phá hết khi sang lượt sau, giữ lại một phần. |
| **6♣** | Gấu Bắc Cực | **Gấu Đá Trắng** | Tạo Khiên lớn. Lần kế tiếp Khiên về 0 do đòn địch, tạo lại một lớp Khiên nhỏ sau khi đòn giải quyết. |
| **7♣** | Sứa | **Sứa Khoáng** | Tạo Khiên và giữ lại một phần Khiên dư qua hai lần chuyển lượt. |
| **8♣** | Bọ cạp | **Bọ Cạp Mỏ Quặng** | Ghim một địch. Lần kế tiếp Khiên của nó bị phá hết trong thời hạn, nó nhận một đòn từ đuôi bọ cạp. |
| **9♣** | Mực | **Mực Phun Bụi Mỏ** | Trong hai lượt, giảm lượng Khiên mà mục tiêu tự tạo ở mỗi hành động. |
| **10♣** | Heo vòi | **Heo Vòi Ăn Khoáng** | Bóc một phần Khiên địch và tạo Khiên cho bạn theo lượng thực sự bóc được, tới giới hạn. |
| **J♣** | Voi | **Nứt Thành** | Voi đá giẫm vỡ phòng tuyến. Phá một lượng lớn Khiên của một địch. Nếu phá hết, mục tiêu khó dựng lại Khiên ở hành động kế tiếp. |
| **Q♣** | Hổ | **✦ Hổ Quỷ Mặt Ngọc** | Quỷ mang mặt hổ giữ cổng đá. Trong hai lượt địch, lần đầu Khiên của bạn bị phá hết, phá Khiên của kẻ vừa ra đòn và dựng một lớp Khiên mới cho bạn sau đòn đó. |
| **K♣** | Nhện tarantula | **✦ Mẫu Nhện Dệt Thành** | Mẫu nhện dệt tường đá quanh bạn. Tạo Khiên lớn. Trong hai lượt kế tiếp, phần Khiên dư được giữ lại tới giới hạn và lần đầu lớp Khiên vỡ, tường đá tự dựng lại một phần. |

### Hai Joker

| Lá | Thủy Tổ | Năng lực khi mở ấn |
|---|---|---|
| **Joker Đen** | **Vô Diện Nuốt Tên** | Chọn một thẻ Thủy Tổ khác bạn đã dùng trong trận. Joker mượn năng lực lẻ của thẻ đó và thực hiện thêm một lần. Hình tượng là một sinh vật không có gương mặt riêng, khoác hình của những thú đã bị phong ấn. |
| **Joker Trắng** | **Bạch Diện Khai Ấn** | Chọn một địch. Giải phóng toàn bộ hiệu ứng có lợi đang tồn tại trên nó. Nếu lượt đó địch đã công bố ý đồ được một trong các hiệu ứng ấy cường hóa, giải quyết ý đồ theo hiệu lực còn lại. Hình tượng là một sinh vật trắng nhợt chuyên mở những phong ấn đã khép. |

**Rùa Gương 7♦** chuyển từ tạo Khiên sang hồi HP. **Nứt Thành J♣** giữ vai trò phá Khiên. **Nanh Tro K♥** mang hình thái bọ ngựa tang lễ, biến thể fantasy của mô-típ bọ ngựa đã có ở A♥. [Ba ấn thử nghiệm trong GDD/FDD](Ashborne-GDD-va-FDD.md)

## Các phần cần đặc tả

- **Vũ khí.** Chốt sát thương, Khiên, hồi HP, chi phí, ngưỡng kích hoạt, mức tăng theo phẩm và thứ tự xử lý khi chồng bài.
- **Nguyên tố.** Chốt cường độ, thời hạn theo phẩm, công thức Tuyệt kỹ, số lần áp hiệu ứng trong chuỗi và tương tác với hậu quả Quá tải theo bản sắc của từng hệ.
- **Thủy Tổ.** Chốt điều kiện săn và thu phục từng thú, độ mạnh theo hạng, chi phí và quy tắc hồi điểm riêng, combo poker hoặc phương án dự phòng theo nguyên tố. Khả năng nạp lại ấn khi Quá tải chờ playtest. [GDD/FDD](Ashborne-GDD-va-FDD.md#06-fdd-bộ-bài-và-thủy-tổ)
- **Quân đội Phase 1.** Cần chốt danh sách quân đội khởi đầu theo luật ghép Chủng tộc và Binh chủng, gồm số bản sao, bậc, chỉ số, chi phí và điều kiện nâng bậc. [Chủng tộc và Binh chủng](Ashborne-Chung-toc-va-Binh-chung.md)
