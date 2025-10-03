from django.shortcuts import render
from .models import HeroBanner
from navbar.models import Car  # Make sure this is correct

def home(request):
    banner = HeroBanner.objects.last()  # Latest banner
    latest_cars = Car.objects.filter(is_sold=False).order_by('-id')[:3]  # Latest 3 cars
    return render(request, "main/home.html", {
        "banner": banner,
        "latest_cars": latest_cars,
        "user": request.user,
    })
