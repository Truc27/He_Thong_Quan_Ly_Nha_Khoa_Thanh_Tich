# Hướng dẫn sử dụng AI trong dự án

## 1. Nguyên tắc

- AI là công cụ hỗ trợ, không thay thế việc hiểu và kiểm tra code.
- Cung cấp đúng phạm vi app, luồng nghiệp vụ, cấu trúc hiện tại và lỗi cụ thể.
- Yêu cầu AI giải thích file nào cần tạo/sửa, vì sao và ảnh hưởng đến app khác.
- Không chấp nhận tự ý đổi kiến trúc, thư viện, model hoặc API nếu nhóm chưa thống nhất.

## 2. Không cung cấp cho AI

- Mật khẩu, token GitHub, secret key, thông tin đăng nhập.
- `.env` thật, dữ liệu bệnh nhân thật, hồ sơ sức khỏe hoặc giấy tờ cá nhân.
- Database thật hoặc ảnh chụp có thông tin định danh.

## 3. Quy trình dùng AI

1. Đưa yêu cầu và phần phân công liên quan.
2. Yêu cầu AI đọc file hiện có trước khi đề xuất sửa.
3. Giới hạn phạm vi sửa trong app/nhánh phụ trách.
4. Yêu cầu giải thích thay đổi và lệnh kiểm thử.
5. Tự chạy `python manage.py check`, test và kiểm tra giao diện.
6. Review diff trước khi commit; không commit code mà người phụ trách không hiểu.
7. Ghi nhận phần AI hỗ trợ theo yêu cầu báo cáo của môn học/nhóm.

## 4. Mẫu prompt

> Tôi phụ trách [N1/N2/N3/N4/N5], app [tên app]. Hãy đọc các file liên quan trước. Chỉ triển khai yêu cầu [mô tả]. Không sửa app khác nếu chưa giải thích lý do. Liệt kê file cần thay đổi, giải thích logic, rủi ro tích hợp và lệnh kiểm thử. Không tự thêm trường dữ liệu hoặc chức năng ngoài yêu cầu.
