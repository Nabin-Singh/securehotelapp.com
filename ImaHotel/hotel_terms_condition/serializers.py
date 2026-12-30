from rest_framework import serializers
from .models import HotelTermsCondition


class HotelTermsConditionSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelTermsCondition
        fields = "__all__"