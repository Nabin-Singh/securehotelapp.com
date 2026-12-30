import requests
from propertyChain.views import getAllPropertyChainDetails
from property.views import getAllPropertyDetailsUsingPropertyChainID
from django.contrib import messages
from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
# Create your views here.

from django.conf import settings
API_URL=settings.APIURL
#API_URL = "http://127.0.0.1:8000/api"

def amenitiesSettingsPropertyChainDetails(request):
    chainDetails = getAllPropertyChainDetails(request)
    return render(request,"amenitiesSetting/propertyChain.html",{"data": chainDetails})

def amenitiesSettingsPropertyDetails(request,pk):
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    return render(request,"amenitiesSetting/propertyDetails.html",{"hotelData": propertyData,"ChainId": pk})

def amenitiesSetting(request,pk):
    hotel_id = pk
    get_amenities = getAllAmenitiesSetting(request)
    return render(request,"amenitiesSetting/amenities_setting.html",{"get_amenities":get_amenities,"hotel_id":hotel_id})

def getAllAmenitiesSetting(request):
    node = API_URL + "/amenities/viewall"
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    amenities_request = requests.get(node, json=None, headers=headers)
    responseData = amenities_request.json()
    if responseData['success'] == "True":
        amenities_setting = responseData['data']
    else:
        amenities_setting = responseData['data']
    return amenities_setting

def addAmenitiesSetting(request):
    hotel_id = request.POST.get('hotel_id')
    jsonData = {"amenities_name":request.POST.get('amenities_name'),
                "amenities_type":request.POST.get('amenities_type')
                }
    amenities_node = API_URL + "/amenities/add"
    amenities_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    amenities_headers_details = requests.post(amenities_node, json=jsonData, headers=amenities_headers)
    responseData = amenities_headers_details.json()

    if responseData['success'] == "True":
        messages.success(request, 'Amenities Setting Are Successfully Added.')
        return redirect("../amenitiesSetting/" + str(hotel_id))
    else:
        messages.error(request, 'Amenities Setting Are Not-Added.')
        return redirect("../amenitiesSetting/" + str(hotel_id))

def updateAmenitiesSetting(request):
    hotel_id = request.POST.get('update_hotel_id')
    amenities_id = request.POST.get('update_amenities_id')
    jsonData = {
        "amenities_name": request.POST.get('update_amenities_name'),
        "amenities_type": request.POST.get('update_amenities_type'),
    }

    updateAmenitiesNode = API_URL + "/amenities/update/" + str(amenities_id)
    updateAmenitiesHeaders = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    updateAmenities = requests.put(updateAmenitiesNode, json=jsonData, headers=updateAmenitiesHeaders)
    responseData = updateAmenities.json()

    if responseData['success'] == "True":
        messages.success(request, 'Amenities Settings Are Successfully Updated.')
        return redirect("../amenitiesSetting/" + hotel_id)
    else:
        messages.error(request, 'Amenities Settings Are Not-Updated.')
        return redirect("../amenitiesSetting/" + hotel_id)

def getSingleAmenitiesByAmenitiesID(request):
    data = {}
    if request.method == 'POST':
        amenities_id = request.POST.get('amenities_id')
        node = API_URL + "/amenities/viewsingle/" + str(amenities_id)
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        r = requests.get(node, json=None, headers=headers)
        responseData = r.json()

        if responseData['success'] == "True":
            returnData = responseData['data']
        else:
            returnData = responseData['data']

        data['details'] = returnData
    else:
        data['details'] = 'ID is not exists.'

    return JsonResponse(data)

def deleteAmenitiesById(request):
    amenities_id = request.POST.get('del_amenities_id')
    hotels_id = request.POST.get('del_hotel_id')

    node = API_URL + "/amenities/delete/" + str(amenities_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.delete(node, json=None, headers=headers)
    responseData = r.json()

    if responseData['success'] == "True":
        messages.success(request, 'Amenities Settings Are Successfully Deleted.')
        return redirect("../amenitiesSetting/" + hotels_id)
    else:
        messages.error(request, "Amenities Settings Are Not-Deleted.")
        return redirect("../amenitiesSetting/" + hotels_id)