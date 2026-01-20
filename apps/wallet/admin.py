from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Wallet, Transaction


@admin.register(Wallet)
class WalletAdmin(ModelAdmin):
    list_display = ('employee', 'balance')

@admin.register(Transaction)
class TransactionAdmin(ModelAdmin):
    list_display = ('wallet', 'amount', 'type')