from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
import requests

def product_list(request):
    q = request.GET.get('q')
    products = Product.objects.all()

    if q:
        products = products.filter(title__icontains=q)

    # Paginación: 12 por página
    paginator = Paginator(products, 12)
    page = request.GET.get('page')
    products = paginator.get_page(page)

    return render(request, "products/product_list.html", {"products": products})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "products/product_detail.html", {"product": product})


def product_create(request):
    from .forms import ProductForm
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "products/product_form.html", {"form": form})


def fetch_pokemon(request):
    limit = request.GET.get("limit", 10)
    url = f"https://pokeapi.co/api/v2/pokemon?limit={limit}"
    response = requests.get(url)
    data = response.json()

    for poke in data['results']:
        detail = requests.get(poke['url']).json()
        name = detail['name']
        image = detail['sprites']['front_default']
        abilities = ", ".join([a['ability']['name'] for a in detail['abilities']])
        price = detail['id']

        if not Product.objects.filter(title=name).exists():
            Product.objects.create(
                title=name,
                description=f"Habilidades: {abilities}",
                price=price,
                image=image
            )

    return redirect("product_list")
