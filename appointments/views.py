from django.shortcuts import render


def index(request):
    return render(request, "shared/module_placeholder.html", {
        "module_title": "Đặt lịch và xác nhận",
        "module_owner": "N1 (phối hợp N3 ở bước tiếp nhận)",
        "module_description": "Khu vực triển khai đặt lịch và xác nhận lịch hẹn theo luồng nghiệp vụ chung.",
    })
