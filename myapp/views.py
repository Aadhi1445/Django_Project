from django.http import HttpResponse
from django.shortcuts import render, redirect

from myapp.models import Product,ProductForm


# Create your views here.
def home(request):
    p1=Product.objects.all()
    return render(request,'home.html',{'Products':p1})
    # p1=Product.objects.get(id=1)
    # return HttpResponse(f' Product ID1: "{p1}"')
    # return render(request,'home.html',{'Product1':p1})
def about(request):
    return HttpResponse("About")

def get_product(request,id):
    product=Product.objects.get(id=id)
    return render(request,'product.html',{'p':product})

def add_product(request):
    form=ProductForm()
    if request.method=="POST":
        form=ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request,'form.html',{'form':form})

def edit_product(request,id):
    product=Product.objects.get(id=id)
    form=ProductForm(instance=product)
    if request.method=="POST":
        form=ProductForm(request.POST,instance=product)
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request,'form.html',{'form':form})

def delete_product(request,id):
    product=Product.objects.get(id=id)
    product.delete()
    return redirect('home')

