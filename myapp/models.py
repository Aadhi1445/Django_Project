from django.db import models
from django import forms
# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=100)
    cat_description=models.TextField()
    def __str__(self):
        return self.name

class Product(models.Model):
    name=models.CharField(max_length=100)
    price=models.FloatField()
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    def __str__(self):
        return self.name

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        # fields = ('name','price','category')
        fields = "__all__"



