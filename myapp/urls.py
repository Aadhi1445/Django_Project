
from django.urls import path
from django.http import HttpResponse
from myapp import views

urlpatterns = [
    path('home',views.home,name='home'),
    path('about',views.about,name='about'),
    path('product/<int:id>',views.get_product,name='product_name'),
]
