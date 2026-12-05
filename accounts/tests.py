import os
from io import StringIO
from unittest.mock import patch
from django.core.management import call_command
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
        self.assertContains(resp, "Unlimited")

    def test_dashboard_redirects_unauthenticated(self):
        resp = self.client.get(reverse('dashboard'))
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/account/login/', resp.url)

    def test_login_and_logout(self):
        resp = self.client.get(reverse('login'))
        self.assertEqual(resp.status_code, 200)
        self.assertNotContains(resp, "admin123")

        self.client.login(username="testuser", password="securepassword123")
        dash = self.client.get(reverse('dashboard'))
        self.assertContains(dash, f'action="{reverse("logout")}"')
        self.assertContains(dash, 'csrfmiddlewaretoken')

        # GET logout must be rejected (405 Method Not Allowed) and leave user logged in
        resp = self.client.get(reverse('logout'))
        self.assertEqual(resp.status_code, 405)
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 200)

        # POST logout must succeed and log user out
        resp = self.client.post(reverse('logout'))
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 302)

    def test_seed_data_no_hardcoded_superuser(self):
        env_without_admin = {
            k: v for k, v in os.environ.items()
            if k not in ('DJANGO_SUPERUSER_USERNAME', 'DJANGO_SUPERUSER_PASSWORD')
        }
        with patch.dict(os.environ, env_without_admin, clear=True):
            call_command('seed_data', stdout=StringIO())
        self.assertEqual(User.objects.filter(is_superuser=True).count(), 0)
