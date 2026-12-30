import datetime
from django.db import models
from hotel.models import Hotel
from amenities.models import Amenities
from mealplan.models import MealPlan

def upload_location(instance, filename):
	file_path = '/{hotel_id}/{room_type_name}-{filename}'.format(hotel_id=str(instance.hotel.id),room_type_name=str(instance.room_type_name), filename=filename)
	return file_path

class RoomType(models.Model):
    GEEKS_CHOICES = [('YES', 'Yes'),('NO', 'No'),]   
    room_type_name = models.CharField("Room Type", max_length=100,null=True)
    room_type_abbreviation = models.CharField("Room Type Abbreviation", max_length=45, null=True)
    room_cost = models.IntegerField("Room Cost", blank=True, null=True)  
    room_type_description = models.TextField("Room Description", blank=True)
    smoke_friendly = models.CharField("Smoke Friendly", max_length=4, choices = GEEKS_CHOICES)    
    pet_friendly = models.CharField("Pet Friendly", max_length=4, choices = GEEKS_CHOICES)
    room_image_url=models.ImageField(upload_to='pic', null=True, blank=True)
    hotel= models.ForeignKey(Hotel,on_delete=models.CASCADE, related_name="roomtype")    
    room_amenities = models.ManyToManyField(Amenities, null=True, blank=True)
    meal_plan = models.ManyToManyField(MealPlan, null=True, blank=True)    
    rt_add_date = models.DateField(default=datetime.date.today,blank=False,null=False)

    class Meta:
        db_table = "room_type"      

    def __str__(self):
        if self.id==None:
            return "ERROR-HOTEL CHAIN IS NULL"
        return self.room_type_name

class RoomTypeDetail(models.Model):
    GEEKS_CHOICES = [('YES', 'Yes'),('NO', 'No')]   
    max_adults = models.IntegerField("Max Adult", blank=True, null=True)
    max_children = models.IntegerField("Max Children", blank=True, null=True)
    max_pax = models.IntegerField("Max Pax", blank=True, null=True)
    default_number_of_child= models.IntegerField("Default Number of Child", blank=True, null=True)
    total_number_of_guests= models.IntegerField("Total Number of Guests", blank=True, null=True)
    base_occupancy= models.IntegerField("Base Occupancy", blank=True, null=True)
    ideal_occupancy= models.IntegerField("Ideal Occupancy", blank=True, null=True)
    room_size= models.CharField("Room Size", max_length=30, null=True, blank=True, default=None)    
    sync_room_type_on_ota=models.CharField("Sync. Room type on OTA", max_length=4, choices = GEEKS_CHOICES)    
    exclude_from_revenue=models.CharField("Exclude from revenue", max_length=4, choices = GEEKS_CHOICES)    
    exclude_from_occupancy=models.CharField("Exclude from occupancy", max_length=4, choices = GEEKS_CHOICES)    
    exclude_from_upgrade=models.CharField("Exclude from upgrade", max_length=4, choices = GEEKS_CHOICES)    
    room_type= models.ForeignKey(RoomType,on_delete=models.CASCADE,related_name="roomtypedetail")
    rtd_add_date = models.DateField(default=datetime.date.today,blank=False,null=False)

    class Meta:
        db_table = "room_type_detail"

# class RoomNumber(models.Model):    
#     room_number = models.IntegerField("Room Number", blank=True, null=True)    
#     room_type= models.ForeignKey(RoomType,on_delete=models.DO_NOTHING)    
#     rn_add_date = models.DateField(default=datetime.date.today,blank=False,null=False)

#     class Meta:
#         db_table = "room_number" 

class RoomNumber(models.Model):    
    room_number = models.IntegerField("Room Number", blank=True, null=True)    
    room_type= models.ForeignKey(RoomType,on_delete=models.CASCADE,related_name='roomnumber')
    rn_add_date = models.DateField(default=datetime.date.today,blank=False,null=False)
    hotels = models.ForeignKey(Hotel,on_delete=models.CASCADE,blank=True,null=True)

    class Meta:
        db_table = "room_number"

class RoomTypeInclusion(models.Model):
    GEEKS_CHOICES = [('YES', 'Yes'),('NO', 'No'),]   
    inclusions_details = models.TextField("Room Inclusions", blank=True)
    room_type= models.ForeignKey(RoomType,on_delete=models.CASCADE, related_name="roomtypeinclusion")
    ri_add_date = models.DateField(default=datetime.date.today,blank=False,null=False)

    class Meta:
        db_table = "room_type_inclusion"

class RoomTypeTermsConditions(models.Model):
    GEEKS_CHOICES = [('YES', 'Yes'),('NO', 'No'),]   
    terms_conditions_details = models.TextField("Room Terms Conditions", blank=True)
    room_type= models.ForeignKey(RoomType,on_delete=models.CASCADE, related_name='room_terms_condition')    
    tc_add_date = models.DateField(default=datetime.date.today,blank=False,null=False)

    class Meta:
        db_table = "room_type_terms_condition"

