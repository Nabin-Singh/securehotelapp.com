from rest_framework import serializers
from .models import Amenities


class AmenitiesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenities
        fields = "__all__"

class AmenitiesUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenities
        fields = ("amenities_name","amenities_type","am_add_date",)