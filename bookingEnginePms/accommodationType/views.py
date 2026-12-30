from typing import Container
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.forms.utils import ErrorList
from django.http import HttpResponse, JsonResponse
from django.urls.conf import path
from requests.models import codes
import requests
import json,os
import base64
from django.contrib import messages

from propertyChain.views import getAllPropertyChainDetails
from property.views import getAllPropertyDetailsUsingPropertyChainID, showPropertyAllAmenities

from django.conf import settings
API_URL=settings.APIURL
#API_URL = "http://127.0.0.1:8000/api"


# Get Property or Hotel Chain Details Render Page
def accommodationPropertyChainDetails(request):
    msg = None
    success = False
    chainDetails = getAllPropertyChainDetails(request)
    return render(request, "accommodationType/propertyChain.html", {"data": chainDetails, "success": success})


# Get Property or Hotel Details Render Page
def accommodationPropertyDetails(request, pk):
    propertyData = getAllPropertyDetailsUsingPropertyChainID(request, pk)
    return render(request, "accommodationType/properties.html", {"hotelData": propertyData, "ChainId": pk})


# Get Property or Hotel Category Details Render Page
def accommodationCategoryDetails(request, pk):
    categoryData = getAllCategoryDetailsByHotelID(request, pk)
    return render(request, "accommodationType/categoryDetails.html", {"categoryData": categoryData, "hotelId": pk})


# Create New Accommodation or Room Type render Page
def createNewAccommodation(request, pk, ct):
    roomNumberDetails = getRoomNumberDetailsByCategoryID(request, ct)
    mealPlansMaster = getAllMealPlans(request, pk)
    amenitiesList = showPropertyAllAmenities(request)
    termDetails = getAllTermsConditionsByCategoryID(request, ct)

    return render(request, "accommodationType/room_type.html",{"data": "", "hotelID": pk, "categoryID": ct, "roomNumber": roomNumberDetails,"mealPlans": mealPlansMaster, "amenitiesData": amenitiesList, "termDetails": termDetails})


# Create or Save Room/Accommodation Category Details
def saveRoomCategoryDetails(request):
    form = request.POST

    hotel_id = form.get("hotel_id")
    category_id = form.get("category_id")

    jsonData = {
        "room_type_name": form.get("room_type_name"),
        "room_type_abbreviation": form.get("room_type_abbreviation"),
        "room_cost": form.get("room_cost"),
        "room_type_description": form.get("room_type_description"),
        "smoke_friendly": form.get("smoke_friendly"),
        "pet_friendly": form.get("pet_friendly"),
        "hotel": hotel_id
    }

    RoomCategoryNode = API_URL + "/hotel/roomtype/viewsingle/" + str(category_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(RoomCategoryNode, json=None, headers=headers)
    RoomCategoryData = r.json()

    if RoomCategoryData['success'] == "True":

        updateRoomCategoryNode = API_URL + "/hotel/roomtype/update/" + str(category_id)
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        updateRoom = requests.put(updateRoomCategoryNode, json=jsonData, headers=headers)
        updateRoomResponse = updateRoom.json()
        if updateRoomResponse['success'] == "True":
            messages.success(request, "Category details is Successfully Updated!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + str(category_id))
        else:
            messages.error(request, "Category details is Not-Updated!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)

    else:

        addRoomCategoryNode = API_URL + "/hotel/roomtype/add"
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        addRoom = requests.post(addRoomCategoryNode, json=jsonData, headers=headers)
        addRoomResponse = addRoom.json()
        if addRoomResponse['success'] == "True":
            messages.success(request, "Category details is Successfully Added!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + str(addRoomResponse['data']['id']))
        else:
            messages.error(request, "Category details is Not-Added!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)


# Save Room/Accommodation Inclusions Details
def saveRoomCategoryInclusion(request):
    form = request.POST

    room_type = form.get("category_id")
    hotel_id = form.get("hotel_id")
    room_type_inclusion_id = form.get("categoryInclusionModel_id")

    jsonData = {
        "inclusions_details": form.get("inclusions_details"),
        "room_type": room_type
    }

    RoomCategoryInclusionNode = API_URL + "/hotel/room/inclusion/viewsingle/" + str(room_type)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(RoomCategoryInclusionNode, json=None, headers=headers)
    RoomCategoryInclusionData = r.json()

    if RoomCategoryInclusionData['success'] == "True":

        updateRoomCategoryInclusionNode = API_URL + "/hotel/room/inclusion/update/" + str(room_type_inclusion_id)
        headers = {'Content-Type': 'application/json',
                   'Authorization': 'Token ' + request.session['AuthToken']}
        updateRoomCategoryInclusionResponse = requests.put(updateRoomCategoryInclusionNode, json=jsonData,
                                                           headers=headers)
        updateRoomCategoryInclusionData = updateRoomCategoryInclusionResponse.json()

        if updateRoomCategoryInclusionData['success'] == "True":
            messages.success(request, "Category Inclusion details is Successfully Updated!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + room_type)
        else:
            messages.error(request, "Category Inclusion details is Not-Updated!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + room_type)

    else:

        createRoomCategoryInclusionNode = API_URL + "/hotel/room/inclusion/add"
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        createRoomCategoryInclusionResponse = requests.post(createRoomCategoryInclusionNode, json=jsonData,
                                                            headers=headers)
        createRoomCategoryInclusionData = createRoomCategoryInclusionResponse.json()

        if createRoomCategoryInclusionData['success'] == "True":
            messages.success(request, "Category Inclusion details is Successfully Added!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + room_type)
        else:
            messages.error(request, "Category Inclusion details is Not-Added!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + room_type)


# Save Room/Accommodation Occupancy Details
def saveRoomCategoryOccupancy(request):
    form = request.POST

    room_type_id = form.get("category_id")
    hotel_id = form.get("hotel_id")

    room_type_occupancy_id = form.get("categoryOccupancyModel_id")

    jsonData = {
        "max_adults": form.get("max_adults"),
        "max_children": form.get("max_children"),
        "max_pax": form.get("max_pax"),
        "default_number_of_child": form.get("default_number_of_child"),
        "total_number_of_guests": form.get("total_number_of_guests"),
        "base_occupancy": form.get("base_occupancy"),
        "ideal_occupancy": form.get("ideal_occupancy"),
        "room_size": form.get("room_size"),
        "sync_room_type_on_ota": form.get("sync_room_type_on_ota"),
        "exclude_from_revenue": form.get("exclude_from_revenue"),
        "exclude_from_occupancy": form.get("exclude_from_occupancy"),
        "exclude_from_upgrade": form.get("exclude_from_upgrade"),
        "room_type": room_type_id
    }

    RoomCategoryOccupancyNode = API_URL + "/hotel/room/detail/viewsingle/" + str(room_type_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(RoomCategoryOccupancyNode, json=None, headers=headers)
    RoomCategoryOccupancyData = r.json()
    if RoomCategoryOccupancyData['success'] == "True":

        updateRoomCategoryOccupancyNode = API_URL + "/hotel/room/detail/update/" + str(room_type_occupancy_id)
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        updateRoomCategoryOccupancyResponse = requests.put(updateRoomCategoryOccupancyNode, json=jsonData,
                                                           headers=headers)
        updateRoomCategoryOccupancyData = updateRoomCategoryOccupancyResponse.json()

        if updateRoomCategoryOccupancyData['success'] == "True":
            messages.success(request, "Category Occupancy Details is Successfully Updated!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + room_type_id)
        else:
            messages.error(request, "Category Occupancy Details is Not-Updated!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + room_type_id)

    else:

        createRoomCategoryOccupancyNode = API_URL + "/hotel/room/detail/add"
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        createRoomCategoryOccupancyResponse = requests.post(createRoomCategoryOccupancyNode, json=jsonData,
                                                            headers=headers)
        createRoomCategoryOccupancyData = createRoomCategoryOccupancyResponse.json()

        if createRoomCategoryOccupancyData['success'] == "True":
            messages.success(request, "Category Occupancy Details is Successfully Added!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + room_type_id)
        else:
            messages.error(request, "Category Occupancy Details is Not-Added!")
            return redirect("../createNewAccommodation/" + hotel_id + "/" + room_type_id)


# Save Room Under Category/Room Type
def saveRoomUnderCategory(request):
    form = request.POST

    hotel_id = form.get("hotel_id")
    category_id = form.get("category_id")

    jsonData = {
        "room_number": form.get("room_number"),
        "room_type": category_id,
        "hotels": hotel_id,
    }

    addRoomUnderCategory = API_URL + "/hotel/room/number/add"
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    addRoomUnderCategoryResponse = requests.post(addRoomUnderCategory, json=jsonData, headers=headers)

    addRoomUnderCategoryData = addRoomUnderCategoryResponse.json()
    if addRoomUnderCategoryData['success'] == "True":
        messages.success(request, "Room Successfully Added!")
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)
    else:
        messages.error(request, "Room Not-Added!")
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)


# Uplaod Room/Accommodation Type Image
def saveRoomCategoryImg(request):
    hotel_id = request.POST['hotel_id']
    category_id = request.POST['category_id']

    # print(request.FILES['room_image_url'])
    payload = {}

    with request.FILES['room_image_url'].open("rb") as image_file:
        encoded_string = base64.b64encode(image_file.read())

        # print(encoded_string)
        upload=request.FILES['room_image_url']
        #print(upload)
        #print(upload.temporary_file_path)       
        test_file = open(upload.temporary_file_path(), "rb")
        #print(test_file)
        # files = [
        #     ('room_image_url',(request.FILES['room_image_url'].name, encoded_string, request.FILES['room_image_url'].content_type))
        # ]
        files = {'room_image_url': test_file}
        uploadImg = API_URL + "/hotel/roomtype/" + str(category_id) + "/pic"
        headers = {'Authorization': 'Token ' + request.session['AuthToken']}
        uploadImgResponse = requests.post(uploadImg, files=files, data=payload, headers=headers)
        uploadImgData = uploadImgResponse.json()

        print(uploadImgData)

        if uploadImgData['success'] == "True":
            print(uploadImgData)
            return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)
        else:
            print(uploadImgData)
            return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)

    # return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)


# save meal plan details
def saveMealPlan(request):
    form = request.POST

    hotel_id = form.get("meal_hotel_id")
    category_id = form.get("meal_category_id")
    meal_id = form.get("meal_meal_id")
    meal_id = meal_id.split(",")

    for i in range(0, len(meal_id)):
        meal_id[i] = int(meal_id[i])

    jsonData = {
        "meal_plan": meal_id
    }

    updateMeal = API_URL + "/hotel/roomtype/update/" + str(category_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    updateMealResponse = requests.put(updateMeal, json=jsonData, headers=headers)
    updateMealData = updateMealResponse.json()

    if updateMealData['success'] == "True":
        messages.success(request, "Meal Plans Successfully Added!")
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)
    else:
        messages.error(request, "Meal Plans Not-Added!")
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)


# save category amenities
def SaveCategoryAmenities(request):
    form = request.POST

    hotel_id = form.get("amenities_hotel_id")
    category_id = form.get("amenities_category_id")

    amenities_id = form.get("amenities_final_id")
    amenities_id = amenities_id.split(",")

    # for val in amenities_id:
    for i in range(0, len(amenities_id)):
        amenities_id[i] = int(amenities_id[i])

    jsonData = {
        "room_amenities": amenities_id,
    }

    updateNode = API_URL + "/hotel/roomtype/update/" + str(category_id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    update = requests.put(updateNode, json=jsonData, headers=headers)
    updateResponse = update.json()

    if updateResponse['success'] == "True":
        messages.success(request, "Amenities is Successfully Added!")
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)
    else:
        messages.error(request, "Amenities is Not-Added!")
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)


# save RoomCategory Terms & Conditions
def saveRoomCategoryTerms(request):
    form = request.POST

    terms_id = form.get("terms_id")
    hotel_id = form.get("terms_hotel_id")
    category_id = form.get("terms_category_id")

    jsonData = {
        "terms_conditions_details": form.get("terms_details"),
        "room_type": category_id
    }

    addTermNode = API_URL + "/hotel/room/termsconditions/add"
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    addTerms = requests.post(addTermNode, json=jsonData, headers=headers)
    addTermResponse = addTerms.json()

    if addTermResponse['success'] == "True":
        messages.success(request, "Terms & Conditions is Successfully Added!")
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)
    else:
        messages.error(request, "Terms & Conditions is Not-Added!")
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)


# Delete RoomCategory Terms & Conditions
def deleteTermsByID(request):
    form = request.POST

    hotel_id = form.get('deleteTerm_hotel_id')
    category_id = form.get('deleteTerm_category_id')
    id = form.get('deleteTermId')

    deletetermNode = API_URL + "/hotel/room/termsconditions/delete/" + str(id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    deleteterm = requests.delete(deletetermNode, json=None, headers=headers)
    deletetermResponseData = deleteterm.json()

    if deletetermResponseData['success'] == "True":
        messages.success(request, 'Terms & Condition Are Successfully Deleted.')
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)
    else:
        messages.error(request, "Terms & Condition Are Not-Deleted.")
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)


# Update Property Service Details
def updateTermDetails(request):
    form = request.POST

    hotel_id = form.get('editTerm_hotel_id')
    category_id = form.get('editTerm_category_id')
    id = form.get('editTerm_id')

    jsonData = {
        "terms_conditions_details": form.get('edit_term_details')
    }

    updateTermNode = API_URL + "/hotel/room/termsconditions/update/" + str(id)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    updateTerm = requests.put(updateTermNode, json=jsonData, headers=headers)
    updateTermResponseData = updateTerm.json()

    if updateTermResponseData['success'] == "True":
        messages.success(request, 'Term & Conditions Are Successfully Updated.')
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)
    else:
        messages.error(request, 'Term & Conditions Are Not-Updated.')
        return redirect("../createNewAccommodation/" + hotel_id + "/" + category_id)


# Get All Room Category Details Function
def getAllCategoryDetailsByHotelID(request, pk):
    RoomCategoryNode = API_URL + "/hotel/roomtype/viewall/" + str(pk)
    headers = {'Content-Type': 'application/json','Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(RoomCategoryNode, json=None, headers=headers)
    RoomCategoryData = r.json()
    if RoomCategoryData['success'] == "True":
        categoryData = RoomCategoryData['data']
    else:
        categoryData = RoomCategoryData['data']

    return categoryData


# Get Hotel or Property All Room Category Type ID & Category Name using Hotel ID
def RoomsTypeByHotelId(request):
    array = []
    data = {'RoomCategoryData': ''}

    if request.method == 'GET':
        hotel_id = request.GET.get('hotelID')

        RoomCategoryNode = API_URL + "/hotel/roomtype/viewall/" + str(hotel_id)
        headers = {'Content-Type': 'application/json',
                   'Authorization': 'Token ' + request.session['AuthToken']}
        r = requests.get(RoomCategoryNode, json=None, headers=headers)

        if r.status_code == 200:

            RoomCategoryData = r.json()
            if RoomCategoryData['success'] == "True":
                hotelData = RoomCategoryData['data']
                for hotelDetails in hotelData:
                    hotdata = {'id': hotelDetails['id'],
                               'room_category_name': hotelDetails['room_type_name']}
                    array.append(hotdata)
                returnData = array
            else:
                returnData = RoomCategoryData['data']
        else:
            returnData = ""

        data['RoomCategoryData'] = returnData
    else:
        data['RoomCategoryData'] = 'Hotel ID is not exists.'

    return JsonResponse(data)


# Get Category Details By ID
def getCategoryDetailsByID(request):
    data = {}

    if request.method == 'POST':
        category_id = request.POST.get('category_id')

        RoomCategoryNode = API_URL + "/hotel/roomtype/viewsingle/" + str(category_id)
        headers = {'Content-Type': 'application/json',
                   'Authorization': 'Token ' + request.session['AuthToken']}
        r = requests.get(RoomCategoryNode, json=None, headers=headers)

        if r.status_code == 200:
            RoomCategoryData = r.json()
            if RoomCategoryData['success'] == "True":
                returnData = RoomCategoryData['data']
            else:
                returnData = RoomCategoryData['data']
        else:
            returnData = ""

        data['categoryDetails'] = returnData
    else:
        data['categoryDetails'] = 'Category ID is not exists.'

    return JsonResponse(data)


# Get Category Inclusion Details By ID
def getCategoryInclusionDetailsByID(request):
    data = {}

    if request.method == 'GET':
        category_id = request.GET.get('category_id')

        RoomCategoryInclusionNode = API_URL + "/hotel/room/inclusion/viewsingle/" + str(category_id)
        headers = {'Content-Type': 'application/json',
                   'Authorization': 'Token ' + request.session['AuthToken']}
        r = requests.get(RoomCategoryInclusionNode, json=None, headers=headers)

        RoomCategoryInclusionData = r.json()
        if RoomCategoryInclusionData['success'] == "True":
            returnData = RoomCategoryInclusionData['data']
        else:
            returnData = RoomCategoryInclusionData['data']

        data['inclusionDetails'] = returnData
    else:
        data['inclusionDetails'] = 'Category ID is not exists.'

    return JsonResponse(data)


# Get Category Occupancy Details By ID
def getCategoryOccupancyDetailsByID(request):
    data = {}

    if request.method == 'GET':
        category_id = request.GET.get('category_id')

        RoomCategoryOccupancyNode = API_URL + "/hotel/room/detail/viewsingle/" + str(category_id)
        headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
        r = requests.get(RoomCategoryOccupancyNode, json=None, headers=headers)

        RoomCategoryOccupancyData = r.json()
        if RoomCategoryOccupancyData['success'] == "True":
            returnData = RoomCategoryOccupancyData['data']
        else:
            returnData = RoomCategoryOccupancyData['data']

        data['occupancyDetails'] = returnData
    else:
        data['occupancyDetails'] = 'Category ID is not exists.'

    return JsonResponse(data)


# Get Room Number Details By Category/Rooms Type ID
def getRoomNumberDetailsByCategoryID(request, roomtype_id):
    roomNumber = API_URL + "/hotel/room/number/viewall/" + str(roomtype_id)
    headers = {'Content-Type': 'application/json',
               'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(roomNumber, json=None, headers=headers)
    roomNumberDetails = r.json()

    if roomNumberDetails['success'] == "True":
        roomNumberData = roomNumberDetails['data']
    else:
        roomNumberData = roomNumberDetails['data']

    return roomNumberData


# Get All Meal Plans List
def getAllMealPlans(request, pk):
    meal = API_URL + "/mealplan/viewall/" + str(pk)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(meal, json=None, headers=headers)
    mealDetails = r.json()

    if mealDetails['success'] == "True":
        mealPlanData = mealDetails['data']
    else:
        mealPlanData = mealDetails['data']

    return mealPlanData

# Get Category All Terms & Conditions Details By Category Id
def getAllTermsConditionsByCategoryID(request, ct):
    terms = API_URL + "/hotel/room/termsconditions/viewall/" + str(ct)
    headers = {'Content-Type': 'application/json', 'Authorization': 'Token ' + request.session['AuthToken']}
    r = requests.get(terms, json=None, headers=headers)
    termsDetails = r.json()

    if termsDetails['success'] == "True":
        termsData = termsDetails['data']
    else:
        termsData = termsDetails['data']

    return termsData


# Get Category All Terms & Conditions term ID
def getTermDetailsByID(request):
    data = {}
    if request.method == 'GET':
        term_id = request.GET.get('term_id')

        node = API_URL + "/hotel/room/termsconditions/viewsingle/" + str(term_id)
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