# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""
# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.forms.utils import ErrorList
from django.http import HttpResponse, JsonResponse
from requests.api import delete
from requests.models import codes
import requests
import json,os
import base64
import ast
from propertyChain.views import getAllPropertyChainDetails
from django.contrib import messages
from django.conf import settings

API_URL = settings.APIURL


# All Property Chain Details Render Page
def propertyChainDetails(request):
    chainData = getAllPropertyChainDetails(request)
    return render(request, "property/propertyChainDetails.html", {"data": chainData})


# All property Details Render Page using property Chain ID
def property_details(request, pk):
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    return render(request, "property/hotelDetails.html", {"hotelData": propertyData, "ChainId": pk})


# Create or Update Property Details Render Page
def createUpdateProperty(request, pk, ht):
    servicesDeatils = getPropertyAllServicesById(request, ht)
    termDetails = getAllTermsConditionsByPropertyID(request, ht)
    return render(request, "property/createUpdateProperty.html", {"chainID": pk, "hotelID": ht, "servicesDeatils" : servicesDeatils, "termDetails" : termDetails})


def uploadHotelLogo(request):
    hotel_id = request.POST['hotel_id']  
    chain_id=request.POST['hotelChain_id'] 
    payload = {}
     # print(encoded_string)
    upload=request.FILES['hotel_logo']
    #print(upload)
    #print(upload.temporary_file_path)       
    file = open(upload.temporary_file_path(), "rb")
    #print(test_file)
    # files = [
    #     ('room_image_url',(request.FILES['room_image_url'].name, encoded_string, request.FILES['room_image_url'].content_type))
    # ]
    files = {'hotel_logo': file}
    uploadImg = API_URL + "/hotel/uploadImage/" + str(hotel_id)
    headers = {'Authorization': 'Token ' + request.session['AuthToken']}
    uploadImgResponse = requests.post(uploadImg, files=files, data=payload, headers=headers)
    uploadImgData = uploadImgResponse.json()

    print(uploadImgData)
    if uploadImgData['success'] == "True":
        print(uploadImgData)
        return redirect("../createUpdateProperty/" + chain_id + "/" + hotel_id)
    else:
        print(uploadImgData)
        return redirect("../createUpdateProperty/" + chain_id + "/" + hotel_id)
    

def uploadBannerImage(request):
    hotel_id = request.POST['hotel_id']   
    chain_id=request.POST['hotelChain_id'] 
    payload = {}
 
    # print(encoded_string)
    upload=request.FILES['banner_image']
    #print(upload)
    #print(upload.temporary_file_path)       
    file = open(upload.temporary_file_path(), "rb")
    #print(test_file)
    # files = [
    #     ('room_image_url',(request.FILES['room_image_url'].name, encoded_string, request.FILES['room_image_url'].content_type))
    # ]
    files = {'banner_image': file}
    uploadImg = API_URL + "/hotel/uploadImage/" + str(hotel_id)
    headers = {'Authorization': 'Token ' + request.session['AuthToken']}
    uploadImgResponse = requests.post(uploadImg, files=files, data=payload, headers=headers)
    uploadImgData = uploadImgResponse.json()

    print(uploadImgData)
    if uploadImgData['success'] == "True":
        print(uploadImgData)
        return redirect("../createUpdateProperty/" + chain_id + "/" + hotel_id)
    else:
        print(uploadImgData)
        return redirect("../createUpdateProperty/" + chain_id + "/" + hotel_id)


# Save Property Details
def savePropertyDetails(request):
    form = request.POST

    hotel_id = form.get("Property_hotel_id")
    hotel_chain = form.get("Property_hotel_chain_id")

    jsonData = {
        "hotel_name": form.get("hotel_name"),
        "hotel_contact_number": form.get("hotel_contact_number"),
        "hotel_email_address": form.get("hotel_email_address"),
        "hotel_website": form.get("hotel_website"),
        "hotel_description": form.get("hotel_description"),
        "hotel_floor_count": form.get("hotel_floor_count"),
        "hotel_room_count": form.get("hotel_room_count"),
        "star_ratings_star_rating": form.get("star_ratings_star_rating"),
        "check_in_time": form.get("check_in_time"),
        "check_out_time": form.get("check_out_time"),
        "address_line1": form.get("address_line1"),
        "address_line2": form.get("address_line2"),
        "city": form.get("city"),
        "state": form.get("state"),
        "country": form.get("country"),
        "zipcode": form.get("zipcode"),
        "timezone": form.get("timezone"),
        "language": form.get("language"),
        "hotel_amenities" : [],
        "hotel_chain": hotel_chain,
    }

    checkProprtyNode = API_URL + "/hotel/viewsingle/"+str(hotel_id)
    headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(checkProprtyNode,  json=None, headers=headers)
    checkProprtyData = r.json()

    if checkProprtyData['success'] == "True":

        # responseData['success'] is True then Update Property details on database
        updateProprtyNode = API_URL + "/hotel/update/"+str(hotel_id)
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        updateProprty = requests.put(updateProprtyNode,  json=jsonData, headers=headers)
        updateProprtyResponseData = updateProprty.json()

        if updateProprtyResponseData['success'] == "True":
            messages.success(request, 'Property Details Are Successfully Updated.')
            return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel_id + "/")
        else:
            messages.error(request, 'Property Details Are Not-Updated.')
            return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel_id + "/")

    else:

        # responseData['success'] is false then Add property Details on database
        createProprtyNode = API_URL + "/hotel/new/"
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        createProperty = requests.post(createProprtyNode,  json=jsonData, headers=headers)
        createProprtyData = createProperty.json()

        if createProprtyData['success'] == "True":
            messages.success(request, 'Property Details Are Successfully Added.')
            return redirect("../createUpdateProperty/" + hotel_chain + "/" + str(createProprtyData['data']['id']) + "/")
        else:
            messages.error(request, 'Property Details Are Not-Added.')
            return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel_id + "/")


# Save Property Profile Details
def savePropertyProfileDetails(request):
    form = request.POST

    hotel = form.get("PropertyProfile_hotel_id")
    hotel_chain = form.get("PropertyProfile_hotel_chain_id")
    profile_id = form.get("PropertyProfile_profile_id")

    jsonData = {
        "property_segment": form.get("property_segment"),
        "location_map_url": form.get("location_map_url"),
        "latitude": form.get("latitude"),
        "longitude": form.get("longitude"),
        "property_legal_name": form.get("property_legal_name"),
        "location_code": form.get("location_code"),
        "hotel": hotel
    }

    propertyProfileNode = API_URL + "/hotel/detail/view/"+str(hotel)
    headers = {'Content-Type': 'application/json',
               'Authorization': 'Token ' + request.session['AuthToken']}
    propertyProfile = requests.get(propertyProfileNode,  json=None, headers=headers)
    propertyProfileResponseData = propertyProfile.json()

    if propertyProfileResponseData['success'] == "True":

        # responseData['success'] is True then Update Property Profile details on database
        updatePropertyProfileNode = API_URL + "/hotel/detail/update/"+str(profile_id)
        headers = {'Content-Type': 'application/json',
                   'Authorization': 'Token ' + request.session['AuthToken']}
        updatePropertyProfile = requests.put(updatePropertyProfileNode,  json=jsonData, headers=headers)
        updatePropertyProfileResponseData = updatePropertyProfile.json()

        if updatePropertyProfileResponseData['success'] == "True":
            messages.success(request, 'Property Profile Details Are Successfully Added.')
            return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")
        else:
            messages.error(request, 'Property Profile Details Are Not-Added.')
            return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")

    else:

        # responseData['success'] is False then Add Property Profile details on database
        createPropertyProfileNode = API_URL + "/hotel/detail/new/"
        headers = {'Content-Type': 'application/json',
                   'Authorization': 'Token ' + request.session['AuthToken']}
        createPropertyProfile = requests.post(createPropertyProfileNode,  json=jsonData, headers=headers)
        createPropertyProfileResponseData = createPropertyProfile.json()

        if createPropertyProfileResponseData['success'] == "True":
            return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")
        else:
            return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")


# Save Property Service Details
def savePropertyServiceDetails(request):

    form = request.POST

    hotel = form.get("propertyService_hotel_id")
    hotel_chain = form.get("propertyService_hotel_chain_id")

    jsonData = {
        "service_name": form.get("propertyService_name"),
        "service_description": form.get("propertyService_description"),
        "service_cost": form.get("propertyService_cost"),
        "hotel": hotel
    }

    addServiceNode = API_URL + "/hotel/services/add"
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    addService = requests.post(addServiceNode,  json=jsonData, headers=headers)
    addServiceResponseData = addService.json()

    if addServiceResponseData['success'] == "True":
        messages.success(request, 'Property Service Details Are Successfully Added.')
        return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")
    else:
        messages.error(request, 'Property Service Details Are Not-Added.')
        return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")


# Delete Service By Service Id
def deleteServiceByID(request):
    form = request.POST

    hotel_chain_id = form.get('deleteService_hotel_chain_id')
    hotel_id = form.get('deleteService_hotel_id')
    service_id = form.get('deleteServiceId')

    deleteServiceNode = API_URL + "/hotel/services/delete/"+str(service_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    deleteService = requests.delete(deleteServiceNode, json = None, headers = headers)
    deleteServiceResponseData = deleteService.json()

    if deleteServiceResponseData['success'] == "True":
        messages.success(request, 'Service Details Are Successfully Deleted.')
        return redirect("../createUpdateProperty/" + hotel_chain_id + "/" + hotel_id + "/")
    else:
        messages.error(request, "Service Details Are Not-Deleted.")
        return redirect("../createUpdateProperty/" + hotel_chain_id + "/" + hotel_id + "/")


# Update Property Service Details
def updatePropertyServiceDetails(request):

    form = request.POST

    hotel = form.get("editService_hotel_id")
    hotel_chain = form.get("editService_hotel_chain_id")
    service_id = form.get("editService_id")

    jsonData = {
        "service_name": form.get("editService_name"),
        "service_description": form.get("editService_description"),
        "service_cost": form.get("editService_cost")
    }

    updateServiceNode = API_URL + "/hotel/services/update/" + str(service_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    addService = requests.put(updateServiceNode,  json=jsonData, headers=headers)
    updateServiceResponseData = addService.json()

    if updateServiceResponseData['success'] == "True":
        messages.success(request, 'Property Service Details Are Successfully Updated.')
        return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")
    else:
        messages.error(request, 'Property Service Details Are Not-Updated.')
        return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")


# Property Amenities Render page
def propertyAmenities(request):
    hotelChainDetails = getAllPropertyChainDetails(request)
    amenitiesList = showPropertyAllAmenities(request)
    return render(request, "property/propertyAmenities.html", {"chainData" : hotelChainDetails, "amenitiesData" : amenitiesList})


# Save Property Amenities
def SavePropertyAmenities(request):

    form = request.POST

    hotel = form.get("property_amenities_hotel_id")
    amenities_id = form.get("final_amenities_id")
    amenities_id=amenities_id.split(",")
    
    #for val in amenities_id:
    for i in range(0, len(amenities_id)):
        amenities_id[i] = int(amenities_id[i])

    jsonData = {
         "hotel_amenities":amenities_id,
    }

    updateNode = API_URL + "/hotel/update/" + str(hotel)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    update = requests.put(updateNode,  json=jsonData, headers=headers)
    updateResponse = update.json()

    if updateResponse['success'] == "True":
        messages.success(request, 'Property Amenities Details Are Successfully Updated.')
        return redirect("propertyAmenities")
    else:
        messages.error(request, 'Property Amenities Details Are Not-Updated.')
        return redirect("propertyAmenities")


# save Property Terms & Conditions
def savePropertyTerms(request):
    form = request.POST

    hotel = form.get("terms_hotel_id")
    hotel_chain = form.get("terms_hotel_chain")

    jsonData = {
        "terms_conditions_details" : form.get("terms_details"),
        "hotels": hotel
    }

    addTermNode = API_URL + "/hotel_terms_condition/add/"
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    addTerms = requests.post(addTermNode,  json=jsonData, headers=headers)
    addTermResponse = addTerms.json()

    if addTermResponse['success'] == "True":
        messages.success(request, 'Property Term & Conditions Are Successfully Added.')
        return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")
    else:
        messages.error(request, "Property Term & Conditions is Not-Added!")
        return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")

    
# Delete RoomCategory Terms & Conditions
def deletePropertyTermsByID(request):
    form = request.POST

    hotel = form.get('deleteTerm_hotel_id')
    hotel_chain = form.get('deleteTerm_hotel_chain')
    id = form.get('deleteTermId')

    deletetermNode = API_URL + "/hotel_terms_condition/delete/"+str(id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    deleteterm = requests.delete(deletetermNode, json = None, headers = headers)
    deletetermResponseData = deleteterm.json()

    if deletetermResponseData['success'] == "True":
        messages.success(request, 'Terms & Condition Are Successfully Deleted.')
        return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")
    else:
        messages.error(request, "Terms & Condition Are Not-Deleted.")
        return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")


# Update Property Service Details
def updatePropertyTermDetails(request):

    form = request.POST

    hotel = form.get("editTerm_hotel_id")
    hotel_chain = form.get("editTerm_hotel_chain")
    id = form.get('editTerm_id')

    jsonData = {
        "terms_conditions_details": form.get('edit_term_details')
    }

    updateTermNode = API_URL + "/hotel_terms_condition/update/"+str(id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    updateTerm = requests.put(updateTermNode,  json=jsonData, headers=headers)
    updateTermResponseData = updateTerm.json()

    print(updateTermResponseData)

    if updateTermResponseData['success'] == "True":
        messages.success(request, 'Term & Conditions Are Successfully Updated.')
        return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")
    else:
        messages.error(request, 'Term & Conditions Are Not-Updated.')
        return redirect("../createUpdateProperty/" + hotel_chain + "/" + hotel + "/")


# Get property Details By property Chain ID Function
def getAllPropertyDetailsUsingPropertyChainID(request, pk):
    propertyData = []
    propertyNode = API_URL + "/hotel/viewall/"+str(pk)
    propertyHeaders = {'Content-Type': 'application/json',
                       'Authorization': 'Token ' + request.session['AuthToken']}
    propertyR = requests.get(propertyNode,  json=None, headers=propertyHeaders)
    propertyResponseData = propertyR.json()

    if propertyResponseData['success'] == "True":
        propertyData = propertyResponseData['data']
    else:
        propertyData = propertyResponseData['data']

    return propertyData


# Get Perticular property Details By property ID Function
def getPropertyDetailsById(request, pk):
    propertynode = API_URL + "/hotel/viewsingle/"+str(pk)
    headers = {'Content-Type': 'application/json',
               'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(propertynode,  json=None, headers=headers)
    propertyResponseData = r.json()
    if propertyResponseData['success'] == "True":
        propertyData = propertyResponseData['data']
    else:
        propertyData = propertyResponseData['data']

    return propertyData


# Get property Profile Details By property ID
def getPropertyProfileDetailsById(request, pk):
    propertyProfileNode = API_URL + "/hotel/detail/view/"+str(pk)
    headers = {'Content-Type': 'application/json',
               'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(propertyProfileNode,  json=None, headers=headers)
    propertyProfileResponseData = r.json()
    if propertyProfileResponseData['success'] == "True":
        propertyProfileData = propertyProfileResponseData['data']
    else:
        propertyProfileData = propertyProfileResponseData['data']

    return propertyProfileData


# Get Hotel Chain All Hotels Id & Hotel Name using Hotel Chain ID
def PropertyByChainId(request):
    data = {}
    array = []
    if request.method == 'GET':
        chainID = request.GET.get('chainID')
        Hotelnode = API_URL + "/hotel/viewall/"+str(chainID)
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        r = requests.get(Hotelnode,  json=None, headers=headers)
        hotelResponseData = r.json()
        if hotelResponseData['success'] == "True":
            hotelData = hotelResponseData['data']
            for hotelDetails in hotelData:
                hotdata = {
                            'hotel_id': hotelDetails['id'],
                            'hotel_name': hotelDetails['hotel_name']
                            }
                array.append(hotdata)
                data['details'] = array
        else:
            data['details'] = hotelResponseData['data']
    else:
        data['details'] = 'Property Chain ID is not exists.'

    return JsonResponse(data)


def getPropertyDetailsByHotelID(request):
    data = {}
    if request.method == 'GET':
        hotel_id = request.GET.get('hotel_id')

        propertynode = API_URL + "/hotel/viewsingle/"+str(hotel_id)
        headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
        r = requests.get(propertynode,  json=None, headers=headers)
        propertyResponseData = r.json()

        if propertyResponseData['success'] == "True":
            returnData = propertyResponseData['data']
        else:
            returnData = propertyResponseData['data']

        data['details'] = returnData
    else:
        data['details'] = 'Hotel ID is not exists.'

    return JsonResponse(data)


def getPropertyProfileDetailsByHotelID(request):
    data = {}
    if request.method == 'GET':
        hotel_id = request.GET.get('hotel_id')

        propertyProfileNode = API_URL + "/hotel/detail/view/"+str(hotel_id)
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        r = requests.get(propertyProfileNode,  json=None, headers=headers)
        propertyProfileResponseData = r.json()

        if propertyProfileResponseData['success'] == "True":
            returnData = propertyProfileResponseData['data']
        else:
            returnData = propertyProfileResponseData['data']

        data['details'] = returnData
    else:
        data['details'] = 'Hotel ID is not exists.'

    return JsonResponse(data)


# Get property All Services Details By property ID
def getPropertyAllServicesById(request, ht):
    allServicesNode = API_URL + "/hotel/services/viewall/"+str(ht)
    headers = {'Content-Type': 'application/json',
               'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(allServicesNode,  json=None, headers=headers)
    allServicesResponseData = r.json()
    if allServicesResponseData['success'] == "True":
        allServicesData = allServicesResponseData['data']
    else:
        allServicesData = allServicesResponseData['data']

    return allServicesData


# Get Property service details by Service ID
def getServiceDetailsByServiceID(request):
    data = {}
    if request.method == 'GET':
        service_id = request.GET.get('service_id')

        node = API_URL + "/hotel/services/viewsingle/"+str(service_id)
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        r = requests.get(node,  json = None, headers = headers)
        responseData = r.json()

        if responseData['success'] == "True":
            returnData = responseData['data']
        else:
            returnData = responseData['data']

        data['details'] = returnData
    else:
        data['details'] = 'Service ID is not exists.'

    return JsonResponse(data)


# Show All Property Related Amenities List
def showPropertyAllAmenities(request):
    
    node = API_URL + "/amenities/viewall"
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(node,  json = None, headers = headers)
    responseData = r.json()

    if responseData['success'] == "True":
        returnData = responseData['data']
    else:
        returnData = responseData['data']

    return returnData
    

# Get Property All Terms & Conditions Details By Property Id
def getAllTermsConditionsByPropertyID(request, ht):
    terms = API_URL + "/hotel_terms_condition/all/"+str(ht)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(terms,  json=None, headers=headers)
    termsDetails = r.json()

    if termsDetails['success'] == "True":
        termsData = termsDetails['data']
    else:
        termsData = termsDetails['data']

    return termsData


# Get Property All Terms & Conditions term ID
def getPropertyTermDetailsByID(request):
    data = {}
    if request.method == 'GET':
        term_id = request.GET.get('term_id')

        node = API_URL + "/hotel_terms_condition/single/"+str(term_id)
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