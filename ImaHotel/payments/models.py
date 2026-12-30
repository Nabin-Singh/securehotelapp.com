from django.db import models
from guests.models import Guest
from hotel.models import Hotel
from datetime import datetime
# Create your models here.
class OrderDetail(models.Model):

    id = models.BigAutoField(primary_key=True)

    # You can change as a Foreign Key to the user model
    customer_email = models.EmailField(verbose_name='Customer Email')

    amount = models.IntegerField(verbose_name='Amount')

    stripe_payment_intent = models.CharField(max_length=200)

    # This field can be changed as status
    has_paid = models.BooleanField(default=False,verbose_name='Payment Status')

    #created_on = models.DateTimeField(auto_now_add=True)
    created_on = models.DateField(default=datetime.now)

    #updated_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateField(default=datetime.now)

    total_room = models.CharField("Total Room",max_length=100,blank=True,null=True)

    guests = models.ForeignKey(Guest, on_delete=models.CASCADE,related_name="payments")

    hotel_id = models.ForeignKey(Hotel,on_delete=models.DO_NOTHING,null=True)

    class Meta:
        db_table = 'payments_orderdetail'