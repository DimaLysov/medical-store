from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, mixins
from api.models import Category
from api.serializers import CategorySerializer

@extend_schema(tags=['Category'])
class CategoryViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
