from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import UserProfile

class AccountsViewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="securepassword123")
        self.client = Client()

    def test_dashboard_authenticated(self):
        self.client.login(username="testuser", password="securepassword123")
        resp = self.client.get(reverse('dashboard'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "testuser")
        self.assertContains(resp, "Full Fellow")

    def test_dashboard_redirects_unauthenticated(self):
        resp = self.client.get(reverse('dashboard'))
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/account/login/', resp.url)

    def test_login_and_logout(self):
        resp = self.client.get(reverse('login'))
        self.assertEqual(resp.status_code, 200)

        resp = self.client.get(reverse('logout'))
        self.assertEqual(resp.status_code, 302)
