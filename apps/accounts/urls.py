from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import EmployeeRegisterView, LoginView, LogoutView, MeView

urlpatterns = [
    path('register/', EmployeeRegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path('me/', MeView.as_view(), name='me'),
]
