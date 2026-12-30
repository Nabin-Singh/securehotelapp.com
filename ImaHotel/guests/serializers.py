from rest_framework import serializers
from .models import Guest
from bookings.serializers import BookingSerializer
from payments.serializers import PaymentSerializer

class GuestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Guest
        fields = '__all__'

class GuestShowSerializer(serializers.ModelSerializer):
    bookings = BookingSerializer(many=True, read_only=True)
    payments = PaymentSerializer(many=True, read_only=True)
    class Meta:
        model = Guest
        fields = '__all__'