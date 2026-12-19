from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
   path("",views.home),
   path("register",views.register),
   path("register_save",views.register_save),
   path("signin",views.signin),
   path("owners",views.owners, name="owners"),
   path("owner_login",views.owner_login, name="owner_login"),
]