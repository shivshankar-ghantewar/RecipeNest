from django.contrib import admin
from .models import users,owner,Recipe

# Register your models here.

admin.site.register([users,owner,Recipe])
