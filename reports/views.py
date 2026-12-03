from django.shortcuts import render


def index(request):
    return render(request, "shared/module_placeholder.html", {
        "module_title": "Báo cáo",
        "module_owner": "N4",
        "module_description": "Khu vực tổng hợp báo cáo từ dữ liệu đặt lịch, khám, hóa đơn và thanh toán.",
    })
