from django.db import models

from api.models import Category, Manufacturer


class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    stock = models.IntegerField(default=0, verbose_name='Остаток на складе')
    expiry_date = models.DateField(verbose_name='Срок годности')
    is_sterile = models.BooleanField(default=False, verbose_name='Стерильный')
    description = models.TextField(blank=True, default='', verbose_name='Описание')
    image = models.ImageField(upload_to='images', default='images/img.png', verbose_name='Изображение')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name='Категория')
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.CASCADE, related_name='products', verbose_name='Производитель')

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'

    def __str__(self):
        return self.name
