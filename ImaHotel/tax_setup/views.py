from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Taxes_Setup
from .serializers import Taxes_Setup_Serializer
from rest_framework import status
from django.http.response import JsonResponse
from rest_framework.response import Response
# Create your views here.

@api_view(['POST'])
def taxesAdd(request):
    try:
        taxes_instance = Taxes_Setup()
        if request.method == "POST":
            data = request.data
            taxes_serializers = Taxes_Setup_Serializer(taxes_instance,data=data)
            if taxes_serializers.is_valid():
                taxes_serializers.save()
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Taxes details are add Successfully",
                    "data":taxes_serializers.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Taxes details are not added",
                    "data":[],
                    "error":taxes_serializers.errors,
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only POST Method Allow",
                "data":[],
                "error":"Response Only POST Method Allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"taxes details are not added",
            "data":[],
            "error":str(e),
        }
    return JsonResponse(response,status=status_code)

@api_view(['GET'])
def getTaxesSingle(request,pk):
    try:
        taxes = Taxes_Setup.objects.filter(id=pk)
        if request.method == 'GET':
            if taxes:
                taxes_serializer = Taxes_Setup_Serializer(taxes,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Taxes details are fetched Successfully",
                    "data":taxes_serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Taxes details this id can not be Fetched",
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
                "error":"Response Only GET Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Taxes Details are not Fetched",
            "data":[],
            "error":str(e)
        }
    return Response(response,status=status_code)

@api_view(['GET'])
def getTaxesViewsAll(request,pk):
    try:
        taxes = Taxes_Setup.objects.filter(hotels_id=pk)
        if request.method == 'GET':
            if taxes:
                taxes_serializer = Taxes_Setup_Serializer(taxes,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Taxes details are not Fetched Successfully",
                    "data":taxes_serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Taxes details this id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only GET Method Allow",
            }
    except Exception as e:
        status_code =status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Taxes Details are not added",
            "data":[],
            "error":str(e),
        }
    return Response(response,status=status_code)

@api_view(['PUT'])
def updateTaxes(request,pk):
    try:
        if request.method == "PUT":
            taxes = Taxes_Setup.objects.filter(id=pk)
            if taxes:
                taxes_serializer = Taxes_Setup_Serializer(instance=taxes[0],data=request.data,partial=True)
                if taxes_serializer.is_valid():
                    taxes_serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Taxes details are updated Successfully",
                        "data":taxes_serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Taxes details this id can not be Updated",
                        "data":[],
                        "error":"",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Taxes Details are not updated",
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
            "message":"Taxes details this id can not be Updated",
            "data":[],
            "error":str(e),
        }
    return JsonResponse(response,status=status_code)

@api_view(['DELETE'])
def deleteTaxes(request,pk):
    try:
        taxes = Taxes_Setup.objects.filter(id=pk)
        if request.method == "DELETE":
            if taxes:
                operations = taxes.delete()
                if operations:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Taxes details are Deleted",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Taxes details are not deleted",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"this hotels not found",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only DELETE Method are allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Taxes can not be deleted",
            "error":str(e),
        }
    return JsonResponse(response,status=status_code)
