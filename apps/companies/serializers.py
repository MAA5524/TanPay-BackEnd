# apps/companies/serializers.py
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from apps.accounts.models import User
from apps.companies.models import Company, Employee
from apps.shops.models import Shop


class CompanyRegisterSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(write_only=True)
    national_id = serializers.CharField(write_only=True)
    company_phone = serializers.CharField(write_only=True)
    address = serializers.CharField(write_only=True)

    access = serializers.SerializerMethodField()
    refresh = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = (
            "username",
            "password",
            "phone",
            "email",
            "first_name",
            "last_name",
            "company_name",
            "national_id",
            "company_phone",
            "address",
            "access",
            "refresh",
        )
        extra_kwargs = {
            "password": {"write_only": True}
        }

    def get_access(self, obj):
        return obj.access

    def get_refresh(self, obj):
        return obj.refresh
    
    def validate_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("شماره تماس باید فقط شامل عدد باشد.")

        if len(value) != 11:
            raise serializers.ValidationError("شماره تماس باید دقیقاً ۱۱ رقم باشد.")

        return value

    def validate_national_id(self, value):
        if Company.objects.filter(national_id=value).exists():
            raise serializers.ValidationError(
                "شرکتی با این شناسه ملی قبلاً ثبت شده است."
            )
        return value

    def create(self, validated_data):
        company_name = validated_data.pop("company_name")
        national_id = validated_data.pop("national_id")
        company_phone = validated_data.pop("company_phone")
        address = validated_data.pop("address")
        password = validated_data.pop("password")

        user = User.objects.create_user(
            **validated_data,
            password=password,
            role="company_manager",
        )

        Company.objects.create(
            manager=user,
            name=company_name,
            national_id=national_id,
            phone=company_phone,
            address=address,
        )

        return user


    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)

        return {
            "id": instance.id,
            "username": instance.username,
            "phone": instance.phone,
            "email": instance.email,
            "first_name": instance.first_name,
            "last_name": instance.last_name,

            "company": {
                "id": instance.company.id,
                "name": instance.company.name,
                "national_id": instance.company.national_id,
                "phone": instance.company.phone,
                "address": instance.company.address,
            },

            "access": str(refresh.access_token),
            "refresh": str(refresh),
        }
        
class EmployeeCreateSerializer(serializers.Serializer):
    username = serializers.CharField()
    phone = serializers.CharField(max_length=11)
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    credit_limit = serializers.DecimalField(max_digits=12, decimal_places=2)

    def validate_phone(self, value):
        if not value.isdigit() or len(value) != 11:
            raise serializers.ValidationError("شماره تلفن نامعتبر است")
        return value

    def create(self, validated_data):
        request = self.context["request"]
        manager = request.user

        company = Company.objects.get(manager=manager)

        phone = validated_data["phone"]

        user, created = User.objects.get_or_create(
            phone=phone,
            defaults={
                "username": validated_data["username"],
                "first_name": validated_data["first_name"],
                "last_name": validated_data["last_name"],
                "role": "employee",
            }
        )

        if Employee.objects.filter(user=user, company=company).exists():
            raise serializers.ValidationError("این کاربر قبلاً کارمند این شرکت است")

        employee = Employee.objects.create(
            user=user,
            company=company,
            credit_limit=validated_data["credit_limit"],
        )

        return employee

class EmployeeCreditIncreaseSerializer(serializers.Serializer):
    employee_id = serializers.IntegerField()
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)

    def validate(self, attrs):
        request = self.context["request"]
        manager = request.user

        if manager.role != "company_manager":
            raise serializers.ValidationError("Only company manager can increase credit.")

        try:
            employee = Employee.objects.select_related("company").get(
                id=attrs["employee_id"],
                company__manager=manager,
                is_active=True
            )
        except Employee.DoesNotExist:
            raise serializers.ValidationError("Employee not found for this company.")

        if employee.credit_limit >= 1000:
            raise serializers.ValidationError(
                "Employee credit is not below 1000. Cannot increase yet."
            )

        attrs["employee"] = employee
        return attrs

    def save(self, **kwargs):
        employee = self.validated_data["employee"]
        amount = self.validated_data["amount"]

        employee.credit_limit += amount
        employee.save()

        return employee