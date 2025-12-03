from rest_framework import serializers
from .models import Product
# from categories.serializers import CategorySerializer

# class ProductListSerializer(serializers.Serializer):
#     id = serializers.IntegerField()
#     name = serializers.CharField(max_length=200)
#     slug = serializers.SlugField()
#     price = serializers.DecimalField(max_digits=10, decimal_places=2)

class ProductSerializer(serializers.ModelSerializer):
    category = serializers.CharField(source= "category.name", read_only=True)

    class Meta:
        model = Product
        fields = ["id", "name", "slug", "price", "category"]


class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["name", "slug", "price", "category","stock","description"]

class ProductUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["name","description", "slug", "stock", "price", "category", "isHome", "isActive"]

class ProductDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        # fields = "__all__"
        exclude = ["isHome", "isActive"]