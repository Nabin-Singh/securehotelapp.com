import datetime
from rest_framework import generics, status
from rest_framework.response import Response

from bookings.models import Booking
from hotel.models import Hotel
from rooms.models import RoomNumber, RoomType
from rooms.serializers import RoomNumberSerializer
from .serializers import RoomTypeSerializer


def _parse_availability_params(request):
    hotel_id = int(request.GET.get('hotel_id', ''))
    check_in = datetime.datetime.strptime(request.GET.get('check_in_date', ''), '%Y-%m-%d').date()
    check_out = datetime.datetime.strptime(request.GET.get('check_out_date', ''), '%Y-%m-%d').date()
    if check_out <= check_in:
        raise ValueError('check_out_date must be after check_in_date')
    return hotel_id, check_in, check_out


def _get_available_room_numbers(hotel_id, check_in, check_out):
    booked_nums = set()
    raw_booked = Booking.objects.filter(
        hotel_id_id=hotel_id,
        check_in_date__lt=check_out,
        check_out_date__gt=check_in,
    ).values_list('room_number', flat=True).distinct()
    for val in raw_booked:
        if val is None:
            continue
        try:
            booked_nums.add(int(str(val).strip()))
        except ValueError:
            continue
    return RoomNumber.objects.filter(hotels_id=hotel_id).exclude(room_number__in=booked_nums)


class CheckAvailableHotelInRooms(generics.ListCreateAPIView):
    authentication_classes = []  # Public booking engine search
    permission_classes = []

    def get(self, request, *args, **kwargs):
        try:
            hotel_id, check_in, check_out = _parse_availability_params(request)

            if not Hotel.objects.filter(id=hotel_id).exists():
                return Response({
                    "success": "False",
                    "status_code": status.HTTP_400_BAD_REQUEST,
                    "message": "Room Number Details this id can not be Fetched",
                    "data": [],
                    "error": "",
                }, status=status.HTTP_400_BAD_REQUEST)

            room_number = _get_available_room_numbers(hotel_id, check_in, check_out)
            room_number_serializer = RoomNumberSerializer(room_number, many=True)

            if room_number_serializer.data:
                room_type = RoomType.objects.filter(hotel_id=hotel_id)
                room_type_serializer = RoomTypeSerializer(room_type, many=True)
                return Response({
                    "success": "True",
                    "status_code": status.HTTP_200_OK,
                    "message": "Room Number details are Fetched Successfully",
                    "data": {
                        "room_number": room_number_serializer.data,
                        "room_type": room_type_serializer.data,
                    },
                    "error": "",
                }, status=status.HTTP_200_OK)

            return Response({
                "success": "False",
                "status_code": status.HTTP_200_OK,
                "message": "No rooms are available for the selected dates.",
                "data": [],
                "error": "",
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({
                "success": "False",
                "status_code": status.HTTP_400_BAD_REQUEST,
                "message": "Room Details are not fetched",
                "data": [],
                "error": str(e),
            }, status=status.HTTP_400_BAD_REQUEST)


class CheckAvailableHotelInRooms2(CheckAvailableHotelInRooms):
    """Safe alias of CheckAvailableHotelInRooms (no raw SQL)."""
    pass
