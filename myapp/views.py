from django.http import HttpResponse
from django.shortcuts import render

from myapp.models import Product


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

