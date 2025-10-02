from django.db import models

# Create your models here.
class customer(models.Model):
    id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    email = models.EmailField(null=True,blank=True)
    phone=models.CharField(unique=True,max_length=20)
