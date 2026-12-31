from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.http.response import JsonResponse
from rest_framework import status
from rest_framework.decorators import api_view,permission_classes
from django.contrib.auth import get_user_model
from django.db.models import Q

from .serializers import HotelChainSerializer,HotelChainUpdateSerializer
from .models import HotelChain

User = get_user_model()


def _accessible_chains(user):
    """Superuser sees all chains; owners and assigned staff_users see their own chains."""
    if user.is_superuser:
        return HotelChain.objects.all()
    return HotelChain.objects.filter(Q(user=user) | Q(staff_users=user)).distinct()


def _manageable_chains(user):
    """Only superuser and chain owner can update/delete the chain record itself."""
    if user.is_superuser:
        return HotelChain.objects.all()
    return HotelChain.objects.filter(user=user)

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def hotelchain_view_delete(request, pk):
    user_id = request.user.id
    try:
        hotel_chains = _manageable_chains(request.user).get(id=pk)
        # serializer = HotelChainSerializer(instance=inst, data=request.data, partial=True)
        if request.method == "DELETE":
            if hotel_chains:
                operation = hotel_chains.delete()
                if operation:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status_code": status_code,
                        "message": "hotel chain deleted",
                        "error":"",
                        "data":{},
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "False",
                        "status_code": status_code,
                        "message": "hotel chain can not be deleted",
                        "error":"",
                        "data":{},
                    }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "hotel chain not found for this ID",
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
            "message": "hotel chain can not be deleted",
            "error": str(e),
            "data":{},
        }

    return Response(response, status=status_code)

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def hotelchain_view_update(request, pk):
    user_id = request.user.id
    try:   
        if request.method == "PUT":    
            hotel_chains = _manageable_chains(request.user).get(id=pk)
            if hotel_chains:
                serializer = HotelChainUpdateSerializer( instance=hotel_chains, data=request.data, partial=True)
                # validate the serializer and save
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "True",
                        "status code": status.HTTP_200_OK,
                        "message": "Fetched Property Data",
                        "data": serializer.data,
                        "error":"",
                    }                   
                    
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success": "false",
                        "status code": status.HTTP_400_BAD_REQUEST,
                        "message": "Property Can not be fetched",
                        "error":serializer.errors,
                        "data": {},
                    }                   
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status_code": status_code,
                    "message": "Hotel Chain not found for this ID",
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
            "status code": status.HTTP_400_BAD_REQUEST,
            "message": "Hotel Chain Can not be fetched",
            "error": str(e),
            "data": {},
        }

    return Response(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def hotelchain_view_single(request, pk):   
    user_id = request.user.id
    try:        
        if request.method == "GET":
            hotel_chains = _accessible_chains(request.user).filter(id=pk)
            if hotel_chains:
                serializer = HotelChainSerializer(hotel_chains,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Hotel Chain fetched Successfully",
                    "data": serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Hotel Chain of this user can not be fetched",                   
                    "data": {},
                    "error":"",                                        
                }

        else:
            status_code = status.HTTP_200_OK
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
            "status code": status.HTTP_400_BAD_REQUEST,
            "message": "Hotel Chain Can not be fetched",
            "error": str(e),
            "data": {},
        }

    return Response(response, status=status_code)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def hotelchain_view_all(request):    
    user_id = request.user.id
    try:
        hotel_chains = _accessible_chains(request.user)
        if request.method == "GET":
            if hotel_chains:
                serializer = HotelChainSerializer(hotel_chains, many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Hotel Chain fetched Successfully",
                    "data": serializer.data,
                    "error": "",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Hotel Chain of this user can not be fetched",
                    "error": "",
                    "data": {},
                }

        else:
            status_code = status.HTTP_200_OK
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
            "message": "Hotel Chain Can not be fetched",
            "error": str(e),
            "data":{},
        }
    return Response(response, status=status_code)


@api_view(["POST",])
@permission_classes([IsAuthenticated])
def hotelchain_new(request):
    account = request.user
    user_id = request.user.id
    try:
        newhotelchain_instance = HotelChain(user=account)
        if request.method == "POST":
            data = request.data
            data["user"] = user_id
            serializer = HotelChainSerializer(newhotelchain_instance, data=data)
            if serializer.is_valid():
                serializer.save()                
                status_code = status.HTTP_200_OK
                response = {
                    "success": "True",
                    "status code": status_code,
                    "message": "Hotel chain created successfully",
                    "error":"",
                    "data":serializer.data,
                }

            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success": "False",
                    "status code": status_code,
                    "message": "Hotel chain not created",
                    "error":serializer.errors,
                    "data":{},
                }   
        
        else:
            status_code = status.HTTP_200_OK
            response = {
                "success": "False",
                "status code": status_code,
                "message": "Only post method allow",
                "error":"Required POST method",
                "data":{},
            }
    
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "false",
            "status code": status_code,
            "message": "Hotel Chain Can not be fetched",
            "error": str(e),
            "data":{},
        }
    
    return Response(response, status=status_code)
