from django.shortcuts import render, redirect, get_object_or_404
from .models import MenuItem, Table, Order, Reservation, Inventory


def menu(request):
    items = MenuItem.objects.all()
    return render(request, 'restaurant/menu.html', {'items': items})

def place_order(request):
    menu_item = MenuItem.objects.first()

    Order.objects.create(
        customer_name="Customer",
        menu_item=menu_item,
        quantity=1
    )

    inventory = Inventory.objects.first()
    if inventory and inventory.quantity > 0:
        inventory.quantity -= 1
        inventory.save()

    return redirect('menu')

def reserve_table(request):
    table = Table.objects.first()

    if table:
        if table.available:
            Reservation.objects.create(
                customer_name="Customer",
                table=table,
                reservation_time="2026-07-24 12:00:00"
            )
            table.available = False
            table.save()

    return redirect('tables')

def tables(request):
    tables = Table.objects.all()
    return render(request, 'restaurant/tables.html', {'table': tables})


def inventory(request):
    inventory = Inventory.objects.all()
    return render(request, 'restaurant/inventory.html', {'inventory': inventory})
