# apps/companies/urls.py
from django.urls import path
from .views import CompanyRegisterView, EmployeeCreateView, EmployeeDeleteView, EmployeeCreditIncreaseView

urlpatterns = [
    path("register/", CompanyRegisterView.as_view()),
    path("add-employees/", EmployeeCreateView.as_view(), name="employee-create"),
    path("employees/<int:employee_id>/", EmployeeDeleteView.as_view(), name="employee-delete"),
    path("employees/increase-credit/", EmployeeCreditIncreaseView.as_view(), name="employee-increase-credit"),

]
