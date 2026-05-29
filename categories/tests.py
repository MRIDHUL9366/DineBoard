from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.conf import settings
from django.contrib.auth import get_user_model
from categories.models import Category

User = get_user_model()

class CategoriesTestCase(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_user(
            username='testadmin', email='testadmin@example.com', password='password123', role='admin'
        )
        self.customer = User.objects.create_user(
            username='testcustomer', email='testcustomer@example.com', password='password123', role='customer'
        )
        self.category = Category.objects.create(name='Appetizers', description='Start your meal')
        
    def authenticate_client(self, user):
        response = self.client.post(reverse('login'), {'username': user.username, 'password': 'password123'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Cookie is automatically placed in self.client.cookies by post request

    def test_list_categories_anonymous(self):
        response = self.client.get('/api/categories/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_category_admin(self):
        self.authenticate_client(self.admin)
        data = {'name': 'New Category', 'description': 'Description text'}
        response = self.client.post('/api/categories/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Category.objects.filter(name='New Category').exists(), True)

    def test_create_category_customer_denied(self):
        self.authenticate_client(self.customer)
        data = {'name': 'New Category Denied', 'description': 'Description text'}
        response = self.client.post('/api/categories/', data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
