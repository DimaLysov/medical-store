from django.db import models

from api.models import Product, Order


class OrderItem(models.Model):
    quantity = models.IntegerField(verbose_name='Количество')
    price_at_sale = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена на момент продажи')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='order_items', verbose_name='Товар')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='Заказ')

    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Состав заказа'

    def __str__(self):
        return f'{self.product.name} x{self.quantity}'
