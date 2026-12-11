from django.db import models

# Create your models here.

class reg(models.Model):
    fullname=models.CharField(max_length=30)
    email=models.CharField(max_length=30)
    password=models.CharField(max_length=30)
    contact=models.CharField(max_length=10)
    city=models.CharField(max_length=20,default="Pune")
    
    
    
class emp(models.Model):
    email=models.CharField(max_length=20)
    photo=models.FileField(upload_to='images')


   
