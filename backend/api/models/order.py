from django.db import models

from api.models import Client


class Order(models.Model):
    STATUS_CHOICES = [
        ('В обработке', 'В обработке'),
        ('Оплачен', 'Оплачен'),
        ('Доставлен', 'Доставлен'),
        ('Отменён', 'Отменён'),
    ]

    order_date = models.DateField(auto_now_add=True, verbose_name='Дата заказа')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='В обработке', verbose_name='Статус')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='Общая сумма')
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='orders', verbose_name='Клиент')

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-id']

    def __str__(self):
        return f'Заказ #{self.id}'
