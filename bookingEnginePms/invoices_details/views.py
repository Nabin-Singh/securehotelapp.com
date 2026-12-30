import json
from django.shortcuts import render
from propertyChain.views import getAllPropertyChainDetails
from property.views import getAllPropertyDetailsUsingPropertyChainID
import datetime
import requests
import xlwt
from .utils import render_to_pdf
from django.conf import settings
from django.core.mail import EmailMessage

from io import BytesIO
from django.http import HttpResponse
from django.template.loader import get_template
from django.template.loader import render_to_string
from xhtml2pdf import pisa

# Create your views here.
#API_URL = "http://127.0.0.1:8000/api"
from django.conf import settings
API_URL=settings.APIURL

def invoiceDetailsPropertyChainDetails(request):
    chainDetails = getAllPropertyChainDetails(request)
    return render(request,"invoiceDetails/propertyChain.html",{"data": chainDetails})

def invoiceDetailsPropertyDetails(request,pk):
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    return render(request,"invoiceDetails/propertyDetails.html",{"hotelData": propertyData,"ChainId": pk})

def invoices(request,pk):
    hotel_id = pk
    invoice_data = getAllInvoice(request,pk)
    #print("hotel_id",invoice_data[0]['hotel_id'])
    len_success_start_date = str(request.POST.get('date_from'))
    if len(len_success_start_date) > 4:
        invoice_start_date = str(request.POST.get('date_from'))
        invoice_end_date = str(request.POST.get('date_to'))
    else:
        today = datetime.date.today()
        tomorrow = today + datetime.timedelta(days=1)
        invoice_start_date = str(today)
        invoice_end_date = str(tomorrow)

    invoice_success_listView = []

    for invoice_conform in invoice_data:
        id = invoice_conform['id']
        guest_first_name = invoice_conform['guest_first_name']
        guest_last_name = invoice_conform['guest_last_name']
        guest_email_address = invoice_conform['guest_email_address']
        total_taxable_amount = 0
        total_total_tax = 0
        total_total_amount = 0
        for i in range(0, len(invoice_conform['bookings'])):
            booking = invoice_conform['bookings'][i]
            taxable_amount = booking['taxable_amount']
            total_tax = booking['total_tax']
            total_amount = booking['total_amount']
            total_taxable_amount = total_taxable_amount + float(taxable_amount)
            total_total_tax = total_total_tax + float(total_tax)
            total_total_amount = total_total_amount + float(total_amount)

        property_name = invoice_conform['bookings'][0]['property_name']
        check_in_date = invoice_conform['bookings'][0]['check_in_date']
        check_out_date = invoice_conform['bookings'][0]['check_out_date']
        booking_date = invoice_conform['bookings'][0]['booking_date']
        booking_payment_type = invoice_conform['bookings'][0]['booking_payment_type']
        amount_paid = ('%.1f'%total_total_amount)

        invoice_success = {
            "id": id,
            "guest_first_name": guest_first_name,
            "guest_last_name": guest_last_name,
            "guest_email_address": guest_email_address,
            "booking_date": booking_date,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
            "property_name": property_name,
            "booking_payment_type":booking_payment_type,
            "total_taxable_amount":total_taxable_amount,
            "total_total_tax":total_total_tax,
            "amount_paid":amount_paid
        }
        invoice_success_listView.append(invoice_success)

    return render(request,"invoiceDetails/invoice.html",{"invoice_success_listView":invoice_success_listView,"invoice_start_date":invoice_start_date,"invoice_end_date":invoice_end_date,"hotel_id":hotel_id})

def getAllInvoice(request,pk):
    hotel_id = pk
    len_start_date = str(request.POST.get('date_from'))
    if len(len_start_date) > 4:
        start_date = str(request.POST.get('date_from'))
        end_date = str(request.POST.get('date_to'))
    else:
        today = datetime.date.today()
        tomorrow = today + datetime.timedelta(days=1)
        start_date = str(today)
        end_date = str(tomorrow)

    node = API_URL + "/bookingDatabase/PaymentConfirmedSearchDateWise/" + "?hotel_id=" + str(hotel_id) + "&" + "start_date=" + start_date + "&" + "end_date=" + end_date
    headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    requestData = requests.get(node, json=None, headers=headers)
    responseData = requestData.json()
    if responseData['success'] == "True":
        invoice_details = responseData['data']
    else:
        invoice_details = responseData['data']
    return invoice_details

def download_excel_data(request):
    hotel_id = request.GET.get('hotel_id')
    start_date = request.GET.get('invoice_start_date')
    end_date = request.GET.get('invoice_end_date')
    node = API_URL + "/bookingDatabase/PaymentConfirmedSearchDateWise/" + "?hotel_id=" + str(hotel_id) + "&" + "start_date=" + start_date + "&" + "end_date=" + end_date
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    requestData = requests.get(node, json=None, headers=headers)
    responseData = requestData.json()

    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename="invoice_report_"'+str(datetime.date.today())+'.xls'
    wb = xlwt.Workbook(encoding='utf-8')
    ws = wb.add_sheet("sheet1")
    row_num = 0
    font_style = xlwt.XFStyle()
    font_style.font.bold = True
    columns = ['S.No', 'Invoice Generation', 'Reservation Date', 'Property Name', 'Booking Source', 'Guest Name', 'Last Receipt Date','Invoice Amount','Taxable Amount', 'Total Tax','Amount Paid' ]
    for col_num in range(len(columns)):
        ws.write(row_num, col_num, columns[col_num], font_style)

    for my_row in range(0,len(responseData['data'])):

        id = responseData['data'][my_row]['id']
        guest_first_name = responseData['data'][my_row]['guest_first_name']
        guest_last_name = responseData['data'][my_row]['guest_last_name']
        guest_email_address = responseData['data'][my_row]['guest_email_address']
        bookings_details = responseData['data'][my_row]['bookings']
        total_taxable_amount = 0
        total_total_tax = 0
        amount_paid = 0
        for booking0 in range(0,len(bookings_details)):
            taxable_amount = bookings_details[booking0]['taxable_amount']
            total_taxable_amount = total_taxable_amount + float(taxable_amount)
            total_tax = bookings_details[booking0]['total_tax']
            total_total_tax = total_total_tax + float(total_tax)
            total_amount = bookings_details[booking0]['total_amount']
            amount_paid = amount_paid + float(total_amount)

        booking_date = bookings_details[0]['booking_date']
        check_in_date = bookings_details[0]['check_in_date']
        check_out_date = bookings_details[0]['check_out_date']
        property_name = bookings_details[0]['property_name']
        booking_payment_type = bookings_details[0]['booking_payment_type']


        row_num = row_num + 1
        ws.write(row_num, 0, id)
        ws.write(row_num, 1, guest_first_name)
        ws.write(row_num, 2, guest_last_name)
        ws.write(row_num, 3, guest_email_address)
        ws.write(row_num, 4, booking_date)
        ws.write(row_num, 5, check_in_date)
        ws.write(row_num, 6, check_out_date)
        ws.write(row_num, 7, property_name)
        ws.write(row_num, 8, booking_payment_type)
        ws.write(row_num, 9, total_taxable_amount)
        ws.write(row_num, 10, total_total_tax)
        ws.write(row_num, 11, amount_paid)

    wb.save(response)
    return response

def reservation(request):
    guest_id = request.GET.get('guest_id')
    node = API_URL + "/bookingDatabase/InvoiceReservation/?guest_id=" + guest_id
    headers = {'Content-Type':'application/json','Authorization':'Token ' + request.session['AuthToken']}
    request_data = requests.get(node,json=None,headers=headers)
    response_data = request_data.json()
    invoice_details = response_data['data']
    guest_first_name = invoice_details[0]['guest_first_name']
    guest_last_name = invoice_details[0]['guest_last_name']
    guest_contact_number = invoice_details[0]['guest_contact_number']
    guest_email_address = invoice_details[0]['guest_email_address']
    hotel_id = invoice_details[0]['hotel_id']
    checkin = invoice_details[0]['guest_booking_date']
    checkout = invoice_details[0]['guest_checkout_date']
    d1 = datetime.datetime.strptime(checkin, "%Y-%m-%d")
    d2 = datetime.datetime.strptime(checkout, "%Y-%m-%d")
    duration_of_stay = abs((d2 - d1).days)

    check_in_date = datetime.datetime.strptime(checkin, "%Y-%m-%d").strftime("%d/%m/%Y")
    check_out_date = datetime.datetime.strptime(checkout, "%Y-%m-%d").strftime("%d/%m/%Y")
    requirement = invoice_details[0]['bookings']
    list_booking_details = []
    list_room_categories = []
    for invoice_data in invoice_details:
        room_total = 0
        tax = 0
        total = 0
        list_room_number = []
        for i in range(0,len(invoice_data['bookings'])):
            taxable_amount = invoice_data['bookings'][i]['taxable_amount']
            total_tax = invoice_data['bookings'][i]['total_tax']
            total_amount = invoice_data['bookings'][i]['total_amount']
            room_number = invoice_data['bookings'][i]['room_number']
            room_categories = invoice_data['bookings'][i]['room_categories']
            list_room_categories.append(room_categories)

            room_total = room_total + float(taxable_amount)
            tax = tax + float(total_tax)
            total = total + float(total_amount)
            list_room_number.append(room_number)

        check_in_time = invoice_data['bookings'][0]['check_in_time']
        check_out_time = invoice_data['bookings'][0]['check_out_time']
        meal_plan = invoice_data['bookings'][0]['meal_plan']
        booking_payment_type = invoice_data['bookings'][0]['booking_payment_type']
        no_of_rooms = len(invoice_data['bookings'])

        booking_details = {"check_in_time":check_in_time,"check_out_time":check_out_time,"meal_plan":meal_plan,"booking_payment_type":booking_payment_type,"no_of_rooms":no_of_rooms,"room_total":room_total,"tax":tax,"total":'%.2f'%total,"list_room_number":list_room_number}

        list_booking_details.append(booking_details)
    return render(request,"invoiceDetails/booking/reservations.html",{"requirement":requirement,"list_booking_details":list_booking_details,"guest_first_name":guest_first_name,"guest_last_name":guest_last_name,"guest_contact_number":guest_contact_number,"guest_email_address":guest_email_address,"check_in_date":check_in_date,"check_out_date":check_out_date,"duration_of_stay":duration_of_stay,"hotel_id":hotel_id,"guest_id":guest_id,"list_room_categories":list_room_categories})

def roomInvoice(request):
    hotel_id = request.GET.get('hotel_id')
    guest_id = request.GET.get("guest_id")

    guest_node = API_URL + "/bookingDatabase/InvoiceReservation/?guest_id=" + guest_id
    guest_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    guest_request = requests.get(guest_node, json=None, headers=guest_headers)
    guest_response = guest_request.json()
    guest_data = guest_response['data']

    guest_first_name = guest_data[0]['guest_first_name']
    guest_last_name = guest_data[0]['guest_last_name']
    guest_contact_number = guest_data[0]['guest_contact_number']
    guest_email_address = guest_data[0]['guest_email_address']
    checkin = guest_data[0]['guest_booking_date']
    checkout = guest_data[0]['guest_checkout_date']
    check_in_date = datetime.datetime.strptime(checkin, "%Y-%m-%d").strftime("%d/%m/%Y")
    check_out_date = datetime.datetime.strptime(checkout, "%Y-%m-%d").strftime("%d/%m/%Y")

    bookings = guest_response['data'][0]['bookings']
    number_of_rooms = len(bookings)
    check_in_time = bookings[0]['check_in_time']
    check_out_time = bookings[0]['check_out_time']
    bookingDate = bookings[0]['booking_date']
    booking_date = datetime.datetime.strptime(bookingDate, "%Y-%m-%d").strftime("%d/%m/%Y")
    room_total = 0
    tax = 0
    total = 0
    for i in range(0, number_of_rooms):
        taxable_amount = bookings[i]['taxable_amount']
        total_tax = bookings[i]['total_tax']
        total_amount = bookings[i]['total_amount']

        room_total = room_total + float(taxable_amount)
        tax = tax + float(total_tax)
        total = total + float(total_amount)

    guest_details = {
        "guest_first_name":guest_first_name,
        "guest_last_name":guest_last_name,
        "guest_contact_number":guest_contact_number,
        "guest_email_address":guest_email_address,
        "check_in_date":check_in_date,
        "check_out_date":check_out_date,
        "number_of_rooms":number_of_rooms,
        "check_in_time":check_in_time,
        "check_out_time":check_out_time,
        "booking_date":booking_date,
        "guest_id":guest_id
    }


    hotel_node = API_URL + "/hotel/viewsingle/" + hotel_id
    hotel_headers = {'Content-Type':'application/json','Authorization':'Token ' + request.session['AuthToken']}
    hotel_request = requests.get(hotel_node,json=None,headers=hotel_headers)
    hotel_response = hotel_request.json()
    hotel_data = hotel_response['data']

    hotel_name = hotel_data[0]['hotel_name']
    hotel_contact_number = hotel_data[0]['hotel_contact_number']
    hotel_email_address = hotel_data[0]['hotel_email_address']
    address_line1 = hotel_data[0]['address_line1']
    address_line2 = hotel_data[0]['address_line2']
    check_in_time = hotel_data[0]['check_in_time']
    check_out_time = hotel_data[0]['check_out_time']


    hotel_details_node = API_URL + "/hotel/detail/view/" + hotel_id
    hotel_details_headers = {'Content-Type':'application/json','Authorization':'Token ' + request.session['AuthToken']}
    hotel_details_request = requests.get(hotel_details_node,json=None,headers=hotel_details_headers)
    hotel_details_response = hotel_details_request.json()
    hotel_details_data = hotel_details_response['data']
    hotel_logo = hotel_details_data[0]['hotel_logo']

    hotel_data_details = {"hotel_name":hotel_name,
                          "hotel_contact_number":hotel_contact_number,
                          "hotel_email_address":hotel_email_address,
                          "address_line1":address_line1,
                          "address_line2":address_line2,
                          "check_in_time":check_in_time,
                          "check_out_time":check_out_time,
                          "hotel_logo":hotel_logo
                          }

    return render(request,"invoiceDetails/invoice-template/room_invoice.html",{"hotel_data_details":hotel_data_details,"guest_details":guest_details,"bookings":bookings,"room_total":room_total,"tax":tax,"total":total})

def download_invoice_pdf(request):
    hotel_id = request.GET.get('hotel_id')
    guest_id = request.GET.get("guest_id")

    guest_node = API_URL + "/bookingDatabase/InvoiceReservation/?guest_id=" + guest_id
    guest_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    guest_request = requests.get(guest_node, json=None, headers=guest_headers)
    guest_response = guest_request.json()
    guest_data = guest_response['data']

    guest_first_name = guest_data[0]['guest_first_name']
    guest_last_name = guest_data[0]['guest_last_name']
    guest_contact_number = guest_data[0]['guest_contact_number']
    guest_email_address = guest_data[0]['guest_email_address']
    checkin = guest_data[0]['guest_booking_date']
    checkout = guest_data[0]['guest_checkout_date']
    check_in_date = datetime.datetime.strptime(checkin, "%Y-%m-%d").strftime("%d/%m/%Y")
    check_out_date = datetime.datetime.strptime(checkout, "%Y-%m-%d").strftime("%d/%m/%Y")

    bookings = guest_response['data'][0]['bookings']
    number_of_rooms = len(bookings)
    check_in_time = bookings[0]['check_in_time']
    check_out_time = bookings[0]['check_out_time']
    bookingDate = bookings[0]['booking_date']
    booking_date = datetime.datetime.strptime(bookingDate, "%Y-%m-%d").strftime("%d/%m/%Y")
    room_total = 0
    tax = 0
    total = 0
    for i in range(0, number_of_rooms):
        taxable_amount = bookings[i]['taxable_amount']
        total_tax = bookings[i]['total_tax']
        total_amount = bookings[i]['total_amount']

        room_total = room_total + float(taxable_amount)
        tax = tax + float(total_tax)
        total = total + float(total_amount)

    guest_details = {
        "guest_first_name": guest_first_name,
        "guest_last_name": guest_last_name,
        "guest_contact_number": guest_contact_number,
        "guest_email_address": guest_email_address,
        "check_in_date": check_in_date,
        "check_out_date": check_out_date,
        "number_of_rooms": number_of_rooms,
        "check_in_time": check_in_time,
        "check_out_time": check_out_time,
        "booking_date": booking_date,
        "guest_id": guest_id
    }

    hotel_node = API_URL + "/hotel/viewsingle/" + hotel_id
    hotel_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    hotel_request = requests.get(hotel_node, json=None, headers=hotel_headers)
    hotel_response = hotel_request.json()
    hotel_data = hotel_response['data']

    hotel_name = hotel_data[0]['hotel_name']
    hotel_contact_number = hotel_data[0]['hotel_contact_number']
    hotel_email_address = hotel_data[0]['hotel_email_address']
    address_line1 = hotel_data[0]['address_line1']
    address_line2 = hotel_data[0]['address_line2']
    check_in_time = hotel_data[0]['check_in_time']
    check_out_time = hotel_data[0]['check_out_time']

    hotel_details_node = API_URL + "/hotel/detail/view/" + hotel_id
    hotel_details_headers = {'Content-Type': 'application/json',
                             'Authorization': 'Token ' + request.session['AuthToken']}
    hotel_details_request = requests.get(hotel_details_node, json=None, headers=hotel_details_headers)
    hotel_details_response = hotel_details_request.json()
    hotel_details_data = hotel_details_response['data']
    hotel_logo = hotel_details_data[0]['hotel_logo']

    hotel_data_details = {"hotel_name": hotel_name,
                          "hotel_contact_number": hotel_contact_number,
                          "hotel_email_address": hotel_email_address,
                          "address_line1": address_line1,
                          "address_line2": address_line2,
                          "check_in_time": check_in_time,
                          "check_out_time": check_out_time,
                          "hotel_logo": hotel_logo
                          }
    pdf = render_to_pdf('invoiceDetails/invoice-template/room_invoice.html',{"hotel_data_details":hotel_data_details,"guest_details":guest_details,"bookings":bookings,"room_total":room_total,"tax":tax,"total":total})
    response = HttpResponse(pdf,content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="invoice_report_"' + str(datetime.date.today()) + '.pdf'
    response['Content-Transfer-Encoding'] = 'binary'
    return response

def sendInvoiceEmail(request):
    hotel_id = request.GET.get('hotel_id')
    guest_id = request.GET.get("guest_id")

    guest_node = API_URL + "/bookingDatabase/InvoiceReservation/?guest_id=" + guest_id
    guest_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    guest_request = requests.get(guest_node, json=None, headers=guest_headers)
    guest_response = guest_request.json()
    guest_data = guest_response['data']

    guest_first_name = guest_data[0]['guest_first_name']
    guest_last_name = guest_data[0]['guest_last_name']
    guest_contact_number = guest_data[0]['guest_contact_number']
    guest_email_address = guest_data[0]['guest_email_address']
    checkin = guest_data[0]['guest_booking_date']
    checkout = guest_data[0]['guest_checkout_date']
    check_in_date = datetime.datetime.strptime(checkin, "%Y-%m-%d").strftime("%d/%m/%Y")
    check_out_date = datetime.datetime.strptime(checkout, "%Y-%m-%d").strftime("%d/%m/%Y")

    bookings = guest_response['data'][0]['bookings']
    number_of_rooms = len(bookings)
    check_in_time = bookings[0]['check_in_time']
    check_out_time = bookings[0]['check_out_time']
    bookingDate = bookings[0]['booking_date']
    booking_date = datetime.datetime.strptime(bookingDate, "%Y-%m-%d").strftime("%d/%m/%Y")
    room_total = 0
    tax = 0
    total = 0
    for i in range(0, number_of_rooms):
        taxable_amount = bookings[i]['taxable_amount']
        total_tax = bookings[i]['total_tax']
        total_amount = bookings[i]['total_amount']

        room_total = room_total + float(taxable_amount)
        tax = tax + float(total_tax)
        total = total + float(total_amount)

    guest_details = {
        "guest_first_name": guest_first_name,
        "guest_last_name": guest_last_name,
        "guest_contact_number": guest_contact_number,
        "guest_email_address": guest_email_address,
        "check_in_date": check_in_date,
        "check_out_date": check_out_date,
        "number_of_rooms": number_of_rooms,
        "check_in_time": check_in_time,
        "check_out_time": check_out_time,
        "booking_date": booking_date,
        "guest_id": guest_id
    }

    hotel_node = API_URL + "/hotel/viewsingle/" + hotel_id
    hotel_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    hotel_request = requests.get(hotel_node, json=None, headers=hotel_headers)
    hotel_response = hotel_request.json()
    hotel_data = hotel_response['data']

    hotel_name = hotel_data[0]['hotel_name']
    hotel_contact_number = hotel_data[0]['hotel_contact_number']
    hotel_email_address = hotel_data[0]['hotel_email_address']
    address_line1 = hotel_data[0]['address_line1']
    address_line2 = hotel_data[0]['address_line2']
    check_in_time = hotel_data[0]['check_in_time']
    check_out_time = hotel_data[0]['check_out_time']

    hotel_details_node = API_URL + "/hotel/detail/view/" + hotel_id
    hotel_details_headers = {'Content-Type': 'application/json',
                             'Authorization': 'Token ' + request.session['AuthToken']}
    hotel_details_request = requests.get(hotel_details_node, json=None, headers=hotel_details_headers)
    hotel_details_response = hotel_details_request.json()
    hotel_details_data = hotel_details_response['data']
    hotel_logo = hotel_details_data[0]['hotel_logo']

    hotel_data_details = {"hotel_name": hotel_name,
                          "hotel_contact_number": hotel_contact_number,
                          "hotel_email_address": hotel_email_address,
                          "address_line1": address_line1,
                          "address_line2": address_line2,
                          "check_in_time": check_in_time,
                          "check_out_time": check_out_time,
                          "hotel_logo": hotel_logo
                          }

    template = get_template('invoiceDetails/invoice-template/room_invoice.html')
    context = {"hotel_data_details": hotel_data_details, "guest_details": guest_details, "bookings": bookings,"room_total": room_total, "tax": tax, "total": total}

    html = template.render(context)
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode("ISO-8859-1")), result)
    pdf = result.getvalue()
    filename = 'Invoice.pdf'

    subject = 'Enquiry for ' + guest_email_address + ' by ' + guest_first_name + ''
    html_message = render_to_string('invoiceDetails/invoice-template/room_invoice.html',{"hotel_data_details":hotel_data_details,"guest_details":guest_details,"bookings":bookings,"room_total":room_total,"tax":tax,"total":total})
    to = guest_email_address

    msg = EmailMessage(subject, html_message, settings.EMAIL_HOST_USER, [to], bcc=['nabinsingh131@gmail.com'], cc=['nabinsinghcse1996@gmail.com'])
    msg.content_subtype = "html"
    msg.attach(filename, pdf, "application/pdf")
    msg.send()
    return HttpResponse("Send Invoice")