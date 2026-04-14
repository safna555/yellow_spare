from django.shortcuts import render, get_object_or_404
from .models import Product, Blog, Popular


def home(request):
    popular_products = Popular.objects.select_related('product')[:4]
    blogs = Blog.objects.all().order_by('-created_at')[:3]

    return render(request, 'core/index-4.html', {
        'popular_products': popular_products,
        'blogs': blogs
    })


def about(request):
    return render(request, 'core/about.html')


def products(request):
    context = {
        'foton_products': Product.objects.filter(brand='foton'),
        'maxus_products': Product.objects.filter(brand='maxus'),
        'jetour_products': Product.objects.filter(brand='jetour'),
        'changan_products': Product.objects.filter(brand='changan'),
        'spare_products': Product.objects.filter(brand='spare'),
    }
    return render(request, 'core/product.html', context)


def blog(request):
    blogs = Blog.objects.all().order_by('-created_at')
    return render(request, 'core/blog.html', {'blogs': blogs})


def contact(request):
    return render(request, 'core/contact.html')


def product_details(request, slug):
    product = get_object_or_404(Product, slug=slug)

    images = [
        product.image1,
        product.image2,
        product.image3,
        product.image4,
        product.image5,
    ]

    return render(request, 'core/product-details.html', {
        'product': product,
        'images': images
    })