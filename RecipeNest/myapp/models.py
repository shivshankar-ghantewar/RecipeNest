from django.db import models

# Create your models here.

class users(models.Model):
    fullname=models.CharField(max_length=20)
    email=models.CharField(max_length=20)
    username=models.CharField(max_length=20)
    password=models.CharField(max_length=20)

    def __str__(self):
        return self.fullname


class owner(models.Model):
    email=models.CharField(max_length=20)
    password=models.CharField(max_length=20)

    def __str__(self):
        return self.email
    
    
