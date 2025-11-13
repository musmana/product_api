from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    # Filters
    filter_backends = [SearchFilter, OrderingFilter]

    # Search (filtering)
    search_fields = ['name', 'category']

    # Ordering (sorting)
    ordering_fields = ['price', 'name']
