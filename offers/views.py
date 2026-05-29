from rest_framework import viewsets
from django.utils import timezone
from .models import Offer
from .serializers import OfferSerializer
from accounts.permissions import IsAdminUserOrReadOnly

class OfferViewSet(viewsets.ModelViewSet):
    serializer_class = OfferSerializer
    permission_classes = [IsAdminUserOrReadOnly]

    def get_queryset(self):
        # Admins can see all offers, customers/public can only see active and non-expired ones.
        user = self.request.user
        if user and user.is_authenticated and hasattr(user, 'is_admin_user') and user.is_admin_user():
            return Offer.objects.all()
        
        # Public / Customer view: is_active=True and expiry_date >= today
        today = timezone.now().date()
        return Offer.objects.filter(is_active=True, expiry_date__gte=today)
