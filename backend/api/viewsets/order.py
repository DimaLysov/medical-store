from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, mixins, status
from rest_framework.decorators import action
from rest_framework.response import Response
from api.models import Order
from api.serializers import OrderSerializer, OrderListSerializer

@extend_schema(tags=['Order'])
class OrderViewSet(mixins.ListModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = Order.objects.all()

    def get_serializer_class(self):
        if self.action == 'create':
            return OrderSerializer
        return OrderListSerializer

    def create(self, request, *args, **kwargs):
        serializer = OrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = serializer.save()
        return Response(OrderListSerializer(order).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'], url_path='cancel')
    def cancel(self, request, pk=None):
        order = self.get_object()
        if order.status == 'Отменён':
            return Response({'error': 'Заказ уже отменён'}, status=status.HTTP_400_BAD_REQUEST)
        if order.status == 'Доставлен':
            return Response({'error': 'Нельзя отменить доставленный заказ'}, status=status.HTTP_400_BAD_REQUEST)
        for item in order.items.select_related('product').all():
            item.product.stock += item.quantity
            item.product.save()
        order.status = 'Отменён'
        order.save()
        return Response(OrderListSerializer(order).data)
