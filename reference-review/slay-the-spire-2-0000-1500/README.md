# Ghi chú thiết kế Slay the Spire 2 trong 15 phút đầu

Ngày ghi chú: 26 tháng 11 năm 2026. Phục vụ chuẩn bị hoàn thiện Ashborne.

Nguồn: [Slay The Spire 2 Gameplay Walkthrough Part 1 của Royal Gaming](https://www.youtube.com/watch?v=NhfIsNV_Oew), phạm vi **00:00 đến 15:00 tính từ đầu video**. Build hiển thị trong hình là v0.98.0, ngày 2026-03-05; ghi chú mô tả bản quay này, không khẳng định bản game hiện hành giống hệt.

**Điều đáng học nhất là cách game làm rõ quyết định và kết quả:** thông tin có chỗ cố định; luật mới được giải thích ngay lúc cần; mỗi hành động có phản hồi tức thời và dấu vết để đọc lại; thay đổi bài được xem trước rồi mới xác nhận. Phần 04:25–15:00 bổ sung nhiều mẫu quan trọng: Slippery, đòn nhiều hit, nghỉ và nâng cấp, di vật, elite, potion, cửa hàng, phản hồi thiếu năng lượng và bài Wound.

## Đọc bộ ghi chú

| Tài liệu | Dùng khi nào |
| --- | --- |
| [Nhật ký quan sát theo thời gian](NHAT-KY-QUAN-SAT.md) | Tìm từng cảnh, diễn biến, lựa chọn, phần thưởng và chi tiết mới; có link đến video. |
| [Phân tích UI UX tutorial và gameplay](PHAN-TICH-THIET-KE.md) | Xem cách bố trí, hệ thống bài, tương tác, ngữ pháp trạng thái, tutorial, art và nhịp chơi. |
| [Checklist chuẩn bị hoàn thiện Ashborne](CHECKLIST-ASHBORNE.md) | Chuyển bài học thành công việc và tiêu chí kiểm tra, có đối chiếu luật dự án hiện tại. |
| [Bộ ảnh đối chiếu](BO-ANH-DOI-CHIEU.md) | Tra bảng hình từng giây và ảnh 1920×1080 để phóng đọc. |

![Các mẫu giao diện và phản hồi đáng đối chiếu](TONG-QUAN.jpg)

## Phạm vi quan sát

Đã rà diễn biến bằng các bảng hình cách nhau một giây, từ mốc 0 đến 900, và phóng đọc những cảnh có luật hoặc UI đáng chú ý. Bộ ảnh mới có 901 mốc và 46 bảng hình, cùng ảnh chọn lọc. Bản soi cũ [00:00–04:25](../slay-the-spire-2-0000-0425/PHAN-TICH-UI-UX-TUTORIAL.md) được dùng đối chiếu phần đầu; bộ mới mở rộng toàn bộ phạm vi đến 15:00.

Mốc ghi chú là vị trí đối chiếu gần đúng, có thể lệch khoảng 1–2 giây do lấy mẫu và cắt đoạn; không dùng làm thời lượng animation hoặc đo input. Rà hình không xác nhận các chuyển động ngắn hơn khoảng lấy mẫu. Âm nhạc, chất lượng SFX và cảm giác điều khiển trực tiếp chưa được đánh giá. Không suy ra hitbox, cách hủy thao tác, controller, mobile hoặc lưu/khôi phục thật chỉ từ hình quay.

Các đoạn mang tên **Quan sát** mô tả video. Các phần **Nhận định** và **Đề xuất cho Ashborne** là phân tích thiết kế. Checklist chưa phải quyết định gameplay mới. Task này chỉ bổ sung tư liệu, không sửa code hoặc thay hồ sơ luật hiện hành.

## Những điều cần nhớ khi làm tiếp

1. Intent, HP/Khiên, trạng thái và sự kiện vừa xảy ra phải có vai trò riêng; một hàng icon không thay được cả bốn.
2. Hover bài phải giúp tính hành động hiện tại, gồm sát thương, phí và điều kiện; tooltip phải có ở cả lá và đối tượng nhận trạng thái.
3. Một tutorial tốt cần đặt người chơi vào tình huống có lý do dùng cơ chế. Video làm tốt giải thích theo ngữ cảnh, nhưng chưa chứng minh người mới đã hiểu sau khi bấm qua các hộp.
4. Nhận bài, nâng cấp bài, Enchant bài, Exhaust và bỏ bài cuối lượt là các thay đổi khác nhau; hình ảnh và câu chữ phải giữ được sự khác nhau đó.
5. Những hệ xuyên nhiều trận cần có dấu còn lại sau khi đổi màn: HP, vàng, di vật, potion, số bài. Ashborne còn phải làm rõ quân số, Quá tải và lượt Ấn xuyên thành.
6. Với Ashborne, ưu tiên thiết kế trạng thái chồng bài 4 giây trên mục tiêu, mana đang giữ, thứ tự thành phần và kết quả sai công thức. Đây là phần ref không thể dạy thay game mình.
