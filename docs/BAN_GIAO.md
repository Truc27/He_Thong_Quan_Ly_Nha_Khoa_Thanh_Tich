# Hướng dẫn nhận bàn giao và chạy dự án

## 1. Khi thành viên mới tham gia

1. Được mời vào Organization `phong-kham-thanh-tich`.
2. Có quyền Write trên repository `quan-ly-phong-kham`.
3. Cài Git và Python 3.11/3.12.
4. Clone repository và làm theo README.
5. Tạo file `.env` từ `.env.example`.
6. Cài dependencies, chạy migrations và test.
7. Đọc `PHAN_CONG.md` và `QUY_TAC_GIT.md` trước khi sửa code.

## 2. Lệnh khởi tạo trên Windows

```powershell
git clone https://github.com/phong-kham-thanh-tich/quan-ly-phong-kham.git
cd quan-ly-phong-kham
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py runserver
```

Nếu PowerShell chặn kích hoạt script, có thể chạy lệnh sau trong cửa sổ PowerShell hiện tại rồi kích hoạt lại:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 3. Khi bàn giao công việc

Người bàn giao cần ghi:

- App/module và chức năng đã làm.
- Nhánh và Pull Request liên quan.
- File đã tạo/sửa.
- Model, URL, trạng thái hoặc quy ước dữ liệu đã thống nhất.
- Cách chạy và cách kiểm thử.
- Việc còn dang dở, lỗi đã biết và người phối hợp.

## 4. Lưu ý dữ liệu

- Mỗi thành viên có `db.sqlite3` local riêng; không dùng Git để đồng bộ database.
- Không đưa dữ liệu bệnh nhân thật vào môi trường demo/test.
- Không gửi file `.env`, mật khẩu, token hoặc khóa bí mật cho người khác.
- Nếu cần dữ liệu mẫu, dùng dữ liệu giả đã được nhóm thống nhất.
