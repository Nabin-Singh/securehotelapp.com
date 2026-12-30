import datetime
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import ugettext_lazy as _
#from django.contrib.auth.models import User
from .managers import CustomUserManager
from django.conf import settings

User=settings.AUTH_USER_MODEL

class CustomUser(AbstractUser):
    username = None
    first_name = None
    last_name = None
    email = models.EmailField(_('email address'), unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = CustomUserManager()   
    
    def __str__(self):
        return self.email

class Profile(models.Model):
    GENDER_CHOICES = (('M', 'Male'),('F', 'Female'),)    
    first_name = models.CharField(max_length=50, unique=False)
    last_name = models.CharField(max_length=50, unique=False)
    phone_number = models.CharField(max_length=10, unique=False, null=False, blank=False)
    age = models.PositiveIntegerField(null=False, blank=False)    
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    user = models.OneToOneField(User,unique=True ,on_delete=models.CASCADE)
    p_add_date=models.DateField(default=datetime.date.today,blank=False,null=False)

    class Meta:
        '''
        to set table name in database
        '''
        db_table = "profile"