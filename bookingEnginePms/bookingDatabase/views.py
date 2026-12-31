import requests
from propertyChain.views import getAllPropertyChainDetails
from property.views import getAllPropertyDetailsUsingPropertyChainID
# Create your views here.
from django.conf import settings
API_URL=settings.APIURL

def bookingConfirmed(request):
    chainDetails = getAllPropertyChainDetails(request)
    pk = chainDetails[0]['id']
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    hotel_id = propertyData[0]['id']

    node = API_URL + "/bookingDatabase/paymentConfirmed/?hotel_id=" + str(hotel_id)
    headers = {'Content-Type':'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    detailRequest = requests.get(node,headers=headers,json=None)
    detailsResponse = detailRequest.json()
    if detailsResponse['success'] == "True":
        booking_conform = detailsResponse['data']
    else:
        booking_conform = detailsResponse['data']
    return booking_conform

def bookingFailure(request):
    chainDetails = getAllPropertyChainDetails(request)
    pk = chainDetails[0]['id']
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    hotel_id = propertyData[0]['id']
    node = API_URL + "/bookingDatabase/PaymentFailure/?hotel_id=" + str(hotel_id)
    headers = {'Content-Type':'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    detailRequest = requests.get(node,headers=headers,json=None)
    detailsResponse = detailRequest.json()
    if detailsResponse['success'] == "True":
        booking_failure = detailsResponse['data']
    else:
        booking_failure = detailsResponse['data']
    return booking_failure
