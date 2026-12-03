
from django.urls import path
from django.http import HttpResponse
from myapp import views



urlpatterns = [
    path('home',views.home,name='home'),
    path('about',views.about,name='about'),
    path('product/<int:id>',views.get_product,name='product_name'),
    path('add_product',views.add_product,name="add_product"),
    path('edit_product/<int:id>',views.edit_product,name='edit_product'),
    path('delete_product/<int:id>',views.delete_product,name='delete_product'),
]
