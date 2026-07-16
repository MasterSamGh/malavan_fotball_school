from django.db import models
from django_jalali.db import models as jmodels


# Create your models here.
class PostBlog(models.Model):
    STATUS_CHOICES = (
        ('pub', 'انتشار یافته'),
        ('drf', 'پیش نویس'),
    )
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='blog/')
    description = models.TextField()
    datetime_create = jmodels.jDateTimeField(auto_now_add=True)
    datetime_update = jmodels.jDateTimeField(auto_now=True)
    status = models.CharField(choices=STATUS_CHOICES, max_length=3)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'بلاگ'
        verbose_name_plural = 'بلاگ'

