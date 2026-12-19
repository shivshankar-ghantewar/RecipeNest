from django.contrib import admin
from .models import users,owner

# Register your models here.

admin.site.register([users,owner])
