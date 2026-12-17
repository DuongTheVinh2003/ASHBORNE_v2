from pathlib import Path
from collections import Counter
import json
import hashlib

HERE = Path(__file__).resolve().parent
WORLD = HERE.parent
ROOT = WORLD.parent
SOURCE = WORLD / 'native-expansion-v02-2026-11-27/native-catalog.json'
REPORT = ROOT / 'Ashborne-Rong-va-Sinh-Vat-Ban-Dia-v03.md'
data = json.loads(SOURCE.read_text(encoding='utf-8'))
original = data['entries']
assert len(original) == 20
entries = original[:8]

def dragon(code, name, body, food, habitat, places, power, limit, role, relationship):
    entries.append({
        'id':'NATIVE-'+code, 'group':'dragon', 'name':name, 'recordLevel':'nhóm rồng hoặc long thú',
        'body':body, 'abundance':'Hiếm; số ít quần thể rải rác tại sinh cảnh phù hợp.',
        'diet':food, 'habitat':habitat, 'proposedLocations':places,
        'adaptivePower':{'effect':power,'limit':limit},
        'dailyLifeRole':role, 'relationshipWithPeople':relationship,
        'existingFamilyRef':None, 'ancestorSeal':None,
        'origin':'Sinh vật bản địa độc lập với 54 dòng Ấn Thú',
        'newCard':False, 'combatStats':None,
        'status':'Đã thêm vào Dex thiết kế theo yêu cầu; chi tiết sinh học, năng lực và vị trí là phương án thiết kế.'
    })

dragon('SDR','Hải long — Sea Dragon / Sea Serpent',
    'Thân dài chuyên bơi, đuôi khỏe, các chi tiêu giảm hoặc thành vây; hô hấp thích hợp ở nước. Tách với Dragon ven biển vẫn có chân và cánh.',
    'Cá, động vật biển và nguồn mồi lớn; mật độ phụ thuộc lượng thức ăn.',
    'Biển sâu, rìa thềm biển và một số hồ lớn có nguồn mồi phù hợp.',
    ['W: Đại dương Đông','W: Biển Phương Nam','W: ngoài Namarai','U: Hắc Hải — quần thể chịu hắc ám'],
    'Điều chỉnh áp lực nước gần thân để tăng tốc, giữ thăng bằng và làm dịu một khoảng sóng nhỏ khi nổi.',
    'Không dập được bão trên cả vùng biển; săn và dùng lực đều cần hồi sức. Không mặc định mọi cá thể chịu được mọi độ sâu hay độ mặn.',
    'Một số cộng đồng ven biển hợp tác với cá thể quen thuộc để dẫn tàu qua vùng nước khó; nơi khác phải tránh lãnh địa.',
    'Đa số sống hoang; chưa thiết kế nghề nuôi đại trà. Có cá thể lớn nhưng chưa ấn định số đo hoặc ngang kích thước đảo.')

dragon('CTL','Coatl — Rồng lông vũ',
    'Thân dài phủ lông vũ, cánh có lông, không chân trong phương án Ashborne; khác Amphiptere vảy và cánh màng.',
    'Chim, cá, động vật nhỏ và thức ăn tùy sinh cảnh; linh lực hỗ trợ khả năng cảm nhận.',
    'Tầng tán rừng cao, thung lũng ẩm và một số rừng linh.',
    ['W: Vaelun — rừng cao','L: Thiên Diệp','L: Cổ Linh Lâm'],
    'Cảm biến động khí lưu qua lông; dải lông tích linh quang có thể phát tín hiệu định hướng ngắn giữa tán cây và sương.',
    'Cần nguồn lực nạp lại; không thấy mọi vật xuyên núi hoặc ra lệnh cho mọi loài chim.',
    'Cá thể hợp tác giúp dẫn đoàn qua tầng rừng, tìm đường trong sương; lông rụng được giữ làm vật báo luồng khí.',
    'Hiếm, khó tiếp cận. Tên Quetzalcoatl/Coatyl trên ảnh được dùng như gợi ý hình thể, không tự nhập thần linh hoặc tín ngưỡng có sẵn.')

dragon('COC','Cockatrice — Kê long',
    'Long thú có mỏ, mào, hai chân có vuốt, cánh và đuôi dài mang vảy; hình thể có đặc điểm chim, chưa chốt nguồn gốc lai.',
    'Hạt, động vật nhỏ và côn trùng; tùy dòng có thể thiên săn mồi.',
    'Bìa rừng khô, bụi đá và ruộng cũ ít người.',
    ['W: Eldavar — bìa rừng','W: Vaelun — miền khô','W: Sarqesh — vùng có cây bụi'],
    'Tuyến miệng tạo chất gây co cứng cơ tạm thời qua vết cắn hoặc cào bị nhiễm dịch.',
    'Cần tiếp xúc và đúng liều; nạn nhân không tự biến toàn thân thành đá chỉ vì nhìn thấy. Dùng độc liên tục làm tuyến cạn.',
    'Được chuyên gia nuôi với số lượng nhỏ để nghiên cứu dược chất; cư dân biết tránh ổ làm tổ.',
    'Không là gia cầm phổ thông. Không mặc định là hậu duệ của một Ấn mang hình chim hoặc rắn.')

dragon('SAL','Salamander — Hỏa tích',
    'Long thú nhỏ, bốn chân, không cánh, thân thấp với da giữ ẩm và lớp dịch bảo vệ; khác lớp giáp vảy của Drake.',
    'Động vật nhỏ, nấm và thức ăn phù hợp; nhiệt là nguồn hỗ trợ chứ không thay dinh dưỡng.',
    'Khe đá địa nhiệt, rìa lò cổ và đất núi lửa có nơi nghỉ mát.',
    ['W: Namarai','W: Sarqesh — điểm địa nhiệt','U: Hắc Nham — quần thể chịu hắc ám'],
    'Hút và giữ nhiệt trong cơ thể, tiết dịch chống bỏng rồi tỏa nhiệt có kiểm soát khi nghỉ.',
    'Có ngưỡng chịu nhiệt, cần nước và chỗ nguội; không bơi trong mọi dòng dung nham hoặc cung cấp nhiệt vô hạn.',
    'Một số nơi nuôi gần lò để phát hiện nhiệt tăng bất thường, giữ ấm vật liệu và hỗ trợ các công việc dùng nhiệt thấp.',
    'Hiếm và kén nơi sống. Không tự nhập các đặc tính của kỳ giông ngoài tự nhiên vào cơ thể fantasy này.')

entries.extend(original[8:])
for e in entries:
    e['recordLevel'] = 'nhóm rồng hoặc long thú' if e['group']=='dragon' else 'loài bản địa'
    e['status'] = 'Đã thêm vào Dex thiết kế theo yêu cầu; chi tiết năng lực và phân bố có thể tiếp tục điều chỉnh.'
    if e['id'] in ['NATIVE-DGN','NATIVE-DRK','NATIVE-WYV']:
        e['abundanceClass']='phổ biến'
    elif e['group']=='dragon':
        e['abundanceClass']='hiếm'
base = {e['id']:e for e in entries}

variants=[]
def variant(code,parent,name,realm,places,habitat,body,power,limit,role,alias=None):
    variants.append({
        'id':'NATIVE-VAR-'+code,'parentId':'NATIVE-'+parent,'parentName':base['NATIVE-'+parent]['name'],
        'name':name,'aliases':alias or [],'recordLevel':'biến thể rồng','realm':realm,
        'proposedLocations':places,'habitat':habitat,'body':body,
        'diet':base['NATIVE-'+parent]['diet'],
        'adaptivePower':{'effect':power,'limit':limit},'dailyLifeRole':role,
        'abundance':'Có thể sống tại nhiều vùng có cùng sinh cảnh; không suy số dân từ số biến thể.',
        'ancestorSeal':None,'newCard':False,'combatStats':None,
        'origin':'Nhánh thích nghi của họ rồng bản địa; không quy về 54 Ấn Thú.',
        'status':'Biến thể đã bổ sung vào Dex thiết kế; tên và đặc tính do Codex đề xuất theo yêu cầu nhiều biến thể.'
    })

# Dragon: 5 World, 2 Spirit, 1 Underworld.
variant('DGN-PLAIN','DGN','Dragon Đồng Nội','W',['Ashborne','Theryn'],'Đồng bằng có thức ăn và bãi đáp rộng.',
    'Ngực rộng, cánh dài, chân chịu lực tốt.',
    'Nén một luồng khí ngắn dưới thân khi cất và hạ cánh để đỡ tải, giảm va đập.',
    'Không nâng được tải vượt sức thân hoặc giữ khí đệm liên tục.',
    'Chở hàng giữa các thành, nâng vật liệu và cứu người ở nơi đường bộ bị cắt.')
variant('DGN-ARCTIC','DGN','Dragon Băng','W',['Hraevik','Veygard','Caldris'],'Bờ băng, đai núi tuyết và thung lũng lạnh.',
    'Vảy giữ nhiệt, màng cánh dày và bàn chân bám băng.',
    'Ngưng hơi ẩm thành lớp băng mỏng có kiểm soát, tạo điểm bám hoặc giữ lạnh hàng hóa.',
    'Cần hơi ẩm; lạnh cực đoan và đói vẫn gây suy kiệt, không sinh nước từ hư không.',
    'Cứu hộ băng tuyết và bảo quản thực phẩm trên tuyến vận tải lạnh.',['Arctic Dragon'])
variant('DGN-ASH','DGN','Dragon Lò Tro','W',['Nameri','Talun'],'Đất núi lửa có nguồn mồi và nơi làm tổ đã nguội.',
    'Vảy đen nâu, khe vảy tỏa nhiệt, cơ quan giữ nhiệt phát triển.',
    'Tích nhiệt rồi thở luồng nóng ổn định trong thời gian ngắn.',
    'Cần ăn, nghỉ và thoát nhiệt; không ở mãi trong dung nham hoặc thay mọi lò luyện.',
    'Hỗ trợ nung, sấy và vận chuyển qua vành đai núi lửa.')
variant('DGN-COAST','DGN','Dragon Hải Phong','W',['Namarai — bờ đảo','Iskareth — bờ biển'],'Vách biển có bãi săn và nguồn nước.',
    'Cánh dài chịu gió, cơ quan thải muối và túi giữ nước.',
    'Phun một màn sương nước sát thân để hạ nhiệt, giữ màng cánh và dập đám cháy nhỏ.',
    'Phải nạp nước; không hô hấp lâu dưới nước như Hải long hoặc dập cháy cả hạm đội.',
    'Cứu nạn ven biển và hỗ trợ các cảng, tàu gặp nạn.')
variant('DGN-DUNE','DGN','Dragon Cát','W',['Qadresh','Sulmara','Eshra'],'Miền khô có điểm nước và con mồi.',
    'Vảy sáng, cánh có nếp che mắt và khoang giữ ẩm.',
    'Tạo lớp khí lưu mỏng sát vảy để đẩy cát và giảm tích nhiệt khi di chuyển.',
    'Chỉ bảo vệ gần thân; cần nước và chỗ nghỉ, không phá được bão cát lớn.',
    'Chở hàng qua miền khô và tìm người bị kẹt tại rìa bão cát.')
variant('DGN-WHITESTONE','DGN','Dragon Bạch Thạch','L',['Bạch Thạch','Tịch Quang'],'Nền đá và thung lũng có nguồn linh quang ổn định.',
    'Vảy sáng có các mảng giữ linh quang; cơ thể và ý thức đủ sức cư trú ở cõi.',
    'Giữ linh quang rồi phát những dải sáng định hướng quanh đường bay.',
    'Cần nạp lại tại sinh cảnh; ánh sáng không mở cửa cõi hoặc ép Linh giới chấp nhận ai.',
    'Dẫn đường, báo hiệu trong sương và hỗ trợ cứu hộ tại nền đá khó đi.')
variant('DGN-FEY','DGN','Feydragon — Dragon Mộng','L',['Mộng Triều','Thiên Diệp'],'Tán rừng và các miền dư âm cảm giác mạnh.',
    'Kích thước nhỏ trong họ Dragon, cánh nhiều sắc; sức chịu linh lực và sự tập trung cao.',
    'Chiếu vài hình bóng sai lệch quanh thân để đánh lạc hướng kẻ săn hoặc báo hiệu.',
    'Ảnh ở phạm vi gần, không đọc hay điều khiển tâm trí; mất tập trung thì tan.',
    'Cá thể hợp tác giúp dẫn đường và che người bị thương trong lúc rút khỏi nguy hiểm.',['Feydragon','Fey Dragon'])
variant('DGN-NIGHT','DGN','Dragon Dạ Hành','U',['Cựu Đô','U Sơn'],'Vùng tối có nguồn mồi và chỗ trú đủ lớn.',
    'Vảy tối, cơ quan lọc hắc ám và giác quan tìm đường trong ánh sáng yếu.',
    'Giữ một phần hắc khí tiếp nhận rồi thải thành màn mờ sát thân để che chuyển động.',
    'Tích quá mức phải nghỉ và thải; vẫn cần ăn, không thanh lọc được cả miền hoặc miễn nhiễm mọi hắc ám.',
    'Hợp tác chở hàng, cứu hộ và hộ tống qua các tuyến tối nguy hiểm.')

# Drake: 6 World, 2 Spirit, 2 Underworld.
variant('DRK-GRASS','DRK','Drake Đồng Cỏ','W',['Ashborne','Theryn'],'Đồng cỏ và khu chăn thả có nguồn thức ăn.',
    'Chân chắc, ngực sâu, màu vảy hòa vào cỏ.',
    'Phát nhịp rung và tiếng trầm giúp đàn vật nuôi quen nó giảm hoảng loạn.',
    'Chỉ hữu hiệu với con vật đã quen; không khống chế mọi thú hoang hoặc dừng một cuộc tháo chạy lớn ngay lập tức.',
    'Giữ đàn và kéo xe nhẹ giữa làng, trạm.')
variant('DRK-ROOT','DRK','Drake Rễ Rừng','W',['Sylvar','Lorath','Duskell'],'Rừng có rễ lớn và đất ẩm.',
    'Thân linh hoạt, móng cong và các mảng cảm nhận dưới chân.',
    'Khi chạm rễ sống có thể cảm được hướng nước đang chuyển qua đoạn rễ gần đó.',
    'Cần tiếp xúc; không lập bản đồ toàn rừng hoặc tìm nước trong cây chết.',
    'Dẫn người tìm nguồn nước, tìm đường qua rừng và vận chuyển nhỏ.')
variant('DRK-CLIFF','DRK','Drake Núi Đá','W',['Vardask','Morcant','Qadresh — miền núi'],'Sườn đá có khe và gờ bám.',
    'Thân thấp, bàn chân bè có lớp vảy bám.',
    'Lớp đệm chân cứng mềm luân phiên để khóa vào gờ đá và giữ thân trên sườn dốc.',
    'Cần bề mặt có điểm bám; không trèo trên mọi vách kính hoặc chở quá tải.',
    'Đưa dụng cụ lên đèo và hỗ trợ người khảo sát, cứu hộ.')
variant('DRK-ICE','DRK','Drake Băng Giá','W',['Hraevik','Kryss','Nivar'],'Bờ băng và nền tuyết có nguồn mồi.',
    'Thân giữ nhiệt, móng bám băng và hơi thở nhiều ẩm.',
    'Kết tuyết thành một đoạn lối bám ngắn giữa những mặt băng sát nhau.',
    'Cầu nhỏ, ngắn và dễ tan; không nối các vực lớn hoặc bảo đảm nền băng bên dưới an toàn.',
    'Dẫn đoàn trên tuyết và hỗ trợ cứu người trượt băng.')
variant('DRK-SAND','DRK','Drake Cát Sâu','W',['Qadresh','Sulmara','Eshra'],'Cồn thấp và miền khô có sương theo mùa.',
    'Chân bè, vảy dẫn giọt nước vào các rãnh giữ ẩm.',
    'Gom sương ở khoảng gần thành giọt và giữ trong các khoang nhỏ.',
    'Phụ thuộc độ ẩm; không tạo nước giữa không khí khô kiệt hoặc cấp nước cho cả đoàn vô hạn.',
    'Đi cùng người dẫn đường và giữ nguồn nước dự phòng nhỏ.')
variant('DRK-BASALT','DRK','Drake Tro Đảo','W',['Nameri','Talun','Sairu'],'Đất bazan, hang nguội và vành đai nhiệt.',
    'Vảy dày có đường thoát nhiệt, chân chịu nền đá nóng.',
    'Hút một phần nhiệt bề mặt rồi tỏa dần ở nơi mát.',
    'Có ngưỡng tích nhiệt và cần hạ nhiệt; không chịu mọi dòng dung nham.',
    'Dẫn người qua nền còn ấm và hỗ trợ chuyển đồ ở rìa vùng phun trào.')
variant('DRK-STONE','DRK','Drake Thạch Linh','L',['Bạch Thạch','Cổ Linh Lâm'],'Đường đá và chân rừng có nguồn linh lực.',
    'Vảy có hạt khoáng, chân cảm rung; quần thể đủ sức và được cõi chấp nhận.',
    'Truyền lực qua chân để ép khép những khe đá rất nhỏ hoặc giữ mảnh đá lỏng tại chỗ trong chốc lát.',
    'Không sửa cột gãy, vực lớn hoặc giữ một công trình đang sập.',
    'Giúp dò và xử lý điểm trượt nhỏ trên đường đi, hỗ trợ thợ bảo trì.')
variant('DRK-HERB','DRK','Drake Linh Thảo','L',['Lộc Uyển','Bách Hoa'],'Đất trồng và bãi cỏ có dinh dưỡng, nước.',
    'Thân gọn, cơ quan giữ linh lực gần hầu, thích hợp ở vườn linh.',
    'Hơi thở kích thích hạt đang ngủ bắt đầu nảy mầm khi điều kiện nền đủ tốt.',
    'Không làm cây trưởng thành tức thì, phục hồi cây chết hoặc bỏ qua nhu cầu đất nước.',
    'Hợp tác với người chăm vườn, nhân giống cây và phục hồi bãi cỏ bị tổn hại.')
variant('DRK-BLACKROCK','DRK','Drake Hắc Nham','U',['Hắc Nham','U Sơn'],'Khe đá có nguồn mồi và nơi thải lớp vảy cũ.',
    'Lớp vảy khoáng giữ và cô lập phần hắc ám tiếp nhận.',
    'Kết phần hắc khí bám vào vảy thành một lớp giáp giòn rồi bong bỏ.',
    'Lớp giáp phải được thay; bão hòa vẫn gây tổn thương, mảnh thải cần tránh tiếp xúc tùy tiện.',
    'Kéo xe nhẹ và đi cùng người khảo sát vùng đá nhiễm hắc khí.')
variant('DRK-ECHO','DRK','Drake Vọng Âm','U',['Cựu Đô','Vực Câm'],'Đường đá và hang có nền truyền rung liên tục.',
    'Hàm và bàn chân có cơ quan giữ nhịp rung ngắn.',
    'Ghi lại một mẫu rung vừa tiếp nhận rồi tái phát ở đoạn nền gần để báo hiệu hoặc đánh lạc hướng.',
    'Chỉ giữ mẫu ngắn; không đọc ký ức người chết, truyền xuyên nền đứt hoặc phát âm xa trong vùng tắt tiếng.',
    'Giúp đoàn đi trong hang liên lạc qua mặt đất và giữ dấu đường vừa đi.')

# Wyvern: 5 World, 2 Spirit, 1 Underworld.
variant('WYV-COAST','WYV','Wyvern Bờ Biển','W',['Namarai — bờ đảo','Iskareth — bờ biển'],'Vách biển và tuyến đảo có điểm nghỉ.',
    'Cánh dài chống gió, móng bám vách và vảy thải muối.',
    'Tạo xung khí ngắn ở mép cánh để giữ thăng bằng khi gặp gió giật.',
    'Không chống được mọi bão; hàng hóa vẫn bị giới hạn bởi sức bay.',
    'Đưa thư, chở thuốc và cứu người giữa các đảo.')
variant('WYV-PASS','WYV','Wyvern Đèo Cao','W',['Vardask','Veygard','Caldris'],'Đèo cao, khí lạnh và vách núi nhiều luồng nâng.',
    'Ngực lớn, cánh chịu lạnh và lớp vảy giữ nhiệt.',
    'Nén rồi nhả khí quanh cánh để vượt một đoạn khí loãng hoặc nâng độ cao trong thời gian ngắn.',
    'Dùng liên tục gây kiệt sức; không bay vượt mọi độ cao hoặc mang tải như Dragon lớn.',
    'Nối các trạm đèo và đưa người, thuốc qua những đoạn đường bị tuyết chặn.')
variant('WYV-PLAIN','WYV','Wyvern Thảo Nguyên','W',['Theryn','Ashborne'],'Đồng bằng rộng và hành lang bay có trạm nghỉ.',
    'Thân gọn, cánh dài và các khoang điều tiết khí sát ngực.',
    'Giữ một lớp khí lưu thuận dọc thân khi bay đều để giảm hao sức.',
    'Phải giữ nhịp bay ổn định; đổi hướng gấp hoặc mang quá tải làm lớp khí tan.',
    'Đưa thư và chở hàng nhẹ trên các chặng dài.')
variant('WYV-DUST','WYV','Wyvern Bão Cát','W',['Dorvaan','Sulmara'],'Miền khô có vách đá làm tổ.',
    'Màng mắt dày, cánh có các dải tạo tĩnh điện yếu.',
    'Đẩy bụi khỏi mắt và mép cánh bằng điện tích cục bộ.',
    'Chỉ bảo vệ sát thân, không xóa bão cát; sương ẩm nặng làm hiệu quả giảm.',
    'Trinh sát rìa bão và chuyển tin qua các tuyến bụi cát.')
variant('WYV-ASH','WYV','Wyvern Tro Đảo','W',['Talun','Nameri'],'Rìa vùng tro bay có điểm nước và tổ an toàn.',
    'Màng cánh chịu bụi, đường thở lọc tro và túi tiết ẩm.',
    'Gắn tro quanh thân thành một màn mỏng phía sau để che đường bay hoặc báo dấu bằng vệt tro.',
    'Cần tro và nước; không vô hình, tro nóng hoặc đặc quá vẫn gây hại.',
    'Tìm đường và vận chuyển thuốc quanh vùng núi lửa đang bất ổn.')
variant('WYV-SILVER','WYV','Wyvern Ngân Phong','L',['Ngân Phong','Vân Hải'],'Hành lang gió và rìa đảo có nguồn linh lực.',
    'Cánh có những đường cảm khí lưu, tinh thần ổn định trong khí lưu linh.',
    'Để lại một vệt khí nâng ngắn giúp đồng loại bay ngay sau bám đúng nhịp.',
    'Chỉ hữu hiệu gần, tồn tại ngắn và tan trong gió hỗn loạn; không nâng cả đoàn quá sức.',
    'Dẫn đoàn bay giữa các đảo và giữ đội hình khi cứu hộ.')
variant('WYV-MIST','WYV','Wyvern Vân Uyên','L',['Vân Uyên','Biển Linh Quang'],'Tầng sương dày trên thủy vực linh.',
    'Màng cánh có cơ quan phát và nhận xung linh quang yếu.',
    'Phát xung qua sương để cảm vị trí vật cản gần.',
    'Không nhìn xuyên đá, phát hiện mọi sinh vật hoặc giữ khả năng khi nguồn lực đã cạn.',
    'Tìm người lạc sương và dẫn tuyến bay tầm gần ở nơi khó quan sát.')
variant('WYV-UMBRA','WYV','Wyvern U Sơn','U',['U Sơn','Băng Mộ — vách thích hợp'],'Vách núi tối có nguồn mồi và điểm trú.',
    'Cánh tối, lớp lọc hắc khí và khả năng bám vách trong ánh sáng yếu.',
    'Thải hắc khí đã tiếp nhận thành vệt mờ ngắn che đoàn đang bay sát sau.',
    'Dùng quá mức gây bão hòa; không bảo vệ người đi cùng khỏi mọi ảnh hưởng của Âm giới.',
    'Hộ tống và tiếp tế qua các tuyến núi tối; người cưỡi vẫn phải tự chịu được môi trường cõi.')

assert len(entries)==24 and len(variants)==26
assert Counter(v['group'] for v in entries)=={'dragon':12,'water':4,'sky':4,'underground':4}
assert Counter(v['parentId'] for v in variants)=={'NATIVE-DGN':8,'NATIVE-DRK':10,'NATIVE-WYV':8}
assert len({e['id'] for e in entries+variants})==50

data.update({
    'version':'3.0','date':'2026-11-27',
    'status':'Danh mục Dex thiết kế hiện hành cho phần bản địa bổ sung; nội dung tên, năng lực và phân bố là thiết kế có thể tinh chỉnh.',
    'sourceCatalogSha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'supersedes':'native-expansion-v02-2026-11-27/native-catalog.json',
    'summary':{
        'primaryProfiles':24,'dragonAndDragonkinGroups':12,'commonDragonGroups':3,'rareDragonGroups':9,
        'waterSpecies':4,'skySpecies':4,'undergroundSpecies':4,
        'commonDragonVariants':26,'variantsByGroup':{'Dragon':8,'Drake':10,'Wyvern':8},
        'dexDesignRecords':50,'additionalPrimaryGroupsSinceV02':4,'reusedDrakeFamily':1,
        'globalOfficialSpeciesCount':None
    },
    'entries':entries,'variants':variants
})
data['userRequirements'].update({
    'dragonReferenceScope':'12 nhóm rồng và long thú theo danh mục vừa thảo luận từ hai ảnh người dùng.',
    'manyVariantsForCommonDragons':True,
    'variantImplementation':'8 Dragon, 10 Drake, 8 Wyvern là số lượng triển khai do Codex đề xuất; chỉ dẫn người dùng là ba nhóm có nhiều biến thể.'
})
data['policies'].update({
    'dragonClassification':'12 nhóm rồng và long thú dùng cho Ashborne. Danh mục 8 nhóm trước được mở rộng bằng Hải long, Coatl, Cockatrice và Salamander.',
    'counting':'24 hồ sơ nền + 26 biến thể = 50 mục thiết kế. Nhóm hình thể và biến thể không cộng thành 50 loài sinh học độc lập.',
    'regionalVariants':'Arctic Dragon và Feydragon là hai nhánh Dragon có mã riêng. Long quy hoặc tên môi trường khác chưa tự được thêm nếu chưa có hồ sơ.',
    'manyVariants':'Biến thể dựa trên sinh cảnh và cách sống; cùng một biến thể có thể ở nhiều địa danh. Không phủ đủ mỗi vùng một biến thể.',
    'oldDrakeVariants':'10 nhánh Drake trong v03 là bộ đang sử dụng cho phần bản địa. 58 biến thể theo địa danh ở v01 là kho đề xuất cũ để đối chiếu, không tự cộng hoặc triển khai song song.',
    'historicalDex':'Không cộng 50 vào 541 hồ sơ lịch sử để công bố tổng loài. Drake dùng lại họ DRK, các Ấn Thú dưới nước đã có không được thêm trùng.',
    'size':'Chưa chốt kích thước số học, kích thước ngang đảo hoặc tăng kích thước các Ấn Thú trong lần bổ sung này.'
})
data['referenceInterpretations']={
    'files':['../reference/dragon-types/user-reference-01.png','../reference/dragon-types/user-reference-02.png'],
    'ChineseDragonAndLungDragon':'NATIVE-LNG',
    'SeaSerpentAndSeaDragon':'NATIVE-SDR',
    'QuetzalcoatlAndCoatylVisualDirection':'NATIVE-CTL',
    'ArcticDragon':'NATIVE-VAR-DGN-ARCTIC',
    'Feydragon':'NATIVE-VAR-DGN-FEY',
    'Hydra':'Giữ dạng nhiều đầu đã mô tả trong Ashborne; không theo hình một đầu ở ảnh thứ nhất.',
    'artScope':'Chỉ tham khảo hình thể. Không thay chuẩn art chung hoặc tạo ảnh mới.'
}
data['references']=[
    '../../Ashborne-Khung-Tam-Gioi-Da-Chot-2026-11-27.md',
    '../native-expansion-v02-2026-11-27/native-catalog.json',
    '../races-and-native-fauna-v01-2026-11-27/world-populations.json',
    '../reference/dragon-types/sources.json'
]
(HERE/'native-catalog.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

index=[]
for e in entries:
    index.append({
        'id':e['id'],'name':e['name'],'recordLevel':e['recordLevel'],'group':e['group'],
        'ancestorSeal':None,'existingFamilyRef':e['existingFamilyRef'],
        'source':'native-catalog.json','sourceRef':'entries:'+e['id']
    })
for v in variants:
    index.append({
        'id':v['id'],'name':v['name'],'recordLevel':'biến thể rồng','parentId':v['parentId'],
        'realm':v['realm'],'ancestorSeal':None,'source':'native-catalog.json','sourceRef':'variants:'+v['id']
    })
(HERE/'native-dex-index.json').write_text(json.dumps({
    'version':'3.0','status':'Chỉ mục phần bản địa bổ sung hiện hành, không phải tổng Dex toàn thế giới.',
    'recordCount':50,'primaryProfiles':24,'variantProfiles':26,'officialSpeciesCount':None,'entries':index
},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

lines=['# Ashborne Rồng và sinh vật bản địa', '',
    'Cập nhật 27/11/2026. Đã bổ sung vào Dex thiết kế **12 nhóm rồng và long thú**, **4 loài dưới nước**, **4 loài bay** và **4 loài dưới đất**. Ba nhóm rồng phổ biến có thêm **26 biến thể**: Dragon 8, Drake 10, Wyvern 8. Đây là 24 hồ sơ nền và 26 hồ sơ biến thể, không phải kết luận có 50 loài sinh học.', '',
    'Yêu cầu của người dùng là giữ Dragon, Drake và Wyvern đông, hữu ích, có nhiều nhánh thích nghi; các dạng rồng khác hiếm, rải rác. Số nhánh cụ thể, tên và đặc tính dưới đây là thiết kế triển khai có thể tinh chỉnh. Bộ 8 nhóm trước được mở rộng bằng Hải long, Coatl, Cockatrice và Salamander.', '',
    '## 1 Nguyên tắc áp dụng', '',
    'Sinh vật bản địa không tự quy về 54 thủy tổ. Mỗi nhóm nước, trời và đất có 4 loài, trong giới hạn tối đa 5. Rồng sống dưới nước, bay hoặc đào đất chỉ tính ở nhóm rồng, không đếm lại vào ba nhóm ấy.', '',
    'Biến thể dựa vào sinh cảnh và cách sống, không dựa đơn thuần vào biên giới quốc gia. Một biến thể có thể ở nhiều nơi phù hợp. Phân bố nhiều cõi chỉ là các quần thể cư trú: Linh giới cần cơ thể, tinh thần đủ mạnh và sự chấp nhận; Âm giới cần chịu được hắc ám. Không cho rồng hoặc người cưỡi tự mở cổng.', '',
    'Drake dùng lại họ DRK. Mười nhánh hiện tại là bộ Drake đang sử dụng trong phần bổ sung; 58 mẫu theo địa danh ở v01 giữ để đối chiếu, không cộng song song. Các Ấn Thú dưới nước đã có không thêm trùng hoặc tự tăng kích thước. Không thay danh mục chủng tộc, thẻ, chỉ số và code game.', '',
    '## 2 Danh sách nhóm và loài', '',
    '| Nhóm | Hồ sơ | Mức triển khai |','| --- | --- | --- |']
for e in entries:
    cat={'dragon':'Rồng / long thú','water':'Dưới nước','sky':'Bay trên trời','underground':'Dưới đất'}[e['group']]
    density=e.get('abundanceClass',e['abundance'])
    lines.append(f"| {cat} | {e['name']} | {density} |")
lines.extend(['','## 3 Hồ sơ nền',''])
for e in entries:
    lines.extend([f"### {e['name']}",'',e['body'],'',f"**Mức gặp:** {e['abundance']}",'',
        f"**Sinh cảnh:** {e['habitat']} **Vị trí đề xuất:** {'; '.join(e['proposedLocations'])}.",'',
        f"**Thức ăn:** {e['diet']}",'',f"**Năng lực:** {e['adaptivePower']['effect']}",'',
        f"**Giới hạn:** {e['adaptivePower']['limit']}",'',
        f"**Vai trò và quan hệ với cư dân:** {e['dailyLifeRole']} {e['relationshipWithPeople']}",''])
lines.extend(['## 4 Các biến thể rồng phổ biến','',
    'Arctic Dragon nằm ở nhánh Dragon Băng; Feydragon nằm ở nhánh Dragon Mộng. Hai tên trong ảnh có hồ sơ biến thể, không cộng thành nhóm rồng thứ 13 hoặc 14. Quần thể Feydragon có thể hiếm dù nhóm Dragon nói chung đông.', ''])
for parent in ['DGN','DRK','WYV']:
    sub=[v for v in variants if v['parentId']=='NATIVE-'+parent]
    lines.extend([f"### {base['NATIVE-'+parent]['name']} — {len(sub)} biến thể",'',
        '| Biến thể | Cõi và nơi sống đề xuất | Năng lực thích nghi | Giới hạn | Ích lợi |',
        '| --- | --- | --- | --- | --- |'])
    for v in sub:
        lines.append(f"| {v['name']} | {v['realm']}: {'; '.join(v['proposedLocations'])} | {v['adaptivePower']['effect']} | {v['adaptivePower']['limit']} | {v['dailyLifeRole']} |")
    lines.append('')
lines.extend(['## 5 Tham chiếu và chỉ mục','',
    '- [Dữ liệu 24 hồ sơ nền và 26 biến thể](worldbuilding/native-expansion-v03-2026-11-27/native-catalog.json).',
    '- [Chỉ mục 50 mục thiết kế](worldbuilding/native-expansion-v03-2026-11-27/native-dex-index.json).',
    '- [Ảnh tham khảo thứ nhất](worldbuilding/reference/dragon-types/user-reference-01.png).',
    '- [Ảnh tham khảo thứ hai](worldbuilding/reference/dragon-types/user-reference-02.png).',
    '- [Khung Tam Giới](Ashborne-Khung-Tam-Gioi-Da-Chot-2026-11-27.md).', '',
    'Các ảnh chỉ tham khảo hình thể. Hải long/Sea Serpent và Coatl được nhóm theo phương án vừa thảo luận; chưa nhập nguyên nguồn gốc thần thoại của tên tham chiếu. Hydra giữ dạng nhiều đầu. Chưa tạo art mới.', '',
    'Con số 541 cũ là kho hồ sơ lịch sử có phần phân bố đã rút. Không cộng trực tiếp với 50 mục ở đây để công bố tổng số loài. Mức hồ sơ gồm nhóm hình thể, loài và biến thể phải được giữ riêng.', '',
    'Bản trước của các tài liệu được cập nhật đường dẫn nằm tại `.backups/native-dex-v03-before-update-2026-11-27/`. Bộ v02 giữ nguyên dữ liệu để tra cứu lịch sử; dùng chỉ mục v03 cho phần bổ sung hiện tại.',''])
REPORT.write_text('\n'.join(lines),encoding='utf-8')

(HERE/'README.md').write_text('''# Dex bản địa bổ sung hiện hành

Ngày 27/11/2026. Bản v03 thay bộ bổ sung v02.

- 12 nhóm rồng/long thú: Dragon, Drake, Wyvern phổ biến; 9 nhóm còn lại hiếm.
- 4 loài dưới nước, 4 loài bay, 4 loài dưới đất.
- Dragon 8, Drake 10, Wyvern 8 biến thể: tổng 26.
- 24 hồ sơ nền + 26 biến thể = 50 mục thiết kế, không quy thành 50 loài sinh học.
- Drake dùng lại họ DRK; 58 mẫu Drake theo địa danh v01 là lịch sử tham khảo, không cộng song song.
- Arctic Dragon và Feydragon đã có mã biến thể trong Dragon.
- Không thay 54 Ấn, thêm thẻ, sửa chỉ số, code game hoặc tạo art.

`native-catalog.json` lưu đầy đủ hồ sơ. `native-dex-index.json` là chỉ mục tra cứu của phần bổ sung.
Đọc `../../Ashborne-Rong-va-Sinh-Vat-Ban-Dia-v03.md` để xem bản trình bày.
`build_catalog.py` đọc dữ liệu v02 đã lưu và chỉ sinh các tệp v03 cùng con trỏ hiện hành; không chạy script mẫu v01/v02 để thay dữ liệu mới.
''',encoding='utf-8')

(WORLD/'native-catalog-current.json').write_text(json.dumps({
    'version':'3.0','date':'2026-11-27','scope':'Phần sinh vật bản địa bổ sung; không phải tổng Dex của thế giới.',
    'catalog':'native-expansion-v03-2026-11-27/native-catalog.json',
    'index':'native-expansion-v03-2026-11-27/native-dex-index.json',
    'report':'../Ashborne-Rong-va-Sinh-Vat-Ban-Dia-v03.md',
    'summary':data['summary']
},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(data['summary'],ensure_ascii=False))
