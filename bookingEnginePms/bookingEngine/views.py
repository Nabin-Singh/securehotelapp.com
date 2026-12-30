import datetime
# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse
import json
import requests
import base64


from django.conf import settings
API_URL=settings.APIURL
#API_URL = "http://127.0.0.1:8000/api"

def indexpackdetail(request):
    hotelDetails = availableBookingDetails(request)
    return render(request, "bookingEngine/index.html", {"hotelData": hotelDetails})


def getAvailableRooms(request):
    hotelDetails = availableBookingDetails(request)
    getRoomsDeatils = getAvailableRoomsDetails(request)
    getBestAvailableRatePlan = getBestAvailableRates(request)
    checkin = request.GET.get('checkin')
    checkout = request.GET.get('checkout')
    # number of nigths
    d1 = datetime.datetime.strptime(checkin, "%Y-%m-%d")
    d2 = datetime.datetime.strptime(checkout, "%Y-%m-%d")
    num_of_nights = abs((d2 - d1).days)
    checkin_date = datetime.datetime.strptime(checkin, "%Y-%m-%d").strftime("%d/%m/%Y")
    checkout_date = datetime.datetime.strptime(checkout, "%Y-%m-%d").strftime("%d/%m/%Y")
    # count room number

    group_id = request.GET["group_id"]
    property_id = request.GET['property_id']

    global createNoOfRoomsJson
    no_of_list_view = []
    if len(getRoomsDeatils) > 0:
        for roomTypeId in getRoomsDeatils['room_type']:
            view_list = []
            global room_type
            for noOfRooms in getRoomsDeatils['room_number']:
                if noOfRooms['room_type'] == roomTypeId['id']:
                    view_list.append(noOfRooms['room_type'])
                    room_type = noOfRooms['room_type']
                else:
                    pass
            createNoOfRoomsJson = {"no_of_rooms_categories": len(view_list), "room_type": room_type}
            no_of_list_view.append(createNoOfRoomsJson)
    else:
        pass

    return render(request, "bookingEngine/available-rooms.html",{"hotelData": hotelDetails, "roomDetails": getRoomsDeatils,"bestAvailableRatesPlan": getBestAvailableRatePlan, "num_of_nights": num_of_nights,"checkin_date_format":checkin_date,"checkout_date_format":checkout_date,"createNoOfRoomsJson":no_of_list_view,"group_id":group_id,"property_id":property_id})
    #,"createNoOfRoomsJson":no_of_list_view

def bookingForm(request):
    data = json.loads(request.POST.get("cart_list"))
    #print("data",data)
    bookingSummaryFinal_list_view = []
    total_room_charges = 0
    pay_at_hotel = 0
    pay_total_taxes = 0
    count_room = 0
    adult_booking = 0
    children_booking = 0
    infant_booking = 0
    booking_room_name_listView = []
    booking_adult_listview = []
    booking_child_listview = []
    booking_infant_listview = []
    booking_best_available_rates_listview = []
    list_total_room_charges = []
    list_pay_total_taxes = []

    for j in range(0,len(data)):
        roomName = data[j]['room_type_name']
        taxes = int(data[j]['taxes'])
        no_of_night = int(data[j]['no_of_night'])
        default_room_price = int(data[j]['default_room_price'])
        ex_person_price = int(data[j]['ex_person'])
        ex_child_price = int(data[j]['ex_child'])
        no_of_rooms = int(data[j]['no_of_rooms'])
        adult = data[j]['adult[]']
        children = data[j]['children[]']
        infant = data[j]['infant[]']


        for i in range(no_of_rooms):
            count_adult = int(adult[i])
            count_child = int(children[i])
            count_infant = int(infant[i])
            if count_adult <= 2:
                room_charges = (default_room_price * no_of_night) + (count_child * (ex_child_price * no_of_night))
                x = ((default_room_price * no_of_night) + (count_child * (ex_child_price * no_of_night))) * taxes
                total_taxes = x / 100
                best_available_rates = total_taxes + ((default_room_price * no_of_night) + (count_child * (ex_child_price * no_of_night)))
                total_count_adult = count_adult
                total_count_child = count_child
                total_count_infant = count_infant
                booking_room_name = roomName
            else:
                countAdult = count_adult - 2
                room_charges = ((default_room_price * no_of_night) + (countAdult * (ex_person_price * no_of_night))) + (count_child * (ex_child_price * no_of_night))
                x = (((default_room_price * no_of_night) + (countAdult * (ex_person_price * no_of_night))) + (count_child * (ex_child_price * no_of_night))) * taxes
                total_taxes = x / 100
                best_available_rates = total_taxes + (((default_room_price * no_of_night) + (countAdult * (ex_person_price * no_of_night))) + (count_child * (ex_child_price * no_of_night)))
                total_count_adult = count_adult
                total_count_child = count_child
                total_count_infant = count_infant
                booking_room_name = roomName

            count_room += 1
            total_room_charges = total_room_charges + room_charges
            pay_total_taxes = pay_total_taxes + total_taxes
            pay_at_hotel = pay_at_hotel + best_available_rates
            adult_booking = adult_booking + total_count_adult
            children_booking = children_booking + total_count_child
            infant_booking = infant_booking + total_count_infant

            list_total_room_charges.append('%.1f'%room_charges)
            list_pay_total_taxes.append('%.1f'%total_taxes)

            booking_room_name_listView.append(booking_room_name)
            booking_adult_listview.append(total_count_adult)
            booking_child_listview.append(total_count_child)
            booking_infant_listview.append(count_infant)
            booking_best_available_rates_listview.append(best_available_rates)

            createBookingSummaryFinalData = {"room_charges": room_charges, "total_taxes": total_taxes,"booking_room_name": booking_room_name,"best_available_rates": best_available_rates,"total_count_adult": total_count_adult,"total_count_child": total_count_child,"total_count_infant": total_count_infant, "count_room": count_room}
            bookingSummaryFinal_list_view.append(createBookingSummaryFinalData)
    checkinDate = data[0]['checkin_date']
    checkin_date = datetime.datetime.strptime(checkinDate, "%Y-%m-%d").strftime("%d/%m/%Y")
    checkoutDate = data[0]['checkout_date']
    checkout_date = datetime.datetime.strptime(checkoutDate, "%Y-%m-%d").strftime("%d/%m/%Y")
    group_id = data[0]['group_id']
    property_id = data[0]['property_id']

    booking_table_data = {"duration_of_stay":int(data[0]['no_of_night']),"check_in_date":checkinDate,"check_out_date":checkoutDate,"total_rooms_booked":count_room,"total_amount":booking_best_available_rates_listview,"adults":booking_adult_listview,"children":booking_child_listview,"infants":booking_infant_listview,"booking_room_name_listView":booking_room_name_listView,"list_total_room_charges":list_total_room_charges,"list_pay_total_taxes":list_pay_total_taxes}
    bookingSummaryDetails = {"checkin_date": checkin_date, "checkout_date": checkout_date,"total_room_charges": total_room_charges, "pay_total_taxes": pay_total_taxes,"pay_at_hotel": pay_at_hotel,"group_id":group_id,"property_id":property_id}
    hotelDetails = availableBookingDetails_new(data[0]['group_id'],data[0]['property_id'])
    return render(request, "bookingEngine/booking-form.html",{"hotelData": hotelDetails,"bookingSummaryDetails":bookingSummaryDetails,"bookingSummaryFinal_list_view":bookingSummaryFinal_list_view,"booking_table_data":booking_table_data,"booking_room_name_listView":booking_room_name_listView})

def availableBookingDetails_new(group_id,property_id):
    group_id = base64.b64decode(group_id).decode('Utf-8')
    property_id = base64.b64decode(property_id).decode('Utf-8')
    detailsNode = API_URL + "/hotel_details/gethoteldetails/?hotel_chain_id="+group_id+"&hotel_id="+property_id
    headers = {'Content-Type': 'application/json'}
    detailsRequest = requests.get(detailsNode,  json=None, headers=headers)
    detailsResponse = detailsRequest.json()
    if detailsResponse['success'] == "true":
        data = detailsResponse['data']
    else:
        data = detailsResponse['data']
    return data

def availableBookingDetails(request):
    data = []
    group_id = base64.b64decode(request.GET["group_id"]).decode('Utf-8')
    property_id = base64.b64decode(request.GET["property_id"]).decode('Utf-8')
    detailsNode = API_URL + "/hotel_details/gethoteldetails/?hotel_chain_id=" + group_id + "&hotel_id=" + property_id
    headers = {'Content-Type': 'application/json'}
    detailsRequest = requests.get(detailsNode, json=None, headers=headers)
    detailsResponse = detailsRequest.json()
    if detailsResponse['success'] == "true":
        data = detailsResponse['data']
    else:
        data = detailsResponse['data']
    return data


def getAvailableRoomsDetails(request):
    data = []
    group_id = base64.b64decode(request.GET["group_id"]).decode('Utf-8')
    property_id = base64.b64decode(request.GET["property_id"]).decode('Utf-8')
    checkin = request.GET["checkin"]
    checkout = request.GET["checkout"]
    detailsNode = API_URL + "/room_details/room_details/?hotel_id=" + property_id + "&hotel_chain_id=" + group_id + "&check_in_date=" + checkin + "&check_out_date=" + checkout
    headers = {'Content-Type': 'application/json'}
    detailsRequest = requests.get(detailsNode, json=None, headers=headers)
    detailsResponse = detailsRequest.json()
    if detailsResponse['success'] == "true":
        data = detailsResponse['data']
    else:
        data = detailsResponse['data']
    return data


def getBestAvailableRates(request):
    property_id = base64.b64decode(request.GET['property_id']).decode('Utf-8')
    detailsNode = API_URL + "/rate_planner/best_available_rate_plan/?hotel_id=" + property_id
    headers = {'Content-Type': 'application/json'}
    detailsRequest = requests.get(detailsNode, json=None, headers=headers)
    detailsResponse = detailsRequest.json()
    if detailsResponse['success'] == "True":
        data = detailsResponse['data']
    else:
        data = detailsResponse['data']
    return data


# @api_view(["POST",])
def findTotalPrice(request):
    total = 0
    no_of_rooms = int(request.POST.get('no_of_rooms'))
    adult = request.POST.getlist('adult[]')
    children = request.POST.getlist('children[]')
    infant = request.POST.getlist('infant[]')
    roomPrice = float(request.POST.get('ratePrice'))
    ex_person = float(request.POST.get('ex_person'))
    ex_child = float(request.POST.get('ex_child'))
    no_of_night = int(request.POST.get('no_of_night'))
    taxes = int(request.POST.get('taxes'))
    total = (roomPrice * no_of_rooms)

    if no_of_rooms > 1:
        for i in range(no_of_rooms):
            if int(adult[i]) > 2:
                total = total + ((ex_person * no_of_night) * (int(adult[i]) - 2)) + (
                            (((ex_person * no_of_night) * (int(adult[i]) - 2)) * taxes) / 100)

            if int(children[i]) >= 1:
                total = total + ((ex_child * no_of_night) * int(children[i])) + (
                            (((ex_child * no_of_night) * int(children[i])) * taxes) / 100)

    else:
        if int(adult[0]) > 2:
            total = total + ((ex_person * no_of_night) * (int(adult[0]) - 2)) + (
                        (((ex_person * no_of_night) * (int(adult[0]) - 2)) * taxes) / 100)

        if int(children[0]) >= 1:
            total = total + ((ex_child * no_of_night) * int(children[0])) + (
                        (((ex_child * no_of_night) * int(children[0])) * taxes) / 100)
    return HttpResponse('%.2f'%total)

def guestInformation(request):
    fname = request.POST.get('guest_first_name')
    lname = request.POST.get('guest_last_name')
    email = request.POST.get('guest_email_id')
    phone = request.POST.get('guest_phone_number')
    special_request = request.POST.get('special_requests')
    params = {"guest_first_name":fname,"guest_last_name":lname,"guest_email_address":email,"guest_contact_number":phone,"guest_special_requests":special_request}
    createProperty = requests.post(API_URL + "/guests/add",json=params)
    createPropertyData = createProperty.json()
    return HttpResponse(createPropertyData['data'])