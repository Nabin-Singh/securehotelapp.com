import datetime
from django.db import models
from django.conf import settings
from hotelchain.models import HotelChain
from amenities.models import Amenities

User = settings.AUTH_USER_MODEL
def upload_location(instance, filename):
	file_path = '/{hotel_id}/logo-{filename}'.format(hotel_id=str(instance.hotel.id), filename=filename)
	return file_path

class Hotel(models.Model):    
    hotel_name=models.CharField("Hotel Name", max_length=45, blank=True, null=True)
    hotel_contact_number=models.CharField("Hotel Contact Number", max_length=12, blank=True, null=True)
    hotel_email_address=models.EmailField("Hotel Email Address", unique=True,null=True)
    hotel_website=models.URLField("Hotel Website", blank=True, null=True)
    hotel_description=models.TextField("Short Description", blank = True)
    hotel_floor_count=models.IntegerField("Floor Count", blank = True)
    hotel_room_count=models.IntegerField("Room Count", blank = True,default=None)
    star_ratings_star_rating=models.IntegerField("Hotel Star Rating", blank = True)
    check_in_time=models.TimeField("Check in Time", blank = True)
    check_out_time=models.TimeField("Check out Time", blank = True)
    address_line1 = models.TextField("Address Line1",blank=True)
    address_line2 = models.TextField("Address Line2",blank=True)
    city = models.CharField('Hotel City',max_length=100,blank=True,null=True)
    state = models.CharField('Hotel State',max_length=45,blank=True,null=True)
    country = models.CharField('Hotel Country',max_length=45,null=True,blank=True)
    zipcode = models.CharField('Hotel Zipcode',max_length=20,blank=True,null=True)
    timezone= models.CharField("Hotel Name",max_length=100,blank=True, null=True)
    language=models.CharField("Language", max_length=50, blank=True, null=True)
    hotel_chain=models.ForeignKey(HotelChain,on_delete=models.DO_NOTHING)
    hotel_amenities=models.ManyToManyField(Amenities, blank=True, null=True)
    h_add_date=models.DateField(default=datetime.date.today,blank=False,null=False)

    class Meta:
        db_table = "hotel"
        # get_latest_by = 'hotel_chain_id'

    def __str__(self):
        if self.id==None:
            return "ERROR-HOTEL CHAIN IS NULL"
        return self.hotel_name


class HotelServices(models.Model):    
    service_name = models.CharField("Service Name", max_length=100, blank=True, null=True)
    service_description = models.TextField("Service Description", blank=True, null=True)
    service_cost = models.CharField("Service Cost", max_length=45, blank=True, null=True)
    hotel = models.ForeignKey(Hotel, on_delete=models.DO_NOTHING)
    hs_add_date = models.DateField(default=datetime.date.today, blank=False, null=False)

    class Meta:
        db_table = "hotel_services"
    

class PropertyDetail(models.Model):
    property_segment = models.CharField("Property Segment", max_length=100,null=True)
    property_legal_name = models.CharField("Hotel Legal Name", max_length=100, null=True)
    location_map_url = models.TextField("Hotel map url", blank=True, null=True)
    latitude = models.CharField("Latitude",max_length=100, blank=True, null=True)
    longitude = models.CharField("Longitude",max_length=100, blank=True, null=True)    
    location_code = models.CharField("Hotel Location Code", max_length=45, null=True)
    hotel_logo = models.ImageField(upload_to='pic', null=True, blank=True)
    hotel = models.ForeignKey(Hotel,on_delete=models.DO_NOTHING)
    pd_add_date = models.DateField(default=datetime.date.today,blank=False,null=False)
    banner_image = models.ImageField(upload_to='banner_pic', null=True, blank=True)

    class Meta:
        db_table = "hotel_detail"  

    def __str__(self):
        if self.id==None:
            return "ERROR-HOTEL PROPERTY DETAIL IS NULL"
        return self.property_segment