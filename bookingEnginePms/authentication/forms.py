# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "Email",
                "class": "form-control"
            }
        ))
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "placeholder": "Password",
                "class": "form-control"
            }
        ))


class SignUpForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                "placeholder": "Email",
                "class": "form-control"
            }
        ))
    password1 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "placeholder": "Password",
                "class": "form-control"
            }
        ))
    password2 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "placeholder": "Password check",
                "class": "form-control"
            }
        ))

    class Meta:
        # model = False
        fields = ('email', 'password1', 'password2')


class PropertyChainForm(forms.Form):
    hotel_chain_name = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "Hotel Chain Name",
                "class": "form-control",
                "required": True
            }
        )
    )
    hotel_chain_contact_number = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "Hotel Chain Contact Number",
                "class": "form-control"
            }
        )
    )
    hotel_chain_email_address = forms.EmailField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "Hotel Chain Email Address",
                "class": "form-control"
            }
        )
    )
    hotel_chain_website = forms.URLField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "Hotel Chain Website",
                "class": "form-control"
            }
        )
    )
    address_line1 = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "Address Line 1",
                "class": "form-control"
            }
        )
    )
    address_line2 = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "Address Line 2",
                "class": "form-control"
            }
        )
    )
    city = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "City",
                "class": "form-control"
            }
        )
    )
    state = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "State",
                "class": "form-control"
            }
        )
    )
    country = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "Country",
                "class": "form-control"
            }
        )
    )
    zipcode = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "Zipcode",
                "class": "form-control"
            }
        )
    )

    class Meta:
        fields = (
            "hotel_chain_name",
            "hotel_chain_contact_number",
            "hotel_chain_email_address",
            "hotel_chain_website",
            "address_line1",
            "address_line2",
            "city",
            "state",
            "country",
            "zipcode",
        )
