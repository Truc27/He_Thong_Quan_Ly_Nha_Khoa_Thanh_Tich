from django.shortcuts import render


def index(request):
    return render(request, "shared/module_placeholder.html", {
        "module_title": "Check-in và bác sĩ khám",
        "module_owner": "N3",
        "module_description": "Khu vực triển khai tiếp nhận bệnh nhân, check-in và quy trình bác sĩ khám.",
    })
