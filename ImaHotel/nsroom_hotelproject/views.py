from datetime import datetime
from rest_framework import generics, status
from rest_framework.response import Response

from bookings.models import Booking
from hotel.models import Hotel
from rooms.models import RoomNumber, RoomType
from .serializers import (
    BookingSerializer,
    HotelSerializer,
    RoomNumberSerializer,
    RoomTypeSerializer,
)


def _parse_params(request):
    hotel_id = int(request.GET.get('hotel_id', ''))
    check_in = datetime.strptime(request.GET.get('check_in_date', ''), '%Y-%m-%d').date()
    check_out = datetime.strptime(request.GET.get('check_out_date', ''), '%Y-%m-%d').date()
    return hotel_id, check_in, check_out


def _booked_room_numbers(hotel_id, check_in, check_out, inclusive=False):
    if inclusive:
        qs = Booking.objects.filter(
            hotel_id_id=hotel_id,
            check_in_date__lte=check_out,
            check_out_date__gte=check_in,
        )
    else:
        qs = Booking.objects.filter(
            hotel_id_id=hotel_id,
            check_in_date__lt=check_out,
            check_out_date__gt=check_in,
        )
    booked = set()
    for val in qs.values_list('room_number', flat=True).distinct():
        if val is None:
            continue
        try:
            booked.add(int(str(val).strip()))
        except ValueError:
            continue
    return qs, booked


class CheckOccupiedRooms(generics.ListCreateAPIView):
    authentication_classes = []  # Public booking engine lookup
    permission_classes = []

    def get(self, request, *args, **kwargs):
        try:
            hotel_id, check_in, check_out = _parse_params(request)
            qs, _ = _booked_room_numbers(hotel_id, check_in, check_out)
            occupied = list(qs)
            if occupied:
                serializer = BookingSerializer(occupied, many=True)
                return Response({
                    "success": "True",
                    "status code": status.HTTP_200_OK,
                    "message": "Rooms are Booked list for this check in date and check out date",
                    "data": serializer.data,
                    "error": "",
                }, status=status.HTTP_200_OK)
            return Response({
                "success": "False",
                "status code": status.HTTP_400_BAD_REQUEST,
                "message": "Rooms are Not Booked for this check in date and check out date",
                "data": [],
                "error": "",
            }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                "success": "False",
                "status code": status.HTTP_400_BAD_REQUEST,
                "message": "Invalid query parameters",
                "data": [],
                "error": str(e),
            }, status=status.HTTP_400_BAD_REQUEST)


class CheckAvailableRooms(generics.ListCreateAPIView):
    authentication_classes = []  # Public booking engine availability check
    permission_classes = []

    def get(self, request, *args, **kwargs):
        try:
            hotel_id, check_in, check_out = _parse_params(request)
            _, booked = _booked_room_numbers(hotel_id, check_in, check_out)
            available = RoomNumber.objects.filter(hotels_id=hotel_id).exclude(room_number__in=booked)
            serializer = RoomNumberSerializer(available, many=True)
            if serializer.data:
                hotel_serializer = HotelSerializer(Hotel.objects.filter(id=hotel_id), many=True)
                return Response({
                    "success": "True",
                    "status code": status.HTTP_200_OK,
                    "message": "Rooms are Availability for this Check In Date and Check Out Date",
                    "data": {
                        "RoomNumber": serializer.data,
                        "Hotel": hotel_serializer.data,
                    },
                    "error": "",
                }, status=status.HTTP_200_OK)
            return Response({
                "success": "False",
                "status code": status.HTTP_400_BAD_REQUEST,
                "message": "No rooms are available for the selected dates.",
                "data": [],
                "error": "",
            }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                "success": "False",
                "status code": status.HTTP_400_BAD_REQUEST,
                "message": "Invalid query parameters",
                "data": [],
                "error": str(e),
            }, status=status.HTTP_400_BAD_REQUEST)


class CheckAvailableRoomstesting(generics.ListCreateAPIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request, *args, **kwargs):
        try:
            hotel_id, check_in, check_out = _parse_params(request)
            booking_qs, booked = _booked_room_numbers(hotel_id, check_in, check_out, inclusive=True)
            available = RoomNumber.objects.filter(hotels_id=hotel_id).exclude(room_number__in=booked)
            return Response({
                "success": "True",
                "status code": status.HTTP_200_OK,
                "message": "Room fetched Successfully",
                "data": {
                    "RoomNumber": RoomNumberSerializer(available, many=True).data,
                    "Booking": BookingSerializer(booking_qs, many=True).data,
                    "Hotel": HotelSerializer(Hotel.objects.filter(id=hotel_id), many=True).data,
                },
                "error": "",
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                "success": "False",
                "status code": status.HTTP_400_BAD_REQUEST,
                "message": "Room for this ID can not be fetched",
                "data": [],
                "error": str(e),
            }, status=status.HTTP_400_BAD_REQUEST)


class CheckAvailableHotelInRooms(generics.ListCreateAPIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request, *args, **kwargs):
        try:
            hotel_id, check_in, check_out = _parse_params(request)
            hotel_qs = Hotel.objects.filter(id=hotel_id)
            if not hotel_qs.exists():
                return Response({
                    "success": "False",
                    "status_code": status.HTTP_400_BAD_REQUEST,
                    "message": "Room id can not be Fetched",
                    "data": [],
                    "error": "",
                }, status=status.HTTP_400_BAD_REQUEST)

            _, booked = _booked_room_numbers(hotel_id, check_in, check_out)
            available = RoomNumber.objects.filter(hotels_id=hotel_id).exclude(room_number__in=booked)
            serializer = RoomNumberSerializer(available, many=True)
            if serializer.data:
                return Response({
                    "success": "True",
                    "status code": status.HTTP_200_OK,
                    "message": "Rooms are Available for this Check In & Check Out Date",
                    "data": {
                        "RoomNumber": serializer.data,
                        "Hotel": HotelSerializer(hotel_qs, many=True).data,
                    },
                    "error": "",
                }, status=status.HTTP_200_OK)
            return Response({
                "success": "False",
                "status code": status.HTTP_400_BAD_REQUEST,
                "message": "Rooms Are Not Available in this Check In & Check Out Date",
                "data": [],
                "error": "",
            }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                "success": "False",
                "status_code": status.HTTP_400_BAD_REQUEST,
                "message": "Rooms are not Available",
                "data": [],
                "error": str(e),
            }, status=status.HTTP_400_BAD_REQUEST)


class RoomTypeListView(generics.ListCreateAPIView):
    authentication_classes = []
    permission_classes = []
    serializer_class = RoomTypeSerializer
    queryset = RoomType.objects.all()
