from django.shortcuts import render


def index(request):
    return render(request, "shared/module_placeholder.html", {
        "module_title": "Hồ sơ bệnh nhân",
        "module_owner": "N2",
        "module_description": "Khu vực N2 phát triển hồ sơ bệnh nhân và kết nối với xác thực tài khoản.",
    })
