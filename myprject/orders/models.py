from django.db import models
from menu.models import item
from customers.models import customer

# Create your models here.
class order(models.Model):
    id=models.AutoField(primary_key=True)
    custumer_name=models.CharField()
    phone = models.CharField(unique=True,max_length=20)
    created_at=models.DateTimeField()
    customerid = models.ForeignKey(customer, on_delete=models.CASCADE,related_name='orders')

class orederitem(models.Model):
    id=models.AutoField(primary_key=True)
    order=models.ForeignKey(order, on_delete=models.CASCADE,related_name='orderitems')
    item=models.ForeignKey(item, on_delete=models.CASCADE,related_name='orderitems')
    quantity=models.PositiveIntegerField(default=1)