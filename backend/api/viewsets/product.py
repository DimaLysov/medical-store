from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, mixins
from rest_framework.decorators import action
from rest_framework.response import Response
from api.models import Product
from api.serializers import ProductSerializer, ProductListSerializer

@extend_schema(tags=['Product'])
class ProductViewSet(mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_serializer_context(self):
        # Без request DRF отдаёт относительный путь к image — фронт сам добавляет BASE_URL
        context = super().get_serializer_context()
        context.pop('request', None)
        return context

    @action(detail=False, url_path='by-category/(?P<category_id>[^/.]+)')
    def by_category(self, request, category_id=None):
        products = Product.objects.filter(category_id=category_id, stock__gt=0)
        serializer = ProductListSerializer(products, many=True)
        return Response(serializer.data)
