from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REPORT = ROOT / 'Ashborne-Rong-va-Sinh-Vat-Ban-Dia-Bo-Sung-De-Xuat-v02.md'

rows = []

def add(code, group, name, form, abundance, diet, habitats, sites, power, limit, use, relationship, existing=None):
    rows.append({
        'id': 'NATIVE-' + code, 'group': group, 'name': name,
        'recordLevel': 'dạng rồng' if group == 'dragon' else 'loài đề xuất',
        'body': form, 'abundance': abundance, 'diet': diet,
        'habitat': habitats, 'proposedLocations': sites,
        'adaptivePower': {'effect': power, 'limit': limit},
        'dailyLifeRole': use, 'relationshipWithPeople': relationship,
        'existingFamilyRef': existing, 'ancestorSeal': None,
        'origin': 'Sinh vật bản địa độc lập với 54 dòng Ấn Thú',
        'newCard': False, 'combatStats': None,
        'status': 'Tên, hình thể, năng lực và điểm phân bố là đề xuất; yêu cầu số lượng và ba dạng rồng phổ biến là chỉ dẫn người dùng.'
    })

add('DGN','dragon','Dragon — Rồng có cánh',
    'Bốn chân và một đôi cánh riêng; có nhiều kích thước trưởng thành, không mặc định mọi cá thể khổng lồ.',
    'Một trong ba dạng đông nhất; nhiều quần thể hoang và cộng đồng hợp tác với cư dân.',
    'Thịt, cá hoặc khẩu phần chăn nuôi phù hợp từng dòng; cần lượng thức ăn đáng kể.',
    'Thung lũng nhiều thức ăn, sườn núi có chỗ làm tổ, khu nuôi rộng gần tuyến vận tải.',
    ['W: Eldavar','W: Vaelun','W: Orvath','W: Namarai','L: Bạch Thạch — chỉ quần thể được chấp nhận','U: Cựu Đô — chỉ quần thể chịu được hắc ám'],
    'Bay mang tải và giữ năng lượng môi trường trong một cơ quan chuyên hóa; khả năng phóng lực tùy dòng, không mặc định tất cả phun lửa.',
    'Mang nặng làm giảm sức bay; dùng năng lực cần ăn và nghỉ. Cá thể nhỏ không kéo được tải của cá thể lớn.',
    'Chở hàng giữa các thành, cứu hộ và nâng vật liệu ở nơi đường bộ bị cắt. Các dòng điều khiển tốt nhiệt hoặc hơi nước có thể hỗ trợ xưởng nghề.',
    'Những cá thể giao tiếp và hiểu thỏa thuận là đối tác được thương lượng. Cá thể ít khả năng giao tiếp được huấn luyện phù hợp; không mặc định mọi con là gia súc.')

add('DRK','dragon','Drake — Tiểu long',
    'Bốn chân, không cánh, cỡ nhỏ đến vừa; cùng họ DRK đã có trong bản địa v01.',
    'Đông nhất trong các dạng rồng sống sát khu dân cư; vẫn có nhiều quần thể hoang.',
    'Động vật nhỏ, cá, trứng và thức ăn nuôi theo dòng; săn quá mức có thể làm giảm con mồi.',
    'Đồng cỏ, đồi, bìa rừng, chân núi và một số hang lớn.',
    ['W: Eldavar','W: Vaelun','W: Orvath','W: Sarqesh — sinh cảnh có nguồn thức ăn','W: Namarai','L: Lộc Uyển — quần thể được chấp nhận','U: U Sơn — quần thể chịu hắc ám'],
    'Cảm rung qua chân và định hướng bằng mùi; một số dòng có năng lực môi trường nhỏ, giữ mô hình thích nghi đã có.',
    'Chỉ cảm được rung gần qua nền liên tục; không phát hiện mọi nguy hiểm hoặc tìm được mọi người mất tích.',
    'Giữ đàn, tìm người, kéo xe nhẹ và hỗ trợ khảo sát đường hầm. Không chuyển toàn bộ Drake nhỏ thành rồng kéo tải nặng.',
    'Có giống nuôi phổ biến và quần thể hoang; có thể gây hại gia cầm nếu thiếu quản lý.',
    'races-and-native-fauna-v01-2026-11-27/world-populations.json#nativeFamilies.DRK')

add('WYV','dragon','Wyvern — Phi long hai chân',
    'Hai chân sau và hai chi trước biến thành cánh; móng cánh dùng bám vách, không có thêm đôi tay.',
    'Một trong ba dạng đông nhất; thường gặp dọc núi, bờ biển và các tuyến bay có điểm nghỉ.',
    'Cá, thú nhỏ và khẩu phần thịt nuôi; cần bãi săn hoặc nguồn thức ăn ổn định.',
    'Vách núi, bờ biển cao và đảo có luồng khí nâng.',
    ['W: Namarai','W: Orvath','W: Eldavar','W: Vaelun','L: Ngân Phong — quần thể được chấp nhận','U: U Sơn — quần thể chịu hắc ám'],
    'Cảm luồng khí và lượn rất tiết kiệm sức, cất cánh tốt ở địa hình có gió nâng.',
    'Khó mang tải nặng; bão, thương tích cánh hoặc thiếu chỗ đáp làm gián đoạn tuyến bay.',
    'Đưa thư, chở người trên chặng phù hợp, trinh sát và chuyển thuốc tới vùng khó tiếp cận.',
    'Được nuôi tại trạm bay; quần thể hoang bảo vệ tổ. Độc đuôi nếu phát triển sau chỉ thuộc một số nhánh, không là đặc điểm bắt buộc.')

add('WRM','dragon','Wyrm — Rồng thân rắn',
    'Thân dài, không chân và không cánh; dạng cơ bản sống trong nền đất hoặc những khoảng ngầm rộng.',
    'Hiếm, mật độ thấp; mỗi khu thích hợp chỉ có số ít cá thể.',
    'Con mồi dưới đất, xác hữu cơ và một phần vật chất giàu năng lượng; không sống chỉ bằng đá thường.',
    'Tầng đất sâu, hang lớn và một số lòng chảo khô.',
    ['W: Sarqesh','W: Krynd — tầng đất sâu có nguồn mồi','U: U Sơn'],
    'Dùng rung động làm rời nền đất quanh thân, tạo đường di chuyển qua lớp vật liệu tương đối mềm.',
    'Không xuyên tức thì qua mọi đá cứng; đào dài tốn năng lượng và có thể gây sụt nền.',
    'Đường đi cũ giúp lộ mạch nước hoặc khoáng, nhưng cư dân thường khoanh vùng tránh thay vì nuôi.',
    'Động vật hoang nguy hiểm khi bị chặn đường hoặc thiếu mồi.')

add('LND','dragon','Lindworm — Rồng hai chân không cánh',
    'Thân dài, một đôi chân trước khỏe, không cánh; dùng thân quấn để bám và đỡ trọng lượng.',
    'Hiếm, các quần thể cách xa nhau.',
    'Thú rừng, cá ở hang nước và động vật kích thước vừa.',
    'Rừng rễ lớn, khe núi ẩm và hang đá có lối rộng.',
    ['W: Vaelun','W: Orvath — đai rừng','U: Rừng Hóa Thạch'],
    'Bám nền và truyền lực co siết mạnh qua thân; lớp vảy có thể cứng lên khi ép sát nền khoáng thích hợp.',
    'Lúc tăng giáp di chuyển chậm; cần tiếp xúc nền và không duy trì lâu khi đói.',
    'Hiếm khi hợp tác kéo vật khỏi khe hoặc cứu sập; dấu vảy và đường trượt giúp người dẫn rừng nhận biết lãnh địa.',
    'Thường tránh người; không mặc định mọi cá thể đều được thuần dưỡng.')

add('AMP','dragon','Amphiptere — Rồng cánh không chân',
    'Thân dài không chân, một đôi cánh; đuôi có thể quấn khi nghỉ.',
    'Hiếm, chỉ gặp trên một số hành lang gió.',
    'Cá, chim nhỏ và sinh vật tầng không.',
    'Hẻm gió, vách biển và rìa đảo mây.',
    ['W: Namarai','W: Eldavar — hẻm núi','L: Vân Hải'],
    'Bẻ luồng gió sát thân để đổi hướng đột ngột khi bay.',
    'Chỉ tác động gần thân; không tạo hoặc dập được bão lớn.',
    'Lộ trình di cư là dấu hiệu khí lưu đổi mùa; ít nơi hợp tác với cá thể quen người để dẫn đoàn bay.',
    'Đa số sống hoang, nhạy với việc xâm phạm nơi nghỉ.')

add('LNG','dragon','Long — Rồng bay không cánh',
    'Thân dài, bốn chân, không cánh; bay nhờ cơ quan giữ và điều tiết linh lực.',
    'Hiếm, rải rác ở sinh cảnh có nguồn linh lực ổn định.',
    'Cá và các nguồn thức ăn phù hợp; hấp thu linh lực hỗ trợ năng lực nhưng không tự thay mọi nhu cầu sống.',
    'Hồ cổ, thung lũng nhiều sương và núi cao có nguồn linh lực.',
    ['L: Hồ Linh Kính','L: Ngân Phong','W: Orvath — hồ núi','W: Eldavar — thung lũng thích hợp'],
    'Nâng thân bằng linh lực, điều hướng hơi nước và dòng nước trong phạm vi hữu hạn.',
    'Nguồn yếu khiến bay thấp hoặc phải đáp; không gọi mưa tùy ý trên cả lục địa.',
    'Một số cộng đồng thương lượng để dẫn nước, bảo vệ hồ hoặc cứu người khi lũ.',
    'Thường là đối tác độc lập nếu có khả năng giao tiếp; không tự là thần, tổ tiên Long nhân hoặc thực thể mở cõi.')

add('HYD','dragon','Hydra — Rồng nhiều đầu',
    'Một thân nặng, nhiều cổ và đầu, bốn chân, không cánh; trong phân loại Ashborne đề xuất là một dạng họ rồng.',
    'Hiếm, quần thể nhỏ và lãnh địa rộng.',
    'Cá lớn, động vật đầm và xác; tái tạo làm nhu cầu thức ăn tăng mạnh.',
    'Đầm sâu, hồ có nhiều hang và vùng đất ngập nước ít người.',
    ['W: Vaelun — đầm sâu','U: Dạ Trạch'],
    'Các đầu phối hợp canh giữ và săn mồi; có thể tái tạo đầu bị mất khi còn sống và đủ dinh dưỡng.',
    'Tái tạo cần thời gian và thức ăn; tổn thương cơ quan sống còn vẫn gây chết. Không nhân đầu vô hạn ngay trong một nhát chém.',
    'Chủ yếu là loài cư dân phải học cách tránh hoặc quản lý lãnh địa; chưa thiết kế nghề nuôi phổ biến.',
    'Nguy hiểm khi bảo vệ ổ. Nhiều đầu không mặc định nhiều nhân cách hay khả năng nói.')

add('AQ-MANTA','water','Cá đuối chuông',
    'Thân dẹt, vây rộng, dưới bụng có các khoang rung hình chuông.',
    'Thường gặp theo đàn tại một số vịnh và vùng biển có nguồn thức ăn.',
    'Sinh vật phù du và động vật nhỏ trong nước.',
    'Vịnh có nước tương đối trong, thềm biển và rìa đảo.',
    ['W: Biển Nội Lục','W: bờ Namarai'],
    'Phát xung âm cảm nhận vật cản; khi hoảng, tạo một đợt ép nước ngắn để đẩy kẻ săn ra xa.',
    'Nhiễu âm lớn làm định hướng kém; xung ép nước không bảo vệ được cả con tàu.',
    'Cá thể quen người hỗ trợ tìm vật chìm và dẫn thợ lặn qua tuyến quen thuộc.',
    'Thường tránh đối đầu; đàn bị bao vây có thể làm bị thương người lặn.')

add('AQ-CORAL','water','San hô di động',
    'Tập đoàn nhiều nhánh sống trên một đế mềm có thể bò rất chậm.',
    'Phổ biến cục bộ ở biển ấm phù hợp; không trải đều mọi biển.',
    'Sinh vật phù du và vật chất lơ lửng.',
    'Rạn nông, đầm phá và bãi biển ấm ít sóng lớn.',
    ['W: Namarai','W: Biển Phương Nam — vùng ấm'],
    'Cả cụm đồng loạt đổi góc nhánh để dẫn dòng nước nhỏ và chuyển sang nơi có thức ăn, ánh sáng phù hợp.',
    'Di chuyển rất chậm, dễ chết khi nước bẩn hoặc nhiệt thay đổi quá mạnh.',
    'Tạo nơi trú cho cá nhỏ; cư dân có thể hướng cụm về những đoạn bờ cần giữ bùn cát.',
    'Dễ bị khai thác quá mức; cần tránh để cụm bò vào luồng tàu.')

add('AQ-STAR','water','Sao biển khâu thương',
    'Thân dẹt nhiều tay mềm, mặt dưới tiết sợi keo sống.',
    'Không quá hiếm tại một số bãi đá, nhưng số cá thể dùng chữa trị có giới hạn.',
    'Động vật đáy nhỏ và thức ăn giàu dinh dưỡng.',
    'Bãi triều, khe đá ngập và đầm nước mặn sạch.',
    ['W: bờ Namarai','W: bờ Biển Nội Lục'],
    'Sợi keo kéo mép vết thương nông lại và hỗ trợ cầm máu khi được đặt đúng cách.',
    'Cần giữ ẩm, cần ăn sau khi tiết keo; không mọc lại chi cho người, chữa độc toàn thân hoặc hồi sinh.',
    'Được các trạm cứu thương ven biển nuôi để sơ cứu, đi cùng kỹ năng của thầy thuốc.',
    'Dễ tổn thương khi ra khỏi nước lâu; không phải vật phẩm dùng vô hạn.')

add('AQ-SEAHORSE','water','Hải mã thủy tinh',
    'Cơ thể nhỏ có các mảng giáp trong mờ, đuôi quấn cỏ biển.',
    'Thường gặp cục bộ ở bãi cỏ biển lành mạnh.',
    'Giáp xác rất nhỏ và sinh vật trôi trong nước.',
    'Cỏ biển, đầm phá nước trong và vùng kín sóng.',
    ['W: Namarai','W: vịnh kín ở Đại dương Đông'],
    'Bẻ ánh sáng sát thân để hòa vào nước; khi theo đàn tạo ánh chớp giả làm kẻ săn đoán sai hướng.',
    'Không vô hình trong mọi điều kiện; nước đục và va chạm gần làm lộ vị trí.',
    'Được nuôi quan sát như chỉ dấu bãi cỏ biển đang khỏe; mảnh giáp rụng có thể dùng làm đồ khảm nhỏ.',
    'Dễ suy giảm khi bắt quá nhiều; không sản xuất thủy tinh hoặc khoáng quý vô hạn.')

add('SKY-CLOUDFISH','sky','Cá mây',
    'Thân thon, nhiều màng vây đón gió; có cơ quan cảm nhận linh lực giúp đàn giữ đội hình.',
    'Khá thường gặp tại những vùng mây thích hợp của Linh giới.',
    'Sinh vật nhỏ trong tầng không và vật chất hữu cơ theo gió.',
    'Rìa đảo mây và các hành lang khí lưu có nguồn thức ăn.',
    ['L: Vân Hải','L: Ngân Phong — đai mây'],
    'Cả đàn liên kết cảm nhận để chỉnh luồng khí sát vây và tránh kẻ săn theo nhóm.',
    'Tách đàn lâu khiến định hướng kém; bão mạnh vượt khả năng điều chỉnh.',
    'Người dẫn đường quan sát đường đàn bơi để nhận biết luồng khí ổn định; là nguồn mồi cho thú săn tầng cao.',
    'Là quần thể đã có khả năng tồn tại và được Linh giới chấp nhận; không tự mở cổng cho người đi theo.')

add('SKY-JELLY','sky','Sứa trời',
    'Túi thân nhẹ như chuông, nhiều tua; nổi bằng túi khí và cơ quan điều chỉnh sức nâng.',
    'Gặp theo mùa dọc một số bờ biển và vùng khí lưu ẩm.',
    'Sinh vật rất nhỏ theo gió và bụi hữu cơ; cần nước ngưng tụ để giữ cơ thể.',
    'Tầng không thấp trên biển ấm và thung lũng ẩm.',
    ['W: Biển Phương Nam — tầng không','W: bờ Namarai','W: Vaelun — thung lũng ẩm'],
    'Tích điện yếu từ khí lưu, phóng qua tua khi bị chạm; điều chỉnh độ nổi để đi theo tầng gió.',
    'Không tự bay ngược mọi gió; thiếu ẩm hoặc túi thân thủng sẽ rơi.',
    'Đàn đổi độ cao giúp người đi biển nhận biết thay đổi khí lưu; có thể gây nguy hiểm cho người bay khi tập trung dày.',
    'Có thể giữ khoảng cách an toàn để quan sát; chưa đề xuất nuôi làm nguồn điện hoặc phương tiện bay.')

add('SKY-THUNDER','sky','Chim sét — Thunderbird',
    'Chim lớn với lông dẫn và giữ điện, cơ thể chịu được phóng điện của chính nó.',
    'Ít, thường đơn lẻ hoặc theo cặp tại một số vùng có bão.',
    'Cá, thú nhỏ và con mồi ở địa hình núi; điện không thay thức ăn.',
    'Vách biển nhiều gió và đai núi thường có giông.',
    ['W: Orvath — bờ biển','W: núi phía bắc Eldavar','L: Ngân Phong — quần thể được chấp nhận'],
    'Tích điện từ môi trường giông rồi phóng một đợt ngắn để săn hoặc phòng vệ.',
    'Trời khô lặng lâu sẽ cạn điện; không tự tạo bão trên vùng rộng.',
    'Lộ trình và hành vi giúp người quan sát cảnh báo giông; cư dân giữ khoảng cách với tổ và tuyến săn.',
    'Đa số sống hoang; không mặc định biến thành thú cưỡi hoặc gia súc phổ thông.')

add('SKY-PHOENIX','sky','Phượng hoàng',
    'Chim lớn có lông giữ nhiệt và một hạch sống được bảo vệ trong ngực.',
    'Rất hiếm, vài quần thể nhỏ rải rác tại các vùng nhiệt thích hợp.',
    'Động vật nhỏ và nguồn dinh dưỡng giàu năng lượng; hấp thu nhiệt hỗ trợ tái tạo.',
    'Vành đai núi lửa có nơi trú, bãi đá ấm và hang thông thoáng.',
    ['W: Namarai','W: Sarqesh — vùng địa nhiệt có nguồn mồi'],
    'Khi bị thương nặng có thể thu cơ thể về trạng thái kén tro rồi tái tạo nếu hạch sống còn nguyên.',
    'Cần thời gian, nhiệt và dinh dưỡng; hạch bị phá thì chết. Không gọi lại linh hồn đã tan hoặc làm người chết sống lại.',
    'Lông rụng tự nhiên có thể giữ ấm ổ ấp hoặc vật phẩm; các cộng đồng bảo vệ nơi làm tổ.',
    'Hiếm và khó tiếp cận, không trở thành vật nuôi chữa mọi bệnh.')

add('SUB-WORM','underground','Giun cát',
    'Thân nhiều đốt mềm, không vảy rồng, vòng miệng có cấu trúc nghiền; không cùng họ Wyrm.',
    'Khá thường gặp ở một số bồn cát sâu, mật độ phụ thuộc nguồn mồi.',
    'Xác hữu cơ, rễ và động vật trong cát; cá thể lớn săn mồi vừa tầm.',
    'Tầng cát sâu và lòng chảo có mạch nước hoặc nguồn hữu cơ.',
    ['W: Sarqesh — các bồn cát thích hợp'],
    'Cảm rung và tiết dịch làm cát quanh thân trượt đi, tạo đường đào nhanh.',
    'Kém hiệu quả trong đá đặc hoặc nền ướt kết chặt; đi xa cần nguồn thức ăn.',
    'Đường cũ tạo nơi trú cho sinh vật nhỏ; người dẫn đoàn học nhịp di chuyển để tránh mất người và hàng.',
    'Có thể là mối nguy tuyến thương mại, không mặc định mọi cá thể khổng lồ.')

add('SUB-CRICKET','underground','Dế địa chấn',
    'Côn trùng đào hang có chân trước rộng, râu dài và các mảng cảm rung trên bụng.',
    'Thường gặp theo ổ tại một số tầng đất mềm.',
    'Nấm, rễ và động vật đất nhỏ.',
    'Đất ẩm, bìa mỏ và hốc đất ven hang.',
    ['W: Eldavar','W: Vaelun','W: Orvath — mùa và đai đất thích hợp'],
    'Phát nhịp rung dò khoảng rỗng gần đó và liên lạc qua nền đất.',
    'Không lập được bản đồ toàn bộ mỏ; nước chảy hoặc rung mạnh làm nhiễu.',
    'Thợ mỏ nuôi ổ quan sát để có thêm dấu hiệu nền thay đổi; vẫn cần người kiểm tra an toàn.',
    'Có thể phá rễ cây trồng khi số lượng tăng quá nhanh.')

add('SUB-FUNGUS','underground','Nấm đèn',
    'Cụm nấm bám nền, mạng sợi nối các tai phát sáng; không hình người và không tự đồng nhất với Nấm nhân.',
    'Phổ biến cục bộ ở hang có điều kiện thích hợp.',
    'Mùn hữu cơ và nguồn vật chất của hang; cần nền ẩm, không sống chỉ bằng phát sáng.',
    'Hang có mùn, khe đá ẩm và một số đoạn rừng hóa thạch ngầm.',
    ['W: Vaelun — hang ẩm','W: Eldavar — hang có mùn','U: Rừng Hóa Thạch — quần thể chịu hắc ám'],
    'Hấp thu và giữ một phần năng lượng môi trường để phát sáng; ánh sáng thay đổi khi nền sống bị xáo trộn.',
    'Không báo đúng mọi độc khí hoặc mọi nguy hiểm; cạn nguồn, khô hoặc hái quá mức sẽ tắt.',
    'Cư dân chăm cụm làm mốc đường và ánh sáng yếu trong hang; giúp phân giải vật hữu cơ.',
    'Là sinh vật hoang, chưa đặt thành chủng NPC mới; bào tử cần được quản lý ở nơi ở kín.')

add('SUB-ORE','underground','Bọ lọc quặng',
    'Bọ giáp dày có hàm nghiền và túi bụng tách hạt khoáng.',
    'Thường gặp cục bộ ở mạch khoáng có nền sống phù hợp.',
    'Mùn, nấm và hạt khoáng cần cho cơ thể; không tạo chất dinh dưỡng từ kim loại đơn thuần.',
    'Rìa mạch quặng, hang có mùn và khe đá ấm.',
    ['W: Eldavar — vành đai mỏ','W: Namarai — hang núi lửa đã nguội','U: Hắc Nham — khe có nguồn sống'],
    'Dịch miệng làm rời một số vật liệu bở; cơ thể tách hạt kim loại sẵn có khỏi vụn khoáng.',
    'Lọc chậm, kén loại khoáng và có cặn thải; không sinh kim loại từ hư không hoặc thay toàn bộ ngành luyện kim.',
    'Được nuôi quy mô nhỏ để xử lý vụn quặng phù hợp; thợ mỏ quan sát ổ để tìm dấu mạch khoáng.',
    'Có thể làm hỏng vật liệu hoặc lan vào kho nếu không quản lý.')

groups = [('dragon','Các dạng rồng'),('water','Sinh vật dưới nước'),('sky','Sinh vật bay trên trời'),('underground','Sinh vật dưới đất')]
counts = {g: sum(r['group'] == g for r in rows) for g,_ in groups}
assert counts == {'dragon':8,'water':4,'sky':4,'underground':4}
assert len({r['id'] for r in rows}) == 20
assert sum(r['existingFamilyRef'] is not None for r in rows) == 1
assert all(not r['newCard'] and r['combatStats'] is None and r['ancestorSeal'] is None for r in rows)

data = {
    'version':'2.0', 'date':'2026-11-27', 'status':'Bổ sung đề xuất theo yêu cầu; không phải bảng chỉ số combat hoặc danh sách canon đã duyệt toàn bộ.',
    'userRequirements': {
        'commonDragonForms':['Dragon','Drake','Wyvern'],
        'otherDragonForms':'Hiếm, rải rác trong thế giới; không phủ đều mọi vùng.',
        'additionalHabitats':['dưới nước','bay trên trời','dưới đất'],
        'maxSpeciesPerAdditionalHabitat':5,
        'skyClarification':'Người dùng xác nhận nhóm trên cao là sinh vật bay trên trời.'
    },
    'summary': {'designProfiles':20,'draconicForms':8,'commonDraconicForms':3,'rareDraconicForms':5,
                'waterSpecies':4,'skySpecies':4,'undergroundSpecies':4,'reusedDrakeFamily':1,
                'newDesignProfiles':19,'globalOfficialSpeciesCount':None},
    'policies': {
        'dragonClassification':'Các dạng đề xuất riêng cho Ashborne, không tuyên bố là danh mục rồng phổ quát cho mọi tác phẩm.',
        'counting':'Tám dạng rồng là cấp nhóm hình thể; không quy đổi thẳng thành tám loài sinh học. Mười hai loài còn lại có một hồ sơ mỗi loài, chưa nhân theo vùng.',
        'drakeReuse':'Dùng lại DRK hiện có; không cộng thêm một họ Drake vì đổi tên hoặc làm rõ vai trò.',
        'geographicSpread':'Chỉ phân bố tại sinh cảnh phù hợp; không bắt buộc mỗi vùng có đủ các loài hoặc một biến thể riêng.',
        'regionalVariants':'Thủy long, hải long, long quy hoặc rồng nhỏ nếu phát triển sau phải được xếp theo hình thể và sinh thái, không tự cộng thành họ mới chỉ vì tên.',
        'realmAccess':'Các vị trí nhiều cõi chỉ là phương án quần thể cư trú; không cho cá thể tự mở cổng. Quần thể Linh giới phải đủ sức và được cõi chấp nhận; quần thể Âm giới phải chịu được hắc ám.',
        'ancestors':'Không gán về 54 thủy tổ, không biến các dạng rồng thành tổ tiên mới của Long nhân hoặc mặc định thuộc năm tồn tại thời kỳ đầu.',
        'population':'Đông/thưa là thiết kế định tính, chưa có số dân hoặc xác suất xuất hiện.',
        'historicalDex':'541 vẫn chỉ là kho hồ sơ cũ có phân bố đã rút. Không cộng 19 vào 541 để công bố số loài chính thức.',
        'previousSuggestions':'Các gợi ý chat như Kelpie, Basilisk, Mandrake hoặc Đỉa hắc khí chưa tự được thêm nếu không có trong danh mục lần này.'
    },
    'references': [
        '../../Ashborne-Khung-Tam-Gioi-Da-Chot-2026-11-27.md',
        '../races-and-native-fauna-v01-2026-11-27/world-populations.json',
        '../races-and-native-fauna-v01-2026-11-27/dex-index.json'
    ],
    'entries':rows
}
(HERE/'native-catalog.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

lines = ['# Ashborne Rồng và sinh vật bản địa bổ sung đề xuất', '',
    'Ngày: 27/11/2026. Bổ sung **8 dạng rồng**, **4 loài dưới nước**, **4 loài bay** và **4 loài dưới đất**. Trong 8 dạng rồng có Drake dùng lại từ danh mục trước: tổng 20 hồ sơ, 19 hồ sơ mới. Tên, năng lực và phân bố cụ thể dưới đây là đề xuất.', '',
    'Dragon, Drake và Wyvern là ba dạng đông, có vai trò đáng kể trong đời sống theo yêu cầu người dùng. Năm dạng rồng còn lại hiếm, phân bố rải rác. Cách chia dạng dùng riêng cho Ashborne; dạng rồng là cấp hình thể, chưa tự đồng nghĩa một loài sinh học.', '',
    'Mỗi nhóm nước, trời và đất có 4 loài, không vượt giới hạn 5. Các dạng rồng bay, sống nước hoặc đào đất được tính ở nhóm rồng, không đếm lại trong ba nhóm kia.', '',
    '## 1 Nguyên tắc cư trú và sử dụng', '',
    'Tất cả là sinh vật bản địa độc lập với 54 dòng Ấn. Cùng một loài có thể sống ở nhiều vùng phù hợp; không tạo một biến thể cho mỗi quốc gia. Vị trí nhiều cõi là phương án quần thể cư trú, không cấp quyền qua cõi cho từng cá thể. Các quần thể Linh giới phải đủ sức và được cõi chấp nhận; các quần thể Âm giới phải chịu được hắc ám.', '',
    'Đông nhất trong họ rồng không có nghĩa mỗi gia đình đều nuôi được rồng. Thức ăn, chỗ ở, huấn luyện và cứu chữa tạo thành những nghề riêng. Cá thể có khả năng giao tiếp và hiểu thỏa thuận được xem xét như đối tác; không mặc định mọi dạng rồng đều có cùng trí tuệ hoặc địa vị pháp lý.', '',
    'Drake tiếp tục là họ DRK hiện có. Không tự gộp Long nhân vào họ rồng, thêm chủng NPC, thẻ Ấn hoặc thông số combat. Các tên chỉ môi trường như thủy long, hải long, long quy cần được xếp sau theo hình thể và sinh thái, thay vì tự làm tăng số họ.', '']
for n,(g,title) in enumerate(groups,2):
    lines.extend([f'## {n} {title}', ''])
    for x in [r for r in rows if r['group']==g]:
        lines.extend([f"### {x['name']}", '',
            x['body'], '',
            f"**Mức gặp:** {x['abundance']}", '',
            f"**Sinh cảnh:** {x['habitat']} Vị trí đề xuất: {'; '.join(x['proposedLocations'])}.", '',
            f"**Thức ăn:** {x['diet']}", '',
            f"**Năng lực:** {x['adaptivePower']['effect']} **Giới hạn:** {x['adaptivePower']['limit']}", '',
            f"**Vai trò và quan hệ với cư dân:** {x['dailyLifeRole']} {x['relationshipWithPeople']}", ''])
lines.extend(['## 6 Đếm hồ sơ và phạm vi cập nhật', '',
    'Đã thêm danh mục gồm 20 hồ sơ: 8 dạng rồng và 12 loài khác. Có 1 hồ sơ làm rõ Drake hiện có, nên số hồ sơ thiết kế mới là 19. Không tự cộng vào con số 541 cũ để công bố tổng số loài; số cũ gồm các phương án Mimic/Linh hỏa phủ mọi vùng đã bị rút và nhiều cấp phân loại khác nhau.', '',
    'Những gợi ý chat không có trong danh mục này vẫn là ý tưởng chưa tự thêm. Mỗi loài chỉ có một hồ sơ trong lần bổ sung, chưa tạo hàng loạt biến thể địa phương.', '',
    '- [Dữ liệu 20 hồ sơ](worldbuilding/native-expansion-v02-2026-11-27/native-catalog.json).',
    '- [Khung Tam Giới](Ashborne-Khung-Tam-Gioi-Da-Chot-2026-11-27.md).',
    '- [Bản địa và chủng tộc v01](Ashborne-Chung-Toc-Thich-Nghi-va-Sinh-Vat-Ban-Dia-De-xuat-v01.md).', '',
    'Các tài liệu cũ được bổ sung đường dẫn tham chiếu; bản sao trước chỉnh nằm tại `.backups/native-dragons-expansion-2026-11-27/`. Không sửa bản đồ, danh mục 54 Ấn hoặc code game.', ''])
REPORT.write_text('\n'.join(lines),encoding='utf-8')

(HERE/'README.md').write_text('''# Danh mục sinh vật bản địa bổ sung

Ngày 27/11/2026. Đọc `../../Ashborne-Rong-va-Sinh-Vat-Ban-Dia-Bo-Sung-De-Xuat-v02.md` và `native-catalog.json`.

- 8 dạng rồng: 3 phổ biến, 5 hiếm. Drake dùng lại họ DRK.
- 4 loài nước, 4 loài bay và 4 loài dưới đất. Không đếm lại rồng vào ba nhóm này.
- Tổng 20 hồ sơ, gồm 19 hồ sơ mới và 1 hồ sơ làm rõ Drake.
- Mỗi hồ sơ có hình thể, thức ăn, sinh cảnh, vị trí đề xuất, năng lực, giới hạn và vai trò đời sống.
- Chưa quy đổi thành tổng loài sinh học chính thức. Không cộng thẳng vào 541 hồ sơ lịch sử.
- `build_catalog.py` chỉ sinh các tệp của danh mục này, không sửa dữ liệu cũ hoặc code game.
''',encoding='utf-8')

print(json.dumps(data['summary'],ensure_ascii=False))
print('Created native-catalog.json, README.md and proposal report.')
