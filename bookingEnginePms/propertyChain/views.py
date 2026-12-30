from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.forms.utils import ErrorList
from django.http import HttpResponse, JsonResponse
from requests.models import codes
from authentication.forms import PropertyChainForm

from authentication.views import refreshToken
from django.contrib import messages

import requests
import json
from django.conf import settings
API_URL = settings.APIURL
#API_URL = "http://127.0.0.1:8000/api"

# All Hotel Chain Details Render Page
def chain_details(request):
    success = False
    msg = getAllPropertyChainDetails(request)
    return render(request, "propertyChain/propertyChain.html", {"data": msg, "success": success})

# Create & Update Property Chain Render Page
def createPropertyChain(request, pk):
    msg = None
    success = None
    return render(request, "propertyChain/createUpdatePropertyChain.html", {"ChainID": pk, "success": success})


#Save Property Chain Details
def savePropertyChain(request):

    form = request.POST
    hotel_chain_id = form.get('hotel_chain_id')

    jsonData = {
        "hotel_chain_name": form.get("hotel_chain_name"),
        "hotel_chain_contact_number": form.get("hotel_chain_contact_number"),
        "hotel_chain_email_address": form.get("hotel_chain_email_address"),
        "hotel_chain_website": form.get("hotel_chain_website"),
        "address_line1": form.get("address_line1"),
        "address_line2": form.get("address_line2"),
        "city": form.get("city"),
        "state": form.get("state"),
        "country": form.get("country"),
        "zipcode": form.get("zipcode")
    }

    node = API_URL + "/hotelchain/viewsingle/"+str(hotel_chain_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(node,  json=None, headers=headers)
    responseData = r.json()

    if responseData['success'] == "True":

        # responseData['success'] is True the Update Property Chain details on database
        updateChainNode = API_URL + "/hotelchain/update/"+str(hotel_chain_id)
        updateChainHeaders = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
        updateChainRes = requests.put(updateChainNode,  json = jsonData, headers = updateChainHeaders)

        if updateChainRes.status_code == 200:
            updateChainData = updateChainRes.json()
            messages.success(request, 'Property Chain Details Are Successfully Updated.')
            return redirect("../createUpdatePropertyChain/" + hotel_chain_id)
        else:
            messages.error(request, 'Property Chain Details Are-Updated.')
            return redirect("../createUpdatePropertyChain/" + hotel_chain_id)

    else:

        # responseData['success'] is false then Add property chain Details on database
        addChainNode = API_URL + "/hotelchain/new/"
        addChainheaders = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
        addChainRes = requests.post(addChainNode,  json = jsonData, headers = addChainheaders)

        if addChainRes.status_code == 200:
            addChainData = addChainRes.json()
            messages.success(request, 'Property Chain Details Are Successfully Added.')
            return redirect("../createUpdatePropertyChain/" + str(addChainData['data']['id']))
        else:
            messages.error(request, 'Property Chain Details Are Not-Added.')
            return redirect("../createUpdatePropertyChain/" + hotel_chain_id)

    # return redirect("../createUpdatePropertyChain/" + hotel_chain_id)



# Single Hotel Chain Details Render Page
def propertyChainDetailsByID(request, pk):
    chainData = {}
    success = False
    chainData = getPropertyChainDetailsById(request, pk)
    return render(request, "propertyChain/update_chain_details.html", {"context": chainData, "success": success})


# Get All Hotel Chain Details Function
def getAllPropertyChainDetails(request):

    PropertyChainDetails = []

    node = API_URL + "/hotelchain/viewall"
    headers = {'Content-Type': 'application/json',
               'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(node,  json=None, headers=headers)
    responseData = r.json()

    if responseData['success'] == "True":
        PropertyChainDetails = responseData['data']
    else:
        PropertyChainDetails = responseData['data']

    return PropertyChainDetails



# Get Hotel Chain Details By Hotel Chain ID Function
def getPropertyChainDetailsById(request, pk):

    node = API_URL + "/hotelchain/viewsingle/"+str(pk)
    headers = {'Content-Type': 'application/json',
               'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(node,  json=None, headers=headers)
    responseData = r.json()

    if responseData['success'] == "True":
        chainData = responseData['data']
    else:
        chainData = responseData['data']

    return chainData



# Get Hotel Chain ID & Name Function
def getPropertyChainID(request):
    array = []
    node = API_URL + "/hotelchain/viewall"
    headers = {'Content-Type': 'application/json',
               'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(node,  json=None, headers=headers)
    responseData = r.json()
    if responseData['success'] == "True":
        retData = responseData['data']
        for chainData in retData:
            data = {'chain_id': chainData['id'],
                    'chain_name': chainData['hotel_chain_name']}
            array.append(data)
        returnData = array
    else:
        returnData = responseData['data']

    return returnData



# Get Hotel Chain Details by Id Function (json response)
def getPropertyChainDataByChainID(request):
    data = {}
    if request.method == 'GET':

        chain_id = request.GET.get('chain_id')

        node = API_URL + "/hotelchain/viewsingle/"+str(chain_id)
        headers = {'Content-Type': 'application/json',
                'Authorization': 'Token ' + request.session['AuthToken']}
        r = requests.get(node,  json=None, headers=headers)
        responseData = r.json()

        if responseData['success'] == "True":
            returnData = responseData['data']
        else:
            returnData = responseData['data']

        data['details'] = returnData
    else:
        data['details'] = 'Hotel ID is not exists.'

    return JsonResponse(data)