from rest_framework import serializers
from .models import Taxes_Setup

class Taxes_Setup_Serializer(serializers.ModelSerializer):
    class Meta:
        model = Taxes_Setup
        fields = "__all__"