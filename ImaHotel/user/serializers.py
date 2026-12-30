from rest_framework import serializers
from user.models import CustomUser,Profile

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'email']

class ProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields=("first_name","last_name","phone_number","age","gender")
    
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile      
        fields = "__all__"
