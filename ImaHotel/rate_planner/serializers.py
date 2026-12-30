from rest_framework import serializers
from rate_plan.models import RatePlan

class Rate_Plan_Serializer(serializers.ModelSerializer):
    class Meta:
        model = RatePlan
        fields = ['single','double','extra_person','extra_child','meal_plan_name','room_type_name']