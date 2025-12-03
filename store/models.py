from django.db import models
from django.utils import timezone
# Create your models here.

class Customer(models.Model):
    name=models.CharField(max_length=100)
    number=models.CharField(max_length=10)
    
    def __str__(self):
        return f"{self.name} "
class Product(models.Model):
    date=models.DateField(null=True,default=timezone.now)
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    product_name=models.CharField(max_length=100)
    price=models.IntegerField()
    is_paid=models.IntegerField()
    
    def __str__(self):
        return f"{self.date} - {self.customer.name} - {self.product_name} - {self.price} - {self.is_paid}"
    
    def balance(self):
        return self.price - self.is_paid