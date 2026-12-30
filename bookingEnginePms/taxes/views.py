import requests
from django.http import HttpResponse
from django.shortcuts import render
from propertyChain.views import getAllPropertyChainDetails
from property.views import getAllPropertyDetailsUsingPropertyChainID
from django.contrib import messages
from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
# Create your views here.

from django.conf import settings
API_URL=settings.APIURL
#API_URL = "http://127.0.0.1:8000/api"

def taxPropertyChainDetails(request):
    chainDetails = getAllPropertyChainDetails(request)
    return render(request,"taxes/propertyChain.html",{"data": chainDetails})

def taxPropertyDetails(request,pk):
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    return render(request,"taxes/propertyDetails.html",{"hotelData": propertyData,"ChainId": pk})

def taxPlan(request,pk):
    hotel_id = pk
    getTaxPlan = getAlltaxesPlan(request,pk)
    return render(request,"taxes/taxesPlan.html",{"getTaxPlan":getTaxPlan,"hotel_id":hotel_id})

def getAlltaxesPlan(request,pk):
    taxNode = API_URL + "/taxes/getAll/" + str(pk)
    rateheaders = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    rate = requests.get(taxNode, json=None, headers=rateheaders)
    responseData = rate.json()
    if responseData['success'] == "True":
        ratePlans = responseData['data']
    else:
        ratePlans = responseData['data']
    return ratePlans

def addTaxDetails(request):
    hotel_id = request.POST.get('hotel_id')
    jsonData = {"taxes":request.POST.get('taxes'),"taxes_name":request.POST.get('taxes_name'),"hotels":hotel_id}
    taxesNode = API_URL + "/taxes/add"
    taxesHeaders = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    taxesDetails = requests.post(taxesNode, json=jsonData, headers=taxesHeaders)
    responseData = taxesDetails.json()

    if responseData['success'] == "True":
        messages.success(request, 'Taxes Details Are Successfully Added.')
        return redirect("../taxPlan/" + str(hotel_id))
    else:
        messages.error(request, 'Taxes Details Are Not-Added.')
        return redirect("../taxPlan/" + str(hotel_id))

def updateTaxDetails(request):
    hotel_id = request.POST.get('update_hotel_id')
    tax_id = request.POST.get('update_tax_id')

    jsonData = {
        "taxes": request.POST.get('update_taxes'),
        "taxes_name": request.POST.get('update_taxes_name'),
        "hotels": request.POST.get('update_hotel_id')
    }

    updateTaxNode = API_URL + "/taxes/update/" + str(tax_id)
    updateTaxheaders = {'Content-Type': 'application/json',
                                'Authorization': 'Token ' + request.session['AuthToken']}
    updatetax = requests.put(updateTaxNode, json=jsonData, headers=updateTaxheaders)
    responseData = updatetax.json()

    if responseData['success'] == "True":
        messages.success(request, 'Tax Details Are Successfully Updated.')
        return redirect("../taxPlan/" + hotel_id)
    else:
        messages.error(request, 'Tax Details Are Not-Updated.')
        return redirect("../taxPlan/" + hotel_id)


def getSingleTaxDetailsByTaxID(request):
    data = {}
    if request.method == 'POST':
        tax_id = request.POST.get('tax_id')
        hotels_id = request.POST.get('hotels_id')

        node = API_URL + "/taxes/getSingle/" + str(tax_id)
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

def deleteTaxById(request):
    tax_id = request.POST.get('del_tax_id')
    hotels_id = request.POST.get('del_hotel_id')

    node = API_URL + "/taxes/delete/" + str(tax_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.delete(node, json=None, headers=headers)
    responseData = r.json()

    if responseData['success'] == "True":
        messages.success(request, 'Tax Details Are Successfully Deleted.')
        return redirect("../taxPlan/" + hotels_id)
    else:
        messages.error(request, "Tax Details Are Not-Deleted.")
        return redirect("../taxPlan/" + hotels_id)