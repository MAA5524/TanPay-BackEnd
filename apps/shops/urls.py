from django.urls import path
from .views import ShopCreateView, CompanyShopsListView

urlpatterns = [
    path("create/", ShopCreateView.as_view(), name="shop-create"),
    path("my-shops/", CompanyShopsListView.as_view(), name="company-shops"),
]
