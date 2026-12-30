import datetime
from django.db import models
from hotel.models import Hotel
from django.conf import settings

class MealPlan(models.Model):   
    display_name = models.CharField("Display Name",max_length=100, blank=True, null=True)
    short_display_name = models.CharField("Short Display Name",max_length=100, blank=True, null=True)
    constant_name = models.CharField("Constant Name",max_length=100, blank=True, null=True)
    mp_add_date = models.DateField(default=datetime.date.today,blank=False,null=False)
    hotel = models.ForeignKey(Hotel,on_delete=models.CASCADE,null=True)

    class Meta:
        db_table = "meal_plan"
        # get_latest_by = 'hotel_chain_id'

    def __str__(self):        
        return self.short_display_name

