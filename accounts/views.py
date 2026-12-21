
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages

from .forms import RegisterForm, UserUpdateForm, UserProfileForm
from .models import UserProfile
from django.contrib.auth.decorators import login_required

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            profile = user.userprofile
            profile.role = form.cleaned_data['role']

            if profile.role == 'employee':
                profile.is_approved = True
            else:
                profile.is_approved = False

            profile.save()

            if profile.role == 'employee':
                login(request, user)
                messages.success(
                    request,
                    'Your employee account has been created successfully!'
                )
                return redirect('dashboard')

            messages.success(
                request,
                'Your technician application has been submitted. '
                'Please wait for administrator approval before logging in.'
            )
            return redirect('login')

    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()

            # Administrator login
            if user.is_superuser or user.is_staff:
                login(request, user)
                return redirect('/admin/')

            # Get user profile
            profile, created = UserProfile.objects.get_or_create(
                user=user
            )

            # Check technician approval
            if profile.role == 'technician' and not profile.is_approved:
                messages.error(
                    request,
                    'Your technician account is awaiting administrator approval.'
                )
                return redirect('login')

            # Log in approved users
            login(request, user)

            # Technician dashboard
            if profile.role == 'technician':
                return redirect('technician_dashboard')

            # Employee dashboard
            return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )


def logout_view(request):
    logout(request)

    messages.success(
        request,
        'You have logged out successfully.'
    )

    return redirect('login')


   
@login_required
def profile_view(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        

        user_form = UserUpdateForm(
            request.POST,
            instance=request.user
        )

        profile_form = UserProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if user_form.is_valid() and profile_form.is_valid():

            user_form.save()
            profile_form.save()

            messages.success(
                request,
                'Your profile has been updated successfully!'
            )

            return redirect('profile')

        else:
            messages.error(
                request,
                'Please check the form for errors and try again.'
            )

    else:

        user_form = UserUpdateForm(
            instance=request.user
        )

        profile_form = UserProfileForm(
            instance=profile
        )

    return render(
        request,
        'accounts/profile.html',
        {
            'user_form': user_form,
            'profile_form': profile_form,
        }
    )
