from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from django.utils import timezone
from .models import Article, StaticPage

class StaticViewSitemap(Sitemap):
    priority = 0.7
    changefreq = 'weekly'
    def items(self): return ['home', 'article_list', 'announcements', 'gallery', 'videos', 'contact']
    def location(self, item): return reverse(item)

class PublishedPageSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.6
    def items(self): return StaticPage.objects.filter(is_published=True)
    def lastmod(self, obj): return obj.updated_at
    def location(self, obj): return reverse('page_detail', kwargs={'slug': obj.slug})

class ArticleSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.8
    def items(self): return Article.objects.filter(status='published', published_at__lte=timezone.now())
    def lastmod(self, obj): return obj.updated_at
