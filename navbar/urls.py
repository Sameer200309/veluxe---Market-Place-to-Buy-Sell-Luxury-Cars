from django.urls import path
from .views import navbar_view
from . import views

urlpatterns = [
    path('', navbar_view, name="navbar"),
    path('cars/', views.cars_by_category, name="all_cars"),
    path('cars/<str:category>/', views.cars_by_category, name="cars_by_category"),
    path('car/<int:pk>/', views.car_detail, name="car_detail"),  # new
    path('contact/', views.contact_view, name="contact"),  # NEW
    path("exclusive-offers/", views.exclusive_offers, name="exclusive_offers"),
    path("services/", views.services_view, name="services"),
    path("about/", views.about, name="about"),
    path("collection/", views.collection, name="collection"),
    path('payment/<int:car_id>/', views.payment_page, name='payment_page'),
    path('create-order/', views.create_razorpay_order, name='create_razorpay_order'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path("search/", views.car_search, name="car_search"),
        path("collection/<str:category>/", views.collection, name="collection_by_category"),
]
