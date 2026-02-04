from django.shortcuts import render
from adminapp.models import Product


def collections(request):
    products = Product.objects.all()
    return render(request, 'main/collections.html', {'products': products})


def home(request):
    # Show a few featured products on the homepage
    featured = Product.objects.all()[:6]
    return render(request, 'main/home.html', {'featured': featured})