from django import forms
from django_jalali.forms import jDateField
from django_jalali.admin.widgets import AdminjDateWidget
from .models import CourseRegistration


class CourseRegistrationForm(forms.ModelForm):
    date_of_birth = jDateField(
        label='تاریخ تولد',
        widget=AdminjDateWidget()
    )

    class Meta:
        model = CourseRegistration
        fields = ['full_name', 'phone', 'date_of_birth', 'height_cm', 'weight_kg', 'has_sports_insurance']
        # اضافه کردن labelها در Meta برای فارسی‌سازی عناوین فیلدها
        labels = {
            'full_name': 'نام و نام خانوادگی',
            'phone': 'شماره تلفن',
        }
        widgets = {
            'height_cm': forms.NumberInput(
                attrs={'step': '1', 'min': '100', 'max': '250', 'placeholder': 'مثلاً 165'}
            )
        }

    def __init__(self, *args, **kwargs):
        instance = kwargs.get('instance')
        super().__init__(*args, **kwargs)
        user = instance.user if instance else None

        if user:
            self.fields['full_name'].initial = user.get_full_name() or user.username
            self.fields['phone'].initial = getattr(user, 'phone', '')
