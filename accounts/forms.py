from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from .models import *

YEAR_CHOICES = [(year, year) for year in range(1390, 1401)]


class UserCreateForm(forms.ModelForm):
    birth_year = forms.ChoiceField(choices=YEAR_CHOICES, label='سال تولد')
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['full_name', 'phone', 'address', 'profile_image', 'birth_year']

    def clean_password2(self):
        data = self.cleaned_data
        if data['password2'] and data['password1'] and data['password2'] != data['password1']:
            raise forms.ValidationError('plz check password')
        return data['password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password2'])
        if commit:
            user.save()
        return user


class UserChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField

    class Meta:
        model = User
        fields = ['full_name', 'phone', 'address', 'profile_image']

    def clean_password(self):
        return self.initial['password']


class LoginForm(forms.Form):
    user = forms.CharField(label='نام کاربری یا شماره')
    password = forms.CharField(label='رمز عبور', widget=forms.PasswordInput)


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['full_name', 'phone', 'address', 'profile_image', 'birth_year']


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'favorite_position', 'national_code']


class AdminUserCreateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            'full_name',
            'phone',
            'address',
            'profile_image',
            'birth_year',
            'role',
            'is_active',
            'is_admin',
        ]

    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    def clean_password2(self):
        if self.cleaned_data['password1'] != self.cleaned_data['password2']:
            raise forms.ValidationError('رمز عبور یکسان نیست')
        return self.cleaned_data['password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password2'])
        if commit:
            user.save()
        return user


class AdminUserChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField()

    class Meta:
        model = User
        fields = '__all__'

    def clean_password(self):
        return self.initial['password']
