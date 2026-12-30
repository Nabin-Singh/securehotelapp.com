from django.shortcuts import render
from .models import HotelTermsCondition
from .serializers import HotelTermsConditionSerializer
from rest_framework import status
from django.http.response import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.

@api_view(['POST'])
def hotelTermsConditions(request):
    try:
        hotel_terms_condition_instance = HotelTermsCondition()
        if request.method == "POST":
            data = request.data
            serializer = HotelTermsConditionSerializer(hotel_terms_condition_instance,data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Hotel Terms and Condition are Successfully Added",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Hotel Terms and Condition are Not Added",
                    "data":[],
                    "error":serializer.errors,
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only POST Method Allow",
                "data":[],
                "error":"",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Hotel Terms and Condition are Not Added",
            "data":[],
            "error":str(e)
        }
    return JsonResponse(response,status=status_code)

@api_view(['GET'])
def hotelTermsConditionSingle(request,pk):
    try:
        hotel_terms_condition = HotelTermsCondition.objects.filter(id=pk)
        if request.method == "GET":
            if hotel_terms_condition:
                serializer = HotelTermsConditionSerializer(hotel_terms_condition,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Hotel Terms and Conditions Details are Successfully Fetched",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"There are No Data Found",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only GET Method Allow",
                "data":[],
                "error":"",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Hotel Terms and Conditions Details can not be Fetched",
            "data":[],
            "error":str(e),
        }
    return Response(response,status=status_code)

@api_view(['GET'])
def hotelTermsConditionViewAll(request,pk):
    try:
        hotel_terms_condition = HotelTermsCondition.objects.filter(hotels_id=pk)
        if request.method == "GET":
            if hotel_terms_condition:
                serializer = HotelTermsConditionSerializer(hotel_terms_condition,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Hotel Terms and Conditions Details are Successfully Fetched",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"There are No Data Found",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only GET Method Allow",
                "data":[],
                "error":"Required GET Method Only"
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Hotel Terms and Conditions Details Can not be Fetched",
            "data":[],
            "error":str(e),
        }
    return Response(response,status=status_code)

@api_view(['PUT'])
def hotelTermsConditionUpdate(request,pk):
    try:
        if request.method == "PUT":
            hotel_terms_condition = HotelTermsCondition.objects.filter(id=pk)
            if hotel_terms_condition:
                serializer = HotelTermsConditionSerializer(instance=hotel_terms_condition[0],data=request.data,partial=True)
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Hotel Terms and Conditions Details are Successfullly Updated",
                        "data":serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Hotel Terms and Conditions Details can not be Updated",
                        "data":[],
                        "error":serializer.errors,
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"There are no data found",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only PUT Method Allow",
                "data":[],
                "error":"",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"There are no data found",
            "data":"",
            "error":str(e),
        }
    return JsonResponse(response,status=status_code)

@api_view(['DELETE'])
def hotelTermsConditionDelete(request,pk):
    try:
        hotel_terms_condition = HotelTermsCondition.objects.filter(id=pk)
        if request.method == "DELETE":
            operations = hotel_terms_condition.delete()
            if operations:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Hotel Terms and Conditions are Successfully Deleted",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Hotel Terms and Condition can not be Deleted",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only DELETE Method Allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Hotel Terms and Condition can not be Fatched",
        }
    return JsonResponse(response,status=status_code)

