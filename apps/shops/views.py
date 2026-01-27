from rest_framework import generics
from apps.shops.models import Shop
from apps.companies.models import Company
from apps.core.permissions import IsCompanyManager
from apps.shops.serializers import ShopCreateSerializer, ShopListSerializer


class ShopCreateView(generics.CreateAPIView):
    queryset = Shop.objects.all()
    serializer_class = ShopCreateSerializer
    permission_classes = [IsCompanyManager]

class CompanyShopsListView(generics.ListAPIView):
    serializer_class = ShopListSerializer
    permission_classes = [IsCompanyManager]

    def get_queryset(self):
        user = self.request.user
        company = Company.objects.get(manager=user)

        return Shop.objects.filter(
            contracts__company=company,
            contracts__is_active=True,
        ).distinct()