# apps/accounts/views.py
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import EmployeeRegisterSerializer, MeSerializer


User = get_user_model()

class EmployeeRegisterView(generics.CreateAPIView):
    serializer_class = EmployeeRegisterSerializer
    permission_classes = [permissions.AllowAny]

class LoginView(TokenObtainPairView):
    permission_classes = [permissions.AllowAny]

class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            token = RefreshToken(refresh_token)
            token.blacklist()

            return Response(
                {"detail": "Successfully logged out"},
                status=status.HTTP_205_RESET_CONTENT
            )
        except Exception:
            return Response(
                {"detail": "Invalid token"},
                status=status.HTTP_400_BAD_REQUEST
            )


        return Response(MeSerializer(data).data)
    
class MeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user

        data = {
            "id": user.id,
            "username": user.username,
            "phone": user.phone,
            "email": user.email,
            "role": user.role,
        }

        # اگر employee بود اطلاعات شرکت و کیف پول را بده
        if user.role == 'employee' and hasattr(user, 'employee'):
            employee = user.employee
            wallet = employee.wallet

            data.update({
                "company": employee.company.name,
                "credit_limit": employee.credit_limit,
                "wallet_balance": wallet.balance,
            })

        return Response(MeSerializer(data).data)