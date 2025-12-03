from .models import Product,Customer
from django import forms


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['customer','date', 'product_name', 'price', 'is_paid']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }
        
class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'number']
