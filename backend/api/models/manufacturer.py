from django.db import models


class Manufacturer(models.Model):
    company_name = models.CharField(max_length=100, verbose_name='Название компании')
    country = models.CharField(max_length=50, verbose_name='Страна')

    class Meta:
        verbose_name = 'Производитель'
        verbose_name_plural = 'Производители'

    def __str__(self):
        return self.company_name
