# Create your models here.
import uuid
from django.db import models
from django.contrib.auth import get_user_model
from django.db.models.deletion import DO_NOTHING
from django.conf import settings

User = settings.AUTH_USER_MODEL


class HotelChain(models.Model):
    user = models.ForeignKey(User,on_delete=models.DO_NOTHING)
    staff_users = models.ManyToManyField(
        User,
        blank=True,
        related_name='staff_hotel_chains',
        help_text='Additional staff accounts (manager, front desk, reservations, accounts) allowed to view this chain and its hotels.',
    )
    hotel_chain_name = models.CharField("Hotel Chain Name", max_length=45, blank=True, null=True)
    hotel_chain_contact_number = models.CharField("Hotel Chain Phone", max_length=12, blank=True, null=True)
    hotel_chain_email_address = models.EmailField("Hotel Chain Email Address", unique=True,null=True)
    hotel_chain_website = models.URLField("Hotel Chain Website", blank=True, null=True)
    address_line1 = models.CharField(max_length=100, blank=True, null=True)
    address_line2 = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField("Hotel Chain City", max_length=45, null=True)
    state = models.CharField("Hotel Chain State", max_length=45, null=True)
    country = models.CharField("Hotel Chain Country", max_length=45, null=True)
    zipcode = models.CharField("Hotel Chain Zip Code", max_length=20, null=True)

    class Meta:
        db_table = "hotel_chain"
        # get_latest_by = 'hotel_chain_id'

    def __str__(self):
        if self.id==None:
            return "ERROR-HOTEL CHAIN IS NULL"
        return self.hotel_chain_name
