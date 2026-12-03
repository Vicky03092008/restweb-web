from django.test import TestCase


class HomePageTests(TestCase):
    def test_home_page_displays_restaurant_content(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'myapp/home.html')
        self.assertContains(response, 'Juicy Orange')
        self.assertContains(response, '30% Off This Weekend')
        self.assertContains(response, 'Our New Menu')
        self.assertContains(response, 'Book a table')
        self.assertContains(response, 'Opening Hours')
        self.assertContains(response, 'Rohith Krishna K -26010888')
