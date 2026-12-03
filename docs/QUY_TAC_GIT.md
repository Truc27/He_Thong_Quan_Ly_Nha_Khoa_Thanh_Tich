# Quy tắc Git và GitHub dành cho nhóm

Repository chính: `phong-kham-thanh-tich/quan-ly-phong-kham`  
Nhánh tích hợp: `main`

## 1. Không làm trực tiếp trên main

Mỗi thành viên cập nhật `main`, sau đó tạo nhánh riêng:

```powershell
git switch main
git pull origin main
git switch -c feature/n1-appointment
```

Tên nhánh gợi ý:

- N1: `feature/n1-appointment`
- N2: `feature/n2-auth-patients`
- N3: `feature/n3-checkin-examination`
- N4: `feature/n4-billing-reports`
- N5: `feature/n5-clinic-config`

Có thể dùng `fix/ten-loi` cho sửa lỗi, `docs/ten-tai-lieu` cho tài liệu.

## 2. Commit message

Dùng tiền tố thống nhất:

- `feat:` thêm chức năng.
- `fix:` sửa lỗi.
- `docs:` cập nhật tài liệu.
- `refactor:` tái cấu trúc không đổi hành vi.
- `test:` thêm/sửa kiểm thử.
- `chore:` công việc cấu hình/công cụ.

Ví dụ: `feat(appointments): add appointment confirmation form`.

## 3. Quy trình Pull Request

1. Kéo `main` mới nhất trước khi bắt đầu.
2. Chỉ commit các file thuộc nhiệm vụ của mình.
3. Chạy `python manage.py check` và các test liên quan.
4. Push nhánh lên GitHub:

```powershell
git add .
git commit -m "feat(module): describe change"
git push -u origin feature/ten-nhanh
```

5. Mở Pull Request từ nhánh của mình vào `main`.
6. Ghi rõ mục tiêu, file chính đã sửa, cách kiểm thử và ảnh chụp nếu có giao diện.
7. Nhờ ít nhất một thành viên liên quan review; chỉ merge khi không còn xung đột và kiểm tra đạt.
8. Sau khi merge, xóa nhánh feature đã hoàn thành trên GitHub và cập nhật `main` local.

## 4. Xử lý xung đột

- Không tự ý chọn “accept theirs/ours” nếu chưa hiểu nội dung.
- Báo người cùng sửa file để thống nhất phiên bản.
- Ưu tiên trao đổi trong Pull Request, không sửa trực tiếp trên GitHub khi người khác đang làm cùng file.

## 5. Không được commit

- `.env`, token, mật khẩu, khóa bí mật.
- `db.sqlite3`, thư mục `.venv/` hoặc `venv/`.
- `media/` có dữ liệu tải lên, ảnh giấy tờ hoặc dữ liệu bệnh nhân.
- File backup chứa dữ liệu cá nhân.

## 6. Lệnh thường dùng

```powershell
git status
git branch
git pull origin main
git switch main
git switch -c feature/ten-nhanh
git add .
git commit -m "feat(module): message"
git push -u origin feature/ten-nhanh
```
