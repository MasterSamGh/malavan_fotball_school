from django.db import models
from django import forms
from home.models import *
from django.forms import ModelForm
from decimal import Decimal


# Create your models here.
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    create = jmodels.jDateTimeField(auto_now_add=True)
    coupon = models.ForeignKey('Coupon', null=True, blank=True, on_delete=models.SET_NULL)
    full_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=11)
    paid = models.BooleanField(default=False)
    discount = models.PositiveIntegerField(blank=True, null=True)
    address = models.TextField()

    def __str__(self):
        return f"Order {self.id} - {self.full_name}"

    class Meta:
        verbose_name = 'سفارش'
        verbose_name_plural = 'سفارش'

    def get_price(self):
        total = sum(Decimal(i.price()) for i in self.order_item.all())
        if self.coupon:
            discount_percent = Decimal(self.coupon.discount) / Decimal(100)
            discount_price = total * discount_percent
            return total - discount_price
        return total


class ItemOrder(models.Model):
    TYPE_CHOICES = [
        ('product', 'Product'),
        ('course', 'Course'),
    ]

    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_item')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    variant = models.ForeignKey(Variants, on_delete=models.CASCADE, null=True, blank=True)
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='product')
    quantity = models.PositiveSmallIntegerField()

    def __str__(self):
        return f"Order {self.id} - {self.user.full_name}"

    class Meta:
        verbose_name = 'سفارشات اقلام'
        verbose_name_plural = 'سفارشات اقلام'

    def price(self):
        if self.type == 'course' and self.course:
            return self.course.price * self.quantity

        if self.variant:
            return self.variant.total_price * self.quantity

        if self.product:
            return self.product.total_price * self.quantity

        return 0


class OrderForm(ModelForm):
    class Meta:
        model = Order
        fields = ['full_name', 'phone', 'address']
        labels = {
            'full_name': 'نام و نام خانوادگی',
            'phone': 'شماره تلفن',
            'address': 'آدرس',
        }
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'نام و نام خانوادگی خود را وارد کنید'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'مثلاً 09123456789'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'آدرس خود را وارد کنید',
                'rows': 3
            }),
        }


class Coupon(models.Model):
    code = models.CharField(max_length=100, unique=True)
    active = models.BooleanField(default=False)
    start = jmodels.jDateTimeField()
    end = jmodels.jDateTimeField()
    discount = models.PositiveSmallIntegerField()

    class Meta:
        verbose_name = 'کپن ها'
        verbose_name_plural = 'کپن ها'
