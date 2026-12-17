# Checklist chuẩn bị hoàn thiện Ashborne từ video tham khảo

Đề xuất thiết kế ngày 26 tháng 11 năm 2026. Căn cứ hình ảnh: [video Royal Gaming 00:00–15:00](https://www.youtube.com/watch?v=NhfIsNV_Oew), [phân tích](PHAN-TICH-THIET-KE.md) và [nhật ký](NHAT-KY-QUAN-SAT.md). Các mục dưới là công việc để thiết kế, triển khai hoặc kiểm tra tiếp; không tự thay luật đã chốt.

## 1 Nguồn luật cần giữ khi dùng ref

Ưu tiên [quyết định ngày 24 tháng 11](../../Ashborne-Quyet-dinh-gameplay-da-chot-2026-11-24.md) và [phạm vi prototype hiện tại](../../prototype-v2/README.md). [Tài liệu UI UX cũ](../../Ashborne-UI-UX.md) có một số mô tả trước khi đổi luật, nên dùng để xem tài nguyên và bố cục, đối chiếu lại trước khi làm.

| Nội dung | Ràng buộc hiện tại cần giữ |
| --- | --- |
| Hai phase | Phase 1 xếp đạo quân rồi mô phỏng; Phase 2 dùng thẻ theo lượt. Ref chỉ giúp phần thông tin/tương tác, không thay Phase 1. |
| Quân | Đạo quân độc lập, có quân số tồn tại qua các cuộc công thành; trại là nơi sản xuất/bổ sung/thử quân. Không đưa hệ nâng bậc ghép lá cũ trở lại. |
| Thế chủ động | Thắng áp đảo Phase 1 cho +1 mana tối đa mỗi lượt xuyên toàn bộ Phase 2 của cuộc công thành. |
| Chồng bài hiện tại | Kéo lá đầu lên địch mở 4 giây; thêm lá trên cùng mục tiêu, không nạp lại giờ; đủ ba hoặc sai công thức giải quyết ngay; tiền tố hợp lệ còn chờ. |
| Mana chồng | Giữ mana khi xếp, trừ thật lúc thi triển; cần phân biệt đang giữ và đã tiêu. |
| Sai công thức | Chỉ lá đầu kích hoạt, vẫn trả tổng mana. Không mô tả chạy toàn bộ chuỗi sai. |
| Ấn | Tối đa bốn theo tải; không tiêu điểm khi dùng; dấu đã dùng phải giữ xuyên các trận trong thành. |
| Bình | Prototype dùng 8 HP/1 mana, hai lần cho cả thành; không sao luật potion miễn Energy của ref. |
| Gián đoạn | Pause hoặc mở hướng dẫn dừng cả đếm ngược chồng. |
| Thử quân | Không mất quân thật, không thưởng và không tính lịch hồi/Quá tải. |
| Thất bại | Phân biệt thua một trận với công lại cả thành; tổn thất thực và đường phục hồi theo luật đã chốt. |

## 2 Ưu tiên làm rõ trước khi trang trí thêm

P0 là điều cần đọc và hiểu để chơi đúng; P1 là hoàn thiện flow và phản hồi; P2 là tinh chỉnh trình bày. Đây là thứ tự đề xuất, không phải lịch triển khai đã được duyệt.

| Ưu tiên | Hạng mục | Kết quả mong muốn và tiêu chí kiểm tra |
| --- | --- | --- |
| P0 | Cụm dữ liệu từng địch | Đọc được tên, HP, Khiên, intent, số hit và trạng thái mà không mở bảng khác. Ba địch không lẫn dữ liệu. |
| P0 | Chồng nổi và intent | Chồng bài, đếm ngược và thứ tự thành phần có vùng riêng; không che intent, HP hoặc địch khác. |
| P0 | Mana đang giữ | Hiện mana khả dụng và phần giữ riêng; người chơi giải thích được vì sao chưa trừ thật nhưng không dùng số đó cho lá khác. |
| P0 | Điều kiện kích hoạt | Phân biệt rõ một lá chờ, hai lá hợp lệ chờ, đủ ba thi triển, tổ hợp sai thi triển; không báo thành công giả. |
| P0 | Kết quả sai công thức | Trước hoặc trong tutorial cho biết chỉ lá đầu chạy nhưng trả tổng phí; sau xử lý phải nhận ra phần nào có hiệu lực. |
| P0 | Dự báo hành động | Bài và mục tiêu cho xem giá trị hiện tại cùng điều kiện; ngoại lệ như kháng/Khiên/miễn nhiễm có giải thích. |
| P0 | Quyền hành động | Một trạng thái lượt rõ; không nhận thao tác trong lúc giải quyết nếu luật khóa; End Turn không xung đột chồng đang chạy. |
| P0 | Tài nguyên xuyên trận | HP, bình còn, Ấn đã dùng, Quá tải và buff Phase 1 vẫn rõ sau đổi trận. Mỗi mục ghi đơn vị phạm vi trận/thành/hành trình. |
| P0 | Tutorial thực hành | Có một lượt người chơi tự đọc intent, ra bài, hiểu Block và kết lượt; tiếp theo mới học chồng. Không dùng việc đóng hộp làm điều kiện duy nhất. |
| P1 | Tooltip theo ngữ cảnh | Có ở lá, intent, trạng thái, Ấn, tài nguyên và lựa chọn; số tầng/lượt/lần kích hoạt ghi rõ. |
| P1 | Phản hồi từ chối | Thiếu mana, hệ bị khóa, mục tiêu sai, Ấn đã dùng, bình hết có lý do tại chỗ và không thay dữ liệu. |
| P1 | Vòng đời trạng thái | Có dấu áp dụng, icon đọc lại, lượng/thời hạn và thông báo hết; dùng nhiều trạng thái vẫn có thứ tự dễ đọc. |
| P1 | Vòng bài | Thấy lá rời tay đi đâu, số hai chồng, xáo lại, lá được giữ/đưa đầu/đáy; không đồng nhất với mất bài vĩnh viễn. |
| P1 | Chuyển Phase 1 sang Phase 2 | Báo cáo giải thích thắng/thua, tổn thất và điều kiện áp đảo; buff mana có nguồn và thời hạn trên HUD. |
| P1 | Phần thưởng | Phân biệt còn nhận/đã nhận/bỏ qua; phần thưởng có chỗ đến rõ trong bộ bài, túi, quân hoặc Ấn. |
| P1 | Preview thay đổi | Dung hợp/chế tạo/sửa bài trình bày cái giữ, cái đổi, giá và phần tài nguyên còn lại trước xác nhận. |
| P1 | Tạm dừng và mở trợ giúp | Dừng countdown, giữ trạng thái; Resume không nạp lại thời gian; không tự thi triển sau khi đóng hộp ngoài ý muốn. |
| P1 | Báo cáo nguyên nhân | Kết quả được giải thích bằng dữ liệu thực: quân bị áp sát, số hit, phần bị chắn, trạng thái gây giảm damage hoặc tổn thất. |
| P2 | Cường độ VFX | Damage và mục tiêu vẫn đọc được khi nhiều hiệu ứng; hiệu ứng bài bay không phủ dữ liệu quyết định. |
| P2 | Chuyển cảnh | Mở/đóng modal, nhận thưởng, đổi trận có điểm kết rõ; không chồng hai banner lượt. |
| P2 | Âm thanh và chuyển động | Có nhóm âm lượng phù hợp, tùy chọn giảm chuyển động nếu triển khai; cần nghe và thử thật, không suy từ ghi chú hình. |

## 3 Đề xuất flow tutorial riêng cho Ashborne

Không buộc nhồi cả quân đội, công thành, bài, công thức, nguyên tố và Ấn trong lần đầu. Mỗi bước nên xuất hiện khi người chơi có đối tượng và nhu cầu dùng.

| Bước đề xuất | Tình huống dạy | Hành vi dùng để kiểm chứng |
| --- | --- | --- |
| 1 Đọc sân Phase 1 | Ít đạo quân, thấy trước địch và cổng. | Chỉ đúng tuyến trước, đơn vị tầm xa và hướng địch tiếp cận. |
| 2 Đặt và thử đội hình | Chọn hoặc kéo quân vào bàn; một ví dụ Khiên che đúng hướng Cung. | Đặt, thu hồi và nhận ra ô bị chiếm; thử không mất quân thật. |
| 3 Đọc kết quả mô phỏng | Hiện báo cáo ngắn sau trận thử. | Nói được đơn vị nào bị áp sát hoặc mất quân; đổi vị trí có lý do. |
| 4 Chuyển sang combat bài | Một địch, intent đơn giản, ít trạng thái. | Đọc đúng lượng đòn tới và phân biệt HP với Khiên. |
| 5 Đánh lẻ | Một lá, một mục tiêu, ngân sách đủ rõ. | Kéo đúng vùng, thấy chồng chờ rồi tự thi triển, hiểu lá không đánh ngay khi thả. |
| 6 Vòng lượt | Địch có đòn chặn được; không thêm cơ chế khác. | Tự phòng thủ, kết lượt, kiểm HP và tay bài mới. |
| 7 Cường hóa hai lá | Có ví dụ công thức đã biết, mũi chỉ đúng chồng trên mục tiêu. | Thêm lá trước hết giờ, hiểu phí giữ và thời gian không được nạp lại. |
| 8 Tuyệt kỹ ba lá | Đã hiểu cửa sổ và thứ tự. | Làm đúng tiền tố, thêm lá thứ ba, nhận ra kích hoạt ngay và kết quả khác đánh lẻ. |
| 9 Sai công thức | Tình huống an toàn hoặc sân thử giải thích trước. | Dự đoán chỉ lá đầu có hiệu lực và tổng mana vẫn mất; tự tra công thức. |
| 10 Nguyên tố | Một lợi ích và một hệ quả có thể quan sát. | Đọc thanh, mốc đầy và trạng thái sau Quá tải; không chỉ thấy màu tăng. |
| 11 Bình và Ấn | Tình huống thật cần hồi hoặc dùng sức mạnh. | Đọc phí, lượt còn và phạm vi cả thành; qua trận sau vẫn nhận ra dấu đã dùng. |
| 12 Tự làm | Không mũi tên chọn hộ. | Hoàn tất một lượt hoặc một trận nhỏ, dùng tooltip khi gặp từ khóa lạ. |

Trong bước học có văn bản dài, cần dừng countdown. Khi người chơi đóng trợ giúp, quay lại đúng lượng thời gian còn; không chạy đồng hồ trong khi tooltip tutorial bắt họ đọc. Cơ chế khám phá công thức về sau cần manh mối và nơi thử, không đánh đồng với việc nhớ một bảng công thức dài.

## 4 Trạng thái UI cần vẽ và đặc tả riêng

| Thành phần | Các trạng thái tối thiểu cần đối chiếu |
| --- | --- |
| Lá trên tay | Nghỉ, hover, đang kéo, thiếu mana, hệ suy yếu, hệ bị khóa, đang được dùng cho chồng, bị rút khỏi tay do đã giải quyết. |
| Mục tiêu | Có thể nhận lá, đang hover, đang chứa chồng, không hợp lệ, chết, nhiều địch sát nhau. |
| Chồng | 1/2/3 lá, thứ tự rõ, công thức đủ/thiếu/tiền tố/sai, gần hết giờ, đang giải quyết, pause, mở hướng dẫn. |
| Mana | Đầy, còn ít, bằng 0, giữ cho chồng, trừ thật, hồi đầu lượt, được +1 tối đa từ Phase 1. |
| Intent | Một hit, nhiều hit, tấn công kèm trạng thái, phòng thủ, tăng sức mạnh, đòn có điều kiện, đang bị hủy hoặc đổi theo luật. |
| HP và Khiên | Nhận Khiên, chặn đủ, chặn thiếu, phá Khiên, xuyên Khiên nếu cơ chế có, hồi chạm trần, chết. |
| Buff và debuff | Mới áp, cộng lượng, gia hạn, giảm lượt, giảm lần, hết, nguồn gây chết, nhiều nguồn cùng ảnh hưởng một số. |
| Hai chồng bài | Có bài, cạn, đang xáo, rút thêm, giữ bài, đặt lên đầu/đáy, chuyển trận. |
| Bình | Dùng được, đủ HP nên không cần hồi, thiếu mana, đã dùng trong lượt theo luật, hết lượt cho cả thành. |
| Ấn | Có thể dùng, đã dùng trong thành, chưa trang bị, vượt tải tại chuẩn bị, điều kiện chưa đạt nếu có. |
| Đội quân Phase 1 | Trong trại, đã đặt, đang chọn, ô bị chiếm, 0 quân số, trong tầm, bị chặn, tan rã, sống qua trận. |
| Kết quả | Thử miễn phí/thật, thắng/thua/áp đảo, tổn thất, thưởng đã cấp, còn trận trong thành, hoàn thành thành. |

## 5 Checklist kiểm tra trên tình huống thật

- [ ] Nhìn một ảnh combat tĩnh vẫn xác định được lượt ai, mana khả dụng, intent từng địch và HP/Khiên hiện tại.
- [ ] Mở tooltip cạnh chồng đang chạy không làm mất thông tin mục tiêu hoặc âm thầm tiêu thời gian ngoài quy tắc.
- [ ] Thêm lá hợp lệ thứ hai không nạp lại 4 giây; đủ ba và sai công thức kích hoạt đúng phản hồi dự kiến.
- [ ] Hết giờ, đủ ba và sai công thức đều trừ mana/đưa bài đi đúng một lần; UI không hiện lá ma hoặc số mana trung gian như kết quả cuối.
- [ ] Pause, trợ giúp và trở về đều giữ phần thời gian còn; không lộ một lượt địch tự xử lý trong nền.
- [ ] Có thể giải thích một đòn không gây HP mất bằng Khiên, điều kiện hoặc trạng thái nhìn thấy, tương tự trường hợp Slippery của ref.
- [ ] Hai hoặc ba địch cùng có intent và nhiều trạng thái vẫn giữ các nhãn đúng chủ thể.
- [ ] Hiệu ứng tắt hoặc giảm vẫn để lại đủ số và icon để đọc kết quả.
- [ ] Sau trận đầu của thành, người chơi chỉ đúng HP còn, bình còn, Ấn còn và Quá tải đang giữ.
- [ ] Báo cáo Phase 1 ghi mất quân thật đúng; trận thử không bị trình bày như đã trừ quân thật.
- [ ] Người mới tự làm được một lượt sau tutorial mà không cần người hướng dẫn chỉ từng nút.
- [ ] Preview cho quay lại trước khi xác nhận; sau xác nhận, dữ liệu và hình kết quả khớp.
- [ ] Phần thưởng đã nhận có dấu rõ và không bị cấp lại khi mở/đóng màn.

## 6 Những thứ không chuyển nguyên từ ref

Không mang mặc định Energy 3, hồi 6 sau trận, potion miễn Energy, cấu trúc tuyến phòng, giá shop, mức Weak/Vulnerable, cách nâng bài hoặc hệ di vật sang Ashborne chỉ vì chúng xuất hiện trong video. Không bổ sung màn shop hay hệ bài mới nếu chưa thuộc phạm vi đã chọn. Giá trị cần chuyển là cách trình bày quyết định, điều kiện, thời hạn, chi phí và kết quả.

Mỹ thuật tiếp tục theo [style chung đã chọn](../../Ashborne-Style-Art-Chung.md). Bố cục tham chiếu cần dành diện tích cho hệ riêng của Ashborne, đặc biệt nguyên tố, chồng bài và Ấn. Trước khi làm tiếp, chốt hierarchy thông tin và flow thực hành; sau đó mới tinh chỉnh khung, vật liệu và VFX.
