from django.shortcuts import render,redirect
from .models import item
from customers.views import *
from customers.urls import *
from orders.urls import *

# Create your views here.


def menu_add(request):
    if request.method == 'POST':
        name=request.POST['name']
        price=request.POST['price']
        description=request.POST.get('description','')
        item.objects.create(name=name,price=price,description=description)
        return redirect('item_list')
    return render(request, 'add.html')


def item_list(request):
    all=item.objects.all()

    return render(request,'item_list.html',context={'items':all})


def update_item(request,id):
    obj=item.objects.get(id=id)
    if request.method == 'POST':
        obj. name=request.POST['name']
        obj.price=request.POST['price']
        obj.description=request.POST.get('description','')
        obj.save()
        return redirect('item_list')
    return render(request,'update.html',context={'item':obj})

def delete(request,id):

    item.objects.get(id=id).delete()    
    return redirect('item_list')
    