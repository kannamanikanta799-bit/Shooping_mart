from django.shortcuts import render
from .models import Product,Customer
from .forms import ProductForm
from django.db.models import Sum



# Create your views here.

def home(request):
    products=Product.objects.all().order_by('-date')
    
    context={
        'products':products,
        
    }
    return render(request, 'store/home.html',context)

def add_product(request):
    
    filled_form=ProductForm(request.POST or None)
    if filled_form.is_valid():
        filled_form.save()
        # Get customer phone number
        

        
        return render(request, 'store/add_product.html',{'form':ProductForm(),'message':'Product added successfully'})
    return render(request, 'store/add_product.html',{'form':filled_form})
    
    
def edit_product(request,id):
    
    product=Product.objects.get(id=id)
    filled_form=ProductForm(request.POST or None,instance=product)
    if filled_form.is_valid():
        filled_form.save()
        return render(request,'store/edit_product.html',{'form':filled_form,'message':'Product updated successfully'})
    return render(request,'store/edit_product.html',{'form':filled_form})

# def delete_product(request,id):
#     product=Product.objects.get(id=id)
#     product.delete()
    
#     context={
        
#         'message':'Product deleted successfully'
#     }
#     return render(request,'store/home.html',context)
        
def add_customer(request):
    if request.method=='POST':
        name=request.POST['name']
        number=request.POST['number']
       
        Customer.objects.create(name=name,number=number)
        return render(request,'store/add_customer.html',{'message':'Customer added successfully'})
    return render(request,'store/add_customer.html')

def customer_list(request):
    customers=Customer.objects.all().order_by('name')
    context={
        'customers':customers
    }
    return render(request,'store/customer_list.html',context)

def edit_customer(request,id):
    customer=Customer.objects.get(id=id)
    if request.method=='POST':
        name=request.POST.get('name')
        number=request.POST.get('number')
       
        customer.name=name
        customer.number=number
        customer.save()
        return render(request,'store/edit_customer.html',{'customer':customer,'message':'Customer updated successfully'})
    return render(request,'store/edit_customer.html',{'customer':customer})

def delete_customer(request,id):
    customer=Customer.objects.get(id=id)
    customer.delete()
    
    context={
        
        'message':'Customer deleted successfully'
    }
    return render(request,'store/customer_list.html',context)



def customer_details(request,id):
    customers=Customer.objects.get(id=id)
    products=Product.objects.filter(customer=customers).order_by('-date')
    total_price = products.aggregate(Sum('price'))['price__sum'] or 0
    total_paid = products.aggregate(Sum('is_paid'))['is_paid__sum'] or 0

    balance = total_price - total_paid
       
    
    context={
        'customers':customers,
        'products':products,
        'total_price':total_price,
        'total_paid':total_paid,
        'balance':balance,
        
    }
    return render(request,'store/customer_details.html',context)




