from django.shortcuts import render
from .models import Product, Category

def store_home(request):
    products = Product.objects.all()
    return render(request, 'home/index.html', {'products': products})

def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'home/product_detail.html', {'product': product})

def contact(request):
    return render(request, 'home/contact.html')

def privacy(request):
    return render(request, 'home/privacy.html')

def home(request):
    return render(request, 'home/index.html')