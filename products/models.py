from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=200),
    description= models.TextField(blank=True),
    price=models.DecimalField(max_digits=5, decimal_places=2),
    stock=models.IntegerField(),
    created_at=models.DateTimeField(auto_now_add=True),
    updated_at=models.DateTimeField(auto_now=True)

    @property
    def tax(self):
        return self.price*0.3

