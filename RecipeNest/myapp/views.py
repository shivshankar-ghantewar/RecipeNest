from django.shortcuts import render,redirect,HttpResponse
from .models import users,owner,Recipe
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from django.shortcuts import render, get_object_or_404
import logging

from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_protect

from openai import OpenAI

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

def owners(request):
    return render(request,"owner.html")

def owner_login(request):
    if request.method=="POST":
        email=request.POST["email"]
        password=request.POST["password"]
        data=owner.objects.filter(email=email,password=password)
        if data:
            request.session["username"]=email  # session start

            return HttpResponse("<script> window.alert('welcome Admin'); window.location.href='/owner_dashboard';</script>")
        else:
            return redirect("owners")
    else:
        return HttpResponse("something is wrong")


def user_count_dashboard(request):
    u_data=users.objects.all()
    u_data_count=users.objects.count()
    return render(request,"user_count_dashboard.html",{"u_data":u_data,"u_data_count":u_data_count})

def recipe_count_dashboard(request):
    r_data=Recipe.objects.all()
    r_data_count=Recipe.objects.count()
    return render(request,"recipe_count_dashboard.html",{"r_data":r_data,"r_data_count":r_data_count})
        
def owner_dashboard(request):
    email=request.session.get("username")  # get session username
    sessionname=email.split("@")[0]
    recipe_data=Recipe.objects.count()
    user_data=users.objects.count()
    return render(request,"owner_dashboard.html",{"sessionname":sessionname,"recipe_data":recipe_data,"user_data":user_data})




def user_login(request):
    if request.method=="POST":
        email=request.POST["email"]
        password=request.POST["password"]
        data1=users.objects.filter(email=email,password=password)
        data=get_object_or_404(users,email=email,password=password)
        if data1:
            print(data)
            user_data=data1.first()
            request.session["user_id"] = user_data.id
            rec_data=Recipe.objects.all()
            rec_count=Recipe.objects.count()
            return render(request,"user_dashboard.html",{"rec_data":rec_data,"rec_count":rec_count,"data":data})
        else:
            messages.success(request,"user login failed")
            return redirect("signin")

def add_recipe(request):
    if request.method == "POST":
        id=request.POST['user_id']
        data=get_object_or_404(users,id=id)

        Recipe.objects.create(
            user=data,
            recipe_name=request.POST["recipe_name"],
            description=request.POST["description"],
            ingredients=request.POST["ingredients"],
            image=request.FILES["image"]
        )

        return redirect("user_all_recipes")

    return render(request, "add_recipe.html")        
            
def owner_logout(request):
    del request.session["username"]   # session end
    return redirect("owners")    

def delete_user(request):
    user_id=request.GET.get('id')
    if id:
     temp=users.objects.filter(id=user_id).delete()
     print("result",temp)
    return redirect("user_count_dashboard")

def user_all_recipes(request):
    rec_data=Recipe.objects.all()
    rec_count=Recipe.objects.count()
    return render(request,"user_all_recipe.html",{"rec_data":rec_data,"rec_count":rec_count})


def recipe(request,id):
    data = get_object_or_404(Recipe, id=id)
    print(data)
    return render(request,"recipe.html",{"data":data})


def add_your_recipes(request,id):
    return render(request,"add_your_recipe.html",{"id":id})

def delete_recipe(request,id):
    Recipe.objects.filter(id=id).delete()
    return redirect("recipe_count_dashboard")



# ai chatbot 
logger = logging.getLogger(__name__)


@require_http_methods(["GET", "POST"])
@csrf_protect
def ai_chat_api(request):

    chat_history = request.session.get("ai_chat_history", [])

    # Load previous chat when popup opens
    if request.method == "GET":
        return JsonResponse({
            "success": True,
            "chat_history": chat_history
        })

    user_message = request.POST.get("message", "").strip()

    if not user_message:
        return JsonResponse({
            "success": False,
            "error": "Please enter a message."
        }, status=400)

    if len(user_message) > 1000:
        return JsonResponse({
            "success": False,
            "error": "Message should not exceed 1000 characters."
        }, status=400)

    if not settings.FREEMODEL_IN_API_KEY:
        return JsonResponse({
            "success": False,
            "error": "FreeModel API key is not configured."
        }, status=500)

    try:
        client = OpenAI(
            base_url="https://freemodel.in/v1",
            api_key=settings.FREEMODEL_IN_API_KEY,
            timeout=60.0
        )

        messages = [
            {
                "role": "system",
                "content": """
You are RecipeNest AI, a friendly cooking assistant.

Help users with:
1. Indian and international recipes.
2. Cooking instructions.
3. Ingredient substitutions.
4. Cooking tips and serving suggestions.
5. Recipe ideas based on available ingredients.

Rules:
- Use simple beginner-friendly language.
- Give ingredient quantities when suggesting recipes.
- Use headings and numbered steps where useful.
- Stay focused on food and cooking.
- Politely redirect unrelated questions to cooking topics.
- Give cautious food safety and allergy guidance.
"""
            }
        ]

        # Add previous conversation
        for chat in chat_history[-10:]:
            role = chat.get("role")

            if role in ["user", "assistant"]:
                messages.append({
                    "role": role,
                    "content": chat.get("message", "")
                })

        # Add current question
        messages.append({
            "role": "user",
            "content": user_message
        })

        response = client.chat.completions.create(
            model=settings.FREEMODEL_MODEL,
            messages=messages,
            temperature=0.7,
            max_tokens=1500
        )

        ai_reply = response.choices[0].message.content

        if not ai_reply:
            ai_reply = "Sorry, I could not generate an answer. Please try again."

        # Save both messages in session
        chat_history.append({
            "role": "user",
            "message": user_message
        })

        chat_history.append({
            "role": "assistant",
            "message": ai_reply
        })

        request.session["ai_chat_history"] = chat_history[-20:]

        return JsonResponse({
            "success": True,
            "reply": ai_reply
        })

    except Exception:
        logger.exception("RecipeNest AI API error")

        return JsonResponse({
            "success": False,
            "error": "AI service is unavailable. Please try again."
        }, status=503)


def ai_assistant(request):
    # Optional full-page chatbot route
    return render(request, "ai_assistant.html")
