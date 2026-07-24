from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.menu, name='menu'),
    path('tables/', views.tables, name='tables'),
    path('inventory/', views.inventory, name='inventory'),
     path('order/', views.place_order, name='place_order'),
    path('reserve/', views.reserve_table, name='reserve_table'),
]