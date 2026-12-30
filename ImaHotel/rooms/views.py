from rest_framework.response import Response
from .serializers import RoomTypeSerializer,RoomTypeShowSerializer,RoomTypeUpdateSerializer,RoomTypePicSerializer,RoomNumberSerializer,RoomNumberUpdateSerializer,RoomTypeDetailSerializer,RoomTypeDetailUpdateSerializer,RoomTypeInclusionSerializer,RoomTypeInclusionUpdateSerializer,RoomTypeTermsConditionsSerializer,RoomTypeTermsConditionsUpdateSerializer
from .models import RoomType,RoomNumber,RoomTypeDetail,RoomTypeInclusion,RoomTypeTermsConditions

# from .serializers import
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from django.http.response import JsonResponse
from rest_framework import status

# Create your views here.


# FOR ROOMTYPE VIEWS #
@api_view(["POST", ])
@permission_classes([IsAuthenticated])
def roomtype_new(request): 
    # print(request.data)   
    try:
        roomType = RoomType()        
        if request.method == "POST":
            data = request.data            
            serializer = RoomTypeSerializer(roomType, data=data)                     
            if serializer.is_valid(): 
                # print(serializer)               
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Room Type added successfully',
                    'data': serializer.data,
                    "error": "",
                }

            else:
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Room Type not added',
                    "data": {},
                    'error': serializer.errors
                }

        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                'success': 'false',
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
            "message": "Room Type can not be added",
            "data": {},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def room_image_url(request, pk):
    try:
        roomType = RoomType.objects.filter(id=pk)
        print(request.data)
        if roomType:
            serializer = RoomTypePicSerializer(roomType[0],data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Image upload successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "false",
                    "status code": status_code,
                    "message": "Image can not be upload",
                    "data":{},
                    "error": serializer.errors,
                }              

        else:
            status_code = status.HTTP_200_OK
            response = {
                "success": "False",
                "status_code": status_code,
                "message": "Room Type not found for this hotel",
                "data":{},
                "error": "",
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "False",
            "status_code": status_code,
            "message": "Image can not be upload",
            "data": {},
            "error": str(e),
        }
    
    return JsonResponse(response, status=status_code)

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def roomtype_update(request,pk):
    try:
        if request.method == "PUT":
            # get an object instance by key:
            roomType = RoomType.objects.filter(id=pk)
            if roomType:
                serializer = RoomTypeUpdateSerializer(instance=roomType[0], data=request.data, partial=True)
                # validate the serializer and save
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status code": status_code,
                        "message": "Room Type updated",
                        "data": serializer.data,
                        "error":"",
                    }

                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "false",
                        "status code": status_code,
                        "message": "Room Type can not be updated",
                        "data":{},
                        "error": serializer.errors,
                    }
            else:

                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Room Type not found for this hotel",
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
            "success": "false",
            "status code": status_code,
            "message": "Room Type can not be updated",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def roomtype_delete(request,pk):
    try:
        roomType = RoomType.objects.filter(id=pk)
        # serializer = hotelsSerializer(instance=inst, data=request.data, partial=True)
        if request.method == "DELETE":
            if roomType:
                operation = roomType.delete()
                if operation:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status_code": status_code,
                        "message": "Room Type deleted",
                        "data":{},
                        "error": "",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "Room Type can not be deleted",
                        "data":{},
                        "error": "",
                    }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Room Type not found for this hotel",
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
            "message": "Room Type can not be deleted",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def roomtype_view_all(request,pk):  
    try:
        roomType = RoomType.objects.filter(hotel=pk)
        if request.method == "GET":
            if roomType:
                serializer = RoomTypeShowSerializer(roomType, many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Room Type fetched successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Room Type not found",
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
            "success": "false",
            "status code": status_code,
            "message": "Room Type can not be fetched",
            "data": {},
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def roomtype_view_single(request, pk):
    try:
        roomTye = RoomType.objects.filter(id=pk)
        if request.method == "GET":
            if roomTye:
                serializer = RoomTypeShowSerializer(roomTye,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Room Type fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Room Type this id does not exist",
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
            "success": "false",
            "status code": status_code,
            "message": "Room Type Can not be fetched",
            "data": {},
            "error": str(e),
        }

    return Response(response, status=status_code)



# FOR ROOMNUMBER VIEWS #
@api_view(["POST", ])
@permission_classes([IsAuthenticated])
def roomnumber_new(request):
    try:
        room_number = RoomNumber()
        if request.method == "POST":
            data = request.data
            serializer = RoomNumberSerializer(room_number, data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Room Number added successfully',
                    'data': serializer.data,
                    "error": "",
                }

            else:
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Room Number not added',
                    "data": {},
                    'error': serializer.errors
                }

        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                'success': 'false',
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
            "message": "Room Number can not be added",
            "data": {},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["PUT", ])
@permission_classes([IsAuthenticated])
def roomnumber_update(request,pk):
    try:
        if request.method == "PUT":
            # get an object instance by key:
            room_number = RoomNumber.objects.filter(id=pk)
            if room_number:
                serializer = RoomNumberUpdateSerializer(instance=room_number[0], data=request.data, partial=True)
                # validate the serializer and save
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status code": status_code,
                        "message": "Room Number updated",
                        "data": serializer.data,
                        "error":"",
                    }

                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "false",
                        "status code": status_code,
                        "message": "Room Number can not be updated",
                        "data":{},
                        "error": serializer.errors,
                    }
            else:

                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Room Number not found for this hotel",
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
            "success": "false",
            "status code": status_code,
            "message": "Room Number can not be updated",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["DELETE", ])
@permission_classes([IsAuthenticated])
def roomnumber_delete(request,pk):
    try:
        room_number = RoomNumber.objects.filter(id=pk)
        # serializer = hotelsSerializer(instance=inst, data=request.data, partial=True)
        if request.method == "DELETE":
            if room_number:
                operation = room_number.delete()
                if operation:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status_code": status_code,
                        "message": "Room Number deleted",
                        "data":{},
                        "error": "",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "Room Number can not be deleted",
                        "data":{},
                        "error": "",
                    }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Room Number not found for this hotel",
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
            "message": "Room Number can not be deleted",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def roomnumber_view_all(request,pk):
    try:
        room_number = RoomNumber.objects.filter(room_type=pk)
        if request.method == "GET":
            if room_number:
                serializer = RoomNumberSerializer(room_number, many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Room Number fetched successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Room Number not found",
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
            "success": "false",
            "status code": status_code,
            "message": "Room Number can not be fetched",
            "data": {},
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def roomnumber_view_single(request,pk):
    try:
        room_number = RoomNumber.objects.filter(id=pk)
        #print(room_number)
        if request.method == "GET":
            if room_number:
                serializer = RoomNumberSerializer(room_number,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Room Number fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Room Number this id does not exist",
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
            "success": "false",
            "status code": status_code,
            "message": "Room Number Can not be fetched",
            "data": {},
            "error": str(e),
        }

    return Response(response, status=status_code)



# FOR ROOMTYPE DETAIL VIEWS #
@api_view(["POST", ])
@permission_classes([IsAuthenticated])
def roomtypedetail_new(request):
    try:
        room_type_detail = RoomTypeDetail()
        if request.method == "POST":
            data = request.data
            serializer = RoomTypeDetailSerializer(room_type_detail, data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Room type detail added successfully',
                    'data': serializer.data,
                    "error": "",
                }

            else:
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Room type detail not added',
                    "data": {},
                    'error': serializer.errors
                }

        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                'success': 'false',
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
            "message": "Room type detail can not be added",
            "data": {},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def roomtypedetail_update(request,pk):
    try:
        if request.method == "PUT":
            # get an object instance by key:
            room_type_detail = RoomTypeDetail.objects.filter(id=pk)
            if room_type_detail:
                serializer = RoomTypeDetailUpdateSerializer(instance=room_type_detail[0], data=request.data, partial=True)
                # validate the serializer and save
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status code": status_code,
                        "message": "Room type detail updated",
                        "data": serializer.data,
                        "error":"",
                    }

                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "false",
                        "status code": status_code,
                        "message": "Room type detail can not be updated",
                        "data":{},
                        "error": serializer.errors,
                    }
            else:

                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Room type detail not found for this hotel",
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
            "success": "false",
            "status code": status_code,
            "message": "Room type detail can not be updated",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def roomtypedetail_delete(request,pk):
    try:
        room_type_detail = RoomTypeDetail.objects.filter(id=pk)
        # serializer = hotelsSerializer(instance=inst, data=request.data, partial=True)
        if request.method == "DELETE":
            if room_type_detail:
                operation = room_type_detail.delete()
                if operation:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status_code": status_code,
                        "message": "Room type detail deleted",
                        "data":{},
                        "error": "",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "Room type detail can not be deleted",
                        "data":{},
                        "error": "",
                    }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Room type detail not found for this hotel",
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
            "message": "Room type detail can not be deleted",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def roomtypedetail_view_all(request,pk):
    try:
        room_type_detail = RoomTypeDetail.objects.filter(room_type=pk)
        if request.method == "GET":
            if room_type_detail:
                serializer = RoomTypeDetailSerializer(room_type_detail, many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Room type detail fetched successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Room type detail not found",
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
            "success": "false",
            "status code": status_code,
            "message": "Room type detail can not be fetched",
            "data": {},
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def roomtypedetail_view_single(request,pk):
    try:
        room_type_detail = RoomTypeDetail.objects.filter(id=pk)
        # print(room_type_detail)
        if request.method == "GET":
            if room_type_detail:
                serializer = RoomTypeDetailSerializer(room_type_detail,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Room Type fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Room Type this id does not exist",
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
            "success": "false",
            "status code": status_code,
            "message": "Room Type Detail Can not be fetched",
            "data": {},
            "error": str(e),
        }

    return Response(response, status=status_code)



# FOR ROOMTYPE INCLUSION #
@api_view(["POST", ])
@permission_classes([IsAuthenticated])
def roomtypeinclusion_new(request):
    try:
        room_type_detail_inclusion = RoomTypeInclusion()
        if request.method == "POST":
            data = request.data
            serializer = RoomTypeInclusionSerializer(room_type_detail_inclusion, data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Room type detail added successfully',
                    'data': serializer.data,
                    "error": "",
                }

            else:
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Room type detail not added',
                    "data": {},
                    'error': serializer.errors
                }

        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                'success': 'false',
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
            "message": "Room type detail can not be added",
            "data": {},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def roomtypeinclusion_update(request,pk):
    try:
        if request.method == "PUT":
            # get an object instance by key:
            room_type_detail_inclusion = RoomTypeInclusion.objects.filter(id=pk)
            if room_type_detail_inclusion:
                serializer = RoomTypeInclusionUpdateSerializer(instance=room_type_detail_inclusion[0], data=request.data, partial=True)
                # validate the serializer and save
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status code": status_code,
                        "message": "Room type detail updated",
                        "data": serializer.data,
                        "error":"",
                    }

                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "false",
                        "status code": status_code,
                        "message": "Room type detail can not be updated",
                        "data":{},
                        "error": serializer.errors,
                    }
            else:

                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Room type detail not found for this hotel",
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
            "success": "false",
            "status code": status_code,
            "message": "Room type detail can not be updated",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def roomtypeinclusion_delete(request,pk):
    try:
        room_type_detail_inclusion = RoomTypeInclusion.objects.filter(id=pk)
        # serializer = hotelsSerializer(instance=inst, data=request.data, partial=True)
        if request.method == "DELETE":
            if room_type_detail_inclusion:
                operation = room_type_detail_inclusion.delete()
                if operation:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status_code": status_code,
                        "message": "Room type detail deleted",
                        "data":{},
                        "error": "",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "Room type detail can not be deleted",
                        "data":{},
                        "error": "",
                    }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Room type detail not found for this hotel",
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
            "message": "Room type detail can not be deleted",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def roomtypeinclusion_view_all(request,pk):
    try:
        room_type_detail_inclusion = RoomTypeInclusion.objects.filter(room_type=pk)
        if request.method == "GET":
            if room_type_detail_inclusion:
                serializer = RoomTypeInclusionSerializer(room_type_detail_inclusion, many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Room type detail fetched successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Room type detail not found",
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
            "success": "false",
            "status code": status_code,
            "message": "Room type detail can not be fetched",
            "data": {},
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def roomtypeinclusion_view_single(request,pk):
    try:
        room_type_detail_inclusion = RoomTypeInclusion.objects.filter(id=pk)
        # print(room_type_detail_inclusion)
        if request.method == "GET":
            if room_type_detail_inclusion:
                serializer = RoomTypeInclusionSerializer(room_type_detail_inclusion,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Room Type fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Room Type this id does not exist",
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
            "success": "false",
            "status code": status_code,
            "message": "Room Type Can not be fetched",
            "data": {},
            "error": str(e),
        }

    return Response(response, status=status_code)



# FOR ROOMTYPE TermsConditions #
@api_view(["POST", ])
@permission_classes([IsAuthenticated])
def roomtermsconditions_new(request):
    try:
        room_type_terms_conditions = RoomTypeTermsConditions()
        if request.method == "POST":
            data = request.data
            serializer = RoomTypeTermsConditionsSerializer(room_type_terms_conditions, data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Room type detail added successfully',
                    'data': serializer.data,
                    "error": "",
                }

            else:
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Room type detail not added',
                    "data": {},
                    'error': serializer.errors
                }

        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                'success': 'false',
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
            "message": "Room type detail can not be added",
            "data": {},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def roomtermsconditions_update(request,pk):
    try:
        if request.method == "PUT":
            # get an object instance by key:
            room_type_terms_conditions = RoomTypeTermsConditions.objects.filter(id=pk)
            if room_type_terms_conditions:
                serializer = RoomTypeTermsConditionsUpdateSerializer(instance=room_type_terms_conditions[0], data=request.data, partial=True)
                # validate the serializer and save
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status code": status_code,
                        "message": "Room type terms conditions detail updated",
                        "data": serializer.data,
                        "error":"",
                    }

                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "false",
                        "status code": status_code,
                        "message": "Room type terms conditions can not be updated",
                        "data":{},
                        "error": serializer.errors,
                    }
            else:

                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Room type terms conditions not found for this hotel",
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
            "success": "false",
            "status code": status_code,
            "message": "Room type terms conditions can not be updated",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def roomtermsconditions_delete(request,pk):
    try:
        room_type_terms_conditions = RoomTypeTermsConditions.objects.filter(id=pk)
        # serializer = hotelsSerializer(instance=inst, data=request.data, partial=True)
        if request.method == "DELETE":
            if room_type_terms_conditions:
                operation = room_type_terms_conditions.delete()
                if operation:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status_code": status_code,
                        "message": "Room type terms conditions deleted",
                        "data":{},
                        "error": "",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "Room type terms conditions can not be deleted",
                        "data":{},
                        "error": "",
                    }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Room type terms conditions not found for this hotel",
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
            "message": "Room type terms conditions can not be deleted",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def roomtermsconditions_view_all(request,pk):
    try:
        room_type_terms_conditions = RoomTypeTermsConditions.objects.filter(room_type=pk)
        if request.method == "GET":
            if room_type_terms_conditions:
                serializer = RoomTypeTermsConditionsSerializer(room_type_terms_conditions, many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Room type terms conditions fetched successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Room type terms conditions not found",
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
            "success": "false",
            "status code": status_code,
            "message": "Room type terms conditions can not be fetched",
            "data": {},
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def roomtermsconditions_view_single(request,pk):
    try:
        room_type_terms_conditions = RoomTypeTermsConditions.objects.filter(id=pk)
        #print(room_type_terms_conditions)
        if request.method == "GET":
            if room_type_terms_conditions:
                serializer = RoomTypeTermsConditionsSerializer(room_type_terms_conditions,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Room type terms conditions fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Room type terms conditions this id does not exist",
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
            "success": "false",
            "status code": status_code,
            "message": "Room type terms conditions can not be fetched",
            "data": {},
            "error": str(e),
        }

    return Response(response, status=status_code)