# Ashborne — Bộ sprite UI v02

Hiện tại chỉ chuẩn bị sprite và tài nguyên để dựng demo web. Project Unity sẽ được tạo riêng về sau, tách khỏi dự án này.

## Thành phần giữ lại

- assets/png/: PNG nền trong suốt ở 1× và 2×.
- assets/svg/: nguồn vector để sửa hoặc xuất lại.
- assets/painted/: panel PNG vẽ tay.
- fonts/: ba TTF Ashborne Veil v0.3, OFL và thông tin nguồn.
- assets/manifest.json: danh mục, kích thước, pivot, trạng thái, vùng nội dung và border.
- design-tokens.json: màu, typography và khoảng cách của bộ UI.

Tổng: 375 asset logic, 374 SVG, 749 PNG, 3 font TTF. Trong đó có 17 hình logo nhận diện nhóm thẻ, loại hành động và tám họ vũ khí; mỗi hình có ba trạng thái. Tranh minh họa thẻ làm sau.

Bộ này không kèm project, prefab, scene hay mã C# Unity; không kèm trình xem HTML hoặc demo UI riêng. Prototype game hiện có được giữ nguyên.

## Dùng lại sau này

PNG và font độc lập với engine. Khi tạo project Unity mới, chép tài nguyên từ đây vào project đó và đặt chế độ import phù hợp. Không cần khôi phục project Unity mẫu đã dọn.

Kích thước trong manifest tính theo bản 1×. Bản @2x có chiều rộng/cao gấp đôi; nhân đôi mọi tọa độ pixel khi dùng bản đó. Border và contentInsets theo thứ tự trái, trên, phải, dưới; vùng chữ/tranh theo x, y, rộng, cao. Khi chuyển sang Unity, đổi thứ tự border sang trái, dưới, phải, trên.

Giữ riêng chữ và hình, dùng đúng Veil Regular / Medium / Italic và mang theo giấy phép font. PNG dùng alpha thẳng và sRGB. Các số liệu mẫu không thay đổi luật gameplay.

## Kiểm tra và khôi phục

verification.json xác nhận ảnh/font được giữ nguyên byte so với bản sao lưu, số lượng file và liên kết metadata.

Bản sao lưu đầy đủ đã được chuyển ra ngoài thư mục dự án:
C:\Users\Admin\Pictures\Saved Pictures\Card_Game_Backups\UI-sprites-only-20261129-230759

Thư mục removed/ trong bản sao lưu giữ các pack cũ, project Unity, bản đóng gói và file trung gian nguyên vẹn. sprite-snapshot/ giữ riêng ảnh/font trước khi dọn.
