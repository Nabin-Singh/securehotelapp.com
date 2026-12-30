import requests
from propertyChain.views import getAllPropertyChainDetails
from property.views import getAllPropertyDetailsUsingPropertyChainID
from django.contrib import messages
from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
# Create your views here.

from django.conf import settings
API_URL=settings.APIURL
#API_URL = "http://127.0.0.1:8000/api"

def mealPlanSettingsPropertyChainDetails(request):
    chainDetails = getAllPropertyChainDetails(request)
    return render(request,"mealPlanSettingDetails/propertyChain.html",{"data": chainDetails})

def mealPlanSettingsPropertyDetails(request,pk):
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    return render(request,"mealPlanSettingDetails/propertyDetails.html",{"hotelData": propertyData,"ChainId": pk})

def mealPlanSetting(request,pk):
    hotel_id = pk
    get_meal_plan = getAllMealPlanSetting(request,pk)
    return render(request,"mealPlanSettingDetails/meal_plan_setting.html",{"get_meal_plan":get_meal_plan,"hotel_id":hotel_id})

def getAllMealPlanSetting(request,pk):
    node = API_URL + "/mealplan/viewall/" + str(pk)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    meal_plan_request = requests.get(node, json=None, headers=headers)
    responseData = meal_plan_request.json()
    if responseData['success'] == "True":
        meal_plan_setting = responseData['data']
    else:
        meal_plan_setting = responseData['data']
    return meal_plan_setting

def addMealPlanSetting(request):
    hotel_id = request.POST.get('hotel_id')
    jsonData = {"constant_name":request.POST.get('constant_name'),
                "display_name":request.POST.get('display_name'),
                "short_display_name":request.POST.get('short_display_name'),
                "hotel":hotel_id
                }
    meal_plan_node = API_URL + "/mealplan/add"
    meal_plan_headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    meal_plan_headers_details = requests.post(meal_plan_node, json=jsonData, headers=meal_plan_headers)
    responseData = meal_plan_headers_details.json()

    if responseData['success'] == "True":
        messages.success(request, 'Meal Plan Setting Are Successfully Added.')
        return redirect("../mealPlanSetting/" + str(hotel_id))
    else:
        messages.error(request, 'Meal Plan Setting Are Not-Added.')
        return redirect("../mealPlanSetting/" + str(hotel_id))

def updateMealPlanSetting(request):
    hotel_id = request.POST.get('update_hotel_id')
    meal_plan_id = request.POST.get('update_meal_plan_id')

    jsonData = {
        "constant_name": request.POST.get('update_constant_name'),
        "display_name": request.POST.get('update_display_name'),
        "short_display_name": request.POST.get('update_short_display_name'),
        "hotel": hotel_id
    }

    updateMealPlanNode = API_URL + "/mealplan/update/" + str(meal_plan_id)
    updateMealPlanheaders = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    updatemealPlan = requests.put(updateMealPlanNode, json=jsonData, headers=updateMealPlanheaders)
    responseData = updatemealPlan.json()

    if responseData['success'] == "True":
        messages.success(request, 'Meal Plan Settings Are Successfully Updated.')
        return redirect("../mealPlanSetting/" + hotel_id)
    else:
        messages.error(request, 'Meal Plan Settings Are Not-Updated.')
        return redirect("../mealPlanSetting/" + hotel_id)

def getSingleMealPlanByMealPlanID(request):
    data = {}
    if request.method == 'POST':
        meal_plan_id = request.POST.get('meal_plan_id')
        hotels_id = request.POST.get('hotels_id')

        node = API_URL + "/mealplan/viewsingle/" + str(meal_plan_id)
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

def deleteMealPlanById(request):
    meal_plan_id = request.POST.get('del_meal_plan_id')
    hotels_id = request.POST.get('del_hotel_id')

    node = API_URL + "/mealplan/delete/" + str(meal_plan_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.delete(node, json=None, headers=headers)
    responseData = r.json()

    if responseData['success'] == "True":
        messages.success(request, 'Meal Plan Settings Are Successfully Deleted.')
        return redirect("../mealPlanSetting/" + hotels_id)
    else:
        messages.error(request, "Meal Plan Settings Are Not-Deleted.")
        return redirect("../mealPlanSetting/" + hotels_id)