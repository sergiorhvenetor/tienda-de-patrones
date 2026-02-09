from django.test import TestCase
from django.urls import reverse
from .models import Category, Pattern

class PatternViewTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Test Category', slug='test-category')
        self.pattern = Pattern.objects.create(
            category=self.category,
            name='Test Pattern',
            slug='test-pattern',
            price=10.00,
            available=True
        )

    def test_pattern_list_view(self):
        response = self.client.get(reverse('patterns:pattern_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Pattern')

    def test_pattern_detail_view(self):
        response = self.client.get(reverse('patterns:pattern_detail', args=[self.pattern.id, self.pattern.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Pattern')
