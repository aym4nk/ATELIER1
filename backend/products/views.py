from .models import Product
from django.views.generic import ListView

class ProductsListView(ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'produits'