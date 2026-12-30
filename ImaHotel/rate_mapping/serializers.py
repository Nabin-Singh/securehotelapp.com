from rest_framework import serializers
from rate_mapping.models import RateMapping

class RateMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = RateMapping
        fields = "__all__"