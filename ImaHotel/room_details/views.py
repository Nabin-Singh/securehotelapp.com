from rest_framework import generics,status
from rooms.models import RoomType
from .serializers import RoomTypeSerializer
from rest_framework.response import Response
from hotel.models import Hotel
from hotel.serializers import HotelShowSerializer
from rooms.models import RoomNumber
from rooms.serializers import RoomNumberSerializer

from json import loads
import json

# Create your views here.


class CheckAvailableHotelInRooms(generics.ListCreateAPIView):
    authentication_classes = []  # disables authentication
    permission_classes = []  # disables permission
    def get(self, request, *args, **kwargs):
        try:
            hotel_id = request.GET.getlist('hotel_id')
            checkIn = request.GET.getlist('check_in_date')
            checkOut = request.GET.getlist('check_out_date')

            hotel = Hotel.objects.filter(id=hotel_id[0])
            if hotel:
                hotel_serializer = HotelShowSerializer(hotel, many=True)

                room_number = RoomNumber.objects.raw("SELECT *FROM room_number WHERE room_number NOT IN (SELECT DISTINCT room_number FROM bookings WHERE check_in_date < '" + str(checkOut[0]) + "' AND check_out_date > '" + str(checkIn[0]) + "' AND hotel_id_id ='" + hotel_id[0] + "') AND hotels_id='" + hotel_id[0] + "'")
                room_number_serializer = RoomNumberSerializer(room_number,many=True)

                room_numbers = loads(json.dumps(room_number_serializer.data))

                if len(room_numbers) > 0:

                    room_type = RoomType.objects.filter(hotel_id=hotel_id[0])
                    room_type_serializer = RoomTypeSerializer(room_type, many=True)

                    room_details = {
                        "room_number": room_number_serializer.data,
                        "room_type": room_type_serializer.data,
                    }
                    if room_details:
                        status_code = status.HTTP_200_OK
                        response = {
                            "success":"True",
                            "status_code":status_code,
                            "message":"Room Number details are Fetched Successfully",
                            "data":room_details,
                            "error":"",
                        }
                    else:
                        status_code = status.HTTP_200_OK
                        response = {
                            "success":"False",
                            "status_code":status_code,
                            "message":"Room Number Details are not fetched",
                            "data":[],
                            "error": "",
                        }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"When I arrived at my hotel to check in they advised there was no room available and they had contacted the agent to let them know as the hotel was full",
                        "data":[],
                        "error":"",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Room Number Details this id can not be Fetched",
                    "data":[],
                    "error":""
                }

        except Exception as e:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Room Details are not fetched",
                "data":[],
                "error":str(e),
            }

        return Response(response,status=status_code)


class CheckAvailableHotelInRooms2(generics.ListCreateAPIView):
    authentication_classes = []  # disables authentication
    permission_classes = []  # disables permission
    def get(self, request, *args, **kwargs):
        try:
            hotel_id = request.GET.getlist('hotel_id')
            checkIn = request.GET.getlist('check_in_date')
            checkOut = request.GET.getlist('check_out_date')

            hotel = Hotel.objects.filter(id=hotel_id[0])
            if hotel:
                hotel_serializer = HotelShowSerializer(hotel, many=True)

                room_number = RoomNumber.objects.raw("SELECT *FROM room_number WHERE room_number NOT IN (SELECT DISTINCT room_number FROM bookings WHERE check_in_date < '" + str(checkOut[0]) + "' AND check_out_date > '" + str(checkIn[0]) + "' AND hotel_id_id ='" + hotel_id[0] + "') AND hotels_id='" + hotel_id[0] + "'")
                room_number_serializer = RoomNumberSerializer(room_number,many=True)

                room_numbers = loads(json.dumps(room_number_serializer.data))
                print("room_numbers",room_numbers)

                if len(room_numbers) > 0:
                    room_type = RoomType.objects.filter(hotel_id=hotel_id[0])
                    room_type_serializer = RoomTypeSerializer(room_type, many=True)

                    room_details = {
                        "room_number": room_number_serializer.data,
                        "room_type": room_type_serializer.data,
                    }
                    if room_details:
                        status_code = status.HTTP_200_OK
                        response = {
                            "success":"True",
                            "status_code":status_code,
                            "message":"Room Number details are Fetched Successfully",
                            "data":room_details,
                            "error":"",
                        }
                    else:
                        status_code = status.HTTP_200_OK
                        response = {
                            "success":"False",
                            "status_code":status_code,
                            "message":"Room Number Details are not fetched",
                            "data":[],
                            "error": "",
                        }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"When I arrived at my hotel to check in they advised there was no room available and they had contacted the agent to let them know as the hotel was full",
                        "data":[],
                        "error":"",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Room Number Details this id can not be Fetched",
                    "data":[],
                    "error":""
                }

        except Exception as e:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Room Details are not fetched",
                "data":[],
                "error":str(e),
            }

        return Response(response,status=status_code)