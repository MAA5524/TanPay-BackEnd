# apps/companies/views.py

from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from apps.core.permissions import IsCompanyManager
from apps.shops.models import Shop
from .serializers import CompanyRegisterSerializer, EmployeeCreateSerializer, EmployeeCreditIncreaseSerializer

class CompanyRegisterView(generics.CreateAPIView):
    serializer_class = CompanyRegisterSerializer
    permission_classes = [permissions.AllowAny]
    
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if not serializer.is_valid():
            print(serializer.errors)
            return Response(serializer.errors, status=400)

        self.perform_create(serializer)
        return Response(serializer.data, status=201)

class EmployeeCreateView(generics.CreateAPIView):
    serializer_class = EmployeeCreateSerializer
    permission_classes = [IsCompanyManager]
    
class EmployeeDeleteView(generics.DestroyAPIView):
    permission_classes = [IsCompanyManager]
    lookup_url_kwarg = "employee_id"

    def get_queryset(self):
        company = Company.objects.get(manager=self.request.user)
        return Employee.objects.filter(company=company)
    
class EmployeeCreditIncreaseView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = EmployeeCreditIncreaseSerializer(
            data=request.data,
            context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        employee = serializer.save()

        return Response({
            "message": "Employee credit increased successfully.",
            "employee_id": employee.id,
            "new_credit_limit": employee.credit_limit,
        })