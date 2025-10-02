from django.urls import path
from . views import *

urlpatterns = [

path('create_order/',createorder,name='create_orders'),
path('order_details/<int:id>/',order_detail,name='order_details'),
path('all_orders/',all_orders,name='all_orders'),
path('update_order/<int:id>/',update_order,name='update_order'),
path('delete_order/<int:id>/',delete_order,name='delete_order'),



]