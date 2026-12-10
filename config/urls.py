from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap
from content.sitemaps import StaticViewSitemap, ArticleSitemap, PublishedPageSitemap

sitemaps = {'static': StaticViewSitemap, 'articles': ArticleSitemap, 'pages': PublishedPageSitemap}
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('content.urls')),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
