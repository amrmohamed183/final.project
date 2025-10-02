from django.shortcuts import render,redirect
from .models import customer
# Create your views here.

def all_customers(request):
    all=customer.objects.all()
    q= request.GET.get('q')
    return render(request,'all_customers.html',context={'customers':all})


def create_customers(request):
    if request.method=='POST':
        name=request.POST['name']
        phone=request.POST['phone']
        email=request.POST.get('email','')
        customer.objects.create(name=name,phone=phone,email=email)
        return redirect('all_cc')
    return render(request,'create_customers.html')



def delete_customer(request,id):
    customer.objects.get(id=id).delete()
    return redirect('all_cc')


def edit_customer(request,id):
    objj=customer.objects.get(id=id)
    if request.method=='POST':
        objj.name=request.POST['name']
        objj.phone=request.POST['phone']
        objj.email=request.POST.get('email','')
        objj.save()
        return redirect('all_cc')
    return render(request,'edit_customer.html',context={'customerr':objj})
