from django.shortcuts import render
from .models import OrderDetail
from .serializers import PaymentSerializer
from rest_framework import status
from django.http.response import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.decorators import authentication_classes, permission_classes
# Create your views here.

@api_view(['POST',])
@authentication_classes([])
@permission_classes([])
def payments(request):
    try:
        newguests_instance = OrderDetail()
        if request.method == "POST":
            data = request.data
            serializer = PaymentSerializer(newguests_instance, data=data)
            if serializer.is_valid():
                serializer.save()
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'True',
                    'status_code': status_code,
                    'message': 'Payments details added successfully',
                    'data': serializer.data,
                    'error': "",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    'success': 'False',
                    'status_code': status_code,
                    'message': 'Payments details not added',
                    'data': {},
                    'error': serializer.errors,
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                'success': 'false',
                'status code': status_code,
                'message': 'Only POST method allow',
                'data': {},
                'error': "Required POST method",
            }

    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success": "False",
            "status_code": status_code,
            "message": "Payments can not be deleted",
            'data': {},
            "error": str(e),
        }

    return JsonResponse(response, status=status_code)

@api_view(['GET'])
@authentication_classes([])
@permission_classes([])
def paymentsSingle(request,pk):
    try:
        payments = OrderDetail.objects.filter(stripe_payment_intent=pk)
        if request.method == "GET":
            if payments:
                serializer = PaymentSerializer(payments,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"payments are Fetched Successfully",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"payments are this id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only GET method allow",
                "data":[],
                "error":"Response Only Get Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"payments are not Fetched",
            "data":"",
            "error":str(e),
        }
    return Response(response,status=status_code)


@api_view(['GET'])
@authentication_classes([])
@permission_classes([])
def paymentsAll(request,pk):
    try:
        payments = OrderDetail.objects.filter(hotel_id=pk)
        if request.method == "GET":
            if payments:
                serializer = PaymentSerializer(payments,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"payments are Fetched Successfully",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"payments are this id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only GET method allow",
                "data":[],
                "error":"Response Only Get Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"payments are not Fetched",
            "data":"",
            "error":str(e),
        }
    return Response(response,status=status_code)


@api_view(['GET'])
@authentication_classes([])
@permission_classes([])
def paymentsAllDateWise(request,pk):
    try:
        start_date = request.GET.getlist("start_date")
        end_date = request.GET.getlist("end_date")
        payments = OrderDetail.objects.filter(hotel_id=pk).filter(created_on__lt=end_date[0],updated_on__gt=start_date[0])
        if request.method == "GET":
            if payments:
                serializer = PaymentSerializer(payments,many=True)
                status_code = status.HTTP_200_OK
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"payments are Fetched Successfully",
                    "data":serializer.data,
                    "error":"",
                }
            else:
                status_code = status.HTTP_200_OK
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"payments are this id can not be Fetched",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only GET method allow",
                "data":[],
                "error":"Response Only Get Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"payments are not Fetched",
            "data":"",
            "error":str(e),
        }
    return Response(response,status=status_code)


@api_view(['PUT'])
@authentication_classes([])
@permission_classes([])
def paymentsUpdate(request,pk):
    try:
        if request.method == "PUT":
            payments = OrderDetail.objects.filter(stripe_payment_intent=pk)
            if payments:
                serializer = PaymentSerializer(instance=payments[0],data=request.data,partial=True)
                if serializer.is_valid():
                    serializer.save()
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"payments are Updated",
                        "data":serializer.data,
                        "error":"",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"payments this id can not be updated",
                        "data":[],
                        "error":serializer.errors,
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"True",
                    "status_code":status_code,
                    "message":"payments are not uploaded",
                    "data":[],
                    "error":"",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only PUT Method Allows",
                "data":[],
                "error":"Required Only Put Method",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"payments are not uploaded",
            "data":[],
            "error":str(e),
        }
    return JsonResponse(response,status=status_code)

@api_view(['DELETE'])
@authentication_classes([])
@permission_classes([])
def paymentsDelete(request,pk):
    try:
        payments = OrderDetail.objects.filter(guests=pk)
        if request.method == "DELETE":
            if payments:
                operations = payments.delete()
                if operations:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"True",
                        "status_code":status_code,
                        "message":"payments are Deleted",
                    }
                else:
                    status_code = status.HTTP_200_OK
                    response = {
                        "success":"False",
                        "status_code":status_code,
                        "message":"payments this id can not be fetched",
                    }
            else:
                status_code = status.HTTP_400_BAD_REQUEST
                response = {
                    "success":"False",
                    "status_code":status_code,
                    "message":"payments can not be Deleted",
                }
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response = {
                "success":"False",
                "status_code":status_code,
                "message":"Only Delete Method Allow",
            }
    except Exception as e:
        status_code = status.HTTP_400_BAD_REQUEST
        response = {
            "success":"False",
            "status_code":status_code,
            "message":"payments can not be Deleted",
        }
    return JsonResponse(response,status=status_code)
