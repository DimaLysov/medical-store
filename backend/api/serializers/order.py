from rest_framework import serializers
from api.models import Order, OrderItem, Client, CartItem
from .client import ClientSerializer


class OrderItemDetailSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'quantity', 'price_at_sale']


class OrderSerializer(serializers.Serializer):
    client = ClientSerializer()

    def validate(self, attrs):
        if not CartItem.objects.exists():
            raise serializers.ValidationError('Корзина пуста')
        return attrs

    def create(self, validated_data):
        client = Client.objects.create(**validated_data['client'])

        order = Order.objects.create(client=client, total_amount=0)
        total = 0

        for cart_item in CartItem.objects.select_related('product').all():
            product = cart_item.product
            price = product.price
            qty = cart_item.quantity
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=qty,
                price_at_sale=price,
            )
            product.stock -= qty
            product.save()
            total += price * qty

        order.total_amount = total
        order.save()

        CartItem.objects.all().delete()

        return order


class OrderListSerializer(serializers.ModelSerializer):
    client = ClientSerializer(read_only=True)
    items = OrderItemDetailSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'order_date', 'status', 'total_amount', 'client', 'items']
