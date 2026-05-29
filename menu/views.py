from rest_framework import viewsets
from django.db.models import Q
from .models import MenuItem
from .serializers import MenuItemSerializer
from accounts.permissions import IsAdminUserOrReadOnly

class MenuItemViewSet(viewsets.ModelViewSet):
    serializer_class = MenuItemSerializer
    permission_classes = [IsAdminUserOrReadOnly]

    def get_queryset(self):
        queryset = MenuItem.objects.all()
        
        # Filtering parameters
        category_slug = self.request.query_params.get('category', None)
        search_query = self.request.query_params.get('search', None)
        is_featured = self.request.query_params.get('featured', None)
        is_available = self.request.query_params.get('available', None)
        
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
            
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) | 
                Q(description__icontains=search_query)
            )
            
        if is_featured is not None:
            queryset = queryset.filter(is_featured=is_featured.lower() == 'true')
            
        if is_available is not None:
            queryset = queryset.filter(is_available=is_available.lower() == 'true')
            
        return queryset
