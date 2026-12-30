import json
from rest_framework import generics
from payments.models import OrderDetail
from guests.models import Guest
from guests.serializers import GuestSerializer
from guests.serializers import GuestShowSerializer
from bookings.models import Booking

from bookings.serializers import BookingSerializer
from payments.serializers import PaymentSerializer
from rest_framework import status
from rest_framework.response import Response
# Create your views here.
class PaymentConfirmed(generics.ListCreateAPIView):
    authentication_classes = []
    permission_classes = []
    def get(self, request, *args, **kwargs):
        try:
            hotel_id = request.GET.getlist("hotel_id")
            bookings = Guest.objects.filter(hotel_id=hotel_id[0]).filter(payments__has_paid=1)
            if bookings:
                bookings_serializer = GuestShowSerializer(bookings, many=True)

                if bookings_serializer:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Payment Details Fetched Successfully",
                        "data":bookings_serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Payment Details are not fetched",
                        "data":[],
                        "error":"",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Payment Details this Id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        except Exception as e:
            status_code =status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Payment Details are not Fetched",
                "data":[],
                "error":str(e),
            }
        return Response(response,status=status_code)


class PaymentFailure(generics.ListCreateAPIView):
    authentication_classes = []
    permission_classes = []
    def get(self, request, *args, **kwargs):
        try:
            hotel_id = request.GET.getlist("hotel_id")
            bookings = Guest.objects.filter(hotel_id=hotel_id[0]).filter(payments__has_paid=0)
            if bookings:
                bookings_serializer = GuestShowSerializer(bookings, many=True)

                if bookings_serializer:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Payment Details Fetched Successfully",
                        "data":bookings_serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Payment Details are not fetched",
                        "data":[],
                        "error":"",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Payment Details this Id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        except Exception as e:
            status_code =status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Payment Details are not Fetched",
                "data":[],
                "error":str(e),
            }
        return Response(response,status=status_code)


class PaymentConfirmedSearchDateWise(generics.ListCreateAPIView):
    authentication_classes = []
    permission_classes = []
    def get(self, request, *args, **kwargs):
        try:
            hotel_id = request.GET.getlist("hotel_id")
            start_date = request.GET.getlist("start_date")
            end_date = request.GET.getlist("end_date")
            bookings = Guest.objects.filter(hotel_id=hotel_id[0]).filter(payments__has_paid=1).filter(guest_booking_date__lt=end_date[0],guest_checkout_date__gt=start_date[0])
            if bookings:
                bookings_serializer = GuestShowSerializer(bookings, many=True)
                if bookings_serializer:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Payment Details Fetched Successfully",
                        "data":bookings_serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Payment Details are not fetched",
                        "data":[],
                        "error":"",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Payment Details this Id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        except Exception as e:
            status_code =status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Payment Details are not Fetched",
                "data":[],
                "error":str(e),
            }
        return Response(response,status=status_code)


class PaymentFailureSearchDateWise(generics.ListCreateAPIView):
    authentication_classes = []
    permission_classes = []
    def get(self, request, *args, **kwargs):
        try:
            hotel_id = request.GET.getlist("hotel_id")
            start_date = request.GET.getlist("start_date")
            end_date = request.GET.getlist("end_date")
            bookings = Guest.objects.filter(hotel_id=hotel_id[0]).filter(payments__has_paid=0).filter(guest_booking_date__lt=end_date[0],guest_checkout_date__gt=start_date[0])
            if bookings:
                bookings_serializer = GuestShowSerializer(bookings, many=True)
                if bookings_serializer:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Payment Details Fetched Successfully",
                        "data":bookings_serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Payment Details are not fetched",
                        "data":[],
                        "error":"",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Payment Details this Id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        except Exception as e:
            status_code =status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Payment Details are not Fetched",
                "data":[],
                "error":str(e),
            }
        return Response(response,status=status_code)

class InvoiceReservation(generics.ListCreateAPIView):
    authentication_classes = []
    permission_classes = []
    def get(self, request, *args, **kwargs):
        try:
            guest_id = request.GET.getlist("guest_id")
            bookings = Guest.objects.filter(id=guest_id[0])
            if bookings:
                bookings_serializer = GuestShowSerializer(bookings, many=True)
                if bookings_serializer:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Invoice Details Fetched Successfully",
                        "data":bookings_serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Invoice Details are not fetched",
                        "data":[],
                        "error":"",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Invoice Details this Id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        except Exception as e:
            status_code =status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Invoice Details are not Fetched",
                "data":[],
                "error":str(e),
            }
        return Response(response,status=status_code)

