from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Order, OrderItem


@admin.register(Order)
class OrderAdmin(ModelAdmin):
    list_display = ('employee', 'shop', 'total_price', 'status')

@admin.register(OrderItem)
class OrderItemAdmin(ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'price')