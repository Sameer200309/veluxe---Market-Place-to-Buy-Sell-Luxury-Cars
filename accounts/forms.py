# accounts/forms.py
from django import forms
from .models import User
from django.core.exceptions import ValidationError
from datetime import date
from django.contrib.auth import authenticate

class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = [
            'full_name', 'email', 'password', 'confirm_password',
            'date_of_birth', 'driving_license_front', 'selfie'
        ]
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'})  # Calendar picker
        }

    def clean_date_of_birth(self):
        dob = self.cleaned_data.get('date_of_birth')
        if not dob:
            raise ValidationError("Enter date of birth.")
        
        today = date.today()
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        
        if age < 18:
            raise ValidationError("You must be at least 18 years old.")
        return dob

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            raise ValidationError("Passwords do not match.")

        return cleaned_data
    
     # Add this to require the file fields
    def clean_driving_license_front(self):
        file = self.cleaned_data.get('driving_license_front')
        if not file:
            raise ValidationError("This field is mandatory.")
        return file

    def clean_selfie(self):
        file = self.cleaned_data.get('selfie')
        if not file:
            raise ValidationError("This field is mandatory.")
        return file

class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        password = cleaned_data.get('password')

        if email and password:
            try:
                user = User.objects.get(email=email)
                if not user.is_email_verified:
                    self.add_error('email', "Your email is not verified. Please check your inbox.")
                elif not user.check_password(password):
                    self.add_error('password', "Incorrect password. Please try again.")
            except User.DoesNotExist:
                self.add_error('email', "No account found with this email.")

        return cleaned_data