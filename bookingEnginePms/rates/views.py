from typing import Container
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.forms.utils import ErrorList
from django.http import HttpResponse, JsonResponse
from django.urls.conf import path
from requests.models import codes
import requests
import json
import base64
from django.contrib import messages
from propertyChain.views import getAllPropertyChainDetails
from property.views import getAllPropertyDetailsUsingPropertyChainID
from accommodationType.views import getAllCategoryDetailsByHotelID

from django.conf import settings
API_URL=settings.APIURL
#API_URL = "http://127.0.0.1:8000/api"


# Get Property or Hotel Chain Details Render Page
def ratesPropertyChainDetails(request):
    chainDetails = getAllPropertyChainDetails(request)
    return render(request, "rates/propertyChain.html", {"data": chainDetails})


# Get Property or Hotel Details Render Page
def ratesPropertyDetails(request, pk):
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    return render(request, "rates/propertyDetails.html", {"hotelData": propertyData, "ChainId": pk})


# Get Rates Plans details render page
def ratesPlansDetails(request, pk):
    allRatePlans = getAllRatePlans(request, pk)
    return render(request, "rates/ratePlansDetails.html", {"hotelId": pk, "ratePlan" : allRatePlans})


# Save or Add New Rates Plans details
def saveRatesPlansDetails(request):
    
    form = request.POST
    hotel_id = form.get('hotel_id')
    jsonData = {
        "rate_plan_name" : form.get('rate_plan_name'),
        "default_status" : form.get('rate_plan_status'),
        "hotel" : hotel_id
    }

    rateMappingNode = API_URL + "/rate_mapping/add/"
    rateMappingheaders = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    rateMapping = requests.post(rateMappingNode,  json = jsonData, headers = rateMappingheaders)
    responseData = rateMapping.json()

    if responseData['success'] == "True":
        messages.success(request, 'Rate Mapping Details Are Successfully Added.')
        return redirect("../ratesPlansDetails/" + hotel_id)
    else:
        messages.error(request, 'Rate Mapping Details Are Not-Added.')
        return redirect("../ratesPlansDetails/" + hotel_id)


# Fill Rate Plans Rates Details Render Page
def fillRatesView(request, pk, rid):
    hotel_id = pk
    rate_id = rid
    categoryData = getAllCategoryDetailsByHotelID(request, pk)
    ratePlan = getSingleRatePlanDetails(request, rid)
    rateDetails = getRateDetailsByRatePlanningID(request, rate_id, hotel_id)
    return render(request, "rates/rate-plans.html", {"hotelId": pk, "categoryData": categoryData, "ratePlan" : ratePlan, "rateDetails" : rateDetails})


# update Rates Plans details
def updateRatesPlansDetails(request):
    
    form = request.POST
    hotel_id = form.get('hotel_id')
    rate_id = form.get('rate_plan_id')

    jsonData = {
        "rate_plan_name" : form.get('rate_plan_name')
    }

    updateRateMappingNode = API_URL + "/rate_mapping/updateRateMapping/"+str(rate_id)
    updateRateMappingheaders = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    updateRateMapping = requests.put(updateRateMappingNode,  json = jsonData, headers = updateRateMappingheaders)
    responseData = updateRateMapping.json()

    if responseData['success'] == "True":
        messages.success(request, 'Rate Mapping Details Are Successfully Updated.')
        return redirect("../rate-plans/" + hotel_id + "/" + rate_id)
    else:
        messages.error(request, 'Rate Mapping Details Are Not-Updated.')
        return redirect("../rate-plans/" + hotel_id + "/" + rate_id)


# Save Rate Details 
def addRateDetails(request):

    form = request.POST
    hotel_id = form.get('hotel_id')
    rate_plan_id = form.get('rate_plan_id')  

    jsonData = {
        "single" : form.get('single_occupancy'),
        "double" : form.get('double_occupancy'),
        "extra_person" : form.get('extra_person'),
        "extra_child" : form.get('extra_child'),
        "meal_plan_name" : form.get('mealplan_name'),
        "room_type_name" : form.get('room_type_name'),
        "weekday" : form.get('weekday'),
        "hotel" : form.get('hotel_id'),
        "rate_mapping" : form.get('rate_plan_id'),
        "room_type_id" : form.get('room_type_id')
    }

    rateMappingNode = API_URL + "/rate_plan/add"
    rateMappingheaders = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    rateMapping = requests.post(rateMappingNode,  json = jsonData, headers = rateMappingheaders)
    responseData = rateMapping.json()

    if responseData['success'] == "True":
        messages.success(request, 'Rate Mapping Details Are Successfully Added.')
        return redirect("../rate-plans/" + hotel_id + "/" + rate_plan_id)
    else:
        messages.error(request, 'Rate Mapping Details Are Not-Added.')
        return redirect("../rate-plans/" + hotel_id + "/" + rate_plan_id)


# Update Rate details
def updateRateDetails(request):

    form = request.POST
    hotel_id = form.get('update_hotel_id')
    rate_plan_id = form.get('update_rate_plan_id')
    rateMapping_id = form.get('update_rateMapping_id')

    jsonData = {
        "single" : form.get('update_single_occupancy'),
        "double" : form.get('update_double_occupancy'),
        "extra_person" : form.get('update_extra_person'),
        "extra_child" : form.get('update_extra_child'),
        "meal_plan_name" : form.get('update_mealplan_name'),
        "room_type_name" : form.get('update_room_type_name'),
        "weekday" : form.get('update_weekday'),
        "hotel" : form.get('update_hotel_id'),
        "rate_mapping" : form.get('update_rate_plan_id'),
        "room_type_id" : form.get('update_room_type_id')
    }

    updateRateMappingNode = API_URL + "/rate_plan/update/"+str(rateMapping_id)+"/"+str(hotel_id)
    updateRateMappingheaders = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    updateRateMapping = requests.put(updateRateMappingNode,  json = jsonData, headers = updateRateMappingheaders)
    responseData = updateRateMapping.json()

    if responseData['success'] == "True":
        messages.success(request, 'Rate Mapping Details Are Successfully Updated.')
        return redirect("../rate-plans/" + hotel_id + "/" + rate_plan_id)
    else:
        messages.error(request, 'Rate Mapping Details Are Not-Updated.')
        return redirect("../rate-plans/" + hotel_id + "/" + rate_plan_id)


# Get All Rate Plans Details
def getAllRatePlans(request, pk):

    rateNode = API_URL + "/rate_mapping/single/"+str(pk)
    rateheaders = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    rate = requests.get(rateNode,  json = None, headers = rateheaders)
    responseData = rate.json()

    if responseData['success'] == "True":
        ratePlans = responseData['data']
    else:
        ratePlans = responseData['data']

    return ratePlans


# Get Single Rate Plans Details
def getSingleRatePlanDetails(request, pk):

    rateNode = API_URL + "/rate_mapping/viewSingle/"+str(pk)
    rateheaders = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    rate = requests.get(rateNode,  json = None, headers = rateheaders)
    responseData = rate.json()

    if responseData['success'] == "True":
        ratePlans = responseData['data']
    else:
        ratePlans = responseData['data']

    return ratePlans


# Get All Rate Details By Rate Plan ID
def getRateDetailsByRatePlanningID(request, rt_id, ht_id):
    
    rateNode = API_URL + "/rate_plan/ratePlanConnectRateMapping/"+str(rt_id)+"/"+str(ht_id)
    rateheaders = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    rate = requests.get(rateNode,  json = None, headers = rateheaders)
    responseData = rate.json()

    if responseData['success'] == "True":
        rateDetails = responseData['data']
    else:
        rateDetails = responseData['data']

    return rateDetails


# Get Single Rate Details By Rate Plan ID
def getSingleRateDetailsByRateID(request):
    
    data = {}
    if request.method == 'POST':
        rt_id = request.POST.get('rate_mapping_id')
        ht_id = request.POST.get('hotel_id')

        node = API_URL + "/rate_plan/view_single/"+str(rt_id)+"/"+str(ht_id)
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        r = requests.get(node,  json = None, headers = headers)
        responseData = r.json()

        if responseData['success'] == "True":
            returnData = responseData['data']
        else:
            returnData = responseData['data']

        data['details'] = returnData
    else:
        data['details'] = 'ID is not exists.'

    return JsonResponse(data)


def deleteRateDetailsById(request):
    form = request.POST

    rt_id = request.POST.get('del_rateMapping_id')
    ht_id = request.POST.get('del_hotel_id')
    rate_plan_id = request.POST.get('del_rate_plan_id')

    node = API_URL + "/rate_plan/delete/" + str(rt_id) + "/" + str(ht_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.delete(node, json=None, headers=headers)
    responseData = r.json()

    if responseData['success'] == "True":
        messages.success(request, 'Rate Plan Details Are Successfully Deleted.')
        return redirect("../rate-plans/" + ht_id + "/" + rate_plan_id)
    else:
        messages.error(request, "Rate Plan Details Are Not-Deleted.")
        return redirect("../rate-plans/" + ht_id + "/" + rate_plan_id)
