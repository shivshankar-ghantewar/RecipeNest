from django.shortcuts import render,redirect
from .models import users 
from django.contrib import messages

# Create your views here.

def home(request):
    return render(request,"home.html")

def register(request):
    return render(request,"register.html")

def register_save(request):
    if request.method=="POST":
        fn=request.POST["fullname"]
        em=request.POST["email"]
        un=request.POST["username"]
        ps=request.POST["password"]
        data=users(fullname=fn,email=em,username=un,password=ps)
        data.save()
        messages.success(request,"registration successfully completed")
        return render(request,"login.html")
    else:
        messages.warning(request,"registration failed")
        return render(request,"register.html")
   

def signin(request):
    return render(request,"login.html")

def owner(request):
    return render(request,"owner.html")
