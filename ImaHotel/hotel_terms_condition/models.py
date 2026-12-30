from django.db import models
from hotel.models import Hotel
import datetime

# Create your models here.
class HotelTermsCondition(models.Model):
    terms_conditions_details = models.TextField("Terms Condition Details",blank=True,null=True)
    hotels = models.ForeignKey(Hotel,on_delete=models.DO_NOTHING)
    rtc_add_date = models.DateField(default=datetime.date.today,blank=False,null=False)

    class Meta:
        db_table = "hotel_terms_condition"
