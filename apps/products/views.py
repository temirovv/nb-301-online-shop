from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
from rest_framework.permissions import AllowAny
from django.db.models import Count

from .models import Banner, Category, Brand
from .serializers import BannerModelSerializer, CategoryModelSerializer, BrandModelSerializer


class BannerModelViewSet(ReadOnlyModelViewSet):
    queryset = Banner.objects.filter(is_active=True)
    serializer_class = BannerModelSerializer
    permission_classes = [AllowAny]


class CategoryModelViewSet(ReadOnlyModelViewSet):
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategoryModelSerializer
    permission_classes = [AllowAny]


class BrandModelViewSet(ReadOnlyModelViewSet):
    serializer_class = BrandModelSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return (
            Brand.objects.filter(is_active=True).annotate(
                products_count=Count('products')
            )
        )
