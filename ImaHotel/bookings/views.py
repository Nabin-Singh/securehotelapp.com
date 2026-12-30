from rest_framework.response import responses
from rest_framework.decorators import api_view
from .models import Booking
from .serializers import BookingSerializer
from rest_framework import status
from django.http.response import JsonResponse
from .models import Booking
from hotel.models import Hotel
from rest_framework.response import Response
from rest_framework.decorators import authentication_classes, permission_classes

@api_view(["POST",])
@authentication_classes([])
@permission_classes([])
def bookings(request):
    try:
        newbookings_instance = Booking()
        if request.method == "POST":
            data = request.data
            #print("data",data)
            serializer = BookingSerializer(newbookings_instance, data=data)
            if serializer.is_valid():
                serializer.save()
                status_code=status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Bookings details added successfully',
                    'data':serializer.data,
                    'error':"",
                }
            else:
                status_code=status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Bookings details not added',
                    'data':{},
                    'error':serializer.errors,
                 }
        else:
            status_code=status.HTTP_400_BAD_REQUEST
            response = {
                'success': 'false',
                'status code': status_code,
                'message': 'Only POST method allow',
                'data':{},
                'error':"Required POST method",
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "False",
            "status_code": status_code,
            "message": "Bookings can not be deleted",
            'data':{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["GET"])
@authentication_classes([])
@permission_classes([])
def getSingleBooking(request, pk):
    try:
        bookings = Booking.objects.filter(id=pk)
        if request.method == "GET":
            if bookings:
                serializer = BookingSerializer(bookings,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Bookings fetched Successfully",
                    "data": serializer.data,
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Bookings of this user can not be fetched",
                    "data": {},
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Only get method allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "false",
            "status code": status.HTTP_400_BAD_REQUEST,
            "message": "Bookings Can not be fetched",
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(["GET"])
@authentication_classes([])
@permission_classes([])
def getAllBooking(request, pk):
    try:
        bookings = Booking.objects.filter(hotel_id=pk)
        if request.method == "GET":
            if bookings:
                serializer = BookingSerializer(bookings,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Bookings fetched Successfully",
                    "data": serializer.data,
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Bookings of this user can not be fetched",
                    "data": {},
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Only get method allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "false",
            "status code": status.HTTP_400_BAD_REQUEST,
            "message": "Bookings Can not be fetched",
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(["GET"])
@authentication_classes([])
@permission_classes([])
def getAllBookingDareWise(request, pk):
    try:
        start_date = request.GET.getlist("start_date")
        end_date = request.GET.getlist("end_date")
        bookings = Booking.objects.filter(hotel_id=pk).filter(check_in_date__lt=end_date[0],check_out_date__gt=start_date[0])
        if request.method == "GET":
            if bookings:
                serializer = BookingSerializer(bookings,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Bookings fetched Successfully",
                    "data": serializer.data,
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Bookings of this user can not be fetched",
                    "data": {},
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Only get method allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "false",
            "status code": status.HTTP_400_BAD_REQUEST,
            "message": "Bookings Can not be fetched",
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(['PUT'])
@authentication_classes([])
@permission_classes([])
def bookingUpdate(request,pk):
    try:
        if request.method == "PUT":
            bookings = Booking.objects.filter(id=pk)
            if bookings:
                serializer = BookingSerializer(instance=bookings[0],data=request.data,partial=True)
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Booking Details Updated",
                        "data":serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Booking Details can not be updated",
                        "data":[],
                        "error":serializer.errors,
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"This Booking not found",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only PUT Method Allow"
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Bookings Details can not be updated",
            "data":[],
            "error":str(e),
        }
    return JsonResponse(response,status=status_code)

@api_view(['DELETE'])
@authentication_classes([])
@permission_classes([])
def bookingsDelete(request,pk):
    try:
        bookings = Booking.objects.filter(id=pk)
        if request.method == "DELETE":
            if bookings:
                operations = bookings.delete()
                if operations:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Booking Details Deleted",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Bookings can not be deleted",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"This Booking not found",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"True",
                "status_code":status_code,
                "message":"Only Deleted Method Allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Booking can not be deleted"
        }
    return JsonResponse(response,status=status_code)


@api_view(['DELETE'])
@authentication_classes([])
@permission_classes([])
def bookingsGuestDelete(request,pk):
    try:
        bookings = Booking.objects.filter(guests=pk)
        if request.method == "DELETE":
            if bookings:
                operations = bookings.delete()
                if operations:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Booking Details Deleted",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Bookings can not be deleted",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"This Booking not found",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"True",
                "status_code":status_code,
                "message":"Only Deleted Method Allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Booking can not be deleted"
        }
    return JsonResponse(response,status=status_code)



