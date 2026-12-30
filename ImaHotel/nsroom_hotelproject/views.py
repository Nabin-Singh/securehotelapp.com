from rest_framework import generics
from rest_framework.response import Response
from rooms.models import RoomNumber
from .serializers import RoomNumberSerializer, HotelSerializer, BookingSerializer, HotelCheckIdSerializer, RoomTypeSerializer
from rest_framework import status
from bookings.models import Booking
from hotel.models import Hotel
from datetime import datetime
from rooms.models import RoomType

from json import loads
import json

# Create your views here.

class CheckOccupiedRooms(generics.ListCreateAPIView):
    authentication_classes = []  # disables authentication
    permission_classes = []  # disables permission
    def get(self, request, *args, **kwargs):
        hotel_id = request.GET.getlist('hotel_id')
        checkIn = request.GET.getlist('check_in_date')
        checkOut = request.GET.getlist('check_out_date')

        TotalRoomBooked = 0
        checkOccupiedRoom = Booking.objects.raw("SELECT DISTINCT room_number,id FROM bookings WHERE check_in_date < '"+ checkOut[0] +"' AND check_out_date > '"+ checkIn[0] +"' AND hotel_id_id='"+ hotel_id[0] +"'")
        for booking in checkOccupiedRoom:
            TotalRoomBooked = TotalRoomBooked + int(booking.total_rooms_booked)
        print("TotalRoomBooked",TotalRoomBooked)

        serializer = BookingSerializer(checkOccupiedRoom, many=True)
        if checkOccupiedRoom:
            status_code = status.HTTP_200_OK
            response = {
                "success": "True",
                "status code": status_code,
                "message": "Rooms are Booked list for this check in date and check out date",
                "data": serializer.data,
                "error": "",
            }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success": "False",
                "status code": status_code,
                "message": "Rooms are Not Booked for this check in date and check out date",
                "data": [],
                "error": "",
            }

        return Response(response, status=status_code)


class CheckAvailableRooms(generics.ListCreateAPIView):
    authentication_classes = []  # disables authentication
    permission_classes = []  # disables permission

    def get(self, request, *args, **kwargs):
        global check_out_date, check_in_date, hotelsID
        hotel_id = request.GET.getlist('hotel_id')
        checkIn = request.GET.getlist('check_in_date')
        checkOut = request.GET.getlist('check_out_date')

        contacts = RoomNumber.objects.raw("SELECT *FROM room_number WHERE room_number NOT IN (SELECT DISTINCT room_number FROM bookings WHERE check_in_date < '" + str(checkOut[0]) + "' AND check_out_date > '" + str(checkIn[0]) + "' AND hotel_id_id ='" + hotel_id[0] + "') AND hotels_id='" + hotel_id[0] + "'")
        serializer = RoomNumberSerializer(contacts, many=True)
        room_numbers = loads(json.dumps(serializer.data))
        room_numbers_list = []
        i = 0
        for row in room_numbers:
            room_numbers_list.append(room_numbers[i]['room_number'])
            i += 1
        total_room_available = len(room_numbers_list)
        #print("total_room_available", total_room_available)

        if total_room_available > 0:
            hotel = Hotel.objects.filter(id=hotel_id[0])
            hotel_serializer = HotelSerializer(hotel, many=True)
            available_bookings = {
                "RoomNumber": serializer.data,
                "Hotel": hotel_serializer.data
            }
            if available_bookings:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Rooms are Availability for this Check In Date and Check Out Date",
                    "data": available_bookings,
                    "error": "",
                }

            return Response(response, status=status_code)
        else:
            if serializer:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "When I arrived at my hotel to check in they advised there was no room available and they had contacted the agent to let them know as the hotel was full",
                    "data": [],
                    "error": "",
                }
            return Response(response, status=status_code)



class CheckAvailableRoomstesting(generics.ListCreateAPIView):
    authentication_classes = []  # disables authentication
    permission_classes = []  # disables permission

    def get(self, request, *args, **kwargs):
        global check_out_date, check_in_date
        hotel_id = request.GET.getlist('hotel_id')
        checkIn = request.GET.getlist('check_in_date')
        checkOut = request.GET.getlist('check_out_date')
        for value in hotel_id:
            hotelsID = value
        for check_in in checkIn:
            check_in_date = datetime.strptime(check_in, '%Y-%m-%d').date()
        for check_out in checkOut:
            check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()

        roomNumber = RoomNumber.objects.raw(
            "SELECT *FROM room_number WHERE room_number NOT IN (SELECT DISTINCT room_number FROM bookings WHERE check_in_date <= '" + str(
                check_out_date) + "' AND check_out_date >= '" + str(
                check_in_date) + "' AND hotel_id_id ='" + hotelsID + "')")

        hotel = Hotel.objects.filter(id=hotelsID)
        booking = Booking.objects.raw("SELECT DISTINCT room_number,id FROM bookings WHERE check_in_date < '" + str(
            check_out_date) + "' AND check_out_date > '" + str(check_in_date) + "' AND hotel_id_id='" + hotelsID + "'")
        hotel_serializer = HotelSerializer(hotel, many=True)
        booking_serializers = BookingSerializer(booking, many=True)
        roomnumber_serializer = RoomNumberSerializer(roomNumber, many=True)

        available_bookings = {
            "RoomNumber": roomnumber_serializer.data,
            "Booking": booking_serializers.data,
            "Hotel": hotel_serializer.data
        }

        if available_bookings:
            status_code = status.HTTP_200_OK
            response = {
                "success": "True",
                "status code": status_code,
                "message": "Room fetched Successfully",
                "data": available_bookings,
                "error": "",
            }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success": "False",
                "status code": status_code,
                "message": "Room for this ID can not be fetched",
                "data": [],
                "error": "",
            }
        return Response(response, status=status_code)


class CheckAvailableHotelInRooms(generics.ListCreateAPIView):
    authentication_classes = []  # disables authentication
    permission_classes = []  # disables permission
    def get(self,request,*args,**kwargs):
        try:
            hotel_id = request.GET.getlist('hotel_id')
            checkIn = request.GET.getlist('check_in_date')
            checkOut = request.GET.getlist('check_out_date')

            find_hotel_id = Hotel.objects.filter(id=hotel_id[0])
            hotel_id_serializer = HotelCheckIdSerializer(find_hotel_id, many=True)
            print("hotel", len(find_hotel_id))
            if len(find_hotel_id) > 0:
                contacts = RoomNumber.objects.raw("SELECT *FROM room_number WHERE room_number NOT IN (SELECT DISTINCT room_number FROM bookings WHERE check_in_date < '" + str(checkOut[0]) + "' AND check_out_date > '" + str(checkIn[0]) + "' AND hotel_id_id ='" + hotel_id[0] + "') AND hotels_id='" + hotel_id[0] + "'")
                serializer = RoomNumberSerializer(contacts, many=True)
                room_numbers = loads(json.dumps(serializer.data))
                room_numbers_list = []
                i = 0
                for row in room_numbers:
                    room_numbers_list.append(room_numbers[i]['room_number'])
                    i += 1
                    total_room_available = len(room_numbers_list)

                    if total_room_available > 0:
                        hotel = Hotel.objects.filter(id=hotel_id[0])
                        hotel_serializer = HotelSerializer(hotel, many=True)
                        available_bookings = {
                            "RoomNumber": serializer.data,
                            "Hotel": hotel_serializer.data
                        }
                        if available_bookings:
                            status_code = status.HTTP_200_OK
                            response = {
                                "success": "True",
                                "status code": status_code,
                                "message": "Rooms are Available for this Check In & Check Out Date",
                                "data": available_bookings,
                                "error": "",
                            }
                    else:
                        if serializer:
                            status_code = status.HTTP_400_BAD_REQUEST
                            response = {
                                "success": "False",
                                "status code": status_code,
                                "message": "Rooms Are Not Available in this Check In & Check Out Date",
                                "data": [],
                                "error": "",
                            }
            else:
                if hotel_id_serializer:
                    status_code = status.HTTP_400_BAD_REQUEST
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Room id can not be Fetched",
                        "data":hotel_id_serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_400_BAD_REQUEST
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Room id can not be Fetched",
                        "data":[],
                        "error":hotel_id_serializer.errors,
                    }
        except Exception as e:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success": "False",
                "status_code": status_code,
                "message": "Rooms are not Available",
                "data": [],
                "error": str(e),
            }
        return Response(response, status=status_code)

class RoomTypeListView(generics.ListCreateAPIView):
    authentication_classes = []  # disables authentication
    permission_classes = []  # disables permission
    serializer_class = RoomTypeSerializer
    queryset = RoomType.objects.all()