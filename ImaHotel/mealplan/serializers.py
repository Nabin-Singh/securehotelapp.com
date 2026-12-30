from rest_framework import serializers
from .models import MealPlan


class MealPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = MealPlan
        fields = "__all__"

class MealPlanUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = MealPlan
        fields = [
            "display_name",
            "short_display_name",
            "constant_name",            
            "mp_add_date",             
        ]