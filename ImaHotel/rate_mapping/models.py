import datetime
from django.db import models
from hotel.models import Hotel
# Create your models here.

class RateMapping(models.Model):
    rate_plan_name = models.CharField("Rate Plan Name",max_length=150,blank=True,null=True)
    rm_add_date = models.DateField(default=datetime.date.today,blank=True,null=True)
    hotel = models.ForeignKey(Hotel,on_delete=models.CASCADE)
    default_status = models.BooleanField(default=False, verbose_name='Default Status')
    class Meta:
        db_table = 'rate_mapping'