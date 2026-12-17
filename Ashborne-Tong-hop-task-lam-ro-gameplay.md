# Ashborne — Tổng hợp task làm rõ gameplay

Tài liệu ghi lại các quyết định và câu hỏi còn mở từ lúc ghép đạo quân đến khi chiếm xong một thành. Phạm vi của task là luật gameplay chính. Công thức, chỉ số, chi phí và thông số cân bằng sẽ được thiết kế sau. Đã ghi nhận các quyết định qua năm nhóm vấn đề. Cơ chế nạp lại Thủy Tổ khi Quá tải và cách xử lý tiến trình, phần thưởng, tổn thất sau khi thua sẽ quyết định sau playtest. Những câu hỏi và phần đặc tả còn mở nằm trong từng mục. Luật đã được đồng bộ vào [GDD/FDD](Ashborne-GDD-va-FDD.md), [hệ quân](Ashborne-Chung-toc-va-Binh-chung.md) và [concept thẻ](Ashborne-Concept-The-Combat.md). Core Combat System và bản quyết định gameplay ngắn đã được gộp vào các tài liệu này, bản gốc lưu trong `.backups`.

## 1. Phase 1 — Tạo quân, xếp đội hình và công thành

### Đã chốt — cập nhật 01/12/2026

**Phạm vi mở đầu đã chốt — 01/12/2026:** bắt đầu chỉ với Nhân tộc, ba binh chủng Khiên, Giáo, Cung. Kiếm và Pháp mở sau. Bán cự nhân là chủng giới thiệu thêm đầu tiên, Cự nhân núi sau đó; mốc và điều kiện mở cụ thể thiết kế khi đến giai đoạn tương ứng. Các chủng khác để tiến trình sau.

- Tạo, thử và lưu đạo quân tại trại; khi công thành chọn lực lượng đã có và xếp đội hình. Quân và công thức được giữ qua các cuộc công thành, thương vong ghi vào quân số thực tế.
- ATK là mức sát thương chung của chủng tộc/đơn vị, dùng cho cả ma pháp và vật lý. Phase 1 giữ bốn chỉ số HP, ATK, DEF, SPD; không tách công phép, công vật lý hoặc kháng theo loại sát thương. Tạm thời khóa ghép để nâng bậc chủng tộc. Bước ghép lá Binh chủng để nâng bậc đã bỏ theo quyết định 24/11 và tiếp tục không dùng. Ghép Chủng tộc + Binh chủng để tạo quân và dung hợp là các cơ chế riêng, không bị đồng nhất với ghép nâng bậc.
- Tương thích ngoài sở trường vẫn tạo quân được, đổi hiệu quả và chi phí. Bộ số thử có đủ 60 chủng × 5 binh chủng = 300 tổ hợp, chưa phải bộ số gameplay đã duyệt.
- Dung hợp giữ một chỉ số đặc trưng của lá gốc, đóng góp các phần khác theo quy ước chung. Hệ số trong bộ cân bằng hiện là đề xuất.
- Đã duyệt thêm 11 bản xem trước và lưu vào dự án; tổng 60 mã tộc / 63 trang phác. Duyệt art không tự mở toàn bộ vào gameplay.
- Đối chiếu luật và thứ tự ưu tiên với [quyết định gameplay](Ashborne-Quyet-dinh-gameplay-da-chot-2026-11-24.md) và [phân tích Phase 1](Ashborne-Phase-1-Phan-tich-xep-quan-cong-thanh-2026-11-25.md). Các mục Phase 2 trở đi dưới đây còn ghi lịch sử; dùng quyết định gameplay khi có khác biệt.

### Phương án triển khai tối thiểu đã chốt — 01/12/2026

Người dùng xác nhận: “ok chốt như này nhá”. Phạm vi chốt là phương án sáu mục đã trình bày: mở đầu Nhân tộc với Khiên/Giáo/Cung, dùng bộ số khởi điểm đã nêu, tạo và bổ sung quân tại trại, Vàng tuyển/bổ sung và Lương khi xuất quân, dung hợp hai thành phần giữ vai trò/chỉ số gốc, nối kết quả và lưu tiến trình, hoàn thành vòng Nhân tộc trước khi mở rộng. Đây là duyệt thiết kế và bộ số làm nền thử; chưa xác nhận cân bằng qua giao tranh hoặc cho phép tự thay code đang hoạt động. Các hệ số chi tiết ngoài phần đã trình bày tiếp tục là cấu hình thử.

#### A. Nội dung khởi đầu

- Bắt đầu chỉ với Nhân tộc; có ba vai trò Khiên, Giáo, Cung. Cấp sẵn đạo quân mẫu của ba vai trò để học xếp quân trước, rồi mới hướng dẫn tuyển thêm/bổ sung. Kiếm và Pháp có thể mở sau khi nắm lớp nền; không yêu cầu thêm chủng mới để có binh chủng mới.
- Bán cự nhân là chủng giới thiệu thêm đầu tiên để thấy khác biệt về sức bền và tốc độ. Cự nhân núi giới thiệu sau để làm rõ lựa chọn quân nặng. Thứ tự giới thiệu đã chốt; không mở cả hai từ đầu và chưa ấn định mốc mở khóa cụ thể.
- Quân thủ thành có thể dùng cùng dữ liệu Nhân tộc và các binh chủng này. Không cần tạo một danh sách chủng địch mới hoặc sản xuất toàn bộ 60 chủng để hoàn thành vòng đầu.

#### B. Dữ liệu và chi phí dùng làm nền thử

Đã chốt dùng bộ số hiện có của ba tổ hợp sau làm nền thử; cần kiểm chứng cân bằng chiến trường khi triển khai. SPD là hành động/giây; chỉ số chiến đấu trên một quân, giá tuyển bằng vàng trên một quân.

| Nhân tộc + | HP | ATK | DEF | SPD | Vàng/quân | Lương/8 quân/lần triển khai |
| --- | --- | --- | --- | --- | --- | --- |
| Khiên | 16.20 | 1.94 | 3.60 | 0.85 | 2 | 1 |
| Giáo | 12.00 | 3.08 | 2.00 | 0.95 | 2 | 2 |
| Cung | 7.80 | 3.31 | 0.70 | 0.80 | 3 | 2 |

Lấy từ bộ sinh hiện hành và đối chiếu độc lập công thức. ATK dùng chung, không thêm nội tại để thể hiện ma pháp/vật lý. Sở trường Nhân tộc Giáo/Khiên giữ theo dữ liệu hiện có; Cung ngoài sở trường vẫn tuyển được. Bán cự nhân/Cự nhân giữ hồ sơ nền hiện có khi đến lượt thử, không ép cân bằng bằng cùng chỉ số với người.

#### C. Tạo và bổ sung quân tại trại

Một luồng duy nhất: chọn chủng đã mở → chọn binh chủng → chọn số quân → xem chỉ số, giá và lương → xác nhận. Tạo hồ sơ đạo quân có ID, chủng, binh chủng, công thức và quân số. Công thức không có quân chưa được triển khai. Trùng chủng/binh chủng có thể tuyển thành đạo quân độc lập, không nhân bản một đạo quân khi đặt lên nhiều ô.

Vàng trả khi tuyển hoặc bổ sung quân thiếu. Lương trả một lần lúc xác nhận xuất quân thật, tính theo nhóm 8 quân của từng đạo quân; không thu trong mô phỏng, không thu lại giữa trận hoặc mỗi lần phát báo cáo, chưa thêm bảo trì theo thời gian. Giao dịch không đủ tài nguyên không thay đổi quân hay tiền. Giữ đường trợ giúp một lần tại trại như prototype; nếu không còn cách phục hồi thì kết thúc hành trình rõ ràng, không cho trợ giúp vô hạn để farm. Ngân sách khởi đầu và thu nhập cần kiểm tra với vòng trận đã chọn trước khi chốt chi phí chiến dịch.

#### D. Dung hợp cơ bản

Chỉ cho thiết kế hồ sơ bằng hai thành phần gốc trong bản đầu. Lá dưới cùng quyết định binh chủng, tầm đánh, hành vi và chỉ số giữ: Khiên giữ DEF, các binh chủng khác giữ ATK. Giữ công thức đề xuất hiện có: trọng số gốc:phụ = 2:1, thưởng phối hợp 3% khi khác vai trò, các chỉ số không giữ giới hạn 80–120% gốc; giá hồ sơ dung hợp dùng công thức hiện có. Không dung hợp kết quả lần nữa hoặc lặp cùng một thành phần để nhân thưởng.

Ví dụ đã kiểm tra: Nhân tộc Khiên làm gốc + Nhân tộc Cung cho HP 13.80, ATK 2.33, DEF 3.60, SPD 0.86; giá tuyển 3 vàng/quân và lương 2/8 quân. Vẫn là vai trò Khiên, không tự nhận khả năng bắn cung. Dung hợp tạo công thức sản xuất; tuyển theo công thức mới trả chi phí, không tự cộng quân số, tiêu hoặc biến đổi quân đã sở hữu. Chưa cần chuyển đổi đạo quân cũ, quân hai chuyên môn hoặc công thức theo từng loài.

#### E. Kết quả, lưu tiến trình và thông tin người chơi

Giữ mô phỏng vị trí hiện có. Chuyển bộ quân được chọn sang dữ liệu chủng × binh chủng và kiểm tra lại; không làm lại bàn, di chuyển hoặc công cổng chỉ để nối dữ liệu. Giữ buff áp đảo +1 mana tối đa suốt Phase 2 theo luật đã chốt; ngưỡng từng thành tiếp tục là số thử đến khi có kết quả đội hình mới.

Kết quả phải hiển thị thắng/thua, quân còn/mất theo đạo quân, thời lượng và buff. Ghi thương vong đúng một lần; thắng chuyển Phase 2, thua/rút lui về trại theo luật hiện hành. Mở rộng lưu hiện có để giữ chủng đã mở, công thức, từng đạo quân, tài nguyên và đội hình; tải lại không hồi quân hoặc thu phí lần nữa. UI tối thiểu hiện tên chủng/binh chủng, 4 chỉ số, quân số, chi phí và tầm/vai trò dễ hiểu. Dùng đồ họa đại diện đọc rõ phe và trạng thái; chưa cần bộ chuyển động riêng cho mọi chủng.

#### F. Thứ tự làm và điều kiện nghiệm thu

Dữ liệu quân → tạo/tuyển/bổ sung tại trại → dung hợp cơ bản → nối mô phỏng và kết quả/lưu → kiểm chứng vòng chơi. Cần chạy ca thông thường, đổi riêng đội hình, thiếu tài nguyên, hết quân, thắng thường, thắng áp đảo, thua/rút lui, mô phỏng không mất quân, tải lại và đổi tốc độ phát. Chỉ tăng số chủng sau khi vòng Nhân tộc hoạt động kín.

Kiểm tra tính toán ngày 01/12/2026: đối chiếu độc lập 15 hồ sơ của Nhân tộc, Bán cự nhân và Cự nhân; kiểm tra 60 cặp dung hợp có thứ tự trong từng chủng, chỉ số giữ và giới hạn đóng góp; tất cả đạt. Script chạy qua stdin, không tạo file tạm. Đây là kiểm tra công thức và ràng buộc, chưa mô phỏng thắng/thua hoặc chứng minh kinh tế chiến dịch cân bằng.

Để sau: mở toàn bộ 60 chủng/300 tổ hợp; nội tại riêng từng loài; ghép nâng bậc; quân hai chuyên môn; cây nâng cấp; nhiều loại mục tiêu công thành; trinh sát sâu; bản đồ/tuyến tuyển đầy đủ; sprite/animation riêng cho toàn bộ chủng và hoàn thiện mọi hồ sơ lore. Các phần hoãn và cấu hình thử không tự cho phép thay code đang chạy.

#### G. Các điểm về chủng tộc để xử lý khi mở rộng

Vòng mở đầu chỉ dùng Nhân tộc nên không còn quyết định về chủng mới chặn việc đặc tả/triển khai phần này. Khi mở thêm chủng cần xác định mốc/điều kiện mở khóa, kiểm chứng sức mạnh–chi phí–quân số và độ đọc/kích thước trong sân. Quy tắc dung hợp giữa hai chủng khác nhau chưa được đặc tả rõ; cần quyết định trước khi mở tổ hợp đó. Đề xuất giới hạn bản đầu ở dung hợp cùng chủng, chưa coi giới hạn này là quyết định mới đã được người dùng chốt. Các điểm mở rộng không yêu cầu thêm nội tại, loại sát thương hoặc chỉ số mới ngay bây giờ.

## 2. Phase 2 — Chơi và chồng bài PvE

### Đã chốt

- **Nền theo lượt kiểu Slay the Spire.** Xem tay bài và ý đồ của địch, chọn lá hoặc combo, trả mana, dùng Khiên để đỡ đòn và kết thúc lượt. Trận tiếp diễn đến khi tướng hết HP hoặc tất cả địch trong trận bị hạ.
- **Cửa sổ chồng ngắn chỉ có ở Phase 2.** Khi kéo lá đầu tiên vào vùng kích hoạt, lá giữ ở đó trong một khoảng ngắn để người chơi có thể kéo thêm lá. Nếu hết thời gian và chỉ có một lá, lá đó tự thi triển công dụng riêng.
- **Tuyệt kỹ có công thức cụ thể.** Chồng khớp công thức tạo Tuyệt kỹ tương ứng. Danh sách và điều kiện từng công thức sẽ thiết kế sau.
- **Chồng sai công thức thi triển thành chuỗi.** Mỗi lá vũ khí giữ hoạt ảnh và hiệu ứng. Lá đặt trước xảy ra trước. Ví dụ, Đánh thường VK1 → Đánh thường VK2 thì thi triển VK1 rồi VK2. Đảo thứ tự đặt thì thi triển VK2 rồi VK1. Lá Nguyên tố trong chuỗi có quy tắc kích hoạt riêng ở mục 3.
- **Chuyển mục tiêu giữa chuỗi.** Nếu đòn trước hạ địch đang bị nhắm, đòn sau chuyển sang địch còn sống kế tiếp. Năng lực đặc biệt của địch có thể thay đổi cách xử lý.

### Để đặc tả sau

- Thời lượng cửa sổ, giới hạn số lá, chi phí mana, thao tác hủy chồng, xử lý khi một phần chồng khớp công thức và cách chọn mục tiêu với đòn diện rộng.
- Loại lá nào được tham gia từng công thức hoặc nhận hiệu ứng gắn Nguyên tố. Tên, nhóm và công dụng thẻ Vũ khí dùng danh mục concept khi đặc tả bộ bài.

Quyết định về thao tác và thứ tự xử lý đã được ghi vào [GDD §04](Ashborne-GDD-va-FDD.md#04-fdd-giao-tranh-pve). Nền gameplay tham chiếu nằm trong [Slay the Spire 2 Core Gameplay](Slay-the-Spire-2-Core-Gameplay.md).

## 3. Nguyên tố — Kích hoạt, Tiết Chế và Quá tải

### Đã chốt

- **Bản sắc và lá bài lấy từ concept.** Lửa gây sát thương và lan truyền (Tàn Lửa, Than Truyền). Nước hồi HP (Mạch Nguồn, Mạch Ngầm). Gió điều chỉnh chồng rút và chuyển lá sang lượt sau (Hơi Gió, Gió Hồi). Đất tạo và giữ Khiên (Vỏ Đá, Nền Đá). Bảng công dụng của tám lá đã được đưa vào GDD Markdown.
- **Chồng sai công thức có lá Nguyên tố.** Kích hoạt lá Nguyên tố ngay đầu chuỗi, rồi hiệu ứng đi cùng các chiêu sau đó. Thứ tự tương đối giữa các chiêu vũ khí giữ nguyên. Ví dụ, đặt VK1 → Tàn Lửa → VK2 thì xử lý kích hoạt Tàn Lửa → thi triển VK1 → thi triển VK2.
- **Tiết Chế chỉ khi thanh chưa đầy.** Hai cặp đối nghịch là Lửa ↔ Nước và Gió ↔ Đất. Gắn hệ đối nghịch vào đòn có thể giảm thanh trước khi nó đầy.
- **Thanh đầy lúc nào, Quá tải lúc đó**, kể cả giữa lượt. Quá tải duy trì đến hết cuộc công thành và đi theo người chơi qua các trận trong cùng thành. Nếu thanh đầy khi hạ một quái cuối lượt và trong thành vẫn còn quái phải hạ, Quá tải có hiệu lực ngay. Nếu thanh đầy đúng lúc hạ quái cuối cùng và hoàn tất công thành, người chơi không chịu hậu quả Quá tải.

### Để đặc tả sau

- Số lần hiệu ứng Nguyên tố áp lên các chiêu trong chuỗi và cách xử lý nhiều lá Nguyên tố trong cùng chồng.
- Ngưỡng và tốc độ tích lũy, lượng Tiết Chế, thời hạn và cường độ theo phẩm, vai trò của Nguyên tố trong công thức Tuyệt kỹ.
- Hậu quả cụ thể của Quá tải và tương tác với thẻ Nguyên tố, thẻ Vũ khí và Thủy Tổ.

GDD §04–05 và các mục liên quan đã ghi luật xử lý hiện hành. Bảng lá và luật Quá tải đã được đồng bộ với concept. [GDD §05](Ashborne-GDD-va-FDD.md#05-fdd-nguyên-tố) · [Concept thẻ Nguyên tố](Ashborne-Concept-The-Combat.md#thẻ-nguyên-tố)

## 4. Thủy Tổ

Tài liệu hiện có mô tả bộ 54 ấn, gồm bốn chất ứng với bốn hệ và hai Joker. Người chơi mang tối đa ba ấn trong khu vực riêng của Phase 2. Concept dùng ♠ Gió, ♥ Lửa, ♦ Nước và ♣ Đất. Các quyết định sử dụng và kết hợp ấn được ghi bên dưới.

### Đã chốt

- **Giới hạn theo cả cuộc công thành.** Mỗi lá Thủy Tổ dùng một lần trong toàn bộ Phase 2 của một lần công thành. Dù thành có bao nhiêu quái hay trận nhỏ, lá đã dùng sẽ bị vô hiệu cho phần còn lại của cuộc công thành. Khả năng nạp lại khi Quá tải đang được cân nhắc ở phần dưới.
- **Nguồn điểm riêng.** Kích hoạt Thủy Tổ cần một loại điểm riêng, độc lập với điểm dùng bài thường. Lượng điểm, chi phí và quy tắc hồi điểm sẽ thiết kế sau.
- **Hướng kết hợp.** Ưu tiên combo poker. Nếu khi triển khai hệ thống có quá nhiều luật, phương án dự phòng là kết hợp theo nguyên tố, số lá tham gia quyết định bội số sức mạnh. Các tổ hợp, số lá và công thức cụ thể sẽ thiết kế sau.
- **Đổi bộ ấn sau khi chiếm thành.** Bộ Thủy Tổ đã chọn được giữ suốt cuộc công thành. Chỉ sau khi chiếm được thành, người chơi mới có thể mang bộ mới vào. Ấn vừa thu phục trong thành chỉ có thể được đưa vào bộ mới sau mốc này.

### Chờ playtest

- Khả năng nạp lại sức mạnh của Thủy Tổ khi người chơi đang Quá tải để dùng lại lá đã vô hiệu sẽ quyết định sau khi thử nghiệm cơ chế. Điều kiện, số lần nạp và quan hệ với nguồn điểm riêng còn để mở.

[GDD §06](Ashborne-GDD-va-FDD.md#06-fdd-bộ-bài-và-thủy-tổ) · [Concept Thủy Tổ](Ashborne-Concept-The-Combat.md#thủy-tổ)

## 5. Tiến trình trong thành

### Đã chốt

- **Số boss trong một thành.** Phase 2 có tối đa ba boss, gồm một boss chính và 0–2 boss phụ. Các cấu hình là chỉ có boss chính, một boss phụ cùng boss chính, hoặc hai boss phụ cùng boss chính. Boss phụ nằm trước boss chính.
- **Quái đi kèm.** Mỗi boss có thể xuất hiện một mình hoặc đi cùng quái phụ. Quái phụ đi kèm được tính riêng với số boss.
- **Một thanh HP xuyên suốt Phase 2.** Tướng dùng chung một thanh HP đến khi hạ hết boss trong thành. HP còn lại được giữ khi chuyển trận. Hồi phục sau khi hạ boss phụ thuộc vào hướng chơi và các hiệu ứng hồi phục người chơi có. Luật này buộc người chơi xây dựng cách đánh cho cả cuộc công thành.
- **Cân bằng.** Số lượng, sức mạnh quái phụ và độ khó của từng cấu hình sẽ thiết kế sau.

### Độ khó và phạm vi chơi lại đã chốt

Người chơi chọn một trong ba mốc độ khó. Các tên dưới đây dùng để mô tả phạm vi chơi lại. “Step-by-step” là cách gọi tạm của mốc chơi lại theo phase.

| Mốc | Khi thua |
| --- | --- |
| Theo phase (tạm gọi Step-by-step) | Thua ở phase nào thì chơi lại từ đầu phase đó. Thua Phase 1 thì làm lại Phase 1. Thua tại bất kỳ trận boss nào trong Phase 2 thì chơi lại toàn bộ Phase 2. |
| Theo thành | Thua ở bất kỳ giai đoạn nào trong cuộc công thành thì chơi lại cả thành đó, bắt đầu từ Phase 1. |
| Khắc nghiệt | Thua ở đâu cũng bắt đầu lại toàn bộ hành trình, theo định hướng người dùng liên hệ với Dead Cells. |

**Chủ động rút lui.** Ở mọi chế độ, rút lui khiến lần công thành tiếp theo bắt đầu lại cả thành đó từ Phase 1.

Quái có sẵn bộ kỹ năng. Định hướng điều chỉnh theo độ khó là mở dần các kỹ năng trong bộ đó, làm đa dạng bộ chiêu quái được sử dụng. Kỹ năng mở ở mỗi mốc và phần cân bằng sẽ thiết kế sau.

### Còn mở

1. **Chuyển trạng thái giữa các trận.** Chốt Khiên, bộ bài, mana và các hiệu ứng khác được giữ hoặc đặt lại khi chuyển trận. HP được giữ xuyên trận, hồi phục phụ thuộc hướng chơi theo quyết định ở trên. Luật Quá tải xuyên trận đã chốt ở mục 3, thời điểm được đổi bộ ấn đã chốt ở mục 4. Màn Thành Kính Lạnh dùng cùng luật HP, Quá tải và Thủy Tổ đã chốt.
2. **Khôi phục trạng thái khi chơi lại.** Cách khôi phục HP, bộ bài, trạng thái ấn và tài nguyên tại mốc chơi lại sẽ đặc tả sau.

### Chờ playtest

- **Tiến trình, phần thưởng và tổn thất sau khi thua.** Chưa chốt phần nào được giữ hoặc mất sau thất bại. Đang cân nhắc cách xử lý khác nhau giữa thua sát nút và thua cách biệt. Tiêu chí phân biệt và hậu quả cụ thể sẽ quyết định sau playtest. Phạm vi chơi lại theo ba mốc độ khó vẫn theo bảng đã chốt ở trên.

[GDD §02](Ashborne-GDD-va-FDD.md#02-chiến-dịch-và-tiến-trình) · [Màn tham chiếu Thành Kính Lạnh](Ashborne-GDD-va-FDD.md#màn-tham-chiếu-thành-kính-lạnh)
