# Create your views here.
import json

import requests
from django.conf import settings # new
from django.views.decorators.csrf import csrf_exempt # new
from django.views.generic.base import TemplateView
import stripe
from .models import *
from django.http.response import HttpResponseNotFound, JsonResponse, HttpResponse
from django.shortcuts import get_object_or_404, render
import base64
from datetime import date
from django.core.mail import send_mail
from django.core import mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.core.mail import EmailMessage

from django.conf import settings
API_URL=settings.APIURL

#API_URL = "http://127.0.0.1:8000/api"

# new
@csrf_exempt
def stripe_config(request):
    if request.method == 'GET':
        stripe_config = {'publicKey': settings.STRIPE_PUBLISHABLE_KEY}
        return JsonResponse(stripe_config, safe=False)

@csrf_exempt
def create_checkout_session(request):
    request_data = json.loads(request.body)
    amount = int(float(request_data['totalAmount']))
    booking_tables = eval(request_data['booking_table_data'])
    room_name_booking = booking_tables['booking_room_name_listView']
    listToStr = ','.join(map(str, room_name_booking))
    hotel_id = base64.b64decode(request_data['property_id']).decode('Utf-8')

    total_adults = 0
    total_children = 0
    total_infants = 0
    total_guest = 0
    for k in range(booking_tables['total_rooms_booked']):
        adults = booking_tables['adults'][k]
        children = booking_tables['children'][k]
        infants = booking_tables['infants'][k]
        total_adults = total_adults + adults
        total_children = total_children + children
        total_infants = total_infants + infants
        total_guest = total_adults + total_children + total_infants
    totalGuest = str(total_guest)

    if request.method == 'POST':
        #domain_url = 'http://127.0.0.1:9000/'
        domain_url = 'https://securehotelapp.com/'
        stripe.api_key = settings.STRIPE_SECRET_KEY
        try:
            checkout_session = stripe.checkout.Session.create(
                success_url=domain_url + 'payment/success?name='+request_data['name']+'&lname='+request_data['lname']+'&phone='+request_data['phone']+'&special_requests='+request_data['special_requests']+'&check_in_date='+booking_tables['check_in_date']+'&check_out_date='+booking_tables['check_out_date']+'&resort_name='+request_data['resortName']+'&room_name_booking='+listToStr+'&total_guest='+totalGuest+'&hotel_id='+hotel_id+ '&session_id={CHECKOUT_SESSION_ID}',
                cancel_url=domain_url + 'payment/cancelled/',
                customer_email=request_data['email'],
                payment_method_types=['card'],
                mode='payment',
                line_items=[
                    {
                        'name': request_data['resortName'],
                        'quantity': 1,
                        'currency': 'inr',
                        'amount': amount * 100,
                    }
                ]
            )
            group_id = base64.b64decode(request_data['group_id']).decode('Utf-8')
            property_id = base64.b64decode(request_data['property_id']).decode('Utf-8')

            booking_table_data = eval(request_data['booking_table_data'])

            params_guest = {"guest_first_name": request_data['name'], "guest_last_name": request_data['lname'],"guest_email_address": request_data['email'], "guest_contact_number": request_data['phone'],"guest_special_requests": request_data['special_requests'], "guest_booking_date":booking_table_data['check_in_date'], "guest_checkout_date":booking_table_data['check_out_date'], "hotel_id": property_id}
            createPropertyGuest = requests.post(API_URL + "/guests/add", json=params_guest)
            createPropertyDataGuest = createPropertyGuest.json()

            guest_id = createPropertyDataGuest['data']['id']
            #booking_table_data = eval(request_data['booking_table_data'])

            params = {"customer_email":request_data['email'],"stripe_payment_intent":checkout_session['payment_intent'],"amount":amount,"created_on":booking_table_data['check_in_date'],"updated_on":booking_table_data['check_out_date'],"total_room":booking_table_data['total_rooms_booked'],"guests":guest_id,"hotel_id":property_id}
            createProperty = requests.post(API_URL + "/payment/add/", json=params)
            createPropertyData = createProperty.json()
            payments_id = createPropertyData['data']['id']

            count_room = 0
            for j in range(booking_table_data['total_rooms_booked']):
                #total_amount = booking_table_data['total_amount'][j]
                taxable_amount = booking_table_data['list_total_room_charges'][j]
                total_tax = booking_table_data['list_pay_total_taxes'][j]
                total_amount = ('%.2f' % booking_table_data['total_amount'][j])
                # convert floatformat ('%.2f' % a)
                booking_email = request_data['email']
                room_categories = booking_table_data['booking_room_name_listView'][j]
                property_name = request_data['resortName']
                meal_plan = "CP"
                adults = booking_table_data['adults'][j]
                children = booking_table_data['children'][j]
                infants = booking_table_data['infants'][j]
                booking_room_name_listView = booking_table_data['booking_room_name_listView'][j]
                duration_of_stay = booking_table_data['duration_of_stay']
                check_in_date = booking_table_data['check_in_date']
                check_out_date = booking_table_data['check_out_date']
                count_room += 1

                booking_date = date.today()
                booking_date_str = booking_date.strftime('%Y-%m-%d')
                params_booking = {"booking_date":booking_date_str,"duration_of_stay": duration_of_stay,"check_in_date": check_in_date, "check_out_date": check_out_date,"booking_payment_type":"Booking Engine","total_rooms_booked":count_room,"taxable_amount":taxable_amount,"total_tax":total_tax,"total_amount":total_amount,"adults":adults,"children":children,"infants":infants,"check_in_time":request_data['check_in_time'],"check_out_time":request_data['check_out_time'],"room_number":"","property_name":property_name,"room_categories":room_categories,"meal_plan":meal_plan,"booking_email":booking_email,"guests":guest_id,"hotel_id": property_id}
                createPropertyBooking = requests.post(API_URL + "/bookings/booking/", json=params_booking)
                createPropertyDataBooking = createPropertyBooking.json()

            return JsonResponse({'sessionId': checkout_session['id'],"guest_id":guest_id})
        except Exception as e:
            return JsonResponse({'error': str(e)})

class SuccessView(TemplateView):
    template_name = 'payments/success.html'

    def get(self, request, *args, **kwargs):
        session_id = request.GET.get('session_id')
        name = request.GET.get('name')
        lname = request.GET.get('lname')
        phone = request.GET.get('phone')
        special_requests = request.GET.get('special_requests')
        check_in_date = request.GET.get('check_in_date')
        check_out_date = request.GET.get('check_out_date')
        room_name_booking = request.GET.get('room_name_booking')
        total_guest = request.GET.get('total_guest')
        resort_name = request.GET.get('resort_name')
        hotel_id = request.GET.get('hotel_id')
        if session_id is None:
            return HttpResponseNotFound()

        stripe.api_key = settings.STRIPE_SECRET_KEY
        session = stripe.checkout.Session.retrieve(session_id)

        stripe_payment_intent = session.payment_intent
        has_paid = True
        params = {"has_paid":has_paid}
        createProperty = requests.put(API_URL + "/payment/update/" + stripe_payment_intent, json=params)
        createPropertyData = createProperty.json()

        customer_email = createPropertyData['data']['customer_email']
        total_room = createPropertyData['data']['total_room']

        node = API_URL + "/hotel/viewsingle/" + hotel_id
        headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
        data_request = requests.get(node,json=None,headers=headers)
        response_data = data_request.json()
        address_line1 = response_data['data'][0]['address_line1']
        address_line2 = response_data['data'][0]['address_line2']
        hotel_contact_number = response_data['data'][0]['hotel_contact_number']
        hotel_email_address = response_data['data'][0]['hotel_email_address']

        node_detail = API_URL + "/hotel/detail/view/" + hotel_id
        headers_details = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
        details_request = requests.get(node_detail,json=None,headers=headers_details)
        details_response = details_request.json()
        banner_image = details_response['data'][0]['banner_image']

        # company email
        subject = 'Enquiry for ' + room_name_booking + ' by ' + name + ''
        html_message = render_to_string('payments/include/email_utils/template-company.html',{'customer_email': customer_email, "total_room": total_room, "name": name,"lname": lname, "phone": phone, "special_requests": special_requests,"check_in_date": check_in_date, "check_out_date": check_out_date,"room_name_booking": room_name_booking, "total_guest": total_guest,"resort_name": resort_name})
        to = hotel_email_address
        msg = EmailMessage(subject, html_message, settings.EMAIL_HOST_USER, [to], bcc=['ima.appweb@gmail.com'],cc=['nabinsinghcse1996@gmail.com'])
        msg.content_subtype = "html"
        msg.send()

        #company email
        # subject = 'Enquiry for '+room_name_booking+' by '+name+''
        # html_message = render_to_string('payments/include/email_utils/template-company.html', {'customer_email': customer_email,"total_room":total_room,"name":name,"lname":lname,"phone":phone,"special_requests":special_requests,"check_in_date":check_in_date,"check_out_date":check_out_date,"room_name_booking":room_name_booking,"total_guest":total_guest,"resort_name":resort_name})
        # plain_message = strip_tags(html_message)
        # to = customer_email
        # mail.send_mail(subject, plain_message, settings.EMAIL_HOST_USER, [to], html_message=html_message)

        # client email
        client_subject = 'Thanks For Enquiring About At ' + resort_name
        client_html_message = render_to_string('payments/include/email_utils/templates_client.html',{'hotel_email_address': hotel_email_address,"hotel_contact_number": hotel_contact_number, "name": name,"lname": lname, "resort_name": resort_name,"banner_image": banner_image, "address_line1": address_line1,"address_line2": address_line2})
        client_to = customer_email
        msg = EmailMessage(client_subject, client_html_message, settings.EMAIL_HOST_USER, [client_to], bcc=[],cc=[])
        msg.content_subtype = "html"
        msg.send()


        # client email
        # client_subject = 'Enquiry for ' + room_name_booking + ' by ' + name + ''
        # client_html_message = render_to_string('payments/include/email_utils/templates_client.html',{'hotel_email_address': hotel_email_address,"hotel_contact_number":hotel_contact_number, "name": name,"lname": lname,"resort_name": resort_name,"banner_image":banner_image,"address_line1":address_line1,"address_line2":address_line2})
        # client_plain_message = strip_tags(client_html_message)
        # client_to = customer_email
        # mail.send_mail(client_subject, client_plain_message, settings.EMAIL_HOST_USER, [client_to],html_message=client_html_message)

        return render(request, self.template_name)

class CancelledView(TemplateView):
    template_name = 'payments/cancelled.html'