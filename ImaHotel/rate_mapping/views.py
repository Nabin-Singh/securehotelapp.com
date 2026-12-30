from django.shortcuts import render
from rest_framework.decorators import api_view
from rate_mapping.models import RateMapping
from .serializers import RateMappingSerializer
from rest_framework import status
from django.http.response import JsonResponse
from rest_framework.response import Response
# Create your views here.

@api_view(['POST'])
def rateMapping(request):
    try:
        rateMapping_instance = RateMapping()
        if request.method == 'POST':
            data = request.data
            serializer = RateMappingSerializer(rateMapping_instance,data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Rate Mapping Details add Successfully",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"rate mapping details not added",
                    "data":[],
                    "error":serializer.errors,
                }
        else:
            status_code =status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only Post Method allow",
                "data":[],
                "error":"Required Post Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response ={
            "success":"False",
            "status_code":status_code,
            "message":"Rate mapping can not be deleted",
            "data":[],
            "error":str(e),
        }
    return JsonResponse(response,status=status_code)


@api_view(['GET'])
def rateMappingSingle(request, pk):
    try:
        rate_mapping = RateMapping.objects.filter(hotel_id=pk)
        if request.method == 'GET':
            if rate_mapping:
                serializer = RateMappingSerializer(rate_mapping,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Rate Mapping Fetched Successfully",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Rate Mapping this id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only Get Method Allow",
                "data":"Required Get Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Rate mapping can not be fetched",
            "data":[],
            "error":str(e),
        }
    return Response(response,status=status_code)


@api_view(['GET'])
def rateMappingSingleID(request, pk):
    try:
        rate_mapping = RateMapping.objects.filter(id=pk)
        if request.method == 'GET':
            if rate_mapping:
                serializer = RateMappingSerializer(rate_mapping,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Rate Mapping Fetched Successfully",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Rate Mapping this id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only Get Method Allow",
                "data":"Required Get Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Rate mapping can not be fetched",
            "data":[],
            "error":str(e),
        }
    return Response(response,status=status_code)


@api_view(['PUT'])
def rateMappingUpdate(request,pk):
    try:
        if request.method == 'PUT':
            rate_mapping = RateMapping.objects.filter(id=pk)
            if rate_mapping:
                serializer = RateMappingSerializer(instance=rate_mapping[0],data=request.data,partial=True)
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Rate mapping Details Updated",
                        "data":serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Rate Mapping details can not be updated",
                        "data":[],
                        "error":serializer.errors,
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"This Hotel not Found",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only PUT Method Allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Rate mapping Details can not be updated",
            "data":[],
            "error":str(e),
        }

    return JsonResponse(response,status=status_code)


@api_view(['DELETE'])
def rateMappingDelete(request, pk):
    try:
        rate_mapping = RateMapping.objects.filter(hotel_id=pk)
        if request.method == "DELETE":
            if rate_mapping:
                operations = rate_mapping.delete()
                if operations:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Rate Mapping Deleted",

                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Rate mapping can not be deleted",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"This Rate mapping Not Found",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only Deleted Method Allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Rate mapping can not be Deleted",
            "error":str(e),
        }
    return JsonResponse(response,status=status_code)




