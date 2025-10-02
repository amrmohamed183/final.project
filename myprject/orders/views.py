from django.shortcuts import render,redirect,get_object_or_404
from django.utils import timezone
from customers.models import customer
from .models import *
from menu.models import item
# Create your views here.




def createorder(request):
    if request.method == 'POST':
        cust=get_object_or_404(customer,id=request.POST['customer'])
        new_order=order.objects.create(custumer_name=cust.name,phone=cust.phone,created_at=timezone.now(),customerid=cust)
        selected_id=request.POST.getlist('items')
        items_qs=item.objects.filter(id__in=selected_id)
        for it in items_qs:
            qty=int(request.POST.get(f"quantity_{it.id}",1))
            orederitem.objects.create(order=new_order,item=it,quantity=qty)
        return redirect('order_details',id=new_order.id)
    customers=customer.objects.all()
    items=item.objects.all()
    return render(request,'create_order.html',context={'customers':customers,'items':items})
          

def order_detail(request, id):
    ord_obj = get_object_or_404(order, id=id)

    items_qs = orederitem.objects.filter(order=ord_obj).select_related('item')

    lines = []
    subtotal = 0
    for oi in items_qs:
        name = oi.item.name
        price = getattr(oi.item, 'price', 0) or 0
        qty = oi.quantity or 0
        line_total = price * qty
        subtotal += line_total
        lines.append({
            'name': name,
            'price': price,
            'qty': qty,
            'line_total': line_total,
        })

    tax = 0
    total = subtotal + tax

    context = {
        'order': ord_obj,
        'lines': lines,
        'subtotal': subtotal,
        'tax': tax,
        'total': total,
    }
    return render(request, 'order_detail.html', context)


def all_orders(request):
    orders = order.objects.all().order_by('-created_at')  
    return render(request, 'all_orders.html', {'orders':orders})


def update_order(request, id):
    ord_obj = get_object_or_404(order, id=id)

    if request.method == 'POST':
        
        orederitem.objects.filter(order=ord_obj).delete()

        
        selected_ids = request.POST.getlist("items")
        for it in item.objects.filter(id__in=selected_ids):
            qty = int(request.POST.get(f"quantity_{it.id}", 1))
            orederitem.objects.create(order=ord_obj, item=it, quantity=qty)

        return redirect('order_details', id=ord_obj.id)

    items_list = item.objects.all()
    selected_items = orederitem.objects.filter(order=ord_obj)

    return render(request, "update_order.html", {
        "order": ord_obj,
        "items": items_list,
        "selected_items": selected_items
    })


def delete_order(request, id):
    ord_obj = get_object_or_404(order, id=id)
    ord_obj.delete()
    return redirect('all_orders')