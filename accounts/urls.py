# accounts/urls.py
from django.urls import path
from .views import register_view, verify_otp_view, login_view, main_page_view,forgot_password_view,verify_forgot_password_otp_view,reset_password_view, user_logout

urlpatterns = [
    path('register/', register_view, name='register'),
    path('verify-otp/<str:email>/', verify_otp_view, name='verify_otp'),
    path('login/', login_view, name='login'),
    path('main/', main_page_view, name='main_page'),
    path('forgot-password/', forgot_password_view, name='forgot_password'),
    path('forgot-password/verify/<str:email>/', verify_forgot_password_otp_view, name='verify_forgot_password_otp'),
    path('reset-password/<str:email>/', reset_password_view, name='reset_password'),
    path('logout/', user_logout, name='logout'),  # Ensure this view is defined in views.py
]
