# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""

from typing import Container
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.forms.utils import ErrorList
from django.http import HttpResponse, JsonResponse
from requests.models import codes
from .forms import LoginForm, SignUpForm
import requests
import json
from django.contrib import messages
from django.conf import settings

API_URL=settings.APIURL

# Login/Signin
def login(request):
    form = LoginForm(request.POST or None)

    if request.method == "POST":

        if form.is_valid():

            jsonData = {
                'email': form.cleaned_data.get("email"),
                'password': form.cleaned_data.get("password")
            }
            
            node = API_URL + "/token/"
            r = requests.post(node,  json=jsonData)

            if r.status_code == 200:
                key = r.json()

                # Set authtoken in Session Variable
                request.session['AuthToken'] = key['access']
                request.session['refreshToken'] = key['refresh']
                request.session['email_user'] = form.cleaned_data.get("email")

                messages.success(request, 'You are Successfully Logged In.')
                return redirect("dashboard")
            else:
                messages.error(request, 'Invalid credentials! Please enter a valid credentials.')
        else:
            messages.error(request, 'Error validating the form')

    return render(request, "authentication/login.html", {"form": form})


# Logout
def logout(request):
    node = API_URL + "/user/logout/"
    r = requests.post(node,  json = None)
    return redirect("index")


# Register/Signup
def register(request):

    success = False

    if request.method == "POST":

        form = SignUpForm(request.POST)
        if form.is_valid():
            # form.save()
            jsonData = {
                'email': form.cleaned_data.get("email"),
                'password1': form.cleaned_data.get("password1"),
                'password2': form.cleaned_data.get("password2")
            }

            node = API_URL + "/user/registration/"
            r = requests.post(node,  json = jsonData)  
            if r.status_code == 200:
                messages.error(request, 'User created - please <a href="/login">login</a>.')
                success = True
            if r.status_code == 201:
                messages.error(request, 'Please Check your Email for Verification Code. Kindly verify your email')
                success = True
            elif r.status_code == 400:
                messages.error(request, 'User already exists. Please <a href="/login">login</a>.')
                success = True
            else:
                messages.error(request, r.json()['non_field_errors'])
                print(r.json())
                success = False
        else:
            messages.error(request, 'Form is not valid')
    else:
        form = SignUpForm()

    return render(request, "authentication/register.html", {"form": form, "success": success})


# refresh auth access token function
def refreshToken(request):
    data = {}
    jsonData = {
        "refresh" : request.session['refreshToken']
    }
    node = API_URL + "/token/refresh/"
    r = requests.post(node,  json = jsonData)

    if r.status_code != 200:
       data['success'] = "False"
    else:
        key = r.json()
        request.session['AuthToken'] = key['access']
        data['success'] = "True"

    return data

    


