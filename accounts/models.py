from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils.text import slugify


# Create your models here.

class UserManager(BaseUserManager):
    def create_user(self, full_name, phone, address, password, profile_image=None):
        if not full_name:
            raise ValueError('plz full_name')
        if not phone:
            raise ValueError('plz phone')
        if not profile_image:
            profile_image = '1.jpg'

        user = self.model(full_name=full_name, phone=phone, address=address, profile_image=profile_image)
        user.set_password(password)
        user.is_admin = False
        user.is_superuser = False
        user.save(using=self._db)
        return user

    def create_superuser(self, full_name, phone, password, address='none'):
        user = self.create_user(full_name=full_name, phone=phone, address=address, password=password,
                                profile_image='1.jpg')
        user.is_admin = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


YEAR_CHOICES = [(year, year) for year in range(1340, 1401)]


class User(AbstractBaseUser, PermissionsMixin):
    USER_ROLES = (
        ('PLAYER', 'بازیکن'),
        ('COACH', 'مربی'),
        ('ADMIN', 'ادمین'),
    )
    full_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=11, unique=True)
    address = models.TextField()
    role = models.CharField(max_length=10, choices=USER_ROLES, default='PLAYER')
    profile_image = models.ImageField(upload_to='Profile', default='1.jpg')
    birth_year = models.IntegerField(choices=YEAR_CHOICES, default=1390)
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = ['full_name', 'address']
    objects = UserManager()

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = 'کاربران'
        verbose_name_plural = 'کاربران'

    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True

    @property
    def is_staff(self):
        return self.is_admin


# ('دروازه‌بان', 'دروازه‌بان'),
# ('دفاع راست', 'دفاع راست'),
# ('دفاع چپ', 'دفاع چپ'),
# ('دفاع وسط', 'دفاع وسط'),
# ('هافبک دفاعی', 'هافبک دفاعی'),
# ('هافبک میانی', 'هافبک میانی'),
# ('هافبک هجومی', 'هافبک هجومی'),
# ('وینگر راست', 'وینگر راست'),
# ('وینگر چپ', 'وینگر چپ'),
# ('مهاجم', 'مهاجم'),

class Profile(models.Model):
    PLAYER_POSITIONS = [
        ('دروازه‌بان', 'دروازه‌بان'),
        ('دفاع راست', 'دفاع راست'),
        ('دفاع چپ', 'دفاع چپ'),
        ('دفاع وسط', 'دفاع وسط'),
        ('هافبک دفاعی', 'هافبک دفاعی'),
        ('هافبک میانی', 'هافبک میانی'),
        ('هافبک هجومی', 'هافبک هجومی'),
        ('وینگر راست', 'وینگر راست'),
        ('وینگر چپ', 'وینگر چپ'),
        ('مهاجم', 'مهاجم'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(null=True, blank=True)
    national_code = models.CharField(max_length=10, null=True, blank=True)
    favorite_position = models.CharField(max_length=11, choices=PLAYER_POSITIONS, null=True, blank=True)

    def __str__(self):
        return self.user.full_name

    class Meta:
        verbose_name = 'پروفایل'
        verbose_name_plural = 'پروفایل'


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created and instance.role == 'PLAYER':
        Profile.objects.create(user=instance)


class CoachProfile(models.Model):
    COACH_ROLES = (
        ('COACH', 'مربی'),
        ('GK', 'مربی دروازه‌بان‌ها'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='coach_profile')
    role = models.CharField(max_length=20, choices=COACH_ROLES)
    bio = models.TextField()

    experience_years = models.PositiveSmallIntegerField()
    slug = models.SlugField(unique=True, blank=True)
    image = models.ImageField(upload_to='coaches/')

    def __str__(self):
        return self.user.full_name

    class Meta:
        verbose_name = 'مربیان'
        verbose_name_plural = 'مربیان'

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.user.full_name)
            slug = base_slug
            counter = 1
            while CoachProfile.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)
