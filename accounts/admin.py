from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group
from .forms import *
from .models import *


# Register your models here.

class UserAdmin(BaseUserAdmin):
    form = AdminUserChangeForm
    add_form = AdminUserCreateForm

    list_display = ('full_name', 'phone', 'birth_year')
    list_filter = ('full_name', 'is_active')
    fieldsets = (
        ('اطلاعات کاربر', {
            'fields': (
                'full_name',
                'phone',
                'address',
                'profile_image',
                'birth_year',
                'role',
                'password',
            )
        }),
        ('دسترسی‌ها', {
            'fields': ('is_active', 'is_admin', 'is_superuser')
        }),
    )

    add_fieldsets = (
        (None, {
            'fields': (
                'full_name',
                'phone',
                'address',
                'profile_image',
                'birth_year',
                'role',
                'password1',
                'password2',
            )
        }),
    )

    search_fields = ('full_name',)
    ordering = ('full_name',)
    filter_horizontal = ()


class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user')


admin.site.register(User, UserAdmin)
admin.site.register(Profile)
admin.site.register(CoachProfile)
admin.site.unregister(Group)
