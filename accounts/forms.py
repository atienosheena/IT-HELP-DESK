
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import UserProfile


class RegisterForm(UserCreationForm):

    ROLE_CHOICES = [
        ('employee', 'Employee'),
        ('technician', 'IT Technician'),
    ]

    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)

    role = forms.ChoiceField(
        choices=ROLE_CHOICES,
        required=True,
        label="Register as"
    )

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'role',
            'password1',
            'password2'
        ]


class UserUpdateForm(forms.ModelForm):

    class Meta:
        model = User

        fields = [
            'first_name',
            'last_name',
            'email',
        ]


class UserProfileForm(forms.ModelForm):

    class Meta:
        model = UserProfile

        fields = [
            'profile_photo',
            'phone',
            'department',
        ]

        labels = {
            'profile_photo': 'Upload Profile Photo',
            'phone': 'Phone Number',
            'department': 'Department',
        }
