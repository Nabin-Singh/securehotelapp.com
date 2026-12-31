from django.contrib import admin
from .models import HotelChain


@admin.register(HotelChain)
class HotelChainAdmin(admin.ModelAdmin):
    list_display = ('hotel_chain_name', 'user', 'hotel_chain_email_address', 'hotel_chain_website', 'city')
    search_fields = ('hotel_chain_name', 'hotel_chain_email_address', 'city')
    filter_horizontal = ('staff_users',)
