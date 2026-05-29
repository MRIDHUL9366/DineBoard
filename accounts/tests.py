from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from django.conf import settings

User = get_user_model()

class AccountsTestCase(APITestCase):
    def setUp(self):
        self.admin_user = User.objects.create_user(
            username='testadmin',
            email='testadmin@example.com',
            password='testpassword123',
            role='admin'
        )
        self.customer_user = User.objects.create_user(
            username='testcustomer',
            email='testcustomer@example.com',
            password='testpassword123',
            role='customer'
        )
        self.login_url = reverse('login')
        self.me_url = reverse('me')
        self.register_url = reverse('register')
        self.logout_url = reverse('logout')

    def test_register_user(self):
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'newpassword123',
            'role': 'customer'
        }
        response = self.client.post(self.register_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.filter(username='newuser').exists(), True)

    def test_login_successful_sets_cookies(self):
        data = {
            'username': 'testadmin',
            'password': 'testpassword123'
        }
        response = self.client.post(self.login_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Verify HttpOnly cookies are set
        self.assertIn(settings.JWT_AUTH_COOKIE, self.client.cookies)
        self.assertIn(settings.JWT_AUTH_REFRESH_COOKIE, self.client.cookies)
        
        # Verify access token is HttpOnly
        self.assertTrue(self.client.cookies[settings.JWT_AUTH_COOKIE]['httponly'])

    def test_get_current_user_with_cookie(self):
        # Log in first
        self.client.login(username='testadmin', password='testpassword123')
        data = {
            'username': 'testadmin',
            'password': 'testpassword123'
        }
        login_response = self.client.post(self.login_url, data)
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        
        # Make request to 'me' endpoint
        response = self.client.get(self.me_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], 'testadmin')
        self.assertEqual(response.data['role'], 'admin')

    def test_logout_clears_cookies(self):
        # Log in first
        login_data = {
            'username': 'testadmin',
            'password': 'testpassword123'
        }
        self.client.post(self.login_url, login_data)
        
        # Log out
        response = self.client.post(self.logout_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Check that cookies are cleared or deleted (max-age=0 or value='')
        self.assertEqual(self.client.cookies[settings.JWT_AUTH_COOKIE].value, '')
        self.assertEqual(self.client.cookies[settings.JWT_AUTH_REFRESH_COOKIE].value, '')
