from rest_framework import serializers
from rooms.serializers import RoomTypeDetailSerializer, RoomTypeInclusionSerializer, RoomNumberSerializer, RoomTypeTermsConditionsSerializer
from mealplan.serializers import MealPlanSerializer
from amenities.serializers import AmenitiesSerializer
from rooms.models import RoomType
from django.conf import settings

class RoomTypeSerializer(serializers.ModelSerializer):
    roomtypedetail = RoomTypeDetailSerializer(many=True, read_only=True)
    roomtypeinclusion = RoomTypeInclusionSerializer(many=True, read_only=True)
    meal_plan = MealPlanSerializer(many=True, read_only=True)
    room_amenities = AmenitiesSerializer(many=True, read_only=True)
    roomnumber = RoomNumberSerializer(many=True,read_only=True)
    room_terms_condition = RoomTypeTermsConditionsSerializer(many=True,read_only=True)
    room_image_url = serializers.SerializerMethodField()

    class Meta:
        model = RoomType
        fields = "__all__"
        read_only_fields = ['room_image_url']

    def get_room_image_url(self, instance):
        # room_image_url = instance.room_image_url.url
        # return settings.BASE_URL+room_image_url
        return (settings.BASE_URL + instance.room_image_url.url if instance.room_image_url else '')

