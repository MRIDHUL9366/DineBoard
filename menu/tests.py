from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.conf import settings
from django.contrib.auth import get_user_model
from categories.models import Category
from menu.models import MenuItem

User = get_user_model()

class MenuTestCase(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_user(
            username='testadmin', email='testadmin@example.com', password='password123', role='admin'
        )
        self.customer = User.objects.create_user(
            username='testcustomer', email='testcustomer@example.com', password='password123', role='customer'
        )
        self.category_app = Category.objects.create(name='Appetizers', description='Start your meal')
        self.category_main = Category.objects.create(name='Mains', description='Main courses')
        
        self.item1 = MenuItem.objects.create(
            name='Garlic Bread',
            description='Warm garlic bread',
            price=5.99,
            category=self.category_app,
            is_available=True,
            is_featured=False
        )
        self.item2 = MenuItem.objects.create(
            name='Truffle Burger',
            description='Gourmet wagyu truffle burger',
            price=19.99,
            category=self.category_main,
            is_available=True,
            is_featured=True
        )

    def authenticate_client(self, user):
        response = self.client.post(reverse('login'), {'username': user.username, 'password': 'password123'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_list_all_items_anonymous(self):
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_filter_by_category(self):
        response = self.client.get('/api/menu/?category=appetizers')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], 'Garlic Bread')

    def test_filter_by_featured(self):
        response = self.client.get('/api/menu/?featured=true')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], 'Truffle Burger')

    def test_search_items(self):
        response = self.client.get('/api/menu/?search=wagyu')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], 'Truffle Burger')

    def test_create_menu_item_admin(self):
        self.authenticate_client(self.admin)
        data = {
            'name': 'Matcha Latte',
            'description': 'Ceremonial matcha milk',
            'price': 4.99,
            'category_id': self.category_app.id,
            'is_available': True,
            'is_featured': False
        }
        response = self.client.post('/api/menu/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(MenuItem.objects.filter(name='Matcha Latte').exists(), True)

    def test_create_menu_item_customer_denied(self):
        self.authenticate_client(self.customer)
        data = {
            'name': 'Matcha Latte',
            'description': 'Ceremonial matcha milk',
            'price': 4.99,
            'category_id': self.category_app.id
        }
        response = self.client.post('/api/menu/', data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
