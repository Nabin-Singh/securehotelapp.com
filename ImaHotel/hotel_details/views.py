from django.shortcuts import render
from rest_framework import generics
from hotelchain.models import HotelChain
from hotelchain.serializers import HotelChainSerializer
from rest_framework import status
from rest_framework.response import Response
from hotel.views import Hotel
from hotel.serializers import HotelShowSerializer
import json
from hotel.models import PropertyDetail
from hotel.serializers import PropertyDetailSerializer
from hotel_terms_condition.models import HotelTermsCondition
from hotel_terms_condition.serializers import HotelTermsConditionSerializer
from hotel.models import HotelServices
from hotel.serializers import HotelServicesSerializer

# Create your views here.

class HotelDetails(generics.ListCreateAPIView):

    authentication_classes = []
    permission_classes = []
    def get(self,request,*args,**kwargs):
        try:
            hotel_id = request.GET.getlist("hotel_id")
            hotel = Hotel.objects.filter(id=hotel_id[0])
            if hotel:
                hotel_serializer = HotelShowSerializer(hotel, many=True)

                hotel_property_details = PropertyDetail.objects.filter(hotel_id=hotel_id[0])
                hotel_property_details_serializer = PropertyDetailSerializer(hotel_property_details,many=True)

                hotel_terms_condition = HotelTermsCondition.objects.filter(hotels_id=hotel_id[0])
                hotel_terms_condition_serializer = HotelTermsConditionSerializer(hotel_terms_condition,many=True)

                hotel_services = HotelServices.objects.filter(hotel_id=hotel_id[0])
                hotel_services_serializer = HotelServicesSerializer(hotel_services,many=True)

                hotel_details = {
                    "hotel": hotel_serializer.data,
                    "hotel_property_details": hotel_property_details_serializer.data,
                    "hotel_terms_condition": hotel_terms_condition_serializer.data,
                    "hotel_services": hotel_services_serializer.data
                }
                if hotel_details:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Hotel Details are fetched Successfully",
                        "data":hotel_details,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Hotel Details are not fetched",
                        "data":[],
                        "error":hotel_details.errors,
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Hotel details this id can not be Fetched",
                    "data":[],
                    "error":""
                }
        except Exception as e:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Hotel details are not fetched",
                "data":[],
                "error":str(e),
            }
        return Response(response,status=status_code)


class HotelPropertyDetails(generics.ListCreateAPIView):
    authentication_classes = []
    permission_classes = []
    def get(self,request,*args,**kwargs):
        try:
            hotel_chain_id = request.GET.getlist("hotel_chain_id")
            hotel_id = request.GET.getlist("hotel_id")
            hotel_chain = HotelChain.objects.filter(id=hotel_chain_id[0])
            if hotel_chain:
                hotel_chain_serializer = HotelChainSerializer(hotel_chain,many=True)

                hotels = Hotel.objects.filter(hotel_chain_id=hotel_chain_id[0]).filter(id=hotel_id[0])
                hotels_serializer = HotelShowSerializer(hotels,many=True)

                hotel_detail = PropertyDetail.objects.filter(hotel_id=hotel_id[0])
                hotel_detail_serializer = PropertyDetailSerializer(hotel_detail,many=True)

                hotel_services = HotelServices.objects.filter(hotel_id=hotel_id[0])
                hotel_services_serializer = HotelServicesSerializer(hotel_services,many=True)

                hotel_terms_condition = HotelTermsCondition.objects.filter(hotels_id=hotel_id[0])
                hotel_terms_condition_serializer = HotelTermsConditionSerializer(hotel_terms_condition,many=True)

                hotel_property_details = {
                    "hotel_chain": hotel_chain_serializer.data,
                    "hotels": hotels_serializer.data,
                    "hotel_detail": hotel_detail_serializer.data,
                    "hotel_services": hotel_services_serializer.data,
                    "hotel_terms_condition":hotel_terms_condition_serializer.data
                }
                if hotel_property_details:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"Hotel Details are fetched Successfully",
                        "data":hotel_property_details,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"Hotel Details are not fetched",
                        "data":[],
                        "error":hotel_property_details,
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"Hotel details this id can not be Fetched",
                    "data":[],
                    "error":""
                }
        except Exception as e:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Hotel details are not fetched",
                "data":[],
                "error":str(e),
            }
        return Response(response,status=status_code)