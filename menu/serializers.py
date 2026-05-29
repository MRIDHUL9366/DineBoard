from rest_framework import serializers
from .models import MenuItem
from categories.models import Category
from categories.serializers import CategorySerializer

class MenuItemSerializer(serializers.ModelSerializer):
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True
    )
    category = CategorySerializer(read_only=True)

    class Meta:
        model = MenuItem
        fields = [
            'id', 'name', 'description', 'price', 'image', 
            'is_available', 'is_featured', 'category_id', 'category',
            'created_at', 'updated_at'
        ]
