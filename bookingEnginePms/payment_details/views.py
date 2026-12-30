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

def paymentDetailsPropertyChainDetails(request):
    chainDetails = getAllPropertyChainDetails(request)
    return render(request,"paymentDetails/propertyChain.html",{"data": chainDetails})

def paymentDetailsPropertyDetails(request,pk):
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    return render(request,"paymentDetails/propertyDetails.html",{"hotelData": propertyData,"ChainId": pk})

def paymentDetails(request,pk):
    hotel_id = pk
    get_all_payment = getAllPayment(request,pk)
    len_success_start_date = str(request.POST.get('date_from'))
    if len(len_success_start_date) > 4:
        payment_detail_start_date = str(request.POST.get('date_from'))
        payment_detail_end_date = str(request.POST.get('date_to'))
    else:
        today = datetime.date.today()
        tomorrow = today + datetime.timedelta(days=1)
        payment_detail_start_date = str(today)
        payment_detail_end_date = str(tomorrow)
    return render(request,"paymentDetails/payment.html",{"get_all_payment":get_all_payment,"payment_detail_start_date":payment_detail_start_date,"payment_detail_end_date":payment_detail_end_date,"hotel_id":hotel_id})

def getAllPayment(request,pk):
    len_start_date = str(request.POST.get('date_from'))
    if len(len_start_date) > 4:
        start_date = str(request.POST.get('date_from'))
        end_date = str(request.POST.get('date_to'))
    else:
        today = datetime.date.today()
        tomorrow = today + datetime.timedelta(days=1)
        start_date = str(today)
        end_date = str(tomorrow)

    node = API_URL + "/payment/getAllDateWise/" + str(pk) + "?" + "start_date=" + start_date + "&" + "end_date=" + end_date
    headers = {'Content-Type': 'application/json', 'Authentication': 'Token' + request.session['AuthToken']}
    requestData = requests.get(node, json=None, headers=headers)
    responseData = requestData.json()
    if responseData['success'] == 'True':
        get_all_payment = responseData['data']
    else:
        get_all_payment = responseData['data']
    return get_all_payment

def updatePaymentDetails(request):
    hotel_id = request.POST.get('update_hotel_id')
    payment_id = request.POST.get('update_payment_id')
    guests_id = request.POST.get('update_guests_id')
    stripe_payment_intent = request.POST.get('update_stripe_payment')

    jsonData = {
        "customer_email": request.POST.get('update_customer_email'),
        "amount": request.POST.get('update_amount'),
        "stripe_payment_intent": stripe_payment_intent,
        "has_paid": request.POST.get('update_has_paid'),
        "created_on": request.POST.get('update_created_on'),
        "updated_on": request.POST.get('update_updated_on'),
        "total_room": request.POST.get('update_total_room'),
        "guests": guests_id,
        "hotel_id": hotel_id
    }

    Node = API_URL + "/payment/update/" + str(stripe_payment_intent)
    headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    requestData = requests.put(Node, json=jsonData, headers=headers)
    responseData = requestData.json()
    if responseData['success'] == "True":
        messages.success(request, 'Payment Details Are Successfully Updated.')
        return redirect("../payment_details/paymentDetails/"+str(hotel_id))
    else:
        messages.error(request, 'Payment Details Are Not-Updated.')
        return redirect("../payment_details/paymentDetails/"+str(hotel_id))

def getSinglePaymentDetailsByPaymentID(request):
    data = {}
    if request.method == 'POST':
        payment_id = request.POST.get('payment_id')
        hotels_id = request.POST.get('hotels_id')
        stripePaymentIntent = request.POST.get('stripe_payment_intent')
        node = API_URL + "/payment/getSingle/" + str(stripePaymentIntent)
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

def deletePaymentById(request):
    payment_id = request.POST.get('del_payment_id')
    hotels_id = request.POST.get('del_hotel_id')
    guest_id = request.POST.get('del_guest_id')

    node = API_URL + "/payment/delete/" + str(payment_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.delete(node, json=None, headers=headers)
    responseData = r.json()

    booking_node = API_URL + "/bookings/deleteBookingGuest/" + str(guest_id)
    booking_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    booking_r = requests.delete(booking_node, json=None, headers=booking_headers)
    booking_responseData = booking_r.json()

    guest_node = API_URL + "/guests/delete/" + str(guest_id)
    guest_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    guest_r = requests.delete(guest_node, json=None, headers=guest_headers)
    guest_responseData = guest_r.json()

    if responseData['success'] == "True":
        messages.success(request, 'Payment Details Are Successfully Deleted.')
        return redirect("../payment_details/paymentDetails/"+str(hotels_id))
    else:
        messages.error(request, "Payment Details Are Not-Deleted.")
        return redirect("../payment_details/paymentDetails/"+str(hotels_id))


# def addPaymentDetails(request):
#     hotels_id = request.POST.get('add_hotel_id')
#     jsonData = {
#         "customer_email":request.POST.get('add_customer_email'),
#         "amount":request.POST.get('add_amount'),
#         "stripe_payment_intent":request.POST.get('add_stripe_payment_intent'),
#         "has_paid":request.POST.get('add_has_paid'),
#         "created_on":request.POST.get('add_created_on'),
#         "updated_on":request.POST.get('add_updated_on'),
#         "total_room":request.POST.get('add_total_room'),
#         "guests":"",
#         "hotel_id":hotels_id
#     }
#     node = API_URL + "/payment/add"
#     headers = {"Content-Type": 'application/json', 'Authorization': 'Token' + request.session['AuthToken']}
#     requestData = requests.post(node,json=jsonData,headers=headers)
#     responseData = requestData.json()
#     if responseData['success'] == 'True':
#         messages.success(request, 'Payments Details Are Successfully Added.')
#         return redirect("../payment_details/paymentDetails/"+str(hotels_id))
#     else:
#         messages.error(request,'Payments Details Are Not-Added.')
#         return redirect("../payment_details/paymentDetails/"+str(hotels_id))
