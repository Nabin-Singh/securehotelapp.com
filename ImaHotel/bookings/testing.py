from django.http import JsonResponse
from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from django.db import connections
from collections import defaultdict

import roomdetailsfetch


class Dict(defaultdict):
    def __init__(self):
        defaultdict.__init__(self, Dict)
    def __repr__(self):
        return dict.__repr__(self)

@api_view(['GET'])
def be_fetchroom(request):
    cursor = connections['default'].cursor()
    cursor.execute("SELECT a.room_type_name,a.room_type_abbreviation,a.room_cost,a.room_type_description,a.smoke_friendly,a.pet_friendly,a.room_image_url,a.rt_add_date,a.hotel_id,"
                   "b.max_adults,b.max_children,b.max_pax,b.default_number_of_child,b.total_number_of_guests,b.base_occupancy,b.ideal_occupancy,b.sync_room_type_on_ota,b.exclude_from_revenue,b.exclude_from_occupancy,b.exclude_from_upgrade,b.rtd_add_date,"
                   "c.inclusions_details,c.ri_add_date,"
                   "d.room_number,d.rn_add_date from room_type as a LEFT JOIN room_type_detail as b ON a.id = b.room_type_id LEFT JOIN room_type_inclusion as c ON a.id = c.room_type_id LEFT JOIN room_number as d ON a.id = d.room_type_id")
    #myresult = cursor.fetchall()
    myresult = cursor.fetchall()

    # records = cursor.fetchall()
    # insertObject = []
    # columnNames = [column[0] for column in cursor.description]
    # for record in records:
    #     insertObject.append(dict(zip(columnNames, record)))
    # print("insertObject",insertObject)


    objects_list = []
    for row in myresult:
        d = Dict()
        d['room_type']['room_type_name'] = row[0]
        d['room_type']['room_type_abbreviation'] = row[1]
        d['room_type']['room_cost'] = row[2]
        d['room_type']['room_type_description'] = row[3]
        d['room_type']['smoke_friendly'] = row[4]
        d['room_type']['pet_friendly'] = row[5]
        d['room_type']['room_image_url'] = row[6]
        d['room_type']['rt_add_date'] = row[7]
        d['room_type']['hotel_id'] = row[8]

        d['room_type']['room_type_detail']['max_adults'] = row[9]
        d['room_type']['room_type_detail']['max_children'] = row[10]
        d['room_type']['room_type_detail']['max_pax'] = row[11]
        d['room_type']['room_type_detail']['default_number_of_child'] = row[12]
        d['room_type']['room_type_detail']['total_number_of_guests'] = row[13]
        d['room_type']['room_type_detail']['base_occupancy'] = row[14]
        d['room_type']['room_type_detail']['ideal_occupancy'] = row[15]
        d['room_type']['room_type_detail']['sync_room_type_on_ota'] = row[16]
        d['room_type']['room_type_detail']['exclude_from_revenue'] = row[17]
        d['room_type']['room_type_detail']['exclude_from_occupancy'] = row[18]
        d['room_type']['room_type_detail']['exclude_from_upgrade'] = str(row[19])
        d['room_type']['room_type_detail']['rtd_add_date'] = row[20]

        d['room_type']['room_type_detail']['room_type_inclusion']['inclusions_details'] = row[21]
        d['room_type']['room_type_detail']['room_type_inclusion']['ri_add_date'] = row[22]

        d['room_type']['room_type_detail']['room_type_inclusion']['room_number']['room_number'] = row[23]
        d['room_type']['room_type_detail']['room_type_inclusion']['room_number']['rn_add_date'] = row[24]

        objects_list.append(d)
        #print("objects_list",objects_list)

    return JsonResponse(objects_list, safe=False)

@api_view(['GET'])
def be_fetchoneroom(request,pk):
    cursor = connections['default'].cursor()
    cursor.execute(
        "SELECT a.room_type_name,a.room_type_abbreviation,a.room_cost,a.room_type_description,a.smoke_friendly,a.pet_friendly,a.room_image_url,a.rt_add_date,a.hotel_id,"
        "b.max_adults,b.max_children,b.max_pax,b.default_number_of_child,b.total_number_of_guests,b.base_occupancy,b.ideal_occupancy,b.sync_room_type_on_ota,b.exclude_from_revenue,b.exclude_from_occupancy,b.exclude_from_upgrade,b.rtd_add_date,"
        "c.inclusions_details,c.ri_add_date,"
        "d.room_number,d.rn_add_date from room_type as a LEFT JOIN room_type_detail as b ON a.id = b.room_type_id LEFT JOIN room_type_inclusion as c ON a.id = c.room_type_id LEFT JOIN room_number as d ON a.id = d.room_type_id")
    result = cursor.fetchall()
    myresult = result[pk]
    # print("myresult",myresult)

    objects_list = []
    d = Dict()
    d['room_type']['room_type_name'] = myresult[0]
    d['room_type']['room_type_abbreviation'] = myresult[1]
    d['room_type']['room_cost'] = myresult[2]
    d['room_type']['room_type_description'] = myresult[3]
    d['room_type']['smoke_friendly'] = myresult[4]
    d['room_type']['pet_friendly'] = myresult[5]
    d['room_type']['room_image_url'] = myresult[6]
    d['room_type']['rt_add_date'] = myresult[7]
    d['room_type']['hotel_id'] = myresult[8]

    d['room_type']['room_type_detail']['max_adults'] = myresult[9]
    d['room_type']['room_type_detail']['max_children'] = myresult[10]
    d['room_type']['room_type_detail']['max_pax'] = myresult[11]
    d['room_type']['room_type_detail']['default_number_of_child'] = myresult[12]
    d['room_type']['room_type_detail']['total_number_of_guests'] = myresult[13]
    d['room_type']['room_type_detail']['base_occupancy'] = myresult[14]
    d['room_type']['room_type_detail']['ideal_occupancy'] = myresult[15]
    d['room_type']['room_type_detail']['sync_room_type_on_ota'] = myresult[16]
    d['room_type']['room_type_detail']['exclude_from_revenue'] = myresult[17]
    d['room_type']['room_type_detail']['exclude_from_occupancy'] = myresult[18]
    d['room_type']['room_type_detail']['exclude_from_upgrade'] = str(myresult[19])
    d['room_type']['room_type_detail']['rtd_add_date'] = myresult[20]

    d['room_type']['room_type_detail']['room_type_inclusion']['inclusions_details'] = myresult[21]
    d['room_type']['room_type_detail']['room_type_inclusion']['ri_add_date'] = myresult[22]

    d['room_type']['room_type_detail']['room_type_inclusion']['room_number']['room_number'] = myresult[23]
    d['room_type']['room_type_detail']['room_type_inclusion']['room_number']['rn_add_date'] = myresult[24]

    objects_list.append(d)

    return JsonResponse(objects_list, safe=False)