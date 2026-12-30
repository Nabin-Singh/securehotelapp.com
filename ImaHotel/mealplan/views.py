from rest_framework.response import Response
from .serializers import MealPlanSerializer, MealPlanUpdateSerializer
from .models import MealPlan

# from .serializers import
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from django.http.response import JsonResponse
from rest_framework import status

# Create your views here.

@api_view(["POST", ])
@permission_classes([IsAuthenticated])
def mealplan_new(request):
    try:
        meal_plan = MealPlan()
        if request.method == "POST":
            data = request.data
            serializer = MealPlanSerializer(meal_plan, data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Meal Plan added successfully',
                    'data': serializer.data,
                    "error": "",
                }

            else:
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Meal Plan not added',
                    "data": {},
                    'error': serializer.errors
                }

        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                'success': 'False',
                'status code': status_code,
                'message': 'Only POST method allow',
                "data": {},
                'error': "",
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "False",
            "status_code": status_code,
            "message": "Meal Plan can not be added",
            "data": {},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def mealplan_update(request,pk):
    try:
        if request.method == "PUT":
            # get an object instance by key:
            meal_plan = MealPlan.objects.filter(id=pk)
            if meal_plan:
                serializer = MealPlanUpdateSerializer(instance=meal_plan[0], data=request.data, partial=True)
                # validate the serializer and save
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status code": status_code,
                        "message": "Meal Plan updated",
                        "data": serializer.data,
                        "error":"",
                    }

                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status code": status_code,
                        "message": "Meal Plan can not be updated",
                        "data":{},
                        "error": serializer.errors,
                    }
            else:

                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Meal Plan not found for this hotel",
                    "data":{},
                    "error": "",
                }

        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success": "False",
                "status code": status_code,
                "message": "Only put method allow",
                "data":{},
                "error": "",
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "False",
            "status code": status_code,
            "message": "Meal Plan can not be updated",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def mealplan_delete(request,pk):
    try:
        meal_plan = MealPlan.objects.filter(id=pk)
        # serializer = hotelsSerializer(instance=inst, data=request.data, partial=True)
        if request.method == "DELETE":
            if meal_plan:
                operation = meal_plan.delete()
                if operation:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status_code": status_code,
                        "message": "Meal Plan deleted",
                        "data":{},
                        "error": "",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "Meal Plan can not be deleted",
                        "data":{},
                        "error": "",
                    }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Meal Plan not found for this hotel",
                    "data":{},
                    "error": "",
                }

        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success": "False",
                "status code": status_code,
                "message": "Only delete method allow",
                "data":{},
                "error": "",
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "False",
            "status_code": status_code,
            "message": "Meal Plan can not be deleted",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def mealplan_view_all(request,pk):
    try:
        meal_plan = MealPlan.objects.filter(hotel=pk)
        if request.method == "GET":
            if meal_plan:
                serializer = MealPlanSerializer(meal_plan, many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Meal Plan fetched successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Meal Plan not found",
                    "data": {},
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success": "False",
                "status code": status_code,
                "message": "Only get method allow",
                "data": {},
                "error":"Required GET method",
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "False",
            "status code": status_code,
            "message": "Meal Plan can not be fetched",
            "data": {},
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def mealplan_view_single(request,pk):
    try:
        meal_plan = MealPlan.objects.filter(id=pk)
        print(meal_plan)
        if request.method == "GET":
            if meal_plan:
                serializer = MealPlanSerializer(meal_plan,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Meal Plan fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Meal Plan this id does not exist",
                    "data": {},
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success": "False",
                "status code": status_code,
                "message": "Only get method allow",
                "data": {},
                "error":"Required GET method",
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "False",
            "status code": status_code,
            "message": "Meal Plan Can not be fetched",
            "data": {},
            "error": str(e),
        }

    return Response(response, status=status_code)