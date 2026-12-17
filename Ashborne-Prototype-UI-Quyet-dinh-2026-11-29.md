# Ashborne — Nhật ký prototype UI và cảnh 2,5D

## Nguồn làm việc hiện hành

- Chỉ sửa trực tiếp prototype tại `prototype-v2/` theo yêu cầu mới nhất của người dùng. Không tạo các bản prototype có tên/phiên bản mới cho từng lần sửa.
- File chơi chính: `prototype-v2/dist/index.html`. File HTML cũ trong `outputs/Ashborne-Prototype-UI-v02-2026-11-29.html` được cập nhật cùng nội dung để liên kết đã bàn giao vẫn dùng được.
- Dùng file nhật ký này cho các lần sửa liên quan. Các mục lịch sử bên dưới không thay đổi trạng thái nguồn hiện hành.
- Bộ sprite nguồn tiếp tục ở `art/ui-sprites/ashborne-ui-v02-2026-11-29/`; dùng font Ashborne Veil v0.3. Chưa tạo minh họa thẻ. Không tạo project Unity; dự án Unity sẽ tách riêng sau.

## 30/11/2026 — Sửa theo phản hồi về prototype

1. Chuyển cảnh phẳng sang renderer 2,5D: mặt đất chiếu phối cảnh, sắp thứ tự sprite theo chiều sâu, bóng tiếp xúc và kiến trúc có các mặt khuất. Nhân vật vẫn là sprite 2D thử nghiệm, có 8 khung góc nhìn, khung chuyển động và thứ tự giáp/cape/vũ khí thay đổi theo hướng. Q/E hoặc nút đổi góc điều chỉnh camera trong khoảng quan sát; camera tự căn để nhân vật và HUD nằm trên khay bài. Đây là tạo hình prototype bằng canvas, chưa phải bộ sprite art sản xuất cuối cùng.
2. Chuyển Xuất quân, Thử đội hình, Thu hồi và Bổ sung vào hàng thao tác trên khay quân. Inspector chỉ giữ thông tin và cuộn theo phần không gian còn lại. Nút Xuất quân không còn nằm dưới khay.
3. Thắng cuộc công thành thật tự chuyển vào trận nội thành. Mô phỏng miễn phí vẫn kết thúc bằng báo cáo tại trại.
4. Bỏ hai panel thông tin hai bên phase 2. Chỉ số dùng icon/số gần nhân vật và dải tài nguyên trên màn hình; ý đồ địch ở gần quái.
5. Bài tự thân kéo lên vùng trống phía trên tay bài là dùng được, kể cả khi có nhiều địch.
6. Bài tấn công tự chọn nếu còn đúng một địch sống. Có nhiều địch thì phải thả vào đúng mục tiêu; thả vào vùng trống không tiêu bài/mana. Bài tự thân có thể mở đầu cường hóa, sau đó chọn mục tiêu cho lá tấn công đầu tiên.
7. Lượt địch phát từng hành động, có chuyển động và thông báo HP/Khiên; khóa thao tác bài trong lúc phát lượt. Địch thực hiện đúng ý đồ đã báo. Rùa Gương dựng Khiên ở lượt đầu rồi mới Húc Băng, không tự đổi lượt phòng thủ thành đánh thường.
8. Bỏ nền đặc và panel của khay, roster, các vùng tương tác và nút ở cả hai phase; giữ biểu tượng, chữ, cạnh nhận diện và trạng thái chọn. Khung thẻ và hộp thoại còn giữ nền để đọc luật.
9. Sửa trực tiếp nguồn chuẩn theo yêu cầu này, thay cho cách tạo bản riêng trước đó. Không sửa nội dung bộ quy tắc chung của dự án.

### Xác minh

- `npm test`: 34/34 kiểm thử đạt, gồm 40 chiến dịch (20 seed × 2 họ vũ khí), quy tắc kéo bài mới, đổi mục tiêu sau tiền tố tự thân, sự kiện Khiên/sát thương và camera không để sprite nằm dưới khay.
- Đã chạy thực tế: di chuyển quân trên ô được chiếu theo camera; nút Xuất quân nhận click ở 1920×870; thắng công thành tự vào phase 2; tải lại/tiếp tục; Khiên kéo vào vùng trống +9; Chém Tiến kéo vào vùng trống khi một quái gây 8; hai quái từ chối bài tấn công không chọn mục tiêu; thả đúng Vệ Binh Băng chỉ trừ 8 HP quái đó; Khiên dùng tự do khi hai quái; lượt Húc Băng trừ 9 HP; bình và chuyển sang boss.
- Kiểm tra trực quan ở 1920×870 và 1366×768; kiểm thử hình học camera thêm 900×650. Mô hình này vẫn ưu tiên desktop.
- Bản sao lưu trước sửa trực tiếp: `C:/Users/Admin/Pictures/Saved Pictures/Card_Game_Backups/Before-direct-prototype-fix-20261129/prototype-v2.zip` và `UI-preview.zip`. Bản thử UI cũ cũng được chuyển ra thư mục sao lưu này.
- Dựng lại: trong `prototype-v2/`, chạy `npm run build`; lệnh tự nhúng sprite/font vào cùng `dist/index.html`. Chạy nguồn: `npm start` tại cổng 4174.

## 29/11/2026 — Lịch sử ghép UI lần đầu

- Đã ghép pack UI vào bản riêng để tuân thủ quy tắc cũ không sửa code gốc. Bản lần đầu chỉ thay giao diện, chưa đổi cảnh 2D hoặc luật kéo bài.
- Bản này đã được thay thế bởi nguồn hiện hành theo yêu cầu sửa trực tiếp nêu trên. Sao lưu nguyên bản lần đầu vẫn ở `C:/Users/Admin/Pictures/Saved Pictures/Card_Game_Backups/Prototype-before-UI-20261129-231503/prototype-v2/`.
