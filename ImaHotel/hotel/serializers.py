from rest_framework import serializers
from .models import Hotel,HotelServices,PropertyDetail
from amenities.serializers import AmenitiesSerializer
from django.conf import settings

class HotelSerializer(serializers.ModelSerializer):   
    class Meta:
        model = Hotel
        fields = "__all__"

class HotelShowSerializer(serializers.ModelSerializer):
    #hotel_amenities = serializers.StringRelatedField(many=True)
    hotel_amenities = AmenitiesSerializer(many=True,read_only=False)
    class Meta:
        model = Hotel
        fields = "__all__"

class HotelUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        # fields = (
        #     "hotel_name",
        #     "hotel_contact_number",
        #     "hotel_email_address",
        #     "hotel_website",
        #     "hotel_description",
        #     "hotel_floor_count",
        #     "hotel_room_count",
        #     "star_ratings_star_rating",
        #     "check_in_time",
        #     "check_out_time",
        #     "timezone",
        #     "language", 
        #     "hotel_amenities",
        #     "h_add_date",              
        # )
        fields = "__all__"

class HotelServicesSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelServices
        fields = "__all__"

class HotelServicesUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelServices
        fields = ["service_name","service_description","service_cost",]


class PropertyDetailSerializer(serializers.ModelSerializer):
    hotel_logo = serializers.SerializerMethodField()
    banner_image = serializers.SerializerMethodField()
    class Meta:
        model = PropertyDetail
        fields = "__all__"
        read_only_fields = ['hotel_logo','banner_image']

    def get_hotel_logo(self, instance):
        return (settings.BASE_URL + instance.hotel_logo.url if instance.hotel_logo else '')

    def get_banner_image(self, instance):
        return (settings.BASE_URL + instance.banner_image.url if instance.banner_image else '')

class PropertyDetailPicSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyDetail
        fields = ['hotel_logo','banner_image']


class PropertyDetailUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyDetail
        fields = (
            "location_map_url",
            "latitude",
            "longitude",
            "property_segment",
            "property_legal_name",
            "location_code",           
        )