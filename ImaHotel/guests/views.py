from django.shortcuts import render
from .models import Guest
from .serializers import GuestSerializer
from rest_framework import status
from django.http.response import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.decorators import authentication_classes, permission_classes
# Create your views here.


@api_view(['POST',])
@authentication_classes([])
@permission_classes([])
def guests(request):
    try:
        newguests_instance = Guest()
        if request.method == "POST":
            data = request.data
            serializer = GuestSerializer(newguests_instance, data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Guests details added successfully',
                    'data': serializer.data,
                    'error': "",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Guests details not added',
                    'data': {},
                    'error': serializer.errors,
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                'success': 'false',
                'status code': status_code,
                'message': 'Only POST method allow',
                'data': {},
                'error': "Required POST method",
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "False",
            "status_code": status_code,
            "message": "Guests can not be deleted",
            'data': {},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(['GET'])
@authentication_classes([])
@permission_classes([])
def guestsSingle(request,pk):
    try:
        guests = Guest.objects.filter(id=pk)
        if request.method == "GET":
            if guests:
                serializer = GuestSerializer(guests,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Guests are Fetched Successfully",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Guests are this id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only GET method allow",
                "data":[],
                "error":"Response Only Get Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Guests are not Fetched",
            "data":"",
            "error":str(e),
        }
    return Response(response,status=status_code)

@api_view(['GET'])
@authentication_classes([])
@permission_classes([])
def guestsAll(request,pk):
    try:
        guests = Guest.objects.filter(hotel_id=pk)
        if request.method == "GET":
            if guests:
                serializer = GuestSerializer(guests,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Guests are Fetched Successfully",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Guests are this id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only GET method allow",
                "data":[],
                "error":"Response Only Get Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Guests are not Fetched",
            "data":"",
            "error":str(e),
        }
    return Response(response,status=status_code)


@api_view(['GET'])
@authentication_classes([])
@permission_classes([])
def guestsAllDateWise(request,pk):
    try:
        start_date = request.GET.getlist("start_date")
        end_date = request.GET.getlist("end_date")
        guests = Guest.objects.filter(hotel_id=pk).filter(guest_booking_date__lt=end_date[0],guest_checkout_date__gt=start_date[0])
        if request.method == "GET":
            if guests:
                serializer = GuestSerializer(guests,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Guests are Fetched Successfully",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Guests are this id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only GET method allow",
                "data":[],
                "error":"Response Only Get Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Guests are not Fetched",
            "data":"",
            "error":str(e),
        }
    return Response(response,status=status_code)


@api_view(['PUT'])
@authentication_classes([])
@permission_classes([])
def guestsUpdate(request,pk):
    try:
        if request.method == "PUT":
            guests = Guest.objects.filter(id=pk)
            if guests:
                serializer = GuestSerializer(instance=guests[0],data=request.data,partial=True)
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Guests are Updated",
                        "data":serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Guests this id can not be updated",
                        "data":[],
                        "error":serializer.errors,
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Guests are not uploaded",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only PUT Method Allows",
                "data":[],
                "error":"Required Only Put Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Guests are not uploaded",
            "data":[],
            "error":str(e),
        }
    return JsonResponse(response,status=status_code)

@api_view(['DELETE'])
@authentication_classes([])
@permission_classes([])
def guestsDelete(request,pk):
    try:
        guests = Guest.objects.filter(id=pk)
        if request.method == "DELETE":
            if guests:
                operations = guests.delete()
                if operations:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Guests are Deleted",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Guests this id can not be fetched",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Guests can not be Deleted",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only Delete Method Allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Guests can not be Deleted",
        }
    return JsonResponse(response,status=status_code)