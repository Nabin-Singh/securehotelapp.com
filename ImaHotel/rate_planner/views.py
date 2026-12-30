import json
import datetime
from django.shortcuts import render
from rest_framework import generics,status
from rate_mapping.models import RateMapping
from rate_mapping.serializers import RateMappingSerializer
from rest_framework.response import Response
from rate_plan.models import RatePlan
from rate_plan.serializers import RatePlanSerializer
from .serializers import Rate_Plan_Serializer
from tax_setup.models import Taxes_Setup
from tax_setup.serializers import Taxes_Setup_Serializer
# Create your views here.

class low_price_Rate_plan_hotel(generics.ListCreateAPIView):
    permission_classes = []
    authentication_classes = []
    def get(self,request,*args,**kwargs):
        try:
            hotel_id = request.GET.getlist('hotel_id')
            rate_mapping_id = request.GET.getlist('rate_mapping_id')
            rate_plan = RatePlan.objects.filter(hotel_id=hotel_id[0]).filter(rate_mapping_id=rate_mapping_id[0])
            if rate_plan:
                rate_plan_serializer = Rate_Plan_Serializer(rate_plan,many=True)

                taxes = Taxes_Setup.objects.filter(hotels_id=hotel_id[0])
                taxes_serializer = Taxes_Setup_Serializer(taxes,many=True)

                rate_mapping = RateMapping.objects.filter(id=rate_mapping_id[0])
                rate_mapping_serializer = RateMappingSerializer(rate_mapping,many=True)

                best_available_rate_plan = {
                    "rate_mapping": rate_mapping_serializer.data,
                    "taxes": taxes_serializer.data,
                    "rate_plan": rate_plan_serializer.data
                }

                if best_available_rate_plan:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"RatePlan Details are Fetched Successfully",
                        "data":best_available_rate_plan,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"RatePlan Details are not Fetched",
                        "data":[],
                        "error": "",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"RatePlan Details this id can not be Fetched",
                    "data":[],
                    "error":""
                }
        except Exception as e:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"RatePlan Details are not Fetched",
                "data":[],
                "error":str(e)
            }
        return Response(response,status=status_code)

class bestAvailableRatesPlan(generics.ListCreateAPIView):
    permission_classes = []
    authentication_classes = []
    def get(self,request,*args,**kwargs):
        #global rate_plan_serializer
        global rate_plan_serializer
        try:
            hotel_id = request.GET.getlist('hotel_id')
            rate_mapping = RateMapping.objects.filter(hotel_id=hotel_id[0])
            if rate_mapping:
                rate_mapping_serializer = RateMappingSerializer(rate_mapping, many=True)

                rate_mapping_details = json.loads(json.dumps(rate_mapping_serializer.data))

                for x in rate_mapping_details:
                    if x['default_status'] == 0:
                        now = datetime.datetime.now()
                        currentDay = now.strftime("%A")
                        rate_plan = RatePlan.objects.filter(hotel_id=hotel_id[0]).filter(rate_mapping_id=x['id']).filter(weekday=currentDay)
                        rate_plan_serializer = Rate_Plan_Serializer(rate_plan, many=True)
                    else:
                        pass

                taxes = Taxes_Setup.objects.filter(hotels_id=hotel_id[0])
                taxes_serializer = Taxes_Setup_Serializer(taxes,many=True)

                best_available_rate_plan = {
                    "rate_mapping": rate_mapping_serializer.data,
                    "taxes": taxes_serializer.data,
                    "rate_plan": rate_plan_serializer.data
                }

                if best_available_rate_plan:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"RatePlan Details are Fetched Successfully",
                        "data":best_available_rate_plan,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"RatePlan Details are not Fetched",
                        "data":[],
                        "error": "",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"RatePlan Details this id can not be Fetched",
                    "data":[],
                    "error":""
                }
        except Exception as e:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"RatePlan Details are not Fetched",
                "data":[],
                "error":str(e)
            }
        return Response(response,status=status_code)