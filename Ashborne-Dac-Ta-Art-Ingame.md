# Ashborne — Đặc tả sản xuất art ingame

**Phiên bản 1.0 · 18/11/2026 · Chuẩn hình ảnh: approved-scene-v2.png · Font: Ashborne Veil v0.3**

## 01. Mục tiêu và cách dùng

Tài liệu dùng để giao việc, tạo asset, ghép cảnh và nghiệm thu art trong game. Mục tiêu là tái hiện **ngôn ngữ tạo hình, độ hoàn thiện và khả năng đọc** của ảnh chuẩn ở kích thước chơi thực tế.

Đọc cùng [Style art chung và quyết định đã chốt](Ashborne-Style-Art-Chung.md). Khi tài liệu mỹ thuật, ảnh hoặc demo cũ khác hướng, ảnh chuẩn và lựa chọn font hiện hành được ưu tiên về style. Luật, dữ liệu và flow chơi theo [GDD/FDD](Ashborne-GDD-va-FDD.md) và [UI/UX hiện hành](Ashborne-UI-UX.md).

**Phân biệt ba loại thông tin:**

- **Đã chốt:** ảnh chuẩn áp dụng cho toàn game; font Ashborne Veil v0.3 với nét mềm, hơi ma mị và nhấn–nhả nhẹ.
- **Đặc tả triển khai:** các quy tắc dưới đây chuyển đặc điểm của ref thành yêu cầu sản xuất có thể kiểm tra.
- **Thông số hướng dẫn:** tỷ lệ khung hình, màu lấy mẫu và số mảng gợi ý giúp dựng bản đầu. Chúng không thay thế việc đối chiếu trực tiếp với ảnh, cũng không tự chốt engine, độ phân giải đích hay thông số animation.

Một ảnh ref không cung cấp đủ thiết kế của mọi mặt nhân vật, chuyển động hoặc UI. Những phần mở rộng phải giữ cùng ngôn ngữ thị giác và được kiểm tra bằng bản dựng trong cảnh. Tài liệu là chuẩn kiểm soát chất lượng; kết quả vẫn cần vòng dựng–so sánh–sửa, không chỉ một câu prompt.

## 02. Ảnh chuẩn

![Ảnh chuẩn art ingame](art/style-reference/approved-scene-v2.png)

- File trong dự án: [approved-scene-v2.png](art/style-reference/approved-scene-v2.png).
- Nguồn người dùng: `/home/vinhdt/Desktop/DataHDD/card_game/art-direction/approved-scene-v2.png`.
- Kích thước ảnh: **1672 × 941 px**, gần tỷ lệ 16:9.
- Bản trong dự án là bản sao nguyên vẹn, giữ để đối chiếu; không dùng làm file làm việc để vẽ đè.

Ảnh chuẩn là một tranh đã ghép hoàn chỉnh. Không coi phần hình nhìn thấy của người/quái là sprite đã sẵn sàng rig hoặc phần nền là background sạch đã có đủ dữ liệu bị che.

## 03. Công thức thị giác cần giữ

> Fantasy 2D vẽ tay theo mảng khối lớn; đường bao rõ và hữu cơ; vật liệu được diễn tả bằng các mặt màu; nền lạnh trầm có chiều sâu không khí; chủ thể có điểm nhấn ấm; chi tiết vừa đủ để đọc khi chơi.

### Các trụ cột bắt buộc

1. **Đọc khối trước chi tiết:** nhận được người, quái, tư thế và phần cơ thể chính trước khi thấy vết nứt hay trang trí.
2. **Tô theo mặt màu:** sáng–trung–tối chia thành các mảng có hình; không làm toàn bộ thể tích bằng tô loang mịn.
3. **Biên có chủ đích:** cạnh chủ thể quan trọng rõ hơn; vật xa và không khí mềm, ít tương phản hơn.
4. **Một hệ ánh sáng:** các lớp đứng chung không gian, có cùng logic sáng–tối và bóng tiếp xúc.
5. **Phân cấp màu:** chủ thể, nền, hiệu ứng và UI có vai trò riêng, không cùng tranh mức sáng và bão hòa.
6. **Cùng chất vẽ giữa các nhóm asset:** nhân vật, tranh thẻ, icon và vật liệu UI không trông như lấy từ những bộ game khác nhau.
7. **Đánh giá ở trong cảnh:** một asset đẹp trên nền trống chưa đủ điều kiện đạt.

Chất ma mị nằm ở khoảng tối, lớp sương, kiến trúc cổ và nhịp chữ mềm. Không mặc định thêm glow tím, hoa văn hoặc hạt bụi vào mọi thành phần.

## 04. Bóc tách ref thành quyết định tạo hình

| Chi tiết trong ref | Cách tạo ra cảm giác đó | Yêu cầu sản xuất |
| --- | --- | --- |
| Chiến binh nhỏ nhưng vẫn đọc rõ. | Mũ, giáp vai, kiếm, chân và khăn tạo các khối nhận diện; vàng ấm tách khỏi nền. | Giữ silhouette và các điểm nhận diện ở kích thước chơi; không phụ thuộc chi tiết trên mặt. |
| Sư tử lớn có sức nặng. | Đầu thấp, chân trước bám rộng, thân nối khối rõ; bàn chân tiếp xúc sàn. | Giải phẫu cách điệu phải có cấu trúc chịu lực; contact và bóng làm chủ thể đứng vững. |
| Bờm phong phú nhưng gọn. | Tách thành cụm lớn có lớp chồng và đổi sắc vàng. | Vẽ cụm lông, không phủ sợi nhỏ đều khắp bờm. |
| Giáp đọc ra kim loại. | Mặt vàng sáng, mặt vàng sẫm, cạnh sáng được chọn lọc. | Diễn tả vật liệu qua mặt khối; không dùng phản chiếu bóng gương để thay thế tạo hình. |
| Đá có bề mặt mà không bị bẩn. | Mặt gãy và khe tối lớn, ít vết nứt phụ. | Texture đi theo khối và tỷ lệ; không rải noise hoặc vết xước đồng đều. |
| Phế tích sâu. | Nhiều lớp cột, tượng, vòm; càng xa càng ít sắc độ và hòa vào xanh sương. | Tách lớp xa–giữa–gần cả về hình, tương phản và màu không khí. |
| Sàn dẫn mắt vào cảnh. | Phiến gần lớn, phiến xa nhỏ; đứt quãng và bất quy tắc. | Giữ phối cảnh, tránh lặp pattern phẳng hoặc vết chia đá đồng cỡ. |
| Sân có chỗ thở. | Khoảng giữa hai bên và vùng sàn dưới không đầy chi tiết nổi. | Dự trù vùng đánh, bài, VFX, HP và tooltip ngay từ bản dựng khối. |

## 05. Ngữ pháp hình khối và đường nét

### 5.1. Dựng hình

- Bắt đầu bằng bóng dáng và 3–5 khối chính làm bài tập dựng hình: đầu, ngực, thân/chậu, cụm chi, vật nhận diện. Đây là cách tổ chức, không phải giới hạn số bộ phận.
- Khối giáp và đá có mặt cắt; đường bao sinh vật có nhịp lồi–lõm, chỗ căng/chỗ thu để tránh cảm giác mô hình ghép đa giác.
- Ưu tiên hình lớn, rồi hình vừa, cuối cùng mới thêm chi tiết nhỏ. Mỗi cấp phải phục vụ cấp trước.
- Giữ bất đối xứng tự nhiên ở bờm, vết vỡ, vải, trang trí; những phần cần đồng dạng để nhận diện vẫn phải nhất quán.
- Không làm mọi góc thành mũi nhọn. Ref có cả góc gãy của vật liệu và đường cong ở cơ thể, bàn chân, khăn, đuôi.

### 5.2. Đường bao

Tách hình bằng màu và sắc độ là chính. Chỉ dùng nét/khe tối nơi có tiếp giáp, chồng lớp hoặc cần nhấn cấu trúc. Không viền đen dày, đều quanh mọi chi tiết.

Mép mảng được phép hơi tự nhiên nhưng phải sạch khi thu nhỏ. Không cố tạo cảm giác vẽ tay bằng cách làm viền rung, răng cưa hoặc nhòe toàn bộ hình.

### 5.3. Kiểm tra silhouette

Khi đưa chủ thể về một màu, vẫn phải nhận được hướng quay, thế đứng, vũ khí chính và bộ phận đặc trưng. Tách tay khỏi thân, vũ khí khỏi đầu và chân trước khỏi chân sau ở những chỗ cần đọc hành động. Các khe quá nhỏ mất khi thu ảnh là dấu hiệu phải sửa hình lớn.

## 06. Cách tô và kiểm soát chi tiết

### 6.1. Trình tự tô chuẩn

1. Khóa hình và nhóm màu nền của từng vật liệu.
2. Đặt vùng sáng, vùng trung gian và bóng lớn theo hướng khối.
3. Thêm mặt chuyển ở nơi cần mô tả thể tích hoặc lớp chồng.
4. Chọn một số cạnh/điểm bắt sáng quan trọng.
5. Thêm chi tiết nhận diện; bỏ chi tiết không còn giá trị ở kích thước chơi.
6. Ghép vào cảnh và cân lại cạnh, màu, độ sáng.

**Gợi ý cho bản dựng đầu:** mỗi vật liệu bắt đầu với khoảng 3–5 nhóm sắc độ; tăng khi cần nhưng không để các sắc độ vụn phá mảng lớn. Không coi con số này là số màu cứng trong file.

### 6.2. Cạnh cứng và cạnh mềm

| Vị trí | Xử lý cạnh |
| --- | --- |
| Silhouette chủ thể, lưỡi kiếm, mép giáp. | Rõ và gọn, ưu tiên đọc hình. |
| Mặt giáp, cụm bờm, mặt đá. | Biên mảng rõ, đổi sắc có tiết chế. |
| Chuyển thể tích da/thịt/vải. | Có thể mềm hơn nhưng vẫn giữ khối chính. |
| Bóng tiếp xúc. | Đậm/rõ ở điểm chạm, dịu ra ngoài khi phù hợp. |
| Sương, cảnh xa và ánh sáng môi trường. | Mềm, giảm chi tiết và hòa màu. |

### 6.3. Phân bổ độ chi tiết

Chi tiết tập trung quanh mặt, mắt, đầu vũ khí, dấu nhận diện và nơi cần báo hành động. Phần thân lớn, mặt sàn dưới UI và vật xa phải có khoảng nghỉ. Không dùng cùng mật độ nét/texture cho nhân vật chính, nền gần và nền xa.

## 07. Palette và sáng–tối

### 7.1. Quan hệ màu

Trong cảnh chuẩn, nền xanh đen/xanh lam lục giữ không gian lạnh; vàng đất và hổ phách kéo chủ thể ra trước; đỏ khăn là điểm nhấn nhỏ; xám đá và ngà nối các nhóm vật liệu.

Điều phải giữ khi đổi biome là **quan hệ vai trò và thứ bậc**, không phải bắt mọi cảnh thành xanh và mọi quái thành vàng. Các màu nguyên tố, phe, vùng và độ hiếm vẫn phải tuân theo dữ liệu game.

### 7.2. Màu lấy mẫu để dựng bản đầu

Các màu dưới đây là trung vị RGB của vùng nhỏ 7×7 px quanh điểm mẫu trong ảnh chuẩn. Tọa độ chuẩn hóa tính từ góc trên trái. Chúng là ví dụ mặt màu cụ thể, không phải palette đầy đủ hay mã bắt buộc cho mọi asset.

| Vai trò / điểm mẫu | Màu | Tọa độ x, y |
| --- | --- | --- |
| Khoảng tối tiền cảnh. | `#0B1019` | 0.470, 0.910 |
| Mặt phiến sàn xanh. | `#142037` | 0.390, 0.740 |
| Mặt đá ở vùng cột. | `#113045` | 0.090, 0.210 |
| Không khí xanh ở xa. | `#136680` | 0.470, 0.240 |
| Mảng vàng bờm. | `#BA7D30` | 0.680, 0.230 |
| Mảng nâu sẫm trong bờm. | `#824E21` | 0.790, 0.310 |
| Mặt thân/chi sáng của sư tử. | `#A58C66` | 0.840, 0.470 |
| Đỏ khăn chiến binh. | `#783629` | 0.139, 0.437 |
| Mặt sáng của kiếm. | `#ECE0CE` | 0.096, 0.380 |

### 7.3. Yêu cầu sáng–tối

- Khi xem ảnh xám, hai bên giao tranh vẫn tách khỏi nền ở các vùng nhận diện chính.
- Các vùng tối phải còn phân lớp. Không phủ một lớp tối toàn màn làm mất chân, vật liệu và mặt sàn.
- Điểm sáng mạnh nằm có chọn lọc ở lưỡi kiếm, cạnh giáp, mắt hoặc nguồn hiệu ứng; không biến mọi cạnh thành viền sáng.
- Vật xa có dải tương phản hẹp hơn chủ thể. Giữ khác biệt giữa lớp sương xa sáng hơn và tiền cảnh tối hơn.
- Cân sáng ở cấp toàn cảnh trước khi tăng sáng riêng từng asset; tránh ai cũng được tăng sáng tới mức không còn thứ bậc.

## 08. Ánh sáng, bóng và tiếp xúc mặt đất

Ref gợi ánh sáng rộng từ phía trên, có các mặt bắt sáng ấm trên chủ thể trong môi trường lạnh. Đây là logic để dựng cảnh chuẩn; cảnh khác có thể có nguồn sáng khác nhưng các lớp phải thống nhất với nhau.

### Ánh sáng trên asset

- Tô sáng theo hướng mặt khối, không tạo một mảng sáng ngẫu nhiên ở giữa mọi vật.
- Nhận diện rõ màu vật liệu gốc, bóng và ảnh hưởng môi trường; không làm vùng bóng chỉ là cùng màu nhân với đen.
- Nếu dùng asset tô sẵn sáng–tối, thiết lập vật liệu/render để ánh sáng runtime không tô thêm một hệ bóng trái hướng.
- Xem bản ghép với cấu hình màu thực tế trước khi kết luận màu file nguồn đã đạt.

### Bóng tiếp xúc

Chân, móng và vật chạm sàn cần đọc ra điểm tì. Bóng nằm dưới hình, không đi theo một vị trí cố định khi chân đã nhấc lên. Khi tách sprite, giữ bóng thành lớp riêng nếu cần điều khiển theo hành động; không mang nguyên một mảng sàn hình chữ nhật theo sprite.

**Chưa đạt nếu:** nhân vật như dán lên nền, bàn chân nổi, bóng không theo hướng sáng hoặc phần cắt alpha để lại viền khác màu.

## 09. Bố cục, camera và sân chiến đấu

### 9.1. Tính chất camera

Camera nhìn ngang chếch vào sàn, thấy mặt đứng công trình và mặt phẳng đất có chiều sâu. Không chuyển thành góc nhìn isometric mạnh hoặc góc từ trên xuống cho sân combat khi đang tái hiện cảnh chuẩn. Các thành phần cùng sân phải dùng cùng mặt đất và logic phối cảnh.

### 9.2. Tỷ lệ tham chiếu trong ảnh

Các khoảng sau ước lượng theo đường bao nhìn thấy, dùng để dựng lại bản chuẩn đầu tiên, không phải lưới bắt buộc của mọi trận:

| Vùng | Phạm vi tương đối |
| --- | --- |
| Chiến binh và kiếm. | Khoảng x 7–22%, y 32–66%. |
| Sư tử gồm thân, bờm, chi và đuôi. | Khoảng x 54–99%, y 16–66%. |
| Vùng chân tiếp xúc. | Quanh y 63–66%, có chênh theo độ sâu từng bàn chân. |
| Khoảng giữa hai bên. | Giữ thoáng ở khu vực tương tác; dùng được cho di chuyển, đòn đánh và hiệu ứng. |
| Sàn dưới. | Mảng phiến lớn, tương phản tiết chế; có thể bị UI che khi ghép gameplay. |

Không suy ra điểm tụ, đường chân trời chính xác hoặc tỷ lệ mét từ những khoảng này. Không bắt mọi quái có kích thước như boss trong ref.

### 9.3. Ghép HUD từ sớm

Ảnh ref không có HUD. Dùng vùng che và các cụm UI hiện hành ngay từ bước dựng bố cục để kiểm tra đầu, vũ khí, chân, intent và HP còn đọc được. Màn hình cần giữ chất tranh khi đã có tay bài, chồng dự tính, Thủy Tổ và hiệu ứng; không chỉ đẹp khi tắt UI.

Với tỷ lệ màn khác, quyết định vùng được mở rộng hoặc crop bằng bản layout tương ứng. Không kéo giãn ngang/dọc nhân vật để lấp khung; không tự cắt mất chân, đuôi hay vùng báo đòn quan trọng.

## 10. Đặc tả vật liệu

| Vật liệu | Cách dựng theo ref | Dấu hiệu lệch style |
| --- | --- | --- |
| Đá/kiến trúc. | Mặt phẳng lớn, mép vỡ bất quy tắc, khe tối chọn lọc, phản sắc lạnh. | Noise dày, nứt đều khắp mặt, mọi cạnh sáng như kim loại. |
| Kim loại vàng/đồng. | Mặt sáng ấm, mặt sẫm nâu, vài cạnh sáng và cụm hình giáp rõ. | Chrome bóng gương, highlight trắng dài phủ mọi mép, xước tả thực dày. |
| Thép/lưỡi kiếm. | Mảng dài sạch, mặt sáng ngà và mặt tối rõ, đầu/lưỡi đọc tốt. | Loang phản chiếu phức tạp làm mất hình lưỡi hoặc răng cưa ở kích thước chơi. |
| Lông/bờm. | Cụm lớn xếp lớp có hướng, chỗ sáng–tối khác nhau, silhouette có nhịp. | Từng sợi lông li ti, khối bông mờ hoặc cụm hình lặp đều như răng cưa. |
| Da/cơ thể sinh vật. | Thể tích rõ ở vai, chi, mặt; chuyển mảng mềm hơn giáp. | Cơ bắp tả thực quá mức, bóng nhựa hoặc vùng sáng xóa hết màu da. |
| Vải/khăn. | Nếp lớn theo hướng kéo và trọng lực; mảng màu chủ đạo sạch. | Nếp vụn phủ kín, texture sợi nổi mạnh, vải không liên hệ tư thế. |
| Giấy, kính, băng hoặc chất khác. | Mở rộng cùng mức cách điệu: khối lớn, ít điểm nhận diện, sắc độ có chủ đích. | Mỗi chất mới đổi hẳn sang phong cách ảnh thật/3D. |

Hàng vật liệu chưa xuất hiện rõ trong ref là **quy tắc mở rộng**; cần một mẫu ghép cảnh để xác nhận trước khi dùng hàng loạt.

## 11. Nhân vật, quái và các trạng thái

### 11.1. Hồ sơ thiết kế tối thiểu

- Silhouette, tỷ lệ và hình màu hoàn chỉnh ở góc nhìn dùng trong game.
- Dấu nhận diện: hình đầu, vũ khí, giáp/trang phục, cơ thể và palette.
- Bảng vật liệu, mặt sáng/tối và nơi được phép thêm chi tiết.
- Phần cơ thể/trang phục bị che được dựng đủ cho phạm vi chuyển động dự kiến.
- Mẫu cùng chủ thể ở sprite, chân dung và tranh thẻ để kiểm tra nhận diện.

Không tự đổi tóc, số chi, kiểu giáp, hướng vũ khí, dấu nhận diện hoặc màu chính giữa các frame/asset.

### 11.2. Trạng thái cần thể hiện

Tối thiểu phải kiểm tra tư thế chờ, chuẩn bị hành động, tấn công, chịu đòn, phòng thủ, chết/hạ gục; bổ sung trạng thái theo luật từng chủ thể. Số frame, FPS và thời gian từng pha theo đặc tả animation sau khi xác định cách dựng, không đoán từ ảnh tĩnh.

| Trạng thái | Yêu cầu hình ảnh |
| --- | --- |
| Chờ. | Giữ trọng lượng và nhận diện; chuyển động nhỏ không làm silhouette thay đổi thất thường. |
| Chuẩn bị tấn công. | Thay đổi tư thế đủ để nhận ra hướng và bộ phận sẽ ra đòn. |
| Ra đòn. | Chuyển khối, điểm tì và vũ khí liên tục; không chỉ dịch cả sprite qua lại. |
| Chịu đòn. | Phản ứng rõ nhưng vẫn nhận ra nhân vật; hit flash không xóa hình quá lâu. |
| Phòng thủ. | Tư thế và hiệu ứng cấp Khiên rõ; lượng/hiệu lực đọc qua UI. |
| Buff/debuff. | Phản hồi áp dụng gắn với chủ thể; dấu tĩnh giữ sau VFX; đổi hình thể chỉ khi có ý nghĩa cơ chế. |
| Chết/hạ gục. | Phân biệt trạng thái không còn chiến đấu; tránh nhầm với đang chờ hoặc còn là mục tiêu hợp lệ. |

### 11.3. Tách lớp và animation

Chọn rig 2D hay frame-by-frame theo yêu cầu chuyển động; ảnh chuẩn không quyết định công nghệ. Với rig, chia phần tại chỗ khớp tự nhiên, vẽ bù vùng bị che, đặt lớp trước/sau và giới hạn biến dạng. Với frame-by-frame, giữ cấu trúc, thể tích và mật độ chi tiết ổn định.

Đối với quái nhiều lớp như bờm, đầu, giáp và chân: phần chồng phải đủ che khe khi xoay; tránh lộ hình khớp tròn hoặc đường cắt. Chi tiết tỉ mỉ đứng yên trong khi khối cơ thể biến dạng là dấu hiệu cần sửa rig hoặc tách lại.

## 12. Môi trường và nền sạch

### Bộ lớp khuyến nghị cho một cảnh

| Nhóm lớp | Nội dung | Yêu cầu |
| --- | --- | --- |
| Xa nhất. | Nền trời/không gian màu. | Chuyển sắc hoặc mảng lớn nhẹ, không có chi tiết giành điểm nhìn. |
| Cảnh xa. | Vòm, tượng, cột xa. | Silhouette đơn giản, hòa màu không khí. |
| Trung cảnh. | Cột, nền phế tích, đổ nát. | Đủ cấu trúc để tạo chiều sâu, thấp hơn chủ thể về độ nổi. |
| Sàn. | Phiến đá và vệt chia mặt đất. | Phối cảnh đúng, có mặt sạch để nhân vật di chuyển. |
| Vật che gần. | Đá/cột tiền cảnh nếu cần. | Không che dữ liệu hoặc bộ phận phải đọc khi chơi. |
| Không khí. | Sương và các lớp ánh sáng phụ. | Tách được cường độ; không che mọi lớp bằng một màn mờ. |
| Bóng/tiếp xúc. | Bóng chủ thể và tương tác mặt đất. | Đi cùng vị trí và hành động, không dính cứng vào nền. |

Đây là nhóm chức năng; có thể gộp/tách theo pipeline. Chỉ dùng parallax khi các lớp có đủ hình vẽ để lộ mép và chuyển động mà không tạo khoảng trống.

### Những vùng bắt buộc phải vẽ bù

Nền sau người/quái; sàn dưới chân/bóng; phần sau vật tiền cảnh; phần công trình có thể lộ khi đổi khung hoặc parallax. Không cắt người/quái khỏi ảnh rồi coi các lỗ còn lại là background hoàn chỉnh.

Tắt toàn bộ chủ thể và VFX để kiểm tra nền sạch. Sau đó bật lại từng lớp để kiểm tra tương phản và điểm tiếp xúc.

## 13. Thẻ bài, icon, UI và bản đồ

Ảnh chuẩn không mô tả trực tiếp các lớp này. Những yêu cầu sau chuyển cùng chất tạo hình sang các vai trò khác; bố cục chi tiết phải theo tài liệu UI của game.

| Nhóm | Yêu cầu sản xuất | Cách kiểm tra |
| --- | --- | --- |
| Tranh thẻ. | Cùng mô hình nhân vật/vật liệu/palette với sprite; một chủ điểm hình rõ, nền tranh tiết chế. | Xem trong tay bài và ở chế độ phóng lớn, không chỉ xem bản tranh full. |
| Khung thẻ. | Vật liệu cách điệu, trang trí có nhịp; vùng tên, phí và luật rõ. | Đủ chỗ cho tên dài, dấu Việt, icon và trạng thái chọn. |
| Icon tài nguyên/trạng thái. | Một hình nhận diện mạnh, ít mặt màu, silhouette riêng. | Đọc được ở kích thước nhỏ nhất dự kiến và khi đứng cạnh icon khác. |
| HUD và panel. | Màu nền yên, cạnh tiết chế, ưu tiên nội dung. | Ghép lên cả vùng nền sáng và tối; đọc được HP/mana/intent khi có hiệu ứng. |
| Nút. | Chất liệu cùng hệ, có các trạng thái tương tác khác nhau. | Đọc được nhãn và phân biệt thường/rê/chọn/khóa mà không dựa riêng màu. |
| Tooltip. | Nền phẳng đủ để đọc, phần nhấn có thứ bậc, dấu không bị cắt. | Kiểm tra nội dung dài và nhiều tooltip; không che mất mục tiêu cần so sánh. |
| Bản đồ. | Địa hình, công trình và biểu tượng dùng chung cách chia mảng/màu. | Loại nút, vị trí, tuyến và tiến độ vẫn rõ ở mức zoom chơi. |
| Màn menu/sự kiện/thưởng. | Cùng chất tranh, vật liệu UI và font, bố cục theo một nhiệm vụ chính. | Không có cảm giác chuyển sang một game khác khi ra khỏi combat. |

Không dùng ảnh pixel, icon glossy, khung 3D tả thực hoặc bản đồ hatching dày chỉ vì từng món đẹp riêng. Chất liệu mới cần được diễn tả bằng cùng độ đơn giản của ref.

## 14. Font và trình bày chữ

Font đã chốt: **Ashborne Veil v0.3**. Dùng đúng bộ file, không thay bằng bản Forge, Veil v0.2 hoặc Alegreya gốc.

- [Italic](art/fonts/ashborne-veil-v03/AshborneVeil-Italic.ttf): tiêu đề lớn, tên vùng/tên thẻ khi có đủ không gian, nội dung giàu không khí.
- [Medium](art/fonts/ashborne-veil-v03/AshborneVeil-Medium.ttf): nút, nhãn, chỉ số, phần cần nhấn.
- [Regular](art/fonts/ashborne-veil-v03/AshborneVeil-Regular.ttf): mô tả, luật, hội thoại và tooltip.
- [Mẫu chữ](art/fonts/ashborne-veil-v03/Ashborne-Veil-preview.png), [nguồn và giấy phép](art/fonts/ashborne-veil-v03/SOURCE.txt).

Giữ nét mềm và nhấn–nhả nhẹ. Không giả đậm/giả nghiêng, làm góc chữ cứng lại hoặc thêm viền dày, dập nổi, glow để tạo cảm giác fantasy. Chừa khoảng cho dấu và kiểm tra cả chữ hoa/chữ thường. Nội dung cơ chế vẫn phải dễ đọc, không nghiêng toàn bộ UI.

Thử chữ ở kích thước hiển thị thực tế, qua đường xuất/font atlas thật của engine. Kiểm tra số HP/mana và dấu tiếng Việt sau khi scale; font nhìn tốt trong ảnh mẫu không thay thế bước này. Giữ giấy phép khi đóng gói.

## 15. VFX và lớp phản hồi

VFX dùng các hình chính rõ hướng, nhịp lớn–nhỏ có chủ đích và màu cơ chế nhất quán. Đòn chém có đường đi; Khiên có chủ thể nhận; hồi phục có vị trí phát sinh. Những hạt nhỏ chỉ hỗ trợ hình chính.

- Chỗ phát sáng mạnh ngắn và tập trung; không phủ glow dài lên toàn màn.
- Sau hit, vẫn đọc được silhouette, HP, intent và mục tiêu.
- Hiệu ứng nguyên tố theo màu/biểu tượng trong dữ liệu game; không áp palette cảnh chuẩn lên mọi hệ.
- Hiệu lực còn tồn tại có icon/số/dấu tĩnh; có cách đọc lúc nhận và lúc hết.
- Tách VFX khỏi sprite và khỏi lớp dữ liệu nếu cần điều khiển độc lập. Kiểm tra cộng sáng/alpha trong game, tránh màu render khác file nguồn.
- Ở hành động lặp nhiều lần, VFX không được liên tục chiếm toàn bộ điểm nhìn hoặc xóa chất tranh.

## 16. Yêu cầu file nguồn, xuất ảnh và bàn giao

### 16.1. Hồ sơ mỗi asset

Mỗi asset cần có: mã/tên, nhóm sử dụng, phiên bản, kích thước nguồn, kích thước dự kiến hiển thị, pivot/điểm tiếp xúc nếu có, lớp trước/sau, mô tả vật liệu, trạng thái và những phần còn chờ hoàn thiện. Ghi rõ file nào là nguồn, file nào là bản xuất và ảnh nào là minh họa.

### 16.2. File nguồn

- Giữ file làm việc có lớp hoặc cấu trúc tương đương để sửa hình, palette, vùng bị che và tách chuyển động.
- Giữ riêng ref, bản làm việc và bản xuất. Không ghi đè ref được duyệt.
- Với nhân vật/quái, giữ layer hoặc frame nhất quán về tên, thứ tự và nhận diện.
- Một ảnh tổng hợp đẹp nhưng không thể tách/sửa chưa đủ là bộ asset hoàn chỉnh.

### 16.3. Độ phân giải và scale

Chọn kích thước nguồn từ kích thước lớn nhất cần hiển thị, camera và mức zoom, không chỉ từ tên thiết bị. Có thể lấy nguồn khoảng 2× kích thước đích làm phương án dựng đầu nếu phù hợp bộ nhớ; phải xác minh bằng bản render thật. Không mặc định mọi asset đều 4K và không phóng ảnh nhỏ để coi là tăng chất lượng.

Giữ tỷ lệ nội tại và mật độ chi tiết giữa các asset đứng cạnh nhau. Lọc ảnh/scale phải giữ cạnh gọn, không nhòe hoặc sinh viền. Kích thước atlas, nén texture và cấu hình import được xác định theo engine/nền tảng sau khi có mẫu kiểm chứng.

### 16.4. Alpha và màu

- Sprite/icon/VFX cần trong suốt: xuất định dạng có alpha phù hợp, thông thường PNG RGBA ở bước bàn giao; không còn nền trắng/đen cũ ở rìa.
- Dùng không gian màu thống nhất, ưu tiên sRGB cho ảnh màu và kiểm tra đường import thực tế.
- Thống nhất alpha thẳng/nhân trước theo pipeline render; không trộn lẫn khiến xuất hiện viền tối/sáng.
- Kiểm tra rìa sprite trên cả nền sáng và tối.
- Tách bóng, sương, glow khi các lớp đó cần điều khiển độc lập.

### 16.5. Frame và rig

Giữ canvas, pivot và vị trí chân nhất quán giữa các frame. Nếu trim hoặc đóng atlas làm thay đổi khung, phải có metadata để đặt lại đúng vị trí. Chừa khoảng cho kiếm, đuôi, bờm và tư thế mở rộng; không để animation chạm mép hoặc bị cắt bất ngờ.

## 17. Quy trình sản xuất để đạt chất lượng ref

| Bước | Việc làm | Điều kiện qua bước |
| --- | --- | --- |
| 1. Khóa brief. | Xác định loại asset, vai trò, góc nhìn, vùng hiển thị và các điểm nhận diện. | Không còn mâu thuẫn với gameplay hoặc thiết kế chủ thể. |
| 2. Dựng khối. | Silhouette, tỷ lệ, tư thế, phối cảnh và vùng UI sẽ che. | Đọc đúng chủ thể/hành động khi thu nhỏ. |
| 3. Dựng màu lớn. | Palette và sáng–tối theo cảnh ghép. | Tách chủ thể khỏi nền; cùng hệ ánh sáng. |
| 4. Hoàn thiện vật liệu. | Thêm mặt chuyển, điểm nhấn, chi tiết cần thiết. | Đọc vật liệu mà không tăng texture quá ref. |
| 5. Chuẩn bị asset. | Nền sạch, lớp, vùng vẽ bù, rig/frame, alpha và metadata. | Đủ cho chuyển động và không phát sinh khe cắt. |
| 6. Ghép trong game/bản dựng đúng kích thước. | Dùng camera, UI, cấu hình màu và hiệu ứng thật. | Chất lượng và độ đọc giữ được khi chơi. |
| 7. Đối chiếu và sửa. | So với ref theo từng nhóm tiêu chí bên dưới. | Không còn lỗi cốt lõi về khối, màu, chất vẽ, tiếp xúc và khả năng đọc. |
| 8. Đóng gói. | Nguồn, bản xuất, preview và thông tin phiên bản. | Có thể dùng lại, sửa và truy ngược nguồn. |

Trước khi sản xuất hàng loạt, dựng **một mẫu cảnh chuẩn** gồm người chơi, một quái, nền sạch, bóng tiếp xúc, HUD/tay bài và một hiệu ứng đại diện. Kiểm chứng chất lượng bộ mẫu đó rồi dùng làm mốc cho các asset tiếp theo. Đây là bước sản xuất được đề xuất để giảm lệch style, không phải tuyên bố bộ asset này đã được dựng xong.

## 18. Tiêu chí nghiệm thu

### 18.1. Bắt buộc đạt

| Nhóm | Đạt khi | Chưa đạt khi |
| --- | --- | --- |
| Hình và nhận diện. | Chủ thể, tư thế và đặc điểm chính đọc được ở kích thước chơi. | Chỉ nhận ra khi zoom lớn, chi tiết vụn thay thế hình lớn. |
| Cách tô. | Mảng sáng–tối có hình, giữ khối và nét vẽ tự nhiên. | Tô loang đều, bóng nhựa, faceting máy móc hoặc texture rối. |
| Màu/ánh sáng. | Chủ thể và nền có thứ bậc, vật liệu cùng hệ chiếu sáng. | Nền lấn chủ thể, màu bị tối bệt hoặc các lớp sáng trái nhau. |
| Chiều sâu. | Có lớp gần–giữa–xa và không khí rõ. | Tất cả sắc nét/đậm như nhau, cảnh phẳng. |
| Tiếp xúc. | Chân/bóng/điểm tì khớp với sàn và hành động. | Sprite nổi, trượt hoặc bóng tách khỏi chân vô cớ. |
| Tính đồng bộ. | Sprite, tranh thẻ, icon và UI đọc ra cùng một game. | Mỗi nhóm có chất vẽ, vật liệu hoặc mật độ chi tiết khác hẳn. |
| Animation. | Giữ thể tích, trang bị, palette và nhận diện qua hành động. | Biến dạng khớp lộ, lệch hình giữa frame, nhấp nháy chi tiết. |
| UI/chữ. | HP, mana, intent, bài và dấu Việt rõ khi có VFX. | Art đẹp nhưng che thao tác, chữ bị cắt/nhòe hoặc mất dấu. |
| Bản xuất. | Rìa alpha sạch, tỷ lệ/pivot đúng, màu trong game khớp mục tiêu. | Halo, nền thừa, cắt khung, màu sai hoặc phải upscale để che thiếu chất lượng. |

Một lỗi cốt lõi không được bù bằng nhiều chi tiết đẹp ở phần khác. Ví dụ nền rất đẹp không bù được nhân vật trôi trên sàn hoặc UI không đọc được.

### 18.2. Cách đối chiếu

1. So ref và bản dựng ở cùng kích thước hiển thị, cùng loại crop; không so ref toàn cảnh với một crop nhân vật phóng lớn.
2. Xem màu đầy đủ để kiểm tra khí sắc, vật liệu và trọng tâm.
3. Xem ảnh xám để kiểm tra khối, tương phản và phân lớp.
4. Xem silhouette và thu bản ghép xuống 50% để phát hiện lỗi hình/mật độ chi tiết.
5. Xem đúng kích thước nhỏ nhất dự kiến của sprite, icon, thẻ và chữ.
6. Kiểm tra hình đang chạy: chờ, đòn đánh, VFX, chuyển trạng thái và cảnh có nhiều chủ thể theo thiết kế.
7. Kiểm tra màn có lượng UI/nội dung lớn nhất dự kiến; sau đó kiểm tra các tỷ lệ màn hỗ trợ.

50% là bài kiểm tra độ bền hình ảnh, không phải độ phân giải phát hành đã chốt. Kết quả quan trọng nhất vẫn là ở kích thước chơi thực tế.

### 18.3. Danh sách bàn giao

- [ ] Có bản ghép cạnh ref để đối chiếu chất lượng.
- [ ] Có bản tại kích thước hiển thị thực tế, với UI.
- [ ] File nguồn và lớp/frame cần thiết đầy đủ.
- [ ] Vùng bị che đã vẽ bù theo nhu cầu chuyển động.
- [ ] Pivot, canvas, tỷ lệ, alpha và màu đã kiểm tra.
- [ ] Font đúng Veil v0.3, dấu và chỉ số đọc rõ.
- [ ] Không còn lỗi cốt lõi ở bảng nghiệm thu.
- [ ] Có ghi chú phần chưa thực hiện, không gọi ảnh concept là bộ asset đã hoàn thiện.

## 19. Các lỗi thường gặp và hướng sửa

| Biểu hiện | Nguyên nhân cần kiểm tra | Hướng sửa ưu tiên |
| --- | --- | --- |
| Đúng xanh/vàng nhưng vẫn khác ref. | Sai hình khối, cách tô hoặc mật độ cạnh. | Trở về silhouette và mảng lớn, không chỉ chỉnh màu. |
| Cảnh quá tối và bệt. | Grade/vignette chồng, thiếu phân lớp, bóng phủ đều. | Tách sắc độ từng lớp, giảm lớp tối tổng; giữ chi tiết quan trọng. |
| Nhân vật quá sắc so với nền. | Khác mật độ cạnh/texture hoặc thiếu màu môi trường. | Cân lại cạnh và sắc độ trước khi thêm sương lên toàn hình. |
| Hình trông như low-poly 3D. | Mọi đường cong bị bẻ mặt đều và cơ thể mất nhịp hữu cơ. | Giữ mặt cắt ở vật liệu cứng, phục hồi đường bao và khối cơ thể tự nhiên. |
| Hình trông như tranh vector phẳng. | Thiếu mặt chuyển, lớp chồng, bóng tiếp xúc và không khí. | Bổ sung thể tích và chiều sâu có chọn lọc, không phủ texture. |
| Nhiều chi tiết nhưng không đẹp khi chơi. | Chi tiết nhỏ hơn mức hiển thị và phân bố đều. | Bỏ chi tiết thừa, tăng hình nhận diện, thử lại ở size đích. |
| Mềm thành nhòe. | Airbrush hoặc blur dùng thay cho dựng khối. | Làm rõ biên mảng chủ thể; giữ mềm ở không khí và chuyển thể tích cần thiết. |
| Font cứng hoặc quá trang trí. | Sai phiên bản, giả đậm, viền dày, dùng Italic mọi nơi. | Trở về Veil v0.3 và phân vai Italic/Medium/Regular. |
| Prompt ra tranh đẹp nhưng không dùng được. | Thiếu lớp, góc nhìn, vùng bù hoặc alpha. | Bổ sung yêu cầu sản xuất và kiểm tra asset trước khi nhân rộng. |

## 20. Mẫu brief dùng cho người vẽ hoặc công cụ tạo hình

Điền đủ thông tin trước khi làm; không dùng các ô trống như dữ kiện đã chốt.

```text
Tên/mã asset:
Nhóm: nhân vật / quái / nền / thẻ / icon / UI / VFX / bản đồ
Vai trò gameplay và nơi xuất hiện:
Góc nhìn, tư thế/hành động:
Điểm nhận diện phải giữ:
Vật liệu và màu nhận diện:
Kích thước dự kiến trong màn, camera/zoom:
Vùng UI hoặc vật khác có thể che:
Layer/frame và vùng cần vẽ bù:
Nền trong suốt hay nền cảnh:
Định dạng bàn giao và pivot nếu có:
Ảnh chuẩn đính kèm: approved-scene-v2.png
Mẫu ghép cảnh dùng để đối chiếu:
Tiêu chí đạt và phần cần kiểm tra thêm:
```

### Đoạn mô tả style có thể tái sử dụng

```text
Match the attached approved-scene-v2.png in shape language, rendering
and finish. Hand-painted stylized 2D fantasy, large readable color planes,
organic silhouettes, selective hard edges, restrained surface detail.
Describe material with shaped light/midtone/shadow masses, not dense texture.
Keep subjects readable at the intended in-game size. Use layered atmospheric
depth and a clear foreground/background value hierarchy. Preserve shared
lighting and believable ground contact. Palette follows this asset's biome
and gameplay role while retaining the reference's restrained color hierarchy.
Deliver the specified asset/layers, with clean edges and complete hidden areas
where needed for animation or compositing.
```

### Điều phải loại trừ khi kết quả bị lệch

```text
Photorealistic rendering, glossy plastic or chrome, heavy uniform black
outlines, dense microtexture, noisy scratches, uniformly sharp background,
mechanical polygon faceting across organic anatomy, blurry airbrushed forms,
excessive bloom, cluttered particles, inconsistent anatomy/equipment,
illegible small-scale details, baked-in HUD or text not explicitly requested.
```

Prompt hỗ trợ truyền đạt; ảnh chuẩn, brief của asset và tiêu chí nghiệm thu mới là căn cứ quyết định đạt. Đặc biệt, màu nền lạnh/điểm nhấn ấm của cảnh chuẩn không được ghi đè màu cơ chế hoặc nhận diện đã chốt cho một asset khác.

## 21. Điều kiện kết thúc một hạng mục art

Hạng mục hoàn thành khi **asset ghép trong cảnh giữ đúng chất ref, hoạt động với chuyển động/UI liên quan và có đủ dữ liệu bàn giao để dùng tiếp**. Không dừng ở ảnh concept đẹp hoặc ảnh phóng lớn che giấu lỗi ở kích thước chơi.

Mọi thay đổi về style sau này cần ghi lại rõ để các đợt asset không lệch nhau. Font hiện hành và ảnh chuẩn được giữ cố định cho tới khi người dùng yêu cầu thay đổi.

## 22. Ký tự cổ Vāryan

Bổ sung ngày **27/11/2026**. Với pháp trận, cổ thư, văn khắc và các vật mang nội dung cổ xưa, huyền bí, tham chiếu [ảnh Vāryan](art/script-reference/varyan/varyan-script-reference.png) và [quy ước sử dụng](Ashborne-Varyan-Chu-Co-va-Quy-uoc-Su-dung-v01.md).

- Khi tạo hình có chữ cổ, đưa ảnh Vāryan vào làm ref hình chữ, đồng thời dùng approved-scene-v2.png làm ref chất vẽ. Giữ vai trò từng ảnh riêng.
- Kiểm tra thân chữ, dấu phụ và chuỗi ký tự lặp lại theo cùng bảng; không thay bằng chữ rune/Unicode ngẫu nhiên. Văn khắc có ý nghĩa cần lưu nội dung và cách phiên âm đi kèm.
- Giữ nhịp nét và khoảng trống để chữ không thành texture nhiễu ở kích thước chơi; ánh sáng theo cảnh và cơ chế.
- Nội dung người chơi phải đọc có bản dịch hoặc diễn giải bằng Veil v0.3. Vāryan không thay font cơ chế và HUD.
- Chưa coi ảnh bảng chữ là font, vector hoặc bộ pháp trận dùng được ngay; cần kiểm tra glyph riêng khi sản xuất.

## 23. Mẫu hồ sơ chủng tộc và sinh vật đã duyệt

**Chốt ngày 27/11/2026:** người dùng duyệt [bản hồ sơ Thượng tiên tộc — High Elf v04](art/concept/high-elf-v04-2026-11-27/thuong-tien-toc-approved-layout-v04.png) và yêu cầu các chủng tộc, loài sinh vật tiếp theo làm theo cùng cách này. Đây là quy ước sản xuất hồ sơ concept, không phải xác nhận đã hoàn thành sprite, animation hoặc tích hợp ingame.

### 23.1. Tham chiếu bắt buộc

- [Ảnh mẫu hồ sơ đã duyệt](art/concept/high-elf-v04-2026-11-27/thuong-tien-toc-approved-layout-v04.png): bố cục, cách kết hợp tranh và nội dung chữ, mức độ hoàn thiện của trang hồ sơ.
- [Wireframe v02 đã duyệt](art/concept/high-elf-v04-2026-11-27/references/approved-wireframe-v02.png): cấu trúc các vùng thông tin. Hai nhánh chủng tộc/sinh vật được áp dụng theo bảng bên dưới.
- [Ảnh chuẩn toàn game](art/style-reference/approved-scene-v2.png): hình khối, mảng màu, nét vẽ và vật liệu.
- [Nguồn dàn chữ của mẫu](art/concept/high-elf-v04-2026-11-27/thuong-tien-toc-approved-layout-v04.html), [prompt](art/concept/high-elf-v04-2026-11-27/generation-prompt.json) và [ghi nhận duyệt](art/concept/high-elf-v04-2026-11-27/approval-2026-11-27.json).

Khi tạo ảnh mới, đưa ảnh chuẩn và mẫu hồ sơ phù hợp vào đầu vào tham chiếu, phân biệt rõ vai trò style, bố cục và nhận diện chủ thể. Mẫu High Elf không ghi đè ngoại hình hay đặc tính của chủng/loài khác.

### 23.2. Bố cục và nội dung

Trang hồ sơ dọc, nền giấy ngà yên, tên và thông tin nhận diện ở đầu trang. Hình toàn thân là trọng tâm giữa trang; hai bên và hàng dưới chia theo các chức năng sau:

| Mục | Chủng tộc | Loài sinh vật |
| --- | --- | --- |
| Sinh cảnh | Địa hình, khí hậu, nơi sống/khu cư trú; cảnh kiến trúc khi phù hợp. | Sinh cảnh, nơi trú và điều kiện môi trường. |
| Hình thể tổng quát | Có cả nam và nữ trưởng thành toàn thân, nổi bật ngang nhau, chung nhận diện chủng; trang phục thể hiện trực tiếp trên hai hình. | Hình toàn thân và đặc điểm nhận diện; thể hiện khác biệt đực/cái khi cần nhận diện, không lặp hình giống nhau chỉ để lấp ô. |
| Năng lực và sở trường | Nội dung chữ mô tả năng lực, kỹ nghệ hoặc sở trường riêng, cùng biểu hiện, công dụng, nguồn lực, điều kiện và giới hạn khi đã có. | Nội dung chữ về khả năng riêng của loài và điều kiện/giới hạn phù hợp. |
| Đặc điểm sinh học | Một cột chung gồm bộ phận đặc trưng và cận cảnh mắt, mũi, trán/hàm hoặc chi tiết hữu ích khác. | Cùng chức năng, chọn cơ quan cảm giác, cấu trúc đầu hoặc bộ phận có giá trị nhận diện của loài. |
| Công cụ/vũ khí hoặc dấu vết | Công cụ, vũ khí, vật thường mang theo, gắn với văn hóa và đời sống của chủng. | Dấu hiện diện: vết cào, tổ, chất tiết, dấu phép hoặc loại dấu khác phù hợp; dấu chân khi loài có để lại. |
| Gia huy/biểu trưng hoặc bề mặt cơ thể | Gia huy, huy hiệu, hoa văn nhận diện theo gia tộc/cộng đồng khi có. | Da, lông, vảy, chất liệu và hoa văn tự nhiên trên cơ thể. |
| Đời sống | Sinh hoạt, tập tục, tương tác cộng đồng. | Vòng đời, sinh hoạt và tập tính đặc trưng. |

Năng lực/sở trường ưu tiên nội dung chữ, không bắt buộc ảnh; số mục tùy chủng/loài, không điền cho đủ ba năng lực. Phần tính cách, cách ứng xử và lời nói đặt dưới năng lực khi phù hợp; với sinh vật có thể dùng ghi chú tập tính.

Phần sinh học chỉ dùng **một mẫu chung** khi nam và nữ có cùng cấu trúc bộ phận; không vẽ hai mẫu tai giống nhau. Thay các ô chân dung riêng bằng cận cảnh đặc điểm khuôn mặt trong cùng cột sinh học. Không dùng biểu cảm hoặc diễn xuất làm bằng chứng giải phẫu.

**Làm rõ theo phản hồi người dùng ngày 30/11/2026:** cùng chủng tộc chỉ đồng nghĩa có một số dấu hiệu sinh học cố định, **không phải giống nhau 100% về mọi mặt**. Với Elf, yêu cầu dùng chung cấu trúc tai không áp dụng thành quy tắc dùng chung toàn bộ khuôn mặt. Nam và nữ phải là những cá thể phân biệt được qua tổ hợp hình mắt, lông mày, mũi, trán, gò má, hàm, cằm, môi, tỷ lệ mặt và các nét cá nhân; không dùng cùng một mặt rồi chỉ đổi tóc hoặc thân hình. Khác biệt không chỉ đến từ giới tính: các cá thể cùng giới vẫn có thể khác nhau. Không biến một mẫu nam hoặc nữ thành khuôn mặt bắt buộc của toàn chủng.

Trong mỗi hồ sơ, phân biệt rõ **đặc điểm chung đã xác định** với **đặc điểm biến thiên theo cá thể/giới tính**. Chỉ gộp mẫu ở bộ phận thực sự dùng chung; các cận cảnh mắt, mũi, trán là ví dụ cá thể trừ khi đã có quyết định khác. Không tự suy từ chung kiểu tai sang chung màu mắt, màu da, tóc, khuôn mặt, tỷ lệ, tính cách hoặc diện mạo toàn bộ. Khi một cá thể xuất hiện lại trong hình toàn thân và cảnh đời sống, giữ đúng nhận diện riêng của cá thể ấy ở mọi hình.

Không duy trì hai ô bắt buộc riêng cho cử chỉ và cận cảnh trang phục. Cử chỉ, nếu cần, phục vụ hình toàn thân, năng lực hoặc ứng xử; trang phục ở hình toàn thân, biểu trưng có mục riêng. Không tự gắn gia huy mới với gia tộc chính thức hoặc biến vật minh họa thành trang bị bắt buộc của mọi cá nhân.

### 23.3. Chữ, style và bàn giao

- Dùng **Ashborne Veil v0.3 TTF thật**: Italic cho tên/tiêu đề, Medium cho nhãn cần nhấn, Regular cho nội dung. Không coi chữ do công cụ sinh ảnh bắt chước là đã áp dụng font thật.
- Có thể tạo tranh không chữ, rồi dàn nhãn và mô tả ở lớp riêng bằng font thật như mẫu v04. Giữ giấy phép và thông tin nguồn font đi kèm.
- Giữ cùng ngôn ngữ mảng khối vẽ tay, chi tiết tiết chế và thứ bậc hình–chữ. Hình chính rõ, cảnh phụ lùi; các vùng chữ có nền đủ yên.
- Năng lực, đặc tính, nơi ở và tập tục bám tài liệu hiện hành. Ý mới ghi rõ là đề xuất; không tự tạo chỉ số, luật chiến đấu hoặc thông số sinh học từ ảnh minh họa.
- Kiểm tra ảnh hoàn chỉnh đã có chữ: dấu Việt, độ đọc, chân tay/toàn thân không bị cắt, nhãn không chồng tranh, các chi tiết phụ nhất quán với hình chính.
- Lưu tranh, nguồn dàn chữ, bản xuất, prompt/ref và trạng thái duyệt. Khi cập nhật, tuân thủ `QUY_TAC_LAM_VIEC.md` hiện hành: dùng lại đúng file chức năng, không tự nhân phiên bản hoặc sao lưu; việc chỉnh code game đã hoạt động vẫn cần làm rõ theo bộ quy tắc. Ghi rõ bố cục nào đã duyệt và phần tạo hình nào đang chờ xem lại.

### 23.4. Các quyết định riêng của Tiên tộc cần giữ

- **Elf = Tiên tộc; High Elf = Thượng tiên tộc; Wood Elf = Mộc tiên tộc; Dark Elf = Hắc tiên tộc.** High mang nghĩa địa vị, không chỉ chiều cao.
- Phân biệt Tiên tộc với nhóm Tinh linh nhỏ có cánh và bay được theo quy ước người dùng.
- Thượng tiên tộc có mô tả nền: cổ xưa, thanh lịch, kiêu ngạo, học thuật và ma thuật tinh vi.
- Sự kiêu ngạo của Elf thể hiện qua **cách cư xử và lời nói**, không phải nét mặt khinh khỉnh, cằm hất lên hoặc ánh nhìn coi thường lộ rõ. Dùng nét mặt điềm tĩnh như mẫu v04; bản v03 không còn là chuẩn diễn xuất.
- Quang Mạch là nội dung của các nhánh NPC thích nghi, không tự gán cho mọi cá thể Thượng tiên tộc. Nhãn biểu trưng, công cụ và cảnh đời sống trong v04 không tự xác lập toàn bộ cơ cấu xã hội hoặc lore của chủng.


### 23.5. Phản hồi hồ sơ hình người ngày 30/11/2026

- **Cyclops — Độc nhãn cự nhân:** sức mạnh là ưu thế chính; thường chậm hiểu, tư duy đơn giản. Cảnh sinh hoạt không thể hiện đo đạc chính xác, kỹ thuật xây dựng hoặc chế tác tinh vi. Chọn ăn uống, nghỉ bên lửa hoặc việc đơn giản thiên về sức lực. Mỗi cá thể có **đúng một mắt giữa mặt**, ở cả hình toàn thân, cận cảnh và cảnh phụ. Kiểm tra riêng người bên phải; tránh góc nghiêng khiến hai mắt bị hiểu nhầm thành một hoặc thêm lại mắt phụ.
- **Goblin và Quỷ sừng:** thiên phú ma pháp bẩm sinh mạnh là định hướng nền do người dùng xác định, không chỉ là năng lực của một nhánh NPC. Cần thể hiện trong mục năng lực, pháp khí và/hoặc hành động minh họa; giữ hiệu ứng tập trung, không phủ glow toàn thân. Phép cụ thể đang vẽ là đề xuất, không tự chốt danh sách phép hoặc chỉ số.
- **Vũ khí cho chủng thân hình lớn:** ưu tiên vũ khí to và tày như chùy, chày, búa lớn; kiếm và khiên vẫn phù hợp. Không mặc định trang bị giáo chỉ vì cơ thể cao lớn. Áp dụng cả công cụ/vũ khí bên dưới lẫn đồ cầm trên hình chính. Phân biệt đũa/pháp khí với giáo; không tự đổi số liệu gameplay.
- **Tên Halfling:** bỏ tên cũ khỏi bản phác hiện hành; tên thay thế **An cư tộc** được xác nhận dùng khi đồng bộ ngày 01/12/2026, gợi đời sống làng quê và mái nhà theo hướng người dùng mong muốn gần Hobbit. Không tự nhận đã khôi phục được một tên đã chốt trong lịch sử.

Tham khảo D&D cho định hướng ma pháp: [Oni](https://www.dndbeyond.com/monsters/5195150-oni) có Spellcasting; [Goblin Hexer](https://roll20.net/compendium/dnd5e/Monsters%3AGoblin%20Hexer?expansion=34653) là biến thể Goblin dùng phép. Hai ví dụ không chứng minh mọi Goblin D&D đều có thiên phú mạnh như nhau; quy ước rộng hơn ở đây là thiết lập Ashborne theo người dùng. Không nhập nguyên bộ chỉ số, đạo đức, phép hoặc luật D&D.


### 23.6. Vai trò và vũ khí Tiên tộc — phản hồi 30/11/2026

- Tiên tộc có dáng thanh gọn, linh hoạt; không áp quy ước cơ thể hay vũ khí của nhóm cự nhân/to lớn. **High chỉ địa vị**, không có nghĩa cơ thể cao lớn.
- Vai trò nhận diện: **kiếm sĩ ma pháp, pháp sư, cung thủ**; chú trọng khả năng tầm xa. Vũ khí đi kèm: **kiếm, cung, vũ khí phép/pháp khí**, đôi khi **giáo nhẹ**. Không dùng chùy, chày hoặc búa lớn làm trang bị đại diện cho Elf.
- **Thượng tiên tộc:** ưu tiên pháp sư/kiếm sĩ ma pháp; kiếm thanh, đũa phép/pháp khí, cổ thư. **Mộc tiên tộc:** cung thủ, cung và tên nổi bật, có kiếm nhẹ hỗ trợ; giáo nhẹ tùy trường hợp. **Hắc tiên tộc:** kiếm mảnh, cung gọn và pháp khí; không gắn mặc định với một đạo đức hay phe phái.
- Soát cả hình chính, ô trang bị và cảnh phụ; ảnh mẫu bố cục không truyền vũ khí hoặc vóc dáng của chủng này sang chủng khác. Kết quả sinh sai chủ thể/vũ khí không được dùng làm ảnh chuẩn, kể cả khi đã xuất hiện trong chat.
- Dùng D&D làm nguồn tham khảo: [Elf Weapon Training trong Basic Rules 2014](https://www.dndbeyond.com/sources/dnd/basic-rules-2014/races#Elf) nêu nền tảng kiếm và cung cho High Elf/Wood Elf; [Character Origins 2024](https://www.dndbeyond.com/sources/dnd/br-2024/character-origins#Elf) có ma pháp theo dòng Elf. Thiết lập Ashborne của người dùng quyết định phạm vi áp dụng; không tự nhập chỉ số, chiều cao hoặc danh sách phép D&D, không tự sửa code/data gameplay đang chạy.

### 23.7. Phạm vi phác tạo hình sinh vật — 30/11/2026

Người dùng làm rõ: hiện tại hoàn thiện **ba bản phác Slime, Mimic và Linh hỏa** theo mẫu hồ sơ đã duyệt; các loài sau cũng **chỉ làm bản phác**. Bản phác cần đồng bộ style với toàn game đã quy định từ đầu, không chuyển sang chất tả thực hoặc tăng độ bóng/texture vì dùng trong Dex.

“Phù hợp với gameplay” trong giai đoạn này là nhất quán về ngôn ngữ tạo hình, mảng sáng–tối, chất vẽ và nhận diện. Không tự diễn giải thành yêu cầu làm sprite sheet, animation, rig, nhiều góc nhìn, bản thử gameplay hoặc tích hợp code; các bước sản xuất đó để sau khi có yêu cầu riêng. Những phần mô tả quy trình sản xuất đầy đủ ở các mục trước không tự mở rộng phạm vi task phác.

Giữ nhận diện riêng theo nguồn D&D khi chưa có ref của chủ thể, đồng thời ưu tiên thiết lập Ashborne. Slime là **chất nhầy vô định hình**, không bắt buộc dạng cầu, lập phương hoặc một hình khối cố định. Mẫu phác dùng chung cấu trúc hồ sơ, không buộc các loài dùng cùng cấu tạo, chất liệu hay một lõi phát sáng giống nhau.

**Làm lại Slime và Linh hỏa theo phản hồi tiếp theo ngày 30/11/2026:** bỏ bản phác và các đầu ra anim hiện tại của hai loài, dựng lại hai hồ sơ tĩnh. Tạo hình phải đọc ra sinh vật sống có cấu trúc/nhận diện riêng: Slime không chỉ là bãi nước bọt; Linh hỏa không chỉ là đốm sáng. Thể hiện trạng thái bình thường trung lập và khả năng phản kháng khi bị tác động, không vẽ thành loài luôn chủ động tấn công. Hình thể mới là đề xuất art; tập tính nền theo [Dex sinh vật bản địa](worldbuilding/races-and-native-fauna-v01-2026-11-27/Dex-sinh-vat-ban-dia.md). Giữ Mimic hiện hành; không tự làm thêm animation hoặc bản thử gameplay cho hai loài.

### 23.8. Bản phác phục vụ Dex và gameplay — 30/11/2026

Người dùng đã duyệt hai bản phác Slime và Linh hỏa được làm lại trong ngày 30/11/2026. Tệp hiện hành trong `art/concept/slime/` và `art/concept/wisp/` là các bản tạo hình được duyệt; trạng thái duyệt không có nghĩa sprite, animation hoặc tích hợp ingame đã hoàn thành.

Mọi bản phác sinh vật tiếp theo phải làm cơ sở tạo hình cho **cả Dex và gameplay**: có bóng dáng nhận diện được khi thu nhỏ, cấu trúc cơ thể/bộ phận đặc trưng rõ, mảng màu và sáng–tối theo chuẩn chung; có đủ căn cứ để diễn tả hành vi và khả năng của sinh vật về sau. Tránh chi tiết vụn, hiệu ứng che hình hoặc chất tả thực chỉ đẹp khi phóng lớn. Hồ sơ Dex và hình gameplay về sau phải giữ cùng thiết kế, nhận diện và chất vẽ.

**Yêu cầu dùng trên card — 01/12, cập nhật hiệu lực 02/12/2026:** Khi làm bản phác, tiếp tục giữ đầy đủ các yêu cầu hiện hành và bảo đảm hình sinh vật có thể bố trí vào ô tranh thẻ: đầu và các bộ phận nhận diện chính nằm trong vùng tranh an toàn, không bị khung hoặc vùng chữ che; tư thế và cách chia mảng còn đọc rõ khi thu nhỏ. [Bộ bốn lá A cũ](Ashborne-Bo-Bon-La-A-Da-Duyet.md) nay **chỉ dùng tham khảo, không đưa vào game** theo quyết định về bộ Ấn Thú cũ; không coi khung, bố cục, tạo hình hoặc hiệu ứng của bộ ấy là mẫu bắt buộc cho dàn Thủy Tổ mới. Khi có bố cục card mới được chốt, kiểm tra bằng cắt thử hình sinh vật trong ô tranh, không thu nhỏ nguyên trang hồ sơ Dex để làm tranh thẻ. Giữ cùng thiết kế giữa Dex, gameplay và card; yêu cầu này không tự mở rộng sang sản xuất thẻ hoàn chỉnh hoặc tích hợp game, cũng không biến mọi sinh vật bản địa thành Thủy Tổ.

Tiếp tục giữ phạm vi hiện tại là **bản phác tĩnh**. Kiểm tra ở bước phác là khả năng đọc và tính nhất quán của thiết kế; chưa tự làm sprite sheet, animation, rig, nhiều góc nhìn, cảnh thử hoặc thay code. Khi chuyển sang sản xuất ingame theo yêu cầu riêng, mới xác minh trong camera, kích thước và bối cảnh chơi thực tế.

### 23.9. Đợt phác họ nhà rồng — 30/11/2026

Người dùng chọn làm **ba nhóm phổ biến Dragon, Drake và Wyvern trước**, trong số 12 nhóm của [tài liệu rồng hiện hành](Ashborne-Rong-va-Sinh-Vat-Ban-Dia-v03.md). Phạm vi là ba hồ sơ phác tĩnh theo mẫu đã duyệt, chưa triển khai các nhóm còn lại hoặc các nhánh biến thể.

Giữ nhận diện giải phẫu theo tài liệu: Dragon có bốn chân và đôi cánh riêng; Drake trưởng thành có bốn chân, không cánh, không phải rồng non; Wyvern có hai chân sau và hai chi trước biến thành cánh, không thêm đôi tay/chân trước. Tham khảo D&D về nhận diện, đồng thời giữ thiết lập Ashborne: không mặc định mọi Dragon phun lửa, mọi Wyvern có độc đuôi hoặc mọi cá thể rồng là gia súc. Màu, sừng, cấu trúc vảy và phụ kiện trong bản phác là đề xuất tạo hình, chưa phải đặc điểm bắt buộc của toàn nhóm.

### 23.10. Dấu hiện diện, sinh hoạt và thảo luận trước khi phác — 01/12/2026

Theo yêu cầu người dùng, phần **Sinh hoạt & tập tính / Đời sống** cũng phải đối chiếu D&D. Cảnh phụ phải thể hiện được đời sống và hành vi riêng của loài, không chỉ có ngoại hình đúng hoặc một công việc với cư dân. Khi khác thiết lập Ashborne, nêu rõ nguồn và khác biệt để thống nhất trước khi vẽ. Xem [quy tắc chi tiết trong AGENTS.md](AGENTS.md#đối-chiếu-dấu-hiện-diện-sinh-hoạt-và-tập-tính-thảo-luận-trước-khi-phác).

Dấu chân và dấu hiện diện phải suy ra từ đúng giải phẫu trong hình chính/cận cảnh, tư thế tiếp đất, cách di chuyển và loại nền. Không thay bằng biểu tượng dấu thú hay dấu chim chung. Nếu nguồn đã kiểm tra không xác nhận mẫu dấu cụ thể, ghi rõ là đề xuất suy luận, không gọi là dấu chuẩn D&D. Dấu tồn lưu và dấu hiệu chỉ thấy khi sinh vật đang hiện diện phải được phân biệt; loài lơ lửng không cần bị thêm vết cháy, tro hoặc dấu phép chưa có căn cứ.

**Quy trình:** tra nguồn → trình bày điểm nhận diện, dấu hiện diện và cảnh sinh hoạt dự kiến → thảo luận, thống nhất với người dùng → mới tạo/chỉnh bản phác. Nội dung đã được chốt cho đúng phạm vi không cần hỏi lại.

**Phạm vi rà soát hiện tại:** người dùng đã xác nhận rà lại **dấu hiện diện và tập tính của Slime, Mimic, Linh hỏa** trước. Ba hồ sơ rồng cần rà lại bàn chân/cận cảnh và dấu chân do Dragon/Drake đang giống dấu thú có đệm, Wyvern đang giống dấu chim thông thường. Đây là ghi nhận phản hồi và phạm vi rà soát, chưa chốt phương án hình thay thế. Giữ tạo hình đã duyệt trong khi thảo luận; không tự vẽ lại toàn bộ hoặc thay tập tính trung lập đã chốt.

**Nội dung đã thống nhất tiếp ngày 01/12/2026:** Slime thể hiện khả năng phân hủy mọi loại vật chất bằng cảnh vật hữu cơ, kim loại và đá bị phân hủy trong gel, không chỉ lá mục. Mimic dụ con người/chủng hình người; **mở rương là tác động khiến nó phản kích**, nên cảnh là người vừa mở nắp và Mimic chuẩn bị giữ người mở. Wisp **sinh từ linh hồn, ăn cảm xúc tiêu cực, không tự săn**, ký sinh theo vật chủ mạnh để ăn cảm xúc của **nạn nhân bị vật chủ uy hiếp**, không phải cảm xúc của chính vật chủ. Cảnh phụ phải đọc rõ ba vai: vật chủ gây sợ hãi, nạn nhân sợ hãi và Wisp hưởng nguồn cảm xúc đó. Chỉnh phần chữ liên quan cho nhất quán, giữ tạo hình chính đã duyệt. Dấu hiện diện phản ánh vật chất bị phân hủy, dấu lê/tiếp xúc hoặc ánh phản chiếu khi hiện diện; không tự thêm dấu phép tồn lưu.

Các đặc điểm do người dùng vừa xác định là thiết lập Ashborne ưu tiên, không gọi là quy tắc chung của mọi Ooze/Will-o'-Wisp D&D. Không suy từ ảnh ra tốc độ phân hủy, chỉ số, khả năng chữa lành hay điều khiển vật chủ. Phạm vi tiếp tục chỉ là hồ sơ phác tĩnh.

**Duyệt ngày 01/12/2026:** người dùng chốt “3 loài đầu như này”, gồm **Slime, Mimic và Linh hỏa**, với phần dấu hiện diện, cảnh sinh hoạt và nội dung đã chỉnh theo các quyết định trên. Các tệp hiện hành trong `art/concept/slime/`, `art/concept/mimic/`, `art/concept/wisp/` là ba hồ sơ phác tĩnh được duyệt; SHA-256 của từng bản được ghi trong manifest tương ứng. Trạng thái này không bao gồm sprite, animation hoặc tích hợp gameplay. Công việc tiếp theo quay lại nhóm rồng; phương án sửa dấu chân và tập tính của nhóm này vẫn cần thảo luận trước khi vẽ.

**Phạm vi rồng đã xác nhận tiếp ngày 01/12/2026:** xử lý **cả Dragon, Drake và Wyvern**, không chỉ riêng Dragon. Đồng bộ bàn chân ở hình chính, cận cảnh và dấu hiện diện; rà lại cảnh sinh hoạt theo D&D và thiết lập Ashborne. Chưa áp dụng phương án hình thay thế khi người dùng chưa thống nhất nội dung thảo luận. Các vai trò vận tải, giữ đàn và đưa thư trong tài liệu rồng không tự bị xóa khi chọn một cảnh sinh hoạt khác cho hồ sơ nền.

### 23.11. Hai khung sinh hoạt của Dragon, Drake và Wyvern — 01/12/2026

Người dùng chỉ định phần **Sinh hoạt & tập tính** của ba hồ sơ rồng có **hai khung nghiêng cạnh nhau**. Chỉ lấy cấu trúc hai khung từ [ảnh người dùng](art/concept/dragon/references/user-two-frame-layout.png); không lấy màu vàng/xanh pop-art, halftone, chữ VS, bóng thoại, hình nổ hoặc các yếu tố xung quanh. Chất tranh, nền giấy và font tiếp tục theo Ashborne. Có thể dàn lại riêng phần cuối hồ sơ để cả hai cảnh đủ rõ, giữ đủ các mục thông tin của mẫu.

- **Khung tự nhiên:** không có con người/chủng hình người. Dragon canh hang và vật quý; Drake canh lối vào hang; Wyvern mang cá về tổ trên vách biển. Đây là các cảnh người dùng đã chọn từ đề xuất trước, không áp một tập tính cho mọi dòng hoặc mọi cá thể.
- **Khung cạnh con người:** cả ba chủ yếu có tác dụng trong **chiến đấu**. Dragon tiếp tục minh họa phối hợp cận chiến với chiến binh. **Drake là thú cưỡi chậm nhưng bền bỉ, chịu đòn tốt**, do chiến binh dùng **vũ khí cán dài** cưỡi càn quét **tuyến trước**. **Wyvern là thú cưỡi thiên về tốc độ**, thường do **pháp sư hoặc cung thủ kỹ năng cao** cưỡi tập kích **tuyến sau**; minh họa hiện tại chọn cung thủ. Hai cảnh Drake/Wyvern phải thấy rõ người đang ngồi cưỡi và được nâng đỡ hợp lý, không chỉ đứng cạnh hỗ trợ. Giữ nguyên cảnh tự nhiên. Không tự chốt đòn, nguyên tố, chỉ số, thuần dưỡng hay lợi ích cộng thêm từ tranh. Trang bị/cách phối hợp cụ thể trong phác là đề xuất minh họa.
- Vận chuyển hàng hóa và các công dụng khác thường do **Drake** đảm nhiệm; người dùng cho phép bỏ các cảnh phụ này trong đợt phác. Quyết định mới này cập nhật ưu tiên vai trò ở §23.10 và tài liệu rồng; không tiếp tục dùng cảnh chở hàng, chăn cừu hoặc đưa thư làm khung cạnh con người của ba hồ sơ.
- Tiếp tục sửa bàn chân và dấu hiện diện đồng bộ với hình chính/cận cảnh theo thảo luận: bỏ mô-típ đệm chân thú chung; Wyvern có dấu móng bấu/xước trên nền đá phù hợp. Cấu tạo ngón cụ thể là đề xuất tạo hình đối chiếu ref D&D, không gọi dấu in tự suy ra là dấu chuẩn D&D.

Chỉ sửa hồ sơ phác tĩnh của **ba nhóm rồng**; không tự đổi bố cục Slime, Mimic và Linh hỏa đã duyệt, không làm animation hoặc tích hợp gameplay.


### 23.12. Duyệt ba nhóm phổ biến và phạm vi chín nhóm còn lại — 01/12/2026

Người dùng chốt hồ sơ phác tĩnh hiện tại của **Dragon, Drake và Wyvern**, gồm tạo hình, bàn chân/dấu hiện diện và hai khung sinh hoạt. Drake có chiến binh dùng vũ khí cán dài cưỡi càn quét tuyến trước; Wyvern có cung thủ giỏi cưỡi tập kích tuyến sau, phần mô tả ghi đủ vai trò pháp sư/cung thủ. SHA-256 bản được duyệt được ghi trong manifest từng hồ sơ.

Làm tiếp **chín nhóm còn lại**: Wyrm, Lindworm, Amphiptere, Long, Hydra, Hải long, Coatl, Cockatrice và Salamander/Hỏa tích. Theo quyết định mới, **cả chín không hợp tác với con người**; bỏ các vai trò giúp cư dân/thuần nuôi từng đề xuất trong tài liệu cũ. Không suy thành việc mọi cá thể đều chủ động tấn công người.

Phần Sinh hoạt & tập tính của chín nhóm chỉ có **một cảnh tự nhiên**, không chia đôi tự nhiên/cạnh con người. Tiếp tục giữ mẫu hồ sơ đã duyệt, style Ashborne, font Veil và phạm vi phác tĩnh phục vụ Dex cùng thiết kế gameplay. Nhận diện, dấu hiện diện và cảnh tập tính cụ thể cần đối chiếu nguồn và thống nhất theo §23.10 trước khi sinh ảnh.


### 23.13. Chín hồ sơ phác còn lại — 01/12/2026

Sau bảng thảo luận về nhận diện, dấu hiện diện và cảnh tự nhiên của chín nhóm, người dùng xác nhận **“làm đi”**. Đã triển khai theo nội dung đó; mỗi hồ sơ đủ bảy mục của mẫu đã duyệt và chỉ có **một cảnh tự nhiên**, không có người/hợp tác hoặc khung chiến đấu thứ hai.

| Nhóm | Nội dung phác đã thống nhất | Hồ sơ |
| --- | --- | --- |
| Wyrm | Thân không chi/cánh; rãnh trườn và cửa đào; đào luồn theo con mồi. | [Xem bản phác](art/concept/wyrm/wyrm-sheet.html) |
| Lindworm | Hai chân trước, không cánh/chân sau; dấu ngón xen rãnh thân; quấn rễ rình thú. | [Xem bản phác](art/concept/lindworm/lindworm-sheet.html) |
| Amphiptere | Không chân, đôi cánh màng; vệt tì trên gờ; quấn đuôi mở cánh đón gió. | [Xem bản phác](art/concept/amphiptere/amphiptere-sheet.html) |
| Long | Bốn chân, không cánh; dấu tại bờ hồ khi đáp; lượn sát hồ bắt cá. | [Xem bản phác](art/concept/long/long-sheet.html) |
| Hydra | Một thân bốn chân, năm đầu tách rõ ở cá thể minh họa; dấu ngón sâu và vệt bụng/đuôi; phục trong đầm canh nhiều hướng. | [Xem bản phác](art/concept/hydra/hydra-sheet.html) |
| Sea Dragon / Sea Serpent | Thân bơi dài, cặp vây ngực và đuôi dẹt của mẫu phác; vệt thân tại hốc nghỉ; áp sát đàn cá quanh rạn. | [Xem bản phác](art/concept/sea-dragon/sea-dragon-sheet.html) |
| Coatl | Không chân, đôi cánh lông vũ; lông rụng/vệt tì trên cành; quấn cành chăm lông. | [Xem bản phác](art/concept/coatl/coatl-sheet.html) |
| Cockatrice | Hai chân vuốt, mỏ/mào, cánh màng và đuôi vảy; dấu ngón khớp chân thật; xòe cánh bảo vệ ổ trước thú đến gần. | [Xem bản phác](art/concept/cockatrice/cockatrice-sheet.html) |
| Salamander · Ashborne | Bốn chân và da có dịch bảo vệ theo thiết kế Ashborne; dấu ngón liền, bỏ đệm chân thú; nghỉ cạnh khe nhiệt rồi chuyển đá mát. | [Xem bản phác](art/concept/salamander/salamander-sheet.html) |

[Trang xem chung chín hồ sơ](art/concept/remaining-dragons.html). Trạng thái hiện hành: **đã được người dùng duyệt ngày 01/12/2026**, xem §23.15. Hình thể cá thể, màu, cấu tạo chi tiết và mẫu dấu là phương án art; năm đầu của Hydra và cặp vây của Hải long không tự là quy định cho mọi cá thể. Hỏa tích giữ cấu trúc long thú bốn chân của Ashborne, khác Salamander nguyên tố trong D&D.

Ảnh được tạo bằng imagegen tích hợp, tham chiếu ảnh style chung, mẫu High Elf v04 và hai sơ đồ hình thể người dùng đã cung cấp. Có đối chiếu [D&D Basic Rules](https://www.dndbeyond.com/sources/dnd/br-2024/creature-stat-blocks); không coi mọi nhãn nhóm hình thể trong sơ đồ là phân loại chuẩn D&D. Prompt, đầu vào và manifest được lưu cùng từng hồ sơ. Các dấu hiện diện là suy luận giải phẫu/nền tiếp xúc; không tự gọi là dấu chuẩn D&D.

Đầu ra PNG 2048 × 3072 và nguồn HTML dùng font thật Veil v0.3 đã kiểm tra tải ảnh/font, không tràn/chồng chữ và không còn chia đôi phần tập tính. Bản phác được rà ở kích thước thu nhỏ để phục vụ nhận diện Dex/gameplay về sau; chưa kiểm chứng trong runtime. Không có sprite, animation, rig hoặc thay đổi code game.


### 23.14. Đề nghị sửa tạo hình Hỏa tích — 01/12/2026

Người dùng nhận xét Hỏa tích trông yếu khi đứng cạnh các nhóm rồng khác và yêu cầu dựng xem hướng đã thảo luận. Bản phác sửa có **ngực nâng cao, vai/chân trước khỏe, bụng gọn, đầu dạng nêm, mắt nhỏ sắc, mào da hình lưỡi lửa và đuôi dài cuộn cao**, với da than và dải đỏ đồng. Mào là cấu trúc da trong phương án tạo hình; không tự thêm lửa thường trực hay năng lực mới. Bốn chân, da có dịch bảo vệ, giới hạn nhiệt và một cảnh tự nhiên điều hòa nhiệt tiếp tục được giữ.

Đã cập nhật [hồ sơ Hỏa tích](art/concept/salamander/salamander-sheet.html), các hình cận cảnh, cảnh tự nhiên và trang xem chung. Bản hiện hành **đã được người dùng duyệt theo §23.15**, không tự chốt thay đổi sinh học toàn loài hay kích thước số học. Prompt và chỉnh bố cục được lưu trong generation-prompt.json cùng hồ sơ; giữ phạm vi phác tĩnh.


**Bổ sung đầu rồng:** Người dùng yêu cầu đầu Hỏa tích giống rồng hơn vì có máu rồng. Đã chỉnh đồng bộ đầu ở hình chính, ảnh cận và cảnh tự nhiên: mõm góc cạnh, hàm khỏe, gờ mày rõ và cặp sừng ngắn vuốt sau; giữ mào da lưỡi lửa và thân hiện tại. Dùng đầu Dragon Ashborne hiện có làm ref cấu trúc; không tự thêm phả hệ chi tiết hoặc năng lực. Đầu ra hiện hành đã được người dùng duyệt theo §23.15.


### 23.15. Duyệt toàn bộ dàn rồng — 01/12/2026

Người dùng xác nhận **“đẹp ngay chốt dàn rồng này nha”** sau khi xem Hỏa tích có đầu rồng. Chốt toàn bộ **12 hồ sơ nhóm rồng/long thú hiện hành**: Dragon, Drake, Wyvern, Wyrm, Lindworm, Amphiptere, Long, Hydra, Hải long, Coatl, Cockatrice và Hỏa tích.

- Dragon, Drake và Wyvern giữ hai khung tự nhiên/cạnh con người. Drake là thú cưỡi bền bỉ đánh tuyến trước với chiến binh dùng vũ khí cán dài; Wyvern là thú cưỡi thiên tốc độ đánh tuyến sau, thường do pháp sư hoặc cung thủ giỏi cưỡi.
- Chín nhóm còn lại không hợp tác với con người và có một cảnh tự nhiên.
- Hỏa tích chốt bản mới nhất: ngực cao, vai khỏe, bụng gọn, đầu rồng với hàm/gờ mày rõ và cặp sừng ngắn, mào da lưỡi lửa, đuôi cuộn cao. Các hình chính/cận/cảnh tự nhiên đồng bộ.
- Duyệt gồm tạo hình, dấu hiện diện, bề mặt, cảnh tập tính và nội dung hồ sơ hiện tại; các nét của cá thể mẫu không tự là quy định bắt buộc cho mọi biến thể.

Manifest của đủ 12 hồ sơ mang trạng thái **approved**, ghi SHA-256 bản art, nguồn HTML và PNG được duyệt; các cảnh tách riêng cũng có mã đối chiếu khi áp dụng. Đây là duyệt **bản phác tĩnh** phục vụ Dex và thiết kế gameplay về sau. Sprite, animation, rig, kiểm chứng runtime và tích hợp code thuộc bước sau theo yêu cầu riêng.


### 23.16. Bốn loài dưới nước — 01/12/2026

Sau khi duyệt dàn rồng, người dùng chọn triển khai bốn loài dưới nước và xác nhận **“làm đi”** sau bảng thảo luận cụ thể về tạo hình, dấu hiện diện và tập tính. Giữ mẫu hồ sơ đã duyệt, style Ashborne, font Veil và phạm vi phác tĩnh phục vụ Dex cùng thiết kế gameplay.

| Loài | Nội dung được cho triển khai | Hồ sơ |
| --- | --- | --- |
| Cá đuối chuông | Thân dẹt, vây rộng, khoang rung liền mô bụng; mẫu phác có ba khoang. Đàn lướt quanh rạn, cá thể gần nghiêng lộ bụng. Dấu hiện diện hiện hành: tiếng ngân của đàn tại cửa vịnh giao dòng; xem bổ sung bên dưới. | [Xem hồ sơ](art/concept/bell-ray/bell-ray-sheet.html) |
| San hô di động | Tập đoàn nhánh/polyps trên đế mềm, không gán đầu hoặc chân thú. Dấu hiện diện hiện hành: cá nhỏ tụ trú quanh cụm giữa khoảng đáy trống; cảnh chuyển tới nơi có dòng nước phù hợp và cá nhỏ trú trong nhánh. | [Xem hồ sơ](art/concept/walking-coral/walking-coral-sheet.html) |
| Sao biển khâu thương | Mẫu phác năm tay dày, chân ống theo hàng và mô tiết keo ở mặt dưới. Dấu hiện diện hiện hành: hốc trú có rong/vỏ vụn được nối bằng keo ngà; cảnh thầy thuốc dùng sợi keo sơ cứu vết thương nông cho cư dân, có bát nước giữ ẩm. | [Xem hồ sơ](art/concept/stitch-starfish/stitch-starfish-sheet.html) |
| Hải mã thủy tinh | Cơ thể nhỏ, mõm ống, đuôi quấn và giáp trong mờ trên lớp cơ thể sống. Dấu hiện diện hiện hành: chớp khúc xạ lệch vị trí đàn trong cỏ; cảnh quấn cỏ biển bắt giáp xác nhỏ. | [Xem hồ sơ](art/concept/glass-seahorse/glass-seahorse-sheet.html) |

Mỗi hồ sơ có **một cảnh sinh hoạt**. Ba cảnh tự nhiên cho Cá đuối, San hô và Hải mã; riêng Sao biển có cảnh sơ cứu cư dân như đã thảo luận. Không áp quyết định chín nhóm rồng không hợp tác với người lên bốn loài này; quan hệ với cư dân tiếp tục theo tài liệu bản địa. Khoang rung, đế san hô di động, sợi keo khâu thương và giáp bẻ ánh sáng là thiết lập Ashborne. Số khoang, năm tay và cấu tạo chi tiết trong hình là phương án mẫu phác, không tự thành quy định cho mọi biến thể.

Đã đối chiếu [Giant Sea Horse D&D](https://www.dndbeyond.com/monsters/16893-giant-sea-horse), đồng thời giữ Hải mã Ashborne nhỏ và có giáp trong mờ; không nhập kích thước thú cưỡi hay đòn Charge. Chưa xác định bản tương ứng chính xác của ba biến thể còn lại trong các nguồn D&D chính thức đã kiểm tra; nội dung bám thiết lập Ashborne vừa thống nhất. Tham chiếu bổ trợ giải phẫu từ [NOAA về manta](https://www.fisheries.noaa.gov/species/giant-manta-ray), [NOAA về coral](https://oceanservice.noaa.gov/facts/coral.html), [NOAA về chân ống sao biển](https://oceanexplorer.noaa.gov/multimedia/daily-image-media-20201116/) và [Smithsonian về hải mã](https://ocean.si.edu/ocean-life/fish/longsnout-seahorse). Ảnh sinh học chỉ định hướng cấu trúc, không thay chất vẽ hoặc thiết lập fantasy.

[Trang xem chung bốn hồ sơ](art/concept/aquatic-creatures.html). PNG 2048 × 3072 và nguồn HTML dùng font Veil thật được lưu cùng art, prompt và manifest ở từng thư mục. Bốn đầu ra **đã được người dùng duyệt ngày 01/12/2026**, sau khi sửa dấu hiện diện theo đặc tính sinh thái, chưa phải asset runtime; không có animation, sprite, rig, chỉ số mới hay sửa code game. Đã kiểm tra hình thể/dấu hiện diện/cảnh tập tính ở kích thước thu nhỏ, tải ảnh và font, tràn/chồng chữ; trang xem chung hỗ trợ phóng ảnh và hiển thị trên màn hẹp.


**Sửa dấu hiện diện theo thảo luận tiếp ngày 01/12/2026:** Người dùng làm rõ phải dùng đặc tính môi trường, quan hệ sinh thái và đặc tính riêng của loài để nhận ra sự hiện diện; không tiếp tục lấy vệt di chuyển mau mất dưới nước làm mẫu như dấu chân trên cạn. Sau bốn đề xuất, người dùng xác nhận “ok rồi á” và yêu cầu “sửa lại bản phác đi”.

- **Cá đuối chuông:** Đàn thường tụ tại nơi hai luồng nước giao nhau, giàu phù du. Khi dò đường, các khoang bụng cộng hưởng thành tiếng ngân chồng lớp như dàn chuông xa dưới nước; âm thanh báo đàn đang hiện diện.
- **San hô di động:** Cá nhỏ trú sát giữa các nhánh và chuyển theo khi cụm đổi chỗ, tạo một cụm cá tập trung nổi bật giữa khoảng đáy trống.
- **Sao biển khâu thương:** Dùng ít sợi keo sống gắn rong và vỏ vụn quanh miệng khe đá thành hốc trú. Các mối nối ngà bám vào vật liệu và đá là dấu hiệu nơi trú được duy trì.
- **Hải mã thủy tinh:** Khi có bóng lớn đi ngang, đàn quấn cỏ biển tạo những chớp khúc xạ ngắn lệch vị trí thật. Một số đường thân và đuôi quấn vẫn hé lộ giữa cỏ.

Đây là thiết lập Ashborne đã thống nhất trong trao đổi, không gán là tập tính chuẩn D&D hoặc sinh học thực. Ô minh họa dấu hiện diện được thay bằng cảnh riêng; tiếng ngân và ánh khúc xạ có chú thích chữ thật Veil để đọc trong tranh tĩnh. Tạo hình chính, bề mặt và cảnh sinh hoạt giữ nguyên. Người dùng đã duyệt bốn hồ sơ hiện hành bằng phản hồi “ok đẹp rồi á <3” ngày 01/12/2026, gồm các ô dấu hiện diện mới. Manifest ghi hash art, nguồn HTML, ảnh hồ sơ và ô dấu hiện diện được duyệt. Phạm vi là bản phác tĩnh, không phải asset runtime.


### 23.17. Bốn loài bay trên trời — 01/12/2026

Người dùng xác nhận “làm đi bạn” sau bảng thảo luận riêng về hình thể, dấu hiện diện và cảnh sinh hoạt của Cá mây, Sứa trời, Chim sét và Phượng hoàng. Giữ style Ashborne, mẫu hồ sơ sinh vật đã duyệt, font Veil v0.3 thật và phạm vi chỉ phác tĩnh phục vụ Dex cùng thiết kế gameplay.

| Loài | Nội dung triển khai theo thảo luận | Hồ sơ |
| --- | --- | --- |
| Cá mây | Thân thon · Vây buồm · Đuôi chẻ. Dấu hiện diện: Bóng vây đổi hướng dưới rìa mây. Tiếng màng vây rì rào báo đàn ở gần. Cảnh tự nhiên: Đàn đón thức ăn quanh rìa đảo mây. Kiếm ăn theo khí lưu, không bơi trong nước. | [Xem hồ sơ](art/concept/cloud-fish/cloud-fish-sheet.html) |
| Sứa trời | Chuông thân nhẹ · Túi khí · Tua đọng sương. Dấu hiện diện: Tua đọng sương buông khỏi mây thấp. Lép bép khi các tua chạm nhau. Cảnh tự nhiên: Đàn hạ vào tầng sương để thu nước. Tua miệng lọc thức ăn theo khí lưu. | [Xem hồ sơ](art/concept/sky-jelly/sky-jelly-sheet.html) |
| Chim sét | Ngực khỏe · Cánh rộng · Trục lông dẫn điện. Dấu hiện diện: Lông trục ánh kim mắc trong ổ vách đá. Vết phóng điện phân nhánh quanh chỗ đậu. Cảnh tự nhiên: Đậu mỏm đá, hé cánh đón khí giông. Tích điện môi trường, không tự gọi bão. | [Xem hồ sơ](art/concept/thunderbird/thunderbird-sheet.html) |
| Phượng hoàng | Cổ thanh · Mào vuốt sau · Lông giữ nhiệt. Dấu hiện diện: Hốc tro và lông rụng còn giữ nhiệt. Hơi nóng làm méo nhẹ nền phía sau. Cảnh tự nhiên: Cá thể thoát kén tro trong hốc địa nhiệt. Tái tạo khi hạch còn nguyên, không hồi sinh. | [Xem hồ sơ](art/concept/phoenix/phoenix-sheet.html) |

Mỗi hồ sơ có một cảnh tự nhiên, không chia khung phối hợp chiến đấu với con người. Dấu hiện diện dùng đặc tính sinh thái và cơ thể; âm thanh được giải thích bằng chú thích trong tranh tĩnh. Hình thể mẫu, số tua/khoang, màu và chi tiết cá thể là phương án art, không tự chốt kích thước hay thống kê sinh học cho mọi cá thể.

Đã đối chiếu [Scavvers trong Spelljammer](https://www.dndbeyond.com/posts/1303-space-hamsters-and-other-curious-creatures-youll), [Flumph trong bài D&D Beyond](https://www.dndbeyond.com/posts/1058-free-adventure-play-as-familiars-and-undo-a), [Roc trong bài Death from Above](https://www.dndbeyond.com/posts/780-encounter-of-the-week-death-from-above) và [Phoenix D&D được cấp phép của WizKids](https://wizkids.com/dd-icons-of-the-realms-elder-elemental-phoenix/). Ảnh các nguồn được xem trực tiếp và đưa vào đầu vào imagegen với vai trò nhận diện bổ trợ. Cá mây không nhập mắt đơn, hàm săn mồi hay khí độc Scavver; Sứa trời không nhập mặt/cuống mắt, gai, thần giao cách cảm hoặc sinh thái Flumph. Roc chỉ đối chiếu cấu trúc chim săn lớn, không coi là Thunderbird chuẩn D&D. Phoenix D&D nguyên tố hủy diệt khác cơ thể sống, hạch sống và tái tạo có giới hạn của Ashborne; không nhập hào quang đốt mọi vật hay hồi sinh linh hồn. Nội dung sinh thái cụ thể theo thiết lập Ashborne và thảo luận được người dùng chấp thuận.

Phượng hoàng có cảnh tái tạo riêng đã chỉnh chất liệu kén thành lớp tro mỏng bong rã, thay ô gốc giống vỏ đá. Giữ nguyên hình thể chính và chỉ một cảnh sinh hoạt hiện hành. Prompt, nguồn ref, nguồn HTML và PNG 2048 × 3072 lưu cùng từng hồ sơ. [Trang xem chung](art/concept/flying-creatures.html) hỗ trợ phóng ảnh và màn hẹp. Đã kiểm tra toàn thân, chi tiết lặp, độ đọc khi thu nhỏ, chữ Việt, tải font/ảnh và tràn/chồng chữ. Bốn hồ sơ **chờ người dùng duyệt**; không có animation, sprite, rig, kiểm chứng runtime, chỉ số mới hay sửa code game.


### 23.18. Rà lại uy lực Thunderbird và Phoenix — 01/12/2026

Người dùng nhận xét Cá mây và Sứa trời đã ổn, nhưng Thunderbird/Phoenix hiện tại quá yếu so với hình tượng thần thoại; yêu cầu đối chiếu nguồn uy tín và sửa lại. Hai bản đã được sửa theo nội dung người dùng xác nhận “làm chúng đi”; hình mới **chờ duyệt**.

- **Thunderbird:** làm chủ sấm sét và bão tố; nơi định cư có giông bao phủ quanh năm, khi di chuyển kéo theo lượng sấm sét lớn. Ưu tiên tạo hình vàng hoặc xanh nhạt. Thiết lập cũ chỉ tích điện môi trường và không tạo bão không còn là căn cứ áp đặt lên lần sửa.
- **Phoenix:** hướng người dùng nêu là điềm lành, tái sinh và chữa lành; xua tan bóng tối trên đường bay, có thể chủ động thiêu rụi nơi bay qua. Khi chết bùng ngọn lửa hủy diệt thiêu cả thân thể và vùng xung quanh, để lại trứng trong tro chờ nở. Cần đối chiếu nguồn và sửa; không tiếp tục áp hạch sống/kén tro như giới hạn mặc định. Cơ chế chữa lành cụ thể chưa được tự bổ sung thành luật chiến đấu.
- **Định hướng sinh vật thần thoại:** loài có quyền năng lớn phải có uy lực và mức nguy hiểm tương xứng trong tạo hình, dấu hiện diện và tác động môi trường; vẫn giữ cấu trúc rõ và style game. Không tự giảm thành khả năng sinh học nhẹ để giữ tranh yên.

Đã tra [Audubon về Thunderbird và bão tố](https://www.audubon.org/magazine/rulers-of-upper-realm-thunderbirds-are-powerful-native-spirits), [Phoenix D&D của WizKids](https://wizkids.com/dd-icons-of-the-realms-elder-elemental-phoenix/) và [Phoenix/MotM trên AideDD](https://www.aidedd.org/dnd/monstres.php?vo=phoenix). Các mô típ khác nhau theo truyền thống/ấn bản; giông quanh năm, palette và năng lực cụ thể theo hướng Ashborne của người dùng, không gọi là mô tả thống nhất của mọi nguồn D&D. Các ô hình thay thế cần thống nhất trước khi sinh ảnh theo AGENTS.md.


**Triển khai tiếp và sửa style ngày 01/12/2026:** Người dùng xác nhận hai hướng sửa, sau đó nhận xét bản tăng quyền năng vẫn quá tả thực và hỏi khả năng dùng cho gameplay. Đã giản lược lại cả hai hồ sơ theo ảnh chuẩn game và mảng khối của Cá mây đã được đánh giá ổn: giảm các hàng lông nhỏ, chuyển sắc và bloom; dùng cụm lông lớn, ba nhóm sáng–trung–tối chính, vài mảng sét/lửa rõ. Uy lực giữ qua bóng dáng và tác động môi trường đã thống nhất.

Thunderbird dùng xanh nhạt–trắng điện–vàng, dáng chế ngự bão, dấu hiện diện là giông bao phủ vùng núi quanh năm và cảnh bay mang theo mặt trận giông. Phoenix dùng đỏ–vàng–ngà sáng, ánh sáng xua hắc ám/hồi xanh cây cỏ, cảnh trứng giữa vùng tro sau đại hỏa. Đã thay cơ chế hạch sống/kén tro và giới hạn chỉ tích điện/không tạo bão trong hồ sơ loài cùng danh mục Dex. Các mô tả cũ tại §23.17 là lịch sử của lượt phác đầu; §23.18 là hướng hiện hành cho hai loài này.

Giữ nguyên toàn bộ art, HTML, PNG và metadata của Cá mây/Sứa trời. Kiểm tra hiện tại là chất lượng bản phác và nhận diện khi thu nhỏ; **chưa kiểm chứng runtime hoặc làm asset gameplay**. Hai bản sửa đã được người dùng duyệt ngày 01/12/2026 cùng toàn bộ nhóm bay. Không có animation, rig, sprite hoặc sửa code game.


**Duyệt toàn bộ nhóm bay — 01/12/2026:** Người dùng xác nhận “Mấy bản phác này chốt nhá” sau khi xem Thunderbird và Phoenix đã giản lược style. Chốt đủ bốn hồ sơ hiện hành: Cá mây, Sứa trời, Chim sét/Thunderbird và Phượng hoàng/Phoenix. Hai loài thần thoại chốt bản quyền năng lớn, mảng khối giản lược mới nhất, gồm hình chính, màu, chi tiết, dấu hiện diện, cảnh tập tính/vòng đời và phần chữ hiện hành. Manifest của bốn hồ sơ mang trạng thái approved, ghi SHA-256 art, nguồn HTML, PNG và cảnh tách riêng khi có. Đây là duyệt bản phác tĩnh phục vụ Dex cùng thiết kế gameplay, không bao gồm asset gameplay, animation hay kiểm chứng runtime. Nhóm tiếp theo trong danh mục là Giun cát, Dế địa chấn, Nấm đèn và Bọ lọc quặng.

### 23.19. Phác thử bốn sinh vật dưới đất — 01/12/2026

Người dùng xác nhận “làm thử đi” sau bảng thảo luận hình thể, dấu hiện diện và cảnh sinh hoạt của Giun cát, Dế địa chấn, Nấm đèn, Bọ lọc quặng. Đây là đồng ý triển khai bản phác thử; **chưa phải duyệt tạo hình cuối cùng**. Giữ mẫu hồ sơ đã duyệt, style mảng khối Ashborne và font Veil v0.3 thật; chỉ phác tĩnh làm cơ sở cho Dex và thiết kế gameplay.

| Loài | Nội dung thống nhất để phác thử |
| --- | --- |
| Giun cát | Thân mềm nhiều đốt, vòng miệng nghiền, độc lập với Wyrm. Dấu hiện diện: xoáy cát lún thành phễu tại chỗ giun ẩn mình; hạt cát trượt vào tâm lõm. Cảnh tự nhiên: cá thể lớn trồi cát bắt mồi ở rìa vùng có cây. |
| Dế địa chấn | Dáng dế sáu chân, chân trước đào rộng, râu dài và mảng cảm rung ở bụng. Dấu hiện diện: đất mới đùn, sỏi nhỏ nảy tại cửa hang theo nhịp rung. Cảnh tự nhiên: hai cá thể truyền/nhận rung qua nền giữa các nhánh hang. |
| Nấm đèn | Cụm nấm cố định, phiến dưới mũ sáng và mạng sợi liên kết. Dấu hiện diện: ánh hắt từ khe ẩm, độ sáng thay đổi gần nền bị xáo trộn. Cảnh tự nhiên: tai non, tai trưởng thành và sợi nấm trên nguồn gỗ mục. |
| Bọ lọc quặng | Bọ sáu chân, giáp dày, hàm nghiền và bộ phận lọc khoáng ở bụng. Dấu hiện diện: vết hàm trên quặng bở, cặn đá và vài hạt kim loại được tách. Cảnh tự nhiên: nghiền vụn quặng cạnh nguồn nấm, mùn; không tạo kim loại từ hư không. |

Đối chiếu nguồn chính thức: [Purple Worm](https://www.dndbeyond.com/monsters/5195174-purple-worm), [Ankheg](https://www.dndbeyond.com/monsters/16787-ankheg), [Rust Monster](https://www.dndbeyond.com/monsters/17001-rust-monster), [nấm và sinh cảnh Underdark](https://www.dndbeyond.com/posts/1701-managing-travel-in-the-underdark-with-out-of-the). Đã xem trực tiếp ảnh phù hợp và đưa vào đầu vào sinh ảnh, tách vai trò với ảnh chuẩn style và mẫu hồ sơ. Các dấu hiện diện/cảnh sống là đề xuất suy từ thiết lập Ashborne, không gọi là dấu chuẩn D&D; không nhập giáp tím/ngòi độc của Purple Worm, phun axit của Ankheg hoặc cơ chế ăn mòn tức thì của Rust Monster.

[Bản xem thử bốn hồ sơ](C:/Users/Admin/.codex/visualizations/2026/11/30/01a22d1b-be3d-78c1-a32e-e76282b0ab47/underground-concepts/index.html), cùng PNG, HTML, manifest và prompt nằm ngoài thư mục art dự án trong lúc chờ góp ý. Bản xuất 2048×3072 đã kiểm tra font, tràn/chồng chữ, ảnh tải đủ, bóng dáng chính ở rộng 225 px và trang xem lớn/mobile. Chưa kiểm chứng runtime; không có animation, sprite, rig hoặc thay đổi code game.


**Sửa riêng dấu hiện diện Giun cát — 01/12/2026:** Người dùng xác định chỗ ẩn của sâu cát có xoáy cát lún xuống, thay cho dải cát ùn lên. Đã sửa ô dấu hiện diện và chú thích tương ứng trong bản xem thử. Tạo hình, sinh cảnh, giải phẫu và cảnh săn mồi giữ nguyên; Dế địa chấn, Nấm đèn, Bọ lọc quặng giữ nguyên theo nhận xét “có vẻ ok”. Đây là thiết lập Ashborne theo người dùng, không gán là dấu chuẩn D&D. Chưa tự nâng trạng thái thành duyệt cuối. Đã đối chiếu pixel: không có thay đổi ngoài ô dấu hiện diện/chú thích; 15 file của ba hồ sơ còn lại giữ nguyên SHA-256.


**Duyệt toàn bộ nhóm dưới đất — 01/12/2026:** Người dùng xác nhận “ok chốt như này nhá. mấy loài bên trên cũng chốt nha”. Chốt đủ bốn hồ sơ Giun cát, Dế địa chấn, Nấm đèn và Bọ lọc quặng, gồm tạo hình, giải phẫu, màu, năng lực/mô tả hiện hành, dấu hiện diện và cảnh sinh hoạt tự nhiên. Giun cát dùng ô xoáy cát lún xuống tại chỗ ẩn đã sửa; ba loài còn lại giữ nguyên bản đã xem. Các ghi chú “chờ góp ý/chưa duyệt cuối” phía trên là lịch sử trước lần chốt này. Bộ đã duyệt được xuất vào art/concept/{sand-worm,seismic-cricket,lamp-fungus,ore-filter-beetle}/; manifest ghi trạng thái approved và SHA-256 của tranh, HTML, PNG cùng ô dấu hiện diện riêng khi có. [Trang xem nhóm dưới đất](art/concept/underground-creatures.html). Phạm vi là phác tĩnh làm cơ sở Dex và gameplay, chưa bao gồm animation, sprite, rig hay kiểm chứng runtime.
