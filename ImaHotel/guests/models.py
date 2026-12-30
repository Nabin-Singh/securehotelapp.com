from django.db import models
from datetime import datetime
from hotel.models import Hotel
# Create your models here.

class Guest(models.Model):
    guest_first_name=models.CharField('Guest First Name',max_length=45,blank=True,null=True)
    guest_last_name=models.CharField('Guest Last Name',max_length=45,blank=True,null=True)
    guest_contact_number=models.CharField('Guest Contact Number',max_length=20,blank=True,null=True)
    guest_email_address=models.EmailField('Guest Email Address',max_length=45,blank=True,null=True)
    guest_special_requests=models.TextField("Guest Special Request",blank=True,null=True)
    guest_booking_date=models.DateField(default=datetime.now)
    guest_checkout_date=models.DateField(default=datetime.now)
    hotel_id =models.ForeignKey(Hotel,on_delete=models.DO_NOTHING,null=True)

    class Meta:
        db_table = 'guests'