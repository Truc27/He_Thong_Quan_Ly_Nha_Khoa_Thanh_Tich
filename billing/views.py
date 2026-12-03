from django.shortcuts import render


def index(request):
    return render(request, "shared/module_placeholder.html", {
        "module_title": "Hóa đơn và thu tiền",
        "module_owner": "N4",
        "module_description": "Khu vực lập hóa đơn và ghi nhận thanh toán sau khi bác sĩ khám.",
    })
