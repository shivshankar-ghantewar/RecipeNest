from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
   path("",views.home),
   path("register",views.register),
   path("register_save",views.register_save),
   path("signin",views.signin, name="signin"),
   path("owners",views.owners, name="owners"),
   path("owner_login",views.owner_login, name="owner_login"),
   path("owner_logout",views.owner_logout, name="owner_logout"),
   path("user_login",views.user_login, name="user_login"),
   path("owner_dashboard",views.owner_dashboard, name="owner"),
]