from rest_framework import serializers
from .models import RoomType,RoomNumber,RoomTypeDetail,RoomTypeInclusion,RoomTypeTermsConditions
from mealplan.serializers import MealPlanSerializer
from amenities.serializers import AmenitiesSerializer
from django.conf import settings
# RoomType Serializer #

class RoomTypeSerializer(serializers.ModelSerializer):       
    class Meta:
        model = RoomType
        fields = "__all__"
        read_only_fields = ['room_image_url']

class RoomTypeShowSerializer(serializers.ModelSerializer):
    meal_plan = MealPlanSerializer(many=True,read_only=True)
    room_amenities=AmenitiesSerializer(many=True,read_only=True)      
    room_image_url=serializers.SerializerMethodField()
    
    class Meta:
        model = RoomType
        fields = "__all__"
        read_only_fields = ['room_image_url']

    def get_room_image_url(self, instance):
        return (settings.BASE_URL+instance.room_image_url.url if instance.room_image_url else '')

class RoomTypePicSerializer(serializers.ModelSerializer):  
    class Meta:
        model = RoomType
        fields = ['room_image_url']

class RoomTypeUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = RoomType
        fields = [
            "room_type_name",
            "room_type_abbreviation",
            "room_cost",
            "room_type_description",
            "smoke_friendly",
            "pet_friendly",
            "meal_plan",
            "room_amenities",
        ]

# RoomNumber Serializer #
class RoomNumberSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomNumber
        fields = "__all__"      

class RoomNumberUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomNumber
        fields = [
            "room_number",
            "rn_add_date",                       
        ]

# RoomType Detail Serializer #
class RoomTypeDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomTypeDetail
        fields = "__all__"

class RoomTypeDetailUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomTypeDetail
        fields = [
            "max_adults",
            "max_children",
            "max_pax",
            "default_number_of_child",
            "total_number_of_guests",
            "base_occupancy",   
            "ideal_occupancy", 
            "room_size",
            "sync_room_type_on_ota", 
            "exclude_from_revenue", 
            "exclude_from_occupancy", 
            "exclude_from_upgrade",   
            "rtd_add_date",             
        ]

# RoomType Inclusion Serializer #
class RoomTypeInclusionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomTypeInclusion
        fields = "__all__"

class RoomTypeInclusionUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomTypeInclusion
        fields = ["inclusions_details",]

# RoomType TermsConditions Serializer #
class RoomTypeTermsConditionsSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomTypeTermsConditions
        fields = "__all__"

class RoomTypeTermsConditionsUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomTypeTermsConditions
        fields = ["terms_conditions_details",]