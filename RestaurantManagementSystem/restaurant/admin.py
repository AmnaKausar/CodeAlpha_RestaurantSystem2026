from django.contrib import admin
from .models import MenuItem, Inventory, Table, Order, Reservation

admin.site.register(MenuItem)
admin.site.register(Inventory)
admin.site.register(Table)
admin.site.register(Order)
admin.site.register(Reservation)