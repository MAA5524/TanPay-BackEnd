from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Company, Employee


@admin.register(Company)
class CompanyAdmin(ModelAdmin):
    list_display = ('name', 'national_id', 'phone')

@admin.register(Employee)
class EmployeeAdmin(ModelAdmin):
    list_display = ('user', 'credit_limit')