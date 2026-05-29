from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.conf import settings
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
from offers.models import Offer

User = get_user_model()

class OffersTestCase(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_user(
            username='testadmin', email='testadmin@example.com', password='password123', role='admin'
        )
        self.customer = User.objects.create_user(
            username='testcustomer', email='testcustomer@example.com', password='password123', role='customer'
        )
        
        # Active, non-expired offer
        self.active_offer = Offer.objects.create(
            title='20% Off Mains',
            description='Weekend discount',
            discount_percentage=20,
            expiry_date=timezone.now().date() + timedelta(days=5),
            is_active=True
        )
        
        # Expired offer
        self.expired_offer = Offer.objects.create(
            title='Expired Promo',
            description='Past discount',
            discount_percentage=15,
            expiry_date=timezone.now().date() - timedelta(days=2),
            is_active=True
        )

        # Inactive offer
        self.inactive_offer = Offer.objects.create(
            title='Paused Promo',
            description='Inactive discount',
            discount_percentage=10,
            expiry_date=timezone.now().date() + timedelta(days=10),
            is_active=False
        )

    def authenticate_client(self, user):
        response = self.client.post(reverse('login'), {'username': user.username, 'password': 'password123'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_list_offers_anonymous_only_shows_active_unexpired(self):
        response = self.client.get('/api/offers/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Should only see the active, non-expired one
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], '20% Off Mains')

    def test_list_offers_admin_sees_all(self):
        self.authenticate_client(self.admin)
        response = self.client.get('/api/offers/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Admins see all three
        self.assertEqual(len(response.data), 3)

    def test_create_offer_admin(self):
        self.authenticate_client(self.admin)
        data = {
            'title': 'New Festive Offer',
            'description': 'Holiday special',
            'discount_percentage': 25,
            'expiry_date': (timezone.now().date() + timedelta(days=15)).strftime('%Y-%m-%d'),
            'is_active': True
        }
        response = self.client.post('/api/offers/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Offer.objects.filter(title='New Festive Offer').exists(), True)

    def test_create_offer_customer_denied(self):
        self.authenticate_client(self.customer)
        data = {
            'title': 'New Festive Offer Denied',
            'description': 'Holiday special',
            'discount_percentage': 25,
            'expiry_date': (timezone.now().date() + timedelta(days=15)).strftime('%Y-%m-%d'),
            'is_active': True
        }
        response = self.client.post('/api/offers/', data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
