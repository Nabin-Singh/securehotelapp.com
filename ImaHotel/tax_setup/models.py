import datetime

from django.db import models
from hotel.models import Hotel
# Create your models here.

class Taxes_Setup(models.Model):
    taxes = models.CharField("Taxes",max_length=45,blank=True,null=True)
    taxes_name = models.CharField("Taxes Name",max_length=150,blank=True,null=True)
    taxes_date = models.DateField(default=datetime.date.today,blank=True,null=True)
    hotels = models.ForeignKey(Hotel,on_delete=models.CharField,null=True)

    class Meta:
        db_table = "taxes"