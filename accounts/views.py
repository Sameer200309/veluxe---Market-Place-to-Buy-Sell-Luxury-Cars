# accounts/views.py
import random
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.conf import settings
from .forms import RegistrationForm,LoginForm
from .models import User
from django.contrib.auth.hashers import make_password
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required


# Temporary OTP storage (for demo; in production use cache or DB)
otp_storage = {}

def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            # Check if email is already taken
            if User.objects.filter(email__iexact=form.cleaned_data['email']).exists():
                messages.error(request, "Email already registered. Please login.")
                return redirect('login')

            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.is_active = False  # Inactive until OTP verified
            user.save()

            # Generate OTP
            otp = random.randint(100000, 999999)
            otp_storage[user.email.lower()] = otp

            try:
                send_mail(
                    subject="🔐 Verify Your Email - OTP Inside!",
                    message=(
                        "🚀 Welcome to Veluxe Drive!\n\n"
                        "We're almost done setting up your account.\n"
                        "To verify your email, please use the One-Time Password (OTP) below:\n\n"
                        f"🔑 Your OTP is: {otp}\n\n"
                        "⚠️ This OTP is valid for the next 10 minutes. Please do not share it with anyone.\n\n"
                        "Thanks for joining us!\n"
                        "— The Veluxe Drive Team"
                    ),
                    from_email=getattr(settings, 'EMAIL_HOST_USER', 'noreply@example.com'),
                    recipient_list=[user.email],
                    fail_silently=False,
                )

                messages.info(request, "OTP sent to your email.")
            except Exception as e:
                messages.error(request, f"Error sending OTP: {e}")
                return redirect('register')

            return redirect('verify_otp', email=user.email)
    else:
        form = RegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})


def verify_otp_view(request, email):
    if request.method == "POST":
        # Merge 6 inputs into single OTP string
        otp_entered = "".join([
            request.POST.get('otp1', ''),
            request.POST.get('otp2', ''),
            request.POST.get('otp3', ''),
            request.POST.get('otp4', ''),
            request.POST.get('otp5', ''),
            request.POST.get('otp6', ''),
        ]).strip()

        if otp_entered.isdigit() and otp_storage.get(email.lower()) == int(otp_entered):
            try:
                user = User.objects.get(email=email)
                user.is_email_verified = True
                user.is_active = True
                user.save()
                otp_storage.pop(email.lower(), None)
                messages.success(request, "Email verified. You can login now.")
                return redirect('login')
            except User.DoesNotExist:
                messages.error(request, "User not found.")
        else:
            messages.error(request, "Invalid OTP.")

    return render(request, 'accounts/verify_otp.html', {'email': email})


def login_view(request):
    form = LoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        email = form.cleaned_data['email']
        password = form.cleaned_data['password']
        user = authenticate(request, email=email, password=password)
        if user:
            login(request, user)
            return redirect('home')

    return render(request, 'accounts/login.html', {'form': form})


def main_page_view(request):
    return render(request, 'accounts/main_page.html')



def forgot_password_view(request):
    if request.method == "POST":
        email = request.POST.get('email', '').strip()
        try:
            user = User.objects.get(email=email)
            otp = random.randint(100000, 999999)
            otp_storage[email.lower()] = otp

            send_mail(
                subject="🔑 Password Reset OTP",
                message=f"Your OTP to reset password is: {otp}",
                from_email=getattr(settings, 'EMAIL_HOST_USER', 'noreply@example.com'),
                recipient_list=[email],
                fail_silently=False,
            )
            messages.info(request, "OTP sent to your email.")
            return redirect('verify_forgot_password_otp', email=email)
        except User.DoesNotExist:
            messages.error(request, "No account found with that email.")
    return render(request, 'accounts/forgot_password.html')


def verify_forgot_password_otp_view(request, email):
    if request.method == "POST":
        # Merge 6 inputs
        otp_entered = "".join([
            request.POST.get(f'otp{i}', '') for i in range(1,7)
        ]).strip()

        if otp_entered.isdigit() and otp_storage.get(email.lower()) == int(otp_entered):
            otp_storage.pop(email.lower(), None)
            return redirect('reset_password', email=email)
        else:
            messages.error(request, "Invalid OTP.")
    return render(request, 'accounts/verify_forgot_password_otp.html', {'email': email})


def reset_password_view(request, email):
    if request.method == "POST":
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if password and password == confirm_password:
            try:
                user = User.objects.get(email=email)
                user.password = make_password(password)
                user.save()
                messages.success(request, "Password reset successfully. You can login now.")
                return redirect('login')
            except User.DoesNotExist:
                messages.error(request, "User not found.")
        else:
            messages.error(request, "Passwords do not match.")
    return render(request, 'accounts/reset_password.html', {'email': email})

def user_logout(request):
    logout(request)
    return redirect('home')


