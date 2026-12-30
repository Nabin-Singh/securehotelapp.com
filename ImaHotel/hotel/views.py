from rest_framework.response import Response

from .serializers import HotelSerializer,HotelShowSerializer,HotelUpdateSerializer,HotelServicesSerializer, HotelServicesUpdateSerializer,PropertyDetailSerializer,PropertyDetailUpdateSerializer,PropertyDetailPicSerializer
from .models import Hotel,HotelServices,PropertyDetail

# from .serializers import
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticated
from django.http.response import JsonResponse
from rest_framework import status
from rest_framework.decorators import authentication_classes, permission_classes

#--- FOR HOTEL --- #

@api_view(["POST",])
@permission_classes([IsAuthenticated])
def hotel_new(request):    
    try:
        newhotels_instance = Hotel()
        if request.method == "POST":
            data = request.data
            serializer = HotelSerializer(newhotels_instance, data=data)
            if serializer.is_valid():
                serializer.save()
                status_code=status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Hotel details Successfully added.',
                    'data':serializer.data, 
                    'error':"",          
                }
            else:
                status_code=status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Hotel details can not be added',
                    'data':{},  
                    'error':serializer.errors,                  
                 }
        else:
            status_code=status.HTTP_400_BAD_REQUEST
            response = {
                'success': 'True',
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
            "message": "Hotel details can not be added. Because " + str(e),
            'data':{},  
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def hotel_view_delete(request, pk):   
    try:
        hotels = Hotel.objects.filter(id=pk)
        # serializer = hotelsSerializer(instance=inst, data=request.data, partial=True)
        if request.method == "DELETE":
            if hotels:
                operation = hotels.delete()
                if operation:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status_code": status_code,
                        "message": "Hotel deleted",
                        'data':{},  
                        'error':"",  
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "Hotel can not be deleted",
                        'data':{},  
                        'error':"Some technical issue",  
                    }
            else:
                status_code = status.HTTP_200_OK
                response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "This hotel not found",
                        'data':{},  
                        'error':"This hotel not found",
                }

        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Only delete method allow", 
                    'data':{},  
                    'error':"Required DELETE method",                          
            } 

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "False",
            "status_code": status_code,
            "message": "Hotel can not be deleted",
            'data':{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def hotel_view_update(request, pk):   
    try:
        if request.method == "PUT":          
            hotels = Hotel.objects.filter(id=pk)
            if hotels:
                serializer = HotelUpdateSerializer(instance=hotels[0], data=request.data, partial=True)
                # validate the serializer and save
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status code": status_code,
                        "message": "Hotel details are Successfully Updated",
                        "data": serializer.data,
                        "error":"",
                    }

                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status code": status_code,
                        "message": "Hotel detail can not be updated",
                        "data": {},
                        "error":serializer.errors             
                    }            
            else:                
                status_code = status.HTTP_200_OK
                response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "This Hotel Details are not found",
                        "data": {},
                        "error":"This Hotel Details are not found"
                }

        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Only put method allow",
                    "data": {},
                    "error":"Required PUT method"   
            } 

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "false",
            "status code": status_code,
            "message": "Hotel detail can not be updated",
            "data": {},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["GET"])
@authentication_classes([])
@permission_classes([])
def hotel_view_single(request, pk):
    try:
        hotels = Hotel.objects.filter(id=pk)
        if request.method == "GET":
            if hotels:
                serializer = HotelShowSerializer(hotels,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Hotel details are Successfully fetched.",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "This Hotel ID is doesn't exist.",
                    "data":{},
                    "error":"",
                }
        else:
            status_code = status.HTTP_200_OK
            response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Only get method allow",
                    "data":{},
                    "error":"Required GET method",                    
            } 

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "false",
            "status code": status_code,
            "message": "Hotel can not be fetched",
            "data":{},
            "error": str(e),
        }

    return Response(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def hotel_view_all(request,pk):  
    try:
        hotels = Hotel.objects.filter(hotel_chain=pk)
        if request.method == "GET":
            if hotels:
                serializer = HotelShowSerializer(hotels, many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Hotel fetched Successfully",
                    "data": serializer.data,
                    "error": "",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Hotel for this ID can not be fetched",
                    "data": {},
                    "error": "",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Only get method allow",
                    "data": {},
                    "error": "Required GET method",                    
            } 

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "false",
            "status code": status_code,
            "message": "Hotel can not be fetched",
            "data": {},
            "error": str(e),
        }
    return Response(response, status=status_code)

#--- FOR HOTEL SERVICES --- #

@api_view(["POST", ])
@permission_classes([IsAuthenticated])
def hotelservices_new(request):
    try:
        hotelservices = HotelServices()
        if request.method == "POST":
            data = request.data
            serializer = HotelServicesSerializer(hotelservices, data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Hotel Service added successfully',
                    'data': serializer.data,
                    "error": "",
                }

            else:
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Hotel Service not added',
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
            "message": "Hotel Service can not be added",
            "data": {},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def hotelservices_update(request,pk):
    try:
        if request.method == "PUT":
            # get an object instance by key:
            hotelservices = HotelServices.objects.filter(id=pk)
            if hotelservices:
                serializer = HotelServicesUpdateSerializer(instance=hotelservices[0], data=request.data, partial=True)
                # validate the serializer and save
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status code": status_code,
                        "message": "Hotel Service updated",
                        "data": serializer.data,
                        "error":"",
                    }

                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "false",
                        "status code": status_code,
                        "message": "Hotel Service can not be updated",
                        "data":{},
                        "error": serializer.errors,
                    }
            else:

                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Hotel Service not found for this hotel",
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
            "message": "Hotel Service can not be updated",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def hotelservices_delete(request,pk):
    try:
        hotelservices = HotelServices.objects.filter(id=pk)
        # serializer = hotelsSerializer(instance=inst, data=request.data, partial=True)
        if request.method == "DELETE":
            if hotelservices:
                operation = hotelservices.delete()
                if operation:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status_code": status_code,
                        "message": "Hotel Service deleted",
                        "data":{},
                        "error": "",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "Hotel Service can not be deleted",
                        "data":{},
                        "error": "",
                    }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Hotel Service not found for this hotel",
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
            "message": "Hotel Service can not be deleted",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def hotelservices_view_all(request,pk):
    try:
        hotelservices = HotelServices.objects.filter(hotel_id=pk)
        if request.method == "GET":
            if hotelservices:
                serializer = HotelServicesSerializer(hotelservices, many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Hotel Service fetched successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Hotel Service not found",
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
            "message": "Hotel Service can not be fetched",
            "data": {},
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def hotelservices_view_single(request,pk):
    try:
        hotelservices = HotelServices.objects.filter(id=pk)
        #print(room_type_terms_conditions)
        if request.method == "GET":
            if hotelservices:
                serializer = HotelServicesSerializer(hotelservices,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Hotel Service fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Hotel Service this id does not exist",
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
            "message": "Hotel Service Can not be fetched",
            "data": {},
            "error": str(e),
        }

    return Response(response, status=status_code)

# ---- FOR HOTEL DETAIL ---- #
@api_view(["POST", ])
def propertydetail_new(request):
    try:
        propert_detail = PropertyDetail()
        if request.method == "POST":
            data = request.data           
            hotel_data = PropertyDetail.objects.filter(hotel_id=data['hotel'])
            if hotel_data:
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Hotel detail is already exists',
                    "data": {},
                    "error": "",
                }

            else:
                serializer = PropertyDetailSerializer( propert_detail, data=data)
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        'success': 'False',
                        'status_code': status_code,
                        'message': 'Property detail added successfully',
                        'data': serializer.data,
                        "error": "",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        'success': 'False',
                        'status_code': status_code,
                        'message': 'Property detail not added',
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
            "message": "Property detail can not be added",
            "data": {},
            "error": str(e),                        
        }

    return JsonResponse(response, status=status_code)

@api_view(["PUT"])
def propertydetail_view_update(request, pk):
    try:
        if request.method == "PUT":
            # get an object instance by key:
            propert_detail = PropertyDetail.objects.filter(id=pk)
            if propert_detail:
                serializer = PropertyDetailUpdateSerializer(instance=propert_detail[0], data=request.data, partial=True)
                # validate the serializer and save
                print("serializer",serializer.data)
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status code": status_code,
                        "message": "Property detail updated",
                        "data": serializer.data,
                        "error":"",
                    }

                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "false",
                        "status code": status_code,
                        "message": "Property detail can not be updated",
                        "data":{},
                        "error": serializer.errors,
                    }
            else:

                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Property detail not found for this hotel",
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
            "message": "Property detail can not be updated",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["DELETE"])
def propertydetail_view_delete(request, pk):
    try:
        propert_detail = PropertyDetail.objects.filter(id=pk)
        # serializer = hotelsSerializer(instance=inst, data=request.data, partial=True)
        if request.method == "DELETE":
            if propert_detail:
                operation = propert_detail.delete()
                if operation:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status_code": status_code,
                        "message": "Property detail deleted",
                        "data":{},
                        "error": "",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "Property detail can not be deleted",
                        "data":{},
                        "error": "",
                    }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Property detail not found for this hotel",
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
            "message": "Property detail can not be deleted",
            "data":{},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(["GET"])
@authentication_classes([])
@permission_classes([])
def propertydetail_view_all(request, pk):
    try:
        propert_detail = PropertyDetail.objects.filter(hotel=pk)
        if request.method == "GET":
            if propert_detail:
                serializer = PropertyDetailSerializer(
                    propert_detail, many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Property detail fetched successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Property detail fetched Successfully",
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
            "message": "Property detail can not be fetched",
            "data": {},
            "error": str(e),
        }
    return Response(response, status=status_code)

@api_view(["GET"])
def propertydetail_view_single(request, pk):
    try:
        propert_detail = PropertyDetail.objects.filter(id=pk)
        if request.method == "GET":
            if propert_detail:
                serializer = PropertyDetailSerializer(propert_detail)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Property detail fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Property detail this id does not exist",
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
            "message": "Property detail Can not be fetched",
            "data": {},
            "error": str(e),
        }

    return Response(response, status=status_code)


# @api_view(["POST"])
# def hotel_logo(request, pk):
#     try:
#         hotelDetails = PropertyDetail.objects.filter(hotel=pk)
#         if hotelDetails:
#             print("request.data",request.data)
#             serializer = PropertyDetailPicSerializer(hotelDetails[0], data=request.data, partial=True)
#             if serializer.is_valid():
#                 serializer.save()
#                 status_code = status.HTTP_200_OK
#                 response = {
#                     "success": "True",
#                     "status code": status_code,
#                     "message": "Image upload successfully",
#                     "data": serializer.data,
#                     "error": "",
#                 }
#             else:
#                 status_code = status.HTTP_200_OK
#                 response = {
#                     "success": "false",
#                     "status code": status_code,
#                     "message": "Image can not be upload",
#                     "data": {},
#                     "error": serializer.errors,
#                 }
#
#         else:
#             status_code = status.HTTP_200_OK
#             response = {
#                 "success": "False",
#                 "status_code": status_code,
#                 "message": "Room details not found for this hotel",
#                 "data": {},
#                 "error": "",
#             }
#
#     except Exception as e:
#         status_code = status.HTTP_400_BAD_REQUEST
#         response = {
#             "success": "False",
#             "status_code": status_code,
#             "message": "Image can not be upload",
#             "data": {},
#             "error": str(e),
#         }
#     return JsonResponse(response, status=status_code)


@api_view(["POST"])
def hotel_logo(request, pk):
    try:
        hotelDetails = PropertyDetail.objects.filter(hotel=pk)
        if hotelDetails:
            print("request.data",request.data)
            serializer = PropertyDetailPicSerializer(hotelDetails[0], data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Image upload successfully",
                    "data": serializer.data,
                    "error": "",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "false",
                    "status code": status_code,
                    "message": "Image can not be upload",
                    "data": {},
                    "error": serializer.errors,
                }

        else:
            status_code = status.HTTP_200_OK
            response = {
                "success": "False",
                "status_code": status_code,
                "message": "Room details not found for this hotel",
                "data": {},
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