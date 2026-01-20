from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Shop, Product, CompanyShopContract


@admin.register(Shop)
class ShopAdmin(ModelAdmin):
    list_display = ('name', 'phone', 'is_active')

@admin.register(Product)
class ProductAdmin(ModelAdmin):
    list_display = ('name', 'price', 'stock', 'is_available')
    
@admin.register(CompanyShopContract)
class CompanyShopContractAdmin(ModelAdmin):
    list_display = ('company', 'shop', 'contract_date', 'is_active')