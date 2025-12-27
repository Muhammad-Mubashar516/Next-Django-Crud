from rest_framework import viewsets, filters # 👈 'filters' import kiya
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer

    # 👇 SEARCH KA JADOO
    # Yeh line Django ko batati hai ke Search feature on karo
    filter_backends = [filters.SearchFilter]
    
    # Kin cheezon mein dhoondna hai? (Naam mein aur Description mein)
    search_fields = ['name', 'description', 'category']