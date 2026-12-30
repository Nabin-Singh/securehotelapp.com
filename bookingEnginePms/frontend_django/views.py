# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""
# Create your views here.
from django.shortcuts import render, redirect
import requests
import json

from django.conf import settings
API_URL=settings.APIURL


# Home Page View
def Index(request):
    return render(request, "home.html")
