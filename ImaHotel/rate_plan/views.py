from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import RatePlan
from .serializers import RatePlanSerializer
from rest_framework import status
from django.http.response import JsonResponse
from rest_framework.response import Response

# Create your views here.

@api_view(['POST'])
def ratePlan(request):
    try:
        new_rate_plan_instance = RatePlan()
        if request.method == 'POST':
            data = request.data
            serializer = RatePlanSerializer(new_rate_plan_instance,data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status_code": status_code,
                    "message": "Rate Plan added details Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Rate Plan details not added",
                    "data": {},
                    "error": serializer.errors,
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code": status_code,
                "message": "ONLY POST Method Allow",
                "data": {},
                "error":"Required POST Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code": status_code,
            "message":"Rate Plan can not be deleted",
            "data": {},
            "error": str(e),
        }
    return JsonResponse(response, status=status_code)

@api_view(['GET'])
def ratePlan_view_single(request,pk,hid):
    try:
        rate_plan = RatePlan.objects.filter(id=pk).filter(hotel_id=hid)
        if request.method == 'GET':
            if rate_plan:
                serializer = RatePlanSerializer(rate_plan,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Rate Plan details fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Rate Plan for this ID can not be fetched",
                    "data":{},
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"ONLY GET Method Allow",
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Rate Plan can not be fetched",
            "data":{},
            "error":str(e),
        }
    return Response(response,status=status_code)

@api_view(['GET'])
def ratePlan_view_all_rate_mapping(request,pk,hid):
    try:
        rate_plan = RatePlan.objects.filter(rate_mapping_id=pk).filter(hotel_id=hid)
        if request.method == 'GET':
            if rate_plan:
                serializer = RatePlanSerializer(rate_plan,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"Rate Plan details fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Rate Plan for this ID can not be fetched",
                    "data":{},
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"ONLY GET Method Allow",
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"Rate Plan can not be fetched",
            "data":{},
            "error":str(e),
        }
    return Response(response,status=status_code)

@api_view(['PUT'])
def ratePlanUpdate(request, pk, hid):
    try:
        if request.method == 'PUT':
            rate_plan = RatePlan.objects.filter(id=pk).filter(hotel_id=hid)
            if rate_plan:
                serializer = RatePlanSerializer(instance=rate_plan[0],data=request.data,partial=True)
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Rate Plan Details Updated",
                        "data":serializer.data,
                        "error":""
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Rate Plan Details can not be Updated",
                        "data":[],
                        "error":serializer.errors,
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Rate Plan Not Found",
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
            "message":"Rate Plan Details can be Updated",
            "error":str(e),
        }
    return JsonResponse(response,status=status_code)

@api_view(['DELETE'])
def ratePlanDelete(request,pk,hid):
    try:
        rate_plan = RatePlan.objects.filter(id=pk).filter(hotel_id=hid)
        if request.method == "DELETE":
            if rate_plan:
                operations = rate_plan.delete()
                if operations:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Rate Plan Deleted",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Rate Plan Can not be deleted",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Rate Plan not Found",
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
            "message":"Rate Plan can not be deleted",
            "error":str(e),
        }
    return JsonResponse(response, status=status_code)