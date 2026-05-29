from rest_framework import serializers
from .models import Offer

class OfferSerializer(serializers.ModelSerializer):
    is_expired = serializers.BooleanField(read_only=True)

    class Meta:
        model = Offer
        fields = [
            'id', 'title', 'description', 'discount_percentage',
            'expiry_date', 'is_active', 'image', 'is_expired',
            'created_at', 'updated_at'
        ]
