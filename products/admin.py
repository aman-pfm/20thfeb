from django.contrib import admin
from .models import Product

class ProductManager(admin.ModelAdmin):
    list_display=('name', 'price', 'stock')
    search_fields=('name',)
    # ordering=('created_at',)

admin.site.register(Product, ProductManager)

# Register your models here.

