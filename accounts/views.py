from django.shortcuts import render, redirect
from .forms import *
from .models import *
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required


# Create your views here.
def register(request):
    if request.method == 'POST':
        form = UserCreateForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('accounts:login')
    else:
        form = UserCreateForm()
    return render(request, 'accounts/register.html', {'form': form})


def login_user(request):
    if request.method == 'POST':
        user_input = request.POST.get('user')
        password = request.POST.get('password')

        user = authenticate(request, username=user_input, password=password)

        if user is None:
            try:
                user_obj = User.objects.get(full_name=user_input)
                user = authenticate(request, username=user_obj.phone, password=password)
            except User.DoesNotExist:
                user = None

        if user is not None:
            login(request, user)

            if user.role == 'PLAYER':
                return redirect('accounts:profile')
            elif user.role == 'COACH':
                return redirect('accounts:profile')
            else:
                return redirect('home:home')

        else:
            messages.error(request, 'نام کاربری یا رمز عبور اشتباه است')

    return render(request, 'accounts/login.html')


def logout_user(request):
    logout(request)
    return redirect('home:home')


@login_required(login_url='accounts:login')
def user_profile(request):
    profile = Profile.objects.get(user_id=request.user.id)
    return render(request, 'accounts/profile.html',
                  {'profile': profile})


@login_required(login_url='accounts:login')
def user_update(request):
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, request.FILES, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, instance=request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'اطلاعات با موفقیت بروزرسانی شد')
            return redirect('accounts:profile')
        else:
            messages.error(request, 'لطفاً خطاهای فرم را بررسی کنید')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }
    return render(request, 'accounts/update.html', context)


@login_required(login_url='accounts:login')
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, form.user)
            messages.success(request, 'رمز عبور با موفقیت تغییر کرد')
            return redirect('accounts:profile')
        else:
            messages.error(request, 'لطفاً خطاهای فرم را بررسی کنید')
    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'accounts/change.html', {'form': form})




