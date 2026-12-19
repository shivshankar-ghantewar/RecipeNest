from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
   path("",views.home),
   path("register",views.register),
   path("register_save",views.register_save),
   path("signin",views.signin),
   path("owner",views.owner),
]