# Phân tích UI UX tutorial và gameplay trong 15 phút đầu

Nguồn quan sát: [video Royal Gaming từ 00:00 đến 15:00](https://www.youtube.com/watch?v=NhfIsNV_Oew). [Nhật ký theo thời gian](NHAT-KY-QUAN-SAT.md) ghi các diễn biến cụ thể; [bộ ảnh](BO-ANH-DOI-CHIEU.md) dùng phóng đọc. Phạm vi và phương pháp nằm ở [trang đầu](README.md).

## 1 Cấu trúc trải nghiệm

Trong đoạn này, người chơi đi từ menu và chọn Ironclad vào một hành trình có tuyến phòng. Mỗi phòng giải quyết một nhiệm vụ: chiến đấu, đọc sự kiện, chọn nghỉ hoặc nâng cấp, mở rương, mua hàng. Các nhiệm vụ khác nhau cùng cập nhật một bộ dữ liệu trên HUD rồi quay lại bản đồ.

Vòng lớn là **đọc tuyến → chọn phòng → giải quyết nội dung → nhận hoặc chọn kết quả → cập nhật sức khỏe và bộ bài → đi tiếp**. Vòng combat là **đọc intent và trạng thái → xem tay bài và Energy → chọn thứ tự dùng bài và mục tiêu → kiểm tra kết quả → kết lượt → nhận hành động địch → rút tay mới**.

Ba lớp quyết định gắn nhau. Dùng Energy hiệu quả là quyết định trong lượt; chọn thưởng và nâng cấp là quyết định xây bộ bài; giữ HP, potion và chọn tuyến là quyết định hành trình. Bộ bài được phát triển ngay trong chuyến đi. Chưa thấy meta progression sau khi kết thúc run trong phạm vi này.

## 2 Danh mục màn và lớp giao diện

| Màn hoặc lớp | Cấu trúc quan sát | Điều người chơi cần làm |
| --- | --- | --- |
| Menu 00:00 | Logo và nhóm hành động giữa trái; tháp và bầu trời làm nền; hồ sơ trên trái. | Chọn chế độ hoặc tiện ích. |
| Chọn Ironclad 00:03 | Thông tin khởi đầu bên trái; tranh lớn bên phải; hàng chân dung dưới; quay lại và dấu xác nhận ở hai mép. | Đọc đặc tính và chọn nhân vật. |
| Bật tutorial 00:05 | Hộp giữa màn; nền tối; hai lựa chọn chữ và màu khác nhau. | Quyết định nhận hướng dẫn. |
| Bản đồ 00:15 và xuyên đoạn | Giấy sáng ở giữa; nút và đường nối; Legend phải; HUD trên. | Định vị và chọn nhánh nối tiếp. |
| Combat | Người chơi trái, địch phải; intent trên địch; HP sát chân; tay bài ở đáy. | Lập và thực hiện lượt. |
| Hướng dẫn cơ bản | Hình trái, nội dung phải, mũi điều hướng hai mép, số trang dưới. | Đọc ba nhóm luật cơ bản. |
| Nhắc theo ngữ cảnh | Tối nền, hộp ngắn, mũi tên đến đúng đối tượng, nút đóng. | Hiểu cơ chế vừa xuất hiện. |
| Tooltip | Hộp nhỏ cạnh lá, icon, intent, hàng thưởng hoặc vật phẩm. | Tra cứu mà giữ nguyên bối cảnh. |
| Loot | Danh sách phần thưởng trong bảng giữa; thao tác tiếp ở phải. | Nhận từng khoản hoặc bỏ qua. |
| Chọn bài | Ba lá tách nhau, tiêu đề trên, Skip dưới. | So sánh và lấy một lá hoặc không lấy. |
| Sự kiện | Tranh trái, chuyện và lựa chọn phải; hệ quả nằm ngay trên nút. | Chọn một hướng có hậu quả. |
| Chọn bài để sửa | Lưới nhiều bản sao; cuộn phải; chỉ dẫn nhiệm vụ dưới. | Chọn đúng lá cụ thể. |
| Preview trước và sau | Hai lá đối chiếu, mũi tên giữa; quay lại và xác nhận hai mép. | Kiểm tra thay đổi trước khi cam kết. |
| Nghỉ 05:41 và 09:53 | Nhân vật ngồi bên lửa; Rest và Smith ở trên giữa; mô tả theo lựa chọn. | Chọn hồi phục hoặc nâng bài. |
| Rương 08:07 | Rương giữa nền tối, mở ra và trình bày vật phẩm, tooltip cạnh vật phẩm. | Xem và nhận di vật. |
| Cửa hàng 12:06 | Cảnh NPC trước, sau đó mở tấm hàng lớn; bài, di vật, potion, dịch vụ có giá. | Cân nhắc chi tiêu và mua. |
| Tạm dừng 05:30 | Cụm Resume, Settings, Give Up, Save and Quit trên nền màn hiện tại bị tối. | Tạm ngắt hoặc quản lý run. |
| Cài đặt | Tab General, Graphics, Sound, Input; nội dung tập trung, quay lại trái. | Chỉnh một nhóm tùy chọn rồi về màn trước. |

Không thấy màn kết thúc run, lựa chọn boss reward, màn multiplayer, nội dung các tab Graphics/Input hay flow xác nhận Give Up trong 15 phút này.

## 3 Bố cục combat và thứ bậc thông tin

### 3.1 Ba tầng ổn định

**Trên cùng là dữ liệu hành trình.** Chân dung, HP hiện tại/tối đa, vàng, ba ô potion, loại phòng và tầng; phía phải là bản đồ, bộ bài kèm số lượng, bánh răng. Di vật xếp thành hàng dưới HUD bên trái. Thông báo lưu xuất hiện kín ở trên phải trong các lần chuyển nội dung. Timer hiện trong những ngữ cảnh như bản đồ; không chiếm tâm điểm combat.

**Giữa là tình huống.** Người chơi nằm khoảng phần tư trái, mục tiêu ở nửa phải. Mỗi địch có intent, HP và trạng thái riêng. Một địch lớn chiếm diện tích rộng; ba địch nhỏ chia ngang nhưng giữ cùng ngữ pháp. Khoảng giữa dùng cho bài đang chơi, thông báo lượt và số kết quả.

**Đáy là thao tác.** Energy có hình huy hiệu lớn ở trái; chồng rút ở góc trái dưới; tay bài xòe giữa; End Turn có số lượt ở phải; chồng bỏ ở góc phải dưới. Bộ đếm Exhaust xuất hiện riêng gần phía chồng bỏ. Người chơi không cần mở menu để đọc ngân sách hành động hoặc kết lượt.

Đây là vị trí tương đối trong khung 1920×1080, không phải phép đo hitbox. Học thứ bậc và quan hệ vị trí trước khi chốt pixel cho Ashborne.

### 3.2 Dữ liệu lặp có mục đích

HP trên HUD giữ ý nghĩa xuyên phòng. HP sát nhân vật phục vụ kiểm tra ngay một hit, lượng Khiên và trạng thái. Số Energy lớn giúp quyết định tiếp tục lượt; phí trên từng lá giúp so sánh lựa chọn. Hai vị trí cùng một dữ liệu phải đồng bộ, nhưng không nhất thiết chỉ được hiện một nơi.

### 3.3 Những gì nên luôn nhìn thấy

Intent và HP mục tiêu phải còn đọc được khi cân nhắc bài. Khi rê một lá, lá lớn cùng tooltip có thể che một phần sân; các hiệu ứng bài bay cũng cắt qua vùng giữa. Ref có bố cục rõ nhưng không loại bỏ hết che khuất. Khi chuyển sang Ashborne còn có chồng nổi trên đầu địch, cần dành chỗ riêng để chồng không phủ intent và HP.

## 4 Ngôn ngữ hình ảnh của UI

Nền combat dùng xanh rừng và đá tối, nhân vật có mảng sáng rõ; bài đỏ nâu, dải tên sáng, chữ ngà; đường bài bay cam; viền hover cyan; dấu khóa mục tiêu vàng. Bản đồ dùng giấy nâu sáng, cửa hàng dùng tấm vải xanh có họa tiết, nút có cạnh vát hoặc dạng dải cờ. Vật liệu thay đổi theo chức năng nhưng chữ, viền và cách hover vẫn có họ hàng.

Tiêu đề lớn có nét serif và sắc vàng/ngà; nội dung luật nhỏ hơn, nằm trên mảng khá đều; số Energy và damage lớn hơn chữ mô tả. Icon riêng cho Energy, HP, vàng, Khiên, bài và trạng thái giảm phụ thuộc đọc câu chữ. Từ khóa có màu nhấn và tooltip.

Màu không mang một nghĩa duy nhất: đỏ vừa là sát thương, một số bất lợi và nút thoát; xanh vừa là Block, viền tương tác hoặc một phần nội dung. Người chơi còn cần hình icon, vị trí và chữ. Không chốt mã màu hoặc tên font từ video; không lấy font của ref thay Ashborne Veil đã chọn.

Camera chủ yếu giữ một khung ngang ổn định. Nhân vật và quái chuyển tư thế, lao người hoặc phản ứng khi đánh; không phải thay góc máy liên tục để tạo lực. Những địch có hình dáng rất khác nhau vẫn giữ vị trí cụm dữ liệu có thể dự đoán. Vantom vươn đuôi cao khi đổi hành động là ví dụ chuyển tư thế tạo cảnh báo hình thể bên cạnh intent số.

## 5 Tương tác lá bài

### 5.1 Cấu tạo và trạng thái

Lá bài có phí ở góc trên trái, tên trên dải đầu, tranh ở phần trên, nhãn Attack/Skill/Power hoặc Status giữa tranh và ô luật, nội dung ở dưới. Một số giá trị và tên đổi màu khi được nâng cấp hoặc thay đổi. Dấu Enchant được gắn thêm lên lá; cấu trúc gốc vẫn nhận ra.

| Trạng thái | Dấu hiệu quan sát | Ý nghĩa UX |
| --- | --- | --- |
| Trong tay | Xòe, chồng mép, vẫn lộ phí/tên. | Dồn nhiều lựa chọn vào một vùng thao tác. |
| Rê đọc | Nâng cao và phóng lớn, viền sáng; tooltip từ khóa kèm theo. | Đọc sâu một lá mà không mở màn mới. |
| Ngắm khoảng trống | Đường ngắm xám. | Thao tác đã bắt đầu nhưng chưa có mục tiêu hợp lệ. |
| Ngắm địch | Đường đỏ, góc vàng quanh đối tượng, tên địch hiện ở cụm gần HP. | Kiểm tra người nhận trước thi triển. |
| Bài toàn thể | Nhiều địch cùng có dấu chọn, như Thunderclap khoảng 07:12. | Giải thích phạm vi bằng chính chủ thể bị ảnh hưởng. |
| Đang giải quyết | Lá lớn trên sân, động tác và số xuất hiện trên chủ thể. | Nối nguyên nhân với kết quả. |
| Sau khi dùng | Lá chuyển đi, tay bài co lại, Energy và bộ đếm cập nhật. | Đóng vòng thao tác. |
| Thiếu Energy | Khoảng 13:45 có lời nhắc cạnh người chơi. | Thao tác bị từ chối có lý do, không chỉ im lặng. |

Video cho thấy đường ngắm và các trạng thái trên; không đủ chứng minh tất cả được thực hiện bằng click, kéo hay cùng hỗ trợ cả hai. Không suy ra cách hủy, snap, vùng bắt chuột hoặc queue input.

### 5.2 Giá trị động giúp tính lượt

Strike không luôn giữ số damage gốc. Strength, Shrink và các hiệu ứng làm giá trị đang xem thay đổi. Stomp có phí giảm theo số Attack đã chơi trong lượt; màu và số phí cho thấy lá đang rẻ hơn. Dismantle có điều kiện đánh hai lần khi địch Vulnerable; các hit được thể hiện riêng.

Điều cần học là **trình bày giá trị dùng để quyết định ngay lúc này**, kèm nguồn sửa đổi. Tuy nhiên số trên một lá không luôn bằng HP thực mất: còn Block, điều kiện mục tiêu, nhiều hit và Slippery. Ref thể hiện được một số khác biệt qua tooltip và kết quả; Ashborne cần chủ động giải thích những ngoại lệ quan trọng.

### 5.3 Thứ tự dùng bài là gameplay

Setup Strike vừa đánh vừa cho Strength tạm trong lượt; dùng nó trước đòn tiếp theo tạo lợi ích khác với dùng cuối lượt. Bash áp Vulnerable để mở điều kiện cho Dismantle. Thunderclap áp lên nhiều địch; Stomp được giảm phí nhờ Attack trước đó. Những phối hợp này hình thành từ luật từng lá và trạng thái mục tiêu, không phải một hệ chồng bài đếm ngược như Ashborne.

## 6 Luật combat và vòng bài được thể hiện

Đầu lượt thường thấy Energy về 3/3 và rút tay mới. Bài có phí khác nhau, có lá 0 và lá phí X xuất hiện trong phần thưởng. Hết Energy vẫn có thể còn nhiều bài. End Turn bỏ phần tay còn lại; địch hành động; lượt mới rút và hồi Energy. Có thể kết lượt khi còn Energy, như đoạn 10:08–10:09. Chưa có bằng chứng nút tự kết lượt khi cạn tài nguyên.

Chồng rút cạn dẫn đến xáo chồng bỏ, được dạy khoảng 00:55. Các lá bay giữa vị trí chồng và tay bài giúp mô tả vòng luân chuyển. Exhaust là loại khỏi phần còn lại của combat, có bộ đếm riêng; không đồng nghĩa xóa khỏi bộ bài hành trình. Power tạo buff trong combat và cần được phân biệt với lá Attack/Skill thông thường.

Trong lựa chọn sửa bài có nhiều bản Strike/Defend riêng. Bộ bài lớn lên qua nhận thưởng và mua; số bài ở HUD cập nhật. Tay mỗi lượt là một phần của bộ bài, không phải toàn bộ tài sản bài đang có. Việc thêm bài không đảm bảo lá ấy xuất hiện ngay lượt sau.

## 7 Cách trình bày intent và trạng thái

### 7.1 Bốn lớp thời gian

| Câu hỏi | Biểu diễn |
| --- | --- |
| Địch sắp làm gì | Intent phía trên, có icon, số và tooltip. |
| Chủ thể hiện đang có gì | HP, Block, buff/debuff và các bộ đếm sát chủ thể. |
| Vừa xảy ra gì | Số nổi, chữ trạng thái, phản ứng hình thể, hiệu ứng. |
| Ai có quyền hành động | Banner lượt, tay bài, Energy và End Turn. |

Intent có thể ghép Attack với Block hoặc thêm trạng thái. Đòn nhiều hit dùng dạng lượng × số lần, như Mawler hoặc Vantom. Tooltip bổ sung câu giải thích. Một số intent chỉ cho biết buff/debuff; không nên tự bịa thêm thông số nếu chữ chưa tiết lộ.

### 7.2 Danh mục cơ chế và cách đọc

| Cơ chế | Điều nhìn thấy hoặc đọc được | Hệ quả thiết kế |
| --- | --- | --- |
| Block | Defend cấp Khiên; huy hiệu xanh và số sát HP; chặn có phản hồi; phần dư mất đầu lượt theo tutorial. | Tách HP và Khiên, làm rõ thời hạn. |
| Strength | Icon kiếm và số; hiệu ứng trên người; damage lá đổi. | Thay đổi chỉ số phải phản ánh ở hành động liên quan. |
| Strength tạm | Setup Strike cấp trong lượt, hết có chữ báo. | Thời hạn không chỉ nằm trong lần đọc đầu tiên. |
| Vulnerable | Icon đỏ và thời hạn; tooltip nêu nhận thêm 50% damage từ Attack. | Phải phân biệt thời hạn với số tầng cường độ. |
| Weak | Tooltip nêu Attack gây ít hơn 25%; Uppercut thể hiện cùng Vulnerable. | Một lá có thể tạo hai cơ chế với hai tooltip riêng. |
| Shrink | Người chơi bị thu nhỏ; tooltip nêu giảm 30% Attack khi Beetle còn sống; hạ nguồn gây thì hết. | Hình thể giúp nhận ra, chữ giải thích chính xác luật. |
| Slippery của Inklet | Lần mất HP tiếp theo chỉ mất 1, rồi có chữ hết hiệu lực. | Số damage bất ngờ cần có trạng thái giải thích được. |
| Slippery của Vantom | Tooltip có số lần mất HP còn bị giới hạn ở 1; icon có bộ đếm; về sau hết và đòn gây damage lớn trở lại. | Đếm số lần, không thể thay bằng một số lượt. |
| Plating | Gorget cho 4 đầu combat; cuối lượt tạo Block; giảm 1 tại đầu lượt theo tooltip; có thông báo hết. | Tách nguồn là di vật với trạng thái và kết quả Block. |
| Territorial | Byrdonis có tooltip tăng Strength ở cuối lượt của nó, số intent tăng qua các lượt. | Quái tự tăng sức mạnh tạo áp lực thời gian mà không cần đồng hồ thật. |
| Artifact | Cube Construct có khả năng chặn một debuff; Thunderclap gây hit nhưng làm Artifact hết. | Tách phần sát thương và phần trạng thái trong cùng một lá. |
| Slimed | Quái thêm các lá Status; được trình bày lớn; sau rút có thể dùng để rút bài và Exhaust. | Cho thấy thay đổi bộ bài bằng chính lá bài. |
| Wound | Vantom thêm ba lá khoảng 14:17; về sau Wound có trên tay và tooltip Unplayable. | Tác hại có thể là chiếm lượt rút, không chỉ trừ HP. |
| Enchant Sown | Có dấu và dòng bổ sung; lần đầu dùng lá mỗi combat được thêm Energy theo biểu tượng; thấy Energy hồi trong combat. | Nội dung gắn thêm phải đi cùng lá ở lưới, preview và tay bài. |
| Địch chết | Tư thế gục hoặc tan, chữ/số cuối, cụm dữ liệu hoạt động rời đi. | Không để xác chết tiếp tục giống mục tiêu hợp lệ. |

Ảnh cần phóng đọc: [03:28](images/03-28.jpg), [04:25](images/04-25.jpg), [08:14](images/08-14.jpg), [11:18](images/11-18.jpg), [13:21](images/13-21.jpg), [14:05](images/14-05.jpg). Với tên/chi tiết không nằm rõ trong ảnh này, tra thêm bảng hình cùng đoạn.

### 7.3 Một trạng thái phải có vòng đời

Mẫu đầy đủ là **nguồn gây → người nhận → tác dụng → lượng → thời hạn hoặc số lần → điều kiện kết thúc**. Ref thường dùng lá hoặc tooltip cho nguyên nhân, đường ngắm cho người nhận, chữ nổi cho thời điểm áp dụng, icon cho phần tồn tại và thông báo khi hết.

Không dùng animation làm nguồn thông tin duy nhất. Nếu người chơi nhìn sang tay bài đúng lúc chữ nổi biến mất, họ vẫn cần tìm được trạng thái dưới HP. Đồng thời không coi mọi số cạnh icon là cùng đơn vị: Slippery đếm lần, Vulnerable đếm lượt, Strength là lượng tăng, Plating có luật kích hoạt riêng.

## 8 Các chuỗi nguyên nhân và kết quả đáng học

**Phòng thủ dư và thiếu ở trận đầu.** Ba Defend làm Energy cạn và Block tăng đến 15 trước intent 12; đòn bị chặn, HP giữ; đầu lượt sau phần dư mất. Lượt sau có 5 Block trước đòn 6, HP giảm 1. Hai tình huống cùng UI làm rõ hấp thụ, phần vượt và hết hạn.

**Debuff không chỉ là icon.** Bash gây damage rồi áp Vulnerable; icon tồn tại dưới HP. Dismantle đánh hai hit nếu điều kiện đúng. Trong đoạn 10:41–10:43, phối hợp này hạ mục tiêu bằng nhiều con số, làm quan hệ điều kiện và hiệu quả có thể kiểm tra.

**Tấn công mạnh nhưng chỉ mất 1 HP.** Khoảng 04:33 và nhiều lượt đầu Vantom, số HP mất rất nhỏ vì Slippery. Tooltip và bộ đếm là căn cứ giải thích, tránh người chơi nghĩ damage tính sai. Tới khoảng 14:50, trạng thái hết; sau đó đòn Dismantle làm mất lượng lớn hơn. Đây là mẫu đặc biệt quan trọng cho kháng, miễn nhiễm, Khiên và cơ chế boss của Ashborne.

**Di vật được xác nhận qua trận sau.** Sau nhận Gorget, icon nằm ở dải trên. Combat tiếp có hiệu ứng di vật trên người, trạng thái Plating dưới HP và Block được tạo khi kết lượt. Không chỉ có màn chúc mừng nhận đồ rồi thôi.

**Potion dùng khi Energy bằng 0.** Khoảng 10:48, Block Potion tạo 12 Block khi không còn Energy. Khoảng 14:55, Fire Potion được chọn mục tiêu và gây 20. Không được suy luật này sang bình hồi Ashborne vốn có phí và giới hạn riêng.

## 9 Tutorial thực tế

| Lần xuất hiện | Nội dung | Cách chỉ điểm |
| --- | --- | --- |
| 00:05 | Hỏi bật hướng dẫn. | Modal tách khỏi màn nhân vật. |
| 00:17 | Chọn phòng để đi. | Mũi tên đỏ tới nút đầu. |
| 00:24–00:36 | Ba trang dùng bài/Energy/lượt, Block, intent. | Hình minh họa, từ khóa màu, mũi tên trong hình, số trang. |
| 00:55 | Hết chồng rút thì xáo chồng bỏ. | Hai mũi tên trỏ vào hai chồng thật. |
| 02:48 | Power tạo buff kéo dài trong một combat. | Làm nổi lá Power ở màn thưởng. |
| 03:47 | Potion dùng trong combat và giữ qua hành trình. | Chỉ ô potion vừa nhận trên HUD. |
| 05:42 | Điểm nghỉ chỉ chọn một phương án rồi phải đi tiếp. | Hộp trên chính màn nghỉ. |
| 08:09 | Di vật có bonus xuyên run và nguồn tìm. | Chỉ di vật vừa lộ trong rương. |

Có ít nhất ba tầng trợ giúp: ba trang nền tảng, nhắc lần đầu theo ngữ cảnh và tooltip tự tra. Người đã biết có thể tiếp tục sau khi đóng; người mới được giải thích đúng vật thể.

**Nhận định:** đây là cách chia luật tốt, nhưng các trang đầu cho đọc và bấm tiếp; chưa thấy game kiểm tra người chơi thực hiện đúng rồi mới qua. Người quay cũng không đại diện người mới. Trận đầu vẫn dùng dư Block; các trận sau vẫn bỏ qua cơ hội tối ưu hoặc chịu nhiều damage. Không dùng video làm bằng chứng tutorial đã dạy thành công một lần là đủ.

Nếu áp cho Ashborne, nên dạy đọc intent trước khi yêu cầu chọn cách thủ, cho tự làm một lượt, rồi mới giới thiệu chồng bài. Khi học chồng, cần khoảng dừng đọc rõ ràng; không để người chơi phải đọc luật mới trong lúc cửa sổ 4 giây đang chạy.

## 10 Phần thưởng và phát triển bộ bài

Loot tách vàng, potion, di vật và quyền thêm bài thành từng hàng. Khoản được nhận rời khỏi danh sách; HUD hoặc số lượng bài cập nhật; có thể còn hàng chưa nhận sau khi đóng chọn bài. Đến khoảng 12:03 vẫn còn Radiant Tincture trong Loot và người quay bỏ qua để đi tiếp. Quan sát này không tự chứng minh vì sao người quay bỏ lại.

Chọn bài luôn dùng ba lá ngang nhau và một Skip. Hover cho đọc sâu từng lá, có thể tạo nhiều tooltip. Cùng một mẫu phục vụ phần thưởng có cơ chế đơn giản lẫn lá phí X, Power, điều kiện hoặc đánh đổi HP. Không bắt người chơi nhận thêm bài chỉ vì thắng trận.

Lá chọn xong có động tác rời màn; số bộ bài tăng. Nâng cấp và Enchant thì dùng lưới chọn một bản cụ thể, preview trước/sau rồi xác nhận. Khoảng 05:47 người quay xem Dismantle, quay lại, xem Inflame và xác nhận. Khoảng 13:00–13:06 lại xem nhiều ứng viên rồi mới nâng Bludgeon. Quay lại trong preview thực sự hỗ trợ so sánh, không chỉ là nút trang trí.

## 11 Sự kiện

Byrdonis Nest cho hai hướng: tăng Max HP hoặc nhận lá trứng. Hover hướng nhận trứng cho xem lá và giải thích không thể chơi. Người quay chọn tăng 7 Max HP; HUD thành 87/87 và có phản hồi hồi phục.

Sapphire Seed cho hồi HP kèm nâng bài hoặc Enchant Sown. Hover có tooltip từ khóa; chọn Enchant chuyển sang lưới, chọn Inflame, so sánh rồi xác nhận; sau đó quay về sự kiện với lá kết quả và nút tiếp. Câu chuyện, chọn hướng, chọn lá và xác nhận là các bước riêng có một nhiệm vụ chính mỗi bước.

Điểm có thể dùng cho Ashborne là ghi hệ quả trên lựa chọn trước khi bấm. Phần lore không nên buộc người chơi tự đoán chi phí hoặc phần thưởng cơ học.

## 12 Bản đồ và nhịp hành trình

Nút có icon theo loại, đường nét đứt thể hiện nhánh, các nút đã đi được khoanh và vị trí hiện tại có dấu đỏ. Legend nằm phải. Bản đồ cuộn lên khi đi cao; đích lớn nằm phía trên. Có các công cụ vẽ/đánh dấu nhỏ ở dưới trái trong hình, nhưng chưa thấy người quay sử dụng nên không mô tả thêm hành vi.

Đoạn mở đầu đi từ một địch sang nhiều địch và sự kiện, rồi mới đến nâng cấp, di vật, elite, cửa hàng. Combat lặp đủ để củng cố, màn ngoài combat cho khoảng dừng đọc và chọn. Trận Mawler ngắn; Byrdonis dài hơn và HP người chơi giảm rõ; điểm nghỉ sau đó tạo lựa chọn có nhu cầu thật. Vantom xuất hiện muộn, thêm hạn chế HP mất và Wound vào những luật đã biết.

Đây là nhịp của run được quay. Không có đủ căn cứ coi thứ tự phòng hoặc tutorial là kịch bản cố định của mọi run, hay kết luận một đường đi là tối ưu.

## 13 Nghỉ và nâng cấp

Màn nghỉ ít phần tử: người ngồi cạnh lửa, hai lựa chọn có minh họa lớn, mô tả hậu quả theo hover. Rest khoảng 09:53 ghi hồi 30% Max HP và con số thực 26; sau chọn HP 37→63, khói phủ cảnh rồi quay lại. Smith mở lưới và preview. Lần nghỉ đầu nâng Inflame từ 2 lên 3 Strength; lần sau nâng Bludgeon từ 32 lên 42 damage trong preview đã có di vật.

Điều đáng học là đưa lượng thực nhận cạnh phần trăm và cho thấy lợi ích trước khi chốt. Với Ashborne, màn nghỉ và hồi phục phải theo luật chiến dịch riêng, tránh vô tình biến thành hồi đầy tự động sau từng trận.

## 14 Cửa hàng

Người chơi gặp NPC trong cảnh trước khi xem bảng hàng. Tấm vải trưng bày mở gần đầy màn; trên là năm lá theo bộ nhân vật, dưới có hai lá khác cùng di vật, potion và dịch vụ. HUD vàng vẫn nhìn thấy. Giá đặt sát món, dùng icon đồng tiền riêng với phí Energy trên góc lá.

Ảnh [12:08](images/12-08.jpg) cho thấy Dismantle 75, Anger giảm giá 25, Infernal Blade 73, True Grit 48, Feel No Pain 72; Dark Shackles 87 và Master of Strategy 180. Ba di vật giá 267, 323, 252; giá 323 đỏ khi chỉ có 305 vàng. Ba potion giá 49, 78, 72; dịch vụ xóa bài 75. Đây là giá trong video, không dùng làm mức cân bằng cho game mình.

Anger có nhãn phần trăm và giá xanh, món đắt hơn ngân sách có giá đỏ. Hover di vật mở tooltip tên và luật; có thể xếp tooltip phụ cho từ khóa. Bàn tay NPC lớn trỏ theo vùng hàng tạo phản hồi gắn với cảnh, nhưng cũng chiếm diện tích đáng kể.

Hover dịch vụ xóa bài giải thích chi phí sẽ tăng ở những lần dùng sau trong run. Người quay chỉ đọc, không thực hiện xóa nên chưa quan sát được lưới chọn/xác nhận dịch vụ. Mua Dismantle khoảng 12:50 làm món biến khỏi chỗ bán, bộ bài 19→20, vàng cuối 305→230. Vàng có các giá trị trung gian khi đang đổi, nên chỉ đối chiếu số sau khi phản hồi hoàn tất.

Potion trên HUD có menu Drink/Throw và Discard; ở cửa hàng thấy Drink của Energy Potion bị mờ, còn trong combat có thể dùng. Tính khả dụng cần được diễn đạt ngay tại hành động, không chỉ đổi màu món hàng.

## 15 Tạm dừng và cài đặt

Menu tạm dừng giữ màn hiện tại phía sau bị tối, nên thoát menu không mất định hướng. Resume và Settings dùng cùng họ nút; Give Up khác màu, Save and Quit có tên rõ hậu quả. Không thấy bấm hai mục cuối nên chưa xác nhận cách lưu hoặc hộp cảnh báo.

General hiển thị ngôn ngữ, Screenshake, Fast Mode, hiện timer, số bài trên tay, xác nhận bằng giữ, bỏ logo, giới hạn FPS khi ở nền, dữ liệu gameplay và hiệu ứng chữ. Đây là các lựa chọn nhìn thấy, không phải khuyến nghị bật/tắt. Sound có Master, BGM, SFX, Ambience và Mute in Background. Người quay tăng Master khoảng 50→80 rồi vào combat chỉnh về 70. Các slider có số phần trăm giúp biết giá trị, tab đang chọn có viền rõ.

## 16 Các điểm yếu và giới hạn cần giữ trong thiết kế mới

| Vấn đề thấy hoặc cần kiểm chứng | Ảnh hưởng | Hướng kiểm tra cho Ashborne |
| --- | --- | --- |
| Chữ Player Turn và Enemy Turn có lúc chồng trong chuyển cảnh đầu. | Quyền hành động có thể mơ hồ. | Chỉ một trạng thái lượt chủ đạo; input và banner đồng bộ. |
| Bài bay sáng và tooltip che một phần sân. | Khó đọc intent hoặc số trong thao tác nhanh. | Giữ dữ liệu chiến thuật cao hơn VFX; thử nhiều mục tiêu và tooltip dài. |
| Tutorial chủ yếu đọc. | Bấm qua không đồng nghĩa hiểu. | Có nhiệm vụ thực hành và một lượt tự làm. |
| Một số intent chỉ là icon khái quát. | Khó dự tính tác hại chính xác nếu chưa tra. | Với đòn có thể gây thua, làm rõ lượng, số hit và điều kiện đã biết. |
| Dùng dư Block và bỏ lựa chọn hữu ích vẫn được phép. | Người chơi có tự do nhưng tutorial chưa sửa hiểu lầm. | Gợi ý lần đầu phù hợp, không tự chơi thay. |
| Bộ bài và trạng thái dày lên. | Người mới phải nhớ nhiều nguồn sửa damage. | Giá trị động, giải thích nguồn, đơn vị bộ đếm rõ. |
| Wound và Slippery xuất hiện trên cùng một trận. | Chỉ số damage có thể làm người chơi hiểu sai hiệu quả. | Nêu ngoại lệ trên mục tiêu và lý do bài không dùng được. |
| Màn nghỉ, shop và màn chọn bài đều có quay lại/tiếp khác ngữ cảnh. | Dễ hiểu sai phạm vi hoàn tác. | Ghi rõ quay lại để xem, hủy thay đổi hay rời phòng. |

Không lấy việc chưa thấy lỗi trong bản quay làm bằng chứng hỗ trợ responsive, bàn phím, controller hoặc tiếp cận. Các phần đó cần kiểm trực tiếp khi hoàn thiện.
