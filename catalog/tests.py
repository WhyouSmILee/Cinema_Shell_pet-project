from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse


class FirstPageTests(TestCase):
    def test_root_redirects_to_catalog(self):
        response = self.client.get("/")
        self.assertRedirects(response, "/movies/", fetch_redirect_response=False)

    def test_catalog_page(self):
        response = self.client.get(reverse("catalog:movie_list"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "catalog/movie_list.html")
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(response, "Каталог фильмов")
        self.assertContains(response, "/static/css/app.css")

    def test_css_file_is_discoverable(self):
        self.assertIsNotNone(finders.find("css/app.css"))
