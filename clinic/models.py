from django.db import models
from django.core.exceptions import ValidationError

class Employee(models.Model):
    """
    Hồ sơ nhân viên phòng khám nha khoa Thành Tích.
    Lưu thông tin nhân sự, chức danh, chuyên môn,
    giấy phép hành nghề và trạng thái làm việc.
    Không liên kết trực tiếp với User trong giai đoạn P1.
    """
    # =========================
    # 1. CÁC NHÓM LỰA CHỌN
    class Gender(models.TextChoices):
        MALE = "male", "Nam"
        FEMALE = "female", "Nữ"
        OTHER = "other", "Khác"

    class JobTitle(models.TextChoices):
        DOCTOR = "doctor", "Bác sĩ"
        RECEPTIONIST = "receptionist", "Lễ tân"
        CASHIER = "cashier", "Thu ngân"
        MANAGER = "manager", "Quản lý"
        ADMIN = "admin", "Quản trị hệ thống"
        ASSISTANT_NURSE = "assistant_nurse", "Phụ tá / Y tá"

    class Status(models.TextChoices):
        WORKING = "working", "Đang làm việc"
        TEMPORARY_LEAVE = "temporary_leave", "Tạm nghỉ"
        TERMINATED = "terminated", "Đã nghỉ việc"

    # =========================
    # 2. THÔNG TIN CƠ BẢN
    id = models.BigAutoField(primary_key=True)
    code = models.CharField(
        max_length=30,
        unique=True,
        verbose_name="Mã nhân viên",
    )

    full_name = models.CharField(
        max_length=255,
        verbose_name="Họ và tên",
    )

    dob = models.DateField(
        verbose_name="Ngày sinh",
    )

    gender = models.CharField(
        max_length=10,
        choices=Gender.choices,
        verbose_name="Giới tính",
    )

    phone = models.CharField(
        max_length=20,
        verbose_name="Số điện thoại",
    )

    email = models.EmailField(
        max_length=254,
        verbose_name="Email",
    )

    address = models.TextField(
        verbose_name="Địa chỉ",
    )

    # =========================
    # 3. THÔNG TIN CÔNG VIỆC
    hire_date = models.DateField(
        verbose_name="Ngày vào làm",
    )

    job_title = models.CharField(
        max_length=30,
        choices=JobTitle.choices,
        verbose_name="Chức danh",
    )

    specialty = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Chuyên môn",
    )

    license_no = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Số giấy phép hành nghề",
    )

    # =========================
    # 4. TRẠNG THÁI VÀ ẢNH
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.WORKING,
        verbose_name="Trạng thái làm việc",
    )

    photo = models.ImageField(
        upload_to="employees/",
        blank=True,
        null=True,
        verbose_name="Ảnh nhân viên",
    )

    # =========================
    # 5. VALIDATION NGHIỆP VỤ
    def clean(self):
        """
        Kiểm tra các điều kiện nghiệp vụ của hồ sơ nhân viên.
        """
        super().clean()
        errors = {}
        # Bác sĩ bắt buộc có chuyên môn
        if self.job_title == self.JobTitle.DOCTOR:
            if not self.specialty or not self.specialty.strip():
                errors["specialty"] = (
                    "Bác sĩ bắt buộc phải khai báo chuyên môn."
                )

            # Bác sĩ bắt buộc có giấy phép hành nghề
            if not self.license_no or not self.license_no.strip():
                errors["license_no"] = (
                    "Bác sĩ bắt buộc phải có số giấy phép hành nghề."
                )

        if errors:
            raise ValidationError(errors)

    # =========================
    # 6. HIỂN THỊ ĐỐI TƯỢNG
    def __str__(self):
        return f"{self.code} - {self.full_name}"
    # =========================
    # 7. CẤU HÌNH MODEL
    class Meta:
        db_table = "employees"
        verbose_name = "Nhân viên"
        verbose_name_plural = "Danh sách nhân viên"
        ordering = ["code"]