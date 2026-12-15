from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import DetailView, CreateView, UpdateView,ListView,DeleteView
from django.urls import reverse_lazy
from myapp.models import Product,ProductForm

# generics
#  detailview,listview
# listview   dispatch method

class HomeView(ListView):
    model=Product
    template_name='home.html'
    context_object_name='products'

class ProductDetailView(DetailView):
    model=Product
    template_name='product.html'
    context_object_name='p'
    pk_url_kwarg='id'

class ProductCreateView(CreateView):
    model=Product
    template_name='form.html'
    form_class=ProductForm
    success_url='home' # myapp/home
    context_object_name = 'form'

class ProductUpdateView(UpdateView):
    model=Product
    template_name='form.html'
    form_class=ProductForm
    context_object_name = 'form'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('home')

class ProductDeleteView(DeleteView):
    model=Product
    pk_url_kwarg = 'id'
    context_object_name = 'prod'
    success_url=reverse_lazy('home')
    template_name = 'delete.html'









# Create your views here. Functions based viewsss
# def home(request):
#     p1=Product.objects.all()
#     return render(request,'home.html',{'Products':p1})
#     # p1=Product.objects.get(id=1)
#     # return HttpResponse(f' Product ID1: "{p1}"')
#     # return render(request,'home.html',{'Product1':p1})
# def about(request):
#     return HttpResponse("About")
#
# def get_product(request,id):
#     product=Product.objects.get(id=id)
#     return render(request,'product.html',{'p':product})
#
# def add_product(request):
#     form=ProductForm()
#     if request.method=="POST":
#         form=ProductForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('home')
#     return render(request,'form.html',{'form':form})
#
# def edit_product(request,id):
#     product=Product.objects.get(id=id)
#     form=ProductForm(instance=product)
#     if request.method=="POST":
#         form=ProductForm(request.POST,instance=product)
#         if form.is_valid():
#             form.save()
#             return redirect('home')
#     return render(request,'form.html',{'form':form})
#
# def delete_product(request,id):
#     product=Product.objects.get(id=id)
#     product.delete()
#     return redirect('home')

