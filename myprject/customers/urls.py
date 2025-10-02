from django.urls import path
from . views import *

urlpatterns = [

path('create_customer/',create_customers,name='create_c'),
path('all_customers/',all_customers,name='all_cc'),
path('delete_customers/<int:id>/',delete_customer,name='delete_c'),

path('edit_customers/<int:id>/',edit_customer,name='edit_c'),




]