from django.shortcuts import render


def index(request):
    return render(request, "shared/module_placeholder.html", {
        "module_title": "Dữ liệu cấu hình phòng khám",
        "module_owner": "N5",
        "module_description": "Khu vực cấu hình dịch vụ, bác sĩ và lịch làm việc; phối hợp với N2 về tài khoản và quyền.",
    })
