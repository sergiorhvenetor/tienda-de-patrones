from django.test import TestCase, Client
from django.urls import reverse
from patterns.models import Category, Pattern

class CartTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Test Category', slug='test-category')
        self.pattern = Pattern.objects.create(
            category=self.category,
            name='Test Pattern',
            slug='test-pattern',
            price=10.00,
            available=True
        )
        self.client = Client()

    def test_cart_add(self):
        response = self.client.post(reverse('cart:cart_add', args=[self.pattern.id]))
        self.assertEqual(response.status_code, 302) # Redirects to cart detail
        cart = self.client.session.get('cart')
        self.assertIn(str(self.pattern.id), cart)

    def test_cart_remove(self):
        # First add
        self.client.post(reverse('cart:cart_add', args=[self.pattern.id]))
        # Then remove
        response = self.client.post(reverse('cart:cart_remove', args=[self.pattern.id]))
        self.assertEqual(response.status_code, 302)
        cart = self.client.session.get('cart')
        self.assertNotIn(str(self.pattern.id), cart)
