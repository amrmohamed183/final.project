from django.urls import path
from . views import *

urlpatterns = [

path('add/',menu_add,name='menu_add'),
path('',item_list ,name='item_list'),
path('update/<int:id>/', update_item,name='update_list'),
path('delete/<int:id>/', delete,name='delete1'),




]