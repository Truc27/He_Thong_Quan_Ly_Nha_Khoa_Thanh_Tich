from django.shortcuts import render


def home(request):
    """Project landing page showing the agreed main business flow."""
    return render(request, "core/home.html")
