from django.db import models


class Client(models.Model):
    full_name = models.CharField(max_length=100, verbose_name='ФИО')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    email = models.CharField(max_length=100, verbose_name='Email')
    delivery_address = models.CharField(max_length=255, verbose_name='Адрес доставки')

    class Meta:
        verbose_name = 'Клиент'
        verbose_name_plural = 'Клиенты'

    def __str__(self):
        return self.full_name
