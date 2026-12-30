# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""
# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages
import requests
import datetime
from propertyChain.views import getAllPropertyChainDetails
from property.views import getAllPropertyDetailsUsingPropertyChainID

#API_URL = "http://127.0.0.1:8000/api"
from django.conf import settings
API_URL=settings.APIURL

def dashboard(request):
    bookingsConform = getSearchWiseDataPaymentSuccess(request)
    payment_failures = paymentFailure(request)
    len_success_start_date = str(request.POST.get('date_from'))
    if len(len_success_start_date) > 4:
        success_start_date = str(request.POST.get('date_from'))
        success_end_date = str(request.POST.get('date_to'))
    else:
        today = datetime.date.today()
        tomorrow = today + datetime.timedelta(days=1)
        success_start_date = str(today)
        success_end_date = str(tomorrow)

    len_failure_start_date = str(request.POST.get('payment_failure_date_from'))
    if len(len_failure_start_date) > 4:
        failure_start_date = str(request.POST.get('payment_failure_date_from'))
        failure_end_date = str(request.POST.get('payment_failure_date_to'))
    else:
        today = datetime.date.today()
        tomorrow = today + datetime.timedelta(days=1)
        failure_start_date = str(today)
        failure_end_date = str(tomorrow)
    totalNumberOfBookingConform = len(bookingsConform)
    payments_success_listView = []
    for booking_conform in bookingsConform:
        id = booking_conform['id']
        guest_first_name = booking_conform['guest_first_name']
        guest_last_name = booking_conform['guest_last_name']
        guest_contact_number = booking_conform['guest_contact_number']
        guest_email_address = booking_conform['guest_email_address']
        payments = booking_conform['payments']
        amount = payments[0]['amount']
        total_room = payments[0]['total_room']
        room_number_listView = []
        room_categories_listView = []
        total_adults = 0
        total_children = 0
        total_infants = 0
        for i in range(0,len(booking_conform['bookings'])):
            booking = booking_conform['bookings'][i]
            room_number = booking['room_number']
            adults = booking['adults']
            children = booking['children']
            infants = booking['infants']

            room_categories = booking['room_categories']

            room_number_listView.append(room_number)
            room_categories_listView.append(room_categories)
            total_adults = total_adults + int(adults)
            total_children = total_children + int(children)
            total_infants = total_infants + int(infants)
        property_name = booking_conform['bookings'][0]['property_name']
        meal_plan = booking_conform['bookings'][0]['meal_plan']
        duration_of_stay = booking_conform['bookings'][0]['duration_of_stay']
        check_in_date = booking_conform['bookings'][0]['check_in_date']
        check_out_date = booking_conform['bookings'][0]['check_out_date']
        check_in_time = booking_conform['bookings'][0]['check_in_time']
        check_out_time = booking_conform['bookings'][0]['check_out_time']

        payments_success = {
            "id":id,
            "guest_first_name":guest_first_name,
            "guest_last_name":guest_last_name,
            "guest_contact_number":guest_contact_number,
            "guest_email_address":guest_email_address,
            "amount":amount,
            "total_room":total_room,
            "room_number_listView":room_number_listView,
            "total_adults":total_adults,
            "total_children":total_children,
            "total_infants":total_infants,
            "duration_of_stay":duration_of_stay,
            "check_in_date":check_in_date,
            "check_out_date":check_out_date,
            "check_in_time":check_in_time,
            "check_out_time":check_out_time,
            "property_name":property_name,
            "room_categories_listView":room_categories_listView,
            "meal_plan":meal_plan,
        }
        payments_success_listView.append(payments_success)
    return render(request, "dashboard/dashboard.html",{"payments_success":payments_success_listView,"totalNumberOfBookingConform":totalNumberOfBookingConform,"payment_failures":payment_failures,"success_start_date":success_start_date,"success_end_date":success_end_date,"failure_start_date":failure_start_date,"failure_end_date":failure_end_date})

def paymentFailure(request):
    bookingFail = getSearchWiseDataPaymentFailure(request)
    print("bookingFailfffffff",len(bookingFail))
    totalNumberOfBookingFailure = len(bookingFail)
    payments_failures_listView = []
    for booking_failure in bookingFail:
        id = booking_failure['id']
        guest_first_name = booking_failure['guest_first_name']
        guest_last_name = booking_failure['guest_last_name']
        guest_contact_number = booking_failure['guest_contact_number']
        guest_email_address = booking_failure['guest_email_address']
        payments = booking_failure['payments']
        amount = payments[0]['amount']
        total_room = payments[0]['total_room']
        room_number_listView = []
        room_categories_listView = []
        total_adults = 0
        total_children = 0
        total_infants = 0
        for i in range(0, len(booking_failure['bookings'])):
            booking = booking_failure['bookings'][i]
            #print("booking",booking)
            room_number = booking['room_number']
            adults = booking['adults']
            children = booking['children']
            infants = booking['infants']

            room_categories = booking['room_categories']

            room_number_listView.append(room_number)
            room_categories_listView.append(room_categories)
            total_adults = total_adults + int(adults)
            total_children = total_children + int(children)
            total_infants = total_infants + int(infants)

        property_name = booking_failure['bookings'][0]['property_name']
        meal_plan = booking_failure['bookings'][0]['meal_plan']
        duration_of_stay = booking_failure['bookings'][0]['duration_of_stay']
        check_in_date = booking_failure['bookings'][0]['check_in_date']
        check_out_date = booking_failure['bookings'][0]['check_out_date']
        check_in_time = booking_failure['bookings'][0]['check_in_time']
        check_out_time = booking_failure['bookings'][0]['check_out_time']

        payments_failures = {
            "id":id,
            "guest_first_name": guest_first_name,
            "guest_last_name": guest_last_name,
            "guest_contact_number": guest_contact_number,
            "guest_email_address": guest_email_address,
            "amount": amount,
            "total_room": total_room,
            "room_number_listView": room_number_listView,
            "total_adults": total_adults,
            "total_children": total_children,
            "total_infants": total_infants,
            "duration_of_stay": duration_of_stay,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
            "check_in_time": check_in_time,
            "check_out_time": check_out_time,
            "property_name": property_name,
            "room_categories_listView": room_categories_listView,
            "meal_plan": meal_plan,
            "totalNumberOfBookingFailure": totalNumberOfBookingFailure,
        }
        payments_failures_listView.append(payments_failures)
    return payments_failures_listView

# Logged In User Profile Details render page
def userProfile(request):
    profileDetails = getUserProfileDetails(request)
    return render(request, "dashboard/user_profile.html", {"context": profileDetails})

# Create & Update User Profile Details
def create_update_user_profile(request):

    form = request.POST
    id = form.get("user_id")
    jsonData = {
        "first_name": form.get("first_name"),
        "last_name": form.get("last_name"),
        "phone_number": form.get("phone_number"),
        "age": form.get("age"),
        "gender": form.get("gender")
    }

    getProfileDetails = API_URL + "/user/profile"
    headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(getProfileDetails,  json=None, headers=headers)
    responseData = r.json()

    if responseData['success'] == "True":

        updateNode = API_URL + "/user/profile/update/"+str(id)
        headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
        updateNodeR = requests.put(updateNode,  json=jsonData, headers=headers)
        updateNodeResponseData = updateNodeR.json()

        if updateNodeResponseData['success'] == "True":
            messages.success(request, 'Your Profile Details Are Successfully Updated.')
            return redirect("../userProfile")
        else:
            messages.error(request, 'Your Profile Details Are Not-Updated.')
            return redirect("../userProfile")

    else:
        
        createNode = API_URL + "/user/profile/create"
        headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
        createNodeR = requests.post(createNode,  json=jsonData, headers=headers)
        createNodeResponseData = createNodeR.json()

        if createNodeResponseData['success'] == "True":
            messages.success(request, 'Your Profile Details Are Successfully Added.')
            return redirect("../userProfile")
        else:
            messages.error(request, 'Your Profile Details Are Not-Added.')
            return redirect("../userProfile")

# Get Logged in User Profile Details Function
def getUserProfileDetails(request):

    userProfileDetails = []
    getProfileDetails = API_URL + "/user/profile"
    headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(getProfileDetails,  json=None, headers=headers)
    responseData = r.json()

    if responseData['success'] == "True":
        userProfileDetails = responseData['data']
    else:
        userProfileDetails = responseData['data']

    return userProfileDetails

def getSearchWiseDataPaymentSuccess(request):
    chainDetails = getAllPropertyChainDetails(request)
    if len(chainDetails) > 0:
        pk = chainDetails[0]['id']
        propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
        hotel_id = propertyData[0]['id']
        len_start_date = str(request.POST.get('date_from'))
        if len(len_start_date) > 4:
            start_date = str(request.POST.get('date_from'))
            end_date = str(request.POST.get('date_to'))
        else:
            today = datetime.date.today()
            tomorrow = today + datetime.timedelta(days=1)
            start_date = str(today)
            end_date = str(tomorrow)
        node = API_URL + "/bookingDatabase/PaymentConfirmedSearchDateWise/" + "?hotel_id=" + str(
            hotel_id) + "&" + "start_date=" + start_date + "&" + "end_date=" + end_date
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        requestData = requests.get(node, json=None, headers=headers)
        responseData = requestData.json()
        if responseData['success'] == "True":
            booking_conform = responseData['data']
        else:
            booking_conform = responseData['data']
        return booking_conform
    else:
        booking_conform = []
        return booking_conform

def getSearchWiseDataPaymentFailure(request):
    chainDetails = getAllPropertyChainDetails(request)
    if len(chainDetails) > 0:
        pk = chainDetails[0]['id']
        propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
        hotel_id = propertyData[0]['id']
        len_start_date = str(request.POST.get('payment_failure_date_from'))
        if len(len_start_date) > 4:
            start_date = str(request.POST.get('payment_failure_date_from'))
            end_date = str(request.POST.get('payment_failure_date_to'))
        else:
            today = datetime.date.today()
            tomorrow = today + datetime.timedelta(days=1)
            start_date = str(today)
            end_date = str(tomorrow)
        node = API_URL + "/bookingDatabase/PaymentFailureSearchDateWise/" + "?hotel_id=" + str(
            hotel_id) + "&" + "start_date=" + start_date + "&" + "end_date=" + end_date
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        requestData = requests.get(node, json=None, headers=headers)
        responseData = requestData.json()
        if responseData['success'] == "True":
            booking_failure = responseData['data']
        else:
            booking_failure = responseData['data']
        print("booking_failure",booking_failure)
        return booking_failure
    else:
        booking_failure = []
        return booking_failure