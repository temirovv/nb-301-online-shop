from rest_framework.routers import DefaultRouter

from .views import BannerModelViewSet, CategoryModelViewSet, BrandModelViewSet


router = DefaultRouter()
router.register('banners', BannerModelViewSet, basename='banner')
router.register('categories', CategoryModelViewSet, basename='category')
router.register('brands', BrandModelViewSet, basename='brand')

urlpatterns = router.urls
