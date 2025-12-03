from django.urls import path

from .views import home,add_product,add_customer,customer_list,edit_customer,edit_product,delete_customer,customer_details
urlpatterns = [
    
    path('',home,name='home'),
    path('add-product/',add_product,name='add_product'),
    path('add-customer/',add_customer,name='add_customer'),
    path('all-customers/',customer_list,name='customer_list'),
    path('edit-customer/<int:id>/',edit_customer,name='edit_customer'),
    path('edit-product/<int:id>/',edit_product,name='edit_product'),
    path('delete-customer/<int:id>/',delete_customer,name='delete_customer'),
    # path('delete-product/<int:id>/',delete_product,name='delete_product'),
    path('customer-details/<int:id>/',customer_details,name='customer_details'),
    
    


]