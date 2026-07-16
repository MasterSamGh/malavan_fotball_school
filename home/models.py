from django.db import models
from django.urls import reverse
from taggit.managers import TaggableManager
from accounts.models import *
from django.forms import ModelForm
from django.core.exceptions import ValidationError
from accounts.models import CoachProfile
import jdatetime
from django_jalali.db import models as jmodels


class Category(models.Model):
    sub_category = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='sub')
    sub_cat = models.BooleanField(default=False)
    name = models.CharField(max_length=50)
    create = jmodels.jDateTimeField(auto_now_add=True)
    update = jmodels.jDateTimeField(auto_now=True)
    slug = models.SlugField(allow_unicode=True, unique=True, null=True, blank=True)
    image = models.ImageField(upload_to='Category', null=True, blank=True)

    def get_absolute_url(self):
        return reverse('home:category', args=[self.slug, self.id])

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'دسته بندی ها'
        verbose_name_plural = 'دسته بندی ها'


class Product(models.Model):
    VARIANT = (
        ('None', 'none'),
        ('Size', 'size'),
        ('Color', 'color'),
        ('Kit_Type', 'kit_type'),
        ('Sleeve_Type', 'sleeve_type'),
        ('Stuck_Type', 'stuck_type'),
    )
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', blank=True)
    name = models.CharField(max_length=100)
    amount = models.PositiveSmallIntegerField()
    unit_price = models.PositiveIntegerField()
    discount = models.PositiveSmallIntegerField(blank=True, null=True)
    total_price = models.PositiveIntegerField()
    information = models.TextField()
    create = jmodels.jDateTimeField(auto_now_add=True)
    update = jmodels.jDateTimeField(auto_now=True)
    image = models.ImageField(upload_to='Product')
    status = models.CharField(null=True, blank=True, max_length=20, choices=VARIANT)
    tags = TaggableManager(blank=True)
    like = models.ManyToManyField(User, blank=True, related_name='product_like')
    total_like = models.PositiveSmallIntegerField()
    dislike = models.ManyToManyField(User, blank=True, related_name='product_dislike')
    total_dislike = models.PositiveSmallIntegerField()

    def total_like(self):
        return self.like.count()

    def total_dislike(self):
        return self.dislike.count()

    @property
    def total_price(self):
        if not self.discount:
            return self.unit_price
        elif self.discount:
            total = (self.discount * self.unit_price) / 100
            return int(self.unit_price - total)
        return self.total_price

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'محصولات'
        verbose_name_plural = 'محصولات'


class Size(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'اندازه ها'
        verbose_name_plural = 'اندازه ها'


class Color(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'رنگ ها'
        verbose_name_plural = 'رنگ ها'


class KitType(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'نوع کیت ها'
        verbose_name_plural = 'نوع کیت ها'


class SleeveType(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'نوع آسنین ها'
        verbose_name_plural = 'نوع آسنین ها'


class StuckType(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'انواع زمین'
        verbose_name_plural = 'انواع زمین'


class Variants(models.Model):
    name = models.CharField(max_length=100)
    product_variant = models.ForeignKey(Product, on_delete=models.CASCADE)
    size_variant = models.ForeignKey(Size, on_delete=models.CASCADE, null=True, blank=True)
    color_variant = models.ForeignKey(Color, on_delete=models.CASCADE, null=True, blank=True)
    kit_type = models.ForeignKey(KitType, on_delete=models.CASCADE, null=True, blank=True)
    sleeve_type = models.ForeignKey(SleeveType, on_delete=models.CASCADE, null=True, blank=True)
    stuck_type = models.ForeignKey(StuckType, on_delete=models.CASCADE, null=True, blank=True)
    amount = models.PositiveSmallIntegerField()
    unit_price = models.PositiveIntegerField()
    discount = models.PositiveSmallIntegerField(blank=True, null=True)
    total_price = models.PositiveIntegerField()

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'انواع محصول'
        verbose_name_plural = 'انواع محصول'

    @property
    def total_price(self):
        if not self.discount:
            return self.unit_price
        elif self.discount:
            total = (self.discount * self.unit_price) / 100
            return int(self.unit_price - total)
        return self.total_price


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    comment = models.TextField()
    rate = models.PositiveSmallIntegerField(default=1)
    create = jmodels.jDateTimeField(auto_now_add=True)
    reply = models.ForeignKey('self', on_delete=models.CASCADE, blank=True, null=True, related_name='comment_reply')
    is_reply = models.BooleanField(default=False)

    def __str__(self):
        return self.product.name

    class Meta:
        verbose_name = 'کامنت'
        verbose_name_plural = 'کامنت'


class CommentForm(ModelForm):
    class Meta:
        model = Comment
        fields = ['comment', 'rate']


class Course(models.Model):
    COURSE_TYPES = (
        ('GENERAL', 'دوره عمومی فوتبال'),
        ('GK', 'دوره تخصصی دروازه‌بانی'),
    )
    title = models.CharField('عنوان دوره', max_length=120)
    course_type = models.CharField('نوع دوره', max_length=10, choices=COURSE_TYPES)
    min_age = models.PositiveSmallIntegerField('حداقل سن')
    max_age = models.PositiveSmallIntegerField('حداکثر سن')
    description = models.TextField('توضیحات', blank=True)
    coach = models.ForeignKey(CoachProfile, on_delete=models.PROTECT, related_name='courses')
    price = models.DecimalField(max_digits=10, decimal_places=0, default=0)
    is_active = models.BooleanField('نمایش در سایت', default=True)
    registration_open = models.BooleanField('امکان ثبت‌نام', default=True)
    image = models.ImageField('عکس', upload_to='courses/', null=True, blank=True)
    created = jmodels.jDateTimeField('تاریخ ایجاد', auto_now_add=True)
    updated = jmodels.jDateTimeField('تاریخ ویرایش', auto_now=True)
    start_course = jmodels.jDateTimeField('تاریخ شروع دوره', default=jdatetime.datetime.now, null=True, blank=True)

    def __str__(self):
        return f"{self.title} ({self.get_course_type_display()})"

    class Meta:
        verbose_name = 'دوره ها'
        verbose_name_plural = 'دوره ها'

    def clean(self):
        if self.min_age < 4 or self.max_age > 15:
            raise ValidationError('رده سنی دوره باید بین ۴ تا ۱۵ سال باشد.')
        if self.min_age > self.max_age:
            raise ValidationError('حداقل سن نمی‌تواند از حداکثر سن بیشتر باشد.')


class CourseRegistration(models.Model):
    STATUS_CHOICES = (
        ('INIT', 'ثبت اولیه'),
        ('PAID', 'پرداخت شده'),
        ('CANCELED', 'لغو شده'),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='course_registrations')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='registrations')
    full_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=11)
    date_of_birth = jmodels.jDateField(null=True, blank=True, verbose_name="تاریخ تولد")
    height_cm = models.PositiveIntegerField(null=True, blank=True, verbose_name="قد (سانتی‌متر)")
    weight_kg = models.PositiveIntegerField(null=True, blank=True, verbose_name="وزن (کیلوگرم)")
    has_sports_insurance = models.BooleanField(default=False, verbose_name="بیمه ورزشی دارد")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='INIT')
    created_at = jmodels.jDateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'course')
        verbose_name = "ثبت‌نام دوره"
        verbose_name_plural = "ثبت‌نام دوره‌ها"

    def __str__(self):
        return f"{self.user.full_name} - {self.course.title} ({self.status})"


class Gallery(models.Model):
    EVENT_CHOICES = (
        ('training', 'تمرین'),
        ('match', 'مسابقه'),
        ('event', 'جشنواره'),
        ('facility', 'امکانات'),
    )

    image = models.ImageField(upload_to='gallery/')
    title = models.CharField(max_length=200)
    event_type = models.CharField(max_length=20, choices=EVENT_CHOICES)
    caption = models.TextField(blank=True)
    # تغییر به DateTime جلالی
    created = jmodels.jDateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created']
        verbose_name = 'گالری'
        verbose_name_plural = 'گالری'

    def __str__(self):
        return self.title
