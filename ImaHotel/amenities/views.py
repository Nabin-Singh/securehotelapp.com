from rest_framework.response import Response
from .serializers import AmenitiesSerializer, AmenitiesUpdateSerializer
from .models import Amenities

# from .serializers import
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from django.http.response import JsonResponse
from rest_framework import status

# Create your views here.

@api_view(["POST", ])
@permission_classes([IsAuthenticated])
def amenities_new(request):
    try:
        amenities = Amenities()
        if request.method == "POST":
            data = request.data
            serializer = AmenitiesSerializer(amenities, data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Amenities added successfully',
                    'data': serializer.data,
                    "error": "",
                }

            else:
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Amenities not added',
                    "data": {},
                    'error': serializer.errors
                }

        else:
            status_code = status.HTTP_200_OK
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
            "message": "Amenities can not be added",
            "data": {},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def amenities_update(request,pk):
    try:
        if request.method == "PUT":
            # get an object instance by key:
            amenities = Amenities.objects.filter(id=pk)
            if amenities:
                serializer = AmenitiesUpdateSerializer(instance=amenities[0], data=request.data, partial=True)
                # validate the serializer and save
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status code": status_code,
                        "message": "Amenities updated",
                        "data": serializer.data,
                        "error":"",
                    }

                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status code": status_code,
                        "message": "Amenities can not be updated",
                        "data":{},
                        "error": serializer.errors,
                    }
            else:

                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Amenities not found for this hotel",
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
            "message": "Amenities can not be updated",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def amenities_delete(request,pk):
    try:
        amenities = Amenities.objects.filter(id=pk)
        # serializer = hotelsSerializer(instance=inst, data=request.data, partial=True)
        if request.method == "DELETE":
            if amenities:
                operation = amenities.delete()
                if operation:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status_code": status_code,
                        "message": "Amenities deleted",
                        "data":{},
                        "error": "",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "Amenities can not be deleted",
                        "data":{},
                        "error": "",
                    }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Amenities not found for this hotel",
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
            "message": "Amenities can not be deleted",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def amenities_view_all(request):
    try:
        amenities = Amenities.objects.filter(amenities_type="PROPERTY") | Amenities.objects.filter(amenities_type="ROOM")
        if request.method == "GET":
            if amenities:
                serializer = AmenitiesSerializer(amenities, many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Amenities fetched successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Amenities not found",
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
            "message": "Amenities can not be fetched",
            "data": {},
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def amenities_view_single(request,pk):
    try:
        amenities = Amenities.objects.filter(id=pk)
        if request.method == "GET":
            if amenities:
                serializer = AmenitiesSerializer(amenities,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Amenities fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Amenities this id does not exist",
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
            "message": "Amenities Can not be fetched",
            "data": {},
            "error": str(e),
        }

    return Response(response, status=status_code)