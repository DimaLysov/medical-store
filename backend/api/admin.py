from django.contrib import admin
from django.apps import apps
from api.models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    readonly_fields = ('order_date',)


for model in apps.get_app_config('api').get_models():
    if not admin.site.is_registered(model):
        admin.site.register(model)
