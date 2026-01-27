from rest_framework import serializers
from apps.shops.models import Shop, CompanyShopContract
from apps.companies.models import Company


class ShopCreateSerializer(serializers.ModelSerializer):
    contract_date = serializers.DateField(write_only=True)

    class Meta:
        model = Shop
        fields = (
            "name",
            "address",
            "phone",
            "contract_date",
        )

    def create(self, validated_data):
        contract_date = validated_data.pop("contract_date")
        user = self.context["request"].user

        company = Company.objects.get(manager=user)

        shop = Shop.objects.create(**validated_data)

        CompanyShopContract.objects.create(
            company=company,
            shop=shop,
            contract_date=contract_date,
        )

        return shop

class ShopListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shop
        fields = ("id", "name", "address", "phone")