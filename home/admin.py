from django.contrib import admin
from .models import *


# Register your models here.

class ProductVariantInlines(admin.TabularInline):
    model = Variants


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'create', 'update')
    prepopulated_fields = {"slug": ("name",)}


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'amount', 'unit_price', 'discount', 'total_price')
    inlines = [ProductVariantInlines]


class CommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'create', 'rate']


class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'course_type', 'coach', 'is_active', 'registration_open', 'price', 'created']
    list_editable = ['is_active', 'registration_open']  # اجازه می‌دهد مستقیم بدون باز کردن دوره تیک‌ها را بزنی/برداری
    list_filter = ['is_active', 'registration_open', 'course_type']
    search_fields = ['title']


admin.site.register(Category, CategoryAdmin)
admin.site.register(Gallery)
admin.site.register(Product, ProductAdmin)
admin.site.register(Comment, CommentAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(CourseRegistration)
admin.site.register(Variants)
admin.site.register(Size)
# admin.site.register(Color)
# admin.site.register(SleeveType)
# admin.site.register(StuckType)
admin.site.register(KitType)
