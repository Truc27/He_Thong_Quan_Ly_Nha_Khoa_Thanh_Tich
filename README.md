# Hệ thống quản lý phòng khám nha khoa Thành Tích

Repository nhóm: `phong-kham-thanh-tich/quan-ly-phong-kham`  
Framework: Django 5.2 LTS · Giao diện: Django Templates · Ngôn ngữ: Python

## 1. Phạm vi luồng nghiệp vụ chính

**Đặt lịch (N1) → Xác nhận (N1) → Check-in (N3) → Bác sĩ khám (N3) → Hóa đơn và thu tiền (N4) → Báo cáo (N4).**

N2 phụ trách nền tảng đăng nhập và hồ sơ bệnh nhân. N5 phụ trách dữ liệu cấu hình (dịch vụ, bác sĩ, lịch làm việc, tài khoản) và triển khai web. Chi tiết tại `docs/PHAN_CONG.md`.

## 2. Yêu cầu môi trường

- Python 3.11 hoặc 3.12 (khuyến nghị dùng cùng một phiên bản trong nhóm).
- Git.
- Windows PowerShell, macOS Terminal hoặc Linux shell.

Django 5.2 là nhánh LTS và hỗ trợ Python 3.11/3.12. Xem: https://docs.djangoproject.com/en/5.2/releases/5.2/

## 3. Cài đặt trên Windows PowerShell

```powershell
# Clone repository (thay URL nếu Organization/repository chưa đúng tên)
git clone https://github.com/phong-kham-thanh-tich/quan-ly-phong-kham.git
cd quan-ly-phong-kham

# Tạo và kích hoạt môi trường ảo
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1

# Cài thư viện
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Tạo file cấu hình môi trường cá nhân
Copy-Item .env.example .env

# Tạo cơ sở dữ liệu local và tài khoản quản trị
python manage.py migrate
python manage.py createsuperuser

# Chạy web
python manage.py runserver
```

Mở `http://127.0.0.1:8000/`. Trang quản trị ở `http://127.0.0.1:8000/admin/`.

Nếu máy không có Python 3.12, kiểm tra bằng `py -0p`; dùng Python 3.11 cũng được với Django 5.2.

## 4. Các trang khung hiện có

- `/` – trang giới thiệu luồng nghiệp vụ.
- `/accounts/login/` – đăng nhập bằng Django authentication.
- `/patients/` – khung hồ sơ bệnh nhân (N2).
- `/clinic/` – khung dữ liệu cấu hình (N5).
- `/appointments/` – khung đặt lịch/xác nhận (N1, phối hợp N3).
- `/examinations/` – khung check-in/khám (N3).
- `/billing/` – khung hóa đơn/thu tiền (N4).
- `/reports/` – khung báo cáo (N4).

Các trang module ngoài trang chủ và đăng nhập hiện là **placeholder**, chưa phải nghiệp vụ hoàn chỉnh. Nhóm cần thống nhất yêu cầu, dữ liệu và trạng thái trước khi thêm models/forms/views thật.

## 5. Quy tắc quan trọng

- Mỗi thành viên tạo nhánh riêng, không commit trực tiếp lên `main`.
- Tạo Pull Request để tích hợp code; đọc và kiểm tra thay đổi trước khi merge.
- Không commit `.env`, `db.sqlite3`, file upload, mật khẩu, token hoặc dữ liệu bệnh nhân thật.
- Mỗi thành viên tạo môi trường ảo và database local riêng. Không gửi database SQLite qua Git để dùng chung.
- Sau khi đổi code hoặc thêm thư viện, cập nhật `requirements.txt` và hướng dẫn cài đặt.

Chi tiết xem `docs/QUY_TAC_GIT.md`, `docs/BAN_GIAO.md`, `docs/HUONG_DAN_AI.md`.

## 6. Kiểm tra dự án

```powershell
python manage.py check
python manage.py test
```

## 7. Ghi chú thiết kế ban đầu

- `accounts` dùng User tích hợp của Django ở giai đoạn khung. Nếu cần custom User, nhóm phải thống nhất và cấu hình `AUTH_USER_MODEL` **trước khi chạy migrate lần đầu trên dữ liệu dự án dùng chung**.
- `clinic` được thêm làm app cho N5 quản lý danh mục dịch vụ, bác sĩ và lịch làm việc; app này tách khỏi `config/` là thư mục cấu hình kỹ thuật của Django.
- SQLite chỉ dành cho phát triển local ban đầu. Database dùng khi triển khai thật cần được nhóm thống nhất riêng.
