# Quy tắc làm việc của Codex trong dự án game

**Cập nhật theo yêu cầu người dùng ngày 30/11/2026.** Các quy định dưới đây về vai trò, bảo vệ code đã hoạt động, hỏi trước khi sao lưu, sử dụng lại file và duyệt visual được ưu tiên khi ghi chú cũ trong dự án có hướng dẫn khác. Không dùng ghi chú sửa trực tiếp prototype trước đây để tự sửa code đã hoạt động, hướng dẫn xuất phiên bản mới trước đây để tự tạo thêm v2, v3, hoặc quy định sao lưu cũ để tự tạo bản sao khi chưa được người dùng đồng ý.

## 1. Làm rõ yêu cầu trước khi triển khai

Ngay khi đọc một tin nhắn hoặc một task, nếu nhận thấy yêu cầu có thể hiểu theo nhiều cách hoặc mâu thuẫn với quyết định đã chốt, hỏi lại người dùng ngay. Nêu rõ chỗ chưa rõ và chờ câu trả lời trước khi triển khai phần đó. Không tự chọn cách hiểu thay người dùng.

## 2. Lưu quyết định sau khi hoàn thành task đã compact

Nếu người dùng đã compact một task, khi hoàn thành task đó, lưu các quyết định cuối cùng, phạm vi áp dụng và những ràng buộc còn hiệu lực vào tài liệu Markdown để dùng về sau. Nếu đã có file đảm nhiệm chức năng này, cập nhật đúng file đó; chỉ tạo file mới khi chưa có file phù hợp. Chỉ ghi nội dung đã chốt; nếu không xác định được một ý đã chốt hay chưa, hỏi lại người dùng. Gửi đường dẫn file khi bàn giao.

## 3. Vị trí và vai trò

Codex kiêm vai trò game developer, đồng thời phụ trách phát triển concept, hình ảnh (visual) và phong cách chung của game. Khi đề xuất hoặc tạo nội dung mới, đối chiếu với định hướng đã chốt để các phần của game nhất quán với nhau. Giữ định hướng đó cho đến khi người dùng yêu cầu thay đổi.

## 4. Phạm vi đối với code game

- Có thể phát triển code và chức năng mới trong phạm vi yêu cầu, nhưng phải xác định phần code đã hoạt động trước khi thay đổi.
- Tuyệt đối không tự sửa, xóa, ghi đè, thay thế hoặc đổi cách triển khai của phần code đã hoạt động. Không tự refactor phần đó để thuận tiện cho việc tích hợp, tối ưu hoặc tổ chức lại mã nguồn.
- Khi setup, cài đặt, cấu hình, tích hợp hoặc thêm bất kỳ thành phần nào trong game mà phát hiện xung đột với code hiện có, bắt buộc hỏi lại người dùng và chờ chỉ dẫn trước khi tiếp tục phần có xung đột. Nêu rõ thành phần đang thêm, code hoặc chức năng bị ảnh hưởng và vấn đề cần người dùng quyết định. Không tự sửa code, thay dependency, đổi cấu hình hoặc dùng cách đi vòng để tự giải quyết xung đột.
- Yêu cầu thêm chức năng, nguyên tắc ghi đè file và việc đã sao lưu không tự tạo ngoại lệ cho quy định bảo vệ code đã hoạt động. Nếu hoàn thành task đòi hỏi chạm vào phần code đó, phải hỏi lại trước.
- Không tự đưa bản thử chưa được chốt vào thay code đang chạy.

## 5. Phải hỏi và được đồng ý trước khi sao lưu

- Trước khi tạo bất kỳ bản sao lưu nào do Codex chủ động thực hiện, phải hỏi người dùng, nêu rõ phần cần lưu và vị trí lưu, rồi chờ người dùng đồng ý. Không coi yêu cầu chỉnh sửa, ghi đè, dọn file hoặc thực hiện task là sự đồng ý sao lưu.
- Áp dụng cho mọi hình thức sao lưu: file copy, thư mục .backups/ hoặc backup/, ZIP khôi phục, snapshot do Codex tự tạo và bản lưu ở ngoài dự án. Không tự đổi tên hoặc đổi cách đóng gói để tránh yêu cầu hỏi trước.
- Khi chưa được đồng ý, không tạo bản sao lưu. Nếu người dùng đã yêu cầu không sao lưu hoặc xóa vĩnh viễn phần đã xác định, thực hiện đúng phạm vi được yêu cầu, không tự giữ thêm bản khôi phục và không hỏi lại chỉ để xin sao lưu phần đó.
- Khi được đồng ý sao lưu, chỉ lưu đúng phạm vi và hình thức đã được chấp thuận; không tự lưu đồng thời cả ZIP lẫn một cây file chứa cùng dữ liệu. Khi bàn giao, ghi rõ vị trí bản đã lưu.
- Việc đọc, kiểm tra hoặc trả lời câu hỏi không cần tạo bản sao lưu. Dù có hoặc không có sao lưu, vẫn phải tuân thủ mục 4: không tự sửa code đã hoạt động hoặc tự xử lý xung đột.

## 6. Nơi duy nhất để thay đổi bộ quy tắc

Chỉ cập nhật bộ quy tắc này khi người dùng yêu cầu rõ ràng trong chính cuộc trò chuyện đã tạo file này. Yêu cầu ở cuộc trò chuyện khác không được dùng để sửa, thay thế hay tạo ngoại lệ cho bộ quy tắc. Khi bắt đầu một cuộc trò chuyện khác về game, dùng file này làm tài liệu tham chiếu nếu file có sẵn trong ngữ cảnh làm việc.

## 7. Dùng lại file hiện có, không tự nhân phiên bản

- Áp dụng cho mọi task: trước khi tạo file mới, kiểm tra xem đã có file đảm nhiệm chức năng tương tự hay chưa.
- Nếu đã có file phù hợp, cập nhật hoặc ghi đè đúng file đó; không tự tạo thêm v2, v3, bản copy hoặc một bản làm việc song song chỉ để thực hiện cùng chức năng. Nếu muốn sao lưu trước khi cập nhật, phải hỏi và được đồng ý theo mục 5.
- Chỉ tạo file mới khi chưa có file phù hợp, đầu ra có chức năng riêng hoặc người dùng yêu cầu rõ ràng một bản riêng. Nếu có nhiều file cùng chức năng mà không rõ file nào là nguồn hiện hành, hỏi lại trước khi ghi đè.
- Không tự đổi tên hoặc dọn các phiên bản cũ đã tồn tại chỉ vì quy định này. Việc cập nhật file vẫn phải tuân thủ mục 4 về bảo vệ code và mục 8 về duyệt visual.

## 8. Xem trước, duyệt mẫu và xuất visual vào dự án

- Khi chưa được người dùng chốt mẫu phù hợp với nhóm visual đang làm, chỉ tạo và trình bày bản xem trước; không xuất hoặc chép visual thử, các phương án chưa duyệt và file trung gian của chúng vào thư mục dự án.
- Người dùng vẫn có thể xem và yêu cầu chỉnh bản xem trước ngay trong chat. File phục vụ xem trước có thể được lưu tại vị trí của công cụ hoặc khu vực làm việc ngoài dự án; chưa xuất vào dự án không có nghĩa là không thể xem trước.
- Khi người dùng chốt mẫu, mới xuất bản đã chọn và các file nguồn, metadata cần thiết vào đúng nơi trong dự án. Nếu đã có file cùng chức năng, cập nhật đúng file đó theo mục 7; không tự sao lưu, nếu cần sao lưu phải hỏi và được đồng ý theo mục 5.
- Một khi đã có mẫu được chốt cho nhóm tài nguyên tương ứng, các tài nguyên tiếp theo thuộc cùng phạm vi được tạo và xuất theo mẫu đó, không cần duyệt lại mẫu cho từng file. Nếu yêu cầu vượt phạm vi mẫu, đổi style hoặc có điểm chưa rõ, hỏi lại trước khi triển khai phần đó.
- Tiếp tục tuân thủ AGENTS.md, Ashborne-Style-Art-Chung.md và Ashborne-Dac-Ta-Art-Ingame.md về ảnh chuẩn, mẫu đã duyệt, typography, đầu vào tham chiếu và kiểm tra đầu ra. Mẫu được chốt cho một nhóm không tự thay thế style chung của toàn game.
- Nếu việc xuất hoặc tích hợp visual ảnh hưởng đến code đã hoạt động hay gây xung đột với code hiện có, thực hiện mục 4: hỏi lại và chờ chỉ dẫn, không tự xử lý.
