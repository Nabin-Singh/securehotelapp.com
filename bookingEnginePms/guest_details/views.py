from django.shortcuts import render
from propertyChain.views import getAllPropertyChainDetails
from property.views import getAllPropertyDetailsUsingPropertyChainID
import requests
from django.contrib import messages
from django.shortcuts import render, redirect
from django.http import JsonResponse
import datetime
# Create your views here.
from django.conf import settings
API_URL=settings.APIURL
#API_URL = "http://127.0.0.1:8000/api"

def guestDetailsPropertyChainDetails(request):
    chainDetails = getAllPropertyChainDetails(request)
    return render(request,"guestDetails/propertyChain.html",{"data": chainDetails})

def guestDetailsPropertyDetails(request,pk):
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    return render(request,"guestDetails/propertyDetails.html",{"hotelData": propertyData,"ChainId": pk})

def guestDetails(request,pk):
    hotel_id = pk
    get_all_guest = getAllGuest(request,pk)
    len_success_start_date = str(request.POST.get('date_from'))
    if len(len_success_start_date) > 4:
        guest_detail_start_date = str(request.POST.get('date_from'))
        guest_detail_end_date = str(request.POST.get('date_to'))
    else:
        today = datetime.date.today()
        tomorrow = today + datetime.timedelta(days=1)
        guest_detail_start_date = str(today)
        guest_detail_end_date = str(tomorrow)
    return render(request,"guestDetails/guest.html",{"get_all_guest":get_all_guest,"guest_detail_start_date":guest_detail_start_date,"guest_detail_end_date":guest_detail_end_date,"hotel_id":hotel_id})

def getAllGuest(request,pk):
    len_start_date = str(request.POST.get('date_from'))
    if len(len_start_date) > 4:
        start_date = str(request.POST.get('date_from'))
        end_date = str(request.POST.get('date_to'))
    else:
        today = datetime.date.today()
        tomorrow = today + datetime.timedelta(days=1)
        start_date = str(today)
        end_date = str(tomorrow)

    node = API_URL + "/guests/getAllDateWise/" + str(pk) + "?" + "start_date=" + start_date + "&" + "end_date=" + end_date
    headers = {'Content-Type': 'application/json', 'Authentication': 'Token' + request.session['AuthToken']}
    requestData = requests.get(node,json=None,headers=headers)
    responseData = requestData.json()
    if responseData['success'] == 'True':
        get_all_guest = responseData['data']
    else:
        get_all_guest = responseData['data']
    return get_all_guest

def updateGuestDetails(request):
    hotel_id = request.POST.get('update_hotel_id')
    guest_id = request.POST.get('update_guest_id')

    jsonData = {
        "guest_first_name": request.POST.get('update_guest_first_name'),
        "guest_last_name": request.POST.get('update_guest_last_name'),
        "guest_contact_number": request.POST.get('update_guest_contact_number'),
        "guest_email_address": request.POST.get('update_guest_email_address'),
        "guest_special_requests": request.POST.get('update_guest_special_requests'),
        "guest_booking_date": request.POST.get('update_guest_booking_date'),
        "guest_checkout_date": request.POST.get('update_guest_checkout_date'),
        "hotel_id": hotel_id
    }

    Node = API_URL + "/guests/update/" + str(guest_id)
    headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    requestData = requests.put(Node, json=jsonData, headers=headers)
    responseData = requestData.json()

    if responseData['success'] == "True":
        messages.success(request, 'Guest Details Are Successfully Updated.')
        return redirect("../guest_details/guestDetails/"+str(hotel_id))
    else:
        messages.error(request, 'Guest Details Are Not-Updated.')
        return redirect("../guest_details/guestDetails/"+str(hotel_id))

def getSingleGuestDetailsByGuestID(request):
    data = {}
    if request.method == 'POST':
        guest_id = request.POST.get('guest_id')
        hotels_id = request.POST.get('hotels_id')
        node = API_URL + "/guests/single/" + str(guest_id)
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

def deleteGuestById(request):
    guest_id = request.POST.get('del_guest_id')
    hotels_id = request.POST.get('del_hotel_id')

    booking_node = API_URL + "/bookings/deleteBookingGuest/" + str(guest_id)
    booking_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    booking_r = requests.delete(booking_node, json=None, headers=booking_headers)
    booking_responseData = booking_r.json()

    payment_node = API_URL + "/payment/delete/" + str(guest_id)
    payment_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    payment_request = requests.delete(payment_node, json=None, headers=payment_headers)
    payment_response = payment_request.json()

    node = API_URL + "/guests/delete/" + str(guest_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.delete(node, json=None, headers=headers)
    responseData = r.json()

    if responseData['success'] == "True":
        messages.success(request, 'Guest Details Are Successfully Deleted.')
        return redirect("../guest_details/guestDetails/"+str(hotels_id))
    else:
        messages.error(request, "Guest Details Are Not-Deleted.")
        return redirect("../guest_details/guestDetails/"+str(hotels_id))

def addGuestDetails(request):
    hotels_id = request.POST.get('add_hotel_id')
    jsonData = {
        "guest_first_name":request.POST.get('add_guest_first_name'),
        "guest_last_name":request.POST.get('add_guest_last_name'),
        "guest_contact_number":request.POST.get('add_guest_contact_number'),
        "guest_email_address":request.POST.get('add_guest_email_address'),
        "guest_special_requests":request.POST.get('add_guest_special_requests'),
        "guest_booking_date":request.POST.get('add_guest_booking_date'),
        "guest_checkout_date":request.POST.get('add_guest_checkout_date'),
        "hotel_id":hotels_id
    }
    node = API_URL + "/guests/add"
    headers = {"Content-Type": 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    requestData = requests.post(node,json=jsonData,headers=headers)
    responseData = requestData.json()
    if responseData['success'] == 'True':
        messages.success(request, 'Guest Details Are Successfully Added.')
        return redirect("../guest_details/guestDetails/"+str(hotels_id))
    else:
        messages.error(request,'Guest Details Are Not-Added.')
        return redirect("../guest_details/guestDetails/"+str(hotels_id))