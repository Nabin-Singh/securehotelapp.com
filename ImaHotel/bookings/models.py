from datetime import datetime
from django.db import models
from hotel.models import Hotel
from guests.models import Guest
from payments.models import OrderDetail

# Create your models here.

class Booking(models.Model):
    booking_date = models.DateField(default=datetime.now)
    duration_of_stay = models.CharField('Duration of Stay', max_length=45, blank=True, null=True)
    check_in_date = models.DateField(default=datetime.now)
    check_out_date = models.DateField(default=datetime.now)
    booking_payment_type = models.CharField('Booking Payment Type', max_length=45, blank=True, null=True)
    total_rooms_booked = models.CharField('Totals Room Booked', max_length=45, blank=True, null=True)
    hotel_id = models.ForeignKey(Hotel, on_delete=models.CASCADE, null=True, related_name='bookings')
    taxable_amount = models.CharField('Taxable Amount',max_length=45,null=True,blank=True)
    total_tax = models.CharField('Total Tax',max_length=45,null=True,blank=True)
    total_amount = models.CharField('Total Amount', max_length=45, blank=True, null=True)
    adults = models.CharField('Adults',max_length=45, blank=True, null=True)
    children = models.CharField('Children', max_length=45, blank=True, null=True)
    infants = models.CharField('Infants',max_length=45, blank=True, null=True)
    check_in_time = models.TimeField('Check In Time', blank=True)
    check_out_time = models.TimeField('Check Out Time',blank=True)
    room_number = models.CharField('Room Number',max_length=12,blank=True,null=True)
    guests = models.ForeignKey(Guest, on_delete=models.CASCADE,related_name="bookings")
    property_name = models.CharField("Property Name",max_length=200,blank=True,null=True)
    room_categories = models.CharField("Room Categories",max_length=150,blank=True,null=True)
    meal_plan = models.CharField("Meal Plan",max_length=45,blank=True,null=True)
    booking_email = models.CharField("Booking Email",max_length=200,blank=True,null=True)

    class Meta:
        db_table = 'bookings'

    # def __str__(self):
    #     if self.id==None:
    #         return "Bookings is Null"
    #     return self.booking_date
