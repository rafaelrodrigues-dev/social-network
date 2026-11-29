from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class AuthorSettingTest(TestCase):
    def test_settings_view_loads_correct_template(self):
        User.objects.create_user(username="test", password="password")
        self.client.login(username="test", password="password")
        response = self.client.get(reverse("authors:settings"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "authors/pages/settings.html")

    def test_settings_view_require_login(self):
        response = self.client.get(reverse("authors:settings"))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(
            response, f"{reverse('authors:login')}?next={reverse('authors:settings')}"
        )
