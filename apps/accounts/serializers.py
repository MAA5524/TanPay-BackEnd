# apps/accounts/serializers.py
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from apps.accounts.models import User
from apps.companies.models import Employee


class EmployeeRegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    phone = serializers.CharField()
    email = serializers.EmailField(required=False)
    password = serializers.CharField(write_only=True)

    def create(self, validated_data):
        phone = validated_data["phone"]

        employee = Employee.objects.filter(
            user__phone=validated_data["phone"]
        ).first()

        if not employee:
            raise serializers.ValidationError(
                "شما توسط هیچ شرکتی به عنوان کارمند ثبت نشده‌اید."
            )

        user = User.objects.create_user(
            username=validated_data["username"],
            first_name=validated_data["first_name"],
            last_name=validated_data["last_name"],
            phone=phone,
            email=validated_data.get("email"),
            password=validated_data["password"],
            role="employee"
        )

        employee.user = user
        employee.save()

        refresh = RefreshToken.for_user(user)

        return {
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        }

class MeSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    username = serializers.CharField()
    email = serializers.CharField()
    phone = serializers.CharField()
    role = serializers.CharField()

    company = serializers.CharField(required=False)
    credit_limit = serializers.DecimalField(
        max_digits=12, decimal_places=2, required=False
    )
    wallet_balance = serializers.DecimalField(
        max_digits=12, decimal_places=2, required=False
    )