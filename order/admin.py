from django.contrib import admin
from .models import *


# Register your models here.

class ItemInline(admin.TabularInline):
    model = ItemOrder
    readonly_fields = ['user', 'product', 'variant', 'quantity', 'price']
    extra = 0


class OrderAdmin(admin.ModelAdmin):
    list_display = ['user','full_name', 'paid', 'get_price']
    inlines = [ItemInline]


class CouponAdmin(admin.ModelAdmin):
    list_display = ['code', 'start', 'end', 'discount', 'active']


admin.site.register(Order, OrderAdmin)
admin.site.register(ItemOrder)
admin.site.register(Coupon, CouponAdmin)
