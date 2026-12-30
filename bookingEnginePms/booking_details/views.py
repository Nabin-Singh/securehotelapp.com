import requests
from propertyChain.views import getAllPropertyChainDetails
from property.views import getAllPropertyDetailsUsingPropertyChainID
from django.http import JsonResponse
from django.contrib import messages
from django.shortcuts import render, redirect,HttpResponse
import datetime

from django.conf import settings
API_URL=settings.APIURL

#API_URL = "http://127.0.0.1:8000/api"

# Create your views here.

def bookingDetailsPropertyChainDetails(request):
    chainDetails = getAllPropertyChainDetails(request)
    return render(request,"bookingDetails/propertyChain.html",{"data": chainDetails})

def bookingDetailsPropertyDetails(request,pk):
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    return render(request,"bookingDetails/propertyDetails.html",{"hotelData": propertyData,"ChainId": pk})

def bookingDetailsBooking(request,pk):
    hotel_id = pk
    all_booking = getAllBooking(request,pk)
    len_success_start_date = str(request.POST.get('date_from'))
    if len(len_success_start_date) > 4:
        booking_database_start_date = str(request.POST.get('date_from'))
        booking_database_end_date = str(request.POST.get('date_to'))
    else:
        today = datetime.date.today()
        tomorrow = today + datetime.timedelta(days=1)
        booking_database_start_date = str(today)
        booking_database_end_date = str(tomorrow)
    return render(request,"bookingDetails/booking.html",{"all_booking":all_booking,"booking_database_start_date":booking_database_start_date,"booking_database_end_date":booking_database_end_date,"hotel_id":hotel_id})

def getAllBooking(request,pk):
    len_start_date = str(request.POST.get('date_from'))
    if len(len_start_date) > 4:
        start_date = str(request.POST.get('date_from'))
        end_date = str(request.POST.get('date_to'))
    else:
        today = datetime.date.today()
        tomorrow = today + datetime.timedelta(days=1)
        start_date = str(today)
        end_date = str(tomorrow)

    node = API_URL + "/bookings/getAllBookingDateWise/" + str(pk) + "?" + "start_date=" + start_date + "&" + "end_date=" + end_date
    headers = {'Content-Type': 'application/json', 'Authentication': 'Token ' + request.session['AuthToken']}
    requestData = requests.get(node,json=None,headers=headers)
    responseData = requestData.json()

    if responseData['success'] == 'True':
        get_all_booking = responseData['data']
    else:
        get_all_booking = responseData['data']
    return get_all_booking

def updateBookingDetails(request):
    hotel_id = request.POST.get('update_hotel_id')
    guests_id = request.POST.get('update_guest_id')
    booking_id = request.POST.get('update_booking_id')
    jsonData = {
        "booking_date": request.POST.get('booking_date'),
        "booking_email": request.POST.get('booking_email'),
        "duration_of_stay": request.POST.get('number_of_nigth'),
        "check_in_date": request.POST.get('check_in_date'),
        "check_out_date": request.POST.get('check_out_date'),
        "booking_payment_type": request.POST.get('booking_payment_type'),
        "total_rooms_booked": request.POST.get('total_rooms_booked'),
        "total_amount": request.POST.get('total_amount'),
        "adults": request.POST.get('adults'),
        "children": request.POST.get('children'),
        "infants": request.POST.get('infants'),
        "check_in_time": request.POST.get('check_in_time'),
        "check_out_time": request.POST.get('check_out_time'),
        "room_number": request.POST.get('room_number'),
        "property_name": request.POST.get('property_name'),
        "room_categories": request.POST.get('room_categories'),
        "meal_plan": request.POST.get('meal_plan'),
        "guests": guests_id,
        "hotel_id": hotel_id
    }
    Node = API_URL + "/bookings/update/" + str(booking_id)
    headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    requestData = requests.put(Node, json=jsonData, headers=headers)
    responseData = requestData.json()
    if responseData['success'] == "True":
        messages.success(request, 'Booking Details Are Successfully Updated.')
        return redirect("../bookingDetails/bookingData/"+hotel_id)
    else:
        messages.error(request, 'Booking Details Are Not-Updated.')
        return redirect("../bookingDetails/bookingData/"+hotel_id)

def getSingleBookingDetailsByBookingID(request):
    data = {}
    if request.method == 'POST':
        booking_id = request.POST.get('booking_id')
        hotels_id = request.POST.get('hotels_id')
        node = API_URL + "/bookings/getSingleBooking/" + str(booking_id)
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

def deleteBookingById(request):
    booking_id = request.POST.get('del_booking_id')
    hotels_id = request.POST.get('del_hotel_id')
    guest_id = request.POST.get('del_guest_id')
    node = API_URL + "/bookings/delete/" + str(booking_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.delete(node, json=None, headers=headers)
    responseData = r.json()

    payment_node = API_URL + "/payment/delete/" + str(guest_id)
    payment_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    payment_request = requests.delete(payment_node, json=None, headers=payment_headers)
    payment_response = payment_request.json()

    guest_node = API_URL + "/guests/delete/" + str(guest_id)
    guest_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    guest_request = requests.delete(guest_node, json=None, headers=guest_headers)
    guest_response = guest_request.json()

    if responseData['success'] == "True":
        messages.success(request, 'Booking Details Are Successfully Deleted.')
        return redirect("../bookingDetails/bookingData/"+hotels_id)
    else:
        messages.error(request, "Booking Details Are Not-Deleted.")
        return redirect("../bookingDetails/bookingData/"+hotels_id)


def addBookingDetails(request):
    hotel_id = request.GET.get('hotel_id')

    guestJsonData = {
        "guest_first_name": request.POST.get('add_guest_first_name'),
        "guest_last_name": request.POST.get('add_guest_last_name'),
        "guest_contact_number": request.POST.get('add_guest_contact_number'),
        "guest_email_address": request.POST.get('add_guest_email_address'),
        "guest_special_requests": request.POST.get('add_guest_special_requests'),
        "guest_booking_date": request.POST.get('add_check_in_date'),
        "guest_checkout_date": request.POST.get('add_check_out_date'),
        "hotel_id":hotel_id
    }

    guest_node = API_URL + "/guests/add"
    guest_headers = {"Content-Type": 'application/json', 'Authorization': 'Token' + request.session['AuthToken']}
    guest_requestData = requests.post(guest_node, json=guestJsonData, headers=guest_headers)
    guest_responseData = guest_requestData.json()
    guest_id = guest_responseData['data']['id']

    jsonData = {
        "booking_date":request.POST.get('add_booking_date'),
        "booking_email":request.POST.get('add_guest_email_address'),
        "duration_of_stay":request.POST.get('add_number_of_nigth'),
        "check_in_date":request.POST.get('add_check_in_date'),
        "check_out_date":request.POST.get('add_check_out_date'),
        "booking_payment_type":request.POST.get('add_booking_payment_type'),
        "total_rooms_booked":request.POST.get('add_total_rooms_booked'),
        "total_tax":request.POST.get('add_total_tax'),
        "taxable_amount":request.POST.get('add_taxable_amount'),
        "total_amount":request.POST.get('add_total_amount'),
        "adults":request.POST.get('add_adults'),
        "children":request.POST.get('add_children'),
        "infants":request.POST.get('add_infants'),
        "check_in_time":request.POST.get('add_check_in_time'),
        "check_out_time":request.POST.get('add_check_out_time'),
        "room_number":request.POST.get('add_room_number'),
        "property_name":request.POST.get('add_property_name'),
        "room_categories":request.POST.get('add_room_categories'),
        "meal_plan":request.POST.get('add_meal_plan'),
        "guests":guest_id,
        "hotel_id":hotel_id
    }

    node = API_URL + "/bookings/booking/"
    headers = {"Content-Type": 'application/json', 'Authorization': 'Token' + request.session['AuthToken']}
    requestData = requests.post(node,json=jsonData,headers=headers)
    responseData = requestData.json()

    payment_json_data = {
        "customer_email":request.POST.get('add_guest_email_address'),
        "amount":request.POST.get('add_total_amount'),
        "stripe_payment_intent":"pi_3JaD06SFwwUavKh51fOLQiAG",
        "has_paid":"1",
        "created_on":request.POST.get('add_check_in_date'),
        "updated_on":request.POST.get('add_check_out_date'),
        "total_room":request.POST.get('add_total_rooms_booked'),
        "guests":guest_id,
        "hotel_id":hotel_id
    }
    payment_node = API_URL + "/payment/add/"
    payment_headers = {'Content-Type': 'application/json','Authorization': 'Token' + request.session['AuthToken']}
    payment_request = requests.post(payment_node,json=payment_json_data,headers=payment_headers)
    payment_response = payment_request.json()

    if responseData['success'] == 'True':
        messages.success(request, 'Booking Details Are Successfully Added.')
        return redirect("../bookingDetails/bookingData/"+str(hotel_id))
    else:
        messages.error(request,'Booking Details Are Not-Added.')
        return redirect("../bookingDetails/bookingData/"+str(hotel_id))