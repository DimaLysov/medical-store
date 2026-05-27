from rest_framework.routers import DefaultRouter
from .viewsets import CategoryViewSet, ProductViewSet, OrderViewSet, CartViewSet

router = DefaultRouter()
router.register('category', CategoryViewSet)
router.register('product', ProductViewSet)
router.register('order', OrderViewSet)
router.register('cart', CartViewSet)

urlpatterns = router.urls
