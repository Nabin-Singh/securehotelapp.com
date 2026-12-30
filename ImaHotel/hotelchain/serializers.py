from rest_framework import serializers
from .models import HotelChain

class HotelChainSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelChain
        fields = "__all__"


class HotelChainUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelChain
        fields = ("hotel_chain_name", "hotel_chain_contact_number","hotel_chain_email_address","hotel_chain_website","address_line1","address_line2","city","state","country","zipcode")
