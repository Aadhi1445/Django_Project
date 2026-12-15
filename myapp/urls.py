
from django.urls import path
from django.http import HttpResponse
from myapp import views



urlpatterns = [
    # path('home',views.home,name='home'),
    path('home',views.HomeView.as_view(),name='home'),
    # path('about',views.about,name='about'),
    # path('product/<int:id>',views.get_product,name='product_name'),
    path('product/<int:id>',views.ProductDetailView.as_view(),name='product_name'),
    # path('add_product',views.add_product,name="add_product"),
    path('add_product',views.ProductCreateView.as_view(),name='add_product'),
    # path('edit_product/<int:id>',views.edit_product,name='edit_product'),
    path('edit_product/<int:id>',views.ProductUpdateView.as_view(),name='edit_product'),
    # path('delete_product/<int:id>',views.delete_product,name='delete_product'),
    path('delete_product/<int:id>',views.ProductDeleteView.as_view(),name='delete_product'),
]
