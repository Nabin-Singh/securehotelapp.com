
# Create your views here.
from allauth.account.utils import send_email_confirmation
from rest_framework import status
from rest_framework.generics import RetrieveAPIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.http.response import JsonResponse
from rest_framework.parsers import JSONParser

from .serializers import UserSerializer
from .models import CustomUser

from user.models import Profile
from user.serializers import ProfileSerializer, ProfileUpdateSerializer

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated,AllowAny


class get_email_verification_link(RetrieveAPIView):
    permission_classes = (AllowAny,)
    serializer_class = UserSerializer

    def get(self, request):
        # print(request.data)
        # check this user exist in database
        # if exists send email
        provided_email = request.data['email']
        user_Email = CustomUser.objects.filter(email=provided_email)
        serializer = self.serializer_class(user_Email)

        if user_Email.exists():
            # print(provided_email)
            # print("ADFDSA")
            send_email_confirmation(request._request, provided_email)
            response = {
                'success': 'True',
                'status code': status.HTTP_200_OK,
                'message': 'Verification email sent',
                'data':{},
                'error':""
            }
            status_code = status.HTTP_200_OK
        else:
            # print("xxxxxx")
            response = {
                'success': 'True',
                'status code': status.HTTP_400_BAD_REQUEST,
                'message': 'no user found with email id' + provided_email,
                'data':{},
                'error':""
            }
            status_code = status.HTTP_400_BAD_REQUEST

        return Response(response, status=status_code)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def createUserProfile(request):
    if request.method == 'POST':
        data = request.data
        data['user'] = request.user.id       
        try:
            user_profile = Profile.objects.filter(user_id=request.user.id)  
            if user_profile:
                 response = {
                    'success': 'True',
                    'status_code': status.HTTP_200_OK,
                    'message': 'Profile for this user already exists',
                    "data":{},
                    "error":"",      
                 }
                 return JsonResponse(response, status=status.HTTP_200_OK)
            else:
                serializer = ProfileSerializer(data=data)              
                if serializer.is_valid():
                    serializer.save()
                    response = {
                        'success': 'True',
                        'status_code': status.HTTP_200_OK,
                        'message': 'Profile created successfully',   
                        'data':serializer.data,  
                        "error":"",  
                    }
                    return JsonResponse(response, status=status.HTTP_200_OK)
                
                else:
                    response = {
                        'success': 'False',
                        'status_code': status.HTTP_200_OK,
                        'message': 'Profile can not create',
                        "data":{},
                        "error":serializer.errors,      
                    }
                    return JsonResponse(response, status=status.HTTP_200_OK)


        except Exception as e:
            response = {
                'success': 'False',
                'status_code': status.HTTP_400_BAD_REQUEST,
                'message': 'UserProfile class not found',
                "data":{},
                'error': str(e)
            }
            return JsonResponse(response, status=status.HTTP_404_NOT_FOUND)

    else:
        response = {
            'success': 'false',
            'status code': status.HTTP_400_BAD_REQUEST,
            'message': 'Only POST method allow',
            "data":{},
            'error': "",
        }
        return JsonResponse(response, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def updateUserProfile(request, pk):
    if request.method == 'PUT':
        user_id = request.user.id
        try:
            user_profile = Profile.objects.filter(id=pk,user=user_id)
            if user_profile:  
                serializer = ProfileUpdateSerializer(user_profile[0], data=request.data)
                data = {}
                if serializer.is_valid():
                    serializer.save()
                    data = {
                        'success': 'True',
                        'status_code': status.HTTP_200_OK,
                        'message': 'User profile updated',
                        "data":{},
                        'error': "",
                    }
                    return JsonResponse(data,status=status.HTTP_200_OK)
                else:
                    response = {
                        'success': 'False',
                        'status_code': status.HTTP_200_OK,
                        'message': 'User profile can not Update',
                        "data":{},
                        "error":serializer.errors,      
                    }
                    return JsonResponse(response, status=status.HTTP_200_OK)

                #return JsonResponse(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
                
            else:
                response = {
                    'success': 'False',
                    'status_code': status.HTTP_200_OK,
                    'message': 'User profile not found',
                    "data":{},
                    'error':""
                }
                return JsonResponse(response, status=status.HTTP_200_OK)      

        except Exception as e:
            response = {
                'success': 'False',
                'status_code': status.HTTP_400_BAD_REQUEST,
                'message': 'UserProfile class not found',
                "data":{},
                'error': str(e)
            }
            return JsonResponse(response, status=status.HTTP_404_NOT_FOUND)

    else:
        response = {
            'success': 'false',
            'status code': status.HTTP_400_BAD_REQUEST,
            'message': 'Only PUT method allow',
            "data":{},
            'error': ""
        }
        return JsonResponse(response, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def deleteUserProfile(request, pk):   
    if request.method == 'DELETE':    
       try:
            user_id = request.user.id
            user_profile = Profile.objects.filter(id=pk, user_id=user_id)
            if user_profile:
                user_profile.delete()
                response={
                    'success':'True',
                    'status_code':status.HTTP_200_OK,
                    'message':'User profile deleted',
                    "data":{},
                    'error': ""
                }              
                return JsonResponse(response, status=status.HTTP_200_OK)
            else:
                response = {
                            'success': 'False',
                            'status_code': status.HTTP_200_OK,
                            'message': 'User profile not found',
                            "data":{},
                            'error': ""
                }
                return JsonResponse(response, status=status.HTTP_200_OK)

       except Exception as e:
            response = {
                'success': 'False',
                'status_code': status.HTTP_400_BAD_REQUEST,
                'message': 'User Profile class not found',
                "data":{},
                'error': str(e)
            }
            return JsonResponse(response, status=status.HTTP_404_NOT_FOUND)
    else:
        response = {
            'success': 'false',
            'status code': status.HTTP_400_BAD_REQUEST,
            'message': 'Only DELETE method allow',
            "data":{},
            'error': ""
        }
        return JsonResponse(response, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getUserProfile(request):   

    if request.method == 'GET':
        user_id = request.user.id    
        try:
            user_profile = Profile.objects.filter(user=user_id)
            if user_profile:
                serializer = ProfileSerializer(user_profile, many=True)                
                response={
                    'success':'True',
                    'status_code':status.HTTP_200_OK,
                    'message':'User profile fetched',
                    'data':serializer.data,
                    'error': ""
                }              
                return JsonResponse(response, status=status.HTTP_200_OK)

            else:
                response = {
                    'success': 'False',
                    'status_code': status.HTTP_200_OK,
                    'message': 'User profile not found',
                    'data':{},
                    'error': ""
                }
                return JsonResponse(response, status=status.HTTP_200_OK)
        
        except Exception as e:
            response = {
                'success': 'False',
                'status_code': status.HTTP_400_BAD_REQUEST,
                'message': 'User Profile class not found',
                'data':{},
                'error': str(e)
            }
            return JsonResponse(response, status=status.HTTP_404_NOT_FOUND)       

    else:
        response = {
            'success': 'false',
            'status code': status.HTTP_400_BAD_REQUEST,
            'message': 'Only DELETE method allow',
            'data':{},
            'error': "",
        }
        return JsonResponse(response, status=status.HTTP_400_BAD_REQUEST)
