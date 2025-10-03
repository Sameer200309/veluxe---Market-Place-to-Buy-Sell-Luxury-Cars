from django.urls import path,include
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("navbar/", include("navbar.urls")), 

]
