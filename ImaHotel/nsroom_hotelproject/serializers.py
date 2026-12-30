from rooms.models import RoomType
from rooms.models import RoomTypeDetail
from rooms.models import RoomTypeInclusion
from rest_framework import serializers
from rooms.models import RoomNumber
from hotel.models import Hotel
from bookings.models import Booking
from mealplan.serializers import MealPlanSerializer
from amenities.serializers import AmenitiesSerializer

class RoomTypeInclusionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomTypeInclusion
        fields = "__all__"

class RoomNumberSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomNumber
        fields = "__all__"

class RoomTypeDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = RoomTypeDetail
        fields = "__all__"

class RoomTypeSerializer(serializers.ModelSerializer):
    roomtypedetail = RoomTypeDetailSerializer(many=True, read_only=True)
    roomtypeinclusion = RoomTypeInclusionSerializer(many=True, read_only=True)
    meal_plan = MealPlanSerializer(many=True, read_only=True)
    room_amenities = AmenitiesSerializer(many=True, read_only=True)
    class Meta:
        model = RoomType
        fields = "__all__"

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

class HotelSerializer(serializers.ModelSerializer):
    roomtype = RoomTypeSerializer(many=True, read_only=True)
    hotel_amenities = AmenitiesSerializer(many=True, read_only=True)
    class Meta:
        model = Hotel
        fields = '__all__'

class HotelCheckIdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = "__all__"
