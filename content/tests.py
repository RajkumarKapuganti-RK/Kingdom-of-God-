from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from .models import Article, Category, StaticPage

class PublicReadOnlyTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Updates')
        self.published = Article.objects.create(title='Public story', summary='Visible summary', body='Visible body', category=self.category, status='published', published_at=timezone.now())
        self.draft = Article.objects.create(title='Private draft', summary='Hidden summary', body='Hidden body', status='draft')
    def test_homepage_loads(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
    def test_public_article_visible(self):
        response = self.client.get(reverse('article_detail', args=[self.published.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Public story')
    def test_draft_not_public(self):
        response = self.client.get(reverse('article_detail', args=[self.draft.slug]))
        self.assertEqual(response.status_code, 404)
    def test_no_public_create_endpoint(self):
        response = self.client.post(reverse('article_list'), {'title': 'Injected'})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Article.objects.filter(title='Injected').exists())
    def test_admin_requires_authentication(self):
        response = self.client.get('/admin/')
        self.assertEqual(response.status_code, 302)
    def test_published_page_only(self):
        page = StaticPage.objects.create(title='Public page', slug='public-page', body='Content', is_published=True)
        hidden = StaticPage.objects.create(title='Hidden page', slug='hidden-page', body='Secret', is_published=False)
        self.assertEqual(self.client.get('/public-page/').status_code, 200)
        self.assertEqual(self.client.get('/hidden-page/').status_code, 404)
