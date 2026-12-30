from django.db import models
from rate_mapping.models import RateMapping
from hotel.models import Hotel
from rooms.models import RoomType

# Create your models here.

class RatePlan(models.Model):
    single = models.IntegerField("Single",blank=True,null=True)
    double = models.IntegerField("Double",blank=True,null=True)
    extra_person = models.IntegerField("Extra Person",blank=True,null=True)
    extra_child = models.IntegerField("Extra Child",blank=True,null=True)
    meal_plan_name = models.CharField("MealPlan",max_length=45,blank=True,null=True)
    room_type_name = models.CharField("RoomType",max_length=45,blank=True,null=True)
    rate_mapping = models.ForeignKey(RateMapping,on_delete=models.CASCADE,null=True)
    hotel = models.ForeignKey(Hotel,on_delete=models.CASCADE,null=True)
    room_type_id = models.ForeignKey(RoomType,on_delete=models.CASCADE,null=True)
    weekday = models.CharField("Weekday", max_length=45, blank=True,null=True)

    class Meta:
        db_table = "rate_plan"