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
   path("recipe_count_dashboard",views.recipe_count_dashboard, name="recipe_count_dashboard"),
   path("user_count_dashboard",views.user_count_dashboard, name="user_count_dashboard"),
   path("delete_user",views.delete_user,name="delete_user"),
   path("user_all_recipes",views.user_all_recipes,name="user_all_recipes"),
   path("recipe/<int:id>",views.recipe,name="recipe"),
   path("add_your_recipes/<int:id>",views.add_your_recipes,name="add_your_recipes"),
   path("add_recipe",views.add_recipe,name="add_recipe"),
   path("delete_recipe/<int:id>",views.delete_recipe,name="delete_recipe"),
   path("ai_assistant/", views.ai_assistant, name="ai_assistant"),
   path("ai_chat_api/", views.ai_chat_api, name="ai_chat_api"),
]