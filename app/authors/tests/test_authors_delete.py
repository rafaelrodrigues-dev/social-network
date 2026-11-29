from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class AuthorsDeleteTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="test", password="password")
        self.delete_url = reverse("authors:delete_account")

    def test_delete_author_successful_redirects_to_register(self):
        self.client.login(username="test", password="password")
        response = self.client.post(self.delete_url, {"confirm_text": "DELETE"})
        self.assertEqual(302, response.status_code)
        self.assertRedirects(response, reverse("authors:register"))
        self.assertFalse(User.objects.filter(pk=self.user.pk).exists())

    def test_delete_author_unauthenticated(self):
        login_url = reverse("authors:login")
        response = self.client.post(self.delete_url, {"confirm_text": "DELETE"})
        self.assertEqual(302, response.status_code)
        self.assertRedirects(response, f"{login_url}?next={self.delete_url}")
        self.assertTrue(User.objects.filter(pk=self.user.pk).exists())

    def test_delete_author_confirm_text_is_not_DELETE(self):
        self.client.login(username="test", password="password")
        response = self.client.post(self.delete_url, {"confirm_text": "create"})
        self.assertEqual(302, response.status_code)
        self.assertRedirects(response, reverse("authors:settings"))

    def test_delete_author_method_not_allowed(self):
        self.client.login(username="test", password="password")
        response = self.client.get(self.delete_url, {"confirm_text": "DELETE"})
        self.assertEqual(405, response.status_code)
