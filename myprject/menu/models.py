from django.db import models

# Create your models here.
class item(models.Model):
    id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    price = models.DecimalField(decimal_places=2,max_digits=10)
    description=models.TextField(blank=True,null=True)
