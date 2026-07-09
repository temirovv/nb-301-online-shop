from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import AllowAny

from .models import Banner
from .serializers import BannerModelSerializer


class BannerModelViewSet(ModelViewSet):
    queryset = Banner.objects.filter(is_active=True)
    serializer_class = BannerModelSerializer
    permission_classes = [AllowAny]
