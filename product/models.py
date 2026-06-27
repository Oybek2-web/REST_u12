from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=300)
    price = models.IntegerField()
    quantity = models.IntegerField()
    scale = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)