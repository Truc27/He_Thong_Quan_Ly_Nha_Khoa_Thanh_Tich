# Phân công chức năng nhóm

## 1. Luồng nghiệp vụ duy nhất

**Đặt lịch (N1) → Xác nhận (N1) → Check-in (N3) → Bác sĩ khám (N3) → Hóa đơn và thu tiền (N4) → Báo cáo (N4).**

Đây là luồng chính nhóm tập trung triển khai. Không tự mở rộng thành nhiều luồng độc lập khi chưa được nhóm/giảng viên thống nhất.

## 2. Vai trò và phạm vi

| Thành viên | Phạm vi phụ trách | App/thư mục phối hợp |
|---|---|---|
| N1 | Đặt lịch, kiểm tra thông tin lịch hẹn và xác nhận lịch | `appointments/` |
| N2 | Nền tảng đăng nhập/xác thực và hồ sơ bệnh nhân | `accounts/`, `patients/`; phối hợp `core/` |
| N3 | Check-in/tiếp nhận và bác sĩ khám | `examinations/`; phối hợp `appointments/` |
| N4 | Hóa đơn, ghi nhận thu tiền và báo cáo | `billing/`, `reports/` |
| N5 | Dữ liệu cấu hình: dịch vụ, bác sĩ, lịch làm việc, tài khoản; triển khai web | `clinic/`, cấu hình triển khai; phối hợp `accounts/` khi liên quan tài khoản/quyền |

## 3. Ranh giới phối hợp

- `accounts/` xử lý xác thực/đăng nhập và phần nền tảng tài khoản do N2 phụ trách.
- N5 quản lý dữ liệu cấu hình và phối hợp với N2 nếu có yêu cầu về tạo/cấu hình tài khoản nhân viên hoặc vai trò. Không tự ý sửa luồng xác thực mà chưa thống nhất với N2.
- `patients/` do N2 phụ trách; các trường liên quan danh mục cấu hình cần trao đổi với N5.
- `appointments/` là phần giao nhau giữa N1 và N3: N1 phụ trách đặt/xác nhận; N3 phụ trách nhận bệnh nhân/check-in. Hai bên phải thống nhất trạng thái lịch và cách bàn giao dữ liệu.
- `examinations/` do N3 phụ trách. `billing/` và `reports/` do N4 phụ trách.
- `core/` chỉ chứa tiện ích/quy tắc thật sự dùng chung; không dùng làm nơi chứa tất cả chức năng chưa biết đặt ở đâu.

## 4. Luật tích hợp

1. Người phụ trách app là người tạo nhánh và Pull Request cho phần đó.
2. Nếu sửa file thuộc app người khác, trao đổi trước và thêm người phụ trách vào review.
3. Trước khi tạo model hoặc đổi tên trường dữ liệu, thống nhất với các app phụ thuộc.
4. Không tạo model trùng lặp cho cùng một dữ liệu (ví dụ bác sĩ, dịch vụ, lịch làm việc).
5. Luồng trạng thái đặt lịch/check-in/khám/thanh toán phải được nhóm thống nhất trước khi triển khai liên thông.
